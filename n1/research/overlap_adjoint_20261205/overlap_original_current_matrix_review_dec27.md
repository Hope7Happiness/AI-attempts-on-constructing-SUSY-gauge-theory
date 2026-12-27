# Scientific review of the original and conserved current products

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap E13.2, E12.2, E08.2 and E10.2.
Li Botao, operator. OpenAI Codex GPT-6 /root wrote the proof.
I am OpenAI Codex GPT-6 /root/heat_audit, a distinct same-family
internal AI reviewer. I also reviewed Applications.

**ACCEPT [Current matrix §§1–3, (1)–(7)](overlap_original_current_matrix_dec27.md)**
at **acf29996bf35b5d5b40bd7b2b3ae0c87598527e7**.
The 15 direct inputs agree on disk and at
**162c625a361760113aaae4d3f4897855623f6c65**.
I verified the [November manuscript](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02)
PDF pin **693327be07b624cd7c98344da10f6c6bab533fbb**.
Use the stated adjoint inputs and November §§7–16 and
118–120, especially Proposition 118.6 and Lemma 118.7
on pp. 954–955. Retain the massless $SU(2)$ adjoint
Majorana overlap, periodic fundamental links, antiperiodic
spin on all four axes, zero angle, trivial imposed center,
all saturations and the original single vacuum denominator.
Take the cutoff limit at fixed period before the selected
period limit at the same physical scale.

## 1. Finite tensor identity

