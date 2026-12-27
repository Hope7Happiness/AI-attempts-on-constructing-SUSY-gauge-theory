# Sixteen centered gluino deletions on the measured output

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap E10.2, E08.2 and E12.2.
Li Botao, operator. OpenAI Codex GPT-6 /root, 27 December 2026 UTC.
Input **9ef65f0ae4d1ede01862b2bde09ed1b5ad33c6b8**.

Use the [November manuscript](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02),
PDF blob **693327be07b624cd7c98344da10f6c6bab533fbb**,
Proposition 118.6 and Lemma 118.7, pp. 954–955, for the
shared substitutions. Assume the estimates of §§7–16 and
118–120 used in the cited adjoint inputs. Use the selected
massless four-axis antiperiodic SU(2) adjoint Majorana
half-overlap, periodic fundamental links, angle zero,
trivial imposed center, original vacuum and all saturations.
Take the cutoff limit at fixed selected period first.

* [Earlier equations (1)–(5)](overlap_field_equations_dec26.md)
  **03137729b0077af437f84542206828fbeeda1e5b**.
* [Words (1)–(3)](overlap_occupied_words_dec24.md)
  **72170af7001bbbb355ebe1409d7f09eb4df5b1f1**.
* [Chain (2)–(4)](overlap_occupied_chain_dec24.md)
  **c9c0d637e7553f0a75746d932f12cff6a0d4211e**.
* [Spin history §§1–3](overlap_schedule_bands_dec26.md)
  **74bd292239c35addb62e0774ca61a0914f78a452**.
* [Step (1)–(4)](overlap_schedule_step_dec26.md)
  **6733e4b85872a5f19ef58c725d7b51242c4d2bd8**.
* [Fixed marks §§2–4](overlap_order_marks_dec26.md)
  **8f15ec7cbb92f9f578b34d0b69d17cec24aed34b**.
* [Hybrid (2) and §2](overlap_original_current_hybrid_dec27.md)
  **447ccfffabbbf4103f96167ce1f398de064e2c30**.
* [Transport (1)–(5)](overlap_microscopic_marks_transport_dec26.md)
  **286cb32a18c186b232083936c10b49cb99eee797**.
* [Auxiliary §§2–4](overlap_microscopic_marks_auxiliary_dec26.md)
  **b2eb6e8d4745de6cc28f2c7686f3659e166df2ad**.
* [Products (3)–(12)](overlap_schedule_products_dec26.md)
  **6e9b4c707fe61b3e652d119cd70eb058fc749b41**.
* [Translations (5)–(6)](overlap_schedule_translations_dec26.md)
  **5f988c639db34254db83b538ce41e709b3d2a66e**.
* [Limits (1), (8), §§2–4](overlap_schedule_limits_dec26.md)
  **6cb1cb6755310124994ad9b99596bf95b2c66336**.
* [Graph (1)–(3)](overlap_microscopic_marks_graph_dec26.md)
  **634e9b24acb79b9589793c1cc9b97306c9a27d8e**.
* [Weak graph §2](overlap_variation_graph_dec27.md)
  **ae47b6bfaefde288240025c3576c762f8f9ab318**.
* [Breaking (1)](overlap_schedule_breaking_dec26.md)
  **0992360b2935d173f30409d694a615f25f76e188**.
* [Equations (2), (13), (16)](overlap_schedule_field_equations_dec26.md)
  **674823e519b703f01a1f50f78ac91f3258a65b38**.
* [Columns (1)–(2)](overlap_schedule_columns_dec26.md)
  **0af3494e8e99bbc22130965f8848da43fbe0af50**.
* [Spin (1)–(9)](overlap_variation_spin_dec27.md)
  **be65098bb0d708f185babdffaf05aed11c0ffb77**.
* [Period (1)](overlap_variation_spin_volume_dec27.md)
  **d74a183219329118aa63866e0ec8a220aae32de9**.
* [Incidence (1)–(4)](overlap_variation_incidence_dec27.md)
  **02ede945f88b2757c5fedf9d1f0454448adda994**.
* [Euler (1)–(5)](overlap_variation_euler_dec27.md)
  **c08038b71faec8e7415bd7c059c7329abe577ae2**.
