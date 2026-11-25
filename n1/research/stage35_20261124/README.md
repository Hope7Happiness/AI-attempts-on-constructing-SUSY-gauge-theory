# Research toward 35: two closures and the actual blocking obstructions

**24 November 2026. Requested target: 35/100. Reviewed result: 32/100.**

The directory name records the requested research target, not an
achieved score. Under the unchanged version 1.0.0 map,

\[
 \boxed{30+1\ (\mathrm{E03})+1\ (\mathrm{E05})=32.}
\]

The coherent route totals are **Wilson--Majorana 32, native
four-corner 26, native original 24**. Partial results earn zero.
No acceptance criterion, weight, dependency, route, or completion
target has been changed. These are proof-obligation weights, not
fractions of elapsed work or a probability of constructing the theory.

The Wilson regulator remains the full compact SU(2) gauge integral
with one full adjoint Majorana field and the existing temporal spin
prescription. The exact blocking kernel, all original sources and
all generated fermion degrees remain present. Native results are
assessed separately in [the upstream scope note](upstream_scope.md).

## 1. Two completed obligations

| Milestone | New theorem | Exact scope | Credit |
|---|---|---|---:|
| E03 | Complete current--spectator contact and vacuum diagonal subtraction | Full spinor matrix; actual Wilson physical gauge marginal; nonnegative bare mass including zero; arbitrary fixed smooth tests | 1 |
| E05 | Gauge-covariant local high-energy current subtraction | Constructed before gauge averaging; arbitrary bounded gauge spectators; all residual source coefficients retained; explicit shrinking locality radius and vanishing remainder | 1 |

The proofs are
[the contact theorem](currents/positive_mass_contact.md) and
[the local subtraction theorem](currents/local_high_energy_subtraction.md).
The separate [acceptance review](quartic/current_scope_review.md)
checks every unchanged criterion and the mass restriction.

For `a=ell/N`, high multiplier scale `b=N^(-1/8)`, and the stated
smooth-test seminorms, the exact cutoff powers are

\[
 \begin{array}{c|c}
 \text{quantity}&\text{cutoff power}\ \hline
 \text{vacuum contact alias remainder}&N^{-2}\\
 \text{sixth-order high-energy remainder}&N^{-9/8}\\
 \text{highest subtraction coefficient}&N^{-1/4}\\
 \text{ordinary local coefficient replacement error}&N^{-23/8}
 \end{array}
\]

The coefficients can be replaced by functions of links within
physical radius

\[
 \ell\bigl(N^{-1/2}+4N^{-1}\bigr)
\]

with an error smaller than any prescribed inverse power of `N`.
The factors from `g_N^2=K/log N` are retained and preserve the
vanishing remainders. The original smooth multiplier is not an
idempotent and does not delete low-energy fields.

These two theorems hold on `0<=m<=1/2592`. They do not establish
that nonnegative bare mass is the interacting critical trajectory.
They do not prove conservation of the renormalized current or a
supercharge algebra. Those remain distinct obligations.

## 2. Stronger full-compact gauge inputs, without a false covariance claim

The [non-Abelian word certificate](quartic/verify_nonabelian_fillings.py)
checks all 240 free edges of the actual `3^4` forest cell. Its
weighted plaquette incidence is exactly 192. It proves, on the
whole identity-coarse-link compact fiber,

\[
 S_W\ge\frac1{96}\sum_e\|1-U_e\|^2
       \ge\frac1{96\pi^2}\sum_e|u_e|^2.
\]

The [local positive decomposition](quartic/local_positive_energy.md)
strengthens a global lower bound to a sum of nonnegative
finite-range functions. The older conservative constants in
[the normalized moment theorem](quartic/compact_coercivity.md)
also remain valid. That theorem gives a volume-uniform one-link
mean-square bound with its full constant written out.

The complete coarse quadratic obeys the sharper all-configuration
bound

\[
 \|D'(m)\|\le6,\qquad |m|\le1/2592,
\]

proved in [the coarse source note](quartic/coarse_source_bound.md).
Every retained degree then has its full Pfaffian Gram bound.
[The quartic reduction](quartic/quartic_reduction.md) keeps the
three pairings and the actual positive lifted law. It also
identifies the separate physical coarse Pfaffian when that law
is claimed.

What is still absent is decay between **two separated response
pairs** under the full compact conditional gauge integral. A
bound within each pair leaves a coarse-volume loss when the
other pair is summed. Hence C07 remains partial.

## 3. First-step connected integration and a proved all-step obstruction

The [fine-inverse localization](gauge/connected_localization.md)
is an exact convergent sum over genuinely connected gauge
supports, with a volume-independent cardinality weight. It
represents the full inverse and retains every external row.

The [flat-background gauge gap](gauge/flat_background_gap.md)
holds uniformly over all flat torus holonomies. In each fixed
chart, the [exact GOOD reduction](gauge/connected_integration/good_fiber_reduction.md)
retains the nonlinear Wilson action, Haar density, complete fine
Pfaffian and full source polynomial. Its entire interaction
majorant has the displayed powers `g^(5/8)`, `g^(7/8)` and
`g^(7/4)`. The [cluster application](gauge/connected_integration/cluster_application.md)
checks the product cutoff and even-exterior extension of
Lohmann's single-scale theorem, including sphere boundary terms.

