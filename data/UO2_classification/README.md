# UO₂ initial-search classification

These files contain the final spin-resolved U 5f occupation matrices and the data needed to reproduce the classification of 213 initial screening calculations into 197 groups: 65 AFM, 66 FiM and 66 FM. Each magnetic initialization contributes 71 calculations. Classification describes the released solutions reached by this search; it does not establish that every solution is an energetic local minimum.

Run the shared [`uranium_oxides_data.ipynb`](../../uranium_oxides_data.ipynb) from the repository root, or use the standalone command:

```bash
python analysis/uo2_classification.py
```

The command recomputes all 7,455 within-branch distances, 213 nearest-neighbor records, the threshold-sensitivity counts and the full group memberships. It also checks the readable matrix CSV against the numerical archives and regenerates the symmetry transformations. To save the recomputed tables, supply a new output directory:

```bash
python analysis/uo2_classification.py --output-dir reproduced/UO2_classification
```

## Files

| File | Contents |
|---|---|
| `matrices/AFM.npz`, `FERRI.npz`, `FM.npz` | Original archived final matrices, exact screening energies, seed IDs, group IDs and the frozen symmetry transformations. Each branch contains 71 calculations. No pickle loading is needed. |
| `final_occupation_matrices.csv` | The same final matrices in readable form: 1,704 rows, one per state/U site/spin channel, each containing all 49 entries and the trace. |
| `released_states.csv` | 213 calculation IDs, energy quantities, groups, spin patterns and archived convergence flags. |
| `all_pairs.csv` | 7,455 unordered pairs with symmetry-reduced RMS distances, absolute energy differences and link flags. |
| `nearest_neighbors.csv` | 213 nearest-neighbor records, selected within each branch without an energy filter. |
| `threshold_sensitivity.csv` | 108 rows varying the matrix cutoff, with and without the energy gate. |
| `symmetry_operations.csv` | Operation counts and numbers of spin-exchanging operations for each branch. |
| `symmetry_transformations.csv` | All 304 retained operations, including 3×3 spatial rotations, translations, site permutations, global spin factors and 7×7 orbital transformations. |
| `provenance.json` | Source archive hash, data conventions and export scope. |
| `source_sha256.csv` | Hashes recorded for upstream inputs when the source distance archive was made. These upstream files are not all included here. |
| `verification.json` | Results of the deposition verification run. |

The 197-row summary table is [`../UO2_frozen_basins_197.csv`](../UO2_frozen_basins_197.csv). Its existing `basin` labels are retained as identifiers. They mean groups under the criteria below. Seed names are unique only within a magnetic branch; use `(branch, seed_name)` as the state key. The stored code `FERRI` means FiM.

## Matrix and energy conventions

The NPZ matrix shape is `(71, 4, 2, 7, 7)`, ordered by state, U site, spin channel, orbital row and orbital column. U1–U4 follow the input [`POSCAR`](../../uo2/structures/initial/POSCAR). Their fractional positions are `(0,0,0)`, `(0,1/2,1/2)`, `(1/2,0,1/2)` and `(1/2,1/2,0)`. Spin index 0 is the global up channel and index 1 the global down channel; the local majority channel depends on the site. CSV site labels are U1–U4 and spin labels are `up`/`down`.

Orbital indices 0–6 correspond to the archived labels f10–f16. The real f basis used to construct the orbital transformations is, up to a common factor:

1. `sqrt(35/2)/2 * y(3x²−y²)`
2. `sqrt(105) * xyz`
3. `sqrt(21/2)/2 * y(4z²−x²−y²)`
4. `sqrt(7)/2 * z(2z²−3x²−3y²)`
5. `sqrt(21/2)/2 * x(4z²−x²−y²)`
6. `sqrt(105)/2 * z(x²−y²)`
7. `sqrt(35/2)/2 * x(x²−3y²)`

These are final released PAW-projected occupations, not the rank-two initial projectors in `UO2_nondiagonal_projectors_50.csv`. Their stored entries retain the four-decimal precision of the source occupation tables. They have not been rounded further, symmetrized or rescaled to trace 2. The spin-summed projected trace per U site ranges from 2.5556 to 2.6228 across the dataset.

The energy criterion uses the final electronic free energy `TOTEN`, in eV per U₄O₈ cell, which contains four UO₂ formula units. `E_sigma0_eV` is separately retained in the state table. The existing screening-summary CSV contains more strongly rounded energies; classification is recomputed from the more precise archived energies in these NPZ files.

## Distance, symmetry and grouping

For each pair in the same branch, the distance is the smallest RMS difference across the retained operations:

`d(A,B) = min_g sqrt(sum[(g·n_A − n_B)²] / 392)`.

The denominator counts all 4 U sites × 2 spin channels × 7 × 7 real matrix entries. No additional normalization is applied. An operation transforms an old site's matrix as `D n Dᵀ`, sends the site to its mapped new index and exchanges the two spin channels when its global spin factor is −1.

Spatial positions transform as `r_new = R r_old + t (modulo 1)`. NPZ mappings are zero-based old-to-new indices; CSV site mappings are explicitly one-based U indices. `operation_index` is zero based. The code reconstructs the 48 cubic point operations and four face-centering translations, retaining operations compatible with the initial signs, possibly after a global reversal:

| Branch | Initial U1–U4 signs | Operations | Spin-exchanging operations |
|---|---|---:|---:|
| AFM | + − − + | 64 | 32 |
| FiM (`FERRI`) | + + + − | 48 | 0 |
| FM | + + + + | 192 | 0 |

This construction applies to the fixed ideal fluorite cell used here. Other oxides and distorted structures require their own symmetry and grouping definitions.

Two states are linked only when both `abs(ΔTOTEN) ≤ 1e-4 eV/cell` and `d ≤ 1e-3`. Each connected component is one group. There are 20 energy-eligible pairs and 16 links, giving 181 singleton groups and 16 groups of size two. The largest linked distance is 0.0005063122; the smallest energy-eligible unlinked distance is 0.0440049304. Six further matrix-close pairs fail the energy criterion. Omitting that criterion would instead give 65/65/64 groups and does not reproduce the reported definition.

## Provenance and scope

The portable code adapts the distance and symmetry construction from the archived `uo2_cluster_basins.py`; its source hash is recorded in `provenance.json`. The NPZ arrays and original distance tables are copied unchanged from the verified distance-data archive. The readable matrices and full symmetry-operation CSV are exports of those arrays and the matching archived construction.

No new DFT calculations or new extraction from raw OUTCAR files were performed for this package. The deposited group labels reproduce the original screening endpoints. Restart outcomes, higher-accuracy reranking and relaxed-state results are separate datasets and are not supplied by this classification export.
