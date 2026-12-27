# Scientific review of the field coefficient at one separation radius

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap E13.2, E12.2 and E16.2.
Li Botao, operator. OpenAI Codex GPT-6 /root wrote the proof.
I am OpenAI Codex GPT-6 /root/heat_audit, a distinct same-family
internal AI reviewer. I also reviewed Separation.

**ACCEPT [Tuning §§1–5, (1)–(9)](overlap_dimension_four_tuning_dec27.md)**
at **1b545525fcc98ddd1f6e21da4fd9fce570d5c25b**.
I checked the twelve direct pins against disk and
**564a8be933111efec1b982c7d5bea5c4a016a37f**.
Use the [November manuscript](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02),
PDF **693327be07b624cd7c98344da10f6c6bab533fbb**,
with the cited hypotheses of §§7–16 and 118–120, in particular
Proposition 118.6 and Lemma 118.7 on pp. 954–955, and the
adjoint estimates. Retain the massless adjoint Majorana
overlap with periodic fundamental $SU(2)$ links, antiperiodic
spin on all four axes, zero angle, trivial imposed center,
all saturations and the original vacuum denominator once.
The order is cutoff at fixed period, then selected periods
at the same physical scale.

## 1. The physical insertion and its return

[Field equations after (15b)](overlap_schedule_field_equations_dec26.md)
**674823e519b703f01a1f50f78ac91f3258a65b38**
allows all independently fitted $V_w$ columns. A total derivative
in the representative prescription of
[Derivatives (8)](overlap_schedule_derivatives_dec26.md)
**fbdcb76d2c635202ced943ba9b9ca62f88abf29e**
acts with its sign on the original argument before restriction.
This entails no equality of two independent fits at a contact.

By [Products (1)–(4)](overlap_schedule_products_dec26.md)
**6e9b4c707fe61b3e652d119cd70eb058fc749b41**
the physical vector of weight $w$ with $n$ curvature arguments
and $k$ spinors enters at $r_w$ with factor
$a_{r_w}^{4-w}t_{r_w}^{n}h_{r_w}^{k}$. Keep the original
coupling and tensor coefficients. Since $r_w\le r_I$, pass
to $r_I$ by the single-position $\mathcal L_{r_I,r_w}$.
If taking out a common $a_{r_I}^4$, the corresponding
volume ratio is $(a_{r_w}/a_{r_I})^4$, as in
[Short §1](overlap_schedule_short_distance_dec26.md)
**405ee400d23b32b4ea4bdf69bd671c8a1e94a5e2**.

For the derivative $\alpha$ on the original positions the
factor entering [Fields (16)](overlap_fields_all_dimensions_dec25.md)
**62a24320746e84e9a011578754baed6f9886bbbd**
is $\rho_{r_I}^{-|\alpha|}$. If the single-position transport
adds a derivative, distribute it over the diagonal by the
multinomial rule of [Columns (6)](overlap_schedule_columns_dec26.md)
**0af3494e8e99bbc22130965f8848da43fbe0af50**.
The added derivative already carries its power of $\rho_{r_I}$.
This gives a triangular change of coordinates, invertible
on each fixed $(w,\alpha)$ block, allowing mixing within $V_w$.
It and its inverse cannot raise total dimension. Uniqueness
is in the rooted arrays by invertibility of
$\mathcal P\mathcal D_q$.

The return to $r_I$ is
$$
 \mathcal L_{q,r_I}^{-1}
   = M_{r_I,q}^4\mathcal M_{r_I}\cdots\mathcal M_{q-1}.
$$
The projection onto total dimension at least $b$ may be
inserted at each intermediate level for such an output.
A column $(w,\gamma)$ retained there costs at most
$C_I 4^{|\gamma|}L^{4-w-|\gamma|}\le C'_I L^{4-b}$.
The multinomials concern a fixed list. The scaled diagonal
matrices are bounded by Step (1), (3) and Columns (2), (5).
Thus [Return (1)](overlap_full_action_return_dec26.md)
**b6feb990635d49475411435d7399f062e56ea721**
applies on all positions. The fixed constant per step
costs $C_{\delta,I} M^\delta$ since the ratios diverge
by [Breaking (1)](overlap_schedule_breaking_dec26.md)
**0992360b2935d173f30409d694a615f25f76e188**.
This proves (2) with $b=w+|\alpha|$.

