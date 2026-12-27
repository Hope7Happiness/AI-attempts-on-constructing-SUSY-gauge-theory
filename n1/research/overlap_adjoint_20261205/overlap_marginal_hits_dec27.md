# A centered deletion beside arbitrary products through weight four

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap E10.2, E08.2 and E12.2.
Li Botao, operator. OpenAI Codex GPT-6 /root, 27 December 2026 UTC.
Input **cd0909ba6a615a55e88cf5d3aff8f90af1593874**.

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
* [Products (2)–(12)](overlap_schedule_products_dec26.md)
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
* [Columns §§1–3](overlap_schedule_columns_dec26.md)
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
* [Deletion (1)–(9)](overlap_variation_deletion_dec27.md)
  **9d55ce21d0122ce06d91e4024b8cc3c24b1a2f38**.

## 1. What survives at a hit

Work at fixed observation level $s$ and period $d$ as in
Deletion §1. Use the whole auxiliary history with any bounded
read, including its ordered exterior coefficients. Let $I$ be
a fixed finite list of the field coordinates of Products with
$3\le\Delta_i\le4$. All profiles may overlap. The subset of
labels of weight exactly four will be denoted by $I_4$. These
labels are even. Keep field derivatives in their given coordinates.
For a profile derivative on a lower-weight coordinate use that
derivative as the input test of the coordinate.

Take a smooth spin matrix $g$, acting as the identity in color,
and the physical profiles $f_i$. For $J\subseteq I_4$ put
$f_J=\prod_{i\in J}f_i$, with $f_\varnothing=1$.
In the notation of Spin and Deletion indicate the unchanged
physical list after a semicolon. Thus
$\widetilde\nu_{s,N}(g;I)$ uses $B_s(1-D)g_N$ at one measured
position and $\nu^{(N)}_{s,N}(g;I)$ uses $B_sg_N$, both summed
over that position. Here $B_s$ includes its waves, $D$ is the
microscopic half-overlap and $M_{l,N}=a_l/a_N$.

**Claim.** There are numerical linear maps $m_{d,N}(J)$ on
spin matrices determined by the indicated physical coordinates
on $J$ alone, independent of all profiles and of $s$ and the
measurement, such that
$$
 \begin{aligned}
 \widetilde\nu_{s,N}(g;I)
 &=\sum_{\substack{J\subseteq I_4\\\mathrm{incident\ sublists}}}
     \nu^{(N)}_{s,N}\big(f_J\,m_{d,N}(J)(g);I\setminus J\big)
     +E_{s,d,N},\\
 \|E_{s,d,N}\|_{\rm TV}
 &\le C_{s,d,I} M_{0,N}^{-1/3}\|g\|_{C^1},\\
 \|m_{d,N}(J)\|&\le C_{\epsilon,d,J}M_{0,N}^{\epsilon}
                      \qquad(\epsilon>0),\\
 \|m_{d,N}(\varnothing)-1\|&\le
          C_d\big(L_N^{-3/4}+\exp(-c b_N)\big) .
 \end{aligned}                                                       \tag{1}
$$
Use bounded sets in the fixed smooth profile norms and fixed
field coordinates. The argument of $m_{d,N}(J)$ is taken
pointwise. For a joint test identify $x_i=x_0$ for $i\in J$
at the position $x_0$ of the varying matrix. The claim also
holds on the stabilized shared graph. It does not require a
limit for each $m_{d,N}(J)$.

## 2. The signed recursion at constant tests

Subtract the output using $B_sDg_N$ from the output using
$B_sg_N$. Compute the former with the one passive slot of
Zero. First give the varying matrix a constant value $m$.
For the physical labels of $I_4$ evaluate the nonscalar
connected arrays of Products at constant profiles one, including
the profile arguments in their starting counterterms. These
profiles are periodic. In this computation a derivative on
a test of positive order gives zero. A derivative in the field
itself is retained. Use the full nonscalar arrays, including
all the lower readings and the selected packing. The numerical
scalar corrections will enter only in the complementary product.

