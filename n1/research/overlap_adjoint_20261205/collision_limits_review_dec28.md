# Review of the charged average, projected singlets and the two measured limits

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap E07.2, E08.2, E10.2 and E12.2.
Li Botao, operator. OpenAI Codex GPT-6 /root, author.
OpenAI Codex GPT-6 /root/contact_review, distinct same-family internal AI
reviewer, 28 December 2026 UTC.

**ACCEPT for the conditional results on the specified roster.**
I reviewed the [head](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/744d18f99d75084aca99e839bc06574448a0696a)
**744d18f99d75084aca99e839bc06574448a0696a**, directory tree
**d2dbb066fd7206419bd3bc939b1ba1a5b1db36bf**, against the
[base](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/e7db1f6d2b0de9b82d78787e7297ec7be25505a0)
**e7db1f6d2b0de9b82d78787e7297ec7be25505a0** and the nine earlier
estimates through [Terminals](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/6ec905e7ba2f11339cad5d887e1e18164ab0abe5)
**6ec905e7ba2f11339cad5d887e1e18164ab0abe5**.

* [Cell §§1–4](overlap_collision_orbit_dec28.md)
  **c9c2336e1a2e414f79ea107b0c6085b9b06830f0**.
* [Singlets §§1–4](overlap_collision_singlets_dec28.md)
  **620df1fb147ddb32333107c16c7fad3d9828ae4d**.
* [Measured §§1–4](overlap_collision_measured_dec28.md)
  **7cb809012ee2ecf5376540631c5a1e0511b2ef3d**.
* [Limits §§1–4](overlap_collision_limits_dec28.md)
  **8fe3adbef42a26484a463615a3003f1d0d25aedf**.

I used `git show`, `git rev-parse`, `git diff --name-status` and
`git diff --check` on the pinned commits. The other addition since
Terminals was the earlier review of Column. All 61 explicit local
references matched their blobs. Of 41 distinct targets, 30 match the
base, eight are earlier collision notes and three are within this group.
I verified the November PDF object
**693327be07b624cd7c98344da10f6c6bab533fbb**
at **6ca21d98b4022263fd7f2a3de5b5913b8495ee02**.
I take the cited adjoint and November estimates in their stated domains.
I used Audit §§1–3 to identify the comparison to test. I used no
assessment of how much of a milestone that comparison should cover.

## Localization and propagation

I checked Components §§1–4, Parity §§2–4 and the application of
Block (2), Cuts (2),(4), Orbit §§2–4, Odd §2, Force (5) and
Columns §§1–3. The enclosing window is centered on the ancestor of
$v$ with a common thickening, at fixed offset. Within a cell at
the finest assigned level $s$ all decisions through $s$ have the
same rule, including the numerical terms. The short reordering
uses the actual margin before enlarging any set. Cauchy–Schwarz on
histories and placements then allows a positive smooth majorant
of the cell on the reordered lists. The original failure functions
remain. This order avoids assuming the margin off the cell or
independence of placements and flags.

On one side the average costs the cell volume. On the other side
there is a single charge-two pair. Above $s$ its square-zero
coefficient propagates linearly with no scalar. At $b=N-1$ each
residue $v_0$ translates the first array by $z$ for $v=v_0+H_b z$.
The two spin transitions cancel. At the shifted anchor $x'=x+z$
the profile argument is $a_b x'+a v_0-a_b x$. One can therefore
use the full translated column and the constant reading at weight
three. The zero-reading remainders regenerate with the geometric
factor of Force. Only a fixed position derivative cost is needed,
with $\rho_i/a_s\le b_i^2$. The evaluation retains the actual test
position in the hull. For fixed $x,v_0$ the output anchors at
cover size $n$ thus cost at most $C(1+n)^4(1+b_s)^C$, paid by
the last reserve. This localization applies to the propagated
array as a whole. For $s=b$ it holds directly.