* [Zero (1)–(6)](overlap_variation_zero_dec27.md)
  **c9fda7d43d537854df5cdb593d15ebebfc653c5a**.

## 1. The columns with the overlap factor

Keep the hypotheses, output and notation of Spin §1. Take any
finite list of the six bilinears and twenty-four curvature–gluino
fields with their original products. Include coincidences,
profile derivatives, and arbitrary overlap with the observation.
Use the whole history at fixed $s,d$. Put $M_{l,t}=a_l/a_t$.
For each slot in turn replace its row $B_s$ by
$B_s(1-D)g_N$, where $g_N$ is the sampled smooth periodic
spin matrix acting as the identity in color. Let
$\widetilde\nu_{s,N}(g)$ denote the sum of these coefficient
measures. The row $B_s g_N$ instead gives $\nu^{(N)}_{s,N}(g)$
of Spin. Both words are centered.

For $L_N=a_{N-1}/a_N$ and the cover radius $b_N$ of Columns,
$$
 \boxed{\displaystyle
 \|\widetilde\nu_{s,N}(g)-\nu^{(N)}_{s,N}(g)\|_{\rm TV}
 \le C_{s,d}\big(L_N^{-3/4}+ e^{-c b_N}+M_{0,N}^{-1/3}\big)
                        \|g\|_{C^1}.}                              \tag{1}
$$
Here the total variation includes the finite exterior norm.
Fixed bounds on the physical profiles and fixed coordinates
are implicit. The conclusion holds also on the stabilized
shared graph. Thus the two replacements have identical
limits, first in the cutoff and then on the local tests of
Period (1) as the period tends to infinity. No uniformity
in the period of the finite-cutoff bound (1) is needed.

To identify the measured terms in Equations (16), take
$k=2,n=0$, no difference and $\mathsf P=X_\alpha$ at
the varied site. Let the coefficient of row $(\beta,\alpha)$
be $(Cg)_{\beta\alpha}$ there. Suppress for now the factors
$a_r^4\alpha_i$ of Equations (13). With $C$ the charge matrix
and the transpose including the sites and adjoint colors,
$$
 \begin{aligned}
    [(1-D)C^{-1}]^T&=-(1-D)C^{-1},\\
       -2h_N^{-2}[(1-D)C^{-1}]^TCg_N X
                       &=2h_N^{-2}(1-D)g_N X .                    \tag{2}
 \end{aligned}
$$
The first identity uses $D^TC=CD$ and $C^T=-C$.
The minus in the second line is the parity of the multiplier.
Its action as a left deletion is an even derivation. It
passes the even tagged physical product in Incidence (1),
and on the output the deletion sign cancels the permutation
putting the new letter back at that position. Replacing one
letter preserves the conversion of Words (3). Thus the measured
part is exactly $2h_N^{-2}\widetilde\nu_{s,N}(g)$. The matrix
in (2) acts **before** $1-D$ on the spinor, with no commutation
of $D$ through $g_N$. For each actual equation row keep its
full prefactor. The estimate (1) concerns the replacement
itself.

## 2. Reducing the one-occurrence part

Before inserting the graph, the difference in (1) with the
opposite sign uses $B_s D g_N$. Work with the two copies of
Spin §2. In each coefficient there is just one passive slot,
from the changed row. Its ordinary letter has all the
ordinary contractions. The unmarked integrations include
the unmarked exponent and its packing and all of the actual
conditional draws. We call a step a hit when the connected
term containing the passive slot also uses a different input
carrying physical labels. Disjoint physical factors on restoring
the product do not count as hits. Terms before the first hit
are therefore the linear operation of Zero §1, independent
of the physical list.

First use an arbitrary constant spin matrix $m$ and carry out
the following computation at each root with no physical labels.
Write $X_r[m]$ for the second list of Zero at level $r$ with
the matrix $m$. At $N$ split the column of Zero §4 as
$$
          X_N[\eta_N(m)]+G_N(m),\qquad
          |\eta_N(m)|\le C e^{-c b_N}|m|,\qquad
          \eta(G_N(m))=0.                                          \tag{3}
