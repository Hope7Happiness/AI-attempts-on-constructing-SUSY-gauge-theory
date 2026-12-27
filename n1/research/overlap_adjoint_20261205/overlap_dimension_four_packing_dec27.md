# Applying the pair cutoffs to the full marked density at one physical scale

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
* [Separation (1)–(6)](overlap_dimension_four_separation_dec27.md)
  **cacbe29b11589ba46b46b6a466c998cac785a9ef**.
* [Startup §1, (1)–(2)](overlap_occupied_startup_dec24.md)
  **71c4234fcddd2237c65bbe7ace0651e1700e4e4d**.
* [Integrand §§1 and 3](overlap_occupied_integrand_dec24.md)
  **2d7533f6e81eb64d8a9b608248764072445d4367**.
* [Fixed marks §§1–3, (1)–(3)](overlap_order_marks_dec26.md)
  **8f15ec7cbb92f9f578b34d0b69d17cec24aed34b**.
* [Packing of observations §1](overlap_division_gauge_dec24.md)
  **92b4963a0321396d236d9174499722f4d308d2a5**.
* [Local §§1–2](overlap_division_local_dec24.md)
  **4eaabd8fabdb19f3d377fe7701b94e11e091efe7**.
* [Integration §4, (7)](overlap_order_integration_dec26.md)
  **b02b1eb09ca4622023ba5ec0ac1bf3cbfb7130e9**.
* [Connected §§1–3, (1)–(3)](overlap_division_connected_dec24.md)
  **410a60374454c009fc491f795d845805283f7f17**.

## 1. What has to be regrouped

Work at $q$ as in Separation §1. Take one group of at most
$p$ original labels. Use $M=M_{0,q}$, the rooted placements
of Products §2, the field dimensions $\Delta_i$ and
$w_I=4+\sum_{\substack{i\in I\\\mathrm{positions}}}(\Delta_i-4)$.
An occurrence is one scalar exponent term, one marked regular
exponent term or one marked packing entry, with a nonempty set
of positions. There can also be unmarked terms. At $q$ these
are terms in the formal exterior algebra of the *output*,
before applying it to the vacuum vector. All factors with
their sources are even.

Take first one output position per original label. Integrate
to $q$ by Products. In each occurrence use the internal
multipliers of Separation §3. In a product of occurrences
the remaining multiplier on distinct occurrences with position
sets $I,J$ is
$$
  1+f_{I,J}=
     \prod_{\substack{i\in I,\ j\in J\\\mathrm{position\ pairs}}}
                 (1-\eta((y_i-y_j)/a_q)).                            \tag{1}
$$
This acts on the joint test before evaluation of the
functionals. When a position set is empty take $f=0$.
In particular numerical occurrences with positions are
included. Original distinct packing entries must still be
disjoint. An allowed product has its exact original sign,
including the order of the external variables in each
coefficient.

**Proposition.** The entire expression with these multipliers
can again be written with a marked scalar exponent, regular
exponent and disjoint exceptional packing of the same form
at $q$, with unchanged unmarked part. Write $G'_q(I)$ for
its nonscalar arrays and $U_q(I)$ for the scalar contributions
at this stage, which extend (2) of Separation. At any
sufficiently large $q$, per root,
$$
           |G'_q(I)|+|U_q(I)|\le C_{\epsilon,I} M^{w_I-4+\epsilon}
                                 \quad(\epsilon>0).                 \tag{2}
$$
The tests have length $\rho_q$ and a sufficiently large fixed
number of derivatives per position. This uses the rooted
costs of Connected (1), with fixed spare cover as in Step.
In particular a constant does not count the possible
locations of another, unrelated group. The assertion for
arbitrarily many groups is treated separately.

## 2. The exact expansion

First fix a term of each exponential and a disjoint list in
the packing. Expand (1) by selecting pairs of occurrences
with factor $f$. Take the connected classes of the selected
edges, including singleton vertices. Entries without a
source participate in no selected edge. A class carries
the product functional on all its positions, with the
selected factors on its joint test. In its original support
records keep the good tests of its regular entries and
the actual assigned flag sets and negative tests of its
packing entries.

