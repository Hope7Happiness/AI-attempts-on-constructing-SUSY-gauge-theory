# Rough plaquettes and the full collar in physical current units

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap E07.2.
Li Botao, operator. OpenAI Codex GPT-6 /root, 27 December 2026 UTC.
Input main **bb45dba25ee963ce8585894b0f8158d1141b2d3e**.

Use the selected massless SU(2) adjoint Majorana half-overlap,
periodic gauge, four antiperiodic spin axes, fixed smooth collar,
trivial imposed center and zero angle. Keep the positive exponent,
fixed orientation, all saturations and original single denominator.
Take the cutoff limit at fixed period before the selected period
limit. Retain the almost-every-coupling and zero-energy selections
and the hypotheses of the cited adjoint results, including
[November §§7–16, 118–120 and 126–127](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02),
PDF blob **693327be07b624cd7c98344da10f6c6bab533fbb**.

* [Trace (1)–(6)](overlap_regulator_trace_dec27.md)
  **ddbd7eeca8e73e6c5bfd441a3d6dbb4200ff4f2b**.
* [Breaking (2)–(17)](overlap_schedule_breaking_dec26.md)
  **0992360b2935d173f30409d694a615f25f76e188**.
* [Parts (1)–(11)](overlap_schedule_regulator_parts_dec27.md)
  **c842152274a6436ce4f478aa7aa5ff5cf396eec9**.
* [Supercurrent (7)–(11)](overlap_supercurrent_separated_dec25.md)
  **c7243f773b7215c5e43a3654569860108ad099b8**.
* [Rows (1)–(4)](overlap_complete_breaking_dec26.md)
  **5a929d45142dc5b2042a37236fb186f63c0bc7cb**.
* [Matrix (1)–(7)](overlap_original_current_matrix_dec27.md)
  **acf29996bf35b5d5b40bd7b2b3ae0c87598527e7**.
* [Equations (2)–(18a)](overlap_schedule_field_equations_dec26.md)
  **674823e519b703f01a1f50f78ac91f3258a65b38**.
* [Step (1)–(6)](overlap_schedule_step_dec26.md)
  **6733e4b85872a5f19ef58c725d7b51242c4d2bd8**.
* [Columns (1)–(8)](overlap_schedule_columns_dec26.md)
  **0af3494e8e99bbc22130965f8848da43fbe0af50**.
* [Products (1)–(12)](overlap_schedule_products_dec26.md)
  **6e9b4c707fe61b3e652d119cd70eb058fc749b41**.
* [Marks §§2–4](overlap_order_marks_dec26.md)
  **8f15ec7cbb92f9f578b34d0b69d17cec24aed34b**.
* [Startup (1)–(2), §2](overlap_occupied_startup_dec24.md)
  **71c4234fcddd2237c65bbe7ace0651e1700e4e4d**.
* [Integration §§1–2](overlap_order_integration_dec26.md)
  **b02b1eb09ca4622023ba5ec0ac1bf3cbfb7130e9**.
* [Deletions (1)–(4)](overlap_composite_contacts_dec25.md)
  **02e29204efe6f5ff3735143eb36d3046fb870056**.
* [Output (1)–(5)](overlap_variation_output_dec27.md)
  **797288575d8246151fb0da4e30a300594f51e840**.
* [Incidence (1)–(4)](overlap_variation_incidence_dec27.md)
  **02ede945f88b2757c5fedf9d1f0454448adda994**.
* [Current (1)–(5)](overlap_marginal_current_dec27.md)
  **ded8854379930864d38f6ac3f2b21acf75ce1a54**.
* [Joint (1)–(4)](overlap_joint_schedule_limits_dec26.md)
  **61cffc261002b5877ff8a6035100c614e8fbff8b**.
* [Limits (1), (8)](overlap_schedule_limits_dec26.md)
  **6cb1cb6755310124994ad9b99596bf95b2c66336**.
* [Graph (1)–(5)](overlap_variation_graph_dec27.md)
  **ae47b6bfaefde288240025c3576c762f8f9ab318**.

## 1. What is subtracted

Use the two chiralities separately. For plus output write
$b_i^{(-)}, b_i^{(+)}$ for the two charge components of
the six terms in Rows §1, in the displayed order there.
Use $Z_N=k_1/(a_N\Lambda_N)$, the coupling $\beta_N$,
the lattice spacing $a_N$ and the current $J_N$ of Trace §1.
Fix the complete list $I$ of physical local polynomial
fields of Output §1. It may be empty. Use the full
centered output measure $\mathcal H_{s,N}$ of that section
including the history to zero, at fixed observation level
$s$ and period $d$. All insertion positions can meet
each other and the output. All bounds are for bounded
sets of smooth joint tests in the required finite norms.
The constants may depend on $I,s,d$.

