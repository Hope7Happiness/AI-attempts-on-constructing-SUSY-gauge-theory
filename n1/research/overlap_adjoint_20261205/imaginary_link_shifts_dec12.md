# Simultaneous imaginary link shifts without a massless inverse

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), overlap-adjoint-20261205, adjoint overlap C14, C15 and C18.
Li Botao, human operator. OpenAI Codex GPT-6, /root, derivation.
12 December 2026. Input main **86ea1af8b6b3bb87bd4ff701d84d06848e14303d**.
[Real pressures](../joint65_20261211/joint_pressure_integral_dec12.md)
**d60c961bd7e1dedecddad16c665f0a551599f147**.
[Directional transport](massless_terminal_transport_dec12.md)
**bfdc074abab528b60e4b8c2054aff93025262e40**.

## 1. Comparison with a single real mass

Use the [same original thermal family](massless_terminal_transport_dec12.md#1-one-direction-conditional-on-all-transverse-fine-links),
$V=N^4$, $N=32\cdot3^j$, $\beta/\log N$ in a compact positive
interval, $0\le m\le1$, positive exponent, $D_m=m+(1-m)D$
and $p_m=\operatorname{Pf}(CD_m)$ with
[November's half overlap](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L52-L64).
We need to damp the remaining straight windings in (7) of
the transport proof. We will move auxiliary real integration
coordinates into the complex plane. The gauge weight, including
its nonanalytic collar, is always evaluated on real links.

For an admitted field $U$ and arbitrary traceless anti-Hermitian
fundamental generators $X_e$ of operator norm at most one on the
positive fine links $e$, put
$U_e(z)=e^{zX_e}U_e$. Use the inverse on the backward hop.
Write $D_m(z)$ and $p_m(z)$ for the analytic evaluations on
this field. Take $u=\beta^{-1}$ and $|\tau|\le u$ real.
Let $C_m(z;u)$ be the product of the singular values of
$CD_m(z)$ once per skew pair, each floored at $u$. Then
for an absolute $A>0$, with
$m'=\sqrt{(m^2+A u^2)/(1+A u^2)}$,

$$
 \boxed{\displaystyle
 \sup_{X,|\tau|\le u}|p_m(i\tau)|
  \le \sup_{X,|\tau|\le u} C_m(i\tau;u)
  \le (1+A u^2)^{3V}p_{m'}(U).}                                     \tag{1}
$$

All constants below are for sufficiently large $N$.
No factor depending on the number of moved links is hidden
in $A$. The right side does not depend on the generators.

Indeed [uniform complex locality, §§1–2](marked_locality.md)
gives a fixed complex disc, since the adjoint generator
norm is at most two. It supplies an operator bound independent
of $V$ there. Skew symmetry extends by analyticity. The
polynomial in a real formal variable $a$,

$$
           \det(D_m(z)^*D_m(z)+a1),
$$

has the same value at $z=i\tau$ and $z=-i\tau$.
To see this, use the [reality identity in §2](measure_and_chiral.md#2-skewness-reality-and-one-global-orientation).
On real backgrounds
$\mathrm{spinJ}\,\overline{D_m}\,\mathrm{spinJ}^{-1}=D_m$.
Thus $\mathrm{spinJ}\,\overline{D_m(\bar z)}\,\mathrm{spinJ}^{-1}=D_m(z)$ throughout
the disc, and the two squared singular lists coincide.

For $D_\pm=D_m(\pm i\tau)$ and $D_m=D_m(0)$, Cauchy's
estimate on the same disc gives
$\|D_\pm-D_m\|\le C|\tau|$ and
$\|D_++D_--2D_m\|\le C\tau^2$. Hence in positive matrix
order

$$
 \frac{D_+^*D_++D_-^*D_-}{2}+u^2 1
       \le D_m^*D_m+A u^2 1=(1+A u^2)D_{m'}^*D_{m'} .               \tag{2}
$$

In fact the terms linear in the differences use their sum
and the two quadratic terms cost $C\tau^2$. The equality
uses $D_m^*D_m=m^2 1+(1-m^2)D^*D$. The logarithm of
the determinant is concave on positive definite matrices,
since on a real affine line of positive matrices $B$ its
second derivative is
$-\operatorname{Tr}[(B^{-1/2}B'B^{-1/2})^2]\le0$.
Consequently, using unitarity of $C$ and the equality of
the two determinants,

$$
 \begin{aligned}
 C_m(i\tau;u)^4
 &\le\det(D_+^*D_++u^2 1)\\
 &\le\det\left(\frac{D_+^*D_++D_-^*D_-}{2}+u^2 1\right)\\
 &\le (1+A u^2)^{12V} p_{m'}(U)^4 .
 \end{aligned}
$$

This proves (1), including at every real or complex singularity
of the unsmoothed matrix.

## 2. The integrated price

Write $s=\beta^{-221/220}$. Uniformly in $0\le m\le1$,

$$
 \boxed{\displaystyle
 \mathbb E_{\rm g}\left[\left(
   \frac{Z_{\rm g}}{Z_m}\sup_{X,|\tau|\le u} C_m(i\tau;u)
                  \right)^2\right]
                 \le e^{C V s}.}                                    \tag{3}
$$

For the free thermal singular value $q_m(p)$ at momentum
$p$ the same mass identity gives
$q_{m'}(p)^2\le q_m(p)^2+A u^2$. With
$p_{m,\rm f}$ the free Pfaffian at this mass,

$$
 0\le\log\frac{p_{m',\rm f}}{p_{m,\rm f}}
      \le 3A u^2\sum_{p\ \mathrm{thermal\ momenta}}q_m(p)^{-2}
      \le C V u^2
$$

by the [free grid estimate §2](../joint65_20261211/thermal_mass_response_dec12.md).
The [Lipschitz estimate (6)](../joint65_20261211/overlap_pressure_integral_dec12.md)
for the pressure coefficient $a(m)$ gives
$|a(m')-a(m)|\le C|m'-m|\le C u$. The [two real pressure estimates (1)–(2)](../joint65_20261211/joint_pressure_integral_dec12.md)
therefore give

$$
 \log(Z_{m'}/Z_m)\le C V(u^2+s),
 \qquad
 \mathbb E_{\rm g}\left[\left(\frac{Z_{\rm g}p_{m'}}{Z_{m'}}\right)^2\right]
 \le e^{C V s}.
$$

Combining with (1) and $u^2\le s$ gives (3). In particular
the integrated cost is $e^{o(V/\beta)}$, even when a different
imaginary shift is chosen at every link after the real field
is known.

## 3. Undivided sources on the same contours

For $2a$ prescribed rows of Euclidean norm at most $M$ on
the contour, write $I$ for their unnormalized Berezin
coefficient at $U(i\tau)$. By [skew pair reduction](../joint65_20261211/physical_1212/signed_radius.md)
the unit-row maximum is the product with the lowest $a$
pairs deleted. This is a complex skew-matrix statement,
independent of invertibility. Therefore

$$
          |I|\le (M^2/u)^a C_m(i\tau;u).                              \tag{4}
$$

For example, take the original physical [top word and contacts](fixed_resolution_saturation.md)
of fixed rank $r=12\cdot32^4$ with block width $b=N/32$.
Denote the analytic extension of the top word at mass zero
by $T_b(i\tau)$. The transpose on the continued $Q_b$ is the
algebraic transpose. Each adjoint transport on a real link
has norm one and each extra factor has norm at most $e^{2u}$.
The hierarchical path to a cell root is coordinatewise
monotone with at most $4(b-1)$ steps. Each of the $b^4$
entries in a block row has its original scalar factor
$b^{-2}$ before the physical dilation. By summing the
squared column-block bounds each physical mean row has
norm at most $b^{-1/2}e^{8bu}$. Contracted noise rows
keep $c_b=(1-b^{-1})/2$. The [finite contact expansion](terminal_normalization_equivalence.md)
and (4) give, for every contour and any fixed terminal origin,

$$
  |T_b(i\tau)|\le 2^r
       \max\left(1,\frac{e^{16bu}}{bu}\right)^{r/2}
                     C_0(i\tau;u).                                  \tag{5}
$$

The same estimate holds for every terminal coordinate
coefficient. Its extra logarithm is bounded by
$C_r(1+N/\beta)=o(Vs)$. Thus (3) holds with the clipped product
replaced by the modulus of any of these coefficients on the
same contours, in the **original vacuum units**. This does
not turn its extensive upper estimate into a uniform bound
on the top to vacuum ratio.

[Finite checks](check_imaginary_link_shifts_dec12.py)
verify the reflected determinant, the mass comparison,
singular examples and the source powers.

Signed by OpenAI Codex GPT-6, /root, under Li Botao.
