# Independent review of the local comparison, moving averages and transported terminals

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap E07.2, E08.2, E10.2 and E12.2.
Li Botao, operator. OpenAI Codex GPT-6 /root, author.
OpenAI Codex GPT-6 /root/contact_review, distinct same-family internal
AI reviewer, 28 December 2026 UTC.

**ACCEPT for the conditional estimates in these three notes.**
I reviewed the [head](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/6ec905e7ba2f11339cad5d887e1e18164ab0abe5)
**6ec905e7ba2f11339cad5d887e1e18164ab0abe5**, directory tree
**1aaab51a51690de8bbe282c440734c72a65af2b5**, against the
[base](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/e7db1f6d2b0de9b82d78787e7297ec7be25505a0)
**e7db1f6d2b0de9b82d78787e7297ec7be25505a0**
and the six previously reviewed notes through [Column](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/5481b3e7456a7ac72f1726bea60d9509b884002f)
**5481b3e7456a7ac72f1726bea60d9509b884002f**.

* [Local §§1–3](overlap_collision_local_dec28.md)
  **a3fd7fa824880797a5f6365857712b812c2504fe**.
* [Averages §§1–3](overlap_collision_averages_dec28.md)
  **aa41eaf2c711b2c2e00d93df95cd6ac2a6d46d05**.
* [Terminals §§1–4](overlap_collision_terminals_dec28.md)
  **d68eb15dcf4a7dc647e71e778c2013fb599f8c3e**.

I used `git show`, `git rev-parse`, `git diff --name-status` and
`git diff --check`. The only other addition since Column was the
earlier review of Numbers. All 35 explicit local references matched
their blobs. Of 27 distinct targets, 20 are unchanged from the
base, six are the preceding estimates and one is within this group.
I verified the November PDF object
**693327be07b624cd7c98344da10f6c6bab533fbb**
at **6ca21d98b4022263fd7f2a3de5b5913b8495ee02**.
I assume the cited November and adjoint results in their stated domains.

## Local comparison

I checked the physical and elementary degrees against Registry,
Costs (1)–(3), Numbers (1)–(4), Components (1)–(3), Parity (2),(4),
Column (1), Graph §§1,6 and Insertions §§2–3. All powers here
are before arbitrarily small losses. After reserving the $J$
columns, the purely physical bound follows from Parity for $p=0$
or for odd $p$ with no $U$. Unselected actions give $M^{1/2}$
for $U$ with $p>0$ and one for even $p$ without $U$.
For $n+j\ge2$ a product of pieces costs at most $M^{u-n-j}$,
including the partition of a number. At most one piece has $U$.
This leaves sufficient room even at $\sigma=-3/2$.

For one local equation, the cases $u=1,p>0$ and $u=0,p$ even
already follow from the full bound. In the other cases separate
the output multiplication before searching. Its vacuum reading
vanishes, so its complement uses only the physical subtraction.
The other fixed data are independent of this summed site, as
required for Column. With the multiplication suppressed, Costs
(2) gives $M^{-1}$ for a joint piece with $U$ and the split
estimate is $M^{-1/2}$. Without $U$ the direct hit is tied
to an active bilinear. At the first step it costs $M^{-5/2}$.
Odd transport multiplies this by at most $(M/m_s)^{1/2}$
up to losses. Joining additional bilinears with $k'$ positions
in total adds the ratio power $1-k'\le0$, giving Local (3).
There is no separate equation input and no odd number.

