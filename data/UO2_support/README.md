# UO₂ symmetry, reranking, relaxation, and ML records

This deposit completes the UO₂ data categories described in Supplementary Notes S1–S3 and the UO₂ Results. It records unsuccessful calculations as unsuccessful. Depositing their outputs does not establish convergence, local energetic stability, or a global minimum.

## Read and reproduce

The shared [notebook](../../uranium_oxides_data.ipynb) reads these files and re-parses the deposited outputs. With the repository's requirements installed:

```bash
python analysis/uo2_support.py
```

The script verifies file hashes, reconstructs the tables below, and compares them with the saved CSVs. To save a fresh set, use `--output-dir` followed by a new directory. Output archives are read directly; no extraction or VASP installation is required.

| File | Contents |
|---|---|
| [runs.csv](runs.csv) | All 39 source endpoints, including original attempts and continuations; three energy definitions, convergence residuals, effective settings, forces, stress, and local/cell spin moments. |
| [reranking_latest.csv](reranking_latest.csv) | Latest available endpoint for each of the seven initial candidates selected for higher-accuracy calculations. |
| [matched_AFM_comparison.csv](matched_AFM_comparison.csv) | Five AFM candidates compared without a total-magnetization constraint. |
| [symmetry.csv](symmetry.csv) | Eight symmetry tests summarized as four ISYM=0/1 pairs. |
| [relaxed.csv](relaxed.csv) | Three fixed-cell relaxations and comparisons with their original screening matrices. |
| [sites.csv](sites.csv) | Each site's 14 spin-channel eigenvalues, total/spin occupation traces, eigenvalue count above 0.75, and PAW-projected total spin moment. |
| [occupation_matrices.csv](occupation_matrices.csv) | Final 7×7 matrices for both spin channels on all four U sites in every endpoint. |
| [run_manifest.json](run_manifest.json) | Source directories, archive names, and individual file hashes. |
| [source_hashes.csv](source_hashes.csv) | Flat source-file checksum table. |
| [PAW_and_program_versions.json](PAW_and_program_versions.json) | PAW identifiers and available POTCAR hashes, plus executed VASP versions. No potential contents are distributed. |
| [symmetry_fixed_geometry_examples.zip](symmetry_fixed_geometry_examples.zip) | Explicitly reconstructed cold-start static inputs for the eight symmetry cases. |
| [occupation_generators.zip](occupation_generators.zip) | Portable diagonal/non-diagonal occupation generators, reference projectors, tests, and provenance. |
| [ml_package.zip](ml_package.zip) | ML model/descriptor/selection/analysis code; all 70 prospective projectors and outcomes; initial training data; frozen records; archived constrained/released inputs; requirements and validation records. |

Each `outputs_*.tar.gz` contains the original selected OUTCAR, OSZICAR, inputs, structures and available execution script. `run_manifest.json` specifies which archive contains each record. Each archive is below 10 MB. Source outputs were collected from Jed on 19 November 2026; the full-cell relaxation and its confirming static use the verified local archive collected in October 2026. WAVECAR, CHGCAR, executable binaries, and licensed POTCAR contents are not included.

## Conventions

All cells contain four UO₂ formula units. Energies are eV per cell; multiply a cell-energy difference by 250 for meV/f.u. `energy_free_eV_cell` is VASP TOTEN. Energy without entropy and energy extrapolated to zero smearing are supplied separately. Do not substitute one energy definition for another.

U1–U4 are the first four atoms in the corresponding POSCAR/CONTCAR, in that file's order. Matrices use the real 5f basis and spin-channel order recorded for the initial [classification](../UO2_classification/README.md). Matrix elements have OUTCAR's printed precision. Site spin moments are the total PAW-projected values across angular-momentum channels, not only the f contribution. The residual cell moment includes contributions outside the summed U projections. Eigenvalues are computed from the final printed matrices; the threshold 0.75 describes occupation character, not integer oxidation states.

A positive `scf_converged` requires normal termination, the EDIFF stopping message in the final electronic iteration, and both final energy-change estimates below the executed EDIFF. Normal termination alone is insufficient. `NUPDOWN_effective=-1` denotes no fixed total-spin difference in these outputs; `0` fixes it to zero. Structural convergence is recorded separately.

## Symmetry tests: S1 and Tables S1–S2

All eight executed outputs report NSW=0, IBRION=−1 and one ionic step. Each ISYM pair has identical starting geometry. The saved INCAR files allow relaxation and therefore disagree with the executed OUTCAR settings; the archived bytes have not been rewritten. The reconstructed examples explicitly use static settings and cold initialization. They do not reproduce undistributed starting wavefunctions and are not a guarantee of the same self-consistent orbital solution.