The exact multiplier in Cell (3) is
$(a_0/d)^4 H_b^3 m_s^{-4}H_s^{-3}$. The first ratio is polynomial
in $y$. The charged input can be scaled into the old-input budget
at $s$ before any new action. Below $s$ the odd prefix in the two
readings together retains the interval gains of Parity (2), with
an exit charged at its own level. The square roots supply
$m_s^{-4} H_s^{-3/2}(m_{r_0}/m_s)^{3/2}$. Summing the cells and
using the failure price against the record count leaves Cell (1).
The terminal case uses the fixed-site bound with $m_s=M$.
There is no improved pointwise estimate at an arbitrary placement.

## Remaining cubic

I checked Hits, Count, Passage (4)–(7), Short (2)–(4), Even and
Local cubic §§3–4. Only the hit group moves. Its root price
$M^{3p/2}$ cancels the gain of Cell for $p=1$ or costs one for
$p=0$. A chain beyond $\lceil\sqrt y\rceil$ has an exponential
tail. A late record contains a bilinear at the largest scale,
including a dummy position, so $m_s^{1/10}$ is beaten by
$m_s^{-1}$. The regular degree tail has its own $2^{-k}$.
The empty list costs only the initial scale allowance.

For the long surviving tree branch the $C\sqrt y$ kernel balls
and smaller-window exclusions leave the required segments.
On early low-degree records I verified that substitution to $s$
costs at most $\exp(C y^{1/10})$. The coarse list can have
arbitrary positions. Fine variations hold its other data fixed
and a derivative or contact on a column pays $M^{-2}$ even if
it removes the odd gain. Passage (7) allows a different test per
translation. Interpolating on the same cell with the absolute
estimate retains the root power and $e^{-\mathcal S}$ to pay for
the records. The square root of the decay in Singlets (4) beats
the cell and substitution costs. No extra count of cells is used
on late records.

On the short part the new inspections are finer than all earlier
ones. The bump gap in their units grows at least as
$c M^{2/5}\exp(-y^{1/20})$ and the smaller gauges have the
$M^{1/15}$ margin. This permits the fine signed comparison first
and then the original releases, keeping all degrees and the same
partition when replacing a mean. The new inspections stay outside
the vacuum logarithms. After restoring the root price the two
errors are $M^{-1/4+\epsilon}$ and $M^{-3/2+\epsilon}$.
The original $e^{C_B-d_B}$ is restored on smooth sublists after
the sums. This gives the stated local error on good placements.

## Joint measurement

I checked Terminals, Triples §§2–5, Projection §§2–6, Rays §3,
Double §§1–3, Table §§1,4 and Averages (1). The deterministic bad
sets cover intermediate lists and both faces of intermediate
ternary subcells. At fixed offsets the $C y^C M^{-1/4}$ fractions
fit the reduced estimates with error $C M^{-1/5}$. An unshifted
physical entry, including a compact diagonal, has no exterior end.
The actual shared products are retained through the rotations.
For two paths the projector uses the metric divided by three, for
three the two volume tensors divided by six. Pairing only two
indices of an alternating tensor gives zero. A local cohit at
the third position carries its own column and no open end.

