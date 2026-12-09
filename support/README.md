# Repository support

The repository root contains the main README and data notebook. Calculation inputs and structures are organized by oxide; shared tables are in `data/`, and analysis code is in `analysis/`.

## Running the notebook

Open [uranium_oxides_data.ipynb](../uranium_oxides_data.ipynb) and run its cells from the repository root, keeping `data/`, `analysis/`, and the oxide folders in place. Saved outputs can be viewed without running the notebook.

The notebook uses NumPy, pandas, Matplotlib, SciPy, and IPython. To install these packages and JupyterLab in your Python environment:

```sh
python -m pip install numpy pandas matplotlib scipy ipython jupyterlab
jupyter lab uranium_oxides_data.ipynb
```

[analysis/requirements.txt](../analysis/requirements.txt) is currently empty and does not install these dependencies or specify package versions. The commands above install the available versions; they do not reproduce a pinned historical environment. Requirements for the archived UO2 ML workflow are documented inside its package in `data/UO2_support/`.

## Validation records and checksums

[data/validation/UO2_VALIDATION.json](../data/validation/UO2_VALIDATION.json) records the earlier UO2 execution checks. Moving this record does not constitute a new scientific validation.

[data/validation/SHA256SUMS.txt](../data/validation/SHA256SUMS.txt) lists SHA-256 hashes of repository files, with paths relative to the repository root. The checksum file itself is excluded. Verify the downloaded files from the repository root:

```sh
# macOS
shasum -a 256 -c data/validation/SHA256SUMS.txt

# Linux
sha256sum -c data/validation/SHA256SUMS.txt
```

## Optional local ignore rules

[gitignore.txt](gitignore.txt) contains rules for Python caches, notebook checkpoints, local environments, and generated files. These rules are stored here to keep the root file list short; Git does not apply them automatically.

For a local Git clone, append them to that clone's exclude file by running this command from the repository root:

```sh
cat support/gitignore.txt >> "$(git rev-parse --git-path info/exclude)"
```

This affects only the local clone and does not change global Git settings. It is not needed when browsing the repository or using a downloaded ZIP.
