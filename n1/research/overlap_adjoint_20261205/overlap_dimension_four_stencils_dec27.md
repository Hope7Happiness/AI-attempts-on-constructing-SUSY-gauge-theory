# An exact change of the microscopic products through dimension four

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

* [Common (1)–(3), §§1–2](overlap_schedule_common_dec26.md)
  **c07cdcd69795530093b3566ba10ce8640ca61923**.
* [Selection (1)–(3)](overlap_full_action_selection_dec26.md)
  **c47c278f5e4a4b6394f08b686e5bd419a4420732**.
* [Matching (1)–(6)](overlap_current_comparison_matching_dec26.md)
  **9c23f465cfcad44dbf2c060a7dcee0ae5415b5a1**.
* [Low contacts §§1–4, (1)–(5)](overlap_current_comparison_contacts_dec26.md)
  **4672fd94a4703353106bbe6690ebfc8e80f1a6c3**.
* [Old step (1), (7)–(12)](overlap_composite_step_dec25.md)
  **00e1f47fca40616f1b903db9a731aa1e24dd7e00**.
* [Old products (3)–(7), (11), Theorems 2–5](overlap_composite_products_dec25.md)
  **cbd49ed9fdf7295ae6f73b539d1163f0c75be4c6**.
* [Minimal (1)–(5), Lemma 1 and §7](overlap_coinciding_ward_dec25.md)
  **f8ccf51ae90be2654efbbb4f0c8cd2cd20f25d74**.
* [Fields §1, (4)–(5)](overlap_fields_all_dimensions_dec25.md)
  **62a24320746e84e9a011578754baed6f9886bbbd**.
* [Columns (4)–(8)](overlap_schedule_columns_dec26.md)
  **0af3494e8e99bbc22130965f8848da43fbe0af50**.
* [Products (1)–(10) and §§2–5](overlap_schedule_products_dec26.md)
  **6e9b4c707fe61b3e652d119cd70eb058fc749b41**.
* [Translations (1)–(6) and §§2–3](overlap_schedule_translations_dec26.md)
  **5f988c639db34254db83b538ce41e709b3d2a66e**.
* [Breaking (1), (13)–(17)](overlap_schedule_breaking_dec26.md)
  **0992360b2935d173f30409d694a615f25f76e188**.
* [Older fields (1), (3)–(12), Theorems 2–3 and Corollary 3](overlap_schedule_older_fields_dec26.md)
  **9619a59c52f07cfea9d24405b46bfa1a675e0575**.

## 1. The exponent at the same physical start

Use the two integrations $1,2$ of Common on **one**
bare integral of spacing $a$, period $d$, depths
$N_1,N_2$. Write $N=N_2$, $M=M_{0,N}=a_0^2/a$,
where $a_0^2$ denotes the level-zero spacing of the
second integration. Use the joint subsequence of Older
fields and Selection. Use the minimal prescription of
Minimal for $T^1_N$ and the scalar-corrected Products
of Translations for $T^2_N$, with the reference vectors
of Matching and the individual references of Products.
Both starts here are microscopic. In particular the
statement below concerns the polynomial marks. The
measured arguments of a retained product require a
separate limiting step.

Take a finite ordered list of the independent columns
in $V_3,V_{7/2},V_4$, with smooth compact profiles.
Use their dimensions $\Delta_i=3,7/2,4$ and let
$\eta_i$ be distinct square-zero sources of the
parities of their fields. Use Low contacts, Source
order, throughout. Before integration write the
exponent of prescription $i$ as $S^i+s^i$, with
$S^i$ its stencil terms and $s^i$ its signed numerical
subtractions. Let $Z^i_N$ be the integrated exponential
with constant term one. For a nonempty set $B$ of
positions let
$$
 w_B=4+\sum_{\substack{l\in B\\\mathrm{positions}}}
                                  (\Delta_l-4).
$$
A local source substitution at $B$ is a sum of columns
applied to the derivatives of the joint profile on the
full diagonal of $B$, with constant coefficients. Its
bound is that the dimension of each column plus total
derivative order is at most $w_B$. For a number take
dimension zero. Each term carries the product of the
sources in $B$ with its original parity.

**Proposition.** At each sufficiently fine cutoff there
is a local source substitution $\Phi_N$ with zero
constant term and a numerical exponent $D_N$ satisfying
these bounds such that
$$
 \begin{aligned}
  S^1(\eta)&=S^2(\Phi_N(\eta)),\\
  D_N(\eta)&=s^1(\eta)-s^2(\Phi_N(\eta)),\\
  Z^1_N(\eta)&=e^{D_N(\eta)}Z^2_N(\Phi_N(\eta)).
 \end{aligned}                                                       \tag{1}
