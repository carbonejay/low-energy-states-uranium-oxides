# Repository support

The repository root contains the main README and data notebook. Calculation inputs and structures are organized by oxide; shared tables are in `data/`, and analysis code is in `analysis/`.

## Running the notebook

Open [uranium_oxides_data.ipynb](../uranium_oxides_data.ipynb) and run its cells from the repository root, keeping `data/`, `analysis/`, and the oxide folders in place. Saved outputs can be viewed without running the notebook.

The notebook uses NumPy, pandas, Matplotlib, SciPy, and IPython. To install these packages and JupyterLab in your Python environment:

```sh
python -m pip install numpy pandas matplotlib scipy ipython jupyterlab
jupyter lab uranium_oxides_data.ipynb
```

[analysis/requirements.txt](../analysis/requirements.txt) is currently empty and does not install these dependencies or specify package versions. The commands above install the available versions; they do not reproduce a pinned historical environment. Requirements for the archived UO₂ ML workflow are documented inside [ml_package.zip](../data/UO2_support/methods/ml_package.zip). Extract the package intact and use its README and requirements separately from the notebook environment.

## Execution record

[UO2_VALIDATION.json](UO2_VALIDATION.json) records the earlier UO2 execution checks. Scientific results and their qualifications are documented with the [UO2 supporting records](../data/UO2_support/README.md).

## Optional local ignore rules

[gitignore.txt](gitignore.txt) contains rules for Python caches, notebook checkpoints, local environments, and generated files. These rules are stored here to keep the root file list short; Git does not apply them automatically.

For a local Git clone, append them to that clone's exclude file by running this command from the repository root:

```sh
cat support/gitignore.txt >> "$(git rev-parse --git-path info/exclude)"
```

This affects only the local clone and does not change global Git settings. It is not needed when browsing the repository or using a downloaded ZIP.
