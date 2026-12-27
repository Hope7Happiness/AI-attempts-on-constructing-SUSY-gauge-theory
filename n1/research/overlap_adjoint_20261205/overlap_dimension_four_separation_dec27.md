# Simultaneous point separation and the scalar contributions above the separation scale

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap E13.2, E12.2 and E16.2.
Li Botao, operator. OpenAI Codex GPT-6 /root, 27 December 2026 UTC.
Input **9baf253ebce74456f3971664246564ae1f82b7a7**.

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

* [Common §§1–2 and (1)–(3)](overlap_schedule_common_dec26.md)
  **c07cdcd69795530093b3566ba10ce8640ca61923**.
* [Step (1)–(4)](overlap_schedule_step_dec26.md)
  **6733e4b85872a5f19ef58c725d7b51242c4d2bd8**.
* [Columns §§1–4, (1)–(8)](overlap_schedule_columns_dec26.md)
  **0af3494e8e99bbc22130965f8848da43fbe0af50**.
* [Products §§1–5, (1)–(12)](overlap_schedule_products_dec26.md)
  **6e9b4c707fe61b3e652d119cd70eb058fc749b41**.
* [Translations §§1–4, (1)–(6)](overlap_schedule_translations_dec26.md)
  **5f988c639db34254db83b538ce41e709b3d2a66e**.
* [Limits §§1–4, (1)–(8)](overlap_schedule_limits_dec26.md)
  **6cb1cb6755310124994ad9b99596bf95b2c66336**.
* [Marks §3](overlap_order_marks_dec26.md)
  **8f15ec7cbb92f9f578b34d0b69d17cec24aed34b**.
* [Current contacts §5, (15)–(17)](overlap_current_contacts_dec26.md)
  **45912f1080e1fef6680f00a638a5fa509117777d**.
* [Pair §§5–6](overlap_schedule_pair_contact_dec27.md)
  **4dbf7a9d6d18680eb6120b44600230a80212d871**.
* [Stress (1)–(4)](overlap_dimension_four_stress_dec27.md)
  **394760428ddbeb1081768dadd0f44ae3843ed453**.

## 1. The physical cutoff

Take a list $I$ of independent polynomial columns of Products,
in the given order. At first the profiles are independent.
Let $\Delta_i$ be the dimensions, $w_I$ the weight of Products
(2), $a_s$ the spacing at level $s$ and $M_{l,s}=a_l/a_s$.
For a level $q$ put $M=M_{0,q}$. First fix $q$, take $N$
to infinity, then take the selected periods to infinity. The
estimate sought is for the last limit $q\to\infty$. In particular
one can require $M_{0,N}\ge M^2$ in the first limit.

In Current contacts (16) only the full diagonal was cut after
the smaller products had been completed. We instead take a real
even smooth function $\eta$ of compact support on four-space,
equal to one on a ball of strictly positive radius. At every
pair of distinct surviving field positions $y_i,y_j$ use the
**same** cutoff. Thus the term without counterterms has test
$$
    \Phi(y)\prod_{\substack{\{i,j\}\subseteq I\\
                            \mathrm{unordered\ pairs}}}
                    (1-\eta((y_i-y_j)/a_q)).                         \tag{1}
$$
Use periodic copies for the difference on the torus. Take
$q$ large enough that the supported difference has an
unambiguous short lift. For invariance under signed permutations
one may use a radial $\eta$. We use the smooth cutoff throughout.
The distances outside the excluded pairs can be arbitrarily
small in the $q$ limit.

We describe the more general term on which we shall need (1).
In each block $B$ of a partition first take $\alpha_B$ profile
derivatives on its original positions and identify them. Each
block carries a single output field of dimension $w$ with
$w+|\alpha_B|\le w_B$. Apply (1) on the new list of fields,
after this test operation. The single fields have their own
original scalar subtractions, including the average in
Translations (5). Pure numerical blocks will be taken outside
(1) as a separate exponential on the original sources. They
have no surviving field position. A singleton of the original
list is unchanged. Each term inside (1) uses only the separated
product of **single** fields. Indeed the multiplier vanishes on
a neighborhood of every pair diagonal. By Products §4 the
completed product on this test gives the same result.

