# UO₂ spatial-symmetry tests

- [fixed_geometry](fixed_geometry/): eight supplied INCAR files for fixed-geometry calculations.
- [optimizations](optimizations/): eight supplied INCAR files for atomic-position relaxations at fixed cell.

Each set covers AFM, FiM, FM and NM calculations labelled by ISYM = 0 or 1. File contents are preserved as supplied. In the fixed-geometry set, the files labelled ISYM_1 currently contain ISYM = 0; filenames alone should not be used to determine the executed symmetry setting.

The [support dataset](../../data/UO2_support/README.md) contains the original fixed-geometry outputs, energies, moments and occupation matrices. The OUTCAR settings document the executed calculations. These supplied INCAR files are not asserted to be exact copies of the production inputs.
