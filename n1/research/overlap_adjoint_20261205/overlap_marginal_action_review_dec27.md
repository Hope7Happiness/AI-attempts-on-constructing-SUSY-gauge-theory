# Independent review of the measured weight-four equation action

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap E10.2, E08.2 and E12.2.
Li Botao, operator. OpenAI Codex GPT-6 /root wrote the proof.
I am OpenAI Codex GPT-6 /root/heat_audit, a distinct same-family
internal AI reviewer. I also reviewed Period, Euler, Deletion and
Calibration.

**ACCEPT [Action (1)–(8)](overlap_marginal_action_dec27.md)**
at **242ae025cd1b92389f7ad0a68404fffe58ac972f**, tree
**62c1190b76e7dbc26d4ae797fdc90b82a1ba2e45**, proof blob
**66598fccb82da60918af05e0fa2f2da9ce6daeb5**, input
**732c861b8974a7bcf8cac56e4530b9c7dc7f4b6d**.
I checked all seventeen local inputs at both commits.
I use [Hits (1)–(8)](overlap_marginal_hits_dec27.md)
**040b0ea1ceb9c61557941c00b36f3505e49a0d6d** as an input
[separately reviewed](overlap_marginal_hits_review_dec27.md)
by /root/folded_review, review blob
**7f3340d4fc6b7c53672ee80be330f038d901dcb3**.
I checked the earlier reviews of
[Incidence](overlap_variation_incidence_review_dec27.md)
**23e38a9123a5120ec312a658367802c0b5c1b865**,
[Deletion](overlap_variation_deletion_review_dec27.md)
**06ab1cf68795daf43ceeb60bcda48912e27b87a5**,
[Test](overlap_variation_test_review_dec27.md)
**a035f2647477b27842da84aa6a50cceb5a0664a4** and
[Calibration](overlap_variation_calibration_review_dec27.md)
**37c6eba29c2c25f2f3af1a256c2362e2fe7d3422**.

Assume the cited estimates including §§7–16 and 118–120 of the
[November manuscript](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02),
PDF **693327be07b624cd7c98344da10f6c6bab533fbb**.
Proposition 118.6 and Lemma 118.7, pp. 954–955, use shared draws
and substitutions. Keep the selected massless adjoint Majorana
half-overlap on four antiperiodic spin axes, periodic fundamental
$SU(2)$ links, zero angle, trivial imposed center, the original
vacuum and all saturations.

## 1. Taylor order and row coefficients

Use the field dimensions of Hits §1. A derivative of a lower
field's test stays in that test. A derivative in a field stays
in its coordinate. By [Null (15)](overlap_schedule_null_operators_dec26.md)
a secondary row requires $W_A-|\beta|\ge4$. Every summand
$\Delta_i-4$ in Action (1) is nonpositive. Thus every label
in $A$ has dimension four and $\beta=0$.

To compute $K(A)^{\beta=0}$ in Null (19), take the formal Taylor
polynomial $h(x_0)$ constant in all incident relative variables.
For every nonempty proper subset $B$, the function $h_{B,\gamma}$
is identically zero in all remaining variables for $|\gamma|>0$.
Any subsequent derivative or linear contact applied to this
function is zero. For $\gamma=0$ the same polynomial passes to
the next step. Induction in Null (20) thus uses only the initial
contacts $K^0$ and zero relative coefficients. Derivatives in
$x_0$ on the resulting one-variable test are allowed.
The fixed readings and projection of Null (15) consequently
give the same row at every sufficient Taylor cutoff $p$, before
taking a limit and independently of the complementary labels.

The 24 summation-by-parts rows have zero raw variation.
The $85-69=16$ remaining rows have one undifferentiated
gluino multiplier since $5/2+3/2=4$. A gauge force would
require at least $3+3/2$. In the order $DX$, multiplier,
include Null (13) in the reference conversion and put $a_r^4$
outside the signed coefficient $\alpha$ of Action (2).
The odd multiplier and the antisymmetric transpose in
[Deletion (2)](overlap_variation_deletion_dec27.md) give
$$
 -2a_r^4 h_N^{-2}[(1-D)C^{-1}]^T\alpha X
   =(1-D)(2a_r^4 h_N^{-2}C^{-1}\alpha)X .
