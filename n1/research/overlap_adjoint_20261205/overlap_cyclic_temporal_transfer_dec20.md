# A conditional temporal-density and response bound for the three-list cyclic law

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
adjoint overlap C14 and C18. Human operator Li Botao. OpenAI Codex GPT-6
/root/chiral, 20 December 2026. Input [#668](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/pull/668),
`bdc82e0c3e53d95565fb4187fa25e6994b80be4f`.

**Result.** We certify two moments of the flat predictor and give a
conditional sufficient estimate for the unrestricted low response of
[#666](overlap_cyclic_margin_dec19.md). At squared temporal-density error
$1/64$ there is room for a root-mean-square response error strictly below
$7/1000$ with uniform slack. The density error only charges deviations
from a favorable monotone factor. Neither interacting error bound is
proved here. The observables retain every overlap quartet, adjoint and
charged copy, exact zero and spectral multiplicity, but do not control
terminal blocking, the complete physical terminal source, source-image
multiplicities or exceptional source integrability. The flat angle is a
predictor for the noncommuting field, not a soft-probe replacement. No
ledger, score, continuum or supersymmetry claim follows.

## 1. Reference law and predictor

Use the [uniform-angle proof](overlap_cyclic_toron_dec20.md), equations
(1)–(3), (10), and the [Haar eigenangle proof](overlap_cyclic_toron_haar_dec20.md).
At fixed spatial shift $\eta\in[-1/2,1/2]^3$ let $u$ be temporal shift
modulo one and $c=\cos(2\pi u)$. Let $\mu_\eta$ be probability proportional
to
$$
 W(\eta,u)(1+c)\,du,
 \qquad W(\eta,u)=\lim_N R_N(\eta,u)/R_N(\eta,1/2).
$$
Here $R_N$ is the three-list quotient at $a=1/[2(N+32)]=x_b/128$.
By #668 the limit is positive continuous, bounded above and below on
the compact torus. The flat predictor uses the full neutral and two
charged contributions
$$
 Y(\eta,u)=G(e)+2G(\eta,u),\quad
 G(\alpha)=\sum_{n\in\mathbb Z^4}g(2\pi|n+\alpha|),\quad e=(0,0,0,1/2),
$$
where $g(y)=2/[(1+y^2/9)(1+4y^2/27)(1+4y^2/9)]$. Both $W$ and $Y$ are
unchanged by $u\mapsto1-u$. In the folded coordinate $\min(u,1-u)$,
$Y$ is nonincreasing. We prove
$$
 \boxed{\quad\sup_\eta\int Y\,d\mu_\eta<1.86,\qquad
             \sup_\eta\int Y^2\,d\mu_\eta<4.59.\quad}            \tag{1}
$$
The same constants bound the upper limits of the corresponding flat
finite-cutoff moments by #668 uniform convergence.

## 2. A pointwise estimate of all side modes

For $r\ge0$ put $D_r(u)=\sum_{j\in\mathbb Z}g(2\pi\sqrt{r^2+(j+u)^2})$.
Then $G(\eta,u)=\sum_{k\in\mathbb Z^3}D_{|k+\eta|}(u)$.
When $r>0$ the bound in #666 (2) gives
$$
 D_r(u)\le\frac{2187}{512\pi^6}
 \sum_{j\in\mathbb Z}(r^2+(j+u)^2)^{-3}
 \le \frac{6561}{4096\pi^5 r^5}\,P(2\pi r),
$$
where
$$
 P(t)=1+2\sum_{j\ge1}e^{-jt}(1+jt+j^2t^2/3).
$$
Indeed the Fourier transform with frequency $2\pi j$ of
$(r^2+x^2)^{-1}$ is $\pi e^{-2\pi r|j|}/r$. Apply
$-(2r)^{-1}\partial_r$, then $-(4r)^{-1}\partial_r$ to obtain
$3\pi e^{-z}(1+z+z^2/3)/(8r^5)$ with $z=2\pi r|j|$. All coefficients
are nonnegative, so periodic summation is largest at zero. The derivative
of $e^{-z}(1+z+z^2/3)$ is $-e^{-z}(z+z^2)/3$, giving monotonicity.

If $|\eta|\le h<1$, all $k\ne0$ have $|k+\eta|\ge1-h$.
Use the pair bound on $k,-k$ in #668, Haar eigenangle proof §2, and
$\sum_{k\ne0}|k|^{-5}<11$. Uniformly in $u$ this gives
$$
 \sum_{k\ne0} D_{|k+\eta|}(u)
 \le T(h):=\frac{11\cdot6561}{8192\pi^5}
 [(1-h)^{-5}+(1+h)^{-5}]P(2\pi(1-h)).                            \tag{2}
$$
The factor $1/2$ from pairing the nonzero labels is included. This bound
does not replace a random side-mode contribution by just its mean in a
second moment.

## 3. Two certified moments

Use $C_d(h)=\cosh\sqrt{4\pi^2 h^2+d}$ and
$$
 J_h(c)=\frac{(C_{9/4}(h)-c)^4(C_9(h)-c)^2}{(C_{27/4}(h)-c)^4}.
$$
For $l\le|\eta|\le h\le0.30$ we have the pointwise envelope
$$
 B_{l,h}(u)=0.591509/3+2[D_l(u)+T(h)]\ge Y(\eta,u).
$$
Here the neutral bound is #666. The envelope decreases with folded $u$,
whereas $W/J_h$ increases by #668, Haar eigenangle proof §1.
For $p=1,2$ the covariance inequality applied under the probability
proportional to $J_h(c)(1+c)du$ gives
$$
 \int Y^p\,d\mu_\eta
 \le\frac{\int B_{l,h}(u)^p J_h(c)(1+c)\,du}
          {\int J_h(c)(1+c)\,du}.                               \tag{3}
$$
For $|\eta|\ge0.30$ one spatial coordinate has absolute value at least
$0.17$. The spatial monotonicity of the **whole** $G$ bounds it by the
value at $(0.17,0,0)$. Use $l=h=0.17$ in the envelope and replace $J_h$
by one in (3), since $W$ itself increases in folded $u$.

The following upper endpoints are in millionths. Each interval is closed.

| Spatial radius | First moment | Second moment |
|---|---:|---:|
| $[0,0.02]$ | 1853222 | 4576401 |
| $[0.02,0.04]$ | 1859319 | 4587181 |
| $[0.04,0.06]$ | 1851282 | 4503157 |
| $[0.06,0.08]$ | 1828688 | 4328922 |
| $[0.08,0.10]$ | 1791816 | 4077266 |
| $[0.10,0.12]$ | 1741862 | 3767845 |
| $[0.12,0.15]$ | 1707629 | 3521109 |
| $[0.15,0.18]$ | 1602749 | 2985316 |
| $[0.18,0.22]$ | 1521252 | 2582503 |
| $[0.22,0.26]$ | 1398298 | 2090789 |
| $[0.26,0.30]$ | 1332258 | 1837964 |
| $[0.30,\sqrt3/2]$ | 1760079 | 3386960 |

The checker uses the #668 rational hyperbolic and cosine enclosures on
2048 subintervals of the folded circle. For (2) use the lower rational
argument $t=2\pi_{\rm lo}(1-h)$, then
$z=(\sum_{i=0}^{30} t^i/i!)^{-1}\ge e^{-t}$. Sum the positive geometric
series for $P$ with $z$ in place of $e^{-t}$, yielding the upper bound
$$
 1+2\left[\frac z{1-z}+\frac{tz}{(1-z)^2}
         +\frac{t^2z(1+z)}{3(1-z)^3}\right].
$$
The interval upper endpoint of the positive envelope is squared
before integration. This proves (1).

## 4. Transfer to an interacting temporal marginal

Let $\mathbb P_N$ be the complete unrestricted **cyclic** law proportional to
$R_3(a;U)\,d\mu_\beta(U)$ of #666, with the same positive masses, thermal
spin and original gauge action and collar. It is distinct from the physical
terminal-top law. Use the four fundamental Polyakov loops at a fixed base
point in the four positive directions, with eigenangles $\theta_j\in[0,\pi]$.
Set $\eta_j=\theta_j/\pi$ modulo one for the spatial coordinates, centered
as above, and $u=1/2+\theta_4/\pi$ modulo one. This is only a measurable
predictor. Relative Cartan axes, noncommutation, any alternative signs
and transport effects are not assumed to match a flat connection.

Write $\lambda_N$ for the true spatial marginal and
$d\mathbb M_N=d\lambda_N(\eta)d\mu_\eta(u)$. No comparison of the
spatial marginal is required. Denote the density of the actual
$(\eta,u)$ marginal relative to $\mathbb M_N$ by $f$. It exists at
each fixed cutoff. Under product link Haar the four loops use disjoint
link sets, so their products are independent Haar matrices. The tilted
gauge density is bounded at each fixed cutoff by compactness, the smooth
collar and strictly positive auxiliary masses. Therefore the joint
eigenangle law has bounded density $p(\eta,u)$ against the product
of the four Haar class laws. If $s(\eta)$ denotes its spatial density
and $w_\eta=d\mu_\eta/[(1+c)du]$, then $f=p/(s w_\eta)$ where $s>0$.
The integral of $f^2$ under $\mathbb M_N$ is at most
$\|p\|_\infty/\inf w_\eta$ by first integrating $p^2/s$ against the
temporal class law. This finiteness does not assert a uniform estimate.

Fold the actual density by $f_+=(f(\eta,u)+f(\eta,1-u))/2$. Fix any
nonnegative $k(\eta,u)$ even under this reflection, nondecreasing in
folded $u$ and normalized to $\int k\,d\mu_\eta=1$ for each $\eta$.
With $k=1$ the following is a folded conditional chi-square divergence averaged
over $\lambda_N$. More generally use the squared error
$$
 D_N=\int (f_+-k)^2\,d\mathbb M_N.                                \tag{4}
$$
Since $Y$ is even, the discarded odd part integrates to zero exactly.
Since $k$ and $Y$ have opposite monotonicities at each $\eta$,
$\int(k-1)Y\,d\mu_\eta\le0$. Write $m(\eta)=\int Y\,d\mu_\eta$
and $m=\int m(\eta)\,d\lambda_N$. The complete expectation obeys
$$
 \begin{aligned}
 \mathbb E_N Y
 &\le m+\int(f_+-k)(Y-m(\eta))\,d\mathbb M_N\\
 &\le m+\sqrt{D_N\int \operatorname{Var}_{\mu_\eta}Y\,d\lambda_N}
 \le m+\sqrt{D_N(4.59-m^2)}.                                  \tag{5}
 \end{aligned}
$$
For the last bound we used $\int m(\eta)^2d\lambda_N\ge m^2$.
In fact $\int\operatorname{Var}_{\mu_\eta}Y\,d\lambda_N
=\operatorname{Var}_{\mathbb M_N}Y-\operatorname{Var}_{\lambda_N}m(\eta)$.
The removed variance here is justified by exact conditional centering.
For $D_N\le1/64$ the last expression in (5) increases with $m$ on
$[0,1.86]$, since $(1+D_N)\cdot (1.86)^2<4.59$. By (1) and
$4.59-1.86^2<(133/125)^2$,
$$
 \boxed{\qquad \mathbb E_N Y\le1.86+\frac{133}{125}\sqrt{D_N}
                 \le1.993 .\qquad}                              \tag{6}
$$
All response estimates here use a single expectation under the cyclic
probability. The density comparison (4) is a separate nonlinear marginal
hypothesis. It does not follow from the single-power response bound.

## 5. Prediction error and discarded conditional means

Let $X_N$ be the full low-window response in #666 (7), including all low
quartets, the exact zero contribution two per quartet and the same
cutoff $q=(1+\log\beta)^4/\sqrt\beta$. The high part tends to zero in
cyclic mean by #666 (6) on its prescribed sequence. For nested physical
conditioning sigma-algebras $\mathcal G_0\subset\mathcal G_1$ containing
$(\eta,u)$, put $M_i=\mathbb E_N[X_N\mid\mathcal G_i]$. At any fixed
cutoff all these variables are square integrable. Conditional orthogonality
gives
$$
 \begin{aligned}
 E_N^2&:=\mathbb E_N[(X_N-Y)^2]\\
 &=\mathbb E_N\operatorname{Var}_N(X_N\mid\mathcal G_1)
   +\mathbb E_N[(M_1-M_0)^2]+\mathbb E_N[(M_0-Y)^2].              \tag{7}
 \end{aligned}
$$
Indeed $X_N-M_1$ has zero conditional mean at level one and $M_1-M_0$
has zero conditional mean at level zero. This explicitly pays the variance
of every discarded conditional mean. Further levels telescope by the same
identity. It uses the true joint law of fields and angles, with no second
power of the field density. Thus
$$
 \limsup_N D_N\le1/64,\qquad \limsup_N E_N<7/1000
 \quad\Longrightarrow\quad
 \limsup_N \mathbb E_N X_N <2.                                 \tag{8}
$$
Use $\mathbb E_N X_N\le\mathbb E_N Y+E_N$ and continuity in (5)
near $1/64$. For a one-sided estimate, $E_N$ in (8) may be replaced
by $\mathbb E_N(M_0-Y)$ since the response mean is linear.
For example, if $\limsup D_N\le1/100$ the admissible error increases
to any fixed amount strictly below $0.0336$.
The implication is a sufficient condition for the cyclic-response
normalization test of #666. Neither smallness condition has been shown
for the interacting gauge law.

The surface-order logarithm and pressure bounds of merged #670 do not imply
the conditional density target $D_N$, prediction error $E_N$, a signed
angular force or an angular-density derivative bound; no derivative of its
pressure estimate is taken here. Even if (8) were proved, it would close only
the auxiliary #666 cyclic-response criterion. It would not by itself prove
the physical terminal-top law, a C14--C18 gate, coupled trajectory, continuum
limit, ledger entry or score change.

## 6. A favorable Gaussian determinant with stated hypotheses

At a commuting flat background let $d_\mu$ be the periodic adjoint forward
covariant differences, and $L=\sum d_\mu^*d_\mu$. The shifts commute with
each other and their adjoints. For a four-component real adjoint gauge
fluctuation $B$ the quadratic expression
$$
 \sum_{\mu<\nu}\|d_\mu B_\nu-d_\nu B_\mu\|^2+
 \left\|\sum_\mu d_\mu^* B_\mu\right\|^2+
 \epsilon\sum_\mu\|B_\mu\|^2
 =\sum_\mu\langle B_\mu,(L+\epsilon)B_\mu\rangle
$$
follows by expansion since commuting mixed terms cancel.
With $\epsilon>0$, four real Gaussian components give
$\det(L+\epsilon)^{-2}$ up to a constant, while a complex Grassmann ghost
pair with this same kernel gives $\det(L+\epsilon)$. The combined power
is $-1$. The periodic charged shifts differ from the thermal shifts by
$1/2$ in time. Hence for each spatial momentum and charged copy the
temporal product of scalar eigenvalues is
$$
 2[\cosh(N\operatorname{arcosh}(1+2s+\epsilon/2))+c],
 \qquad s=\sum_{j=1}^3\sin^2(p_j/2),
$$
by the Chebyshev formula of #668. The neutral part is constant in $u$.
Thus this particular regularized Gaussian and ghost factor is favorable
after conditional normalization as $k$. This proves the sign for the
displayed quadratic model. Using it for the original law would require
bounding the full residual (4), including the collar, interaction terms,
holonomy measure, zero-mode treatment, and any regulator removal.
No identification with a completed one-loop measure is assumed.

Run `python3 -I -B n1/research/overlap_adjoint_20261205/check_overlap_cyclic_temporal_transfer_dec20.py`
for the rational interval certificate and finite transfer identities.
