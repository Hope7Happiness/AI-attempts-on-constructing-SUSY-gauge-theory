# Convergence of the change of products on every collision through dimension four

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap E10.2, E12.2, E13.2, E15.2 and E16.2.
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

* [Stencils](overlap_dimension_four_stencils_dec27.md)
  **8b1d81a1c0ab3a65a4de21e7a34e29d429e23149**.
* [Planes](overlap_dimension_four_planes_dec27.md)
  **979fba2686e3c288d1874050027cc99cd451dcd0**.
* [Equations](overlap_dimension_four_equations_dec27.md)
  **e274999cd9f2af8bd57680f3514074f4d4e91ee5**.
* [Flow](overlap_dimension_four_flow_dec27.md)
  **1aced2b0d770cb076a955e07a2a9d94aa9c2a93e**.
* [Matching (1)–(6)](overlap_current_comparison_matching_dec26.md)
  **9c23f465cfcad44dbf2c060a7dcee0ae5415b5a1**.
* [Low contacts §§1–4, (1)–(5)](overlap_current_comparison_contacts_dec26.md)
  **4672fd94a4703353106bbe6690ebfc8e80f1a6c3**.
* [Older fields (1), (3)–(12), Theorems 2–3 and Corollary 3](overlap_schedule_older_fields_dec26.md)
  **9619a59c52f07cfea9d24405b46bfa1a675e0575**.
* [Old products (3)–(7), (11), Theorems 2–5](overlap_composite_products_dec25.md)
  **cbd49ed9fdf7295ae6f73b539d1163f0c75be4c6**.
* [Minimal (1)–(5), Lemma 1 and §7](overlap_coinciding_ward_dec25.md)
  **f8ccf51ae90be2654efbbb4f0c8cd2cd20f25d74**.
* [Limits §§1–4](overlap_schedule_limits_dec26.md)
  **6cb1cb6755310124994ad9b99596bf95b2c66336**.
* [Translations (1)–(6) and §§2–3](overlap_schedule_translations_dec26.md)
  **5f988c639db34254db83b538ce41e709b3d2a66e**.
* [Null operators (1)–(22) and Proposition 1](overlap_schedule_null_operators_dec26.md)
  **bd745e458279910f444eaa5ad59139a968b680b9**.
* [Orders (1)–(5) and §§1–4](overlap_full_action_orders_dec26.md)
  **5abf7d1955d0baebcec3ca7903501f2fb9090f2a**.

## 1. Comparison theorem

Use the two integrations of Stencils on the same
sequences as in Older fields. Use the full minimal
product $T^1$ on the older side and the corrected
$T^2$ of Products on the common schedule. Keep all
the independent labels in $V_3,V_{7/2},V_4$.
The label counts here are respectively $6,24,85$.
A derivative of a profile acts on its original
position before coincidences are evaluated. Write
$Z^i$ for the limiting source polynomials of these
products, at any fixed degree, in the source order
of Stencils. The variables are even in combination
with their fields.