A class of pure numbers is a number and can be removed
to the scalar exponent. A class having regular entries but
no packing has regular good indicator $\chi_R$, where $R$
is the union of the regular supports with their tests.
Include the prescribed parents of all its arguments,
also the numerical ones, in a support $X$ containing $R$.
We can use the union of the indicated supports and argument
boxes with their assigned roots, retaining any needed
predicate halos. The cover can connect different pieces
without imposing flags on a path between them. Use the
exact split
$$
                  \chi_R=\chi_X+(\chi_R-\chi_X).                    \tag{3}
$$
Use the first part in the regular exponent. The second
must see a flag in the added region and is kept for
the packing. A class already containing a marked packing
entry is also kept for the packing, with its enlarged
support. In the latter case the original regular factors
need only their own good tests.

For the packing take these retained classes and all original
unmarked packing entries. Join intersecting enlarged
supports. Each resulting component has support their union
and assigned set the union of the original assignments.
Require the original packing supports inside to be disjoint.
Keep every internal restriction of the original entries.
In particular in (3) use the second branch only when the
original regular tests hold and at least one of the added
sites is assigned. In an original nonzero product every
flag is covered by an assigned entry and that entry
intersects the component. Consequently every new component
has nonempty assigned set. There is no multiplicity from
choosing which entry supplied a flag. Use the actual union
of assignments, with the outer open tests away from it.
One can restrict first to the admissible flag branches.
On each such branch (3) is a deterministic choice. No
differentiation of a hard decision is involved.

Conversely a disjoint collection of the new packing entries,
with their internal records and the exact exterior coverage
of all flags, restores disjoint original entries, all
positive and negative tests, and the unique connected
components of the retained supports. The regular terms
left outside have no exclusion with these entries, only
their own good tests. Pure numerical terms have none.
Thus disjointness of the original packing is neither
dropped nor additionally imposed on regular entries.
The reassembly is the identity on each original admissible
list summed over its edge choices, including zero values
of the original gauge weight. One may take finite
truncations first.

For precision on multiplicities, on a given nonempty set
of distinct labels, ordering $k$ exponential occurrences
gives $k!$ orders which cancel the divisor. Every unordered
partition is counted once. The statement is unchanged
after grouping the occurrences in connected classes.
Unmarked regular terms factor out from the start. Unmarked
packing entries remain an unordered disjoint list. Giving
a component a root, for example by the common symmetric
shares among incident marked positions, has total weight
one. These rules recover the exponential and packing
coefficients in both directions. In particular independent
near pairs can form different entries even at intersecting
regular supports. In the exterior algebra the product is
taken *after* the integration to $q$. It does not evaluate
a Wick operation on disconnected input factors separately.

The new terms are gauge invariant including their slots
and have the original product parity and charge. A short
regular class with a nonnumerical occurrence has zero
scalar value at identity. Indeed every input regular
support in it is short by monotonicity of cover, and a
constant in the exterior product uses the scalar part
of every such input. Each of these vanishes at identity.
Alternatively the scalar split of Fixed marks (2) retains
the same correction in the packing. The tests on the
assigned sets and the regular domains are those in
Startup §1. Hence these are allowed inputs for the next
step, with no change of fitted coupling, vacuum or
unmarked normalization.

## 3. Local bounds

For an occurrence at root $o$ of cover $n$ keep all
original argument boxes. Their distance from the root
is at most $C(1+n)b_q$ in level-$q$ sites by Columns §3.
For a localized singleton number use its partition site.
A nonzero term of $f_{I,J}$ or any derivative requires
a pair of positions within $C a_q$. In particular a
selected edge is possible only if the incident argument
regions approach to within a fixed number of sites.
The support records include their parent positions. If
needed one may localize numerical arguments on unit
boxes, or include the original descendants' parents
in the support as in Fixed marks §1. When using the
profile norm on a box hull, it suffices for the bound
to require a pair of *roots* at distance at most
$C(1+n_i+n_j)b_q$ for incident covers $n_i,n_j$.
The actual product functional still reads only its
original supports. The original $q$-site parents of
those reads are in the covers. Thus one can join
the actual close pair for the cover cost, with at most
a fixed number of additional balls per edge of a
spanning tree. In particular for a connected class
the new cover is bounded by a constant times the sum
of its covers plus its number of occurrences. This
argument can be made separately on each finite support
record before combining equal records. An identically
zero restriction costs nothing.

