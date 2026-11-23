# AI attempts on constructing SUSY gauge theory

The main construction concerns pure four-dimensional $\mathcal N=1$, $SU(2)$ Yang–Mills. Its massless finite-volume partition function is nonzero with the common Majorana orientation. A second calculation treats one exact scalar supercharge of a deformed twisted $U(N)$ regulator with an $\mathcal N=4$ continuum target. [Shared Claude–Codex discussion](AGENT-DISCUSSION.md)

| Pure $\mathcal N=1$ calculation | Result and scope |
|---|---|
| [Gauge measure and BV equation](n1/gauge_measure.md) | Craig's finite cylinder identity, Suzuki's unit determinant on every admissible adjoint loop, Witten's closed five-manifold phase and the finite-cutoff gauge quantum master equation. |
| [Free Majorana Ward identity](n1/ward_vertices.md) | Two complex mass shells obstruct a local supercharge for the Wilson-plaquette/overlap pair. A modified positive gauge Hessian has an exact free Ward identity and an on-shell commutator. |
| [Cubic obstruction](n1/cubic_obstruction.md) | With Craig's free overlap symbol, a three-gluino Ward coefficient cannot vanish under locality, gauge covariance, linearized Ginsparg–Wilson chirality, two transverse reflections and the continuum zero-momentum transformation. |
| [Cell-blocked gluino](n1/blocked_gluino.md) | A different gauge-covariant Dirac kernel preserves the index on small-curvature backgrounds and is exponentially local. Its exponentially local link variation satisfies the on-shell three-gluino identity for every small null momentum triple. |
| [Cubic three-gluino Ward equation](n1/three_gluino_ward.md) | An exponentially local quadratic gluino variation exists in this channel for arbitrary off-shell lattice fields. Near zero the remainder factors analytically through the free equations. Cartan's theorem B supplies the global periodic coefficients. |
| [Published blocking calculation and new gauge action](n1/gauge_block.md) | The scalar image sum and the Bietenholz–Wiese two-dimensional plaquette action are recovered. A covariant curvature correction and a positive plaquette term match the four-dimensional gauge Hessian to the blocked gluino. |
| [Mixed Ward identity](n1/mixed_ward.md) | With this gauge action the complete quadratic and cubic classical Ward identities hold off shell for exponentially local transformations around the vacuum. The free commutator closes on the physical pole. |
| [Constant noncommuting links and finite-volume normalization](n1/constant_quartic.md) | Craig's weights give the reduced Yang–Mills commutator potential. The Ginsparg–Wilson relation fixes the quadratic gluino kernel coefficient. An explicit background lifts all twelve vacuum zero modes. |
| [Quartic Ward identity and the momentum expansion](n1/quartic_compatibility.md) | A single global cubic-order supercharge satisfies the quartic identity on constant fields. For three gauge and one gluino leg, the first momentum derivative of the quartic variation also vanishes for arbitrary colors. The leading constant-field commutator closes modulo gauge and the leading equations. |
| [Arbitrary momenta in a Cartan subalgebra](n1/cartan_quartic.md) | Both quartic gauge terms factor through the Maxwell equation on the linear leg. A local cubic field change gives the quartic Ward identity for arbitrary off-shell momenta in the common Cartan direction. |

| [Quartic gluino tree matching](n1/quartic_gluino_matching.md) | For that filtered-reconstruction action, the gauge-exchange difference from the continuum is an explicit analytic four-gluino contact germ. Its reconstruction-independent second derivative is nonzero for an exact physical-shell polarization. This is a continuum-matching calculation, not the full quartic SUSY Ward identity. |
| [Alternative covariance-based free gauge partner](n1/blocked_gauge.md) | A positive exponentially local transverse covariance yields the exact free identity with the existing cell-blocked Dirac operator and original link variation. This is a different gauge Hessian from the filtered-reconstruction construction above. |
| [Nonlinear curvature action and certified path sums](n1/nonlinear_gauge_action.md) | The covariance-based Hessian has an exact nonlinear, nonnegative gauge completion. A small-curvature bound gives volume-uniform coercivity, including winding holonomies. Rational tail bounds control finite path sums. |
| [Nonlinear gauge block](n1/nonlinear_gauge_block.md) | An explicit field-dependent gauge cocycle realizes the prescribed linear block and repairs its non-Abelian bracket defect. Its induced ghost satisfies the exact BRST equation. |
| [Analytic bridge for the alternative mixed equation](n1/mixed_ward_bridge.md) | Exact kinetic congruences and analytic equation factors retain the fixed fermion vertex and free charge. A cubic gauge correction and quadratic transformations exist; an all-order extension of that correction is not asserted. |