For a charge $-1$ row $G$ of weight $9/2$ use the exact
normal form of Parts (2),
$$
      G(f)=e_N(G)\mathcal E_2^{(-)}(f)
           +\operatorname{div}_N(\kappa_N(G);f)+\Delta_N(G;f).
                                                                    \tag{1}
$$
The gauge equation $\mathcal E_2$ includes the differentiated
weight and the variation of the occupied ket with its
two one-slot terms. The two entries of $\kappa_N(G)$ use
$S,T$ in that order. Use the coefficient of $x_3$ of
the effective vector in Breaking (7) divided by the one
for $\mathcal E_2^{(-)}$ to obtain $e_N(G)$. Subtract
this multiple of the equation from the effective vector,
then take $(x_1,x_2)-v$ as in Parts §2. Put the test
difference from that section into $\Delta_N$. These
assignments are linear. The same rule is used for all
the rows below including when the raw support contains
a failed test.

Let $\mathcal B_N$ stand for the completed insertion
of Parts (4) with the fixed output in place of integration
against $W$. Complete the divergence as a current on
its exact central derivative and the remainder by
Breaking (14), (17), including the numerical terms.
In the gauge term retain the **same** equation operation
wherever it occurs, as in Matrix (4). Equivalently the
difference below uses the two nongauge completions only.
Write $\|\cdot\|_{\rm TV}$ for the total variation
of the coefficient measure. We claim
$$
 \begin{split}
 &\left\|\mathcal B_N(Z_N G)
          -e_N(G)\mathcal B_N(Z_N\mathcal E_2^{(-)})\right\|_{\rm TV}\\
 &\qquad \le C_{s,d,I}\big(
     |\kappa_{N,1}(G)|+\beta_N|\kappa_{N,2}(G)|
                                   +a_N^{1/20}\big) .              \tag{2}
 \end{split}
$$
For the rows used here the remainder satisfies Breaking
(10), with the post-integration qualification of §2
for a raw failure. In fact this is the proof of Matrix
(4) at the observation level. Its two current multipliers are
$$
  -\frac{k_1(\kappa_{N,1}-\kappa_{N,2}/2)}
            {\hat u_1-\hat u_2/2},
           \qquad -\frac{k_1\kappa_{N,2}}{\hat u_2}.
$$
The two completed projections are bounded there by
Joint §2, Matrix §2 and Output, since their reference
vectors are bounded and the difference profiles stay
in bounded smooth sets. Use Breaking (9) for the first
multiplier and Trace (2) for the second. For the
remainder use exactly the distinguished factor in
Output (3)–(4), following Breaking (16)–(17).
This proves (2). It also applies to the joint graph
by the bounded coefficient substitutions of Output
and Graph. The remainders are controlled at fixed
$s,d$ before going to the selected local period limit.

In (2) the displayed gauge row has a prescribed
signed meaning at a collision. To move it to the
variation, use the identity of Deletions (4) on
the whole word including the output. Equivalently
use Incidence (1)–(2) for the terms meeting the
output. Include the two-deletion cross term, with
coefficient one after antisymmetrizing. On a Borel
test the link derivative is the weak derivative
of the conditional output including its law.
One may use the full gauge row in the difference
by transferring its other charge with its own
completion using Breaking (16a). At large $d$
and beyond the successive cutoff thresholds this
adds at most $C_{s,d,I}|e_N(G)|a_N^{1/20}$.
There is no freedom to change a contact in just one
occurrence of the equation. If the other labels
and measured reads avoid $f$ by the margins in
Breaking, the gauge term is exponentially small
by Supercurrent, Lemma 3, and the incident terms
vanish. In that case (2) estimates the original
insertion without a gauge subtraction.

## 2. Failed tests in charge minus

