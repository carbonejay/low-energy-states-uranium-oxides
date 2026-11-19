# UO₂ restart checks

Seven initial 4×4×4 screening endpoints were restarted at the same fixed U₄O₈ geometry with EDIFF tightened from 10⁻⁶ to 10⁻⁸ eV. Two of these runs were subsequently continued from their saved WAVECARs. The nine output records were retrieved from Jed and checked on 19 November 2026.

## Results

The [latest endpoint table](latest.csv) has one row per selected screening state, using the continuation for `ferri_048` and `nd_029`. The [attempt history](attempts.csv) retains all seven first restarts and both continuations.

Six of the seven latest endpoints meet the electronic convergence criterion. The final AFM `nd_029` continuation does not: it reached 800/800 steps with total- and band-energy changes of 1.480064×10⁻⁶ and −3.718896×10⁻⁷ eV. Its last energy and matrix are reported as an unconverged endpoint. Its first restart had met EDIFF at step 800, and OUTCAR explicitly reports that stopping condition; the continuation nevertheless evolved further and did not reconverge. Slurm reports COMPLETED for all nine jobs, which does not establish electronic convergence.

The FiM `ferri_048` continuation converged in 1,130/1,600 steps. Relative to its original screening endpoint, its electronic free energy decreased by 0.719435 meV per formula unit and its symmetry-reduced matrix RMS changed by 0.01732541. FM `fm_043` also converged to an endpoint beyond the original energy and matrix tolerances. The FM close pair remains separated by 2.00087 meV per cell (0.5002175 meV/f.u.). The FiM close pair agrees within both tolerances; these two screening endpoints already belonged to the same original group.

All nine attempts retain their branch's projected U spin-sign pattern. The AFM calculations retain NUPDOWN = 0; FiM and FM have no imposed total-magnetization constraint. None of these runs imposes occupation-matrix control. No orbital perturbation tests are included. These selected restart checks do not validate every screening group as a local energy minimum or replace the original 197-group screening classification.

## Files and reproduction

| File | Contents |
|---|---|
| `latest.csv` | Seven latest endpoints, convergence status, energies, moments and differences from screening. |
| `attempts.csv` | All nine attempts, including intermediate checkpoints and changes from the preceding stage. |
| `pairs.csv` | Energy and matrix separation of the FM and FiM close pairs before and after restart. |
| `final_occupation_matrices.csv` | 72 site/spin rows containing all 49 final matrix entries for the nine attempts. |
| `distances_to_screen.csv` | All 639 comparisons between the nine attempts and their 71 original same-branch endpoints. |
| `raw_outputs.tar.gz` | Original OUTCAR, OSZICAR, INCAR, POSCAR, KPOINTS, job scripts, job receipts, stdout and available parent records, arranged by stage/branch/seed. |
| `run_manifest.json` | Exact source directories, job IDs, parent/checkpoint relationships and available starting-file hashes. |
| `accounting.json` | Terminal Slurm records, including elapsed times and exit codes. |
| `source_hashes.csv` | SHA-256 hashes of every file inside the output archive. |
| `provenance.json` | Verification date, archive checksum, units and comparison thresholds. |

Run the [shared notebook](../../uranium_oxides_data.ipynb), or from the repository root:

```bash
python analysis/uo2_restarts.py
```

The [analysis code](../../analysis/uo2_restarts.py) parses the deposited outputs, checks OUTCAR against OSZICAR, extracts final U matrices and moments, recomputes symmetry-reduced distances against the [original screening matrices](../UO2_classification/README.md), and verifies every supplied result table. A new directory can receive regenerated tables with `--output-dir reproduced/UO2_restarts`.

## Conventions

Energy differences use electronic free energy TOTEN and are signed restart/continuation minus reference. One U₄O₈ cell contains four UO₂ formula units. The sigma→0 energy is retained in a separate column. A classification match requires both |ΔTOTEN| ≤ 10⁻⁴ eV/cell and symmetry-reduced matrix RMS ≤ 10⁻³. `within_screen_thresholds` describes this numerical comparison; `reproduces_screen_converged` additionally requires electronic convergence. Values for unconverged attempts are diagnostic only.

The RMS uses all 392 entries (4 U × 2 spin channels × 7 × 7), with the original branch-specific symmetry operations and spin-reversal convention. U1–U4 follow the deposited POSCAR ordering. Matrix entries retain the four-decimal precision printed by VASP. U spin moments are the total PAW-projected spin moments summed over angular channels, in μB; cell magnetization is the spin-density value printed in OSZICAR. FERRI denotes FiM.

First FM restarts used WAVECAR (ISTART = 1, ICHARG = 0); first FiM and AFM restarts used CHGCAR (ISTART = 0, ICHARG = 1). Both continuations used WAVECAR. Starting-file read messages are checked in stdout. The archive does not include the large WAVECAR/CHGCAR checkpoint files or licensed POTCAR contents. Their recorded hashes identify the inputs but do not substitute for those files if rerunning VASP.
