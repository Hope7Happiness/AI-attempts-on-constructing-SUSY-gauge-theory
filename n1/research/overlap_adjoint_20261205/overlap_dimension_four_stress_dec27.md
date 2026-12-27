# Individual stress insertions with arbitrarily many currents of both chiralities

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap E13.2, E12.2, E15.2 and E16.2.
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

* [Comparison](overlap_dimension_four_comparison_dec27.md)
  **059e53b25251c0012c822f718b9d97aac76d3d14**.
* [Inverse](overlap_dimension_four_inverse_dec27.md)
  **61e94acd67b5cf80edba0475679ed38182c2cc8e**.
* [Planes](overlap_dimension_four_planes_dec27.md)
  **979fba2686e3c288d1874050027cc99cd451dcd0**.
* [Low contacts §§1–4, (1)–(5)](overlap_current_comparison_contacts_dec26.md)
  **4672fd94a4703353106bbe6690ebfc8e80f1a6c3**.
* [Older fields (1), (3)–(12), Theorems 2–3 and Corollary 3](overlap_schedule_older_fields_dec26.md)
  **9619a59c52f07cfea9d24405b46bfa1a675e0575**.
* [Pair (1)–(4), Theorems 1–3 and §3](overlap_schedule_pair_contact_dec27.md)
  **4dbf7a9d6d18680eb6120b44600230a80212d871**.
* [Minimal (1)–(5), Lemma 1 and §7](overlap_coinciding_ward_dec25.md)
  **f8ccf51ae90be2654efbbb4f0c8cd2cd20f25d74**.
* [Current contacts (1)–(4), Lemma 1 and Theorem 1](overlap_current_contacts_dec26.md)
  **45912f1080e1fef6680f00a638a5fa509117777d**.
* [Ward numbers (26)–(27) and the independence proof](overlap_ward_numbers_dec26.md)
  **104952de812bf6e26c15c6c6e9cc9f2222f0ff49**.
* [Selection (1)–(3)](overlap_full_action_selection_dec26.md)
  **c47c278f5e4a4b6394f08b686e5bd419a4420732**.
* [Null operators (1)–(22) and Proposition 1](overlap_schedule_null_operators_dec26.md)
  **bd745e458279910f444eaa5ad59139a968b680b9**.
* [Orders (1)–(5) and §§1–4](overlap_full_action_orders_dec26.md)
  **5abf7d1955d0baebcec3ca7903501f2fb9090f2a**.

## 1. The previously undetermined terms

Use the notation of Pair Theorems 1–3. Take the
older product $T_1$ of currents $J,\bar J$ and
bilinears in the standard prescription (S1)–(S3)
of Current contacts. Include its terms linear
in the symmetric stress $\Theta^1$ with the
prescribed mean zero. Keep the older choices
of numbers of weight at most four. On the
selected state with vacuum energy density
$e=0$ use in particular Ward numbers Theorem
1(b). Take $T^*$ as in Pair, with the same
low products and the individual stress
representative $\Theta=r\Theta^1$ of Pair.
The map $r$ on the low columns is the fixed
microscopic identification of Comparison.
There is no change of current normalization.

Write $j$ for the sources of the currents and
bilinears and $\mathsf h$ for the stress source.
For a separated low word $W$ of Pair §1 write
$Z_1[\mathsf h,j;W]$, $Z_*[\mathsf h,j;rW]$
for the two functionals on those sources with
the word inserted. Express the latter in the
input labels by $r$ as in Pair (3). Work through
first degree in $\mathsf h$ and to every fixed
degree in $j$.

**Theorem.** There is a local number
$u[\mathsf h;j]$, linear in $\mathsf h$ and
of positive degree in $j$, with the following
properties:
$$
 \boxed{\displaystyle
 Z_1[\mathsf h,j;W]
       = e^{u[\mathsf h;j]}\, Z_*[\mathsf h,j;rW]
                                       \pmod{\mathsf h^2}.}        \tag{1}
$$
It is independent of $W$. For $n_J$ currents
$J$, $n_{\bar J}$ currents $\bar J$ and $b$
bilinears in a term of $u$ the total order of
its profile derivatives is at most
$$
                  4-\frac{n_J+n_{\bar J}}2-b .                     \tag{2}
$$
Only even total current count can give a number.
One can take $u$ to be the part linear in
$\mathsf h$ of the difference of the two
vacuum logarithms. It is determined modulo
integrated total derivatives.

In particular Pair Theorem 2(c) holds **without
the restriction on the two chirality counts**,
and with the numerical order specified. For the
renormalized common product with this additional
number the equality holds exactly, including
all numerical terms, on the indicated domain.
For the choices of Pair Theorem 3 the new
number preserves the already matched Ward
identities. This compares individual stress
terms in those identities. No division by the
number of choices of a current or assumption
of independence of the terms is needed.

## 2. A common product known to match

Extend $T_1$ to the old independent polynomial
list through dimension four. Start with Minimal.
Use the allowed changes of Current contacts
Lemma 1 and Ward numbers Theorem 1 on their
specified slots. For clarity about this
extension, low changes on the subspaces of
currents and bilinears are extended linearly
at each slot. For a term involving $\Theta^1$,
its independent $V_4$ parts span ten independent
directions by Inverse §1. One may therefore
project onto those directions and assign
the specified change there after subtracting
the contributions already made on the lower
and profile derivative parts. Profile derivatives
of a bilinear always act on the actual test, as
in Minimal §1. Equivalently split the old sources
by the triangular rule (2) of Inverse using
$\Theta^1$ as ten of the coordinates. Extend
the nonlinear substitutions and the local
numbers by zero on unused coordinates, then
return to the independent columns by the inverse
triangular rule. The weights are preserved.
This specifies an extension, with no uniqueness
required on the unused slots. Use the given
extension on the other low fields as in Pair.