Use $X_l[m]$ for the raw source of Deletion (3)–(4), namely
$\zeta'{}^T mX$ at the root of level $l$. Here $\zeta'$ is
the passive source, $X$ the ordinary centered letter. Denote
the reading of Zero (1) by $\eta$. It reads $m$ on $X_l[m]$.
For a sublist $J\subseteq I_4$ write $A_l^J(m)$ for a new
connected input of physical degree $J$ and passive degree one.
Use the following split at **every** level down to zero,
$$
 \eta_l^J(m)=\eta(A_l^J(m)),\qquad
 G_l^J(m)=A_l^J(m)-X_l[\eta_l^J(m)],\qquad
 \eta(G_l^J(m))=0 .                                                  \tag{2}
$$
Start $A_N^\varnothing$ with the grouped column of Zero §4
and $A_N^J=0$ otherwise. At $l\to l-1$ take the connected
coefficient with one input $G_l^U$ and with the other
physical inputs of Products on a partition of $J\setminus U$,
summing over $U\subseteq J$ and the partitions. Use the
exact coefficient of the marked step, including its
multiplicities. For $U=J$ this is just the linear operation
of Zero summed over the children. For $U\ne J$ it is a hit.
Their sum is $A_{l-1}^J$. Keep both lists of (2) signed, with
the negative letter on the raw list. Each of its possible
hits acts with the receiver of Hybrid §2. There is no product
of the two lists with each other.

In this prescription each nonempty physical part added at a
hit consists of even labels. The passive coefficient remains
odd in the ordinary slots. In particular it cannot be extracted
as a scalar. The combined color tensor is invariant. The reading
of Zero is therefore applicable again. For translation of a
parent use the induced translation of all its finer preimages.
Products §2 gives the same arrays in their translated root
frames at each incoming position. The marked step uses only
the labels in the term, its own anchor choices and the
translated unmarked integration. Each circuit of the common
lift at the reading has two spin signs. This gives the same
numerical map $\eta_l^J$ at every root after summing the
placements. The subtracted raw term in (2) has the same
covariance. This argument uses no translation of a single
child relative to a fixed parent.

## 3. Bound on the residuals

Use the divided cost $\|\cdot\|_*$ of Zero, including the
two moments and the separate raw and projected costs, and
operator norms in the argument $m$. We obtain for every
$\epsilon>0$
$$
       \|\eta_l^J\|+\|G_l^J\|_*
        \le C_{\epsilon,d,J}M_{0,N}^\epsilon M_{l,N}^{-3/4}.
                                                                        \tag{3}
$$
At the start use Deletion (3). On a linear step (2) costs
at most $C_{J_l}/L_l$ times the incoming divided norm by
Zero (2) and the $L_l^4$ children. On a hit every ordinary
part $U'$ of $J\setminus U$ costs
$C_\delta M_{0,l}^\delta$ by Products (2), (6).
Hybrid (2) with Transport (3) bounds the remaining
multilinear cost by a fixed power of a scale polynomial.
The incoming $h_l$ and outgoing division by $h_{l-1}$
cost at most two together. Retain the passive path with
its two moments on the same support. For an unmasked raw
letter at a split, use the common ball and its assigned
failed correction as in Zero §2. The letter has bounded
value there. At the physical start the extra chain has
the absolute exponential estimate of Zero §4.

To multiply these estimates, trace the unique passive input.
There are at most $|J|$ hits. Products of the pre-ratio
linear constants cost at most $C_J M_{l,N}^{1/4}$ by
Breaking (1) on the disjoint linear intervals. The missing
inverse ratios at the hits cost at most
$\prod_{r\ {\rm hit}} L_r$ relative to $M_{l,N}^{-1}$.
By Step (3)–(4) this product and all the finitely many
hit polynomials are bounded by $C_\delta M_{0,N}^\delta$
for any positive $\delta$. The same is true of the
placement count $C_J(1+N)^{|J|}$ since $M_{0,N}\ge3^N$.
Choose the individual losses with sum below $\epsilon$.
This proves (3). For $J=\varnothing$ keep the sharper
Deletion (5), with no factor $M_{0,N}^\epsilon$.

