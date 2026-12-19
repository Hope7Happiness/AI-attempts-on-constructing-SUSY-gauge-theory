# Normalized changes in the full overlap source polynomial at zero and positive mass

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14 and C18 at B08.5,
D01 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
19 December 2026 UTC. Concurrent main
**73bc7bf50b21594b9e4f64d5e72087545ee82960**.

Use [the vacuum estimate (2)](overlap_cut_vacuum_dec19.md)
at **335b62276d839f30bc899daa92eb52e68241ac44**.
Keep $N=32\cdot3^i$, $V=N^4$, $T=\log N$, $a=(\sqrt5-1)/2$,
$0\le\beta\le B T$, $0\le m\le1$. Write $C$ for the
unitary charge matrix in $CD_m$. The gauge links, thermal
spin signs, Haar measure and gauge collar stay fixed in
all comparisons. The perturbation $Y$ can be any complex
skew matrix on the complete fine Majorana space, including
a link-dependent measurable one. Norm bounds apply
pointwise on the admitted fields.

For $2h$ ordered counting-norm unit rows let $F(Y)$ be
the undivided reading with skew matrix $CD_m+Y$. Use any
nonempty subset of ternary widths $1,3,\ldots,3^i$ and
their direct sum with [all contacts of §2](overlap_all_width_pair_bounds_dec13.md).
Include fine rows by taking width one. The empty reading
is $\operatorname{Pf}(CD_m+Y)$. Let $Z(Y)$ be the integral
of this empty reading against $d\mu_\beta$, so $Z(0)=Z_m$.
A fixed gauge spectator of modulus at most one can
multiply any reading in the estimates. Rows, spectators
and chosen paths can depend on the links and are held
fixed in each comparison. Odd readings vanish.

## 1. The supporting massive product

Put
$$
 m_*=\exp(-NT),\qquad M=\max(m,m_*),\qquad R=\frac{M}{12V}.
$$
For $K=C_B N^{4-a}T^2$ with sufficiently large fixed
$C_B$ we have
$$
 \begin{aligned}
  1\le Z_M/Z_m&\le e^K,\\
  \sup_{\|Y\|\le R}\ \sup_{\mathrm{lists}} |F(Y)|
             &\le e^{1/2}(8/M)^h p_M .                             \tag{1}
 \end{aligned}
$$
In the first line $K$ can be replaced by zero if $m\ge m_*$.
Otherwise use $Z_m\ge Z_0$ and vacuum (2) at $t=NT$,
where $T^{2+a}t^{-a}=N^{-a}T^2$.

For the second line use the increasing complex singular
slots. For each $j$ the perturbation bound and the circle give
$$
 \sigma_j(CD_m+Y)\le\sigma_j(D_m)+R
                       \le (1+1/(12V))\sigma_j(D_M).
$$
The complementary Pfaffian on $2l$ orthonormal fine rows
has modulus bounded by the product of the square roots of
the last $12V-2l$ slots on the left by
[graph §2](overlap_cut_graphs_dec19.md). This costs at most
$e^{1/2}M^{-l}p_M$ even if the perturbed kernel is singular.
A term with more than $12V$ fine rows vanishes. No charge
symmetry of the perturbation beyond skewness is needed.

The stacked mean has squared norm at most $3/2$ and the
matrix of all the mixed noise contractions has norm at most
$(2+\sqrt3)/2<2$ by the same all-width calculation.
The row Gram volume for $2l$ means costs $(3/2)^l$.
Each contracted subset of the remaining rows contributes
the compressed noise Pfaffian, bounded by $2^{h-l}$ by
orthogonalizing and squaring. Thus the sum over assignments
costs at most
$$
  \sum_{\substack{0\le l\le h\\\mathrm{mean\ pair\ counts}}}
         {2h\choose 2l}(3/(2M))^l\,2^{h-l}
                          \le (8/M)^h .
$$
This proves (1) with a bound independent of the number of
observed levels. Every term includes its actual power of
the mean and the contact expansion preserves its order.

## 2. Comparing normalized coefficients

For $\|Y\|\le q R$ with $0\le q\le1/2$ define
$d=2q e^{K+1/2}$. Use $K=0$ where permitted in (1).
Then
$$
 \begin{aligned}
 |Z(Y)/Z_m-1|&\le d,\\
 \frac1{Z_m}\int\sup_{\mathrm{lists}}
           |F(Y)-F(0)|\,d\mu_\beta &\le d(8/M)^h .                  \tag{2}
 \end{aligned}
$$
For $q>0$ expand the polynomial $F(zY/q)$ in $z$.
Cauchy's circle formula at radius one bounds every
coefficient by the second line of (1). Sum all nonconstant
terms at $q$ using $q/(1-q)\le2q$, then take the supremum
and integrate. The empty list gives the first bound.
In particular $Z(Y)\ne0$ if $d<1$, and
$$
 \boxed{\displaystyle
  \int\sup_{\mathrm{lists}}
     \left|\frac{F(Y)}{Z(Y)}-\frac{F(0)}{Z_m}\right|\,d\mu_\beta
       \le (8/M)^h\,\frac{d(1+e^{K+1/2})}{1-d}.}                    \tag{3}
$$
Separate the numerator change and the reciprocal change,
using (1) also at $Y=0$. The expression is taken against
the *original* gauge law before cancellations between
fields. It includes every term supported at a zero of
the unperturbed Pfaffian.

For instance take $K=C_B N^{4-a}T^2$, $C_B\ge1$, on the
entire mass interval. Simultaneously for
$$
    h\le N^{3-a}T,\qquad \|Y\|\le e^{-7K},
$$
the left side of (3) is at most $e^{-K}$ for all sufficiently
large $N$. Indeed $R^{-1}\le12V e^{NT}\le e^{K/2}$,
$(8/M)^h\le e^{2K}$ and $d\le 2e^{1/2-11K/2}$.
This is a common zero-free neighborhood and absolute
normalized comparison with subvolume cost in the negative
log radius. It contains the complex mass perturbations
$Y=zC(1-D)$ for $|z|\le e^{-7K}$ by the charge identity
and $\|1-D\|\le1$. It also contains all simultaneous
perturbations obeying the same norm bound, without a
factor for their number of parameters. On any finite
affine family the integrated numerators and vacuum are
polynomials and their quotient is holomorphic there.

The radius at zero still decreases faster than any
inverse power. This comparison controls the change
from the original normalized coefficients. Their
absolute size at zero can still grow with $N$, so
the physical terminal ratio in C14 and C18 is unresolved.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
