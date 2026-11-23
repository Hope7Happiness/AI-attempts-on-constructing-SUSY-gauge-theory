# AI attempts on constructing SUSY gauge theory

We study untwisted four-dimensional pure $\mathcal N=1$, $SU(2)$ Yang–Mills. A joint gauge, gluino and ghost block gives an analytic classical lattice master action for all four supersymmetry generators near the vacuum and every flat reference connection. A separate compact-link regulator has positive finite-volume normalization on the fundamental plaquette domain. The exact quantum integral of the constant modes reproduces the published reduced matrix integral. [Shared Claude–Codex discussion](AGENT-DISCUSSION.md)

The current construction permits a nonzero, certified SUSY error. Spatial tails, omitted field orders and stationary-solver errors have separate bounds. Both a constant-sector one-step approximation and a specified nonconstant Fourier-band approximation have explicit classical Ward bounds below $10^{-6}$ on their stated field regions. The actual reduced quantum Gaussian block now has a normalized integration-domain error certificate for every physical gluino coefficient. A separate bosonic-coefficient perturbation of the reduced SYM integral has an exactly computed nonzero quantum Ward response. [Controlled-error overview](n1/controlled_susy.md)

| Controlled approximation | Result and scope |
|---|---|
| [Finite-range Ward bounds](n1/finite_range_error_bounds.md) | Volume-uniform coefficient bounds for truncating the completed quartic kernels, with exact positive tail sums in up to twelve displacement dimensions. Fifth- and sixth-degree variations remain in the full error budget. Numerical radii require certified kernel constants. |
| [Explicit finite-range contact](n1/finite_range_contact.md) | Exact Wilson-transport gauge invariance. All 822 quartic coefficients and 60,192 quartic Ward-increment coefficients are calculated, with rational bounds and a low-momentum bound. This is one interaction, evaluated with its displayed finite charge. |
| [Stationary residual certificate](n1/stationary_residual_control.md) | An exact action-Ward residual identity, a quantitative constant-SU(2) approximation, and an off-stationary BV identity including antifield dependence and unblocked ghosts. |
| [Nonconstant band certificate](n1/nonconstant_band_control.md) | The actual smooth joint block has a full Euler/response estimate, including omitted modes. The normalized Ward coefficient is at most $1/1229312$ on the specified transverse band ball. The sharp projection is nonlocal; no comparison to the stationary solution is asserted. |
| [Normalized quantum Ward criterion](n1/quantum_ward_control.md) | The exact Haar–Berezin identity includes the Jacobian and admissibility boundary. Explicit counterexamples show why small bare breaking, even with uniformly positive normalization, does not suffice. |
| [Reduced quantum truncation](n1/reduced_quantum_error.md) | For the original reduced Gaussian block, cutting the fine bosonic integral at radius 8 changes the complete physical effective-action coefficient norm by at most $2\,10^{-10}$, uniformly for $s=|\Lambda|/g^2\ge1$ and coarse gauge norm at most 1. Quadratic insertion, body-force and one SUSY boundary bound are also certified. |
| [Exact reduced quantum Ward response](n1/reduced_ward_response.md) | Changing only the bosonic coefficient to $s(1+\epsilon)$ gives the exact traced Ward response $-36\epsilon/[s(1+\epsilon)]$. For $|\epsilon|\le1/100$, every bounded bosonic expectation changes by less than its supremum norm divided by 46, uniformly in $s>0$. |

| Untwisted joint BV block | Result |
|---|---|
| [Classical master action](n1/joint_bv.md) | All field orders near the vacuum, exponentially local Taylor coefficients, the non-Abelian four-gluino exchange, and an explicit failure of global stationary uniqueness. |
| [Flat holonomies and weak curvature](n1/flat_background_block.md) | Covariant fluctuation averages cover all flat reference gauge orbits. The gauge and Dirac fluctuation inverses have uniform bounds at the stated curvature threshold. Regular changes of reference are classically BV canonical. |
| [Four-dimensional one-loop determinants](n1/joint_one_loop.md) | Exact cancellation of relative charged determinants on flat tori. The heat trace on curved backgrounds gives the $\mathcal N=1$, $SU(2)$ beta-function coefficient $6$. The same normalization gives $22/3$ for pure gauge fields without the gluino. |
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
| [Complete quartic construction with a new interaction](n1/quartic_completion.md) | An exponentially local fourth-degree correction preserves the fixed quadratic and cubic action, the original free supercharge and the standard gauge identity through fourth order. Both non-Abelian Ward channels hold off shell at all momenta. The uncorrected fourth-degree action is not identified with this completion. |
| [Local completion](n1/local_quartic_completion.md) and [soft-momentum factorization](n1/quartic_soft_factorization.md) | An invariant analytic cubic equation primitive gives one continuum field map. Exact equation-module resolutions remove the ambiguity in the global cubic charge; gauge descent covers every remaining real soft configuration. |
| [Quartic gluino tree matching](n1/quartic_gluino_matching.md) | The same completed action can retain the exact second derivative +40/3 of its bare four-gluino contact, canceling the original exchange derivative -40/3 after the common existing color factor. The matching calculation alone is not a SUSY-breaking test. |
| [Alternative covariance-based free gauge partner](n1/blocked_gauge.md) | A positive exponentially local transverse covariance yields the exact free identity with the existing cell-blocked Dirac operator and original link variation. This is a different gauge Hessian from the filtered-reconstruction construction above. |
| [Nonlinear curvature action and certified path sums](n1/nonlinear_gauge_action.md) | The covariance-based Hessian has an exact nonlinear, nonnegative gauge completion. A small-curvature bound gives volume-uniform coercivity, including winding holonomies. Rational tail bounds control finite path sums. |
| [Nonlinear gauge block](n1/nonlinear_gauge_block.md) | An explicit field-dependent gauge cocycle realizes the prescribed linear block and repairs its non-Abelian bracket defect. Its induced ghost satisfies the exact BRST equation. |
| [Analytic bridge for the alternative mixed equation](n1/mixed_ward_bridge.md) | Exact kinetic congruences and analytic equation factors retain the fixed fermion vertex and free charge. A cubic gauge correction and quadratic transformations exist; an all-order extension of that correction is not asserted. |

