# A resolvent bound for every bounded spinor array under the physical overlap law

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14 and C18 at B08.5,
D01 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
21 December 2026 UTC. Input main **cafb63c257cbaeed40dd4ef8a0c57cba8c44b615**.

## 1. The original field and the estimate

Keep [the common gauge event (2)](overlap_path_law_dec20.md)
at **fb04ebcbbf71d2727bc9e987a0263b2f9fd2ff46** and
[the extension (1)–(5)](overlap_path_lift_dec20.md)
at **0a229df254d698163e2ac2b1491fffff452436c2**.
Thus $N=32\cdot 3^i$, $V=N^4$, $\beta/\log N$ belongs to a fixed
compact positive interval, and $\ell=1+\log\beta$,
$\alpha=\sqrt{\ell/\beta}$, $\epsilon=\ell^{33/4}\beta^{-5/8}$.
Keep periodic gauge links and spatial spin, antiperiodic time,
the full smooth collar and the positive single Majorana exponent.
For $\Gamma$ the original chirality, the Hermitian Wilson matrix $H$
has $H^2\ge1/2$ on support. Use
[the November half overlap](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L14-L64)
$D=(1+\Gamma\,\mathrm{sign}(H))/2$ and $A=\Gamma D$.
On the event $\mathcal E$ the site coisometry $F$ of
[color rows (1)](overlap_path_rows_dec20.md) maps copies to physical
colors. It acts identically on spin. Write $A_{\rm f}$ for the free
operator on those copies. The seam is the same on both spaces.

For a matrix $W$ of columns, use $|W|_p$ for the $p$-mean over
sites of the Hilbert–Schmidt norms of its blocks of rows,
$|W|_\infty$ for their maximum. For $2\epsilon\le t\le1$ on
$\mathcal E$, simultaneously for all physical $W$, we prove
$$
 \boxed{\displaystyle
 \left|F^\dagger t(A\pm\mathrm i t)^{-1} W
       -t(A_{\rm f}\pm\mathrm i t)^{-1} F^\dagger W\right|_2
 \le C\left(\frac{\ell^2\alpha}{\sqrt t}
             +\frac{\ell^4\epsilon}{t}\right)|W|_\infty .}           \tag{1}
$$
There is no restriction on column count, gauge dependence or
orthogonality. The error tends to zero at $t=\ell^5\epsilon$
and at $t=\beta^{-3/5}$. The common event has failure probability at
most $e^{-BVs}$ with $s=\ell^{33}\beta^{-3/2}$ for prescribed fixed
$B>0$ and corresponding constants, in the original sea laws at
$0\le m\le1$, the homogeneous coefficient laws through the free
mean count $j_{\rm f}(1/2)$ and the original massless terminal top
in its own units. Use a larger exponent in the input for the last
assertion as in translated tails §2. No inverse at zero occurs.

## 2. Free kernels on the thermal grid

For a free unit shift $S$ along any signed axis, use the auxiliary
norm
$$
 \|v\|_{t}=|v|_\infty+
     \sup_{\substack{S\ {\rm axial\ shifts}\\ h\ge1\ {\rm integer}}}
             \frac{|(1-S^h)v|_\infty}{\sqrt{ht}} .
$$
Write $L=(A_{\rm f}\pm\mathrm i t)^{-1}$. For a second free shift
$S'$ and $k\ge1$ the bounds needed below are
$$
 \begin{aligned}
 \|Lv\|_t&\le C t^{-1}|v|_\infty ,\\
 \|L(1-S^h)v\|_t&\le C\sqrt{h/t}\,|v|_\infty .                    \tag{2}
 \end{aligned}
$$

In the principal momentum cube the symbol of $A_{\rm f}$ is
smooth, $A_{\rm f}(0)=0$, and its absolute value is scalar
$\ge c|p|$ by [free anchor §1](free_anchor.md).
Use a smooth cutoff equal to one for $|p|\le1/4$ and zero for
$|p|\ge1/2$. Use consecutive differences of its dyadic rescalings,
the innermost cutoff at scale between $t/2$ and $t$ and the outer
periodic remainder. On each resulting piece of scale $u$ the
resolvent symbol has derivatives through order six bounded by
$C_j u^{-1-j}$ at order $j$. Indeed each derivative of the inverse
inserts a bounded derivative of $A_{\rm f}$ and one more inverse,
with norm bounded by $C/u$ on this support. Include the cutoff by
the product rule. A difference of span $h$ on either side adds
the factor $C\min(1,hu)$ to the kernel bound below. For $hu\le1$
use $|1-e^{\mathrm i hp_\mu}|\le h|p_\mu|$ and the bounds
$h^j\le hu\,u^{-j}$ for derivatives of positive order. For
$hu>1$ use two translates of the kernel. The rules apply to
two differences at once.

Before the large translates, integration over volume $C u^4$,
with six integrations by parts on a largest coordinate of the
displacement $z$ when $u|z|>1$, bounds the kernel by
$C u^3(1+u|z|)^{-6}$ times the small-difference factors.
The series of block operator norms therefore sums to at most
$C/u$ times all the factors. The thermal kernel is its signed
periodization, by absolute Fourier convergence and evaluation at
the thermal momenta. Shifts across the seam preserve the row
norms. Spin dimension is fixed and tensoring by the copy
identity has no operator cost.

