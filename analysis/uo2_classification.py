"""Reproduce the initial UO2 classification from final occupation matrices.

Python 3.10+ and NumPy only. No VASP, cluster paths, pickle, or network required.
The ideal-fluorite symmetry construction is specific to this U4O8 geometry.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import itertools
import json
from pathlib import Path

import numpy as np

BRANCHES = ("AFM", "FERRI", "FM")
ENERGY_TOL_EV = 1e-4
MATRIX_RMS_TOL = 1e-3
SIGNS = {"AFM": np.array([1, -1, -1, 1]),
         "FERRI": np.array([1, 1, 1, -1]), "FM": np.ones(4, dtype=int)}
U_POS = np.array([[0, 0, 0], [0, .5, .5], [.5, 0, .5], [.5, .5, 0]])


def read_csv(path):
    with Path(path).open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def write_csv(path, rows):
    if not rows:
        raise ValueError("Cannot infer the columns of an empty table")
    with Path(path).open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def require(condition, message):
    if not condition:
        raise ValueError(message)


def real_f_basis(xyz):
    """Archived real l=3 basis, f10..f16 (common radial/angular factor omitted)."""
    xyz = np.asarray(xyz, dtype=float)
    x, y, z = xyz[..., 0], xyz[..., 1], xyz[..., 2]
    return np.stack([
        np.sqrt(35/2)/2*y*(3*x*x-y*y), np.sqrt(105)*x*y*z,
        np.sqrt(21/2)/2*y*(4*z*z-x*x-y*y),
        np.sqrt(7)/2*z*(2*z*z-3*x*x-3*y*y),
        np.sqrt(21/2)/2*x*(4*z*z-x*x-y*y),
        np.sqrt(105)/2*z*(x*x-y*y), np.sqrt(35/2)/2*x*(x*x-3*y*y)
    ], axis=-1)


def ideal_operations(branch):
    """Reconstruct spatial rotations/translations and real-f representations.

    Fractional positions transform as r_new = R @ r_old + t (modulo 1).
    The mapping is old U index -> new U index. Only operations preserving
    the initial sign pattern, possibly with one global reversal, are retained.
    """
    require(branch in SIGNS, "Unknown magnetic branch")
    signs = SIGNS[branch]
    ops = []
    for permutation in itertools.permutations(range(3)):
        base = np.zeros((3, 3), dtype=int)
        base[np.arange(3), permutation] = 1
        for axis_signs in itertools.product((-1, 1), repeat=3):
            rotation = np.diag(axis_signs) @ base
            for translation in U_POS:
                transformed = U_POS @ rotation.T + translation
                delta = transformed[:, None, :] - U_POS[None, :, :]
                delta -= np.rint(delta)
                distance = np.linalg.norm(delta, axis=2)
                mapping = distance.argmin(axis=1)
                if distance[np.arange(4), mapping].max() > 1e-8:
                    continue
                factors = signs[mapping] * signs
                if np.all(factors == factors[0]):
                    ops.append(dict(R=rotation, t=translation.copy(),
                                    mapping=mapping, global_spin=int(factors[0])))
    rng = np.random.default_rng(20260911)
    xyz = rng.normal(size=(96, 3))
    xyz /= np.linalg.norm(xyz, axis=1)[:, None]
    basis = real_f_basis(xyz)
    representations = {}
    for op in ops:
        key = tuple(op["R"].ravel())
        if key not in representations:
            representation = np.linalg.lstsq(basis, real_f_basis(xyz @ op["R"]), rcond=None)[0]
            require(np.max(np.abs(representation.T @ representation - np.eye(7))) < 1e-10,
                    "Nonorthogonal reconstructed orbital representation")
            representations[key] = representation
        op["D"] = representations[key]
    return ops


def load_branch(data_dir, branch):
    with np.load(Path(data_dir) / "matrices" / f"{branch}.npz", allow_pickle=False) as archive:
        result = {name: archive[name].copy() for name in archive.files}
    require(result["matrices"].shape == (71, 4, 2, 7, 7), f"{branch}: unexpected matrix shape")
    require(len(set(result["seed_name"].tolist())) == 71, f"{branch}: duplicate state IDs")
    require(np.isfinite(result["matrices"]).all(), f"{branch}: nonfinite matrices")
    require(np.isfinite(result["energy_eV"]).all(), f"{branch}: nonfinite energies")
    require(result["energy_eV"].shape == (71,) and result["basin"].shape == (71,),
            f"{branch}: unexpected metadata shape")
    count = {"AFM": 64, "FERRI": 48, "FM": 192}[branch]
    require(result["old_to_new_site_index"].shape == (count, 4), f"{branch}: site mapping shape")
    require(result["global_spin_factor"].shape == (count,), f"{branch}: spin factor shape")
    require(result["real_f_rotation"].shape == (count, 7, 7), f"{branch}: rotation shape")
    require(np.all(np.sort(result["old_to_new_site_index"], axis=1) == np.arange(4)),
            f"{branch}: invalid site permutation")
    require(np.isin(result["global_spin_factor"], [-1, 1]).all(), f"{branch}: invalid spin factor")
    return result


def components(size, edges):
    parent = list(range(size))

    def find(node):
        while parent[node] != node:
            parent[node] = parent[parent[node]]
            node = parent[node]
        return node

    for left, right in edges:
        parent[find(int(left))] = find(int(right))
    grouped = {}
    for node in range(size):
        grouped.setdefault(find(node), []).append(node)
    return list(grouped.values())


def pair_distances(bundle):
    """Return each unordered pair's minimum RMS over stored transformations.

    No trace, matrix-norm, or electron-count normalization is applied. The RMS
    denominator is 4 U sites * 2 spin channels * 7 * 7 = 392 real entries.
    """
    matrices = bundle["matrices"]
    count = len(matrices)
    target = matrices.reshape(count, -1)
    best = np.full((count, count), np.inf)
    for mapping, factor, rotation in zip(bundle["old_to_new_site_index"],
                                         bundle["global_spin_factor"], bundle["real_f_rotation"]):
        transformed = rotation @ matrices @ rotation.T
        if factor == -1:
            transformed = transformed[:, :, ::-1]
        mapped = np.empty_like(transformed)
        mapped[:, mapping] = transformed
        for index, vector in enumerate(mapped.reshape(count, -1)):
            difference = target - vector
            np.minimum(best[index], np.einsum("ij,ij->i", difference, difference), out=best[index])
    all_distances = np.sqrt(best / target.shape[1])
    require(np.allclose(all_distances, all_distances.T, rtol=0, atol=1e-12),
            "Pair distances are not symmetric")
    left, right = np.triu_indices(count, 1)
    return left, right, all_distances[left, right]


def recompute(data_dir):
    """Recompute distances, groups, nearest neighbors, and sensitivity rows."""
    data_dir = Path(data_dir)
    results = {key: [] for key in ("summary", "pairs", "nearest_neighbors",
                                   "threshold_sensitivity", "memberships")}
    thresholds = read_csv(data_dir / "threshold_sensitivity.csv")
    for branch in BRANCHES:
        bundle = load_branch(data_dir, branch)
        names, labels, energies = bundle["seed_name"], bundle["basin"], bundle["energy_eV"]
        left, right, distances = pair_distances(bundle)
        energy_difference = np.abs(energies[left] - energies[right])
        eligible = energy_difference <= ENERGY_TOL_EV
        linked = eligible & (distances <= MATRIX_RMS_TOL)
        groups = components(len(names), zip(left[linked], right[linked]))
        # Reproduce membership independently of archive labels, then attach the
        # published names only after confirming that they identify the same sets.
        computed_sets = {frozenset(g) for g in groups}
        archived_sets = {frozenset(np.flatnonzero(labels == label)) for label in set(labels)}
        require(computed_sets == archived_sets, f"{branch}: published membership differs")
        for group in groups:
            label = str(labels[group[0]])
            for index in group:
                results["memberships"].append(dict(branch=branch, seed_name=str(names[index]), basin=label))
        for i, j, rms, diff, passes_energy, edge in zip(left, right, distances, energy_difference, eligible, linked):
            results["pairs"].append(dict(branch=branch, seed_i=str(names[i]), seed_j=str(names[j]),
                basin_i=str(labels[i]), basin_j=str(labels[j]), absolute_delta_TOTEN_eV_cell=float(diff),
                minimum_symmetry_matrix_RMS=float(rms), passes_energy_gate=int(passes_energy),
                edge_at_frozen_thresholds=int(edge)))
        pair_matrix = np.full((len(names), len(names)), np.inf)
        pair_matrix[left, right] = pair_matrix[right, left] = distances
        for i, j in enumerate(pair_matrix.argmin(axis=1)):
            diff = abs(float(energies[i] - energies[j]))
            results["nearest_neighbors"].append(dict(branch=branch, seed=str(names[i]), basin=str(labels[i]),
                nearest_seed=str(names[j]), nearest_basin=str(labels[j]), nearest_RMS=float(pair_matrix[i, j]),
                absolute_delta_TOTEN_to_neighbor_eV_cell=diff, neighbor_passes_energy_gate=int(diff <= ENERGY_TOL_EV)))
        for row in (r for r in thresholds if r["branch"] == branch):
            rms_threshold = float(row["RMS_threshold"])
            keep = distances <= rms_threshold
            energy_threshold = row["energy_threshold_eV_cell"]
            if row["energy_gate"] == "on":
                keep &= energy_difference <= float(energy_threshold)
            results["threshold_sensitivity"].append(dict(branch=branch, energy_gate=row["energy_gate"],
                energy_threshold_eV_cell=energy_threshold, RMS_threshold=rms_threshold,
                n_edges=int(keep.sum()), n_connected_components=len(components(len(names), zip(left[keep], right[keep])))))
        results["summary"].append(dict(branch=branch, states=len(names), groups=len(groups),
            energy_matched_pairs=int(eligible.sum()), linked_pairs=int(linked.sum()),
            singleton_groups=sum(len(group) == 1 for group in groups),
            doubleton_groups=sum(len(group) == 2 for group in groups),
            symmetry_operations=len(bundle["global_spin_factor"])))
    return results


def verify_reference(result, data_dir):
    """Compare every exported distance and membership, not only group counts."""
    data_dir = Path(data_dir)
    require([row["groups"] for row in result["summary"]] == [65, 66, 66], "Unexpected group counts")
    for key, filename, numeric_keys in [
        ("pairs", "all_pairs.csv", {"absolute_delta_TOTEN_eV_cell", "minimum_symmetry_matrix_RMS"}),
        ("nearest_neighbors", "nearest_neighbors.csv", {"nearest_RMS", "absolute_delta_TOTEN_to_neighbor_eV_cell"}),
        ("threshold_sensitivity", "threshold_sensitivity.csv", {"RMS_threshold"})]:
        reference = read_csv(data_dir / filename)
        actual = result[key]
        require(len(actual) == len(reference), f"{filename}: row count differs")
        for row_number, (generated, stored) in enumerate(zip(actual, reference), 2):
            require(set(generated) == set(stored), f"{filename}: column set differs")
            for column in generated:
                if column in numeric_keys:
                    require(abs(float(generated[column]) - float(stored[column])) < 1e-12,
                            f"{filename}:{row_number}: {column} differs")
                else:
                    require(str(generated[column]) == stored[column], f"{filename}:{row_number}: {column} differs")
    membership = {(r["branch"], r["seed_name"]): r["basin"] for r in result["memberships"]}
    states = read_csv(data_dir / "released_states.csv")
    require(len(states) == 213 and {(r["branch"], r["seed_name"]) for r in states} == set(membership),
            "Released state table does not contain exactly the expected 213 state keys")
    for row in states:
        require(membership[(row["branch"], row["seed_name"])] == row["basin"], "State membership mismatch")
    # Verify the human-readable export against every stored spin/site matrix.
    exported = read_csv(data_dir / "final_occupation_matrices.csv")
    require(len(exported) == 1704, "Incorrect number of exported site/spin matrices")
    matrix_keys = set()
    bundles = {branch: load_branch(data_dir, branch) for branch in BRANCHES}
    indexes = {branch: {str(name): i for i, name in enumerate(bundle["seed_name"])}
               for branch, bundle in bundles.items()}
    for row in exported:
        key = (row["branch"], row["seed_name"], row["U_site"], row["spin"])
        require(key not in matrix_keys, "Duplicate exported site/spin matrix")
        matrix_keys.add(key)
        require(row["U_site"] in ("U1", "U2", "U3", "U4") and row["spin"] in ("up", "down"),
                "Invalid site or spin label")
        bundle = bundles[row["branch"]]
        index = indexes[row["branch"]][row["seed_name"]]
        matrix = bundle["matrices"][index, int(row["U_site"][1:])-1, ("up", "down").index(row["spin"])]
        require(row["basin"] == str(bundle["basin"][index]), "Matrix export has a wrong group label")
        numeric = np.array([[float(row[f"n_{i}{j}"]) for j in range(7)] for i in range(7)])
        require(np.array_equal(numeric, matrix), "CSV matrix entries differ from the original array")
        require(abs(float(row["trace"]) - np.trace(matrix)) < 1e-12, "CSV trace differs")
    max_representation_error = 0.
    for branch in BRANCHES:
        bundle = load_branch(data_dir, branch)
        ops = ideal_operations(branch)
        require(len(ops) == len(bundle["global_spin_factor"]), f"{branch}: operation count differs")
        for i, op in enumerate(ops):
            require(np.array_equal(op["mapping"], bundle["old_to_new_site_index"][i]), "Site map mismatch")
            require(op["global_spin"] == bundle["global_spin_factor"][i], "Spin factor mismatch")
            error = float(np.max(np.abs(op["D"] - bundle["real_f_rotation"][i])))
            require(error < 1e-10, "Orbital convention/representation differs")
            max_representation_error = max(max_representation_error, error)
    return dict(status="verified", states=213, groups=197, pair_distances=len(result["pairs"]),
                nearest_neighbor_records=len(result["nearest_neighbors"]),
                sensitivity_records=len(result["threshold_sensitivity"]),
                reconstructed_symmetry_max_abs_error=max_representation_error,
                energy_threshold_eV_cell=ENERGY_TOL_EV, matrix_RMS_threshold=MATRIX_RMS_TOL)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data-dir", type=Path,
                        default=Path(__file__).resolve().parents[1] / "data" / "UO2_classification")
    parser.add_argument("--output-dir", type=Path,
                        help="New directory for recomputed CSVs; existing directories are never overwritten")
    args = parser.parse_args()
    if args.output_dir and args.output_dir.exists():
        parser.error("Output directory already exists; choose a new directory")
    result = recompute(args.data_dir)
    verification = verify_reference(result, args.data_dir)
    if args.output_dir:
        args.output_dir.mkdir(parents=True)
        for key in result:
            write_csv(args.output_dir / f"{key}.csv", result[key])
        verification["input_sha256"] = {
            str(path.relative_to(args.data_dir)): hashlib.sha256(path.read_bytes()).hexdigest()
            for path in sorted(args.data_dir.rglob("*")) if path.is_file()}
        (args.output_dir / "verification.json").write_text(json.dumps(verification, indent=2) + "\n")
    for row in result["summary"]:
        print(f"{row['branch']}: {row['states']} states; {row['groups']} reproduced groups")
    print(json.dumps(verification, indent=2))


if __name__ == "__main__":
    main()
