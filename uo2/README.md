# UO₂

## Files

- inputs/ contains three supplied INCAR files and two k-point meshes.
- structures/initial/POSCAR contains 4 U and 8 O atoms.
- structures/optimized/CONTCAR is the supplied optimized structure.
- The shared [data directory](../data/README.md) contains the [21 diagonal seeds](../data/UO2_diagonal_seeds_21.csv) and [50 non-diagonal projectors](../data/UO2_nondiagonal_projectors_50.csv).
- The shared data directory also contains the [213 initial-search records](../data/UO2_initial_search_213_states.csv), [197-group summary](../data/UO2_frozen_basins_197.csv), ML tables and the five-row AFM higher-accuracy subset.
- [UO₂ classification data](../data/UO2_classification/README.md) contain final occupation matrices, explicit symmetry transformations, pairwise distances and threshold-sensitivity results.
- [uranium_oxides_data.ipynb](../uranium_oxides_data.ipynb) displays the tables and recomputes the classification. The original CSVs in `seeds/` and `results/` are retained as compatibility copies; the notebook reads `../data/`.

The structure's atom ordering determines the uranium indices used in occupation matrices and moment columns. The cell contains four UO₂ formula units.

## Supplied stage settings

| Stage | INCAR | KPOINTS | EDIFF (eV) | Geometry |
|---|---|---|---|---|
| Occupation-matrix control | INCAR_UO2_OMC | KPOINTS_OMC_opt | 1e-6 | Fixed, NSW = 0 |
| Optimization | INCAR_UO2_optimization | KPOINTS_OMC_opt | 1e-8 | ISIF = 3, EDIFFG = −0.001 eV/Å |
| High accuracy | INCAR_UO2_high_accuracy | KPOINTS_high_accuracy | 1e-8 | Fixed, NSW = 0 |

The meshes are Gamma-centered 4 × 4 × 4 and 8 × 8 × 8, respectively. All supplied INCARs use ENCUT = 600 eV and ISYM = 0. Initial uranium moments follow + − − +. The OMC input enables OCCEXT = 1 and NUPDOWN = 0. NUPDOWN is commented out in the other two inputs.

To prepare a stage, copy its INCAR and KPOINTS to those standard filenames in a calculation directory and provide the appropriate POSCAR and compatible PAW potentials. OMC also requires the configuration-specific OCCMATRIX. The optimization and high-accuracy inputs request a WAVECAR restart. Its source state must be identified when reconstructing a reported calculation.

## Search records

The initial-search table contains 213 state records. The frozen-basin table contains 197 representative records. The high-accuracy table contains five states, ML rounds R1–R3 contain 30 records, round 4 contains 20 ML/control pairs, and model validation contains three records.

Use the identifiers in each table when joining records. Preserve magnetic_configuration with seed_id when identifying initial-search states. The CSVs retain their original energy-reference column names.

## Reproducibility status

The supplied settings describe AFM initialization with ISYM = 0. Exact stage-specific settings for other magnetic branches and the ISYM = 1 tests require additional production inputs and provenance.

The optimized structure's generating state, job, and convergence output need to be linked before assigning it to a specific result-table row. The supplied construction guides describe occupation-matrix examples. The [portable classification code](../analysis/uo2_classification.py) and shared notebook now reproduce the initial-search grouping and distance plots. Original generation and release scripts, ML selection code and full reranking and relaxation records remain to be added.

## Restart checks

The [restart dataset](../data/UO2_restarts/README.md) contains seven first restarts and two WAVECAR continuations at the original 4×4×4 mesh. The [shared notebook](../uranium_oxides_data.ipynb) parses the supplied outputs and verifies energies, convergence, spin patterns and occupation-matrix comparisons. Six of seven latest endpoints converged; the final AFM `nd_029` continuation did not. These selected checks do not establish local energetic stability for all 197 screening groups.
