# Joint rough-face and small-spectrum tails in the original overlap integral

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), overlap-adjoint-20261205, adjoint overlap.
C14 and C18. Li Botao, human operator.
OpenAI Codex GPT-6, /root, derivation. 12 December 2026.
Input main **596e349550ee9921d83db491597bdb181b0ce8cb**.
[Pressure input](overlap_full_pressure_dec12.md)
**5c9c774fbc2d5a9110144b0636fcf9f18e54e9cd**.

## 1. Original units and the simultaneous estimate

Keep the [original thermal overlap](overlap_full_pressure_dec12.md)
at $N=32\cdot3^j$, $V=N^4$, $\beta/\log N$ in a fixed compact
positive interval and $D_m=m+(1-m)D$ for $0\le m\le1$. Use
the [November normalization](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L52-L64),
positive Majorana exponent and [original collar](../overlap_adjoint_20261205/gauge_weight.md).
The pure gauge weight with Haar probability is $d\mu_\beta$,
its integral $Z_{\rm g}$ and the original vacuum integral
$Z_m=\int p(D_m)d\mu_\beta$. For each of the $6V$ faces let

$$
 X_f=\beta E_f=\beta(1-\operatorname{tr}_{\mathbf2}U_f/2),\qquad
 H_h=\sum_{f\ \mathrm{faces}} X_f\mathbf1_{\{X_f\ge h\}},
                    \qquad h\ge0.
$$

Use [the complete exterior products](physical_1212/signed_radius.md).
Order the singular values $\sigma_i$ of the charge-skew matrix
increasingly, once per skew pair. For $0\le k\le6V$ let $W_k$
be the maximum modulus of an undivided coefficient on $2k$ unit
rows. Write $u=\beta^{-1}$ and

$$
 \begin{aligned}
 W_k&=\prod_{i>k\ \mathrm{pairs}}\sigma_i,\qquad
 C(u)=\prod_{i\ \mathrm{pairs}}\max(u,\sigma_i),\\
 L_k&=\sum_{i>k\ \mathrm{pairs}}\log^+(u/\sigma_i),\qquad
 \varepsilon_\beta=(1+\log\beta)^2/\beta .
 \end{aligned}
$$

Here $\log^+$ is the nonnegative part of the logarithm, infinite
at a zero denominator. A factor $e^{L_k}W_k$ at a zero of $W_k$
is defined by continuous extension, the product of the clipped
remaining values. In particular for an inequality on events
one can use the truncated mark $e^{\min(L_k,M)}$ for every
finite $M$ instead.

For $a=1/16$ there is a fixed $C$ such that

$$
 \boxed{
 \frac1{Z_m}\int e^{aH_h}
       \max_{0\le k\le6V}\big(u^k W_k e^{L_k}\big)\,d\mu_\beta
       \le \exp\big[C V(\varepsilon_\beta+e^{-a h})\big].}           \tag{1}
$$

The maximum is exactly $C(u)$, by dropping the first $k$
clipped factors and using equality at $k=0$. In particular
simultaneously for every $k$, the contribution in original
vacuum units of $aH_h+L_k\ge t$ to $u^kW_k$ is at most
$\exp[C V(\varepsilon_\beta+e^{-a h})-t]$. The same estimate
holds if the maximum is taken over the weighted coefficients
with their **individual** event indicators inside the integral,
by the pointwise inequality. This includes all minors that
survive exact kernels. The scale $u$ here weights a pair of
unit rows and leaves the original source normalization intact.

At $m=0$, set $b=N/32$, $r=12\cdot32^4$ and take the
[actual terminal top](../overlap_adjoint_20261205/terminal_normalization_equivalence.md)
$T_b$ at any fixed grid origin. Then

$$
 \boxed{\frac1{Z_0}\int_{\{aH_h+L_{r/2}\ge t\}} T_b\,d\mu_\beta
           \le C_r\exp[C V(\varepsilon_\beta+e^{-a h})-t].}          \tag{2}
