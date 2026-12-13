# Signed Wilson pressure slopes on the full cap without a logarithmic loss

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana
C14 and C18 at the B08 interface. Human operator Li Botao.
OpenAI Codex GPT-6 /root, derivation and finite diagnostics.
13 December 2026, Los Angeles.
Input main **36ce74a7a737778b05084f694b233a6ea264ac56**.

## 1. Uniform slope

Keep the [physical thermal integral, §§1,5](wilson_signed_pressure_dec12.md)
**893f67f7d8ca929e450324d9ac63a467876355fd**
with all spatial spin and gauge periods periodic,
antiperiodic spin in time, negative exponent and
division by $\operatorname{Pf}(C)$. Use every sufficiently
large integer side $N$, $V=N^4$, $\beta=4/g^2$ with
$\beta/\log N$ in a fixed compact positive interval.
Write $Z_1(m)$ for the partition, $Z_4(m)$ for four
antiperiodic signs, $P_m$ for the thermal fieldwise
vacuum and $Z_{\rm g}$ for the pure partition.
For $\tau=\log(1+m)$ put
$p(\tau)=\log Z_1(m)$ and $f(\tau)=\log P_m(1)$
with identity links in the latter. Write $q=\beta^{-1/3}$.

For every real $|m|\le1/2592$ we prove

$$
 \boxed{\begin{aligned}
 \frac{|p'(\tau)-f'(\tau)|}{V}
    &\le C q^2 ,\\
 \frac{|p'(\tau)-f'(\tau)|}{V}
    &\le C\left[\frac{1+\log\beta}{\beta}
                      +\frac{q^4}{|m|}\right]
 \quad &&\left(|m|\ge\frac{\log\beta}{\sqrt\beta}\right).
 \end{aligned}}                                                       \tag{1}
$$

The first bound will hold on a fixed slightly larger
cap as well. The second bound improves it on both outer
intervals. The full logarithmic curvature
$p''(\tau)$ is nonnegative by the thermal transfer and
$|f''(\tau)|\le CV$ by [the grid calculation (2)](../joint65_20261211/thermal_mass_response_dec12.md)
**8ce6b397e8c87036f9fdb1c252c96a0a04980f4c**.
Thus on every logarithmic mass interval $I$ on the cap,

$$
          0\le V^{-1}\int_I p''(\tau)\,d\tau
                            \le C(|I|+q^2).                           \tag{2}
$$

One may replace $q^2$ by the sum of the second costs
in (1) at the two endpoints when both qualify, even
when the interval crosses zero. There is no bound here
on the maximum of $p''/V$.

## 2. The negative side away from the center

Write $u=|m|\ge(\log\beta)/\sqrt\beta$ with $u\le1/1000$.
On a side divisible by eight fix $R=u/4096$ and
the [restricted kernel (1)](wilson_gaussian_restriction_dec12.md)
**81db7883b8dac9461a4493044bf8440fa6d6ae2f**.
Its multiplier $w_R$ is the product of $k_R/k$
over all faces, so $0\le w_R\le1$. Keep this same
multiplier for all real masses $x$ with $|x-m|\le u/4$.
For $m<0$, by [the orientation and seam bounds (1)–(2)](wilson_restricted_sign_dec12.md)
**14f86db51fda6831c02d9430ae7229d6d4124eb2**,
on its support $P_x>0$ and the gap is at least $u/4$,
since $R\le |x|/2048$. Denote the corresponding thermal
integral by $Z_1(x;k_R)$ and the original by $Z_1(x;k)$.
The log densities satisfy

$$
 \begin{aligned}
 \frac1V\left|\log\frac{Z_1(x;k_R)}{Z_1(x;k)}\right|
 &\le \frac C{Nu}e^{-cNu}
      + C\beta^{1536}e^{-c\beta R^2}+\frac C N .
 \end{aligned}                                                       \tag{3}
$$