At fixed $p$ the graph choices are finite. The product
norm for disjoint argument lists is Fixed marks §3.
Differentiating (1) costs a fixed power of $1+b_q$
since $\rho_q/a_q=b_q^2$. For a fixed spanning tree
the number of choices of another root along an edge
costs at most
$C(1+b_q)^4(1+n_i+n_j)^4$. At the first root there
is no volume sum. The finitely many powers of the
covers are paid by spare exponential as in Products
§5. The costs of moving a regular anchor, its gauge
directions, ordered derivatives and farthest-slot
moment are bounded by the polynomial of degree
$P_q(R_q+1)$ in Fixed marks §3, with $P_q=J_q-2$
and $R_q=J_q+1$ here as in Step. After spare cover
the losses are scale polynomials of Step §1, hence
bounded by $C_\delta M^\delta$ for every fixed
$\delta>0$. Explicitly one may use
$u^k e^{-u}\le k!$ for $u\ge0$, the displayed
degree, $J_q\le C(1+\log\log x_q)^{1/10}$ under
the schedule delays, and the derivative allocation
factor at most $p^{R_q}$. On a packing branch take
the value norm and retain the slot weights. These
costs are submultiplicative, including all exterior
signs in absolute value.

To include unmarked entries in the packing restoration
of §2 use their hit sum with spare cover from Step
(5). It is bounded by the unmarked $w_q/1000$ there
(in Step's notation for the unmarked smallness
parameter). One anchored-to-hit conversion can
increase it by $C(1+b_q)^4$ with spare cover.
Every additional unmarked vertex in the overlap
tree then costs at most $C(1+b_q)^8 w_q$, which
tends to zero by Step §1. The child choices at a
vertex of cover $n$ with $k$ children use
$n^k e^{-n}\le k!$ and the plane-tree bound
of Fixed marks (1). More explicitly give each
marked retained class a multiplier making its
hit at most $c(1+b_q)^{-4}$, after reserving its
given cover cost. With these multipliers and the
unmarked hits the rooted sum is bounded by a
geometric series of ratio below $1/2$. Undo
the multipliers on the prescribed marked list.
Only a fixed number of further polynomial
factors is lost, since there are at most $p$
marked occurrences. This estimates absolute
sums with the unordered divisors, including a
possible hit on a newly included packing support.

For a partition $\pi$ of $I$ into original occurrences
the powers in (5) of Separation give exactly
$$
         \prod_{\substack{A\in\pi\\\mathrm{occurrences}}}
                          M^{w_A-4}= M^{w_I-4}.                     \tag{4}
$$
Taking the small positive losses there and in the
preceding estimates to have sum below $\epsilon$
proves (2). It also justifies the regroupings by
absolute convergence of the marked corrections
at fixed volume. All periodic lifts retain their
original spin signs. The procedure can use
translation-covariant roots and a partition of
unity obtained by normalizing translates of one
nonnegative radial bump positive on a unit cube.
Transporting the data under the reflected grid
therefore transports the output arrays.

## 4. Prescribed collapsed positions

Now take the original labels and use the more
general term of Separation §1. In a block $B$
write $u_{q,B}^{w,\alpha}$ for the coefficient
of a field of dimension $w$ on the indicated
diagonal test derivative. Suppose
$$
  |u_{q,B}^{w,\alpha}|
       \le C_{\delta,B} M^{w_B-w-|\alpha|+\delta}
       \quad (w+|\alpha|\le w_B,\ \delta>0).                        \tag{5}
$$
This includes the singleton rule. A test derivative
before identification costs at most
$C\rho_q^{-|\alpha|}$, by using a test norm of
sufficiently high order on the original positions.
Increase its per-position order by the largest
derivative order needed at a block. On an output
list with dimensions $w$ use (2) on that list.
The resulting powers for each block are
$$
            M^{w_B-w-|\alpha|}M^{|\alpha|}M^{w-4}
                       = M^{w_B-4}.
$$
Use (4) once more. Thus (2) holds in the original
dimensions on summing these terms over partitions.
A block contributes the ordered product of its
original variables in the source convention of
Products. Disjoint block choices in different
entries multiply freely, and repetitions vanish.
This proves the assertion on exponent and packing
arrays as well as on the full product. It is
important to apply the derivative on the original
test first. Differentiating the cutoff in (1)
in place of that operation would specify different
terms.

In particular at a set $I$ a change of the
one-block coefficient contributes exactly the
single field array on the collapsed derivative
and its own singleton scalar. There is no other
position on which (1) could act in that term.
This is the linear freedom used below $q$.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
