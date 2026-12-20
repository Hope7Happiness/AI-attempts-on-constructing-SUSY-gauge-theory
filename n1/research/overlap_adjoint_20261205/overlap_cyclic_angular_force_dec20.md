# A signed temporal force identity under the unrestricted cyclic law

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
adjoint overlap C14 and C18. Human operator Li Botao.
OpenAI Codex GPT-6 /root/audit, 20 December 2026.
Input main `d6806aaa503ba15f19d2b88d72c5a8fe678c0e01`.

We give an identity for the full cyclic measure and prove uniform bounds
for its reference integration kernel. The interacting force and spectral
prediction costs remain open. The observables retain every overlap quartet,
adjoint and charged copy, exact zero and spectral multiplicity, but do not
control terminal blocking, the complete physical terminal source,
source-image multiplicities or exceptional source integrability. The flat
angle is a predictor for the noncommuting field, not a soft-probe
replacement. No gate or score change is claimed.

## 1. Reference law and its angular kernel

Use [#668, (1), (2), (10)](overlap_cyclic_toron_dec20.md) and the
[Haar eigenangle proof](overlap_cyclic_toron_haar_dec20.md). Let $u$
denote the **folded** distance of the thermal shift $1/2+\theta_4/\pi$
to the nearest integer, in $[0,1/2]$. Let $\eta$ be the three centered
spatial shifts. Put $c=\cos(2\pi u)$. With the limiting ratio
$W(\eta,u)$ of #668, the reference probability $d\mu_\eta=q(u)du$
is proportional to $(1+c)W(\eta,u)du$. The predictor is
$Y=G(e)+2G(\eta,u)$ of the [temporal transfer note](overlap_cyclic_temporal_transfer_dec20.md).
Fixing $\eta$, set
$$
 m(\eta)=\int Y\,d\mu_\eta,\qquad
 K(u)=\frac{\int_0^u q(s)(Y(s)-m(\eta))\,ds}{q(u)}.
$$
Then $K\ge0$ since $Y$ decreases in $u$. In the interior,
$(qK)'=q(Y-m(\eta))$. All terms are smooth up to both endpoints before
division by $q$. Indeed the summands of $G$ and their derivatives are
uniformly summable, and the log-ratio tails in #668 (10) decay exponentially
also after any fixed number of angular derivatives. Both $Y$ and $W$ are
even around either endpoint. Since $q(0)>0$ and
$q(1/2-t)=a t^2+O(t^4)$ for some $a>0$, centering the integral gives
$$
 K(u)=(Y(0)-m(\eta))u+O(u^3),\qquad
 K(1/2-t)=(m(\eta)-Y(1/2))t/3+O(t^3).
$$
In particular $K$ extends smoothly by zero at the endpoints. The uniform
bounds proved in §§3–4 are
$$
 0\le K<9/40,\qquad
 \int K\,d\mu_\eta\le (\int K^2\,d\mu_\eta)^{1/2}<22/125 .        \tag{1}
$$

## 2. Unrestricted density and the sign

Use the full same-field cyclic law $\mathbb P_N$ at
$a_N=x_b/128=1/[2(N+32)]$ and the low-window response $X_N$ of
[#666, (7)](overlap_cyclic_margin_dec19.md), including exact zeros.
This is the auxiliary same-field three-list cyclic law, not the physical
terminal-top law; “actual” below means actual within that auxiliary cyclic
law.
In the [tree coordinates of #662](overlap_site_fibers_dec19.md) keep
**all** remaining links and write the temporal seam bonds $V_x=Y_xR$,
$Y_{x_0}=1$. The root loop $R$ has an independent Haar reference.
Use the three spatial Polyakov loops based at that same site on slice
zero for $\eta$. They are independent of $R$ as functions of the
remaining coordinates. No commuting axes or infrared approximation is
assumed. Write
$$
 R=\cos\theta_4+i\sin\theta_4\,n\cdot\sigma,\qquad
 \theta_4=\pi(1/2\pm u)
$$
for axis $n$, Pauli matrices $\sigma$ and either sign. Under product Haar
the two branches are equiprobable, with folded density $2(1+c)$ and
uniform axis. Denote the other link coordinates, axis and sign by $z$
with their product reference $d\rho(z)$. Thus $\eta$ is fixed when
varying $u$. For gauge-weight product $w_\beta$ and positive cyclic
quotient $R_3$, the actual probability is
$$
 d\mathbb P_N=r(z,u)\,d\rho(z)q(u)du,\qquad
 r=\frac{2(1+c)}{q(u)}\frac{w_\beta(U)R_3(a_N;U)}{Z_3(a_N)} .
$$
The ratio $2(1+c)/q$ cancels smoothly. By the
[gauge support proof, §4](gauge_weight.md), the closed support lies inside
the Wilson gap domain. Positive auxiliary masses keep every denominator
nonzero there. Thus $r$ extends smoothly in $u$ by zero across the collar
boundary, with bounded derivative at each fixed cutoff. This costs no
unproved inverse-moment estimate.

Integration by parts in the reference coordinate yields
$$
 \boxed{
 \mathbb E_N X_N
 =\mathbb E_N m(\eta)+\mathbb E_N[X_N-Y]
 -\int K\,\partial_u r\,d\rho\,d\mu_\eta .}                       \tag{2}
$$
The endpoint term $[qKr]_0^{1/2}$ vanishes. The low-window indicator
is never differentiated. The last term uses the **raw derivative**
through every zero. On $r>0$ it equals
$-\mathbb E_N[K\partial_u\log r]$, since $\partial_u r=0$ at interior
zeros of the nonnegative smooth function. In the original coordinates,
$$
 \partial_u\log r
 =\partial_u\log w_\beta-\partial_u\log W
 +\tfrac14\sum_{(b,e_b)} e_b(1-b^2)
 \operatorname{Tr}\big[(b^2+(1-b^2)H)^{-1}\partial_uH\big],           \tag{3}
$$
where $H=D^*D$, $D$ is the thermal half overlap,
$(b,e_b)=(3a_N/2,2),(3a_N,1),(3\sqrt3a_N/2,-2)$ and
$\partial_u=\pm\pi\partial_{\theta_4}$ on each branch.
The trace counts all four slots per quartet. Formula (3) follows from
the positive mass polynomial, including at kernels of $D$.
The sum in (3) can be kept signed under the original expectation.
There is no bound here on the absolute size of the individual terms.

Let $F_N=-\int K\partial_u r\,d\rho\,d\mu_\eta$. Already #668 gives
$m(\eta)\le1.984381$, so $\limsup_N(\mathbb E_N[X_N-Y]+F_N)<0.015619$
suffices. With [the sharpened moments, (1)](overlap_cyclic_temporal_transfer_dec20.md)
the sufficient inequality becomes
$$
 \limsup_N\big(\mathbb E_N[X_N-Y]+F_N\big)<0.14.                      \tag{4}
$$
Indeed (2) gives a strict limsup below two, and the high-window error
tends to zero under the hypotheses of #666 (6). A directly testable
stronger pair of hypotheses is
$$
 \limsup_N\mathbb E_N[(-\partial_u\log r)_+]\le3/5,\qquad
 \limsup_N\mathbb E_N[X_N-Y]<1/200.
$$
Here $x_+=\max(x,0)$, and $(9/40)(3/5)+1/200=0.14$.
Alternatively, $F_N\le(22/125)\|(-\partial_u r)_+\|_{L^2(d\rho\,d\mu_\eta)}$
by (1). One may first average the raw derivative over $z$ at fixed $\eta$
before taking positive parts. This is valid by disintegration of $d\rho$
and the fixed-cutoff derivative bound.

Merged #670 controls surface-order logarithms and pressure through zero mass,
but does not imply the force $F_N$, either response-prediction term or an
angular-density derivative bound. No derivative of that pressure estimate is
taken. Even if (4) were proved, the conclusion would close only the auxiliary
#666 cyclic-response criterion. It would not by itself establish the physical
terminal-top law, a C14--C18 gate, coupled trajectory, continuum limit, ledger
entry or score change.

The [density test (5)](overlap_cyclic_temporal_transfer_dec20.md) bounds
the same $F_N$ by $\sqrt{D_N(4.59-(\mathbb E_N m(\eta))^2)}$.
One may take the smaller bound. Their usefulness differs even for smooth
angular densities. At fixed $\eta$ normalized bumps concentrating at an
interior point where $Y<m(\eta)$ have negative signed cost and unbounded
squared distance to every normalized increasing tilt. Indeed each such
tilt is uniformly bounded on a compact interior interval by the reciprocal
of the reference mass to its right. Conversely, adding a small centered
$\varepsilon\cos(2\pi j u)$ to density one gives bounded squared error
at most $\varepsilon^2$ for $0<\varepsilon<1/2$, while the one-sided
derivative integral grows linearly in $j$ on any fixed interior interval.
Neither example asserts a property of the interacting measure.

## 3. Two comparison densities for the kernel

Use $D_r(u)$ and $J_r(c)$ of #668, Haar proof §1. For a spatial radius
$|\eta|\le h$ put $p_-=(1+c)J_h(c)$, or use $p_-=1+c$ without a radius
bound. Set $p_+=(1+c)(4-c)J_0(c)$. Both $q/p_-$ and $p_+/q$ increase
in folded $u$. The first assertion is #668. To prove the second, define
$$
 f_c(x)=(\cosh\sqrt x-c)^{-1},\qquad
 B_c(x)=4[f_c(x+9/4)-f_c(x+27/4)]+2f_c(x+9).
$$
Then $-\partial_c\log W(\eta,u)=\sum_{k\in\mathbb Z^3} B_c(4\pi^2|k+\eta|^2)$
by #668 (10). This sum is maximal at $\eta=0$. Indeed for
$c=\cos\theta<1$, $0<\theta\le\pi$, the sine product applied to
$\sin((\theta+i\sqrt x)/2)$ and its conjugate gives
$$
 f_c(x)=\frac1{1-c}\prod_{j\in\mathbb Z}
       \left(1+\frac{x}{(2\pi j+\theta)^2}\right)^{-1}.
$$
Every finite product is a positive mixture of $e^{-tx}$ by the
elementary exponential integral for each factor. In $B_c$ the difference
multiplies the mixture by $e^{-9t/4}-e^{-27t/4}\ge0$. The periodized
Gaussian is maximal at zero by #668 §2. The first two product factors
already give summable decay of order $|k|^{-4}$ in three dimensions,
so the maximum persists in the product limit. Continuity in the original
exponentially summable series covers $c=1$.

The $k=0$ term at the maximum is $-\partial_c\log J_0$.
For the other terms $B_c(4\pi^2|k|^2)\le
12e^{-2\pi|k|}/(1-e^{-2\pi})^2$. Their sum is below $1/5$.
Indeed the first max-norm shell contributes at most
$6/530+12/7000+8/50000$ to the unscaled exponential sum.
From shell $j=2$ onward bound by $(24j^2+2)530^{-j}$ with successive
ratio below $1/2$. The checker verifies these constants. Since
$1/(4-c)\ge1/5$, the claimed second monotonicity follows.

If some coordinate of $\eta$ has magnitude at least $b$, then for
$0\le s\le t\le1/2$,
$$
 0\le Y(\eta,s)-Y(\eta,t)
 \le 2[D_b(s)-D_b(t)]+E_b,\qquad
 E_b=\frac{11\cdot2187}{512\pi^6}
      [(1-b)^{-6}+(1+b)^{-6}].                                    \tag{5}
$$
Here $0\le b<1$. In the positive Gaussian mixture of #668 §2 the
temporal difference is nonnegative. Thus the whole difference is bounded
by the one at spatial shift $(b,0,0)$. For every side mode of radius $r$,
$D_r(s)-D_r(t)\le D_r(0)-D_r(1/2)\le g(2\pi r)$, since each term at
a positive integer is at most the term at the preceding half-integer.
Use #666 (2), pair $k,-k$ by convexity as in #668, and bound
$\sum_{k\ne0}|k|^{-6}<11$ by two max-norm shells and the integral
of $24x^{-4}+2x^{-6}$ from two to infinity. This proves (5).

## 4. Uniform certificate

Write $L_p=\int_0^u p(s)ds/p(u)$, $R_p=\int_u^{1/2}p(t)dt/p(u)$.
For a function $D$ denote by $\ell_p(D),r_p(D)$ its normalized
$p$-means on those two intervals. Splitting the centered integral gives
$$
 K=\frac{L_q R_q}{L_q+R_q}[\ell_q(Y)-r_q(Y)].
$$
The monotone ratios of §3 give $L_{p_+}\le L_q\le L_{p_-}$ and
$R_{p_-}\le R_q\le R_{p_+}$. Average (5) on the two intervals under $q$.
The same monotone ratios, by the two-point covariance inequality with
decreasing $D_b$, give
$$
 K\le
 \frac{L_{p_-}R_{p_+}}{L_{p_-}+R_{p_+}}
 \big[2(\ell_{p_-}(D_b)-r_{p_+}(D_b))+E_b\big],\qquad
 q(u)\le\frac1{L_{p_+}+R_{p_-}}.                                    \tag{6}
$$
The second bound uses the unit normalization of $q$.

The checker uses 1024 equal cells of $[0,1/2]$ with rational outward
enclosures from #668. It takes the upper density sums through the current
cell divided by the cell's lower density and multiplied by the cell width
for the first two ratios in (6). On the last cell, cancel $1+c$ using
its decrease in the right ratio, and use just the right ratio to bound
the prefactor. Both conditional averages of decreasing $D_b$ decrease
when the dividing point moves right. Thus use the left endpoint for
the upper left average and the right endpoint for the lower right one,
with the pointwise upper bound or zero for an empty interval.
For the reference mass bound use lower density sums strictly before
and after the cell divided by the corresponding upper cell densities.
The cell width cancels. Multiply this mass bound by the squared upper
kernel and sum. The resulting upper bounds are in millionths.

| $|\eta|$ | $b$ | $h$ | $\sup K$ | $\int K^2\,d\mu_\eta$ |
|---|---:|---:|---:|---:|
| $[0,0.10]$ | 0 | 0.10 | 220701 | 26488 |
| $[0.10,0.16]$ | 0.05 | 0.16 | 224035 | 30715 |
| $[0.16,0.22]$ | 0.09 | 0.22 | 211389 | 30380 |
| $[0.22,0.28]$ | 0.12 | 0.28 | 196094 | 28169 |
| $[0.28,\sqrt3/2]$ | 0.16 | unrestricted | 186380 | 29269 |

Every lower radius squared is at least $3b^2$. The two maxima prove (1).
The checker also verifies the sign and raw derivative identity with
polynomial densities having interior zeros, using $q=(1-x^2)^2$ up to
normalization, $Y=1-x^2$ and $K=x(1-x^2)/7$ on $[0,1]$.

Run the [checker](check_overlap_cyclic_angular_force_dec20.py) with
Python in isolated mode. It loads the sibling #668 Haar checker.