Indeed pass to $Z_4(x;k_R)$ by the restricted spin
comparison, then to $Z_4(x;k)$ by the two-sided
**log** bound in (1) of the kernel comparison and
finally back by the original spin bound (1) of the
thermal integral. The middle error per site decreases
faster than every inverse power of $\beta$, since
$\beta R^2\ge (\log\beta)^2/4096^2$. No smallness
of the volume times this error is assumed. For $m>0$
use the original probability directly, with no
restriction, since $D_W(x)$ has real part at least
$x\ge3u/4$ and positive orientation.

We bound the fieldwise slope in the indicated positive
integrals. Use the event $\mathcal A$ of
[the projected residual (1), (5)](../joint65_20261211/joint_projected_residual_dec12.md)
**de8fad41c9713a4df50a3ffc14457a67f5e0e9d4**
with pure failure probability at most $e^{-B Vq^2}$
for fixed $B>0$. On this event intersected with
the indicated support,

$$
  \left|\partial_x\log P_x-\partial_x\log P_x(1)\right|
       \le C_B V[(1+\log\beta)/\beta+q^4/u].                         \tag{4}
$$

For $x>0$ this is [the two-sided trace (1)](../joint65_20261211/joint_two_sided_trace_dec12.md)
**be27dd1d34698ed9d6bf8ee6f4358e87922b3ace**
with spin test $\mathrm{chir}$ and zero height, times
one half. For $x<0$ the same computation works on
the specified support. Explicitly, for
$A=\mathrm{chir}\,D_W(x)$, $G=A^{-1}$ and the
transported free inverse $K$ at zero height, let
$L=AK-1$. Then
$G=K-K^*L+L^*GL$. The free grid is invertible.
The diagonal term is free and the traced first error
costs $C_B V/\beta$ by §2 there, valid at either sign.
For the part of $L^*GL$ on $|A|\le q$ use
$\|\mathbf1_{\{|A|\le q\}}L\|_{\rm HS}^2\le C_B Vq^4$
and $\|G\|\le4/u$ by the support gap. Each dyadic
band $v<|A|\le2v$ starting at $q$ costs at most
$C_B V(v/\beta)/v$. Summation proves (4).
This use of the inverse requires the gap only on
the restricted support.

To integrate (4), use
[the all-field estimate (2)](../joint65_20261211/transported_resolvent_dec12.md)
**29b4b06c515540e9473371e487e814a2859debd6**
at floor $\beta^{-1}$, with the extension to both
parities in
[the signed comparison §2](../joint65_20261211/wilson_signed_comparison_dec12.md)
**1b60d1049d5084f067b900aaf554094ca3f539dd**.
For the clipped product $C_x(\beta^{-1})$ using
one singular value per skew pair, on every field,

$$
 \left|\log C_x(\beta^{-1})-\log P_x(1)\right|
       \le C[(1+E)(1+\log\beta)^2+V\beta^{-4}] ,
 \qquad E=S_W/4 .
$$

The pure log moment of any fixed positive multiple
of the right side is $o(Vq^2)$ by concavity and
$\log\mathbb E_{\rm g}e^{\beta E/2}\le9V\log2$.
The log of the corresponding partition divided by
$Z_{\rm g}P_x(1)$ is also $o(Vq^2)$
by [the compact pressure (1)](wilson_compact_pressure_dec12.md)
**040aac2f82b0fb505e4b23cd6bafa513cf13ef2d**
and (3). Therefore Cauchy–Schwarz gives failure
probability at most $e^{-B Vq^2/3}$ under each
indicated positive law. The crude absolute derivative
bound $CV/u$ on its support controls the complement.
Differentiation under the finite integral is permitted
with the fixed multiplier. This proves (4) for the
difference of log derivatives of the indicated integral
and the free vacuum. The logarithmic derivative in
$\log(1+x)$ adds just the factor $1+x$.

For arbitrary $N$ use $n=8\lceil N/8\rceil$ and the
same masses and coupling. By [the surface bound (1)](../joint65_20261211/signed_surface_dec12.md)
**57d14e93a5474be5fd5cf7591344fdd4e6ce8c2f**
and the free grid comparison, both original log
densities change by at most $C/N$. Together with (3)
this compares their difference with the restricted
difference per site on side $n$ up to an error smaller
than $\beta^{-K}$ for every fixed $K$ eventually.
Use the real secants of $p$ on side $N$ of widths
$\beta^{-3}$ to the left and right. Both endpoints
belong to $|x-m|\le u/4$. The variation of the
restricted difference on side $n$ is bounded by the
integrated slope estimate times the secant width.
Division by this width and the free curvature bound
give the second line of (1) by convexity. This step
never takes a derivative of (3).

