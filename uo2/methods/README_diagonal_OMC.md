# Construction of diagonal occupation matrices

Watson group’s occupation-matrix-control patch for VASP 5.4.4
(https://github.com/WatsonGroupTCD/Occupation-matrix-control-in-VASP/blob/master/README.md#occext)

This guide describes collinear diagonal occupation-matrix inputs for uranium oxide calculations, using UO2 with a + − − + spin arrangement as an example.

The input is supplied through a file named `OCCMATRIX` in the calculation directory. Enable it in `INCAR` using the tag: `OCCEXT = 1`

The supplied matrices specify the occupations used in the DFT+U correction. They do not directly fix the electron density.

## Construction rule

For an orbital subspace with angular momentum l, construct one (2l + 1) × (2l + 1) matrix for each of the two spin channels. Choose the occupations of the basis orbitals and place them on the diagonal. Set every off-diagonal element to zero.

The sum of the diagonal entries across both spin channels gives the prescribed occupation of that atom’s selected subspace. The orbital choices and spin-channel assignments must both be specified: a spin pattern alone does not define the matrices.

Matrix indices refer to the orbital basis used by VASP and the patch. The patch defines orbital occupations relative to the structure’s Cartesian coordinates. The numerical example below identifies orbitals by their positions in that basis, without assigning additional orbital labels.

## UO2 example: + − − +

The example assumes a 12-atom `POSCAR` containing four uranium atoms followed by eight oxygen atoms. Uranium atoms therefore have indices 1–4. The f subspace has l = 3, giving a 7 × 7 matrix per spin channel.

Choose the first two f-basis entries to have occupation 1 in the occupied spin channel:

```text
D = diag(1, 1, 0, 0, 0, 0, 0)
Z = a 7 × 7 zero matrix
```

Assign these matrices as follows:

| Atom index in `POSCAR` | Spin sign | Spin-up matrix | Spin-down matrix |
|------------------------|-----------|----------------|------------------|
| 1                      | +         | D              | Z                |
| 2                      | -         | Z              | D                |
| 3                      | -         | Z              | D                |
| 4                      | +         | D              | Z                |

Each uranium atom has a prescribed f occupation of 2. Atoms 2 and 3 use the same orbital occupations as atoms 1 and 4, with the spin channels exchanged. The total prescribed spin-up and spin-down occupations are equal across the four uranium sites.

This assignment matches the sign pattern of the initial magnetic moments:

```text
MAGMOM = 4.0 -4.0 -4.0 4.0 8*0.0
```

`MAGMOM` sets initial magnetic moments; it does not automatically assign the spin channels in `OCCMATRIX`. Those channels are specified explicitly in the file.

## `OCCMATRIX` format

The first line gives the number of atoms whose matrices are supplied. Each atom block contains:

1. The atom index in `POSCAR`, angular momentum, and number of spin channels. For this example, `1 3 2` means atom 1, f orbitals, and two spin channels.
2. A label line followed by seven rows for the spin-up matrix.
3. A label line followed by seven rows for the spin-down matrix.

Separate successive atom blocks with a blank line. The label lines are comments in this format; the order of the matrix blocks determines the spin-channel assignment. Oxygen atoms are omitted because this example specifies occupation control only for uranium f states.

The complete file for this example is:

```text
4
1 3 2
spin component 1
1 0 0 0 0 0 0
0 1 0 0 0 0 0
0 0 0 0 0 0 0
0 0 0 0 0 0 0
0 0 0 0 0 0 0
0 0 0 0 0 0 0
0 0 0 0 0 0 0
spin component 2
0 0 0 0 0 0 0
0 0 0 0 0 0 0
0 0 0 0 0 0 0
0 0 0 0 0 0 0
0 0 0 0 0 0 0
0 0 0 0 0 0 0
0 0 0 0 0 0 0

2 3 2
spin component 1
0 0 0 0 0 0 0
0 0 0 0 0 0 0
0 0 0 0 0 0 0
0 0 0 0 0 0 0
0 0 0 0 0 0 0
0 0 0 0 0 0 0
0 0 0 0 0 0 0
spin component 2
1 0 0 0 0 0 0
0 1 0 0 0 0 0
0 0 0 0 0 0 0
0 0 0 0 0 0 0
0 0 0 0 0 0 0
0 0 0 0 0 0 0
0 0 0 0 0 0 0

3 3 2
spin component 1
0 0 0 0 0 0 0
0 0 0 0 0 0 0
0 0 0 0 0 0 0
0 0 0 0 0 0 0
0 0 0 0 0 0 0
0 0 0 0 0 0 0
0 0 0 0 0 0 0
spin component 2
1 0 0 0 0 0 0
0 1 0 0 0 0 0
0 0 0 0 0 0 0
0 0 0 0 0 0 0
0 0 0 0 0 0 0
0 0 0 0 0 0 0
0 0 0 0 0 0 0

4 3 2
spin component 1
1 0 0 0 0 0 0
0 1 0 0 0 0 0
0 0 0 0 0 0 0
0 0 0 0 0 0 0
0 0 0 0 0 0 0
0 0 0 0 0 0 0
0 0 0 0 0 0 0
spin component 2
0 0 0 0 0 0 0
0 0 0 0 0 0 0
0 0 0 0 0 0 0
0 0 0 0 0 0 0
0 0 0 0 0 0 0
0 0 0 0 0 0 0
0 0 0 0 0 0 0

```

Save the contents of this block as `OCCMATRIX`, without the Markdown fences, alongside the `INCAR` containing `OCCEXT = 1`.

## Generating other diagonal inputs

To change the orbital configuration, change the selected diagonal entries and their occupations. To change the collinear spin arrangement while keeping the same orbital configuration, exchange the spin-up and spin-down matrices on the required sites. If sites have different orbital configurations, construct their matrices separately.

For another oxide, use the appropriate angular momentum, matrix size, atom indices, and occupations. Each configuration must identify these choices explicitly so its input can be reconstructed. The first-two-orbitals choice above is a worked example, not a specification of every configuration used in a study.