**Theorem.** There is one local substitution $\Psi$
and one local numerical exponent $D'$ such that
$$
               \boxed{\quad Z^1[\eta]=
                      e^{D'[\eta]}Z^2[\Psi(\eta)] .\quad}           \tag{1}
$$
Both have zero constant term. At a nonempty block
$A$ of positions they have the form of Planes (3)
on the joint profile, with coefficients in the
fixed complements there and
$$
   \text{output dimension}+\text{profile derivative order}
               \ \le\ w_A=4+
                  \sum_{\substack{i\in A\\\mathrm{positions}}}
                                  (\Delta_i-4).                    \tag{2}
$$
Numbers have dimension zero. The identity holds on
all compact smooth joint tests, including intersecting
and nested diagonals, with any finite number of
dimension-four positions. The coefficient of every
block depends only on its own input labels. For a
given singleton map $U$ on the two lowest spaces,
choice of the complements and normal coordinates,
all coefficients are determined by
finite matrices of ordinary expectations with
separated low test positions and the identity.

The assertion is for one fixed selection of limits.
The matrix $U$ on the two lowest spaces is the one
in Matching. On a centered singleton of dimension
four the substitution is the image of Older fields
(10) expressed in the fixed complement. The full
low restriction, with its two-current term and
numbers, is Low contacts (2)–(5). Higher terms on
the dimension-four labels are obtained below.

## 2. Testing the last coefficient without multiplying a large error

Take the finite pair $(\Psi_N,D'_N)$ of Flow (2),
using the same $d,N$ on every sublist. Write
$K^i_N=\log Z^i_N$, $M=M_{0,N}$ as there.
Induct on $l=|A|\ge1$. Assume for the nonempty
proper subsets of $A$ that the finished local
coefficients are bounded and converge, first as
$N$ tends to infinity at each sufficiently large
fixed $d$, then on the chosen sequence of periods.
At $l=1$ there is no such condition. Thus Flow
(4) is available on $A$ at this stage. We will
only use its error multiplied by a polynomial
in **separated low tests** whose coefficients
are already bounded.

Take the testing words of Planes §3. Use $\zeta$
for their additional square-zero variables and
profiles on the older side. Use
$\zeta'=U_{d,N}\zeta$ for the same tests in
the second integration. Each of these labels
is at positive distance from the active positions
and from the other tests. Let $\Psi_{N,<A}$
be the sum of the finished coefficients on
nonempty proper subsets of $A$, with their
variables. On this list the full vector is
$\zeta'+\Psi_{N,<A}+(\Psi_N)_A$, with the last
term understood to carry all the active
variables. All statements here are coefficient
identities in the test variables as well.
Write $[\,\cdot\,]_A$ for extraction of exactly
the active variables in their prescribed order,
keeping the test polynomial. Form the known
quantity
$$
     Y_{A,d,N}(\zeta)=Z^2_N[\zeta']\,
          \left[ K^1_N[\eta+\zeta]
                    -K^2_N[\Psi_{N,<A}(\eta)+\zeta']\right]_A .     \tag{3}
$$
Here $\eta$ on this list contains only the active
inputs. The product outside the brackets is the
ordinary test functional alone.

For an arbitrary vector coefficient $v$ on $A$
let $\partial_v$ denote the derivative with
respect to its **whole output profile**, with
the coefficient convention of Null operators
(3). More explicitly, restore the ordered
active variables on $v$ before differentiating
and extract them at the end. A term using
$(\Psi_N)_A$ cannot contain any other active
variable, since each of them already occurs
once in it. Hence
$$
 \begin{aligned}
 Y_{A,d,N}(\zeta)
   ={}&\big[\partial_{(\Psi_N)_A} Z^2_N[\zeta']\big]_A
        + [ (D'_N)_A ]_A\, Z^2_N[\zeta']\\
      &+O_{d,\epsilon}(M^{-1/20+\epsilon}) .
 \end{aligned}                                                       \tag{4}
$$
Indeed Flow (4) gives the logarithmic derivative
at $\zeta'$ plus the number. Multiplication by
$Z^2_N[\zeta']$ cancels the inverse in that
derivative. This multiplication only costs a
fixed constant at fixed tests by Matching (6),
Limits and Translations. No unknown coefficient
occurs in the error of (4). The exterior
coefficient of its first term is precisely an
ordinary product with the single field output
of (3) of Planes, with the exterior labels in
their original order. For an odd output the
active variables must pass the same test
variables as the corresponding group of
fields. Equivalently use the active labels
first, restore the source variables as above
and convert once to physical order on the full
word. Both sides of (4) then use the same
shuffle sign. In detail, for $m$ odd active
positions, $n$ odd test positions and $p=m\bmod2$,
the sign between the two physical-order conversions is
$$
 (-1)^{\binom{m+n}{2}+\binom{p+n}{2}}
                 =(-1)^{\binom m2}
$$
since $m+p$ is even. This is exactly the conversion
on the active source coefficient. It is independent
of the test word and includes the numbers for $p=0$.

Every quantity in (3) converges in the required
order. For $K^1_N$ this uses the minimal
prescription of Minimal Lemma 1 and the bounds
and limits of Old products, including products
of its subsets. For the other logarithm it
uses the induction hypothesis. The numbers
in the proper subsets of $D'_N$ do not enter
(3). Arbitrary joint tests follow from finite
test seminorms, as in Flow §3. In particular
the tests in Planes §3 need not be tensor
products in the active positions.

Write $v_{A,d,N}$ for all the field and number
coordinates in (4) and $Y_{A,d,N}$ for the
column selected from (3) by the square tests.
Use the finite test matrix $P_{d,N}$ of Planes
(4), with the same order and signs. This gives
$$
 \boxed{\displaystyle
   \left|v_{A,d,N}-P_{d,N}^{-1}Y_{A,d,N}\right|
        \le C_{A,d,\epsilon}M^{-1/20+\epsilon},
   \qquad
   \lim_{d\to\infty}\lim_{N\to\infty} v_{A,d,N}
                             =P^{-1}Y_A .}                         \tag{5}
$$
Here $Y_A$ is the iterated limit of (3) on
those tests. For the first limit choose
$0<\epsilon<1/20$. Use the convergence of
the matrices and their uniform inverse bound,
then the convergence of the fixed-period limits.
If the coefficient space is empty (4) just
gives the error estimate. This proves the
induction including its boundedness hypothesis
for the next step. The right side in the first
inequality is a comparison at finite $d,N$.
We assign no rate of convergence to $Y_{A,d,N}$
or the actual limit in (5).

## 3. Passing to the hierarchy

For the block $A$ with the test positions empty
Flow (4) now holds for every list. Take the two
limits to obtain
$$
                K^1[\eta]=D'[\eta]+K^2[\Psi(\eta)] .
$$
Exponentiate in the finite algebra. This gives
(1) with all signs including the products of
numbers on disjoint subsets. The same proof
works at the cutoff limit alone for a fixed
list at each sufficiently large period. It
does not require a common cutoff onset for
arbitrarily many fields. Each term is a
finite composition of ordinary test operations
and ordinary completed products on the resulting
sublist. This proves (1) on joint tests as well.

With the singleton identification $U$ of Matching
fixed on the two lowest spaces and its zero numerical
difference there, the coefficients in (5) are unique.
Indeed if two choices with these singleton data and
outputs in the same complements gave (1), take the
first block where they differ.
Use (3)–(4) in the limit for that block, with
all the low tests of Planes §3. The singleton
maps on the tests are the same by Matching.
The lower terms cancel and the matrix acting on
their difference is invertible. The low identification
is essential. Composing an output substitution with
fermion parity leaves its vacuum functional unchanged
and reverses every odd singleton, so (1) on its own
would not determine $U$. In particular choices
of a basis of finite nulls, the order of their
elimination and the testing words make no
difference to (1) in these complements. If the
calculation was performed on labelled positions
before graded symmetrization, the same uniqueness
after relabelling gives the permutation rule.
One may use the common point of Orders and
transport the normal coordinates as well. Under
conjugation or a signed permutation the same
argument applies with the transported complements.
With equivariant complements the coefficients
obey the corresponding transformation rule.

At a low singleton $\Psi_N=U_{d,N}$ exactly
and there is no numerical change. At dimension
four (4) with no other active labels identifies
the connected field output by all separated
low probes. These values in the limit are
precisely those of $r$ by Older fields (10).
The difference from its projection to the
chosen complement is a separated null and thus
is zero in that complement by Planes. The
identity test fixes the centering difference.
A singleton that was already a profile derivative
of a bilinear is carried by $U$ on the same
derivative, as required by Older fields
Theorem 2(c). For low lists there is never
a weight-four block and (2) permits only the
additional bilinear on an odd pair as a field.
Thus Low contacts gives exactly these coefficients
and the same numbers, by uniqueness.

## 4. Number of independent tests and the direction of comparison

For $m$ dimension-four positions alone the
full block has bound four. With $4(m-1)$
independent normal directions, the field
coordinates in (3) of Planes comprise the
75 at normal order zero and $6\cdot4(m-1)$
at order one. The number of normal monomials
of order at most four is
$\binom{4(m-1)+4}{4}$. Before imposing
permutation symmetries the total count is
$$
                 75+24(m-1)+\binom{4m}{4}.
$$
At $m=2$ this is $75+24+70=169$.
With $j$ odd low positions and $b$ bilinears
in addition, the bound is $4-j/2-b$,
independently of $m$. In particular three
currents of either chirality **and** three
of the other have bound one, permitting
only a number with at most one derivative
on that entire block. This statement now
holds for the comparison itself.

Equation (1) compares the older product in
the common hierarchy. Its linear term on
the full 115-dimensional even input space has
a 40-dimensional kernel when the target is the
centered separated quotient. The induced map
between the two quotients is an isomorphism.
Inverting it there
does not recover the contacts of a discarded
equation. They are retained by (1) on the
original labels. In particular we have
neither discarded those columns from the
source list nor proved convergence of the
unmodified change of stencils from (1) of
Stencils. No statement about raw mixed
measuring rows was used.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