$$
The site profile multiplies $\alpha$ inside $1-D$. Deleting
and reinserting the letter gives the same ordering sign twice.
Include the [Incidence (3)](overlap_variation_incidence_dec27.md)
sign once. All consumed labels are even and the complement
keeps its order.

For nonempty $A$ use Null (15) at $u=4$ with $c_N$ bounded
by (21), and $h_N^{-2}\le h_0^{-2}$ by
[Step (1)](overlap_schedule_step_dec26.md). For the empty
list use [Calibration (1)–(6)](overlap_variation_calibration_dec27.md).
Each source occurs once on disjoint sublists. Readings,
elimination and projection are linear in the marked input.
Finite bases therefore give (5) on unit balls, even when
the null component $n_N$ is unbounded.

## 2. Exact grouping

Apply the row identity and then Hits (1) at the original cutoff.
Each additional hit set $J$ lies in $I_4\setminus A$.
Fixing $B=A\sqcup J$ leaves each $A\subseteq B$ once, including
when repeated fields have distinct labels. The profile becomes
$f f_B$. Hits (8) acts on the signed matrix of the row, with
the negative readings from the $-D$ term. Keep the correction
in $m_{d,N}(\varnothing)$ on every input. The only error here
is the Hits remainder, bounded on each fixed list by
$$
 C_{s,d,I}M_{0,N}^{-1/3+1/12}=C_{s,d,I}M_{0,N}^{-1/4}.
$$
Incidence gives convergence of the measured sum separately.

## 3. Detection and the two limits

For $B=\varnothing$, Hits (1) gives the identity map in the
cutoff limit and Calibration gives both limits of its input.
For pure nonempty $B$ take [Test (5)](overlap_variation_test_dec27.md)
with its physical partner on the left. Each incident profile and
the row profile equal one on the common backward neighborhood
of Calibration §2. The dimension-three partner cannot be consumed.

Subtract the ordinary terms of (6) for all proper subsets at
their actual cutoff values. Their coefficients converge by
induction. Each remaining physical list has positive excess
sum zero. [Spin (2), (3), (9)](overlap_variation_spin_dec27.md)
and [Period (1)](overlap_variation_spin_volume_dec27.md) on
fixed matrix units give both limits for those measurements.
Thus the difference $J_{d,N}$ has both limits by Incidence.
In the remaining term the scalar spin signs commute with the
constant matrix and the common mask is unchanged. The six
observed columns change by $n(g)$ of Calibration (2).

Test §4 bounds the least singular values of $A_d,A_\infty$
below by $\gamma/(2C_t)>0$. At each sufficiently large fixed
$d$, left multiplication in (7) costs at most $4C_t/\gamma$
eventually. Consequently
$$
 \lim_{N\to\infty}n(g_{d,N}^{\rm net}(V;B))=A_d^{-1}J_d(V;B),
 \qquad
 \lim_{d\to\infty}A_d^{-1}J_d(V;B)=A_\infty^{-1}J_\infty(V;B).
$$
No growing unknown multiplies a limiting matrix error.
Antisymmetry in both ordered pairs and the diagonal sums in
Calibration (3) give (8). Fixed bases complete the induction
in multilinear map norm. Action (6) then gives convergence in
total variation at fixed period, followed by the local period
limit. [Limits §4](overlap_schedule_limits_dec26.md) gives the
joint tests by smooth expansion with diagonal restrictions.
Use one shared Haar image throughout.

## 4. Independent controls and scope

With exact rationals and seed 30512275 I used all subsets of
five labels at three scales. I applied noncommuting left and
right matrix factors to each row, including an inverse-scale
correction on the empty hit and linear growth on nonempty rows.
All 3,072 direct placements grouped into 729 row contributions
across 96 tests. Subtracting proper subsets and left inverting
recovered every matrix. Right inversion failed in all 96.
Discarding the empty correction changed all 93 nonempty cases.

Only the combined coefficients are recovered. Separate limits
of the summands, rank sixteen of the physical null map and
the gauge action remain open. No grade action.

Signed by OpenAI Codex GPT-6 /root/heat_audit, 27 December 2026 UTC.