Disabling spatial symmetry lowers the free energy by 0.2322375 meV/f.u. for AFM, 1069.816675 for FM, and 57.5958225 for FiM. The NM difference is −0.0099475 meV/f.u. under this sign convention. Both FiM endpoints retain +−−−. The separate `screening_NM` record gives −107.16469723 eV/cell; its difference from the initial screening AFM minimum is 2398.74787 meV/f.u. It is not the NM calculation from Table S1.

## Initial higher-accuracy comparison: S2

The original seven 8×8×8 attempts and five subsequent continuations are all retained. Six of the seven latest endpoints meet their electronic tolerance; the continued AFM `nd_039` does not. It must not be ranked as a converged minimum. These higher-accuracy continuations are distinct from the [4×4×4 restart checks](../UO2_restarts/README.md). Figure 2b uses the original screening values, not these reranked values.

Some saved reranking INCAR files also disagree with their OUTCAR ionic settings. `runs.csv` reports both. Conclusions about the executed calculation use the OUTCAR settings and ionic-step history.

## AFM comparison across search stages

The legacy five-row table mixed the zero-total-magnetization Round-3 energy (−116.76460711 eV/cell) with unconstrained Round-4 and initial-search energies. Its historical 0.080235 meV/f.u. difference is retained, with corrected constraint metadata and a source-record column. Its previous bytes are preserved in `historical_high_accuracy_table_before_audit.csv`.

The corresponding unconstrained Round-3 endpoint is −116.76466244 eV/cell. Comparing the unconstrained endpoints gives a Round-4 advantage of **0.0664025 meV/f.u.** over that Round-3 candidate and **0.1905175 meV/f.u.** over initial `nd_024`. These small differences have not been established as numerically robust. The dataset distinguishes this matched comparison from the historical mixed comparison; it does not silently change the manuscript.

## Relaxations, Table 3, and Figure 7

The three fixed-cell relaxations start from screening `nd_029`, `ferri_048`, and `fm_043`. They used ISIF=2, EDIFF=10⁻⁶ eV and EDIFFG=−0.01 eV/Å. Their final maximum forces are 0.006400, 0.008146 and 0.000996 eV/Å. FiM and FM are 2.509390 and 5.242560 meV/f.u. above AFM. Their spin patterns and two eigenvalues above 0.75 per U site are retained; full matrix distances are also provided and need not be zero.

The Table 3 AFM geometry is the separate full-cell `opt_V6/confirm` relaxation. Its coordinates and lattice exactly match `uo2/structures/optimized/CONTCAR` numerically (the files differ only in formatting). That relaxation used VASP 6.6.0, 8×8×8 sampling, EDIFF=10⁻⁸ eV and EDIFFG=−0.001 eV/Å. Its maximum force is 0.00001703 eV/Å, and energy without entropy is −116.98920962 eV/cell. The confirming static gives −116.98921002 eV/cell. Do not substitute the static for the relaxation when citing its stopping criterion. All four final U moments are ±2.017 μB and have 5f²-like occupation character. The OMC search outputs use patched VASP 5.4.4; the version difference is recorded rather than hidden.

## ML and occupation-generation packages

Extract `ml_package.zip` into a new directory and follow its `README.md`. `verify_package.py` checks original source and data hashes. `analyze_round4.py` reproduces the 20 paired outcomes and exact statistical tests using only Python's standard library. `run_ml.py` provides descriptors, candidate-selection replay, development analysis, and retrospective evaluation. Full model replay uses the archived numerical environment listed in the package's requirements, separately from the notebook environment. The stored validation reports exact proposal/projector replay for all four rounds; this deposit rechecked its checksums and confirmatory analysis, not the expensive 1,000-permutation evaluation.

The 20,000-projector candidate pool is regenerated by the archived selection code and recorded seed. The package retains the acquisition and novelty settings, all selected/control projectors, training membership, control matches, failure policy, frozen analysis and proposal records, and 1,918 constrained/released input files. All 20 Round-4 pairs were retained. Its target labels use the AFM release protocol with NUPDOWN=0. Removing occupation control did not remove that total-magnetization constraint.

The package documents that Round 1 used novelty matching but did not archive pair identities; explicit paired identities start in Round 2. No Round-1 pair identities have been invented. The exact fixed low-energy cutoff is −116.71968871 eV/cell, rather than its shortened manuscript rendering.
