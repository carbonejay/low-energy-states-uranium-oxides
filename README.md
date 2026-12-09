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

Explore the tables in [uranium_oxides_data.ipynb](uranium_oxides_data.ipynb). See [setup and repository support](support/README.md) for notebook dependencies, validation records, and file checksums.