Take the failed-stencil portion of each of the six
rows as in Parts §2. For an infinite kernel the
split is applied on the block chains of Breaking,
Lemma 1. Also allow a common test at the insertion
root, namely failure at a plaquette in a prescribed
signed-permutation invariant neighborhood of that
root of radius at most $b_N$ in mesh units, with
$b_N=\lceil(\log x_N)^2\rceil$. Here $x_N$ is the
reference inverse coupling of Step. Take $b_N$
large enough for every fixed finite stencil under
consideration. Use all original insertions, with
a multiplier one or zero for this event. A failure
means that the chord exceeds $t_N=S_N/\sqrt{x_N}$
where $S_N=\exp((\log\log x_N)^2)$.

With $G$ either such portion we have eventually
$$
 \begin{aligned}
    |e_N(G)|+|\kappa_N(G)|&\le e^{-2 S_N},\\
 \left\|\mathcal B_N(Z_NG)
       -e_N(G)\mathcal B_N(Z_N\mathcal E_2^{(-)})\right\|_{\rm TV}
                    &\le C_{s,d,I}\big(e^{-S_N}+a_N^{1/20}\big).
 \end{aligned}                                                     \tag{3}
$$
These are estimates in current units. They do
not estimate a local label by the fraction of
lattice sites where a test fails.

Indeed for a root test split the failures by
the first failed face in a fixed ordering. Keep
all the preceding negative decisions. Their
support has bounded $b_N$-cover and at most
$C(1+b_N)^4$ choices of the designated face.
The sum of the pieces has the signed symmetries.
On the included flags all decisions are fixed
in the startup packing. Terms without the
needed flag are zero. For an infinite spin
kernel add the attached chain to the support,
using $C(1+n/b_N)$ balls for $n$ blocks and
the spare exponential of Breaking, Lemma 1.
No ball of radius proportional to the full
chain length is needed. Only one occurrence
of this row is present. The other labels
are covered by the multiplicity estimate of
Marks §2. At a differentiated collar face
use the undivided derivative of Equations,
Lemma 2(a). Thus after using the fixed
polynomials the first step has gain at
least $e^{-4 S_N}$ for every block containing
this occurrence, including the extracted
coefficients. In fact the price before the
finite losses is $C'_j e^{-c'_j S_N^2}$
as in Parts §2, with $j=J_N$ and reciprocal
constants subject to Step (3). This pays
any fixed multiple of $S_N$ in the exponent
as well as the logarithms of the raw powers
of $t_N^{-1}$.

Apply Breaking (7) first at $N-1$ with the
actual columns initialized at $N$. In the
notation $M_{l,N}=a_l/a_N$ the initial vector
and unread remainder cost at most a fixed
polynomial in the top constants times
$e^{-4S_N}$. In every earlier step the
unread part gains $C_j L^{-3/2}$, where
$L$ is the actual ratio of that step.
The upward contribution to the effective
vector gains at most $4 C_j/L$ by Breaking
(6). Lifting through the last step costs
at most $4 L_N^{1/2}$. The inverse acts on
the actual columns because all their entries
at $N-1$ have been obtained from the original
bare stencils. The geometric sum gives an
effective vector of norm at most $e^{-3S_N}$.
The denominator in (1) tends to one. This
proves the first line of (3). The unread
bounds for $l\le N-1$ have the form (10)
of Breaking, absorbing the missing top
power of $L_N$ by the excess exponential.
At the top itself use the raw first-step
estimate, with all forcing partitions that
hit the distinguished label. A separate
norm bound on an unweighted failed entry
before this first integration is unnecessary.
Consequently (2) applies, giving the second
line since $\log\beta_N=o(S_N)$.

## 3. The other charge and a common rough region

In this charge use the root test in §2 on the
**whole** kinetic row or the **whole** overlap
variation. Write $\chi_N(o)$ for this indicator.
By Rows (3) the two terms are
$\chi_N\mathcal E_1^{(+)}$ and
$-\chi_N\mathcal E_2^{(+)}$. All four other
terms are zero in this charge. We claim
$$
        \|\mathcal B_N(Z_N\chi_N b_i^{(+)})\|_{\rm TV}
                       \le C_{s,d,I} a_N^{1/20}.                  \tag{4}
$$
The full $b_i^{(+)}$ satisfies this estimate by
Breaking (16a), Parts and Output. Thus it also
holds on $1-\chi_N$.