The first problem is to integrate the actual separated product
down to $q$. Large scalar subtractions cannot be estimated in
isolation. We give the bounds needed at the output of this
integration, in the variables of the fields *after* any block
operation. In §§2–3 the label list $I$ means these field
positions and the dimensions are their actual dimensions.

## 2. One field, including the scalar change of mesh

Denote the extracted scalar at a step $s+1\to s$, summed
over its roots, by $W_s$. Its terms at one root are those
of Products (6). On a singleton $i$ the scalar in the
effective exponent after the steps $s\ge q$, including the
entire starting subtraction, is exactly
$$
 U_q(i)=
    \sum_{\substack{q\le s<N\\\mathrm{steps}}}(1-P_N)W_s(i)
       -\sum_{\substack{0\le s<q\\\mathrm{steps}}}P_NW_s(i).        \tag{2}
$$
Here $P_N$ is the discrete average of Translations §2. The
second sum is needed even before those steps are performed.
This identity holds in the scalar exponent. For an odd
singleton it is zero.

**Lemma 1.** Decompose (2) by a smooth partition of unity
at the sites of level $q$, with translates supported within
$C a_q$ of each site and uniformly bounded derivatives in
rescaled coordinates at every fixed order. At each site the
norm of the resulting functional, for a sufficiently large
fixed profile order in the length $\rho_q=b_q^2a_q$ of
Columns (1), satisfies
$$
                |U_q(i)|_{\rm per\ root}
                     \le C_\epsilon M^{\Delta_i-4+\epsilon}
                         \qquad(\epsilon>0).                       \tag{3}
$$
Constants can depend on the list and fixed shape. The
estimate is uniform in the period and in the eligible depth.

**Proof.** Take one term of the partition times the test,
denoted by $f$. On the lift its support has volume at most
$C a_q^4$ and $\|\partial^k f\|_\infty\le C_k a_q^{-k}$
through the needed order. We use periodic functions here
since only even singletons contribute. The root functionals
of $W_s$ are translates under $a_s\mathbb Z^4$, including
their support tests, by Products §2. Let $r$ be a sufficient
fixed test order for Products (6). At one root the cost on
a plane wave of frequency $\xi$, in physical units, is bounded
by
$$
        C_\delta M_{0,s}^{\Delta_i-4+\delta}
                       (1+\rho_s|\xi|)^r .
$$
This follows by testing the local norm on the wave at each
recorded support. No bound on a derivative of an indicator
is used. In the Fourier series on the period $d$, the
coefficient of $f$ is bounded by
$C_R(a_q/d)^4(1+a_q|\xi|)^{-R}$ by integration by parts.
Here $R$ can be any sufficiently large fixed order.

Summing the roots keeps precisely the frequencies
$2\pi k/a_s$, $k\in\mathbb Z^4$, and costs $(d/a_s)^4$.
On this series $P_N$ keeps the frequencies $2\pi k/a_N$
since $a_0$ is a multiple of $a_s$. Thus for $s\ge q$
the zero mode cancels. The absolute bound on that step is
$$
 C_\delta M_{0,s}^{\Delta_i-4+\delta} M_{q,s}^{4}
  \sum_{\substack{k\in\mathbb Z^4\setminus\{0\}\\
                           \mathrm{Fourier\ modes}}}
    (1+2\pi b_s^2|k|)^r
    (1+2\pi M_{q,s}|k|)^{-R}.                                    \tag{4}
$$
Take $R>2r+\lceil\Delta_i\rceil+10$. The sum is bounded
by $C_R(1+b_s)^{2r}M_{q,s}^{-R}$. Absorb the power of
$b_s$ in a further $M_{0,s}^\delta$ by Step. For
$0<\delta<\min(1/10,\epsilon/3)$ the remaining sum in
$s$ is geometric since successive ratios are at least
three.

For $s<q$ the prefactor is instead
$C_\delta M_{0,s}^{\Delta_i-4+\delta}M_{s,q}^{-4}$.
The zero mode costs one. The nonzero frequencies cost
at most
$$
 C_R(1+b_s)^{2r} M_{s,N}^{r} M_{q,N}^{-R}
 \le C_R(1+b_s)^{2r} M^r M_{q,N}^{r-R}.