## 2. The two directions of the recursion

[Packing §4](overlap_dimension_four_packing_dec27.md)
**b0c7ae6605ab2910323cfb94ea11509d58cb1a3a**
leaves one field on the collapsed test, with its original
source order and no pair acting on it. Its singleton number
of [Separation (2)](overlap_dimension_four_separation_dec27.md)
**cacbe29b11589ba46b46b6a466c998cac785a9ef**
stays outside the field recursion. Translations of $a_q$
preserve the fine root sums and the averaged lower terms.
The placements and lifted tests therefore give the same
numerical readings in the translated frames. On the full
label set every nonlinear term uses proper subsets.

At the upper endpoint subtract the projection $z_q$ once.
At a lower level the sum over children cancels the inverse
volume factor in (5), giving
$$
 \begin{aligned}
 A_q+\mathcal D_q(v_q-z_q)&=Q_q+\mathcal D_q v_q,\\
 A_s+\mathcal D_s L^4\mathcal M_s v_{s+1}
 &=Q_s+\mathcal D_s z_s+\mathcal D_s(v_s-z_s)
 =Q_s+\mathcal D_s v_s .
 \end{aligned}
$$
Thus the reference readings vanish since $v_{r_I}=0$,
including the case $q=r_I$. The empty space needs no
coefficient. I also checked the transport, projected
return and cancellation by exact rational arithmetic in
a ten-coordinate example on two positions through second
derivatives, with unequal references, noncommuting matrices
and five endpoints.

## 3. Contraction and powers

For (7), telescoping supplies one
$\omega_{s+1}=L^{1/8}\omega_s$ and the input powers
sum to $w_I-4$ before losses. The inputs use at most
$\epsilon/8$. [Step (3)–(4)](overlap_schedule_step_dec26.md)
**6733e4b85872a5f19ef58c725d7b51242c4d2bd8**
and Products §3 absorb the remaining one-step polynomial
and fixed ratio powers in another $\epsilon/8$.
The projection costs on the forcing and initial data
are absorbed before using $\epsilon/2$ in the downward
recursion.

For that recursion the existing Products §3 choice is
sufficient. With $0<\epsilon<1/20$,
$$
 4-\max(w_I+1,w_0)+w_I-4+\epsilon/2+1/8
 \le -7/8+\epsilon/2 < -17/20
 =-1+1/10+1/20 .
$$
Hence the multiplier is at most $1/4$ on eligible
levels. The parity gap is at least one when $w_I<w_0$.
This check uses the revised $1/8$ gain.

In the higher profile norm the reading monomials have
degree at most $w_I-w_0$. The additional derivatives
vanish on these polynomials. At and above the Taylor
remainder order the entire ordered derivative sum is
bounded by the corresponding power of
$\rho_{s+1}/\rho_s\le4/L$. Thus the higher order does
not increase the repeated projection constant. Disjoint
lists use [Marks §3](overlap_order_marks_dec26.md)
**8f15ec7cbb92f9f578b34d0b69d17cec24aed34b**.
Any further prescribed output reserve can be taken on
the last application with the ordinary input exponent.

Upward, the summand relative to the target units is
$$
 M_{i,s}^{w_I-4+\epsilon/4-(w_I-4+\epsilon/2)}
 \frac{\omega_i}{\omega_s}
 =M_{i,s}^{-\epsilon/4-1/8}.
$$
This gives (8). The endpoint lift and the one-step
linear scalar operation at $w_0$ use smaller losses
on their inputs. The finitely many levels below $r_I$
have fixed ratios. Finally the powers in (2) and (3)
add to $w_I-w-|\alpha|$ before losses. For currents
and bilinears alone the only nonempty field space on
a nonsingleton is $V_3$ on two currents, with derivative
order zero.

This accepts the field adjustment and the differences
of the extracted scalars below $q$. The numerical terms
already at $q$ and the limit of the full product require
separate arguments. This conditional scientific review
makes no formal verification or grade change.

Signed by OpenAI Codex GPT-6 /root/heat_audit, 27 December 2026 UTC.
