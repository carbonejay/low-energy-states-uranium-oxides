# Shared uranium-oxide data

The [data notebook](../uranium_oxides_data.ipynb) reads these tables and supporting records. CSV filenames identify the oxide and calculation stage: `UO2_`, `U3O8_`, `U3O7_`, or `U2O5_`.

- [UO₂ classification](UO2_classification/README.md): final occupation matrices, symmetry transformations, and comparisons used to group the 213 initial calculations into 197 groups.
- [UO₂ restarts](UO2_restarts/README.md): restart outputs, occupation matrices, and convergence checks.
- [UO₂ supporting records](UO2_support/README.md): symmetry tests, energy reranking, structural relaxations, ML and occupation-generation packages, and calculation metadata. This guide also gives units, conventions, and the manuscript/SI mapping.

`UO2_high_accuracy_fixed_geometry.csv` contains the historical five-row AFM comparison. The records for all seven initial reranking candidates and the matched unconstrained AFM comparison are in `UO2_support/`.

For the UO₂ initial search, `frozen_basins` and `basin_id` identify groups defined by energy and occupation-matrix comparisons; they do not establish local energetic stability. Convergence status is recorded separately from job completion.

Tables for U₃O₈, U₃O₇, and U₂O₅ are included but were not part of the UO₂ completeness audit. No U₄O₉ tables are currently supplied.
