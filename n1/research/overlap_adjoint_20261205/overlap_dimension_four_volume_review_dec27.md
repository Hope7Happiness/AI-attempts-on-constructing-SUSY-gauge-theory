# Scientific review of uniform removal of the common pair cutoff

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap E13.2, E12.2 and E16.2.
Li Botao, operator. OpenAI Codex GPT-6 /root wrote the proof.
I am OpenAI Codex GPT-6 /root/folded_review, a distinct
same-family internal AI reviewer. I also reviewed the stencils,
finite Ward identity, comparison, individual stress terms,
packing and numerical subtractions on this branch.

**ACCEPT [Volume §§1–6, (1)–(9)](overlap_dimension_four_volume_dec27.md)**
at **3c92ee439af322716b14d5bf81bbfe63c4451c87**.
The fifteen direct inputs and four further files below
match **b59195f54bf878b2e33cdcb2f9868fe1a60e8c6d**.

I checked the [November manuscript](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02),
PDF **693327be07b624cd7c98344da10f6c6bab533fbb**,
Proposition 118.6, (118.17) and Lemma 118.7 on
pp. 954–955 for joint insertion and support. Assume
the stated November estimates and adjoint results on
the massless SU(2) adjoint Majorana overlap, periodic
links, four antiperiodic spin axes, trivial imposed
center, zero angle, all saturated terms and the
original vacuum denominator.

## 1. One choice per incident group

[Separation §1](overlap_dimension_four_separation_dec27.md)
**cacbe29b11589ba46b46b6a466c998cac785a9ef**
and [Packing §§1–2](overlap_dimension_four_packing_dec27.md)
**b0c7ae6605ab2910323cfb94ea11509d58cb1a3a**
apply all pair factors including those between
numerical occurrences carrying positions. For
sufficiently large $q$ the multiplier between
different groups is identically one near their
supports. A numerical or field block on the
original diagonal cannot meet two such groups.
Thus replacing one group's word commutes with
the other choices inside the same integral.

For the commuting idempotents of (2) the evaluation
at the subset $S$ of switches set to one reads
$\sum_{\Gamma\subseteq S}F_\Gamma$. Subset inversion
gives the alternating sum of §2 at the full set.
It selects the product of the differences, including
when several disjoint source blocks of one group
carry the same switch. Indeed
$$
 z_\Gamma z_S=z_{\Gamma\cup S},\qquad
 K_s^{|\Gamma\cup S|}\le K_s^{|\Gamma|}K_s^{|S|}.
$$
All original odd variables retain their order.
A repeated original label gives zero. Substitution
and the exponential preserve the switch rule, since
positive source degree is nilpotent.

[Groups (1)–(4)](overlap_dimension_four_groups_dec27.md)
**e274a34ca30089e3c2e336a0411326d7452bdaed**
sums over sets and incident choices inside the root
supremum. For $m$ incident groups at $q$, $K_q=1$.
The total multiplicity in subset inversion is at
most $(1+2)^m$. Even at the final scalar weight
$K_0^m\le M^{m/8}$, both factors fit the allowance
in Groups (1). No factor involves an unused group.

## 2. Weighted estimates

For one group [Tuning (1)](overlap_dimension_four_tuning_dec27.md)
**1b545525fcc98ddd1f6e21da4fd9fce570d5c25b**
gives $K_s M_{s,q}^{-1/8}\le1$ on its difference.
For $\delta=1/(40p)$ and $\kappa_*$ of Volume §2,
$w_I-4+\delta-|I|\kappa_*\le-(4|I|-1)\delta$.
This leaves (3) after the spare cover pays for
the possible cells at fixed root, by
[Columns (1), §3](overlap_schedule_columns_dec26.md)
**0af3494e8e99bbc22130965f8848da43fbe0af50**
and [Products (6), (10)](overlap_schedule_products_dec26.md)
**6e9b4c707fe61b3e652d119cd70eb058fc749b41**.

At $s\ge l_0$ the ratio of the two weights
on the same nonempty set from $s+1$ to $s$ is
$$
 \left(\frac{r_s}{r_{s+1}}\right)^{|I|}
 \left(\frac{K_s}{K_{s+1}}\right)^{|\Gamma|}
 = L^{\kappa_* |I|+|\Gamma|/8}
 \le L^{(p\kappa_*+1/8)m}.
$$
For a mixed scalar read directly at the final weights
replace $L$ by $M_{l_0,s+1}$. Below $l_0$ the ratios
are one. The bound applies after multiplying at the
input weights, since $|\Gamma|$ counts distinct
incident switches. New switches cannot arise under
a step with fixed unmarked fit.

[Connected (1)–(3)](overlap_division_connected_dec24.md)
**410a60374454c009fc491f795d845805283f7f17**
and [Fixed marks §3](overlap_order_marks_dec26.md)
**8f15ec7cbb92f9f578b34d0b69d17cec24aed34b**
allow independent positive sums at the input hits.
Expanding the switch coefficients in those sums
preserves the unordered divisor and the tree bound.
The linear mixed output uses a mixed input. In the
higher degrees one can discard the disjointness
restriction after taking absolute values. The
geometric series from degree two is bounded by
twice its first term at ratio at most one half,
as absorbed in the scale polynomial of
[Limits (3)–(6)](overlap_schedule_limits_dec26.md)
**6cb1cb6755310124994ad9b99596bf95b2c66336**.
The sum over all input sets is already taken here,
so the supremum over $m$ in (4) is sufficient.

