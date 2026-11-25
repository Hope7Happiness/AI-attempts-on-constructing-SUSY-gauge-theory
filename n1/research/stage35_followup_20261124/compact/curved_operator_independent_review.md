# Independent criterion review of the complete curved integration operator

**24 November 2026. Final verdict: the Wilson--Majorana route meets all three
frozen C11 acceptance clauses. C11 earns its existing two points.**

This review concerns the actual small-field integration operator in
[curved_operator_extension.md](../gauge/curved_operator_extension.md), after
the connected-background, central-source and forest-Haar interfaces were
completed. It does not reinterpret the earlier fixed-flat-chart theorem
as having this larger scope.

## 1. Frozen acceptance and the exact theorem being accepted

The unchanged ledger requires:

1. Local good-field regions and gauge-coordinate charts for the actual
   physical blocking map.
2. Gauge integration preserving the joint norm, complete determinant and
   retained sources, with constants uniform in volume and step.
3. Control of nonlinear reconstruction and averaging corrections, beyond
   the quadratic gauge Hessian.

The theorem now proved is an operator statement. At every step, on every
compatible finite torus and every coarse field in one intrinsic curvature
domain, it integrates the actual normalized 81-path gauge block and the
complete Majorana block for every full input interaction in the displayed
connected coefficient ball. The constants and positive analytic/source
radii are common to all those volumes and step labels. The result contains
explicit possibly non-small reference factors and a bounded connected
remainder **after the complete nonroot forest integration**.

Membership of a later physical output in the next input ball is not part
of this conclusion. That is the separate frozen C15 obligation. This
distinction is substantive: the operator theorem has now been proved on
its actual full input class, rather than only naming a prospective class.

The class contains the actual bare-zero Wilson input. The compact gauge
reference at step zero is exactly the Wilson action, and the covariant
Majorana reference at that step is exactly the massless Wilson operator.
Consequently its initial remainder is exactly zero. No source coefficient,
induced interaction or quadratic mode is removed to obtain this input.

## 2. The actual averaged reference and global relative chart

The reviewed
[averaged free-family result](reference_and_free_family_independent_review.md)
establishes the repeated 81-path free covariance, including all aliases
and all blocking noises. Its all-depth bounds avoid the recorded thin-path
loss. The gauge and fermion reference families used in the new operator
are tied to that actual repeated free map; they are not reset to the
original nearest-neighbor operator at each step.

The exact
[staircase reconstruction](staircase_reconstruction.md) is defined for
every compact coarse link field. It assigns the coarse link to all 27
boundary links in the corresponding direction and the identity to internal
links. Every one of the 81 averaging paths is exactly the prescribed coarse
link. Every fine plaquette is either the identity or its corresponding
coarse plaquette. The identities include lattice seams, period-one coarse
directions and all holonomies.

The forest change retains eighty independent nonroot Haar variables per
cell. All 244 nonforest links, with all three real tangent coordinates on
each link, remain. Relative coordinates use the single globally defined
staircase, rather than choosing a nearby flat connection. Their Haar and
Berezin changes are exact.

The coarse domain is intrinsic: its condition is a uniform bound on
plaquette curvature, with arbitrary compact holonomies and arbitrary root
frames. There is no small-coarse-link condition and no excluded family of
curved centers. The strict half-threshold used for real centers leaves
the stated common complex neighborhood. The complete compact complement
of the declared GOOD domain remains in the blocking identity.

## 3. Nonlinear reference, stationary mean and complete background atoms

The
[compact loop reference](loop_reference_realization.md) realizes the
actual free Hessian with absolutely summable gauge-invariant words. It
retains every winding word. Its quartic correction makes its initial
compact action exactly Wilson, while preserving the required free Hessian.
At later steps any difference between this reference and the actual
blocked action remains in the full interaction.