## 3. A smaller complex disk

Take $a=q/(1+\log\beta)$, which exceeds
$(\log\beta)/\sqrt\beta$ eventually. Write $f_a(z)$
for the degree-four Taylor polynomial of the free
**additive** log $\log P_x(1)$ at $x=a$. Define

$$
 F(z)=\frac{Z_1(z)}{Z_1(a)}
                     \exp[f_a(a)-f_a(z)].
$$

This entire function satisfies $F(a)=1$. We claim

$$
            \log |F(z)|\le C Vq^4\qquad (|z|\le32a).                \tag{5}
$$

We detail the changes to
[the quartic estimate (1), (4)–(8)](../joint65_20261211/wilson_quartic_dec12.md)
**db2ced49704d3ae138cdd3ca7130e460e9a13f06**,
whose original range uses $a\ge q$. Write
$G=D_W(a)^{-1}$ and let $K_h$ count all singular
values at most $h$ at this positive mass. On
$\mathcal A$, using the full $q^4$ term in the count,

$$
  K_{34a}+a^5\operatorname{Tr}|G|^5\le C_B V q^4 .
$$

Indeed $\|G\|\le1/a$ and the dyadic contribution with
lower endpoint $2^j a$ is at most
$C_B V 2^{-5j}[(2^{j+1}a)^4+q^4]$.
For $a\le x\le3a/2$ the two-sided trace bound on
$\mathcal A$ gives

$$
  \left|\log(P_x/P_a)-\log(P_x(1)/P_a(1))\right|
       \le C_B V[a(1+\log\beta)/\beta+q^4]\le C'_B V q^4 .
$$

For $|z|\le32a$, fill skew pairs below $a$ to
$a$ in $C D_W(z)$ as in the quartic estimate.
The resulting additive perturbation after removing
charge has norm $\le a$ and rank $\le K_{34a}$.
Thus the log of the clipped ratio $C_z(a)/P_a$
is bounded above by

$$
   \tfrac12\operatorname{ReTr}
        \left[Y-Y^2/2+Y^3/3-Y^4/4\right]+C_B Vq^4 ,
          \qquad Y=(z-a)G .
$$

Here the fifth-power remainder is bounded using
the filled matrix times $G$ minus identity, of norm
at most $34$, and its fifth singular moment. Removing
the filling in the four polynomial terms costs its
rank times a constant by telescoping. At
$(z-a)/a=0,1/8,2/8,3/8,4/8$ the unfilled log series
has absolute remainder at most $C_B Vq^4$ for both
the field and the free grid. Interpolating the real
polynomial coefficients at these five nodes proves,
on $\mathcal A$,

$$
     C_z(a)\le P_a\exp[\operatorname{Re} f_a(z)-f_a(a)+C_B Vq^4] .
$$

For the complement the argument of
[the physical zero estimate §2, (3)–(5)](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/989566ca87608fd94b544f00b5bc3540cbbcd8e9/n1/research/november_majorana_transfer_20261201/wilson_physical_zeros_dec13.md)
**a6127a132fae6b6387bef27eb4f6926b3a3332fa**
works at this smaller $a$. Specifically, the real
transported determinant at floor $a^2$ and the
third difference count for $h\in[a,1]$ give on
all fields

$$
 \begin{aligned}
 \sup_{a\le x\le3a/2}|\log P_x-\log P_x(1)|
     &\le C[(1+E)(1+\log\beta)^2+Va^8],\\
 K_h&\le C[Vh^4+(1+E)(1+\log\beta)^2].
 \end{aligned}
$$