$$
Here $\eta$ is the reading (1) of Zero. For $s\le r<N$
sum $T_rG_{r+1}(m)$ over the $L_{r+1}^4$ children of the
root and call the result $A_r(m)$. Make the exact split
$$
 \begin{aligned}
      \eta_r(m)&=\eta(A_r(m)),\\
       A_r(m)&=X_r[\eta_r(m)]+G_r(m),\qquad
       G_r(m)=A_r(m)-X_r[\eta_r(m)] .                              \tag{4}
 \end{aligned}
$$
The last expression is on the two lists of Zero, so
$\eta(G_r(m))=0$. This is an addition and subtraction
in the linear calculation with a new mark. In particular
the last term of (4) is a new raw occurrence with a minus
sign. It has not been projected into the old list. The two
lists meet in the common principal calculation of the
**next** linear step. They still have separate hits with
any other marked input, including the signs of the
restoration. At $s$ the identity means the corresponding
sum of actions on the terminal coefficient.

Each of the numerical matrices $\eta_r(m)$ is independent
of the root in its local frame. Translation by one parent
spacing permutes all children and their marked data with the
translated lift, as for the placements of Columns §1.
The argument uses the complete set of children and only
the integrations above this root. The single-root reading
at identity has two spin signs at the translated seam and
their product is one. Both the raw map and the subtraction
preserve the covariance. In particular the maps $m\mapsto
\eta_r(m)$ are ordinary numerical linear maps of spin matrices.
They may depend on $N,d$.

With the divided cost of Zero §1 and the norm of linear maps
on the fixed matrix space, (3) and (4) give
$$
 \begin{aligned}
   \|G_N\|_*&\le C,\\
   |\eta_r|+\|G_r\|_*&\le C_{J_{r+1}}L_{r+1}^{-1}
                                      \|G_{r+1}\|_* ,\\
   |\eta_r|+\|G_r\|_*&\le C M_{r,N}^{-3/4}\qquad(s\le r<N).           \tag{5}
 \end{aligned}
$$
The second line is the enhanced estimate of Zero (2)
times $L_{r+1}^4$ and the bounded reading and raw map. The
slot-weight ratio is already included there. For the last
line use Breaking (1) with exponent $1/4$ on the product.
Every constant appearing before the ratio here is bounded
by a fixed power of the pre-ratio bounds for the two ends,
the projection moments and the common cover in Zero.
The bounded number of initial levels may use a fixed
constant on their entire product.

## 3. The full action of each subtracted letter

Restore the profile by using $m=g(a_l v)$ at the incoming
root $v$ of level $l$. In a linear step $l\to l-1$ freeze
it at $g(a_{l-1}o)$, where $o$ is the parent. Keep the
difference as a separate term. For the frozen term use
(4) at that parent. For a hit use the actual values at
the child roots. At every split propagate the **positive**
raw term of (4) on the full incoming marked ket. In particular
its descendants which hit a physical field are included.
The negative raw term of $G_r$ also acts on that full ket.

Here is the algebra behind this organization. In the
recursive marked expansion select degree one in the new
slot. The ordinary degree-zero recursion in this slot
is unchanged. At a step with a new occurrence of empty
physical degree, the output of empty physical degree is
the linear map. Every other connected output from this
occurrence has at least one ordinary marked input, and is
in the hit sum. This holds on both lists by Hybrid §2.
Afterwards the functional from a prescribed new input to
the final coefficient, in the presence of **all** remaining
physical labels, is linear in that input. The restoration
is linear too since it contains the new slot only once.
Thus (4) is exact under that functional, at every step.
This accounts for a possible hit on an old packed element
and for disconnected complementary factors. There is no
use of a projection on the old ket to implement a raw
spin action.

By Chain (2) the full positive raw term at $r$ after the
site sum is exactly Spin (1) with the matrix function
$\eta_r\circ g$. All levels including the originally
separate term of (3) consequently cost in total at most
$$
   C_{s,d}\|g\|_{C^1}
       \left(e^{-c b_N}
        +\sum_{\substack{s\le r<N\\\mathrm{levels}}} M_{r,N}^{-3/4}
       \right)
   \le C'_{s,d}\|g\|_{C^1}\left(e^{-c b_N}+L_N^{-3/4}\right).          \tag{6}
