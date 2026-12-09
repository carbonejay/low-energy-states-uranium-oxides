# UO₂ data coverage — 19 November 2026

The UO₂ deposit covers the data categories requested by the manuscript and Supplementary Notes S1–S3. This inventory distinguishes deposited evidence from unresolved convergence and interpretation issues. Other oxides have not received this completeness audit.

| Manuscript/SI result | Deposited evidence |
|---|---|
| S1, Tables S1–S2: ISYM comparison | `data/UO2_support/symmetry.csv`, eight original output/input records in `outputs_symmetry.tar.gz`, final matrices/eigenvalues, and reconstructed static examples. |
| Table 1, Figure 2a: initial search | `data/UO2_initial_search_213_states.csv`, initial seeds, all 213 final matrices in `data/UO2_classification`, and original constrained/released inputs in the ML archive. |
| Table 1 NM reference | `data/UO2_support/outputs_screening_NM.tar.gz`, `runs.csv`. |
| S2, Figure S1: 197 groups | `analysis/uo2_classification.py`; symmetry operations, full 7,455-pair and nearest-neighbor distances, and threshold-sensitivity tables in `data/UO2_classification`. |
| S2: selected restart checks | `data/UO2_restarts` and `analysis/uo2_restarts.py`: seven initial restarts, two continuations, source outputs, final matrices, and explicit convergence status. |
| S2: seven initial higher-accuracy candidates | `data/UO2_support/reranking_latest.csv`; original seven and five continuation records in output archives; all settings, energies, matrices, residuals and screening-ID links. Figure 2b remains a plot of screening values. |
| S3, Figure 2c: ML | Shared summary CSVs and `data/UO2_support/ml_package.zip`: source code, training and proposal data, 70 projectors, exact matching/selection settings, frozen records, statistical analysis, version requirements, checksums and validation history. |
| Initial occupation generation | `data/UO2_support/occupation_generators.zip`, 21 diagonal and 50 non-diagonal seeds, branch/site/spin mapping, tests and source provenance. |
| Fixed-cell AFM/FiM/FM comparison | `data/UO2_support/relaxed.csv`, `outputs_fixed_cell.tar.gz`, three final CONTCAR files, site eigenvalues/moments and screening-matrix comparisons. |
| Table 3 and Figure 7 selected AFM endpoint | `outputs_full_cell.tar.gz`, `CONTCAR_AFM_full_cell`, `runs.csv`, `sites.csv` and final matrices. The existing optimized CONTCAR has identical numeric lattice and positions. |
| Stage and PAW provenance | Per-record inputs/outputs; `PAW_and_program_versions.json`; manifest paths and checksums. |
| Shared display/recomputation | Root `uranium_oxides_data.ipynb`, `analysis/requirements.txt` and the three `analysis/uo2_*.py` scripts. |

All paths above are relative to the repository root. Start with the linked [support guide](../data/UO2_support/README.md), [classification guide](../data/UO2_classification/README.md), and [restart guide](../data/UO2_restarts/README.md).

## Matters to reconcile in the manuscript

1. The final 4×4×4 AFM `nd_029` continuation is unconverged. Its first restart reached EDIFF at its 800-iteration limit; the subsequent continuation evolved and did not satisfy EDIFF. The deposit preserves both facts.
2. The latest 8×8×8 AFM `nd_039` continuation is also unconverged. Six of the seven latest initial-reranking endpoints converged; the table does not promote the seventh to a converged minimum.
3. The historical 0.080235 meV/f.u. AFM difference uses a zero-total-spin Round-3 reference and an unconstrained Round-4 endpoint. Using the available unconstrained Round-3 endpoint instead gives 0.0664025 meV/f.u. The legacy table now identifies the constraint correctly; the matched comparison is separate. Neither small difference is shown to be numerically robust.
4. The three fixed-cell relaxations used EDIFF=10⁻⁶ eV and EDIFFG=−0.01 eV/Å. The selected full-cell AFM optimization used 10⁻⁸ eV and −0.001 eV/Å. These stages should not share an unqualified methods statement about their tolerances.
5. The OMC calculations used patched VASP 5.4.4. The selected full-cell AFM endpoint and confirming static used VASP 6.6.0. These versions are explicit in the source records.
6. Saved INCAR files in the symmetry and some reranking directories disagree with their executed OUTCAR ionic settings. The eight symmetry outputs are static and have unchanged geometry. Historical input bytes are retained; reconstructed examples are labeled as such.
7. UO₂ grouping uses an energy criterion as well as matrix distance. A general Methods statement saying energy was not used to establish equivalence must make this UO₂ exception.
8. The archived ML package documents novelty matching in Round 1 but no archived pair identities for that round. Explicit pair IDs start in Round 2. The exact fixed energy cutoff is −116.71968871 eV/cell.

The manuscript and SI files themselves have not been edited by this repository update.

## Limits of the deposit

Large wavefunction/charge checkpoints and licensed PAW potential contents are omitted. The deposit includes exact available production inputs, final matrices, original selected outputs, and source hashes/excerpts for the broader 283-calculation screening/prospective dataset. It does not claim to archive every intermediate VASP output or rerun the electronic calculations.

The full ML package was verified against archived source/data checksums. Its confirmatory analysis and 12 tests, and the occupation generators' 10 tests, were rerun for this deposit. Historical exact proposal replay is documented inside the package; the full 1,000-permutation evaluation was not rerun here. Local execution checks are reported in `data/validation/UO2_VALIDATION.json`. The upload is separately checked by downloading the repository and comparing it with the tested copy.