Neither estimate uses a witness for a Ward polynomial
or the lower bound $\beta^{-1/5}$ on its search scale.
The same dyadic sum and interpolation give the
all-field upper bound $C[Va^4+(1+E)(1+\log\beta)^2]$
on $\log C_z(a)-\operatorname{Re} f_a(z)$.
By the pure exponential moment used in §2 its doubled
log cost after integration is $o(Vq^2)$. The normalization
$\log[Z_1(a)/(Z_{\rm g}P_a(1))]$ also costs $o(Vq^2)$.
The bad set thus contributes at most $e^{-B Vq^2/3}$
to the centered integral by Cauchy–Schwarz. This and
$|P_z|\le C_z(a)$ prove (5).

## 4. Averaging two adjacent secants

Jensen on radius $24a$ around $a$ gives at most
$C Vq^4$ zeros counting multiplicities within $12a$.
Remove the Blaschke factors for the zeros $z_j$ inside
a circle centered at $a$ of radius $r$ between $10a$
and $12a$ containing no boundary zero. The remaining
log modulus is harmonic, bounded above by $C Vq^4$
and nonnegative at $a$. Harnack applied to the
difference from the upper bound gives an absolute
bound $C' Vq^4$ on $|z-a|\le5a$. In the factors

$$
            \frac{r(z-z_j)}{r^2-\overline{(z_j-a)}(z-a)}
$$

the denominator has modulus between $r^2/2$ and
$3r^2/2$ there. For real $|x|\le 3a$ we also have
$|\log P_x(1)-f_a(x)|\le CV a^4$ by the free-grid
split in (8) of the quartic estimate. That split
requires $Na\to\infty$, with the free count $CV h^4$,
and the fifth moment at $a$, independently of $q$.
Consequently for $x=e^y-1$, $|x|\le3a$,

$$
 p(y)-f(y)-p(\log(1+a))+f(\log(1+a))
    =\sum_{j\ \mathrm{zeros}}\log\frac{|y-y_j|}{a}+O(Vq^4),
          \qquad y_j=\log(1+z_j).                                   \tag{6}
$$

Use the principal log. The quotient of the absolute
differences in additive and logarithmic mass is
bounded above and below by fixed positive constants
by the integral of the exponential along the segment.
The error in (6) is uniform. Real positivity excludes
a zero at a real argument here.

Take $d=q^2$. At $|e^\tau-1|\le a$ both intervals
$[\tau-2d,\tau]$, $[\tau,\tau+2d]$ lie in (6).
For a real function $H$ write

$$
 D_+H=\frac1{d^2}\int_0^d[H(\tau+d+v)-H(\tau+v)]\,dv,\qquad
 D_-H=\frac1{d^2}\int_0^d[H(\tau-v)-H(\tau-d-v)]\,dv .
$$

Then $D_-p\le p'(\tau)\le D_+p$ and
$|D_\pm f-f'(\tau)|\le 2CVd$.
Each logarithm in (6) contributes at most $C/d$
in absolute value to either difference. To see this
subtract the constant $\log(d/a)$ and scale $v$ by
$d$. Up to sign and reflection the remaining expression
times $d$ is

$$
 \int_1^2\log|s-b|\,ds-\int_0^1\log|s-b|\,ds,
                  \qquad b=\pm(y_j-\tau)/d .
$$

For $|b|\ge4$ subtract $\log|b|$ and use the bounds
$1/2\le |1-s/b|\le3/2$. Otherwise the positive part
is at most $\log 6$ and the negative part integrates
to at most $\int_{-1}^1-\log|s|\,ds=2$ by comparison
with $|s-\operatorname{Re} b|$. This estimate has
no dependence on the distance of the zero to the
real axis. The uniform error in (6) costs $CVq^4/d$
as well. It follows that

$$
         |p'(\tau)-f'(\tau)|\le C V(d+q^4/d)=2C Vq^2 .
$$

Outside the interval the second line of (1) already
gives the claimed bound. This completes (1)–(2).

[Finite checks](check_wilson_cap_slopes_dec13.py)
test the trace identity at both signs, the scale
parameters, the disk interpolation and averaged secants.
The bounds leave open an extensive pointwise curvature
at a specified signed Ward zero.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
