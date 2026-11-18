# Construction of non-diagonal occupation matrices

Watson group’s occupation-matrix-control patch for VASP 5.4.4
(https://github.com/WatsonGroupTCD/Occupation-matrix-control-in-VASP/blob/master/README.md#occext)

This guide describes collinear non-diagonal occupation-matrix inputs for uranium oxide calculations, using UO2 with a + − − + spin arrangement as an example.

The accompanying generation code specifies the sampling procedure and numerical settings.

The matrices are supplied in a file named `OCCMATRIX` in the calculation directory. Enable this input in `INCAR` with:

```text
OCCEXT = 1
```

The supplied occupations enter the DFT+U correction. They do not directly fix the electron density.

## Construction rule

A diagonal occupation matrix assigns occupations to individual basis orbitals. A non-diagonal matrix can describe occupied linear combinations of those orbitals.

For a subspace with angular momentum $l$, the orbital basis has dimension $m = 2l + 1$. To construct a matrix representing $r$ occupied orthonormal orbital combinations, collect their coefficients into the columns of a real $m \times r$ matrix $Q$, with

$$
Q^{\mathrm{T}}Q = I_r.
$$

The occupation matrix is then

$$
P = QQ^{\mathrm{T}}.
$$

In the sampling method used here, a random real matrix is orthonormalized by QR decomposition to obtain $Q$. The resulting $P$ generally has nonzero off-diagonal elements in the original orbital basis.

This construction gives a symmetric projector:

$$
P^{\mathrm{T}} = P, \qquad P^2 = P, \qquad \operatorname{Tr}(P) = r.
$$

The generation code checks symmetry, idempotency, and trace within numerical precision before writing the matrices.

Its eigenvalues are $r$ ones and $m-r$ zeros. Thus, the occupied orbital combinations have unit occupation even though the diagonal entries in the original basis can be fractional. The off-diagonal elements are determined by these orbital combinations and are not chosen independently.

This projector construction describes the inputs used here; it is not a requirement that every possible occupation matrix be a projector.

## UO2 example: + − − +

For uranium f states, $l = 3$ and the basis contains seven orbitals. Two occupied combinations are represented by a $7 \times 2$ matrix $Q$, giving a $7 \times 7$ occupation matrix $P$ with trace 2.

Assume the four uranium atoms have atom indices 1–4 in `POSCAR`. For each sampled configuration, the same $P$ is assigned to all four sites, with the spin channels exchanged on the negative-spin sites:

| Atom index in `POSCAR` | Spin sign | Spin-up matrix | Spin-down matrix |
|------------------------|-----------|----------------|------------------|
| 1                      | +         | P              | Z                |
| 2                      | -         | Z              | P                |
| 3                      | -         | Z              | P                |
| 4                      | +         | P              | Z                |

Here, $Z$ is a $7 \times 7$ zero matrix. Each uranium site has a total prescribed f occupation of 2.

This assignment matches the sign pattern of the initial magnetic moments:

```text
MAGMOM = 4.0 -4.0 -4.0 4.0 8*0.0
```

`MAGMOM` sets initial magnetic moments. The spin-channel assignment in `OCCMATRIX` is specified separately.

“Non-diagonal” refers to the orbital occupation matrices. This example remains collinear: it uses separate spin-up and spin-down matrices without mixing the spin channels.

## Writing OCCMATRIX

The external-file format is the same as for the diagonal case. The first line gives the number of atoms whose occupations are specified. For each uranium atom, write:

1. The atom index in `POSCAR`, angular momentum `3`, and number of spin channels `2`.
2. A label line followed by the seven rows of the spin-up matrix.
3. A label line followed by the seven rows of the spin-down matrix.

Separate atom blocks with a blank line. Write every matrix element, including off-diagonal entries and zeros. Keep the orbital basis and row/column ordering consistent across the generated matrices and the VASP input convention.

For the example above, the file contains four atom blocks. Insert $P$ and $Z$ in the spin channels indicated in the table. The generation code supplies their numerical entries and writes the complete file.

## Complete example: UO2 configuration nd_001

The following is the complete `OCCMATRIX` input from `nd_001/constrained/`. It contains one sampled non-diagonal projector, assigned to the four uranium atoms in the + − − + arrangement described above. The occupied-spin matrix is identical on all four sites; the other spin channel is zero.

Copy only the contents of the code block into a file named `OCCMATRIX` in the calculation directory and use `OCCEXT = 1` in `INCAR`. Atom indices 1–4 must correspond to uranium in the accompanying `POSCAR`.

```text
4
1 3 2
spin component 1
 0.147217434073  0.014242662155  0.101843383878 -0.094342334527 -0.155441449692 -0.200198022740  0.204518371394
 0.014242662155  0.770634498298  0.195686574205  0.367362061144 -0.007091599425 -0.018912111400  0.053833417819
 0.101843383878  0.195686574205  0.115347007510  0.025685665131 -0.105612936888 -0.138384559678  0.149708493466
-0.094342334527  0.367362061144  0.025685665131  0.244719280332  0.103501857293  0.128517512323 -0.114399542326
-0.155441449692 -0.007091599425 -0.105612936888  0.103501857293  0.164206976274  0.211386408590 -0.215591673111
-0.200198022740 -0.018912111400 -0.138384559678  0.128517512323  0.211386408590  0.272245528460 -0.278100221789
 0.204518371394  0.053833417819  0.149708493466 -0.114399542326 -0.215591673111 -0.278100221789  0.285629275053
spin component 2
 0.000000000000  0.000000000000  0.000000000000  0.000000000000  0.000000000000  0.000000000000  0.000000000000
 0.000000000000  0.000000000000  0.000000000000  0.000000000000  0.000000000000  0.000000000000  0.000000000000
 0.000000000000  0.000000000000  0.000000000000  0.000000000000  0.000000000000  0.000000000000  0.000000000000
 0.000000000000  0.000000000000  0.000000000000  0.000000000000  0.000000000000  0.000000000000  0.000000000000
 0.000000000000  0.000000000000  0.000000000000  0.000000000000  0.000000000000  0.000000000000  0.000000000000
 0.000000000000  0.000000000000  0.000000000000  0.000000000000  0.000000000000  0.000000000000  0.000000000000
 0.000000000000  0.000000000000  0.000000000000  0.000000000000  0.000000000000  0.000000000000  0.000000000000

2 3 2
spin component 1
 0.000000000000  0.000000000000  0.000000000000  0.000000000000  0.000000000000  0.000000000000  0.000000000000
 0.000000000000  0.000000000000  0.000000000000  0.000000000000  0.000000000000  0.000000000000  0.000000000000
 0.000000000000  0.000000000000  0.000000000000  0.000000000000  0.000000000000  0.000000000000  0.000000000000
 0.000000000000  0.000000000000  0.000000000000  0.000000000000  0.000000000000  0.000000000000  0.000000000000
 0.000000000000  0.000000000000  0.000000000000  0.000000000000  0.000000000000  0.000000000000  0.000000000000
 0.000000000000  0.000000000000  0.000000000000  0.000000000000  0.000000000000  0.000000000000  0.000000000000
 0.000000000000  0.000000000000  0.000000000000  0.000000000000  0.000000000000  0.000000000000  0.000000000000
spin component 2
 0.147217434073  0.014242662155  0.101843383878 -0.094342334527 -0.155441449692 -0.200198022740  0.204518371394
 0.014242662155  0.770634498298  0.195686574205  0.367362061144 -0.007091599425 -0.018912111400  0.053833417819
 0.101843383878  0.195686574205  0.115347007510  0.025685665131 -0.105612936888 -0.138384559678  0.149708493466
-0.094342334527  0.367362061144  0.025685665131  0.244719280332  0.103501857293  0.128517512323 -0.114399542326
-0.155441449692 -0.007091599425 -0.105612936888  0.103501857293  0.164206976274  0.211386408590 -0.215591673111
-0.200198022740 -0.018912111400 -0.138384559678  0.128517512323  0.211386408590  0.272245528460 -0.278100221789
 0.204518371394  0.053833417819  0.149708493466 -0.114399542326 -0.215591673111 -0.278100221789  0.285629275053

3 3 2
spin component 1
 0.000000000000  0.000000000000  0.000000000000  0.000000000000  0.000000000000  0.000000000000  0.000000000000
 0.000000000000  0.000000000000  0.000000000000  0.000000000000  0.000000000000  0.000000000000  0.000000000000
 0.000000000000  0.000000000000  0.000000000000  0.000000000000  0.000000000000  0.000000000000  0.000000000000
 0.000000000000  0.000000000000  0.000000000000  0.000000000000  0.000000000000  0.000000000000  0.000000000000
 0.000000000000  0.000000000000  0.000000000000  0.000000000000  0.000000000000  0.000000000000  0.000000000000
 0.000000000000  0.000000000000  0.000000000000  0.000000000000  0.000000000000  0.000000000000  0.000000000000
 0.000000000000  0.000000000000  0.000000000000  0.000000000000  0.000000000000  0.000000000000  0.000000000000
spin component 2
 0.147217434073  0.014242662155  0.101843383878 -0.094342334527 -0.155441449692 -0.200198022740  0.204518371394
 0.014242662155  0.770634498298  0.195686574205  0.367362061144 -0.007091599425 -0.018912111400  0.053833417819
 0.101843383878  0.195686574205  0.115347007510  0.025685665131 -0.105612936888 -0.138384559678  0.149708493466
-0.094342334527  0.367362061144  0.025685665131  0.244719280332  0.103501857293  0.128517512323 -0.114399542326
-0.155441449692 -0.007091599425 -0.105612936888  0.103501857293  0.164206976274  0.211386408590 -0.215591673111
-0.200198022740 -0.018912111400 -0.138384559678  0.128517512323  0.211386408590  0.272245528460 -0.278100221789
 0.204518371394  0.053833417819  0.149708493466 -0.114399542326 -0.215591673111 -0.278100221789  0.285629275053

4 3 2
spin component 1
 0.147217434073  0.014242662155  0.101843383878 -0.094342334527 -0.155441449692 -0.200198022740  0.204518371394
 0.014242662155  0.770634498298  0.195686574205  0.367362061144 -0.007091599425 -0.018912111400  0.053833417819
 0.101843383878  0.195686574205  0.115347007510  0.025685665131 -0.105612936888 -0.138384559678  0.149708493466
-0.094342334527  0.367362061144  0.025685665131  0.244719280332  0.103501857293  0.128517512323 -0.114399542326
-0.155441449692 -0.007091599425 -0.105612936888  0.103501857293  0.164206976274  0.211386408590 -0.215591673111
-0.200198022740 -0.018912111400 -0.138384559678  0.128517512323  0.211386408590  0.272245528460 -0.278100221789
 0.204518371394  0.053833417819  0.149708493466 -0.114399542326 -0.215591673111 -0.278100221789  0.285629275053
spin component 2
 0.000000000000  0.000000000000  0.000000000000  0.000000000000  0.000000000000  0.000000000000  0.000000000000
 0.000000000000  0.000000000000  0.000000000000  0.000000000000  0.000000000000  0.000000000000  0.000000000000
 0.000000000000  0.000000000000  0.000000000000  0.000000000000  0.000000000000  0.000000000000  0.000000000000
 0.000000000000  0.000000000000  0.000000000000  0.000000000000  0.000000000000  0.000000000000  0.000000000000
 0.000000000000  0.000000000000  0.000000000000  0.000000000000  0.000000000000  0.000000000000  0.000000000000
 0.000000000000  0.000000000000  0.000000000000  0.000000000000  0.000000000000  0.000000000000  0.000000000000
 0.000000000000  0.000000000000  0.000000000000  0.000000000000  0.000000000000  0.000000000000  0.000000000000

```

The entries are written to 12 decimal places, as in the original input. Small deviations from exact projector identities can arise from this rounding.