$$
The first two equations compare the actual ordered
insertions before integration. They hold at the
microscopic mesh, before identifying any total
derivative with zero. The prescription on a sublist is
the restriction of that on the whole list. All entries
of $\Phi_N,D_N$ are bounded by some fixed power of
$M$ at fixed $d$ and list. In addition, for the
dimension-four column of each coefficient,
$$
        |(\Phi_N)_B^{(4)}|\le C_{\epsilon,B} M^\epsilon
                  \qquad\text{for every }\epsilon>0.                \tag{2}
$$
This component vanishes unless all inputs of $B$
have dimension four. Estimate (2) makes no assertion
on the lower coordinates, including a bilinear on a
differentiated profile.

## 2. The four-dimensional stencils

For the two lowest dimensions Matching (1) supplies
the common raw bases and the invertible singleton
matrices including the site volume. At dimension
four use the 21 curvature products $F_p\cdot F_q$
on unordered plane pairs and the 64 products
$X_\alpha\cdot\nabla_\mu X_\beta$ in Old step (1).
Here $X$ is the microscopic centered letter,
$F_p$ the clover and $\nabla_\mu$ precisely the
centered link difference of that formula.
The three cases of Fields (4) at this dimension are
two clovers, a difference on the first of two letters,
or a difference on the second. A single adjoint has
zero invariant. For the middle case move the first
differentiated letter past the other with a minus
and exchange the two spin labels. Thus the whole
span in (4) is the same 85 stencils. Their readings
in Old step Lemma 1 are the identity after inserting
the indicated $t^{-2}$ and $h^{-2}$, so no kernel of
the stencil map can remain in this span. This also
determines the right inverse of Fields (5) at this
weight. No summation by parts or field equation is
used. In particular both oriented spin labels in
the 64 products survive.

Use the unweighted stencils in each of these three
spaces as common coordinates. Let $C^i_4$ be the
single-field matrix of the $V_4$ stencil coefficients
per site, **including** the volume in Products (3)
or Old products (3), expressed in these coordinates.
Let $r$ be the reference of this column in the
integration under consideration, and $M_s^{(4)}$
the diagonal matrix in Old step (7) or Columns (4).
Then, apart from the fixed input conversion of
Products (1), in either integration
$$
 C^i_4=
 \operatorname{diag}\big((t^i_{N_i})^{-2}1_{21},
                          (h^i_{N_i})^{-2}1_{64}\big)
 (a^i_r)^4
 \left[L_{N_i}^{-4}(M_{N_i-1}^{(4)})^{-1}\right]
       \cdots
 \left[L_{r+1}^{-4}(M_r^{(4)})^{-1}\right].                         \tag{3}
$$
Use the ratios of that integration. This is the
top block of the triangular inverse with **no**
derivative of the profile. Terms in $V_3$ and
its first profile derivatives are strictly below
this block even though a derivative has total
weight four. The stencil factors are outside the
ordered product. The inverse acts first on the
bare normalizations.

All factors in (3) are invertible. The endpoint
normalizations and inverses cost at most
$C_\epsilon M^\epsilon$ by the startup estimates
used in Older fields (5), with fixed $h$ for
the older integration and the scale polynomials
of the common schedule. Old step (9) bounds the
forward product for $C^1_4$ by $C_\epsilon M^\epsilon$.
For $C^2_4$ and its inverse use Columns (5)–(7).
After removing $L^{-4}$ the diagonal matrix and
its inverse are bounded by pre-ratio constants
$C_j$, $j=J_{s+1}$. Their products cost at most
$C_\epsilon M^\epsilon$ by Breaking (1). Thus
$$
    \|C^1_4\|+\|C^2_4\|+\|(C^2_4)^{-1}\|
                     \le C_\epsilon M^\epsilon .                   \tag{4}
$$
In using this bound on a fixed product of factors
use the given $\epsilon$ divided by their count.
All lower entries and their required inverses have
polynomial bounds. Indeed the only additional powers
in Columns (6) come from fixed weights and the
ratios of test lengths, and the triangular diagonal
on the two lowest spaces is invertible by Matching.
For a physical derivative on a bilinear the same
single-field matrix acts on the derivative test.
In the old integration Old step (10)–(12) gives
the same polynomial assertion. We have not
bounded the entire inverse by (4).

## 3. Recursion on a set of labels