Here one must rule out a relevant term. It would
cost one inverse spacing, which the first-step
flag payment need not offset. Test against the
single separated reflected raw spinor $R'$ in
the proof of Breaking (16a). Its charge is
$-1$. The first charge projection can be left
out in this expectation because the mask is
neutral. The gluino equation passes through the
mask exactly. For the gauge equation first use
a smooth scalar multiplier of the links. The
extra term differentiating this multiplier
contains the gauge velocity, of charge $-1$,
and $R'$ of charge $-1$. It is identically zero
at every admitted field by Supercurrent §3,
since $-2$ is nonzero modulo four. This also
holds on every saturated stratum. The terms
where the links of $R'$ are varied vanish by
separation. Only the separated deletions are
left in Deletions (4), and each contains a
kernel over the positive gap. Approximate
the mask by bounded smooth functions in Haar
$L^1$ at the **fixed** cutoff. On the two
sides still present there are only bounded
weighted densities, since the differentiated
face is kept whole. Thus the hard multiplier
has the very same deletion formula without
any derivative of its sharp decision.

The remote deletions with this mask are bounded
by $C_d a_N^{-C}e^{-c\delta/a_N}$ for a fixed
gap $\delta>0$, as in Supercurrent, Lemma 3.
The mask costs the placements of §2 and is
kept in the same first integration. For example
the far part of a differentiated chain through
the varied link must reach a slot in $R'$.
Keeping half of its length rate pays this
estimate after the polynomial mark costs.
The single-gluino identity uses the same
argument on $1-D$.