$$
This is bounded since $M_{q,N}\ge M$. The sum of the
prefactors is at most
$C_\delta M^{-4}\sum_{\substack{0\le s<q\\\mathrm{steps}}}
M_{0,s}^{\Delta_i+\delta}\le C'_\delta M^{\Delta_i-4+\delta}$.
This proves (3). The estimate is for the functional localized
by the partition. In the support bookkeeping this pure
number reads only the localized profile. It reads no link
or slot. Long contributions in the original formula need
no relocation of gauge arguments. $\square$

## 3. Several fields at one step

Use the scalar and nonscalar arrays in the expansion at
level $q$ **before** imposing the multiplier. In an
individual occurrence containing at least two fields,
impose all the pair factors of (1) internal to those
fields. Additional pair factors between occurrences
are still to be inserted. The unintegrated nonscalar
occurrences are the prescribed regular exponent entries
or the marked entries of the disjoint exceptional packing.
For a scalar occurrence of two or more labels use the
sum of the extracted $W_s$ at $s\ge q$. All its
starting local numerical terms are killed by the
internal factors. One may use the arrays of Products
on any internal list. Indeed starting nonscalar terms
on two or more of these positions are also killed with
all their derivatives. Integration is linear in the
original joint test, and each such term evaluates a
diagonal derivative there. This statement applies to
the connected arrays separately by their multilinear
expansion in starting entries. Pure numbers already
extracted never enter that recursion.

**Lemma 2.** On every such occurrence indexed by $I$
the bound at one level-$q$ root is
$$
                   C_{\epsilon,I}M^{w_I-4+\epsilon} .               \tag{5}
$$
Use the support and slot costs of Products with fixed
spare cover at $q$. A scalar can be recorded at the
level-$q$ ancestor of its extraction root. The same
bound holds for one label by (3) and Products (6).
All tests may be joint in the positions, with
sufficiently many derivatives at length $\rho_q$.

**Proof.** At $q$ a fixed number of derivatives on the
pair factors costs powers of $1+b_q$ by the product rule.
For the nonscalar terms this gives (5) by Products (6).
For $W_s(I)$ at $s\ge q$, its test norm at $\rho_s$
increases by at most $C(1+b_s)^C$. Every surviving
support of cover $n$ must contain descendants at distance
at least $c a_q$, even when a derivative strikes the
multiplier. By the diameter bound in Columns §3,
$$
                   1+n\ge c\, M_{q,s}/b_s .                        \tag{6}
$$
Send each site to its level-$q$ ancestor. A connected
cover by balls
of radius $b_s$ projects to a connected set coverable
in at most $C n$ balls of radius $b_q$. Indeed
$b_s/b_q\le2^{s-q}\le M_{q,s}$, and rounding to
parents increases the rescaled radius by a bounded
amount. One can include all incident argument boxes
and their short lifts with a fixed additional factor.
Reserve the required finite output exponents as in
Step §1 and Products (10). Any remaining cover unit
bounds a fixed power of $M_{q,s}/b_s$ by (6).
The preimages of a root cost $M_{q,s}^4$. The scalar
bound is therefore at most
$$
 C_{\delta,H}\!
 \sum_{\substack{q\le s<N\\\mathrm{steps}}}
 M_{q,s}^4 M_{0,s}^{w_I-4+\delta}
                   (1+b_s)^{C+H} M_{q,s}^{-H}.
$$
Choose $H>|w_I|+6$ and absorb the scale polynomial
as in (4). This gives (5). Scalar positions can
equivalently be localized by a smooth partition on every
argument before recording them at $q$. The count at
cover $n$ costs at most a fixed polynomial in $1+n$
and $1+b_q$, paid in the same estimate.

For joint tests use the ordered per-position derivative
norm of Columns §1 and Marks §3. If a tensor representation is used
instead, cut the lifted test on the support boxes of
side $C(1+n)b_q a_q$ and expand on a box of twice
that size. After $r$ derivatives per argument the
Fourier sum is absolutely bounded by a fixed higher
seminorm in the rescaled coordinates. Ratios of lengths
cost only powers of $1+n$ and $1+b_q$. In taking several
such occurrences one can also apply their multilinear
functionals in succession to the disjoint position
lists. Derivatives in an unused position commute with
each application. All these bounds retain the test
supremum inside the support sums. $\square$

This is an estimate before the pair factors *between*
occurrences are applied. Those factors do not preserve
the product of unrelated exponent entries and must
also be applied to the scalar contributions. We have
not replaced the exponent by a product of its
individually cut coefficients.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