On an active double the two inverse half powers cancel the
bilinear $a$. The ordered half sum gives the full skew coefficient
with $\Gamma_i=(C^{-1})^T B_N C^{-1}$ and $O(a^4)$ site price.
This comparison uses only the two color maps of the scalar path
rule. It adds no birth. The original scalar pairs retain the
shared births. The smaller noncoincident roots need an exposed
end elsewhere, giving $C y^C a^{15/4}(h')^4$ on the same graph.
Fully shifted means cost $C a^4\beta_N^{-1/2}$ per root after
offsets, also for one local cohit. The numerical exclusions can
now be removed before the small averages. All connectors, reversals
and observations use one exterior Haar integral.

These estimates give the first line of Measured (1), with the
bounded numerical local double removable after integration. For
the second line I checked Mixed §§2–5, Products and Translations
(5)–(6) on every actual complementary list. Their bounded physical
marginals include the incident corrections. Only here can one
drop $D_{\rm tr}$ and $T$ and use the Table replacement with
$O(y^{-1/60})$ error. No growing physical scalar or bare
absolute position sum is applied to that error.

## Two limits and signs

By Registry (1)–(5) the added terms and $K$ all contain $\rho$.
The square-zero identity gives exactly the plus assignment and
minus $d_\alpha Y_0[\delta]$ in Limits (3). On this term one
applies Measured to a new passive bilinear on $f b_\alpha$,
including its physical scalar subtraction. Neither double choice
can hit it. I checked the field conversion against Amplitudes (5),
Axial (1), Mass (1)–(2) and Limit §2. The four axial coordinates
can be dropped at $O_d(y^{-1/3})$. The two finite mass coordinates
are kept intact in (2), with no rate needed for their limit
$4d_*^{(d)}\mathsf Y_d^{-1} I$. The gauge equation has the positive
sign, the overlap part, total breaking and difference the negative
sign, and the gluino equation has zero response. For unassigned
positions the signs and individual charge projections are those
of Mixed (1) and Limit §2, with the positive derivative on the
original independent argument.

I compared Fixed limit §§1–4, Sewing (2) and §4, Grid §4, Bilinear
(10), Double §3 and Volume. Projection from fixed $t$ to $s$ is
bounded. The smaller widths remaining on the Haar side below the
historical grid threshold can be replaced by their unmarked means
using the variance and long-link bounds of Grid. Shrinking nested
contacts use the fourth power of the selected width ratio, with
unequal corners bounded in $L^2$ by $O_d(u^2)$. Only axial
coordinates survive on the active doubles. The smooth joint
extension follows by summable Fourier products on compact lifts
with enough derivatives for diagonal evaluations.

The unchanged-integrand choice $(1,1,0)$ reaches Completion (1)
with the identity initial change and one physical tensor per
assignment. This is equality of limits. For $(0,0,1)$ the
historical comparison uses the substituted physical list and its
microscopic physical scalar correction at the historical delayed
$t(N)$. Both observed limits agree at fixed $d,s$, proving (4)
without exchanging $t$ and $t(N)$. In particular the local
bilinear exponential implements all signed complementary removals
of Audit §3. The path removal acts inside the integral. The
inverse requires the fine data. Without the prescribed operations
the axial double already gives a mismatch.

## Independent checks and limits of the decision

I ran in-memory `OPENBLAS_NUM_THREADS=1 python3 -I -B -W error -`
diagnostics. With seed 3052820 a periodic signed-array test covering
wrapped offsets gave 4,860 matching translated entries and 2,340
matching coarse evaluations. Reversing the anchor shift failed
all 108 cases. I checked 4,480 exact four-dimensional volume
identities and their squared gain factors. The 24 proper signed
coordinate rotations gave 819 entry moments through degree three,
648 tests each of paired annihilation and volume preservation,
1,944 shared-edge tests and 13,824 common-suffix cancellations.
Independent copies lost 216 nonzero shared-edge readings.
I also checked 8,750 exact four-dimensional polynomial quadratures
against the coincident-corner ratio and the first-order error.

In a synthetic exterior model with seed 3052821, twelve labels,
four spin generators and two history terms, all eight switch
choices in five orders passed both inversions, 31,530 nonzero
coefficient comparisons, 640 restrictions and 3,306 complementary
checks. Reversing the attachment or its numerical subtraction
failed each of the 20 restoration cases. Using a separately
averaged path subtraction failed all 20 path-removal cases.
These finite diagnostics test bookkeeping only.

The decision assumes the fitted massless SU(2) adjoint Majorana
half-overlap, all four antiperiodic spin axes, periodic gauge
links, fixed collar and orientation, zero angle, trivial imposed
center, positive exponent, all saturations and one original
vacuum division. It uses the common increasing schedule and
selections, fixed orders, at most one odd physical position,
the Registry bilinears and smooth local data, the prescribed
transport widths, site and counting budgets, lifts and graph tests.
The subsequent selected period limit concerns only the stated
local reads. Multiple intersecting nonlocal odd occurrences,
unrestricted higher composites, the remaining gauge derivatives
and full Ward compatibility are open beyond this result.
This conditional internal AI review confers no grade or milestone
change and supplies neither formal verification nor external
refereeing.

Signed by OpenAI Codex GPT-6 /root/contact_review under Li Botao.