$$

The entire fixed-resolution terminal algebra has this same
exceptional-set bound with a constant for its exterior norm,
also against bounded gauge spectators. Indeed at
$c_b=(1-b^{-1})/2$ and $t_b=(bc_b)^{-1}$ the top expansion of
[§6 of the pressure proof](overlap_full_pressure_dec12.md)
has at most $\binom{r/2}{k}$ terms bounded by
$c_b^{r/2}t_b^k W_k$ at order $k$. Since $L_{r/2}\le L_k$ for
these orders, each contribution on the event is bounded by
its clipped counterpart times $e^{aH_h-t}$. Summing gives
$c_b^{r/2}(1+t_b/u)^{r/2}\le C_r$ times the integral in (1).
The [terminal coefficient inequality](../overlap_adjoint_20261205/terminal_normalization_equivalence.md)
dominates every such coordinate coefficient by $2^r3^{r/2}T_b$.
In fact the pointwise majorant before integration is independent
of the grid origin. The estimate includes a supremum over origins
and bounded exterior tests.

## 2. Proof of (1)

For any set $S$ of faces in the pure measure,

$$
 \mathbb E_{\rm g}\exp\left(\frac14
                 \sum_{f\in S\ \mathrm{faces}} X_f\right)
              \le 2^{3|S|/4}.                                       \tag{3}
$$

Fix a time axis and retain first only members of $S$ containing
that axis. Denote the retained set by $S_i$ and the faces in a
single transition $j$ of that set by $S_{ij}$. Halve the Wilson
coefficient on these faces, leaving the entire convolution
square of the collar. With the common constant per face removed,
[the one-face comparison (1), (4)](../overlap_adjoint_20261205/original_plaquette_one_face_comparison.md)
gives $0\le T_j\le2^{3|S_{ij}|/2}T$ for the modified and
unmodified positive scalar transfers on the gauge-invariant space.
Use eigenvalue min–max and Schatten Hölder at exponent $N$,

$$
 \mathbb E_{\rm g}\exp\left(\frac12
                 \sum_{f\in S_i\ \mathrm{faces}} X_f\right)
 =\frac{\operatorname{Tr}(T_1\cdots T_N)}{\operatorname{Tr}T^N}
 \le\prod_{j\ \mathrm{transitions}}\frac{\|T_j\|_N}{\|T\|_N}
 \le 2^{3|S_i|/2}.
$$

The trace is nonnegative by the gauge integral. This argument
does not order a product of noncommuting positive operators.
Apply scalar Hölder to the four axes, each face appearing twice,
to obtain (3).

For $2a=1/8$, expand the product of
$1+(e^{2aX_f}-1)\mathbf1_{\{X_f\ge h\}}$ over all faces.
The nonconstant part is bounded by $e^{-2a h}e^{X_f/4}$.
Equation (3) therefore gives

$$
          \mathbb E_{\rm g}e^{2aH_h}
              \le(1+2^{3/4}e^{-2a h})^{6V}.                         \tag{4}
$$

For the change of density, apply [the fieldwise estimate
(2)](transported_resolvent_dec12.md) at $u$ and [the same-mass
lower bound (1)](overlap_full_pressure_dec12.md). With
$E=\sum_{f\ \mathrm{faces}} E_f$ we get

$$
 \frac{Z_{\rm g}}{Z_m}C(u)
   \le\exp\left(C V\varepsilon_\beta+
           C\varepsilon_\beta\sum_{f\ \mathrm{faces}}X_f\right).
$$

Here $(1+\log\beta)^2+Vu^4\le C V\varepsilon_\beta$.
For sufficiently large $\beta$ use concavity at power
$8C\varepsilon_\beta\le1$ in (3) on all faces. The log second
moment of this density in the pure law is at most
$C' V\varepsilon_\beta$. Cauchy–Schwarz with (4) proves (1),
in fact with $e^{-2a h}$ in its exponent. No thermal transfer
positivity for the interacting overlap is used.


