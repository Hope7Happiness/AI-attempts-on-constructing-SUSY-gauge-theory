# A localized mean estimate for shrinking clover pairs

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205, adjoint overlap E12.2.
Operator Li Botao, author OpenAI Codex GPT-6 /root, 29 December 2026 UTC.
Base [1f554a028a72c328167720bf4911ef8d508b64ac](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/tree/1f554a028a72c328167720bf4911ef8d508b64ac).

This is the fluctuation step in
[the marked contact comparison](overlap_shrinking_compensation_dec29.md).
Use the same hypotheses, fixed $d,t$ and one original division. The
fixed-stencil assumptions and the norms at the start of each step are
those of [Local §§1–2](overlap_joint_schedule_local_dec26.md).
Use the actual smooth collar, all four spin seams, all histories and
the full output of [Variation (1)–(2)](overlap_joint_schedule_variation_dec26.md).
In particular $d|\rho_t|$ is the norm measure of the unmarked ket
**before** projecting the readings. Center at $\mathbb E_0$ in the
original microscopic vacuum. That number need not be a mean under
the norm measure.

## 1. Statement

Let $H_v$ be any of the fixed-stencil gauge singlets of Local (3),
first alternative, allowing a fixed polynomial in $1+y$ in the value
bound as there. The clover pair uses
$H_v=F_p(v)\cdot F_{p'}(v)/(3g^2)$. Take deterministic complex numbers
$c_v$ on the fine sites. Put
$$
 U=\sum_v c_v H_v,\qquad A=\sum_v|c_v|,\qquad B=\max_v|c_v|,
 \qquad m_s=M_{s,N}=a_s/a_N,\quad a=a_N,\quad y=x_N.
$$
There is $Q=Q_N\ge1$, common to the finite set of stencil bounds,
independent of $c$, with $\log Q=o(\log(1/a))$, such that
$$
 \boxed{\displaystyle
  \int |U-\mathbb E_0 U|^2\,d|\rho_t|
       \le C_{t,d} Q^3\big(AB+A^2 m_t^{-28/5}\big).}              \tag{1}
$$
The factor $AB$ uses a total sum for one label only. Applying the
final inequality of Local (3) to the largest coefficient twice
would discard this gain.

## 2. One distinguished sum

Here are the estimates from Local that enter, to make the change of
units checkable. Work on evaluated arrays, with two distinct commuting
square-zero labels for $U$ and its conjugate. Keep the newly extracted
scalar at each step only for that step's estimate and store it outside
the next substitution. At a step from $s+1$ to $s$ with ratio
$L=m_s/m_{s+1}$, the even, scalar-subtracted linear cost is at most
$C_j L^{-3}$ at a single input root. Local §2 includes extractions
in this bound, with the identity value separated at the first step.
The per-anchor version counts $L^4$ children. The total version sums
the incoming anchor once. Thus, by Local (4),
$$
 C_j L\le\tfrac12 L^{6/5},\qquad
 C_j L^{-3}\le\tfrac12 L^{-14/5}.                                 \tag{2}
$$
This is precisely the parity and color estimate on the remaining
increment of Local §2, including the curvature required by one open
adjoint and the absence of an invariant scalar linear term. The
gauge weights are numerical. They change no parity, number of
outgoing letters or number of derivatives. For the joined term at
degree two use [Products (7)](overlap_schedule_products_dec26.md)
in the **distinguished input** version in Local §2 immediately
after (4). Its total anchor cost is bounded by a single-step
polynomial times the total cost of the input containing the first
label and the per-anchor cost of the other. This includes both
placements and the summation on relative anchors. Equivalently one
can freeze the site carrying $c_v$ on the first label and use the
total version of Local §4, then sum the resulting estimate against
$|c_v|$. One does not gain a volume factor for the second label.

Choose $Q$ as in Local (5) enlarged to cover the following finitely
many **single-step** costs, including each fixed degree constant.
At the first step include all costs for one and two fixed stencils,
the single distinguished sum, and the ratio powers needed below.
The initial bounds are $B$ per anchor and $A$ total, up to these
stencil costs. In particular, for coincident stencils use the
joint held coordinates of Local §2. The derivatives act on that
density, with both Borel factors held at their values. The first
mixed total bound has $AB$, since at one prescribed anchor the
other input uses the per-anchor estimate. No bound on derivatives
of $H_v$ is inferred. At later steps with two inputs include
$2L^{8/5}$ times the joined cost. Such an enlargement is allowed
by [Integration (3)–(4)](overlap_schedule_step_dec26.md) and
Local (5). Take maxima over the steps after including the indicated
fixed powers. There is no product of the maxima over the depth.
The same conclusion holds with any extra fixed powers of $1+y$.

For the remaining singleton let $D_s$ denote its per-anchor bound
and $T_s$ its total bound. For the mixed connected term let $V_s$
denote its total bound. The induction with these conventions gives
$$
 D_s\le Q B m_s^{6/5},\qquad
 T_s\le Q A m_s^{-14/5},\qquad
 V_s\le Q^3 AB m_s^{-8/5}.                                       \tag{3}
$$
The bounds include the new scalars at $s$. The initial split and
first step were included in $Q$ above. A singleton has only the
linear step (2) in the normalized connected expansion. The mixed
linear step costs at most half the last bound because
$-14/5\le-8/5$. The joined step costs at most
$$
 \frac{Q}{2L^{8/5}}\, T_{s+1}D_{s+1}
    \le \frac12 Q^3 AB m_s^{-8/5}.
$$
The two-label mixed term is the only possible join. This proves
(3) with unequal or coincident stencils, without multiplying two
independently integrated laws.

## 3. Restoration and the range of scales

The accumulated mixed scalar has size at most
$C Q^3 AB$ by $L\ge3$ and $\sum_{k\ge0}3^{-8k/5}<\infty$.
For one label the scalar accumulated minus $\mathbb E_0 U$ is
bounded by $C_{t,d} Q A m_t^{-14/5}$. Indeed evaluate just that label
at the empty coordinate as in Local §5. The unmarked vacuum gives
one and the remaining term is bounded by $T_t$. Conjugation gives
the second assertion for the other label. The singleton restriction
of the connected expansion is independent of the other label.

Multiply by the negative-mean exponential in both commuting labels.
Use the complete-line evaluation of Variation (2) at $t$, with its
fixed norm and the unmarked majorant. The mixed coefficient is
exactly the integral on the left of (1). In the restored expansion
it contains either the accumulated mixed scalar, the stopped mixed
increment, or a product of two centered singleton scalar differences
or stopped singleton increments, including both cross terms. Their
bounds by (3) are respectively $C Q^3 AB$, $C Q^3 AB m_t^{-8/5}$
and $C Q^2 A^2 m_t^{-28/5}$. This proves (1). The conclusion uses
no pointwise comparison of $|\rho_t|$ to a scalar vacuum density.

For two normalized cells with sides $h,k$ in bonds set
$c_v=h^{-2}k^{-2} f(v)g'(v)$ on their intersection and zero elsewhere,
with deterministic $|f|,|g'|\le1$. Write $u=\min(h,k)$,
$v_*=\max(h,k)$ and $p=(u/v_*)^2$. Then $A\le p$ and
$B\le p/u^4$. Cauchy–Schwarz and Variation (1) imply
$$
 \int |U-\mathbb E_0U|\,d|\rho_t|
     \le C_{t,d}Q^{3/2}p\,(u^{-2}+m_t^{-14/5}).                    \tag{4}
$$
Multiplication by any bounded history reading costs its supremum
norm in this estimate. In particular $p$ is retained before the
sum of profile coefficients over grid roots.

One common admissible minimum width is
$$
              H_N=\left\lceil e^{\sqrt y}(1+Q_N)^2\right\rceil .   \tag{5}
$$
It grows faster than every fixed power of $y$, while
$\log H_N=o(\log(1/a))$. The right hand side of (4) is then
$O_L(p\,y^{-L})$ for every fixed $L>0$ if $u\ge H_N$. The numerical
minimum may depend on the selected trajectory. It imposes no lower
bound on a fixed physical length. In particular every side at least
$M_{0,N}^{\eta}$ for any fixed $\eta>0$ is eventually in the range.
The proof also works with any common lower bound tending to infinity
so that both $u^{-1}$ and $Q^{3/2}u^{-2}$ beat the required polynomial
losses. It does not cover an unblocked single-site average.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