The
[curved gauge Hessian review](curved_gauge_hessian_independent_review.md)
checks the actual normalized coarse-kernel correction, local gauge
comparison, localization errors and full gap. The cover-to-quotient
argument passes these estimates to every compatible finite torus, without
a lower bound on its size. Its force estimate is nonzero on a curved
coarse field; the proof does not discard that force.

The quantitative
[stationary-mean theorem](../kernel_normalization/curved_stationary_mean.md)
solves the complete stationary equation, including the compact kernel
denominator. It retains the Haar and fermionic terms as their exact
fluctuation factors. Its contraction has explicit margins, gives a unique
real mean, preserves root gauge covariance and controls the curvature of
the mean connection. A fixed positive domain bound is used even at a
flat center; the common analytic radius does not vanish there.

The
[composed-atom theorem](../gauge/composed_reference_atoms.md)
then verifies the inputs needed after the nonlinear substitution. Its
order of choices is noncircular:

1. Bound the actual staircase Hessian atoms on the common fine support
   graph, with complete coarse connectors of length at most `17L+16`.
2. Construct its connected inverse with a fixed support exponent and
   radius; enlarge the stationary-mean constants by those proved bounds.
3. Solve the mean in the anchored connected coefficient algebra and
   shrink the common coarse radius by explicit constants.
4. Form the full unions after substituting that mean into both matrices.

For the gauge Hessian the resulting complete-block row and column bound is

\[
 H_{\mathrm{g,composed}}=12(2A_2+11000000+2B_3r_*).
\]

The factor twelve sums all possible initial scalar coordinates at a fine
site before forming the block operator norm required by the inverse
theorem. The pre-mean atomic bound uses the same conversion,
`12(2A_2+11000000)`. Every later inverse cutoff, radius and square-root
constant is selected from these complete-block bounds.

For the complete Majorana matrix it is

\[
 H_{\mathrm{f,composed}}
 =48e^{16a_0}
       \left(\frac{1+e^{-\sigma_f/2}}
                    {1-e^{-\sigma_f/2}}\right)^4
       +12e^{17a_0}+1.
\]

The constants are those explicitly defined in the cited theorem. Each
support includes both matrix endpoints and all background variables on
which that coefficient depends. Assigning length `2|Y|` to each complete
connected union verifies the full word-length hypothesis. The displayed
radius reduction pays half the proved real gap and gives the common
complex accretivity. The mean's newly attached supports are not replaced
by the old finite word support.

The independently reviewed
[inverse, logarithm and square-root construction](connected_inverse_gram_independent_review.md)
therefore applies to these actual matrices. Its finite-support polynomial
retains the complete long-word remainder. Its scalar logarithm retains
the absolute constant and the oriented full Pfaffian. These conclusions
are not inferred from pointwise endpoint decay.

## 4. The actual GOOD set and full Gaussian change

The gauge fluctuation change uses the complete positive inverse square
root of the actual mean Hessian:

\[
 u=u_*+gH_*^{-1/2}\phi,
 \qquad |\phi_e|\le g^{-1/8}
\]

on every nonforest link. The Hessian is symmetric, so its analytic matrix
function has the same transpose symmetry and

\[
 (H_*^{-1/2})^T H_* H_*^{-1/2}=1.
\]

Thus the quadratic fluctuation probability is an ordinary product of
three-dimensional identity-Gaussian balls, even when evaluating the
analytic extension of the background coefficients. No normality claim
about a varying complex covariance is needed.

Both directions of the coordinate change have proved connected support
norms: `H_*^(1/2)=H_* H_*^(-1/2)`. With their explicit row bounds, the
ordinary local component-ball inclusions in the assembly are

\[
 \left\{\sup_{e,a}|u_e^a-u_{*,e}^a|
            \le\frac{g^{7/8}}{\sqrt3 B_{\mathrm{half}}}\right\}
 \subseteq\mathrm{GOOD}
 \subseteq
 \left\{\sup_{e,a}|u_e^a-u_{*,e}^a|
            \le B_{\mathrm{sqrt}}g^{7/8}\right\}.
\]