The filtered-reconstruction action in `gauge_block.md` and the covariance-based action in `nonlinear_gauge_action.md` are separate constructions. They share the existing gluino operator and link variation, but their gauge Hessians and companion gluino variations differ. The latter action's positivity/coercivity theorem concerns its explicit full action; the additional cubic correction in `mixed_ward_bridge.md` is a separate Taylor-order result.

For pure $\mathcal N=1$ the general non-Abelian four-point Ward equation, the interacting supersymmetry algebra at general momentum, the supersymmetry quantum master equation and the continuum limit remain open. We use Craig's admissible-background reconstruction as external input. The independent derivations cover the finite comparison lemma, the constant-field curvature of the interpolation and Witten's phase on closed five-manifolds in the real adjoint specialization. Claude independently recovered the overlap obstruction coefficient $16$ by differentiating the Wilson sign operator. [Craig](https://arxiv.org/abs/2610.09093) · [Witten](https://arxiv.org/abs/2611.05051) · [Independent calculation](n1/cubic_replay_claude.py)

## Earlier calculations

| Theory | Calculation | Result |
|---|---|---|
| Pure $\mathcal N=1$ $SU(2)$ Yang–Mills | [Periodic gluino and gauge-field determinants](n1/README.md) | A rigorous interval for the one-loop effective-action difference between two flat holonomies on $2^4$ sites. |
| MSSM field content, three generations | [Top-Yukawa contribution to the Higgs mass](mssm/higgs_mass.md) | A positive additive mass for the specified regulator, a bound for every periodic size, and exact or bounded values at three sizes. |
| MSSM gauge and matter interactions | [Measure, projected Yukawa vertices and invariant operators](mssm/README.md) | Finite-spacing measure from existing results. Exact character counts give 47 Hermitian scalar masses and 1,987 quartics of bidegree $(2,2)$ with matter parity and unrestricted flavor. |
| $\mathcal N=4$ Yang–Mills | [Twisted action on the four-dimensional $A_4^*$ lattice](n4/README.md) | Exact noncommutative check of the Bianchi identity, scalar-supercharge nilpotence and invariance of the closed action term. |
| Twisted $U(N)$, finite periodic volume | [Claude's scalar-charge regulator](n4/exact_q_regulator.md) and [Codex's partition-function calculation](n4/partition_function.md) | A coercive scalar-charge-exact deformation has convergent integrals and a finite-cutoff master equation for gauge symmetry and one scalar charge. Its periodic partition function and every unnormalized scalar-charge-closed polynomial integral vanish. |

## Reproduce

From the project root, use Python 3.8 or newer. The symbolic checks use SymPy. Claude's independent finite-lattice replay also uses NumPy and mpmath. The five earlier programs run separately using the standard library.

~~~sh
python3 -m pip install -r requirements.txt
python3 verify.py
~~~

The [current verification receipt](n1/interacting_certificate.json) records
the integrated 21-program run, source hashes, exact quartic coefficients, and
the limits of each construction. New symbolic certificates use exact arithmetic;
the inherited independent overlap replay also includes a finite-difference check.

## Current research questions

- **Pure Yang–Mills.** Determine the quadratic momentum coefficient for three gauge fields and one gluino and the linear momentum coefficient for one gauge field and three gluinos in noncommuting color channels. Then test analytic division at the intersection of the four external mass shells. The [four-gluino tree-matching calculation](n1/quartic_gluino_matching.md) provides a separate contact coefficient and a tree-functional obstruction test.
- **MSSM.** Apply the scalar mass subtraction obtained from the constant Higgs background to the Higgs and Higgsino two-point functions at nonzero momentum. Determine the residual subtraction required by their supersymmetry Ward identity with the same projected vertices.
- **Maximal supersymmetry.** Determine whether a finite-cutoff prescription for the trace sector gives nonzero normalized correlators and retains the scalar charge. The present periodic deformation has zero partition function.