To make the relevant estimate explicit put
$M=M_{0,N}$. In the decomposition on the raw
spinor $R^+$ of Breaking (16a), write $y$ for
the coefficient of $R^+$ in the masked row
and $G'$ for the remaining insertion.
The mask has the same symmetry and has no
initial good reading. After the first step
the ordinary one-reading recursion applies
with the original columns, just as in §2.
The unread estimate is at most Breaking (10).
For $0<\epsilon,\epsilon_1\le1/100$ the
three estimates in the proof of (16a) give
$$
 \begin{aligned}
   c_d M^{1-2\epsilon_1}|y|
    &\le |y|\,|\omega_{d,N}(R^+ R')|\\
    &\le C_d a_N^{-C}e^{-c\delta/a_N}
                       + C_{d,\epsilon}M^{-1+2\epsilon},\\
   |y|&\le C_{d,\epsilon}M^{-2+2\epsilon+2\epsilon_1}.
 \end{aligned}                                                     \tag{5}
$$
The lower bound uses the **unmasked** pair at
the same cutoff. Only the numerator of the
estimate has the mask. With the profile and
coupling factors in Breaking (16), both terms
therefore have the distinguished decay of
Output (3). Equations (4) and (5) follow.
This proof makes no assertion about applying
different flags to the individual hops inside
a single charge-plus equation. The complete
root split in (4) keeps the whole backreaction
on both sides of the split.

For the graph extension of (2)–(4) use the
argument of Graph (2)–(3) and Output §3.
The new masks have bounded value. The
$O(b_N)$ window is eventually inside
$\lfloor a_N^{-1/100}\rfloor$. For the
failed-stencil split on block chains,
truncate the chain length at a sufficiently
large multiple of $\log(1/a_N)$. The
exponential row sum of Breaking, Lemma 1,
bounds the discarded values by any required
power of $a_N$ after the same polynomial slot
and measurement costs as Graph §2. The
retained terms read one enlarged window.
Take the grouped, bounded-extension block
coefficients before summing their absolute
values. The differentiated face has the
truncation and negligible residual of
[Collar (1)–(4)](overlap_variation_collar_dec27.md)
**30afa9221d0039ece64f9da0b28b25cc7f932016**.
All new multipliers are invariant under site
gauge rotations after contracting the original
indices. Thus the same exclusions and endpoint
averages as in Graph §§2–3 apply. This step
keeps the graph and fixed auxiliary output of
that proof. It does not identify an arbitrary
new microscopic open column with a bounded
function of that graph.

## 4. The linear collar is a gauge equation to leading order

Use the common physical $\beta_N$ and the actual
Wilson coefficient $\beta_N-2\kappa$. Let
$G_W,G_w$ denote the force terms
$\gamma_\nu E^W_\nu\cdot X/(h_Nt_N)$ and
$\gamma_\nu E^w_\nu\cdot X/(h_Nt_N)$ with the
Euclidean contraction and test of Rows §1.
The collar row is $b_{\rm collar}=-G_w$.
For charge minus, including all one-slot terms,
$$
  \mathcal E_2^{(-)}=G_W+G_w-b_{\rm overlap}^{(-)} .
$$
On a good face put $r_p^2=2-\operatorname{Tr}U_p$.
By Rows (4) the logarithm of the collar differs
from its value at identity by
$-\kappa r_p^2+r(r_p^2)$ with $r(0)=r'(0)=0$.
Define the force remainder on the **whole**
domain by weighted subtraction
$$
     G_r=G_w-\frac{2\kappa}{\beta_N-2\kappa}G_W .
$$
No quotient is taken at a zero. Then the following
identity holds already in the original weighted
polynomial:
$$
 b_{\rm collar}+\frac{2\kappa}{\beta_N}\mathcal E_2^{(-)}
   =-\left(1-\frac{2\kappa}{\beta_N}\right)G_r
              -\frac{2\kappa}{\beta_N}b_{\rm overlap}^{(-)} .       \tag{6}
$$
In particular the sign on the last term uses
the negative cubic in the *breaking*, including
its one-slot corrections.

We prove the following bounds for the actual
coefficients of (1):
$$
 \boxed{\begin{aligned}
  \left|e_N(b_{\rm collar})+\frac{2\kappa}{\beta_N}\right|
               +|\kappa_N(b_{\rm collar})|
      &\le C\,\beta_N^{-1} x_N^{-1/3},\\
  \left|\frac{k_1\kappa_{N,2}(b_{\rm collar})}{\hat u_2}\right|
      &\le C\,x_N^{-1/3},\\
  \left\|\mathcal B_N(Z_N b_{\rm collar})
       - e_N(b_{\rm collar})
                   \mathcal B_N(Z_N\mathcal E_2^{(-)})\right\|_{\rm TV}
      &\le C_{s,d,I}\big(x_N^{-1/3}+a_N^{1/20}\big).
 \end{aligned}}                                                    \tag{7}
$$
In particular the actual collar has zero
individual trace weight in the limit. It
vanishes in the physical normalization on
separated tests. At contacts (7) specifies
the exact signed variation to retain, including
its correction to the leading term (6).

**Proof.** As in Contact §2 let
$P=\exp(C(1+\log\log x_N)^3)$ and let $A$
be a sufficiently large fixed exponent.
On the good chart the differentiated
$r(r_p^2)$ has cost $P^A t_N^3$. Indeed
$r'(r_p^2)$ has size $C t_N^2$ and the
ordinary link derivative of $r_p^2$ has
size $C t_N$. Through the current order,
each extra derivative in a normalized
direction supplies a weak factor. In a
term with at most two ordinary derivatives
of the cubic germ its vanishing order
pays for the remaining powers. With
three or more there are already three
weak factors. This is Integration §2
with one ordinary derivative instead
of a normalized one. After the factors
$g_0^2/2=2/(\beta_N-2\kappa)$ and
$(h_Nt_N)^{-1}$, the raw regular cost is
at most $P^A x_N^{-1}t_N^2$. The failed
terms use the whole differentiated face
and the same estimate as in (3). The
fermion contribution in (6) has raw
cost at most $P^A x_N^{-1}/t_N$ before
its factor $2\kappa/\beta_N$, by the block
chains and (9a) of Supercurrent. This bound
allows arbitrary spin projections and the
two extra slots. The top parameter obeys
$c x_N\le\beta_N\le C x_N$ by Step and
the fitted common history.

The map from a raw row to its effective
vector has norm at most $P^A$ on the
regular data by Breaking (7), (10)–(11).
It has the bound of §2 on a failed entry.
The passage to $(e_N,\kappa_N)$ is uniformly
bounded since the equation has $x_3$
coordinate tending to one. In particular
$\mathcal E_2^{(-)}$ itself has coefficients
$(1,0)$ **exactly**. Multiplying the resulting
estimate on (6) by $\beta_N$ gives at most
$$
   C P^{2A}\big(t_N^2+x_N^{-1}/t_N\big)
                    +C\beta_N e^{-2S_N}
      \le C' x_N^{-1/3}.
$$
For the inequality use $t_N=x_N^{-1/2}S_N$
and $\log(P^{2A} S_N^2)/\log x_N\to0$.
This proves the first line of (7), and
Trace (2) and (2) give the others. For the
other output reflect the calculations with
the opposite charges.

The subtraction in (7) is explicit even at
finite cutoff by (1). If placed on the other
side of the Ward identity it multiplies the
full normalized gauge variation. No bound on
that variation alone at coincident measured
fermions follows merely from the smallness
of its coefficient. The same qualification
applies to (3). None of the estimates here
assigns the remaining trace weight one among
the five other terms.