This verifies a uniform local neighborhood and local dependence for the
actual GOOD image. The whitening is not finite range, but its complete
connected coefficients are summable with a positive support exponent.
Its full determinant and all field coordinates remain. Root gauge
rotations preserve the product of Euclidean balls.

This construction removes the old flat-center overlap obstruction:
the staircase is global, the mean is unique in its declared domain, and
the cutoff is one specified image for each coarse field. No comparison
between cutoffs centered on different flat representatives is assumed.

## 5. Every Majorana coefficient and every original source

Completion at the actual mean uses the full lifted matrix
`L_*=D_j^cov(U_*)+Q_3^dagger Q_3`. The forest coisometry is constant in
these exact coordinates. The complete covariance, conditional mean,
coarse quadratic, Pfaffian ratio and source contacts in equation (6) of
the assembly are therefore the exact Gaussian identities. In particular
the source-source contact has the stated minus sign for a source placed
to the left.

The difference between the full Dirac operator at the fluctuating field
and its value at the mean is kept in the interaction. Its complete path
sum has the explicit exponent budget

\[
 17(128a)+3\rho_{\mathrm{out}}+\frac32r_*+3s_g
 \le\frac{143}{512}\sigma_f<\frac12\sigma_f.
\]

The declared bound includes every path order, winding, spinor and color
entry. The same calculation retains the full gauge-dependent variation
of an original source row.

The analytic Majorana Gram lemma applies the scalar Gram inequality
after expanding each complete row vector in background coefficients.
It consequently bounds every residual Wick coefficient by
`(2 Lambda)^(n/2)` in the attachment norm. Tensoring with real unit
interpolation vectors prevents a factor depending on the number of
interaction vertices. The retained source shift has its actual induced
row norm; it is not silently assigned unit size.

The connected tree estimate pays every incidence derivative. For a root
on a newly inserted tree path, choosing a distinguished oriented edge
costs `2(p-1)` choices against the existing `p` root-vertex choices.
The ratio is at most two. The already contracted endpoint is used; no
extra incident field is chosen. Residual background supports have a
different leg-count cost, and that cost is paid by the separate reserved
support exponent in the analytic Gram estimate.

### The last forest-Haar interface is included

A bound before averaging the forest variables would be insufficient:
an orbit-dependent central source Gaussian need not preserve a connected
logarithm under averaging. The final assembly corrects this explicitly.

With the root frame fixed, the exact gauge/Berezin change leaves
`80 V_c` independent normalized nonroot Haar variables. The classical
reference, stationary Hessian, full lifted fermion reference and retained-
field-only quadratic Gaussian are independent of them. All central
source cross and contact terms are instead placed in the same interaction
as the fluctuations whenever they depend on these variables.

The central source map is controlled in row, column **and rooted** marked
coefficient norms. If its norm at the chosen radii is `r`, rooted product
counting gives for the mixed source term

\[
 2\sqrt3\,(Q+Q+12Q)\Lambda r
 =28\sqrt3\,\Lambda Qr<49\Lambda Qr,
\]

while the source-contact term costs at most `3 Lambda r^2/2`. The assembly's
bound

\[
 100C_{\mathrm{sub}}\Lambda(Q+1)(r+r^2)
\]

therefore includes every root placement. The explicit positive source
radius makes this at most `epsilon_P/4`. For the universal original site
source, `N_eta=144 exp(128a)` is a volume-independent sufficient bound
before that radius choice. Other source lists retain their actual
induced norm. Uniformity is asserted for source families with that declared
bound, not for arbitrary volume-growing source coefficients at fixed
unit radius.

Shrinking a positive norm radius retains every coefficient of the complete
source polynomial. No source order is truncated. All nonroot forest Haar
variables are then integrated in the **same product measure** as the
Gaussian balls. Root frames are coordinate/norm parameters; no extra
unproved root averaging is inserted.

