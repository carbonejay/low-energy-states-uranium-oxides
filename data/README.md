# Shared uranium-oxide data

The root [`uranium_oxides_data.ipynb`](../uranium_oxides_data.ipynb) reads this directory. Filenames beginning with `UO2_`, `U3O8_`, `U3O7_` and `U2O5_` identify their oxide. The notebook retains the supplied table-based analyses and provides a separate section for each oxide.

The [UO₂ classification package](UO2_classification/README.md) contains final occupation matrices, explicit symmetry transformations, distance tables and provenance. The notebook recomputes its 213-state classification using [`analysis/uo2_classification.py`](../analysis/uo2_classification.py), verifies 197 group memberships and displays the distance distributions and sensitivity results.

The existing U₃O₈ and U₃O₇ sections display the supplied tables and run their existing internal checks. The supplied U₂O₅ tables are displayed by filename. These data were retained from the original notebook folder; their scientific completeness and underlying classifications were not audited as part of the UO₂ classification export. No U₄O₉ tables were supplied. The final notebook section discovers `U4O9_*.csv` files when they become available.

The five-row `UO2_high_accuracy_fixed_geometry.csv` retains the historical AFM comparison, with corrected constraint metadata and source precision. The complete seven-candidate initial reranking, matched unconstrained AFM comparison, relaxation records and ML packages are in `UO2_support/`. The notebook distinguishes these datasets.

The names `frozen_basins` and `basin_id` in existing tables are retained to preserve joins. For the UO₂ initial search, these identify groups of released solutions under the documented energy-and-matrix criteria; they do not establish local energetic stability.

The [UO₂ restart package](UO2_restarts/README.md) supplies the seven original restarts and two continuations, all source outputs, final matrices and comparisons. The shared notebook recomputes these records and distinguishes job completion from electronic convergence.

## UO₂ supporting records

[UO2_support](UO2_support/README.md) supplies the eight symmetry tests, original seven-candidate reranking and continuations, matched AFM comparison, fixed-cell/full-cell relaxation outputs, final site matrices/eigenvalues, original ML and occupation-generation packages, and PAW/version metadata. See [the coverage map](../uo2/COMPLETENESS.md) for scientific qualifications and the exact manuscript/SI mapping.
