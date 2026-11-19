# Historical symmetry-test inputs

The eight saved INCAR files in this directory allow relaxation (NSW=36, IBRION=2, ISIF=3). The associated executed OUTCAR files instead report NSW=0 and IBRION=−1, one ionic step, and unchanged geometry. These historical input files are retained unchanged and must not be described as exact production inputs for a relaxation result.

The [support dataset](../../data/UO2_support/README.md) contains all eight original outputs, energies, moments, final occupation matrices and eigenvalues. It also supplies explicitly reconstructed fixed-geometry cold-start examples. Those examples do not reproduce undistributed wavefunctions and need not converge to identical orbital solutions.
