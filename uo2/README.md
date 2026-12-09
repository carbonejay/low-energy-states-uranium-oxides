# UO₂

The UO₂ data deposit includes the initial occupation search, state classification, symmetry comparisons, restart checks, higher-accuracy history, ML sampling, and relaxed structures. 

Open the root [uranium_oxides_data.ipynb](../uranium_oxides_data.ipynb) after downloading the entire repository. Numerical tables for every oxide share `data/`; the UO₂ notebook also recomputes results from deposited matrices and selected original outputs.

- [Symmetry-test inputs](symmetry_tests/): fixed-geometry and fixed-cell optimization inputs.
- [Classification](../data/UO2_classification/README.md): 213 screening calculations, 197 groups, final occupation matrices, symmetry transformations, distances and threshold checks.
- [Restarts](../data/UO2_restarts/README.md): seven first restarts and the final ferri_048 and nd_029 continuations, with convergence status and energy/matrix comparisons.
- [Supporting records](../data/UO2_support/README.md): symmetry tests, all seven initial reranking candidates and their continuations, matched AFM comparisons, fixed/full-cell relaxation records, PAW/version metadata, ML and occupation-generation code packages.

The existing `inputs/` files are examples, not a complete set of exact production inputs. The original constrained/released inputs are archived in the [ML package](../data/UO2_support/methods/ml_package.zip); other production records are in the [supporting output archives](../data/UO2_support/outputs/). The [occupation generators](../data/UO2_support/methods/occupation_generators.zip) construct the initial seed matrices. In particular, the selected full-cell optimization used an 8×8×8 mesh and VASP 6.6.0. The example optimization input and 4×4×4 mesh must not be used as its provenance.

`structures/initial/POSCAR` is the fluorite screening cell with four U and eight O atoms. `structures/optimized/CONTCAR` numerically matches the selected full-cell AFM endpoint. Site indices follow each structure's atom order. One cell contains four UO₂ formula units.

The original CSVs in `seeds/` and `results/` are compatibility copies; the notebook uses the shared `data/` files. The five-row historical AFM higher-accuracy table now has corrected total-magnetization metadata and exact source precision. A [separate table](../data/UO2_support/tables/matched_AFM_comparison.csv) provides the matched unconstrained comparison.

Six of seven latest 4×4×4 restart endpoints and six of seven latest initial 8×8×8 reranking endpoints converged. Their two unconverged AFM endpoints are explicitly marked. Data coverage does not demonstrate stability of every state against orbital perturbations or establish a global minimum.