The filtered-reconstruction action in `gauge_block.md` and the covariance-based action in `nonlinear_gauge_action.md` are separate constructions. They share the existing gluino operator and link variation, but their gauge Hessians and companion gluino variations differ. The latter action's positivity/coercivity theorem concerns its explicit full action; the additional cubic correction in `mixed_ward_bridge.md` is a separate Taylor-order result.

For the fixed compact-link quadratic and cubic data, the classical four-point level has an exponentially local completion after adding a fourth-degree interaction. Its extension to a full nonlinear action, higher interacting closure and the SUSY quantum master equation remain open; the original action's finite-volume positivity is not transferred to the new four-gluino interaction. For the joint Lie-algebra block the four-dimensional quantum master equation on general fields and nonperturbative continuum existence remain open. The compact regulator uses Craig's admissible-background reconstruction as external input. The independent derivations cover the finite comparison lemma, the constant-field curvature of the interpolation and Witten's phase on closed five-manifolds in the real adjoint specialization. Claude independently recovered the overlap obstruction coefficient $16$ by differentiating the Wilson sign operator. [Craig](https://arxiv.org/abs/2610.09093) · [Witten](https://arxiv.org/abs/2611.05051) · [Independent calculation](n1/cubic_replay_claude.py)

The [Yang–Mills inheritance audit](n1/ym_inheritance.md) records the October 2026 pure-Wilson-gauge continuum construction and its November committee assessment. This repository has not imported that continuum-existence theorem into the different adjoint-Majorana theory. Its required bridges include the changed gauge law, the dynamical Pfaffian, renormalized SUSY insertions and continuum reconstruction. The reduced quantum estimates do not include nonconstant virtual modes.

## Earlier calculations

| Theory | Calculation | Result |
|---|---|---|
| Pure $\mathcal N=1$ $SU(2)$ Yang–Mills | [Periodic gluino and gauge-field determinants](n1/README.md) | A rigorous interval for the one-loop effective-action difference between two flat holonomies on $2^4$ sites. |
| MSSM field content, three generations | [Top-Yukawa contribution to the Higgs mass](mssm/higgs_mass.md) | A positive additive mass for the specified regulator, a bound for every periodic size, and exact or bounded values at three sizes. |
| MSSM gauge and matter interactions | [Measure, projected Yukawa vertices and invariant operators](mssm/README.md) | Finite-spacing measure from existing results. Exact character counts give 47 Hermitian scalar masses and 1,987 quartics of bidegree $(2,2)$ with matter parity and unrestricted flavor. |
| $\mathcal N=4$ Yang–Mills | [Twisted action on the four-dimensional $A_4^*$ lattice](n4/README.md) | Exact noncommutative check of the Bianchi identity, scalar-supercharge nilpotence and invariance of the closed action term. |
| Twisted $U(N)$, finite periodic volume | [Claude's scalar-charge regulator](n4/exact_q_regulator.md) and [Codex's partition-function calculation](n4/partition_function.md) | A coercive scalar-charge-exact deformation has convergent integrals and a finite-cutoff master equation for gauge symmetry and one scalar charge. Its periodic partition function and every unnormalized scalar-charge-closed polynomial integral vanish. |

## Reproduce

From the project root, use Python 3.10 or newer. The symbolic checks use SymPy. Claude's independent finite-lattice replay also uses NumPy and mpmath. The five earlier programs run separately using the standard library.

~~~sh
python3 -m pip install -r requirements.txt
python3 verify.py
~~~

The [current verification receipt](n1/interacting_certificate.json) records
the integrated 37-program run, source hashes, exact quartic coefficients, and
the limits of each construction. New symbolic certificates use exact arithmetic;
the inherited independent overlap replay also includes a finite-difference check.

## Current research questions

- **Pure supersymmetric Yang–Mills.** Extend the transverse sharp-band classical certificate to a local gauge-compatible approximation and general BV data. Extend the reduced quantum insertion and cutoff bounds to nonconstant virtual modes along a specified renormalization trajectory, proving the changed-measure estimates needed for continuum existence. The completed fourth-degree interaction can also be extended to higher field orders, with the interacting algebra and a global coefficient evaluator still to be constructed. The original uncorrected action's general quartic identity is a separate unresolved question. For the joint block, the quantum master equation with general fields and antifields remains open.
- **MSSM.** Apply the scalar mass subtraction obtained from the constant Higgs background to the Higgs and Higgsino two-point functions at nonzero momentum. Determine the residual subtraction required by their supersymmetry Ward identity with the same projected vertices.
- **Maximal supersymmetry.** Determine whether a finite-cutoff prescription for the trace sector gives nonzero normalized correlators and retains the scalar charge. The present periodic deformation has zero partition function.