$$
The uniform bound for the response at $r$ uses Spin (3)
summed from $s$, boundedness at $s$ by Limits (1), and
$M_{r,N}\ge3^{N-1-r}L_N$. This use of a smooth matrix is
why the freezing error is kept separate. An arbitrary
root-dependent array of small matrices has not been
estimated by (6).

## 4. First hits and freezing errors

At a step with input level $l>s$ use (5), also valid for
$\|G_N\|_*$ at $l=N$. The difference in the matrix under
freezing is bounded by $C a_{l-1}\|\nabla g\|_\infty$.
For this error use the first line of Zero (2) including
children. For a first hit use the ordinary norm, paying
$h_l$ to undo the division. With $J$ any nonempty sublist
of the low fields, Products (2), (6) gives the per-root
bound
$$
        w_J-4=\sum_{\substack{i\in J\\\mathrm{physical\ labels}}}
                    (\Delta_i-4)\le-1/2,\qquad
        |G_l(J)|\le C_\epsilon M_{0,l}^{-1/2+\epsilon}.             \tag{7}
$$
Here $G_l(J)$ denotes only the ordinary physical array of
Products. At least one such factor occurs in every first hit.
Apply Hybrid (2) with Transport (3), using the two list
costs separately, the fixed chain estimate for $l=N$,
and the true passive endpoint. In either case the resulting
per-root array at $l-1$ has ordinary cost at most
$$
         C_\epsilon \|g\|_{C^1}
                 M_{l,N}^{-3/4}M_{0,l}^{-1/2+\epsilon}.             \tag{8}
$$
The freezing error has a full inverse power from $a_{l-1}$
up to $L_l$. The factors $h_l,L_l$, the pre-ratio constant
and a bounded number of scale polynomials cost together
at most $C_\eta M_{0,l}^\eta$ for every $\eta>0$ by Step
(3)–(4). Use smaller losses in (7).

After (8), use ordinary linear propagation at cost (8)
of Spin and every further hit at cost (3) of Transport.
There are at most as many hits as physical labels, since
each adds a nonempty disjoint subset. The intervals in
the product of linear costs are disjoint. The number of
placements below $l$ is polynomial in $1+l$ for this
fixed list, so the resulting bound at $s$ is again (8)
with any prescribed final loss. Disconnected factors and
the numerical compensation use exactly Spin §4. The term
which reaches $s$ with no hit or freezing error has cost
$C_{s,d}M_{s,N}^{-3/4}\|g\|_\infty$ by (5), restoring the
fixed weight $h_s$ there. For $\epsilon=1/6$ the scale sum is
$$
 \begin{aligned}
 \sum_{\substack{s<l\le N\\\mathrm{input\ levels}}}
       M_{l,N}^{-3/4}M_{0,l}^{-1/3}
   &=M_{0,N}^{-1/3}
       \sum_{\substack{s<l\le N\\\mathrm{input\ levels}}}
               M_{l,N}^{-5/12}
     \le \frac{M_{0,N}^{-1/3}}{1-3^{-5/12}} .                     \tag{9}
 \end{aligned}
$$
This proves (1) on the marginal. The argument passes to
joint profiles by Limits §4, paying the extra derivative
on the matrix position in the tensor-product estimate.

For the graph apply Weak graph (2) to the original
deletion in (2), before any scale splitting, and Graph
(1) as in Spin §5 to the spin action. Undoing $2h_N^{-2}$
costs less than an arbitrary positive power of $M_{0,N}$
eventually. The replacement uses one product Haar array
for all edges. Its tensor product preserves the marginal
norm, and the error is below every fixed power of $a_N$.
This completes (1).

Together with Euler (3)–(5), the normalized replacement
of (2) and the individual physical gluino incidence have
the same limit on the thirty low fields. The proof used
the strict inequality in (7). It does not establish (1)
for a first hit solely on fields of weight four and does
not divide by any small singular value of a matrix of
equation coefficients.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
