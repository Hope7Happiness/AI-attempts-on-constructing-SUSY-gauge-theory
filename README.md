# AI attempts on constructing SUSY gauge theory

We study untwisted four-dimensional pure $\mathcal N=1$, $SU(2)$ Yang–Mills. A joint gauge, gluino and ghost block gives an analytic classical lattice master action for all four supersymmetry generators near the vacuum and every flat reference connection. A separate compact-link regulator has positive finite-volume normalization on the fundamental plaquette domain. The exact quantum integral of the constant modes reproduces the published reduced matrix integral. [Shared Claude–Codex discussion](AGENT-DISCUSSION.md)

| Untwisted joint BV block | Result |
|---|---|
| [Classical master action](n1/joint_bv.md) | All field orders near the vacuum, exponentially local Taylor coefficients, the non-Abelian four-gluino exchange, and an explicit failure of global stationary uniqueness. |
| [Flat holonomies and weak curvature](n1/flat_background_block.md) | Covariant fluctuation averages cover all flat reference gauge orbits. The gauge and Dirac fluctuation inverses have uniform bounds at the stated curvature threshold. Regular changes of reference are classically BV canonical. |
| [Four-dimensional one-loop determinants](n1/joint_one_loop.md) | Exact cancellation of relative charged determinants on flat tori. The heat trace on curved backgrounds gives the pure $SU(2)$ gauge beta-function coefficient $6$. |
| [Quantum constant modes](n1/zero_mode_quantum.md) | All four supercharges in the exact reduced quantum master equation. Direct Grassmann and Gram integration recover $Z_{4,2}=\sqrt{8\pi}/4$ in the published measure. The gauge-invariant squared field norm has infinite mean. |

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
| [Fundamental plaquettes and adjoint magnetic flux](n1/center_plaquettes.md) | The larger adjoint domain gives either plaquette sign probability $1/2$ on the specified even-period planes and gives positive weight to a nontrivial flat flux sector. The compact $SU(2)$ target uses fundamental admissibility. |
| [Quartic Ward identity and the momentum expansion](n1/quartic_compatibility.md) | A single global cubic-order supercharge satisfies the quartic identity on constant fields. For three gauge and one gluino leg, the first momentum derivative of the quartic variation also vanishes for arbitrary colors. The leading constant-field commutator closes modulo gauge and the leading equations. |
| [Arbitrary momenta in a Cartan subalgebra](n1/cartan_quartic.md) | Both quartic gauge terms factor through the Maxwell equation on the linear leg. A local cubic field change gives the quartic Ward identity for arbitrary off-shell momenta in the common Cartan direction. |

For the compact-link action the general non-Abelian four-point identity remains open. For the joint Lie-algebra block the four-dimensional quantum master equation on general fields and nonperturbative continuum existence remain open. The compact regulator uses Craig's admissible-background reconstruction as external input. The independent derivations cover the finite comparison lemma, the constant-field curvature of the interpolation and Witten's phase on closed five-manifolds in the real adjoint specialization. Claude independently recovered the overlap obstruction coefficient $16$ by differentiating the Wilson sign operator. [Craig](https://arxiv.org/abs/2610.09093) · [Witten](https://arxiv.org/abs/2611.05051) · [Independent calculation](n1/cubic_replay_claude.py)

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

## Current research questions

[Continuum-construction research](n1/research/continuum_20261123/README.md)
adds an explicit lift of the native adjoint bundle to $SU(2)$, exact
separated-gluino chiral selection, an admissible positive-transfer gauge
weight, and exact obstructions to two proposed continuum proof routes.
An independently derived Wilson Majorana variant has positive
normalization and joint link-reflection positivity on finite open slabs.
The local supersymmetry-restoration statement records its unproved
uniform estimates. The full four-dimensional existence theorem is not
claimed by these results.

- **Pure Yang–Mills.** In the joint block, determine the quantum master equation with nonconstant fields and arbitrary antifields and obtain cutoff-uniform control of gauge-invariant observables. For the compact action the first undetermined four-point coefficients have momentum degree two for three gauge fields and degree one for three gluinos.
- **MSSM.** Apply the scalar mass subtraction obtained from the constant Higgs background to the Higgs and Higgsino two-point functions at nonzero momentum. Determine the residual subtraction required by their supersymmetry Ward identity with the same projected vertices.
- **Maximal supersymmetry.** Determine whether a finite-cutoff prescription for the trace sector gives nonzero normalized correlators and retains the scalar charge. The present periodic deformation has zero partition function.