## 3. A local consequence and physical moments

Take either the vacuum at any allowed mass or the terminal top
at mass zero normalized by its **own** partition. For the top,
translate the entire pattern of observables by an independent
uniform fine site relative to the fixed grid. In either law,

$$
 \boxed{\mathbb E\left[X_f\mathbf1_{\{X_f\ge h\}}\right]
       \le C_r(\varepsilon_\beta+e^{-2a h}).}                         \tag{5}
$$

Indeed the vacuum is translation invariant, using the spin
conjugation moving the thermal seam. In each case the expectation
on the left is at most $\mathbb E H_h/V$. Apply Jensen and (1)
with its stronger exponent, using $p(D_m)\le C(u)$ or the
pointwise bound $T_b\le C_r C(u)$ and
$\int T_b\,d\mu_\beta\ge2^{-r/2}Z_0$ from the
[terminal spectral estimate](../overlap_adjoint_20261205/terminal_spectral_probability.md).
The fixed log cost divided by $V$ is absorbed by
$\varepsilon_\beta$. The stated top conclusion concerns
translated statistics. No invariance under a translation of
the statistic alone at a pinned origin has been used.

In particular for every fixed $\rho>0$,

$$
 \mathbb P\{\|1-U_f\|_{\rm op}\ge\rho\}
       \le C_{r,\rho}(1+\log\beta)^2/\beta^2 .                        \tag{6}
$$

Use $h=\beta\rho^2/2$ and divide (5) by $h$. A fixed pattern
of finitely many loops with a uniformly bounded number of
plaquettes in their fillings has the same bound for a chord
above $\rho$ anywhere in the pattern. Indeed each boundary
product can be written using the filling faces transported,
inverted if needed and multiplied in order. The chord is at
most their sum, and a union bound suffices. More generally
one may multiply the one-face bound by the number of observed
faces, with no separation condition.

For any fixed list of distinct faces, at arbitrary possibly
moving separations, let $Y_i=\sqrt{2X_{f_i}}$. Let $G_i$ be
the jointly centered three-component real Gaussian vectors
whose independent color columns have covariance the restriction
of the periodic curl projection to this list, at the same $N$.
For fixed nonnegative real powers $\alpha_i$ of total degree
$q<4$, with the zeroth power defined to be one,

$$
 \boxed{\displaystyle
 \lim_{N\to\infty}
 \left|\mathbb E\prod_{i\ \mathrm{faces}}Y_i^{\alpha_i}
     -\mathbb E\prod_{i\ \mathrm{faces}}|G_i|^{\alpha_i}\right|=0.}   \tag{7}
$$

To check the tails choose $\max(1,q/2)<p<2$. Since $X_f\le2\beta$,
integration of $X_f^p=(p-1)X_f\int_0^{X_f}h^{p-2}dh$ gives

$$
 \mathbb E X_f^p
       \le C_{r,p}\left[1+(2\beta)^{p-1}\varepsilon_\beta\right]
       \le C'_{r,p}.
$$

The maximum over the finite list therefore has bounded
$2p$ moment in chord variables, as does the Gaussian maximum
by the covariance norm. Truncate all arguments at a common
level $R$, at cost $C R^{q-2p}$ for $R\ge1$. The truncated
function is uniformly approximable by bounded Lipschitz
functions by piecewise linear interpolation on the compact
cube and truncation of the inputs. Apply the original
[bounded-test comparison (2)](electric_thermal_law_dec12.md)
and send $R$ to infinity. This proves (7), uniformly over
the mass and positions in that comparison.

## 4. The bottom window

Let $K_{1/N}$ count singular values at most $1/N$ with every
complex multiplicity. For large $N$,

$$
       L_k\ge(K_{1/N}/2-k)_+\log(N/\beta),\qquad
                      \log(N/\beta)\ge c\beta .
$$

Take $h=2\beta+1$. From (1)–(2), for fixed $A$ sufficiently
large the event

