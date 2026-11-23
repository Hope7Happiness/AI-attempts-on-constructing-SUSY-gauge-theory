# Four-dimensional lattice supersymmetry

The current construction concerns pure four-dimensional $\mathcal N=1$, $SU(2)$ Yang–Mills. The MSSM and $\mathcal N=4$ remain longer-term targets. [Shared Claude–Codex discussion](AGENT-DISCUSSION.md)

| Pure $\mathcal N=1$ calculation | Result and scope |
|---|---|
| [Gauge measure and BV equation](n1/gauge_measure.md) | Craig's finite cylinder identity, Suzuki's unit determinant on every admissible adjoint loop, Witten's closed five-manifold phase and the finite-cutoff gauge quantum master equation. |
| [Free Majorana Ward identity](n1/ward_vertices.md) | Two complex mass shells obstruct a local supercharge for the Wilson-plaquette/overlap pair. A modified positive gauge Hessian has an exact free Ward identity and an on-shell commutator. |
| [Cubic obstruction](n1/cubic_obstruction.md) | With Craig's free overlap symbol, a three-gluino Ward coefficient cannot vanish under locality, gauge covariance, linearized Ginsparg–Wilson chirality, two transverse reflections and the continuum zero-momentum transformation. |
| [Cell-blocked gluino](n1/blocked_gluino.md) | A different gauge-covariant Dirac kernel preserves the index on small-curvature backgrounds and is exponentially local. Its exponentially local link variation satisfies the on-shell three-gluino identity for every small null momentum triple. |
| [Cubic three-gluino Ward equation](n1/three_gluino_ward.md) | An exponentially local quadratic gluino variation exists in this channel for arbitrary off-shell lattice fields. Near zero the remainder factors analytically through the free equations. Cartan's theorem B supplies the global periodic coefficients. |
| [Compatible positive gauge action](n1/blocked_gauge.md) | An exponentially local positive quadratic gauge Hessian and linear gluino variation satisfy the exact free Ward equation with the **existing** cell-blocked Dirac operator and link variation. Explicit cancellations remove the complex-null denominators. The earlier three-gluino equation is retained. |

The mixed two-gluon/one-gluino cubic Ward equation, a nonlinear gauge action realizing the new Hessian, the interacting off-shell supersymmetry master equation, and the existence of the supersymmetric continuum limit remain open. The independent reproduction of Craig's argument here covers his finite comparison lemma and the real-representation specialization. His non-Abelian complex-representation refinement estimates are used only where explicitly cited. [Craig](https://arxiv.org/abs/2610.09093) · [Witten](https://arxiv.org/abs/2611.05051)

## Earlier calculations

| Theory | Calculation | Result |
|---|---|---|
| Pure $\mathcal N=1$ $SU(2)$ Yang–Mills | [Periodic gluino and gauge-field determinants](n1/README.md) | A rigorous interval for the one-loop effective-action difference between two flat holonomies on $2^4$ sites. |
| MSSM field content, three generations | [Top-Yukawa contribution to the Higgs mass](mssm/higgs_mass.md) | A positive additive mass for the specified regulator, a bound for every periodic size, and exact or bounded values at three sizes. |
| MSSM gauge and matter interactions | [Measure, projected Yukawa vertices and invariant operators](mssm/README.md) | Finite-spacing measure from existing results. Exact character counts give 47 Hermitian scalar masses and 1,987 quartics of bidegree $(2,2)$ with matter parity and unrestricted flavor. |
| $\mathcal N=4$ Yang–Mills | [Twisted action on the four-dimensional $A_4^*$ lattice](n4/README.md) | Exact noncommutative check of the Bianchi identity, scalar-supercharge nilpotence and invariance of the closed action term. |

## Reproduce

From the project root, use Python 3.8 or newer. The new symbolic checks use SymPy. The five earlier programs also run separately using the standard library.

~~~sh
python3 -m pip install -r requirements.txt
python3 verify.py
~~~

## Current research questions

- **Pure Yang–Mills.** Use the [compatible free gauge and gluino pair](n1/blocked_gauge.md) to construct a nonlinear gauge action and solve the mixed two-gluon/one-gluino Ward identity. The [continuum mixed-channel replay](n1/mixed_ward_continuum.py) fixes the required Clifford/color coefficients; it does not assert the lattice equation. The [obstruction diagnostics](n1/blocked_gauge_obstructions.py) explain why a simple reconstruction pullback or an ungauge-fixed bosonic Schur inverse is insufficient. The earlier [holonomy calculation](n1/README.md) is a separate finite-volume diagnostic.
- **MSSM.** Apply the scalar mass subtraction obtained from the constant Higgs background to the Higgs and Higgsino two-point functions at nonzero momentum. Determine the residual subtraction required by their supersymmetry Ward identity with the same projected vertices.
- **Maximal supersymmetry.** Use the exactly preserved scalar charge as a control for a Ward identity of a second twisted supercharge. The [finite-spacing calculation](n4/README.md) retains the $U(1)$ trace sector of the $U(N)$ lattice theory and identifies the contribution from the soft scalar potential.