Use $1/u$ for the first bound in (2), and its product with
$\sqrt{ku}$ for the difference of span $k$, summing from $t/2$
upwards. For the second bound the sup norm follows from
$\min(1,hu)\le\sqrt{hu}$. For the difference term one needs
$$
 \sum_{u\ {\rm dyadic\ scales}}
        u^{-1}\min(1,hu)\min(1,ku)\le C\sqrt{hk}.
$$
Cauchy–Schwarz reduces this to
$\sum_u u^{-1}\min(1,hu)^2\le Ch$, by splitting at $1/h$.
This proves (2).

## 3. Separating a small operator from a small mean error

Use $\widetilde H,\widetilde A$ from extension (5). Thus
$\widetilde A$ is Hermitian and $\widetilde A F^\dagger=F^\dagger A$.
Write $J=\widetilde H-H_{\rm f}$. We split
$$
 \widetilde A-A_{\rm f}=B_1+B_2,\qquad
 \begin{aligned}
 \|L B_1 v\|_t &\le C\ell^2\alpha\,t^{-1/2}\|v\|_t,\\
 |B_2v|_2&\le C\ell^4\epsilon |v|_\infty .                        \tag{3}
 \end{aligned}
$$
The two terms need no separate spectral gaps.

First split $J$ itself. A hop uses a multiplication $Y$ followed
by a free shift and a bounded spin factor. At each dyadic
$h\le R$, $1/(2\epsilon)<R\le1/\epsilon$, use (3) of the extension
for the forward average $Y_h=G_h+L_h$. In the telescope from
$Y=Y_1$ to $Y_R$, twice a difference of adjacent levels is
$Y_h-S^hY_hS^{-h}$. Its $G_h$ part is exactly
$$
        (1-S^h)G_h+S^hG_h(1-S^{-h}).
$$
Since $|G_h|_\infty\le C\ell\alpha/\sqrt h$, (2) bounds the
first part after $L$ by $C\ell\alpha\,t^{-1/2}|v|_\infty$ in
the auxiliary norm. For the second use $t^{-1}$ in (2) and
$\sqrt{ht}\|v\|_t$ on the right. For $G_R$ use $Rt\ge1$.
For every $L_h$ use directly
$|L_h v|_2\le |L_h|_2|v|_\infty\le C\ell^3\epsilon |v|_\infty$.
All the shifts preserve the auxiliary norm. Summing over at most
$C\ell$ levels proves (3) for $J$ in place of the difference.

For the passage to $\widetilde A$ use the smooth sign extension
$f$ in extension (5) and the two integrals of extension §4.
If $U(v)=\exp(\mathrm i v H_{\rm f})$ and
$\widetilde U(v)=\exp(\mathrm i v\widetilde H)$, the first
integral has factors $U(v-w)J U(w)$. The free factors commute
with every shift. No commutation of $L$ with the free spin
evolution is needed. For the left product $L U(v-w)$ use the
following estimate. On the free grid the block kernel of $U(v-w)$
has summable operator norms with sum at most
$C(1+|v-w|)^4$, by the power series and propagation estimate of
extension §4. It preserves the auxiliary norm up to this factor.
Thus (2) still applies with $L U(v-w)$ by moving **only the
difference** through $U(v-w)$ and applying (2) to $U(v-w)$ of
the input. For $B_2$ the free left factor is unitary in the
second mean. This proves the two estimates for the first
integral with polynomial costs in $|v|$.

Put the entire second integral in $B_2$. Its middle factor
$J\widetilde U(w-z)J$ satisfies
$$
    |J\widetilde U(w-z)J v'|_2
                 \le C(1+|w-z|)^4\ell^2\epsilon |v'|_\infty .
$$
Indeed for each pair of hops and intermediate displacement the
two translated multiplication arrays from $J$ have product cost
at most $|Y|_4|Y'|_4\le C\ell^2\epsilon$ by extension (4)
and Hölder. The intermediate block is bounded by the summable
propagation bound in extension §4. Sum its operator bounds before
taking the remaining time integrals. The Fourier transform of $f$
has all polynomial moments by integration by parts. Integrating
both terms, including the factor $1/2$ in $\widetilde A$, gives
(3).

## 4. A bounded trial solution

Take $u=F^\dagger W$. The first constant in (3) including
$\ell^2\alpha/\sqrt t$ tends uniformly to zero since
$\ell^4\alpha^2/\epsilon\to0$. Hence for large $N$
$$
 v=(1+LB_1)^{-1}tLu,\qquad
 \|v\|_t\le C|W|_\infty,\qquad
 \|v-tLu\|_t\le C\ell^2\alpha\,t^{-1/2}|W|_\infty .
$$
This uses the geometric series in the auxiliary norm and (2).
Now $(\widetilde A\pm\mathrm i t)v=tu+B_2v$.
On the second mean the inverse has norm at most $1/t$.
The second estimate in (3) therefore gives
$$
 \left|t(\widetilde A\pm\mathrm i t)^{-1}u-v\right|_2
                           \le C\ell^4\epsilon\, t^{-1}|W|_\infty .
$$
The exact invariant subspace identity gives (1). This step needs
control of the trial solution in the site supremum before the
second mean is taken. A small number of exceptional singular
directions of a perturbation would not imply (1).

[Finite checks](check_overlap_row_resolvent_dec21.py) test the
thermal kernel, ordered shifts, scale sums, spin order and trial
inverse, including a kernel of the physical matrix.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