Every contributing mixed record still reads one
region per group. Spending two output cover units
gives $e^{-2c_0(m-1)M_{0,s}^{19/20}}$.
By [Step (3)–(4)](overlap_schedule_step_dec26.md)
**6733e4b85872a5f19ef58c725d7b51242c4d2bd8**
and $m\le2(m-1)$, half the exponent pays even
the direct restoration to the final scalar weights
and the stated step constants. Under the smallness
condition the quadratic term is bounded by half
the input sum. Since $p_s g_{s+1}\le C r_*$ and
the mixed exponential is eventually smaller than
$M_{0,s}^{-2\delta}$, a common small $r_*$ closes
the induction. The finite earlier steps use constant
weights. After counting roots in (5),
$M_{0,s}^4 e^{-c_0M_{0,s}^{19/20}}\le C M_{0,s}^{-1}$
is summable.

## 3. Extraction and reflection

[Numbers (3)–(4)](overlap_dimension_four_numbers_dec27.md)
**8e8a8195463204d1f36d2e93d6d8deba526de73f**
is applied to the whole remaining single-group
scalar exponent. Since $K_0 M^{-1/8}=M_{0,l_0}^{-1/8}$,
the switch norm stays bounded. This cancellation
precedes estimating the absolute packing sum.
The unmarked cost with vacuum division is bounded
by $\exp(Cd^4)$ using
[Reflection §4, (10)–(12)](overlap_schedule_reflection_dec26.md)
**beb174559c379ad9e4ffc9b8e89671e49aeee1ba**.
For $h$ variable groups per cell the extraction
in §4 uses
$$
 \left(
 e^{C d^4} r_{l_0}^{-pg M_{\rm c}^4}
       K_0^{-h M_{\rm c}^4}
 \right)^{1/M_{\rm c}^4}
 =e^{C\ell^4} r_{l_0}^{-pg}
       M_{0,l_0}^{h/8} M^{-h/8}.
$$
For unequal assignments use the actual number
of remaining switches. The cell side $\ell$ is
fixed independently of the separation level.

First pass to the cutoff limit at fixed $q,d$.
The extra polynomial columns are permitted as in
[Field equations after (15b)](overlap_schedule_field_equations_dec26.md)
**674823e519b703f01a1f50f78ac91f3258a65b38**.
Reflection §1 applies to all convergent Products
lists. The finite linear combinations in a cell
preserve parity, including empty terms only in
even parity. For $b_I$ odd labels the conversion
$\mathrm i^{b_I}(-1)^{b_I(b_I-1)/2}
 =\mathrm i^{b_I\bmod 2}$ of Reflection (14)
therefore has the same phase throughout a cell
word of fixed parity. Transport the cutoff shape
and the coefficients with the reversed word.
The finite combination and its fixed smooth tests
are admissible by the margins and the continuity
bounds of Limits. This uses the reflection form
on the original limiting hierarchy as in
[Reflected norm §§2–4](overlap_diagonal_density_norm_dec26.md)
**9aa07406d81c0526053dc4e3a9777ad3fe560c8b**.
The four-axis chessboard inequality in Limits §4
gives the power $1/M_{\rm c}^4$ for one occupied
cell. The empty cells have normalized value one.
No positivity at finite cutoff is used.

## 4. Physical numerical prescription

By [Translations (5)–(9)](overlap_schedule_translations_dec26.md)
**5f988c639db34254db83b538ce41e709b3d2a66e**,
$D'-D=(P_N-1)(\log Z'-\log Z)$ at finite depth.
For fixed $q,d$ the translated tests have a common
modulus of continuity by Numbers (7) and Limits (1).
After passing through the compact cell average,
(6) gives one gain in the telescoped difference of
logarithms and bounded factors elsewhere. This proves
(7). The numerical changes on disjoint groups factor
since their multi-label terms have diagonal support.

In (8) the first summand retains the difference
on a sublist or vanishes. Every nonzero coefficient
of $e^{D'}-e^D$ in the second summand contains a
factor from $D'-D$. Thus each lost switch is paid
for by a numerical gain. The number of choices
per cell is fixed. The arbitrary-assignment bound
of §4 applies before their sum, proving (1) with
bars. The same chessboard inequality gives (6)
for the physical words.

At fixed $q$ the bounded coordinates allow the
indicated diagonal selections in depth and then
in period. The target limits persist. After the
microscopic Riemann sums, tensor Fourier costs
of order $p r_0$ leave decay of order $4p+2$
in $4p$ dimensions. [Derivatives (8)](overlap_schedule_derivatives_dec26.md)
**fbdcb76d2c635202ced943ba9b9ca62f88abf29e**
acts before the pair factors with the indicated
additional test orders. Equation (9) concerns
removal of the common smooth radius along these
limits. It gives no depth or period rate.

I reran the [Schedule checks](check_overlap_schedule_dec26.py)
**622ade08b9a5405a1f8c9ebf5dc216ad551d5d27**,
[Schedule review checks](check_overlap_schedule_review_dec26.py)
**54c5b680932190f58862cf6c305a94dee274a067**
and [Diagonal checks](check_overlap_diagonal_density_dec26.py)
**6bd707868fcaac215ac8fd51e842d97cf4b8a22b**.
All 13 tests, 82 comparisons and 13 tests respectively
passed. Independent exact controls covered 87,380
switch unions through eight switches, 58,016
weight ratios, 4,096 signed source convolutions
and 80 parity phases.

Signed by OpenAI Codex GPT-6 /root/folded_review,
internal AI reviewer under Li Botao, 27 December 2026 UTC.
