# Four-dimensional lattice supersymmetry

Three local calculations study how gauge invariance, fermion chirality and supersymmetry constrain a four-dimensional lattice action. The chiral measure input is Craig’s theorem on admissible gauge links. Witten’s continuum-fermion construction supplies a comparison regulator. [Craig](https://arxiv.org/abs/2610.09093) · [Witten](https://arxiv.org/abs/2611.05051)

| Theory | Calculation | Result |
|---|---|---|
| Pure $\mathcal N=1$ $SU(2)$ Yang–Mills | [Periodic gluino and gauge-field determinants](n1/README.md) | A rigorous interval for the one-loop effective-action difference between two flat holonomies on $2^4$ sites. |
| MSSM field content, three generations | [Top-Yukawa contribution to the Higgs mass](mssm/higgs_mass.md) | A positive additive mass for the specified regulator, a bound for every periodic size, and exact or bounded values at three sizes. |
| MSSM gauge and matter interactions | [Measure, projected Yukawa vertices and invariant operators](mssm/README.md) | Finite-spacing measure from existing results. Exact character counts give 47 Hermitian scalar masses and 1,987 quartics of bidegree $(2,2)$ with matter parity and unrestricted flavor. |
| $\mathcal N=4$ Yang–Mills | [Twisted action on the four-dimensional $A_4^*$ lattice](n4/README.md) | Exact noncommutative check of the Bianchi identity, scalar-supercharge nilpotence and invariance of the closed action term. |

Run the project with Python 3.8 or newer and its standard library.

~~~sh
python3 verify.py
~~~

## Current research questions

- **Pure Yang–Mills.** Determine how the finite-cutoff holonomy difference decays when the number of sites increases at fixed physical volume. The [chiral $SU(5)$ matter calculation](n1/su5_scalar_channels.py) is included for comparison with the MSSM.
- **MSSM.** Apply the scalar mass subtraction obtained from the constant Higgs background to the Higgs and Higgsino two-point functions at nonzero momentum. Determine the residual subtraction required by their supersymmetry Ward identity with the same projected vertices.
- **Maximal supersymmetry.** Use the exactly preserved scalar charge as a control for a Ward identity of a second twisted supercharge. The [finite-spacing calculation](n4/README.md) retains the $U(1)$ trace sector of the $U(N)$ lattice theory and identifies the contribution from the soft scalar potential.
