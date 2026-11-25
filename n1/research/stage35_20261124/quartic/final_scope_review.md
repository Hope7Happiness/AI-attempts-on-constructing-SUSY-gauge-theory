# Final independent scope review: Wilson 32/100

**24 November 2026. Separate quartic/source-scope work stream.**

The reviewed result under the unchanged milestone map is

\[
 \boxed{30+1\;(\mathrm{E03})+1\;(\mathrm{E05})=32.}
\]

The requested 35 is not earned. This conclusion counts completed
acceptance statements, not the amount of calculation performed.
The review is an independent work-stream audit of the arguments,
not formal proof verification or external human refereeing.

## 1. Frozen scoring and one common model

I reviewed the literal acceptance in n1/milestones/ledger.json.
Comparison with the local restoration of the published baseline
checks all 75 milestone identities, categories, titles, weights,
acceptance arrays and dependencies unchanged. The map version is
1.0.0 and the weights still sum to 100. The published baseline is
5ce61df976bb7d80a6744d244f2cd1f00f0fe7d5; its local restoration
commit is 5321f9d.

All new completion credit belongs to the same Wilson--Majorana
route: full compact SU(2) link integration, one full adjoint
Majorana field, the specified thermal spin boundary condition,
and the original complete source polynomial. No native-route
point is borrowed to assemble this total.

The two newly completed statements have the common bare-mass
domain

\[
 0\le m\le\frac1{2592},
\]

including its exactly massless endpoint. Their full physical
Pfaffian is nonnegative pointwise on this domain and their
physical partition function is strictly positive. This is a
proved domain for the two contact/subtraction theorems. It has
not been proved to contain the interacting critical trajectory.
Fine conditional estimates elsewhere in the packet may hold on
the larger signed interval; that does not extend physical
Pfaffian positivity or the current averaging argument there.

## 2. Acceptance decisions

| Milestone | Weight | Decision | Reason |
|---|---:|---|---|
| E03 | 1 | Complete | Full Majorana, color-trace and Clifford contact factors; reflection gives the full vacuum zero-momentum matrix; exact-mean subtraction has a quantified smooth-test alias remainder. The theorem is explicitly a vacuum contact statement. |
| E05 | 1 | Complete | Gauge-covariant local differential subtraction before averaging; full residual source polynomial retained; a vanishing normalized remainder on the stated physical cutoff trajectory; explicit shrinking link-neighborhood radius and highest-coefficient bounds. |
| C07 | 1 | Partial; zero credit | The complete quartic and local response bounds are explicit, but the full compact conditional law still lacks the rooted separation bound between response pairs. |
| C11 | 2 | Partial; zero credit | The first-step GOOD expansion and deterministic locality inputs do not supply the actual all-step gauge reference and analytic interaction interface. The thin-path Gaussian obstruction rules out one proposed uniform transfer. |
| C12 | 2 | Partial; zero credit | Compact coercivity and local full-Pfaffian/source comparisons do not yet give relative complementary activities with local cancellation of the exterior normalization and summable scale/support costs. |
| C14 | 2 | Partial; zero credit | The normalized source theorem has a genuine direct-forest domain. The actual hierarchical row, the needed conditional norm, and a mass domain compatible with interacting tuning remain unresolved. |

The detailed positive E03/E05 review is
[current_scope_review.md](current_scope_review.md). It checks the
full spinor matrix, the ordinary cell coefficient construction,
the correct Hilbert--Schmidt constants, the normalized physical
average with bounded gauge spectators, and the exact powers in
the discarded-part bounds. It does not infer low-energy current
convergence or supersymmetry restoration.

## 3. New partial inputs and their limits

The quartic packet proves an exact full-compact identity-fiber
energy bound with weighted incidence constant 192, together with
a finite-range decomposition into nonnegative local terms.
Changing \(k\) free links has a volume-independent fine-Pfaffian
comparison between \(25920^{-4k}\) and \(25920^{4k}\) and an explicit
complete relative source norm. These are useful local inputs.
They do not cancel the exterior bosonic partition functions.

The independent source review accepts the positive-probe and
signed transfer arguments in their stated domains. It also
accepts the hierarchical obstruction: a universal positive
majorant depending only on the original slice spatial links
requires trace budget at least \(16/(81a^2R)\). The nonzero phase
configurations used for this test have Wilson action at least
\(8(b/3)^3\). Thus the pointwise strategy fails while a
gauge-weighted strategy remains open.

The deterministic gauge review accepts connected actual-support
localization of the fine inverse and the flat-background Hessian
bound, including compact holonomies. The separate free-fermion
review accepts the actual all-alias blocked family, its uniform
complex neighborhood, and the fine inverse bound \(4374\pi^2\).
These are conditional/free inputs, not physical mass gaps.

The first-step cluster review accepts its fixed-chart, product
GOOD, analytic-mark scope, with the exact source-only factor
retained. The complete compact complementary contribution,
chart gluing and actual repeated gauge reference remain outside
that result.

For the thin-path gauge block, every closed zero-period coarse
current lifts to a fine current with exactly \(b\) times its squared
norm. On the full regulated field space,

\[
 (H+\epsilon)^{-1}\ge\frac1{16+\epsilon},
\]

so its finite source-coefficient limit gives

\[
 \operatorname{Var}(\text{unit coarse plaquette flux})
       \ge\frac{g^2b}{4}.
\]

The test conditions annihilate the singular gauge and constant
contributions in the normalized source ratio; no physical mode
is deleted. This obstructs the unchanged unrescaled free gauge
comparison, not the complete compact theory or all possible
gauge block choices.

## 4. Unchanged open obligations

The new work does not establish an interacting tuned mass,
the full compact rooted quartic bound, the source-weighted
complementary activities, a cutoff-uniform actual hierarchical
source theorem, convergence of the complete low-energy current
pairing, conserved renormalized supercharges, or their continuum
algebra.

The score therefore remains 32 until further complete acceptance
statements are proved. Partial inputs and explicit obstructions
are retained as research evidence and receive no additional
completion points.