However, the actual next free gauge reference is not the
original Wilson Hessian inserted again. For a coarse current
lifted along paths of length `b=3^j`, the exact quadratic theory
gives

\[
 \|I_bJ\|_2^2=b\|J\|_2^2,
 \qquad
 \operatorname{Cov}_b(J,J)\ge\frac{g^2b}{16}\|J\|_2^2.
\]

In particular a unit coarse plaquette has flux variance at
least `g^2 b/4`. This strengthens the already recorded G21
obstruction from a momentum test to all closed currents.
Its [proof](gauge/thin_path_scale_obstruction.md)
uses the full regulated gauge matrix and closed tests; no
physical mode is discarded. The [independent review](gauge/connected_integration/thin_path_scale_review.md)
confirms both the bound and its limitation to the exact
quadratic reference. It is not asserted as an interacting
compact-SU(2) variance theorem.

This is why a first-step result does not earn the all-step
C11 criterion. A different proved gauge averaging interface,
or a proved joint normalization handling this loss, is needed.

For comparison, the **actual free fermion family** does have
uniform locality and a next-step fine bound:

\[
 \bigl\|(D_b+Q_3^\dagger Q_3)^{-1}\bigr\|
       \le4374\pi^2.
\]

[That theorem](sources/free_blocked_fermion_family.md) retains
every alias, the exact contact coefficient and the physical
kernel. It proves an explicit common holomorphic momentum
domain. It repairs the free fermion interface, not the separate
gauge obstruction.

## 4. A normalized source theorem and two exact failures of its extension

[The transfer estimate](sources/physical_resolution_transfer_bound.md)
controls the stated physical-resolution source algebra throughout
`|m|<=1/2592`, using the complete coincident insertion map. The
[exterior-source probe theorem](sources/full_block_source_probe.md)
is stronger in its permitted gauge spectators at nonnegative
bare mass. For a direct time-first physical cube average of
side `R`, its exact trace budget is `12/R^3`, yielding the
complete normalized source bound

\[
 \frac1{Z_m}\int e^{-S_W/g^2}\|P_m(U)\|_t\,dU
 \le\exp\!\left(\frac{36290}{27}\frac{t}{R^3}\right).
\]

The norm includes all source degrees and exact saturated kernels.
The two remaining interfaces cannot be skipped:

1. **Negative bare mass.** On a complete `3^4` Wilson lattice,
   at `m=-1/2592` and probe strength `t=1/864`, the original
   972-dimensional Majorana matrix is invertible with positive
   oriented Pfaffian, whereas the real-probe Pfaffian vanishes.
   Thus this pointwise domination does not extend to that mass.
   The exact all-real-mass alternative is an absolute imaginary
   chiral-probe partition ratio, whose required bound remains open.
2. **The actual hierarchical source.** Its paths differ from the
   direct time-first physical path. Any pointwise majorant
   depending only on the spatial links of each original time
   slice must have total trace at least
   `16/(81 a^2 R)`. The [arbitrary-depth proof](sources/hierarchical_majorant_obstruction.md)
   rules out a cutoff-independent trace budget for that method.
   Its worst-case fields have a computed gauge action cost, so
   a gauge-weighted estimate remains a possible next argument.

These are obstructions to particular proof mechanisms, not
no-go theorems for the physical theory. C14 remains partial.

## 5. Concrete remaining milestones

| Milestone | Exact next deliverable | Points still unearned |
|---|---|---:|
| C07 | A complete rooted quartic covariance bound on the actual compact conditional law, including separation between pairs and exceptional coarse fields | 1 |
| C11 | An actual repeated gauge reference with proved uniform covariance and analytic source bounds, followed by the full connected integration estimate in that class | 2 |
| C12 | Relative source-weighted compact-complement activities whose exterior normalization cancels locally, with summable support and scale costs | 2 |
| C14 | A physically normalized bound for the actual retained source family on a mass domain compatible with the interacting tuning; account for the two proved probe obstructions | 2 |
| B08 | Existence of a nonperturbatively tuned zero-soft-mass trajectory in the common physical domain | 1 |

In particular `C11+C07` would supply the missing three points
from 32 to 35. Their full statements have not been proved here.
The exact new obstructions specify why the previous shortcuts
cannot be used to claim those points.

## 6. Verification and publication scope

The finite programs check the full Clifford/contact identities,
moment and cutoff exponents, 240 noncommutative word fillings,
392 even source coefficients, four complete twisted-probe
identities, exact kernel saturation, the full negative-mass
counterexample, 4,374 hierarchical paths and their exact phase
orthogonality, and complete finite Fourier sums for the gauge
path obstruction. Their certificates identify their finite
scope. None purports to certify an analytic continuum theorem.

See the [score audit](score_audit.md) for the unchanged-criteria
accounting, and the milestone ledger for immutable evidence
pins and publication status. The assessments include reviewed
open proof contributions; they are not a claim that those
contributions have already been merged to main.
