# What is controlled at unit fine-tag scale

We give a consequence of [localized marks (15)](mark_localization.md)
on the same four-AP family. This explains precisely the strength
of the scalar information in the preceding argument. There is
no imported fine-tag convergence hypothesis. The comparator
below is defined by specific trees at this cutoff. No identification
with a different spin structure or transport is made.

## 1. Exact norm, including the low exterior subspace

Set $w_*=V^{-1/4}$, and use the exterior Hilbert norm of
coefficients in increasing orthonormal coordinates. Write
$T=\Phi(\Psi;w_*\eta)$ for the **centered** ket of
[words §1](../../overlap_adjoint_20261205/overlap_occupied_words_dec24.md).
Keep all $12V$ fine slots. In degree $2k$ let $T_{2k}^{\rm low}$
be the orthogonal projection onto the summands with at least one
slot in $E=1_{[0,R^{-1}]}(|D|)$, using the induced basis on
coefficients. Put $b_j=p_{2j}/V^j$, $d_j=\ell_j(R^{-1})/V^j$
where $\ell_j$ includes **any** low mass mark, $d_0=0$.
At each field
$$
 \begin{aligned}
 \|T_{2k}\|^2&=\sum_{i+j=k} b_i b_j,\\
 \|T_{2k}^{\rm low}\|^2
    &=\sum_{i+j=k}\big(b_i b_j-(b_i-d_i)(b_j-d_j)\big)
       \le 2\sum_{i+j=k}d_i b_j .                                 \tag{27}
 \end{aligned}
$$
Indeed in the basis of words §2 a mixed block has squared
norm polynomial $[v+z(1-v)/V]^2$ in a variable $z$ counting
two-slot selections. This counts two disjoint one-match
coordinates and the top coordinate. A mismatch contributes
$z/V$ per forced chiral line, hence $(z/V)^{2b}$ altogether.
Keeping no low slots sets every low block to its constant
term and kills a forced line. This proves (27) with the
original Pfaffian orientation and all exterior signs in $T$.
The two copies in the squared norm are at identical links.

Using the triangle inequality for the square root of a sum of
squares and gauge Cauchy–Schwarz on each product in (27) gives,
for each fixed $k$,
$$
 Z_0^{-1}\int\|T_{2k}\|\,d\mu\le\sum_{i+j=k}\sqrt{R_i R_j}=O_{d,k}(1),
 \quad
 Z_0^{-1}\int\|T_{2k}^{\rm low}\|\,d\mu
         \le\sum_{i+j=k}\sqrt{2L_i(R^{-1})R_j}
         =O_{d,k}(y^{-1/14}),                                     \tag{28}
$$
with $L_0=0$. On the exceptional event $G^c$ of localized
marks §6 the first integral restricted to that event is
$O_{d,k,M}(y^{-M})$ for every fixed $M$ by (21) on both
factors. In physical fine units $a=d w_*$ per slot this
costs only a fixed $d^{2k}$. This supplies the **fixed-degree**
analogue of the centered weight in
[exterior §2](../../overlap_adjoint_20261205/overlap_spectrum_exterior_dec25.md)
without a polynomial divisor. The all-degree radius of that
proof has a different quantifier.

## 2. One explicit transported comparator

In the disjoint-box frame of localized marks §6 choose internal
coordinate trees in **every** box. Join their roots by fixed
link paths to a common root, using the same left rotation
throughout each individual box. These paths may be chosen by
extending the disjoint trees to a spanning tree of the full
graph. The interior hop estimate in good boxes is unchanged by
a constant rotation. Let $D_{\rm f}^{\cal T}$ be the free AP
overlap pulled back by these real adjoint rotations. It is
gauge covariant since the remaining rotation at the common
root commutes with the free operator. Keep the four spin cuts
in the same representation as for $D$ and put
$K_{\rm f}^{\cal T}=(D_{\rm f}^{\cal T})^{-1}-I$.
Consider also all $12V$ independent auxiliary contact slots
$\zeta$ with normalized auxiliary Gaussian. Use
$$
 \begin{aligned}
 \Phi_{\rm full}
   &=\exp\!\left[\frac{w_*^2}2
       (\eta^TC^{-1}\eta-\zeta^TC^{-1}\zeta)\right]\,T,\\
 \Phi_{\rm cmp}
   &=p_0\exp\!\left[\frac{w_*^2}2
       \big(\eta^T(I+K_{\rm f}^{\cal T}) C^{-1}\eta
                   -\zeta^TC^{-1}\zeta\big)\right].
 \end{aligned}
