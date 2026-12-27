# The forty equation directions and tests by separated low fields

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap E13.2, E12.2 and E16.2.
Li Botao, operator. OpenAI Codex GPT-6 /root, 27 December 2026 UTC.
Input main **fa2f890aa4a1a41f19e956bf73db4257e8688d4c**.

Use the [November manuscript](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02),
PDF blob **693327be07b624cd7c98344da10f6c6bab533fbb**.
Assume the November estimates of §§7–16 and 118–120 used
in the common schedule, in particular Proposition 118.6
and Lemma 118.7 on pp. 954–955, and the cited adjoint
inputs. Use the massless SU(2) adjoint Majorana overlap,
periodic fundamental links, antiperiodic spin in all four
directions, zero angle with trivial imposed center, all
saturated terms and the original single vacuum denominator.
Take the cutoff limit at fixed period before the selected
period limit at the same physical scale.

* [Algebra §1, Lemma 1, (18) and Theorem 3](overlap_supercharge_algebra_dec25.md)
  **5d6e73239bb2937d3225e85794f27910c7446791**.
* [Ward numbers (26)–(27) and the independence proof](overlap_ward_numbers_dec26.md)
  **104952de812bf6e26c15c6c6e9cc9f2222f0ff49**.
* [Pair (1)–(4), Theorems 1–3 and §3](overlap_schedule_pair_contact_dec27.md)
  **4dbf7a9d6d18680eb6120b44600230a80212d871**.
* [Older fields (1), (3)–(12), Theorems 2–3 and Corollary 3](overlap_schedule_older_fields_dec26.md)
  **9619a59c52f07cfea9d24405b46bfa1a675e0575**.
* [Matching (1)–(6)](overlap_current_comparison_matching_dec26.md)
  **9c23f465cfcad44dbf2c060a7dcee0ae5415b5a1**.
* [Short §1, (1)–(4) and (9)](overlap_schedule_short_distance_dec26.md)
  **405ee400d23b32b4ea4bdf69bd671c8a1e94a5e2**.
* [Equations §§2–4, (7)–(18a)](overlap_schedule_field_equations_dec26.md)
  **674823e519b703f01a1f50f78ac91f3258a65b38**.
* [Null operators (1)–(22) and Proposition 1](overlap_schedule_null_operators_dec26.md)
  **bd745e458279910f444eaa5ad59139a968b680b9**.
* [Contacts §§1–4, (1)–(7)](overlap_full_action_contacts_dec26.md)
  **8bfeb1bac0f827d795692e19a75b7237e6197959**.
* [Orders (1)–(5) and §§1–4](overlap_full_action_orders_dec26.md)
  **5abf7d1955d0baebcec3ca7903501f2fb9090f2a**.

## 1. A choice of complement that retains every derivative

Use the two functionals $\omega_1,\omega_2$ and the
separated map $r$ in Older fields (10). In each
functional use the independent polynomial columns
first. A first derivative in the test of a weight-three
field is kept as such, even when an independent
polynomial of weight four has the same value at
separation. Use the individual physical references of
Contacts §1. The passage from one fixed reference for
the even columns to the individual ones is the bounded
triangular change in that section. At top four use
the even coordinate space and its subspace
$$
 \begin{aligned}
 \mathcal V&=V_3\oplus
       \bigoplus_{\substack{\mu=1,\ldots,4\\\mathrm{profile\ axes}}}
                          V_3 e_\mu\ \oplus V_4,\\
 \mathcal L&=V_3\oplus
       \bigoplus_{\substack{\mu=1,\ldots,4\\\mathrm{profile\ axes}}}
                          V_3 e_\mu .
 \end{aligned}
$$
Here $v e_\mu$ is $v$ on $\partial_\mu g$ for profile
$g$, as in Older fields (1). Let $\mathcal N_i$ be
the space of fields equal to numbers in separated
products of the $i$th functional, as characterized
in Older fields Theorem 2 and Corollary 3.
Then
$$
  \dim\mathcal V=6+24+85=115,\qquad
  \dim\mathcal N_i=40,\qquad
  \boxed{\ \mathcal N_i\cap\mathcal L=0\ }.                         \tag{1}
$$

The dimensions follow from Older fields. To check the
intersection, first use the older coordinates. For
the derivatives use Ward numbers after (26) and Pair
after (7). Explicitly the two derivatives of charged
bilinear species give eight independent components
by their free limits, with the two chiralities
separate there. For the neutral vector $R_\tau$ the
only possible relation on the sixteen derivatives
in the free limit is the contraction of the two
indices. In the actual theory the contraction
$\partial\cdot R$ and the trace of $\Theta$ are
independent by Algebra (18) and Theorem 3. The
two fields $F,\bar F$ there are nonzero. If they
spanned the same line, the two annihilation
relations would give both chiral variations zero
on $F$, hence all its derivatives zero by the
mixed bracket, contradicting its nonzero free
scaling field as in Ward numbers. This is where
the interacting input enters (1). The free
relation alone would give the wrong rank.

For completeness the undifferentiated six are
independent by Algebra Lemma 1. They cannot cancel
these derivatives. Within charge zero modulo four
the undifferentiated vector is odd under the
inversion of Algebra §1 and its first derivatives
are even. Within charge two the two scalar fields
are even and their first derivatives are odd.
The separated kernel is invariant under both
operations, which proves the direct assertion for
$i=1$. For $i=2$, Older fields Theorem 2(c) sends
the low labels by the invertible matrix $U$ of
Matching, and their profile derivatives by the
same matrix modulo $\mathcal N_2$. Its induced
map is an isomorphism on the quotients. This gives
(1) without assuming an identification of the two
microscopic charge projectors.