Use the Euclidean contractions of [Regulator parts (6), (9)](overlap_schedule_regulator_parts_dec27.md)
**c842152274a6436ce4f478aa7aa5ff5cf396eec9**.
Contracting the two middle Clifford generators in the
iterated trace projection gives $4/16=1/4$.
The commutator in (9) gives $2T'=2T+S$, with
$S^\flat=0$ and $(T')^\flat=T'$. Thus
$$
 \begin{aligned}
 a_N\Lambda_N (J_N^{u_N})^\sharp(g)
   &=(\hat u_1-\hat u_2/2)S[g],\\
 a_N\Lambda_N (J_N^{u_N})^\flat(g)&=\hat u_2 T'[g].
 \end{aligned}
$$
Smear both lines with the same $a_N/(ht_N)$ of §1.
By [Breaking (8)–(9)](overlap_schedule_breaking_dec26.md)
**0992360b2935d173f30409d694a615f25f76e188**
the first ratio in (1) tends to one. Nonvanishing of
$\hat u_2$ eventually at sufficiently large selected
periods uses Regulator parts Theorem 3(b). The second
line requires no inverse coefficient to take its limit.

In [Conservation (2)–(3)](overlap_physical_current_breaking_dec26.md)
**477bdb1d3696b666bd5bb1da8248c4c04b4c15c4**
the inverse of the summed transport is
$a_N^4(M_{N-1}^2)^{-1}\cdots(M_0^2)^{-1}$
in prescription 2. This is exactly the lift of
[Products (3)–(5), (8) and §4](overlap_schedule_products_dec26.md)
**6e9b4c707fe61b3e652d119cd70eb058fc749b41**
on the lowest odd columns. There is no lower column
or singleton scalar. Each partition contributing to
the forcing uses a given position once. The linear
return maps and the scalar Taylor extraction preserve
multilinearity. [Translations (5)–(6)](overlap_schedule_translations_dec26.md)
**5f988c639db34254db83b538ce41e709b3d2a66e**
averages the scalar exponent coefficient by coefficient.
In every partition of the final exponential the chosen
slot again belongs to exactly one block. Thus each
first input in (2) supplies its own ratio even inside
a numerical block. Both Clifford projections are even,
so the underlying permutation sign is unchanged.

By [Limits (1), (8)–(9) and §4](overlap_schedule_limits_dec26.md)
**6cb1cb6755310124994ad9b99596bf95b2c66336**
each fixed basis component has the required distributional
limit on the common subsequences. A finite expansion
of each current in the 24 low odd fields allows all
convergent vectors at once, also for a joint test and
additional fixed polynomial positions of arbitrary
dimensions. Use the same input operation in the
partition expansion of any fixed admissible change.
Use the separate physical factor $\kappa$ at each
current in its own channel.

For [Applications §1](overlap_dimension_four_applications_dec27.md)
**b489b2071233e84bd24a85cc9af2ab35f85c9fd4**
at $e=0$, the dotted divergence of the lower right entry
is the first line of [Pair (14)](overlap_schedule_pair_contact_dec27.md)
**4dbf7a9d6d18680eb6120b44600230a80212d871**.
Projection of the second slot commutes with that
operation. Projecting out the trace of the first slot
requires subtracting its own profile divergence.
Regulator parts Theorem 3(a) excludes setting that
divergence to zero on all separated words. Restoring
both slots requires both cross terms, with no exchange
of the labels. The undotted divergence has the overall
minus of the second line of Pair (14) in this order.

## 2. Completion of the breaking rows

The normal form is linear. In Regulator parts §2 the
coefficient of the gauge equation divides the last
reading by $w(\mathcal E_2)_{x_3}$, eventually nonzero.
Subtract this multiple of its vector. The remaining
$(v;x_1,x_2,0)$ gives $\kappa^i_N=(x_1,x_2)-v$.
On the two centered divergences the last reading
and $v$ vanish and the $x$ readings are the respective
unit vectors. On the residual the last reading and
$(x_1,x_2)-v$ vanish. This explains why a fixed choice
of gauge coefficients extends linearly when the
current and residual completions use different rules.

At fixed $d$, Regulator parts (5) applies to the
normalized residual. Conservation §4 applies the
translation scalar correction to the entire source
polynomial with one distinguished label. Every term
incident on it in the logarithm retains the small
factor. Multiplication by $k_1$ of modulus at most
one preserves the bound of order $a_N^{1/20}$.
[Full rows (1)–(3)](overlap_complete_breaking_dec26.md)
**5a929d45142dc5b2042a37236fb186f63c0bc7cb**
identifies the opposite charge contributions as
$\mathcal E_1^{(+)}$ and $-\mathcal E_2^{(+)}$.
Use the separate completions of Breaking (16a) on the
selected sequences. The negative-charge row pairs with
the charge $+1$ projection of the entire spectator word.

Both coefficients on the right of (4) have a minus
from the centered summation by parts. For an individual
part, the first coefficient is bounded and tends to
zero. Replacing the completed projections by their
fixed-period limits therefore costs $o(1+|\ell_N^i|)$.
For the sum, Regulator parts (3) gives
$$
 \frac{k_1}{\hat u_1-\hat u_2/2}
 \left(\frac{\hat u_1}{k_1}-1-\frac{\hat u_2}{2k_1}\right)
 =1-\frac{k_1}{\hat u_1-\hat u_2/2},\qquad
 \frac{k_1}{\hat u_2}\frac{\hat u_2}{k_1}=1 .
$$
Add at finite cutoff. The exact coefficient of the
gauge row is $q_N-1$. Removing it leaves the negative
flat divergence in (6). The $O_1$ term contributes
the negative sharp divergence in (7). Thus (7)
retains $\mathcal E_1-q_N\mathcal E_2$, consistent
with the factor $-\kappa$ in Pair (5). The gauge
assignment must be identical in the two expressions.

In [Supercurrent (7), (14)](overlap_supercurrent_separated_dec25.md)
**c7243f773b7215c5e43a3654569860108ad099b8**
the opposite antiperiodic faces cancel in summation
by parts since the current and test have the same
transition. For either bare current component with
respective coefficients $x_i,v_i$, the exact profile is
$$
 -x_i\partial_\mu^c f+v_i\partial_\mu f
 =-(x_i-v_i)\partial_\mu^c f
             +v_i(\partial_\mu-\partial_\mu^c)f .
$$
The last difference requires three extra test
derivatives for the bound of order $a_N^2$. Its
completed contribution is bounded in reference
coordinates by $C_{\epsilon,d}a_N^2 M_{0,N}^{2\epsilon}$,
which tends to zero for $0<\epsilon<1$. This uses
the counters of the actual difference profiles.
A fixed change first expands every block including
the distinguished current. Only a surviving singleton
uses the row comparison again. The event and retained
evaluation statements follow on the resulting limiting
polynomial expressions by Applications §§2–5.

## 3. Independent controls

I represented four Clifford generators by flips of
two occupancy bits with phases in $\{1,-1,i,-i\}$,
using integer pairs for the coefficients. I checked
the two projections on 64 matrix columns and tested
both equations of §1 on all $3^6$ curvatures with
components in $\{-1,0,1\}$, four input spin states
and three mixing vectors, giving 8,748 cases.
In a signed partition polynomial with two through
four current slots and two extra positions I compared
projecting the block coefficients with projecting
the entire tensor. All 56 comparisons passed with
7,448 partition contributions per method. Skipping
the scalar projection failed in all 56 comparisons.

On antiperiodic circles of three through eleven sites
with seven spacings and eight profile degrees, all
504 summation identities held. Reversing the sign of
the profile remainder failed in every case. Using
a periodic profile difference failed in 503.
I checked 5,760 rational single-part identities
and 960 sums with $\ell_N^1=N$, $\ell_N^2=-N$,
the six coefficients summing to one and $q_N\to1$.
For this last test I iterated $r\mapsto1/(2+r)$
starting at $1/2$ and took $q_N=2r/(1-r^2)$ after
each iteration. The positive fixed point $\sqrt2-1$
gives the claimed limit.
Changing the gauge reading on only the subtracted
side by $1/(q_N-1)$ changed every sum by $-1$.

[Physical current checks](check_overlap_physical_current_dec26.py)
**45cc4afc6cbd3790f354f512cde9a4091d1b2f4a**,
[Regulator parts checks](check_overlap_schedule_regulator_parts_dec27.py)
**aa84d5df16dee250be71c655c6fa58f3d35c08f7**
and [Pair checks](check_overlap_schedule_pair_contact_dec27.py)
**f5ccbdae52fc604420fbae1e96a955798446419b**
passed with 13, 2,927 and 1,080 checks respectively.

Acceptance is for fixed finite lists under the stated
assumptions. It gives no separate bound on the residual
gauge term at coincidences, no bound on the individual
$\ell_N^i$ and no result for measurements started at the cutoff.
The finite controls test algebra. This internal review
excludes grading and formal verification.

Signed by OpenAI Codex GPT-6 /root/heat_audit, 27 December 2026 UTC.