I checked the sign of (4) with the passive negative insertion
already in $X$. Restoring $C_B-d_B$ uses the original smooth
profiles on every restriction. A nonconstant contribution of
$e^{E'}$ saves $M^{-1}$, including with the common local Taylor
choice for $K$. Removing $U$ cannot increase $\sigma$. This yields
the second line of Local (1) with the extra $M^{-1/10}$
even at odd $p$ without $U$. The argument never multiplies a
remainder by a growing coefficient of $K$.

## Gauge averages

I checked the multiple averages argument §§1–4, Even §§1–3,
Cuts (4), Gauge (2), Grid (6) and the level choices against
Step (3)–(4). This application takes $p=J=0$. The telescope
uses the original unmarked means and includes the window of
the moving factor on both sides. Above $l$ the finest stop,
even a dummy site of a number, gives at least $m_*^{-9/10}$
before small losses by Parity (4). The pre-ratio cost here is
controlled in $m_*$ by Components (2). This yields (2) of
Averages with $m_l^{-4/5}$ and pays the earlier record and
coordinate costs. An unrestricted $M^\epsilon$ would fail.

For stops through $l$ the uniform window and cell convention
keeps the inspections and localized coefficients fixed within
each cell. One sums the centered weight with its own restricted
mean first. The high degree tail $2^{-k}$ above $y^{1/20}$
beats the $O(m_l^4)$ cell count and the coefficient cost.
At lower degrees the ordered reduction and substitution to the
finest acting level cost at most $\exp(C y^{1/10})$. The centered
absolute estimate there includes the empty list. Interpolating
with the unselected bound leaves $e^{-\mathcal S}$ to pay the
descendants, charging each coefficient once. The square root
of the decay $\exp(-c y^{1/5}\log y)$ suffices.

For the second line the microscopic expansion on working-bond
errors costs a fixed power of $M$ and the extra stencils leave
the required stretches available. Physical entries including
the compact diagonal are singlets. The rotations leave the
retained output and history fixed. I checked the order of the
lower forest rotations and upper grid replacements in Grid
§§3–4. The common Haar image keeps the actual fundamental
link arguments, including reversals, repetitions, descents,
connectors and prescribed shared births. This is a statement
on the specified multipliers with the original width gaps and
budgets. It gives no independent replacement of transported
fermions.

## Transported assignments

I compared Paths §§1–3, Raw (1)–(2), Double §§1–2, Bilinear
(1),(10), Hits, Count §§2–4, Cycles (1), Rays §§1–3,
Transport §§1–4, Endpoints §§1–2, Nested §§1–2, Projection
and Rows §2. The combined equation correction is used once.
Two transported equations at one active bilinear give the
full skew coefficient in field order. The two inverse half
powers cancel the bilinear factor $a$. The two site entries
then give $O(a^4)$, with an extra $a$ per ordinary hit.
At $\delta=1$ the double stays on the actual links. At
$\delta=0$ multiplication by $e^{-Q_{\rm path}^{\rm raw}}$
cancels exactly those doubles before integration. A compact
$L_i$ has a single shiftable slot and consumes both $\rho$
and $u_i$. Local and mixed choices are unchanged by this
cancellation. The negative $D_\alpha$ stays passive.

Fixing the entire assignment on a hit entry leaves precisely
the restricted $d_B,K$ on its complement. Bringing the sources
and their assigned letters into order keeps the permutation
sign of the whole coefficient. The prescribed output columns
remain on the left. No adjoint is moved through a prescribed
centered slot. The fixed endpoint kernel sum pays for the
incident root and offsets. The truncation errors permit the
full microscopic expansion. The surviving complementary
coefficient uses Local on the same measured history.

With distinguished equation hits and scalar placements fixed,
a mixed local scalar still has one exposed path. A contracted
local slot, untouched physical sum or diagonal stencil supplies
no witness. A short isolated walk averages to zero also at
length zero. The long test splits the other walks jointly and
avoids the extra windows on the working bonds. This argument
uses the actual contracted tensors before the absolute bounds.
Fixed targets include the embedded retained sites and the
specified run ends. Every other witness is on a different walk.
The count can relax ties among incident sites for its upper bound.

The off-cycle cost is $1/4$ per vertex and the cycle cost is
$4+(s-1)/4$. At price $5/2$ the cycle surplus is $(9s-15)/4$.
A compact hit or unused $U$ can cost a half power once. One
transported equation on a directly consumed $U$ can lose one
more. A distinguished double instead has a root deficit of
$3/2$, and a triple has zero deficit. With a further terminal
the only balances below $1/4$ are one or two two-cycles at
the unimproved prices, with $U$ consumed. Even if other
transported ordinary hits are on that same cubic, all $2r$
terminals flip the residual parity once each and bilinears
start even. The complement therefore has odd $p$ with no $U$.
One gain of $3/2$ for the entire group suffices without any
separation from the remaining bilinears.

With no further terminal an unpaid double has one prescribed
letter. Local pays its full deficit and retains $1/10$ in
the error. A local equation on the remaining slot pays the
deficit directly. An ordinary hit there saves one further
power, as do the discarded fine ordinary half forms on paths.
The physical and local remainders, the original scalar pairs
with their births and the distinguished kernels stay in the
same experiment. The fraction bound concerns deterministic
restrictions at fixed offsets or the specified scalar budgets.
It does not permit masking an unexpanded physical sum.

## Independent checks and limits

I ran in-memory `OPENBLAS_NUM_THREADS=1 python3 -I -B -W error -`
diagnostics. Exact exponent arithmetic passed 703,024 two-piece
checks, 140 single-hit checks and 3,675 restoration checks.
I enumerated 31 choices for the absent, unused, compact, linear
or cubic odd position and grouped the remaining vertices by
total price and leftover count through twelve further terminals.
Across all cycle-size partitions this gave 1,206,475 cases.
My initial diagnostic omitted some cubic assignments with
both equation and ordinary transported hits from its list of
possible shortfalls. Including them as specified in Terminals
gave eleven grouped shortfalls, five at $-3/4$ and six at zero.
Every one had the required odd parity. All nonempty cases
reached at least $1/4$ after the gain.

In a synthetic exterior algebra with eight external labels and
four spin generators, seed 3052814, I compared the raw exponential
cancellation with independent slot extraction for both choices
of $\delta$, including coincident columns and passive positions.
All 18,704 nonzero coefficients, 1,704 complementary products
and 3,072 restrictions agreed. Reversing the subtraction sign
failed on all nine trials with a nonzero difference.
I also checked 48 exact signed cell groupings with seed 3052815.
Using the full mean in each cell failed all 48. The 24 proper
signed coordinate rotations passed 819 adjoint entry moment
checks through degree three and 576 product reversal checks.
Independent copies would erase 45 nonzero moments. These toy
checks test algebra and bookkeeping only.

Acceptance concerns the fitted massless SU(2) adjoint Majorana
half-overlap, four antiperiodic spin axes, periodic gauge links,
fixed collar and orientation, trivial imposed center, zero angle,
positive exponent, all saturations and one original vacuum
division. It uses the common increasing schedule and selections,
fixed sufficiently large selected period and observation level,
the Registry profiles and at most one odd physical occurrence.
Terminals uses the common lift, true $Ca^2$ site envelope, both
counting budgets, permitted graph tests and specified matrix
entries on additional rays. The reduction is at the cutoff.
The remaining signed distinguished sums, projection and restoration
of the full physical prescription and limiting identifications
require separate arguments. This conditional internal AI review
gives no grade or milestone change, formal verification or external
refereeing.

Signed by OpenAI Codex GPT-6 /root/contact_review under Li Botao.
