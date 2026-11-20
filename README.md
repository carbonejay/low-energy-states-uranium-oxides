# Low-energy electronic and magnetic states in uranium oxides

DFT+_U_ calculations of uranium oxides can converge to different electronic states depending on the initial orbital occupations and magnetic configuration. This study combines systematic occupation-matrix searches with machine-learning-guided sampling to explore low-energy solutions. Structural relaxation and analyses of orbital occupations, local magnetic moments, charge densities, and electronic spectra characterize the resulting states and their uranium-site differentiation.

**arxiv preprint:** coming_soon :)

This repository contains the calculation inputs, initial and optimized structures, search results, and analysis codes supporting the study. Numerical tables are collected in the shared [data directory](data/README.md), while calculation inputs and structures remain organized by oxide.

**inputs:** Input files for occupation-matrix searches, symmetry tests, structural relaxations, and static electronic-structure calculations.

**structures:** Initial and optimized atomic structures.

**seeds:** Diagonal occupation-matrix seeds and non-diagonal projector definitions.

**results:** Electronic-state classifications, relative energies, magnetic properties, and search and validation datasets.

**methods:** Workflow documentation, occupation-matrix construction examples, and analysis codes.

The repository is being assembled. Each oxide’s README describes the available files and identifies any records still to be added.

## Explore the data

Open [uranium_oxides_data.ipynb](uranium_oxides_data.ipynb) to view the supplied tables and analyses. Saved outputs can be viewed on GitHub. To rerun the notebook, download or clone the whole repository so that the notebook, `data/` and `analysis/` remain together.

With Python 3.12, install the tested dependencies and open the notebook in JupyterLab:

```bash
python -m pip install -r requirements.txt
python -m pip install jupyterlab
jupyter lab uranium_oxides_data.ipynb
```

The [UO₂ classification files](data/UO2_classification/README.md) include the final occupation matrices, symmetry transformations, all 7,455 pairwise distances and threshold-sensitivity data. The notebook and [standalone classification code](analysis/uo2_classification.py) reproduce 65 AFM, 66 FiM and 66 FM groups from 213 screening calculations.

The notebook also displays supplied U₃O₈, U₃O₇ and U₂O₅ tables. Those datasets have not yet received the same completeness audit. No U₄O₉ tables are included. The UO₂ deposit now includes those records; see its [coverage map and remaining scientific qualifications](uo2/COMPLETENESS.md).

The shared `data/` directory is the notebook's source of numerical tables. The original UO₂ CSV copies in `uo2/seeds/` and `uo2/results/` are retained for compatibility and are identical to the corresponding `data/UO2_*.csv` files at this upload.

The [UO₂ restart checks](data/UO2_restarts/README.md) include seven restarts and two continuations, their original output records, and [code to recompute the comparisons](analysis/uo2_restarts.py). The notebook reports all attempts and clearly marks the unconverged final AFM endpoint.

The [UO₂ supporting records](data/UO2_support/README.md) complete its symmetry, reranking, relaxation and ML data categories. The deposit exposes unresolved convergence and protocol differences; it does not treat every archived endpoint as a converged minimum. The manuscript itself was not edited.

The [UO₂ symmetry-test inputs](uo2/symmetry_tests/README.md) are organized into fixed-geometry calculations and fixed-cell optimizations.
