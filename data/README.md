# Shared uranium-oxide data

This folder contains numerical tables and supporting records for the uranium oxides. The [data notebook](../uranium_oxides_data.ipynb) presents selected datasets. Files beginning with `SI_Note_` provide the supplementary tables described below.

- [UO₂ classification](UO2_classification/README.md): final occupation matrices, symmetry transformations, and comparisons used to group the 213 initial calculations into 197 groups.
- [UO₂ restarts](UO2_restarts/README.md): restart outputs, occupation matrices, and convergence checks.
- [UO₂ supporting records](UO2_support/README.md): result tables, original output archives, reusable method packages, and calculation metadata. The guide gives units and links to the interpretation and coverage notes.

`UO2_high_accuracy_fixed_geometry.csv` contains the historical five-row AFM comparison. The [latest initial reranking results](UO2_support/tables/reranking_latest.csv) and [matched unconstrained AFM comparison](UO2_support/tables/matched_AFM_comparison.csv) are separate tables. Original outputs are in [UO2_support/outputs](UO2_support/outputs/); the [ML package](UO2_support/methods/ml_package.zip) and [occupation generators](UO2_support/methods/occupation_generators.zip) are in `UO2_support/methods/`.

For the UO₂ initial search, `frozen_basins` and `basin_id` identify groups defined by energy and occupation-matrix comparisons; they do not establish local energetic stability. Convergence status is recorded separately from job completion.

Tables for the other oxides were not part of the UO₂ completeness audit.

## Supplementary data tables

- [Note S10: U₄O₉ spin magnetization](SI_Note_S10_U4O9_spin_magnetization.tsv): positive and negative U counts and projected spin-moment sums within each 5f occupation class for the original AFM-like, FM, FiM and C4-reversal calculations. The table also gives the total-cell spin magnetization and the residual after subtracting the summed U projections. Moments are in μB.
- [Note S13: U₂O₅ site occupations](SI_Note_S13_U2O5_site_occupations.tsv): seven occupation eigenvalues per spin channel, projected 5f occupations and spin imbalance, and the local U spin moment for all 32 U sites at the [deposited final structure](../u2o5/optimized_structure/CONTCAR). Eigenvalues are sorted in ascending order within each spin channel. Local moments include all angular-momentum channels in the U PAW projection.

The S13 table gives 4 fractional, 24 5f¹-like and 4 5f²-like sites by counting occupation eigenvalues greater than 0.75 across both spin channels. The fractional sites U2, U3, U6 and U7 each have 2.4005 projected 5f electrons (approximately 2.401). This supersedes the approximately 2.398 value from an earlier geometry in the original SI text.