## 4. Reinstating the profiles

At an incoming root $v$ of level $l$ take (2) with
$m=g(a_l v)$ and multiply it by $f_J(a_l v)$. This
prescription starts exactly, since $J$ is empty at $N$.
For the ongoing residual use the following cases on
$l\to l-1$.

* If a hit uses a label of weight below four, keep the
  actual profiles and continue the whole term as an error.
  At least one new physical input has $w_{U'}-4\le-1/2$.
* Otherwise replace the profiles on all incoming physical
  parts at this step by their values at the outgoing root
  $o$ at $z=a_{l-1}o$. Replace also the matrix and the
  scalar factor already carried by the passive input by
  $g(z)$ and $f_U(z)$. On a linear step only the latter
  replacements occur. Continue each difference as an
  error. The fixed values factor out by multilinearity,
  giving (2) at $l-1$ times $f_J(z)$.

Here is the cost of the second rule. In a term of the hit
sum keep its actual anchor, all input roots, cover and
descendant hulls. With total cover size $n$ the distances
to $z$ in those hulls are bounded by
$$
          C_{J_l}(1+n)(1+b_l+b_{l-1})^{C_{J_l}} a_{l-1}.
                                                                        \tag{4}
$$
Indeed Columns §3 bounds the descendant diameters by
$C(1+n)b_l a_l$ on the input. Joining them uses the
overlapping inspection supports and placement moves of
Products (7). A connected path traverses at most the
total number of cover blocks, with the same column
halos as in Transport §3. The parent placement adds
the child cell and the output cover. Equivalently use
the diameter in Columns §3 with the joined output
cover, before summing its terms. A chain at $N$ retains
its cover cost as in Zero §4. For a support without a
common short lift the right side, after a fixed enlargement,
bounds the torus distance by the long-cover alternative
of Products §4. All tests being frozen are periodic, so
one may compare along a shortest torus path.

For one physical input replace its product test by its
constant value on that diagonal. The zeroth order
difference in the profile norm is bounded by (4) times
a first derivative bound. Every positive order $k$ in
the difference costs at most $C_{I,k}\rho_l^k$ times
the fixed derivative bounds, with $\rho_l=b_l^2a_l$.
Thus this difference costs at most
$C_I(1+n)p_{l-1} M_{0,l}^{-1}$ with a scale polynomial
$p_{l-1}$, including $L_l$. This estimate holds inside
the coefficient sums by Columns §1. In the marked step
take the difference on one factor at a time. Pay the
polynomial in $1+n$ by spare cover in the rooted
estimate of Products (7) and Transport (3). In particular
this operation does not require a moment of the field
kernel after the link sums have already been taken.
For the passive factor the same bound follows from
(4) and the first derivative of $f_U g$. On the
linear step use the first line of Zero (2) on the
difference.

With bounded test norms and $\|g\|_{C^1}\le1$, the
ordinary per-root cost of either first error at $l-1$
is at most
$$
        C_{\epsilon,d,I} M_{0,N}^{\epsilon}
                    M_{l,N}^{-3/4} M_{0,l}^{-1/2}.                  \tag{5}
$$
For the first case use the negative power just found
in Products (6), for the second use the full inverse
power of (4) with the profile estimate. Apply (3)
with smaller losses. Undo the division by paying
$h_l$ as in Deletion (8). Subsequent linear propagation
of an error uses Spin (8) with no zero reading required.
An additional hit uses Transport (3), with each new
ordinary part of weight at most four. Each label is
added at most once, including labels of the first
error. The entire continuation to $s$ therefore obeys
(5) for every prescribed final $\epsilon>0$, by the
same disjoint-interval and placement count as in §3.
The parity of an error after a low hit can change.
Here only the first bound of Transport (2) is needed.

At $s$ the unsplit residual costs
$C_{\epsilon,s,d,I}M_{0,N}^\epsilon M_{s,N}^{-3/4}$.
Restoration for the errors and this residual is as
in Spin §4. Each ordered coefficient contains exactly
one array of passive degree one, and the disjoint
remaining factors have the bounded field estimates
at $s$ and combined numerical estimates of Products §4
and Translations. In particular no absolute estimate
of a growing scalar counterterm in isolation occurs.
The sum over (5) is bounded using
$$
 \sum_{\substack{s<l\le N\\\mathrm{input\ levels}}}
       M_{l,N}^{-3/4} M_{0,l}^{-1/2}
   = M_{0,N}^{-1/2}
      \sum_{\substack{s<l\le N\\\mathrm{input\ levels}}} M_{l,N}^{-1/4}
   \le \frac{M_{0,N}^{-1/2}}{1-3^{-1/4}} .                          \tag{6}
$$

## 5. Full action and common coefficients

At every use of (2) take out the **positive** raw occurrence
$X_l[\eta_l^J]$ as a separate contribution. Its continuation
is the entire ket on the complementary labels, including
any further hits. To see this, select the coefficient linear
in the passive source at this stage. On the old connected
list the continuation is linear in that entry with all
other entries at passive degree zero. On the raw list use
an additional letter on the left of that same incoming ket.
Adding and subtracting the raw occurrence is an identity
for the sum of these two linear maps. Complementary
coefficients include all their old packing and scalar
factors. A coefficient containing one of the consumed
labels again is zero by the source rule. Each term in the
restoration therefore uses precisely the exponential on
the complementary labels. In particular a further hit of
the positive raw term is already included in its full
action, and the corresponding hit of the negative raw
term belongs to (2) or (5). This is the two-list calculation
of Deletion §3 with the passive input of degree $J$.
The labels moved past the other physical sources at
the split are all even. Identifying the passive copy at
the end gives the ordered signs of Spin §2.

Consequently each sum of positive occurrences over
the roots of level $l\ge s$ gives exactly
$$
        \nu^{(l)}_{s,N}
               \big(f_J\,\eta_l^J(g);I\setminus J\big).             \tag{7}
$$
This includes the endpoint $l=s$. At fixed $s,d$ replace
(7) by the same expression with superscript $(N)$.
By summing Spin (3) with loss $1/4$ over levels from
$l$ to $N-1$, the error is bounded by
$C_{s,d,I}\|\eta_l^J\| M_{0,l}^{-3/4}$ on the prescribed
unit balls. By (3) and (6) their sum costs at most
$C_{\epsilon,s,d,I} M_{0,N}^{-1/2+\epsilon}$.
Define the common maps by
$$
        m_{d,N}(J)=\mathbf1_{\{J=\varnothing\}}\,1
              -\sum_{\substack{0\le l\le N\\\mathrm{levels}}}
                    \eta_l^J .                                    \tag{8}
$$
The minus sign is that of $1-D$. The extra terms with
$l<s$ in (8) cost at most
$C_{\epsilon,s,d,I} M_{0,N}^{-3/4+\epsilon}$ by (3)
and the uniform bound on the superscript $(N)$ response
from Spin. Thus (8) uses the same lower endpoint for
all observations. Sum the geometric bounds in §3 for
(8), using Deletion (3), (5) on the empty sublist.
Keep even this small correction in (8), since a row
multiplying it later may grow. Taking $\epsilon=1/6$
in the errors proves (1).

For joint tests use the convergent expansion of Limits §4
with the additional derivative on the matrix argument.
The uniform derivative losses above are finite for each
fixed list. Diagonal restriction on the right of (1)
has the stated product values on decomposable tests.
For a graph apply Weak graph (2) to the original deletion
before splitting, as in Deletion §4, and Graph (1) to
each term of Spin. The bounded number of factors with
the growth in (1) preserves the arbitrary power estimate.
Tensor with the one shared Haar image. This proves (1)
in the claimed variation norm.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
