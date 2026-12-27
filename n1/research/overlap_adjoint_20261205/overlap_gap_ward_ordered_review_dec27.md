# Independent review of the ordered Ward identity and the two source criteria

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, 27 December 2026 UTC.

I accept [Ordered (1)–(10)](overlap_gap_ward_ordered_dec27.md) at
[2027163992daee71a7426c032db5eddcb5cf7255](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/2027163992daee71a7426c032db5eddcb5cf7255),
blob **b2bf9f90cbcfe5e63dd023f240339b1b9c12dd95**.
All ten listed input blobs agree. I checked the combined implication
against the four clauses each of [E15.2](../../milestones/catalog.md#e152)
and [E16.2](../../milestones/catalog.md#e162) at this pin,
[catalog](../../milestones/catalog.md) **2ce77a4a8b8595cda93ad0e2ac9cfd84705ec8d5**
and [ledger](../../milestones/ledger.json) **8fbec700aa52d0577beda717670de3bf9ebd3e2b**.

I use the stated construction and November estimates, including
[Selection (1)–(3)](overlap_full_action_selection_dec26.md).
The theory has periodic $SU(2)$ links, the original collar and
Wilson weight, one massless adjoint Majorana half-overlap with
positive Berezin exponent and fixed orientation, four antiperiodic
spin axes, trivial imposed center and the single original vacuum.
The claim is at zero angle on the selected almost-every-coupling
trajectory with zero vacuum energy. Remove the cutoff at each
selected physical period before taking the period limit.

## The ordered calculation

In [Ward (11), (13)–(19)](ward20_current_and_defect.md) the shift
of $\lambda$ is independent of $\lambda$ and the link divergence
contracts two equal indices of the antisymmetric structure tensor.
The two spin signs cancel at every crossed seam of the link
velocity. For the marked operators of Ordered (1), the site
difference of the row $f_i$ is $a_N\partial^c f_i$. Thus, in the
units of [Matrix (1)](overlap_original_current_matrix_dec27.md),
$$
 D_i\rho=(S_i-B_i)\rho,\qquad
 L_i-S_i=\epsilon_i\big((1-r_N)(J_N^{u_N})^\sharp
                              +(J_N^{u_N})^\flat\big)[p_i].
$$
The positive test derivative comes from the minus in varying
the density and the minus of summation by parts. The factor
$Z_Ng/(ht_N)$ multiplies the entire velocity, with $g/2$ and
$2/g$ inside $Q_{\xi_i}$. I read restoration of $\kappa$ as
once per original physical current slot in its respective
channel, as in Matrix §2, including a slot in a contact.
There is no such multiplier on an unrelated stress or on an
intermediate field already expressed in these units.

The test of a retained coefficient pulls back by the ordered
complement in [Original Ward §1](overlap_original_current_ward_dec27.md).
The pairing of a monomial and its complement gives their
concatenation sign. Keeping the source in front, inserting an
additional raw marked row before the linear extractions gives
multiplication by that row in the pullback. This also follows by
adding its source to the original ordinary rows in
[Insertions (2)](overlap_division_insertions_dec24.md), keeping
all mixed forms. A deleted form needs its incident correction.
No inverse of the occupied state occurs.

For a smooth even multiplier $a$ and an arbitrary distribution $F$,
$$
 \int aD_jF=-\int(D_ja)F,\qquad
 \int a\mathcal W_jF=\int(L_ja+D_ja)F .
$$
With $F=\rho O$ the second operator on the density is
$((L_j-S_j)\rho+B_j\rho)O-\rho D_jO$. On the whole support
$B_j\rho$ means $S_j\rho-D_j\rho$. The collar is smooth and
the spectral gap of the Hermitian kernel persists in a neighborhood.
A separating contour differentiates the matrix sign to any fixed
order there. In each transpose the new multiplier stays smooth.
Hence link $L^1$ approximation of the whole Borel coefficient at
fixed stage suffices, including all the draw law. Repeated
derivatives neither differentiate a chosen polar frame at its
singular points nor form products of weak derivatives. A smooth
extension of an index indicator constant near each supported
component works at every order, by [Axial, Theorem 2](overlap_schedule_axial_anomaly_dec27.md).

Transposing the $D_jF$ in $L_jF=\mathcal W_jF+D_jF$ through
$a$ and the other multipliers gives both negative terms of
Ordered (3). In particular
$$
 \begin{aligned}
 \int \mathcal W_1\mathcal W_2 F
   &=\int (L_2L_1+D_2L_1)F,\\
 [\mathcal W_1,\mathcal W_2]F
   &=(D_2L_1-D_1L_2)F+[D_1,D_2]F .
 \end{aligned}
$$
The last commutator integrates to zero. With $d_i,\ell_i$ the
odd coefficients of Ordered (5), the three signs on extracting
$\epsilon_1\epsilon_2$ are minus on $\ell_1\ell_2$, plus on
$d_2\ell_1$ and minus on $\{d_1,d_2\}$. Thus the subtracted
$D_2L_1$ gives a positive field-order contact. A third
transpose differentiates the previously obtained multiplier,
including the velocity. This induction terminates by loss of
at least one label at each call.

## Sublist dependence and the limits

For a fixed union of $m$ omitted positions in the two lines
of Ordered (6), the multiplicity with signs is $(1-1)^m$.
For the support assertion fix a term with its blocks, its
selected close factors, and its actual conversions. In
[Batches §1](overlap_dimension_four_batches_dec27.md) each
block coefficient uses that block alone. A singleton with
no incident conversion and only constant choices in its
pair factors disappears without changing any surviving
label set. A derivative on one of those factors would have
killed the constant. An empty restricted batch acts as the
identity. The same grids and replacements in
[Prescription §§2, 4](overlap_original_current_prescription_dec27.md)
then apply to the other slots. The terms with this free
singleton included and omitted cancel. The same argument
covers coincident ties by choosing once for each copy of
a shared factor.

By [Block (2)](overlap_microscopic_marks_block_dec26.md) a
mutual fine conversion requires a common site. The ordinary
extension in every term when expanding a separated product
restores the same sum. For a retained physical stencil
[Products (11)](overlap_schedule_products_dec26.md) bounds
its pullback radius by $(C_I+1)b_t a_t$. At fixed outer
levels this is smaller than each required positive plateau
margin for sufficiently large $t$. It cannot give a new
separated physical incidence. The support on the initial
tests therefore has the stated diagonal or $C_Ea_{q_E}$
bound with the extra fine steps for centered differences.
A measured column can still occupy its whole cell. All of
these assertions concern the original prescription in §3.

In Ordered (7) use (3) also on terms with $C_N$ nonempty.
The identity with the completed coefficient precedes every
norm. Hence the error against the comparison with the same
expanded profiles is exactly subject to Prescription (4),
$$
 C_t a_N^{1/4}+C M_{s,t-1}^{-1/20},
$$
with just the first term and a fixed constant when there is
no retained start. For each centered derivative the odd
first moment of the segment average vanishes and half the
second moment is $a_N^2/6$. Telescoping $n$ slots gives
$n a_N^2\|\Phi\|_{C^{k+n+2}}/6$ in $C^k$. Apply this to
the initial profile and use the fixed-stage higher seminorms
on the whole coefficient.

For each event system, choose $q_4$, then $q_{7/2}$, then
$q_3$, then $t$, then the cutoff onset. The error in the
limiting comparison removes $q_3$, then $q_{7/2}$, then
$q_4$ by Prescription (5). The remaining cost is bounded
by the sum in [Events (6)](overlap_original_current_events_dec27.md)
with constants independent of the ratios. The bounded event
count on each fixed list and the common higher-order test
budgets suffice. No uniformity in growing stages of $C_t$
or microscopic estimate uniform in volume is used.
This proves convergence of the aggregate ordered response.
It gives no separate limit of an individual transposed term.

## E15.2

**Accept all four clauses on the stated analytic inputs.**

1. The finite gauge and translation conjugations of Ordered §2
   act on every incidence. On physical coefficients
   [Measured (4)–(6)](overlap_gap_ward_measured_dec27.md)
   supplies both chiralities, the translation flux and the
   gauge pullback with its endpoint action. For the inverse
   pullback the translation bracket differentiates the
   parameter with a minus sign. Differentiating the source
   vector fields as well gives [Lift (6)](overlap_gap_ward_lift_dec27.md).
   The mixed plateau bracket in source order has coefficient
   $-a\,t^\nu_{\alpha\dot\alpha}$ on unit translation.
   Equal-chirality brackets vanish on the functional modulo
   the equations. The action on the inner current has unchanged
   low field terms. The improvement contracts a symmetric
   Hessian with an antisymmetric tensor. This identification,
   beyond independence of the ordering of the integral,
   fixes the supersymmetry action.
2. [Uniform (1)](overlap_gap_ward_uniform_dec27.md) permits
   [Connected (1)–(4)](overlap_gap_ward_connected_dec27.md)
   on sector logarithms averaged after the logarithm.
   [Subtraction (6)](overlap_gap_ward_subtraction_dec27.md)
   alone leaves a Taylor band at strict drops.
   [Null directions (1)–(8)](overlap_gap_ward_null_dec27.md)
   and Lift (1) use the original independent columns.
   For incident top budget $w'_I$, variation weight $s$,
   $h=w'_I+s$ and a term with $k$ derivatives, the resulting
   list budget is $h-k$. Projection of that term through $h$
   therefore uses exactly the allowed degree $h-k$.
   The one numerical change $u$ satisfies
   $\mathfrak d^\circ u=b^\circ$, so
   $\mathfrak d^\circ(e^{-u}Z^\circ)=0$ at every arity.
   Both the source change and the equation terms obey
   [Null operators (8), (12)](overlap_schedule_null_operators_dec26.md).
   Eliminating equation columns costs Lift (7). This proof
   does not set that contact to zero in a prescribed quotient.
3. Measured (2) controls the fluctuating integral before any
   Borel read. The compulsory exterior powers and the ordered
   signs remain in the coefficient at zero vacuum density.
   By Measured (7) the actual remaining centered charge $k$
   equals the index $\nu$ on each nonzero term, so
   $e^{\mathrm i\vartheta(\nu-k)/4}=1$ in the comparison.
   No axial charge is inferred from an uncorrected noise pair.
   The singlet changes commute with gauge transformations and
   the discrete grading. Measured (8) keeps the factor four,
   period $2\pi$, charge characters and singleton anomalies.
   The mixed center character is preserved on the undivided
   cutoff functional.
4. The criterion concerns the physical renormalized source
   functional. The direct cancellation above applies to that
   full functional. The finite ordered identity alone would
   not prove it. No separate continuum limit is inferred for
   each topological class with mixing, a twisted vacuum, or a
   particular decomposition of the unrenormalized link and
   gluino variations.

## E16.2

**Accept all four clauses on the same inputs.**

1. One prescription on every physical word is Measured (1)
   with the common retained level $t(N)<N$, including on the
   empty measured sublist. It includes all finite weights,
   independent equations, declared derivatives, the symmetric
   stress and repeated currents. The measured evaluation uses
   the entire list with its joint graph array. By Measured (3)
   the surviving frequency decay has order $4q+2$ in $4q$
   measured coordinates. Diagonal restrictions, derivatives
   and numerical integrations commute with this evaluation.
   Thus there is no residual mixed distribution invisible to
   all tensor tests.
2. Restricting variables to zero retains exactly the remaining
   blocks. A block carries its full marked parity. The shuffle
   and the single conversion $(-1)^{p(p-1)/2}$ on $p$ odd
   labels give the required field order. Conjugation
   transports all histories and incidences together.
   Both changes fix singletons, the original vacuum, separated
   normalizations and physical flux coefficients. The inverse
   changes recover prescribed numerical readings, including
   the equation contact. Individual coincident numbers need
   not be invariant under a change of products.
3. For each real combination of the four components, Measured
   (4) iterates on the same tests, including all earlier
   incident outputs. The subtraction coefficients are fixed
   before insertion of any exterior. No sector-dependent
   number or choice of regulator enters.
4. [Evaluation §§1–4](overlap_joint_covariance_evaluation_dec27.md)
   specifies the physical domain. Ordered §§3–4 also compare
   to original microscopic clovers on Prescription §1. For
   the larger measured family the completed identity uses
   the retained prescription throughout. A change of birth
   there has no asserted shrinking support. This distinction
   preserves one hierarchy on all sublists. A separately
   conditioned integration history is an auxiliary read with
   its stated margins. It is not an extra spacetime source.

## Exact checks

I used **python3 -I -B** and integer Laurent polynomials on two
circle variables, four Grassmann slots and four odd markers.
The two circle velocities were odd and independent of their
own circle variable. The odd shifts were independent of the
Grassmann slots. The weighted product rule and transpose passed
for all four rows and the bracket and field-order signs for
all twelve ordered distinct pairs. I transposed the complete
recursion onto two test multipliers for all ordered subsets
through length four. All 128 polynomial identities held before
pairing against the final distribution. Omitting the multiplier
derivative failed 112 checks and reversing the other-current
sign failed 120. With up to five marked vertices and one
spectator I checked 33,866 choices of incident edges, of
which 29,077 survived, and the inverse sublist formula.
I checked 378 rational centered-difference bounds on monomials
through degree 27, including saturation on cubic remainders.
These finite tests supplement the analytic checks.

Signed by **OpenAI Codex GPT-6**, independent internal reviewer
**/root/curl_review** under Li Botao. This is same-family AI
review with no cross-family, human referee, formal verification
or grade authority.
