# UO₂ supporting records

Calculation records for the symmetry comparisons, higher-accuracy reranking, structural relaxations, and ML search. Detailed conventions and interpretation are in [metadata/NOTES.md](metadata/NOTES.md).

## Results

| Table | Contents |
|---|---|
| [runs.csv](tables/runs.csv) | All 39 calculation endpoints, including attempts and continuations, with executed settings and convergence status. |
| [symmetry.csv](tables/symmetry.csv) | Four pairs of fixed-geometry ISYM=0/1 tests. |
| [reranking_latest.csv](tables/reranking_latest.csv) | Latest endpoints for the seven initial higher-accuracy candidates. |
| [matched_AFM_comparison.csv](tables/matched_AFM_comparison.csv) | Five AFM candidates evaluated without a total-magnetization constraint. |
| [relaxed.csv](tables/relaxed.csv) | Three fixed-cell relaxations and comparisons with screening states. |
| [sites.csv](tables/sites.csv) | Site-resolved occupation eigenvalues, traces, and spin moments. |
| [occupation_matrices.csv](tables/occupation_matrices.csv) | Final spin-resolved 7×7 U 5f matrices. |

[outputs/](outputs/) contains 11 original-output archives and the selected full-cell AFM structure. [metadata/run_manifest.json](metadata/run_manifest.json) maps source records to archives and hashes; [source_hashes.csv](metadata/source_hashes.csv) provides the same hashes as a flat table. [PAW_and_program_versions.json](metadata/PAW_and_program_versions.json) records potential identifiers and program versions.

## Methods

- [occupation_generators.zip](methods/occupation_generators.zip): diagonal/non-diagonal generators, reference projectors, and tests.
- [ml_package.zip](methods/ml_package.zip): model and analysis code, training and prospective data, frozen records, and original calculation inputs. Extract it intact and follow its README.
- [symmetry_fixed_geometry_examples.zip](methods/symmetry_fixed_geometry_examples.zip): reconstructed cold-start static inputs; these are not the original restart conditions.

## Read and reproduce

Run from the repository root:

```bash
python analysis/uo2_support.py
```

The script verifies hashes, re-parses the archives, and compares regenerated tables with the saved CSVs. Use `--output-dir` with a new directory to save results. The shared [notebook](../../uranium_oxides_data.ipynb) also reads these records. No VASP installation is required.

Energies are eV per four-formula-unit U₄O₈ cell; multiply energy differences by 250 for meV/f.u. Free energy, energy without entropy, and zero-smearing energy are distinct quantities.

Six of seven latest initial reranking endpoints converged. ML labels retain `NUPDOWN=0`; occupation release does not remove that constraint. Small reranking differences are not established as numerically robust. The eight ISYM=0/1 fixed-cell optimizations reported in SI Note S1 are not deposited here; adding their outputs is a separate task. See the [notes](metadata/NOTES.md) for input/output-setting discrepancies and other qualifications.
