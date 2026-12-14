# Filtered Wilson cofactors and their derivatives through saturation

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana
C14 and C18 at the D06 and E07 interfaces. Human operator Li Botao.
OpenAI Codex GPT-6 /root, proofs and exact diagnostics.
13 December 2026, Los Angeles. Input main
**468ccf41cf0011d40676fa10e60f9961fd9c7ca2**.

## 1. The original insertion

Use the rational filter of Renko6626 and native
ChatGPT Astra in [R176 §3](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/4f2905c5e93940df2e8d74f299713e95af7d1d8f/n1/research/november_d06_rotation_recovery_20261203/sharp_clipping_uv176.md)
**a52295f277b8d37f842e59d9fc41aa47a681889d**
and their cofactor of
[R179 §1](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/4f2905c5e93940df2e8d74f299713e95af7d1d8f/n1/research/november_d06_rotation_recovery_20261203/rooted_oriented_cofactor179.md)
**ff68d3999409b6bfb4e157a0bde7704b08915e52**.
We give a separate integrated estimate in the
strict residual interval, allowing general bounded
spectators. The price on the exceptional set here
depends on the filter scale. The estimate is for
the full integral, without fixing a link exterior.

Use [clipped normalization §1](wilson_clipped_normalization_dec13.md)
**3370f391f933d85249495974441cb82ff0a385e3** with all sixteen real spin signs
$\eta$, including periodic space and antiperiodic
time. Keep periodic links, $V=N^4$, $\beta=4/g^2$
with $\beta/\log N$ in a compact positive interval,
$0<c<c'<2G_0+4I_W$, $-cg^2<m\le1/2592$,
$d=(c'-c)g^2$. Let $H=\mathrm{chir}\,D_W^\eta(m)$
with spin chirality $\mathrm{chir}$, $H$ Hermitian,
and use the original signed vacuum $P_m$, partition
$Z_m$ and $d\mu_{\rm g}=e^{-S_W/g^2}dU$ with Haar
probability. Fix integers $\ell\ge1,K\ge0$ and
$p=\ell(K+1)$. For $v>0$ use precisely the even
function with $x=(z/v)^{2\ell}$,

$$
 f_v(z)=\frac1{1+x}+
 \frac{1-x}{1+x}
 \sum_{\substack{1\le j\le K\\{\rm Taylor\ orders}}}
       \frac12\binom{2j}{j}\left(\frac{x}{(1+x)^2}\right)^j .
$$

For the ordered $2h$-row coefficient of
[exterior edge §1](wilson_exterior_edge_dec13.md)
**f3d78af4382a42ef9dcbe48d0dbc83b989024a2d**
take one marked row:

$$
 \begin{aligned}
 J^\eta_{2h,v}(r_1,\ldots,r_{2h})
    =\int\frac{d\lambda}{\operatorname{Pf}(C)}
        e^{-\lambda^T C\,\mathrm{chir}\,H\lambda/2}
           \lambda(r_1 f_v(H))\lambda(r_2)\cdots\lambda(r_{2h}).
 \end{aligned}
$$

Here $\lambda(r)$ is evaluation of a row on
the original Majorana field. At $h=1$ the matrix
between the two rows, multiplied on the right
by $C\,\mathrm{chir}$, is exactly

$$
                  C_v(H)=(P_m H^{-1}) f_v(H)
$$

with polynomial adjugate $P_m H^{-1}$ as in R179.
Indeed for invertible $H$ the ordered two-row
matrix without filter is $P_m H^{-1}
\mathrm{chir}\,C^{-1}$ by Gaussian integration in
this order. The polynomial pair numerator gives
the same adjugate at every kernel. More explicitly
add a small mass to $D_W^\eta(m)$, avoiding its
finitely many singular masses. The unfiltered pair
matrix times $C\,\mathrm{chir}$ is polynomial
and commutes with the shifted $H$ there, hence
also at the limit. The rational filter is regular
on the entire real spectrum.

For fixed $k\ge0$ let $\partial^k$ denote the
mixed derivative once in each of $k$ directions
of $H$ along its affine shifts, holding the rows
and directions fixed at evaluation. Take Hermitian
directions $J$ with $C\,\mathrm{chir}\,J$ skew
and trace norm at most one. Let the first row
have Euclidean length at most one. For the others
use the cost of [local rows (1)](wilson_residual_local_rows_dec13.md)
**ed33a822c6568f28a0dab68df37631abf69d9868**,

$$
                \min(\|r_i\|_{\ell^{4/3}},g^{-1}\|r_i\|_2)\le1
                        \qquad(2\le i\le2h),
$$

where the first norm uses site counting measure
on spin-color lengths. For $0<v\le d/8$ and
$1\le h\le6V$ there are constants $C_*,\kappa>0$
uniform in $h,v,N$ and the sites such that

$$
 \boxed{\displaystyle
 \frac1{Z_m}\int\sup
      |\partial^k J^\eta_{2h,v}|\,d\mu_{\rm g}
 \le \frac{C_*^{h+1}}{g d^k}
       \left[(v/d)^{2p}
             +V e^{-\kappa/g^4}(d/v)^k\right].}                     \tag{1}
$$

The supremum includes all indicated rows and
directions, allowing their values to depend on
the links. The constants can depend on $k,\ell,K$
and the fixed model parameters. The order $k$
is fixed even when the insertion degree grows.

## 2. Two derivative bounds on the same rational function

For $0\le j\le k$, with operator norms on matrices,

$$
 \begin{aligned}
     \|\partial^j f_v(H)\|_{\rm op}&\le C v^{-j}
                                            &&\text{on every field},\\
     \|\partial^j f_v(H)\|_{\rm op}&\le C d^{-j}(v/d)^{2p}
                                            &&\text{on }G .
 \end{aligned}                                                       \tag{2}
$$

Here $G$ is the empty bad event in clipped normalization.
The function $f_1$ is proper rational with all poles
among the roots of $z^{2\ell}=-1$. Its partial
fractions are fixed multiples of
$(z-\zeta)^{-n}$ with $\operatorname{Im}\zeta\ne0$
and integer $n\ge1$. At $H/v$ each resolvent
norm is bounded by $1/|\operatorname{Im}\zeta|$
by Hermiticity. This stays bounded by twice that
number under complex perturbations of $H$ of norm
at most a sufficiently small fixed multiple of $v$,
by the Neumann series. Cauchy on a polydisk of
that radius divided by $k+1$ in each parameter
gives the first line. The directions have operator
norm at most one.

For the second line, $f_1(1/w)$ has a zero of
order at least $2p$ at $w=0$. Indeed set $y=w^{2\ell}$
and $r=y/(1+y)^2$. The sum with all orders
$j\ge1$ in the displayed filter equals
$((1-4r)^{-1/2}-1)/2=y/(1-y)$ near zero, by
the binomial series. With $(1-x)/(1+x)=(y-1)/(y+1)$
it cancels $y/(1+y)$, leaving at finite $K$ a
tail divisible by $y^{K+1}$. The power series in
$w$ is absolutely convergent through $|w|=1/2$.

On $G$, $\|H^{-1}\|_{\rm op}\le2/d$ by clipped
normalization §2. For complex perturbations $E$
of norm at most $d/4$ the inverse norm is at most
$4/d$. Thus $\|v(H+E)^{-1}\|_{\rm op}\le1/2$.
Evaluate the series at this matrix and take norms.
It gives $C(v/d)^{2p}$ throughout the perturbation
ball with no requirement of normality there.
Cauchy in $j$ parameters of radius $d/[4(k+1)]$
proves the remaining assertion of (2).

## 3. All undivided derivatives

In any term of Leibniz expansion, say $j$ derivatives
hit the filter. The other $k-j$ insert the ordered
even bilinears $-\lambda^T C\,\mathrm{chir}\,J\lambda/2$.
At each insertion a singular-value decomposition of
the coefficient matrix gives a sum of products of
two unit rows with total absolute coefficients at
most $1/2$. Here the right row uses the conjugation
in the singular-value decomposition, so the two
evaluations reproduce the bilinear with its transpose
order. Each such row costs at most $g^{-1}$ in
local rows (1). The first row after differentiation
costs at most $g^{-1}\|\partial^j f_v(H)\|_{\rm op}$.

Apply local rows (1) to the supremum of the
**unfiltered** coefficients on $2(h+k-j)$ slots
at the real mass. The integral on $G$ in original
units costs at most $C^{h+k-j+1}$ at unit row costs.
On $G^c$ it carries the additional factor
$V e^{-\kappa/g^4}$. These estimates include
singular points and use no division by the vacuum
there. Overfull lists vanish. Above $m_1$ take
$G$ to be the whole space. The same good bound
follows by accretivity and exterior volumes, since
all rows of unit cost have Euclidean norm at most
one and $\|D^{-1}\|_{\rm op}\le1/m_1$. Indeed the
square of the ordered Wick Pfaffian is the determinant
of the compressed covariance, bounded by the product
of the two row volumes and the corresponding power
of the operator norm.

Since $g^{-2(k-j)}=(c'-c)^{k-j}d^{-(k-j)}$,
the total cost on $G$ for each choice of derivatives
is at most $C_*^{h+1}g^{-1}d^{-k}(v/d)^{2p}$
by (2). On $G^c$ the last factor is replaced by
$V e^{-\kappa/g^4}(d/v)^j$. Increase the constant
to cover the at most $2^k$ subsets, using $v<d$.
This proves (1).

## 4. Consequence for fixed link roots and polynomial sums

In particular take the literal derivative
$J=X_e H$ in a bounded left Lie direction on
one link, with the action of $X_e$ restricted to
the cofactor. Differentiating the original skew
relation gives the required skew tangent, and
Hermiticity is preserved for real parameters.
Only the forward and reverse hops of two sites
are involved, with uniformly bounded rank and
norm, so $\|J\|_{\rm tr}\le C$. Let $K'$ be
any test matrix of bounded trace norm supported
at both ends on a fixed number of sites with
arbitrary separation. Then

$$
 \boxed{\displaystyle
 \frac1{Z_m}\int
    \left|\tfrac12\operatorname{Tr}(K' X_e C_v(H))\right|d\mu_{\rm g}
       \le \frac{C}{g d}
         \left[(v/d)^{2p}
                +V e^{-\kappa/g^4}d/v\right].}                       \tag{3}
$$

Indeed split the trace by singular vectors of
$K'$. The right row after the $C\,\mathrm{chir}$
factor still has bounded site support and hence
bounded $\ell^{4/3}$ norm. The same holds if the
derivative hits a test matrix whose derivative
has the same size and support bounds, using
(1) at $k=0$ for that separate term. Scalar
spectator derivatives must be included with
their own bounds.

More generally fix $h,k$ and positive constants
$A\ge\delta>0$. Allow $N^{-A}\le v\le N^{-\delta}$.
If a sum of terms of the form (1) has a uniform
bound $C N^a$ on the sum of absolute scalar
multipliers, including any link spectators,
the original normalized integral of its absolute
value is at most

$$
 C'(\log N)^{k+1/2}
  \left[N^{a-2p\delta}(\log N)^{2p}
          +N^{a+4+Ak}e^{-c_1(\log N)^2}\right].                     \tag{4}
$$

This follows from (1) by taking the supremum and
using the uniform filter bounds in (2) over the
whole scale interval. Thus $2p\delta>a$ suffices
for convergence to zero at these fixed orders.
For instance the bound in (3) at $p=5$ and
$v=N^{-1/2}$ tends to zero even after a total
factor $N^4$. The result concerns the marked
rational cofactor and its indicated derivatives.
It does not identify the full physical angular
sum with such a sum, remove the other source
contacts, or place the physical mass in this band.

[Exact checks](check_wilson_filtered_cofactors_dec13.py)
test the rational cancellation, paired adjugates
at kernels, tangents and the derivative costs.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
