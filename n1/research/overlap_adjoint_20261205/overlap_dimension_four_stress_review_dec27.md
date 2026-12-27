# Scientific review of individual stress terms at unrestricted current degree

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap E13.2, E12.2, E15.2 and E16.2.
Li Botao, operator. OpenAI Codex GPT-6 /root wrote the proof.
I am OpenAI Codex GPT-6 /root/folded_review, a distinct
same-family internal AI reviewer. I also reviewed the
stencils, finite Ward identity and comparison here.

**ACCEPT [Individual stress insertions §§1–4, (1)–(4)](overlap_dimension_four_stress_dec27.md)**
at **394760428ddbeb1081768dadd0f44ae3843ed453**.
The twelve direct inputs and four further files below
match **b5ce4f3c891256093889d1dd3d6c48392486c0e6**.
Those predating the branch also match input main
**fa2f890aa4a1a41f19e956bf73db4257e8688d4c**.

I checked the [November manuscript](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02),
PDF **693327be07b624cd7c98344da10f6c6bab533fbb**,
Proposition 118.6, (118.17) and Lemma 118.7
on pp. 954–955 for ordered insertion and support.
Assume the cited estimates and adjoint results on the
massless SU(2) adjoint Majorana overlap with periodic
links, four antiperiodic spin axes, zero angle, trivial
imposed center, all saturated terms and one vacuum
denominator. [Selection (1)–(3)](overlap_full_action_selection_dec26.md)
**c47c278f5e4a4b6394f08b686e5bd419a4420732**
keeps the older limits on the common sequences,
cutoff first at fixed period and then selected period.

## 1. Extending the specified scheme

[Pair §1, Theorems 2–3](overlap_schedule_pair_contact_dec27.md)
**4dbf7a9d6d18680eb6120b44600230a80212d871**
uses the centered stress representative and the fixed
map $r$ of [Older fields Theorem 2](overlap_schedule_older_fields_dec26.md)
**9619a59c52f07cfea9d24405b46bfa1a675e0575**.
Keep the same low map in
[Comparison (1)–(2)](overlap_dimension_four_comparison_dec27.md)
**059e53b25251c0012c822f718b9d97aac76d3d14**.
By [Planes (1)](overlap_dimension_four_planes_dec27.md)
**979fba2686e3c288d1874050027cc99cd451dcd0**
the lower and profile derivative space and the null
space intersect trivially. There are $115-30-40=45$
remaining even directions.
[Ward numbers after (26)](overlap_ward_numbers_dec26.md)
**104952de812bf6e26c15c6c6e9cc9f2222f0ff49**
separates the stress trace from the axial divergence
as well as the traceless stress from the derivatives.
Charge and inversion exclude the undifferentiated
bilinears. Thus the ten symmetric components may be
chosen among the 45 with the prescribed lifts.

In [Inverse (2), (5)–(6)](overlap_dimension_four_inverse_dec27.md)
**61e94acd67b5cf80edba0475679ed38182c2cc8e**
the inverse off-diagonal entry is
$-U^{-1}B_{34}B_4^{-1}$, of order at most one
into bilinear profiles. This spends at most the
dimension difference $4-3=1$. In these coordinates
extend the changes of [Current contacts Lemma 1](overlap_current_contacts_dec26.md)
**45912f1080e1fef6680f00a638a5fa509117777d**
and Ward numbers Theorem 1 on the stated slots,
keeping the other low choices. Returning by (2)
acts on the actual profiles, as required by
[Minimal (3)–(5)](overlap_coinciding_ward_dec25.md)
**f8ccf51ae90be2654efbbb4f0c8cd2cd20f25d74**.
This gives an extension with unchanged singletons.

The resulting product $T'$ has $Z'[B\eta]=Z^1[\eta]$.
Apply this equality with the separated groups of the
low word $W$ included. Every derivative of a test
joining different groups vanishes at their common
diagonal. Each group retains all its internal
collisions. Joint compact tests follow by the finite
orders in Comparison. By
[Null operators Proposition 1](overlap_schedule_null_operators_dec26.md)
**bd745e458279910f444eaa5ad59139a968b680b9**
both $T'$ and Pair's $T^*$ are changes of the
same product. Center the singletons in both.
Compose the inverse change for $T^*$ with the
change for $T'$ in the source argument. Subtract
the number for $T^*$ evaluated on that argument
from the number for $T'$. This is (3).
[Orders §§1–4](overlap_full_action_orders_dec26.md)
**5abf7d1955d0baebcec3ca7903501f2fb9090f2a**
preserves the derivative bound in this composition.