## 6. The full nonlinear estimate and exact normalization

The exact integral Taylor formula at the stationary mean bounds the full
gauge remainder by `c_G g^(5/8)`. Its anchored derivative-row bound is
converted to a scalar rooted bound using the explicitly reserved support
exponent and the factor already in `C_sub`. The complete Haar logarithmic
difference contributes `c_H g^(7/8)`. The all-degree Majorana integration
has the stated geometric denominator, and its full scalar term remains.

All constants are fixed before decreasing `g`. On the displayed rectangle
`0<g<=g_0`, `0<=epsilon<=epsilon_0`, the two terms of the fermion input
each obey `1/(32 B_f)`. The four ordinary remainder contributions each
cost at most `epsilon_P/8`; the central source polynomial costs at most
`epsilon_P/4`. Hence the joint product input is bounded by

\[
 \frac34\epsilon_P,
 \qquad \epsilon_P=\min\{a/16,1/16\}.
\]

The independently reviewed
[product-measure theorem](product_measure_cluster_independent_review.md)
then bounds the complete connected output logarithm by twice that input,
with support weight `exp(a |Y|)`. It includes the scalar vacuum coefficient,
all retained fermions, every declared source mark and all background
Taylor coefficients. This is a rooted local estimate, not an extensive
envelope used in its place.

The non-small factors are still present in the exact output:

- The normalized 81-path kernel constant on all coarse links.
- The powers of `g`, normalized SU(2) Haar constants and complete
  coordinate determinant.
- The exact finite-ball Gaussian probabilities.
- The classical action and Haar Jacobian at the actual mean.
- The full oriented Majorana Pfaffian and retained-field quadratic.
- The full source cross and contact terms inside the connected product
  interaction, including their actual forest dependence.

Their scalar logarithms and reference kernels have the proved local
coefficient representations. They are not asserted to be small, and they
are not discarded. Bounds on physical partition-function ratios remain
a separate task. The local density is relative to actual product Haar;
the proof does not divide its local estimate by the nonfactorizing coarse
reference marginal. The exact global C10 reference-transport identity
remains the bridge to that alternative density convention.

## 7. Clause-by-clause decision and point accounting

| Frozen C11 clause | Evidence now established | Decision |
|---|---|---|
| Actual local GOOD regions and gauge charts | Global staircase; full forest variables; unique covariant curved mean; exact whitening image with both local-ball inclusions; common intrinsic domain; compact complement retained | Pass |
| Uniform gauge integration with full joint norm, determinant and sources | All-depth references; complete composed atoms; connected inverse/logarithm/square root; all-degree Majorana coefficient bound; actual source radii; joint Gaussian/forest-Haar cluster estimate; all scalar and contact factors retained | Pass |
| Nonlinear reconstruction and averaging corrections | Exact 81-path identities and denominator; complete compact loop action; solved nonzero force; full mean and whitening dependence; full Dirac, source, Haar and gauge remainders with explicit positive parameter rectangle | Pass |

The former exclusions do not supply this verdict. The result is no longer
only a first step, a family of flat charts, a direct-source identity or an
extensive norm estimate. The proof treats every intrinsically small-curvature
coarse background and every step of the specified operator family, while
retaining the actual nonlinear map and all physical field coordinates.

The separate
[B10 compatibility review](wilson_compatibility_independent_review.md)
already passes its one-point structural criterion. With no criterion,
weight or route changed, the Wilson--Majorana accounting is therefore

\[
 \boxed{32+1\ (\mathrm{B10})+2\ (\mathrm{C11})=35.}
\]

This review adds no credit to C07, C12, C14, C15, C17 or C18. In particular,
it does not prove the full compact complement, a critical mass trajectory,
physical massless source normalization, output-to-next-input membership,
uniform ultraviolet induction, physical vacuum ratios or the continuum
supersymmetry algebra. Those unchanged obligations remain in the ledger.