At $B$ subtract from $S^1_B$ the terms of
$S^2(\Phi_N)$ arising from partitions of $B$
with at least two parts, using the substitutions
already made on those parts. Use the original
order of the square-zero variables in extracting
this difference. Every term is a stencil on the
microscopic diagonal, by Minimal (a), Old products
(11) and Products (3)–(4). A derivative on the
profile of a previously grouped block acts on
**all** its arguments. If a partition consists of
blocks $A$ with output weights $\Delta'_A$ and
derivative orders $k_A$, then the bound after
this operation follows from
$$
 4+\sum_{\substack{A\\\mathrm{partition}}}
              (\Delta'_A-4+k_A)
 \le 4+\sum_{\substack{A\\\mathrm{partition}}}(w_A-4)
 =w_B .                                                            \tag{5}
$$
Consequently a remaining field stencil can only be

* in $V_4$, on the value at the diagonal,
* in $V_{7/2}$, on the value at the diagonal, or
* in $V_3$, on the value or on one derivative.

In each case impose its actual parity and bound
$w_B$. Invert (3) for the first entry, subtract the
**entire** resulting common singleton column,
including its bilinear and profile derivatives,
then invert the appropriate Matching matrix for
each remaining entry. This is $(\Phi_N)_B$.
All these operations use finite matrices at the
same $d,N$. In the second and third cases the
output cannot generate any new fourth-dimensional
stencil. This proves the first line of (1) by
induction. On the low list the construction reduces
to Low contacts (2)–(3), including the sign of
a collapsed odd pair. In general each partition
gets precisely the sign of reordering the sources.
The same occurs inside a word with other factors,
since each output has the parity of its inputs.
Equivalently convert the full coefficient with $m$
odd positions to physical order by
$(-1)^{m(m-1)/2}$ once, as in Products §2.
This retains the fine centered contacts in both
exponentials.

For (2) only partitions with exclusively $V_4$
outputs can enter the first inversion, by (5).
At the top the older preimage on such a set is
bounded by $C_\epsilon M^\epsilon$ from Old
products (7) with arbitrarily small exponents
as in Minimal Lemma 1. More explicitly, the
$V_4$ block is subtracted with $v_0=0$ since
$w_B=4$. In the upward recursion it takes only
the $V_4$ projection of $z_s$ in Old products
(5), bounded by $C_\kappa L^{\kappa s}$ by the
proof of Minimal (5), for each $\kappa>0$.
The sum of their images is bounded by Old step
(9), with arbitrarily small additional exponent.
For the newer preimage use Products (6) at $N$.
Pass to bare stencil units as in (3). Induction
with (4) gives (2). For the other entries the
same argument gives a polynomial bound, using
the lower and derivative matrices of §2.

## 4. The numerical powers

In $s^1$ the multi-label numbers are the site
averages of Minimal (b). In $s^2$ the actual
microscopic averaging of Translations (5) is
already in place. Their composition in (1) has
the degree bound (5). Its even coefficients
are constant-density sums of mesh samples
of derivatives, as in Low contacts (5).
A singleton in the older minimal product
uses the mean, which is a constant-density
sum by microscopic translations. Its coefficient
is at most polynomial at fixed $d$. For instance,
test the singleton on the constant profile in
this fixed period before removing its mean.
The arrays of Old products (4), (7) and the
scalar bound preceding its (9), with at most
$C_d a_s^{-4}$ roots at a level, bound the
subtracted part by a power of $M$ and Theorem 2
bounds the completed remainder. A derivative
of the profile, if present, instead uses the
mean of the corresponding stencil. For a
bilinear that mean vanishes by Matching §1.
In the common prescription the one-label
mesh coefficient bound is also the singleton
argument of [Contacts §3](overlap_full_action_contacts_dec26.md),
**8bfeb1bac0f827d795692e19a75b7237e6197959**.
For all larger blocks the proof after Low contacts
(5) applies without change to the Taylor orders
through four. Each step contributes at most a
power of $a_s^{-1}$ with the test lengths and
the spare cover there. Only $C(1+|\log a|)$
levels occur and all earlier field substitutions
cost at most polynomial powers. This proves the
numerical assertion in (1). Tangential derivatives
can subsequently be dropped with error smaller
than each prescribed inverse power of $M$ on
fixed smooth tests by Poisson summation. We do
not drop them in (1).

Finally integrate the equality of the two
exponents including $D_N$ in the full microscopic
measure. The scalar exponential factors out.
The normalization is unchanged since $D_N(0)=0$.
The November transfer (118.17) applies to the
whole ordered insertion under its hypotheses.
We have used no factorization of the transfer
at a collision. The algebra works before
division even at a zero of the vacuum density.
This proves (1)–(2). It does not imply convergence
of the bare coefficients of $\Phi_N$ or $D_N$.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