## 2. Testing the relative field terms

On the full low list the only possible field
change is a derivative-free bilinear on two odd
positions. Pair (3) and the equality for $T'$
agree on the pair with a separated bilinear and
on its vacuum value. Subtracting the vacuum value
times the exterior mean cancels the number.
The positive matrix of
[Low contacts (4)](overlap_current_comparison_contacts_dec26.md)
**4672fd94a4703353106bbe6690ebfc8e80f1a6c3**
then kills the field coefficient. The difference
of the low vacuum logarithms gives zero for the
remaining integrated number. This proves equality
of the changes inside each low exterior group.

For one stress let $j_0$ count currents of both
chiralities and $b$ count bilinears. Twice the
available dimension including derivatives is
$8-j_0-2b$. For odd $j_0$ it must be at least
seven for a field, hence $(j_0,b)=(1,0)$.
For even $j_0$ it must be at least six.
Positive low degree leaves $(0,1)$ and $(2,0)$.
Each saturates its bound, so no derivative acts.
Every split into chiralities satisfies Pair 2(c).

In Pair §3, Step 5 the normalized exterior test
$G_W$ cancels any common numerical factor.
At the first differing field block its monomial
kills all positive active degrees. For its output
$O$ on the diagonal profile $g$, the tested
difference is therefore
$$
 \omega(O(g)W)-\omega(O(g))\omega(W)
$$
with the common source order. An odd output has
the parity of the inputs it replaces, including
when the exterior singleton is odd. Fix all but
one profile to one near the support of the last
profile. This realizes arbitrary compact $g$.
[Matching §§2–3, (5)–(6)](overlap_current_comparison_matching_dec26.md)
**9c23f465cfcad44dbf2c060a7dcee0ae5415b5a1**
supplies the full 24 odd and six even directions
as separated tests. Pair 2(c) makes the tested
difference zero. Applying this first to the two
pairs, then to the triple, eliminates all three
field coefficients. No assertion of independence
of the individual terms in the Ward sum is needed.

## 3. The residual number and its sign

Take the vacuum logarithm on both sides. The
part of older minus common linear in the stress
source is the unique integrated $u$, modulo total
derivatives. The single stress mean is zero.
Parity excludes odd current count. Its derivative
order satisfies (2), hence at three currents of
each chirality it is at most $1-b$. Eight currents
require $b=0$ and order zero. Above eight no such
term occurs in the logarithm. Lower numerical
subsets remain in products through (1).

Pair (13) uses $D=W_1-W_1^1=-u$. For the choices
of Pair 3, subtract (12) in the opposite order.
With the identical stress source of Ward numbers
(3) on both sides, for each chirality this gives
$$
 u[\theta_\varepsilon(j);j]
 =a^1_\varepsilon[j]-a_\varepsilon[j]=0 .
$$
The two opposite-current contacts of Current
contacts (3) have the same stress sign with the
odd parameters on the left. The relative sign
above is independent of the overall Ward convention.
The factor $e^u$ is one at zero stress. It preserves
the flux $a>0$, the improvements in Pair (1)
and the equal split of Pair (2) in (S1).

For the Ward identity, a changed exterior on the
common schedule expands separately into words on
which Pair 2(b) and 3 hold. Each term has the
same vanishing contribution above. In particular
Ward numbers (5) retains zero remainder at zero
vacuum energy. The two-schedule comparison itself
uses low exterior words. Numericality concerns
one stress only and gives no conclusion about
bare measured starts or all stress divergences.

I reran the [Pair checks](check_overlap_schedule_pair_contact_dec27.py)
**f5ccbdae52fc604420fbae1e96a955798446419b**,
[Ward checks](check_overlap_ward_numbers_dec26.py)
**82ae13a7e521ce9ca34fec4b87de5ffbbdc65f8a**
and [Low checks](check_overlap_current_comparison_dec26.py)
**7f1a74a6400ffa176dea36be5ae57026833c6d38**.
All passed, including 835 finite Ward checks and
13 low comparison tests. Independent exact controls
covered all 2,196 nonempty low count triples through
12 in each count and 56 normalized quotient tests
with one stress, up to six low positions, both
exterior parities and numerical factors.

Signed by OpenAI Codex GPT-6 /root/folded_review,
internal AI reviewer under Li Botao, 27 December 2026 UTC.
