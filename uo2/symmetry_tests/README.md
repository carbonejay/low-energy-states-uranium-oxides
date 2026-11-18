# Effect of crystallographic symmetry on UO₂ electronic states

Eight prepared INCAR files compare ISYM = 0 and ISYM = 1 for AFM, FiM, FM, and NM initializations in a 12-atom UO₂ cell (4 U and 8 O).

| File prefix | ISPIN | Initial U MAGMOM values |
|---|---|---|
| INCAR_AFM | 2 | 2, −2, 2, −2 |
| INCAR_FiM | 2 | 2, −2, −2, −2 |
| INCAR_FM | 2 | 2, 2, 2, 2 |
| INCAR_NM | 1 | N/A |

The suffix ISYM_0 or ISYM_1 identifies the symmetry setting. The magnetic labels identify the input initialization, not a verified final electronic state.

**KPOINTS**

Automatic mesh 
0            
Gamma
 4 4 4    
0.0 0.0 0.0