$$
Then for every fixed degree bound $m_*$,
$$
 \frac1{Z_0}\int
    \|[\Phi_{\rm full}-\Phi_{\rm cmp}]_{\le m_*}\|\,d\mu
                 \le C_{d,m_*} y^{-1/40} .                         \tag{29}
$$

Here is the comparison argument. Work first without both explicit
contact terms. The part of $T$ with no low slot is exactly
$p_0\exp(w_*^2\eta^T K_{>}C^{-1}\eta/2)$, where $K_{>}$
is $D^{-1}-I$ restricted to $c>R^{-1}$ and zero elsewhere.
The identity holds also at $p_0=0$ by mandatory saturation.
The discarded part satisfies (28). On $G$ we have
$$
 V^{-1/2}\|K_{>}-K_{\rm f}^{\cal T}\|_{\rm HS}
                       \le C_d y^{-1/40}.                           \tag{30}
$$
To prove this let $h=y^{-1/36}$ and use the same cutoff
function $\phi$ as in localized marks §6. On each operator
take $A=\Gamma D$ and use the smoothened expression
$f_h(A)\Gamma-\phi(|A|/h)$ with
$f_h(t)=\phi(|t|/h)/t$, zero at the origin. It multiplies
the centered inverse on a positive height by $\phi(c/h)$.
By (23) the error from this substitution on the hard part
in the normalized norm of (30) is at most
$C(h+R^3\sqrt{F/V})$. This follows by the same doubling sum
of $c^{-2}$ with $R^{-1}<c\le2h$. For the free inverse the
Fourier sum costs $Ch$.

The two scalar functions of $A$ have Lipschitz constants at
most $C h^{-2}$. For Hermitian matrices a scalar Lipschitz
bound passes to the Hilbert–Schmidt difference by taking an
eigenbasis of the first on the left and of the second on the
right. Each entry of the difference is the scalar difference
times the inner product of those eigenvectors. By the trace
norm estimate of §6 and $\|D-D_{\rm f}^{\cal T}\|\le2$,
the input Hilbert–Schmidt difference divided by $\sqrt V$
is at most $C R^{-1/2}$ on $G$. Thus the comparison costs
$C h^{-2}R^{-1/2}=y^{-1/36+o(1)}$ as an upper bound.
This proves (30).

Both quadratic forms have bounded coefficient norm on $G$
by (22) and the free count. Exterior multiplication on fixed
degrees $i,j$ costs at most $\sqrt{\binom{i+j}i}$ by expanding
each coefficient and using Cauchy–Schwarz. Telescope the fixed
powers in the exponential to obtain (29) on $G$. On $G^c$
use (28) with its exceptional-set statement and (21) with
$j=0$ for the bounded free expression. Finally restore both
contact exponentials. Their quadratic coefficient norms are
bounded since $w_*^2=1/\sqrt V$ and $C$ is unitary, so the
same finite-degree multiplication suffices. This also allows
bounded spectators after taking the indicated norm.

The scale in (29) is essential. Substitution of two counting
unit rows with the *physical* weight $\sqrt a$ costs
$a/w_*^2=d^2/a$ already at degree two. The example
[toron (13)–(14)](toron.md) has a vanishing low norm in
these fine units and a growing physical readout. The
[direct row estimates](growing_graph.md) and (26) use
additional information. Neither (28) nor (29) asserts
a statement on thermal vacua, all source degrees at once,
or arbitrary physical auxiliary legs.