Let $\mathcal U_4$ be a fixed complement of
$\mathcal N_2$ containing $\mathcal L$. For instance
choose a complement in $V_4$ of the projection of
$\mathcal N_2$ onto $V_4$, then adjoin $\mathcal L$.
There are $85-40=45$ additional coordinates, hence
$\dim\mathcal U_4=75$. If required choose the
complement equivariantly under signed permutations
and reflection, by averaging a Hermitian metric
with conjugation for antilinear transformations.
At the two lower tops use $\mathcal U_3=V_3$ and
$\mathcal U_{7/2}=V_{7/2}$, with dimensions six
and 24. Lower than the first available dimension
use the zero space in that parity.

## 2. At the cutoff

Use $\mathcal N_{d,N}$ of Equations (12) at top
four, transformed to the same individual references
by the actual finite change of Contacts §1.
For large $d$ and then large $N$ at this $d$, let
$\pi_{d,N}$ be the projection onto $\mathcal N_{d,N}$
along $\mathcal U_4$. For $v$ in $\mathcal V$
write $v_4$ for its last coordinate, the
independent polynomial term. Then
$$
 \boxed{\displaystyle
 \pi_{d,N} v=\pi_{d,N}v_4,\qquad
          |\pi_{d,N}v|\le C|v_4| .}                                \tag{2}
$$
Indeed the finite null spaces converge first at
each sufficiently large fixed period and then as
$d$ grows. One proof as in Null operators §2 is to
choose 75 independent connected evaluations at
the limit, as constructed below. Their matrices
converge on the given subsequences. For large $d$
the fixed-period limit therefore has kernel of
dimension at most 40. Every limit point of the
40-dimensional spaces at this $d$ lies in this
kernel by Equations (13)–(14b) and the row
estimate there at positive distances. Thus the
limit exists and is the kernel. It tends to
$\mathcal N_2$ by (15). The same reasoning works
after the bounded convergent reference changes,
whose inverses are bounded. Invertibility of the
matrix formed by a basis of $\mathcal U_4$ and a
nearby basis of this kernel gives the uniform
projection bound. Since $\pi_{d,N}$ kills
$\mathcal L$ one obtains (2). In particular the
lower coordinates on the left can be large
before projection without entering its bound.

## 3. Detecting a local substitution on one block

Use a nonempty ordered block $B$, with input
dimensions $\Delta_i\le4$ in the three spaces
above, and bound
$$
             w_B=4+\sum_{\substack{i\in B\\\mathrm{positions}}}
                                   (\Delta_i-4).
$$
For the ordered positions use the common point
$x$ of Orders (1) with unit multiplicities, and
choose independent linear difference coordinates
$u$ so that $(x,u)$ are coordinates. Write
$g_\beta(x)=(\partial_u^\beta h)(x,0)$ for a
smooth compact joint test $h$ in these coordinates.
The derivative uses fixed $x$. Retain all its
actual weights in changing variables. A general
local output at this bound can be written as
$$
       \sum_{\substack{\beta\\\mathrm{field\ jets}}}
          O(c_\beta;g_\beta)
       +\sum_{\substack{\beta\\\mathrm{scalar\ jets}}}
                    s_\beta\int g_\beta(x)\,d^4x ,                 \tag{3}
$$
with $c_\beta\in\mathcal U_{w_B-|\beta|}$ after
projection, and $|\beta|\le w_B$ for numbers,
which require even parity. Use **uncentered**
fields. Tangential derivatives stay in the field
coordinate. For numbers they integrate to zero.
Before projection the only possible null coordinate
is at $w_B=4$, $\beta=0$. It is absent if even
one input is low. If the expression comes from a
source substitution by profile derivatives, the
$V_4$ coordinate at $\beta=0$ is the original
$V_4$ output on the value. No linear change of
profile derivatives enters that coordinate.

**Claim.** The coefficients in (3) are determined
by finitely many ordinary expectations beside the
identity and words of **separated single low fields**.
Each low label may be required to be the image of
an old one. All their supports have positive distance
from the active supports. The same square testing
matrix is invertible with bounded inverse at all
large selected periods and all sufficiently fine
cutoffs, using the finite matrices $U_{d,N}$ for
the exterior low fields.

Indeed to isolate $\beta$ take
$h(x,u)=g(x)u^\beta\chi(u)/\beta!$, with $\chi$
equal to one near zero and with small compact
support. Take $g$ in positive time. If all
connected tests with the reflected, separated
low words vanish, the vector of the centered
field on $g$ is orthogonal to the identity and
all separated positive low words. On the other
hand it belongs to their closed span by Older
fields Theorem 3 with the exterior word empty.
Its norm is zero. Applying this to all such $g$
gives membership in $\mathcal N_2$ by Older
fields Lemma 1. The argument at either lowest
weight also follows by viewing that space
inside the even or odd space in that lemma.
Thus $c_\beta=0$ when the tests vanish, and
the identity test with $\int g=1$ gives
$s_\beta=0$ whenever present. The reflected
words can be represented by old low labels
since $U$ is invertible. This proves separation
by ordinary tests, since the connected tests
are linear combinations of them.

Choose a square nonsingular submatrix $P$.
For $P_{d,N}$ use the same tests, $T^2_N$
with the actual corrected scalar convention
and finite low-field images for the exterior
word. For the numbers keep the continuum
integral. All entries converge in the two
limits by Contacts §2 and Matching (6).
Thus eventually
$$
      \|P_{d,N}^{-1}\|\le 2\|P^{-1}\| .                            \tag{4}
$$
No finite-cutoff reflection positivity is needed.
For the connected fields alone one can use 75
tests at top four. This proves the assertion used
in §2. For a full block (3) the field jets may
include first normal derivatives on a bilinear
as well as the tangential derivatives in the 75.
The testing matrix is chosen on all these
coordinates before imposing permutation symmetry.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
