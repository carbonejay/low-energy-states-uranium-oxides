# Effect of crystallographic symmetry on UO₂ electronic states

Eight prepared INCAR files compare ISYM = 0 and ISYM = 1 for AFM, FiM, FM, and NM initializations in a 12-atom UO₂ cell (4 U and 8 O).

| File prefix | ISPIN | Initial U MAGMOM values |
|---|---|---|
| INCAR_AFM | 2 | 2, −2, 2, −2 |
| INCAR_FiM | 2 | 2, −2, −2, −2 |
| INCAR_FM | 2 | 2, 2, 2, 2 |
| INCAR_NM | 1 | Not specified |

The suffix ISYM_0 or ISYM_1 identifies the symmetry setting. The magnetic labels identify the input initialization, not a verified final electronic state.

## Provenance

These files are the author-prepared inputs uploaded on 18 November 2026. They are supplied unchanged. They use ISTART = 0, ICHARG = 2, and NCORE = 4. They are not exact copies of the archived AFM/FM/NM production INCARs, which requested ISTART = 1, ICHARG = 1, NPAR = 4, and GGA = PE. The archived outputs report effective ISTART = 0 and include an incomplete-charge-density warning. The FiM files have not been verified against corresponding production outputs.

Calculation-specific structures, k-point meshes, and output records are not included in this folder.