$$
             K_{1/N}> 2k + A V(1+\log\beta)^2/\beta^2                 \tag{8}
$$

costs at most $e^{-c' V\varepsilon_\beta}$ in original units
for $u^kW_k$. For a fixed $k$ this holds also for $W_k$ by
absorbing $\beta^k$. Take $k=0$ for the vacuum or $k=r/2$
for all massless terminal coefficients with the top majorant,
using the same event for every origin. This applies to the
probability in the normalized top law as well. In particular
the massless count of quartets is bounded by
$C V(1+\log\beta)^2/\beta^2$ off a common exceptional event at
this cost.

For clarity we give the resulting extension of the
[localized quartet estimates (2)–(3)](../overlap_adjoint_20261205/translated_localized_quartets.md).
Use the identical measurable selection of positive chiral pairs
in $[1/(N\beta^\delta),1/N]$, $\delta>0$, on fields with
nonzero top weight. Retain the kernel factor. Let $K$ and
$\widehat K$ be the centered terminal kernels before and
after deleting their selected contributions, with
$x_b=2/(b+1)$ and $\|\cdot\|_1$ the trace norm. For unit
chiral generators $\psi_-,\psi_+$ take site $\ell^1$ norms
as in that estimate. Off (8) at $k=r/2$,

$$
 x_b\|K-\widehat K\|_1
 \le
 \begin{cases}
 C_r B_N\beta^{\delta-2}(1+\log\beta)^2
   &\text{if }\|\psi_-\|_1\|\psi_+\|_1\le B_N,\\
 C_r B_N\beta^{\delta-1}(1+\log\beta)
   &\text{if }\min(\|\psi_-\|_1,\|\psi_+\|_1)\le B_N .
 \end{cases}                                                         \tag{9}
$$

Indeed a pair costs at most $4 x_b N\beta^\delta$ times the
product of its two projected norms. Each projected norm is
at most $b^{-2}$ times the site norm by the unitary paths.
For the first case multiply by the count and use $V/b^4=32^4$.
For the second, partition by the localized chirality, use this
same row bound on that side and Cauchy–Schwarz with the sum
of squared opposite projected norms at most $r$. The kernel
image subtraction is a contraction. On the omitted event the
same two-sided squared norm bound gives $C_r\beta^\delta$
without localization. Thus for each fixed finite $p\ge1$ the
$L^p$ bound in either normalized massless law has just the
additional term $C_{r,p}\beta^\delta e^{-c'V\varepsilon_\beta/p}$.

When the corresponding bound in (9) tends to zero, the same
bound plus $e^{-c''V\varepsilon_\beta}$ controls the relative
top partition change and total variation of the normalized
gauge and degree law. To see this, the unchanged kernel
factor multiplies a product of $1+x_b^2 k_i^2$, with one
singular value $k_i$ per terminal quartet. The log of a
factor and its Bernoulli probability
$x_b^2 k_i^2/(1+x_b^2 k_i^2)$ are each $x_b$-Lipschitz.
Use the trace-norm comparison for the ordered lists and
common uniform draws for the occupations as in
[the degree coupling](../overlap_adjoint_20261205/translated_localized_quartets.md).
Thus the absolute log density change and the conditional
degree coupling error are bounded by $x_b\|K-\widehat K\|_1/4$.
The bad-event density multiplier $e^{C_r\beta^\delta}$ is
absorbed by (8). Integrating the absolute difference, then
normalizing, gives the claim. Fields of zero top weight are
assigned zero in both densities.

No spatial localization hypothesis for all low modes follows
from the count. The exceptional contribution is controlled in
vacuum units, while the relative good-event change still uses
the top partition. Neither a uniform terminal-to-vacuum ratio
nor an exponential local physical tail follows from (1).

[Finite checks](check_overlap_physical_tails_dec12.py) cover
the transfer product, both multiplicities, null sectors,
truncation and the localization factors.