By Inverse (5)–(6) there is an admissible common
product $T'$ on the full independent list
matching this extension on the transported old
labels. Take the singleton lifts on the stress
and low fields as prescribed in §1. In particular
(1) holds with $Z'$ in place of $Z_*$ and $u=0$.
To see this in the presence of $W$ apply the
identity to the full list including $W$. Each
completed part of $W$ is at positive distance
from the active supports and the other parts.
All input-side substitutions joining such
groups vanish by their test restrictions.
The separated word on the common side therefore
uses $T'$ on each group and the stipulated
singletons. The same argument applies for any
smooth joint test by multilinearity and the
finite distribution orders of Comparison.

We must still compare $T'$ with the particular
$T^*$ of Pair. Both are admissible changes on
the same common list with identical centered
singletons. Invert the change for $T^*$ as in
Inverse §3 and compose. In a common notation
the result is
$$
                  Z'[\zeta]
           =e^{s[\zeta]} Z_*[\zeta+Y[\zeta]] ,                     \tag{3}
$$
where $Y,s$ start at degree two. Here $\zeta$
includes all common columns. The composition
has the local weight bound by the partition
calculation of Stencils (5). A derivative
in a singleton linear combination is pulled
through the input map on its profile. This
identity also holds for the changed products
in any exterior pairing, with the same
blocks in each group.

## 3. Which field blocks in (3) can differ

On the entire low list no field can occur
in $Y$ except a bilinear on a pair of odd
labels. This follows from the weight and
parity. For that pair test the difference
in (3) next to one separated bilinear. The
number on the pair cancels from the connected
test. By Pair (3) and §2 the two low products
agree, including this exterior test. The
bilinear therefore vanishes by Planes §3,
or by the positive matrix of Low contacts
(4). All low field blocks in $Y$ vanish.
The low numerical change then vanishes as a
functional by taking the difference of the
two low vacuum logarithms. In particular the
images of $W$ for $T'$ and $T^*$ agree in
(3) even if the low labels in $W$ coincide
within their groups.

Consider now the terms in $Y$ incident on
one stress. If there are $j_0$ currents and
$b$ bilinears in that block, the bound is
$4-j_0/2-b$. A nonzero field has dimension
at least three in even parity or $7/2$ in
odd parity. Thus the entire list of possibilities
with $j_0+b>0$ is

| $j_0$ | $b$ | output | derivative order |
|---:|---:|---|---:|
| 1 | 0 | $V_{7/2}$ | 0 |
| 0 | 1 | $V_3$ | 0 |
| 2 | 0 | $V_3$ | 0 |

All three are in the proved range of Pair
Theorem 2(c). Use the normalized test
$G_W=Z[\mathsf h,j;W]/Z[\mathsf h,j;1]$
of Pair §3, Step 5, in the labelled algebra.
Every numerical term on an active subset
cancels in this quotient. On each of the first
two lists the difference is the connected
expectation of the output on that block with
$W$. Indeed the active coefficient being
compared has no smaller surviving vector
change. It is zero by Pair Theorem 2(c)
and the comparison for $T'$. Choose $W$ to
be the single low tests of the appropriate
parity with arbitrary components, using
Matching (6) and the positive matrices there.
Arbitrary compact output profiles are obtained
by taking the other profiles one on their
support. This forces each vector to be zero.
Now repeat for the third list. The lower
differences just proved zero cannot appear
there. Thus the third vector also vanishes.

For every larger list, (3) with one stress
can consequently differ only by its numerical
exponent, which gives (1) directly and proves
(2). In the first formerly unresolved case
$n_J=n_{\bar J}=3$, $b=0$, the bound is
$4-6/2=1$. In particular even the two-derivative
ambiguity following Pair (11) cannot occur.
When $n_J+n_{\bar J}=8$ only a term without
derivatives is possible, and only for $b=0$.
Above eight none is possible in the logarithm.
Products can still contain numbers from smaller
subsets. Those are exactly the terms generated
by (1).

## 4. The matched current Ward identity

For the choices of Pair Theorem 3 use
$W_0[j]$ for the common low vacuum logarithm
and $W_1[\mathsf h;j]$ for its term linear
in the stress source on the $T^*$ side, as
in Pair (12). On the older side these are
$W_0$ and $W_1+u$ by (1). The supersymmetry
operation on low sources at zero stress is
$S_\varepsilon$ and the stress source it
produces is $\theta_\varepsilon(j)$ of Ward
numbers (3). The two right sides
$a_\varepsilon[j]$ in Pair (12) were made
equal by that theorem. Subtraction gives
$$
             u[\theta_\varepsilon(j);j]=0                          \tag{4}
$$
for both chiralities. Hence multiplication by
$e^u$ preserves these Ward identities. For a
separated exterior in the full common hierarchy
the change on the active list contributes the
same (4) times the remaining functional. If
the exterior is itself changed, expand it
first by its own partition formula and use
the Ward identity on each resulting word.
There are no blocks joining it to the active
positions. In particular at $e=0$ the
Ward identities (5) of Ward numbers keep
zero numerical remainder. The changes do not
alter the normalized flux $a$ or the fixed
sum of pair derivative contacts, by Pair (1)–(2).

The complete matching product $T'$ of §2
also realizes the chosen extension with
several stress positions. At those higher
degrees (3) need not be numerical. We have
not set all numerical contacts of stress
divergences to zero. The construction is in
the completed polynomial products, without
a statement about bare measured starts or a
physical point cutoff on all pairs at once.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
