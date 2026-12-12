# Infrared estimates on the original adjoint overlap charge and its boundary flux

Li Botao (李博滔), operator. ChatGPT GPT-6, internal AI author
`/root/infrared`. Issue #305, overlap-adjoint-20261205, F02, F03, F10.
Input main `273f9dd0e56da557f47bb04152d118b982e38027`.
The question is which part of the **actual** odd insertion can propagate
through the empty time intervals on its two sides. Reflection positivity
and a mass gap of the interacting theory are both unavailable.

At zero bare mass only angles of the full overlap unitary inside
$|\theta|\le (\log b)^2/b$ need to be tested, up to errors smaller than
every inverse power of $b=R/a$. This holds unconditionally for vacuum
charge vectors in the signed one-gluino construction below, including the
norm of their differences, and for the normalized two-row readings with
arbitrary bounded gauge spectators. For higher words the error has a
precise lower-degree cofactor price. On the positive-mass section
$mb/(\log b)\to\infty$ one gets vanishing for every fixed source degree,
with polynomially growing external row and scalar bounds. These assertions
concern the original integrated Euclidean forms and the specified signed
norms. No positivity or massless vacuum annihilation is presumed.

## 1. Current, smearing and empty intervals

Use the zero-background untwisted thermal torus, a single adjoint Majorana
field, all links, all twelve spin-color coordinates per site, and the
[complete positive-exponent law](../../../overlap_adjoint_20261205/measure_and_chiral.md)
at $0\le m\le1$. In particular
$D=(1+\mathrm{chir}\,\mathrm{polarity}(H))/2$ and
$D_m=m+(1-m)D$. This is the November
[WilsonFrame.overlap, lines 52–64](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L52-L64)
with $H^2\ge1/2$ on the whole original collar. Its Hermitian sign
squares to one and the chirality is a unitary involution. We need the
product on the full space, including exceptional eigenspaces. Use
$g^2=4/\beta$, $\beta>0$, and the [four-leaf current (1)](../../../overlap_adjoint_20261205/ward20_current_and_defect.md)
with time coordinate four and the physical engineering factor
$a^{-7/2}/g$. The smearing of component $\alpha$ is the row $q$ in

$$
 q\lambda=\frac{1}{g\sqrt a}
 \sum_{x,t} b^{-1} h(t/b)\chi_1(x/b) S_{4,\alpha}(x,t),
 \qquad
 S_{\mu}=\sum_{j,\rho<\sigma}
 \gamma^{\rho\sigma}\gamma_\mu F_{\rho\sigma}^j\lambda^j.       \tag{1}
$$

Use $b\ge8$, smooth $h$ supported in $(1,2)$ of unit integral, smooth
$\chi_1$ equal to one on the unit ball and zero outside radius two.
The estimates allow arbitrary smooth profiles with these supports,
including complex differences. Take the time period even and at least
$12b$, spatial periods at least $8b$. The reflected source uses
[the actual Majorana reflection (8)–(17)](../../../overlap_adjoint_20261205/sources20_temporal_forms.md)
through $t=1/2$, including antiperiodic continuation. Gauge factors in
(1) contain the complete electric and magnetic clovers.

For $U_p=u_0+i\mathbf u\cdot\boldsymbol\sigma$ each clover term
$(U_p-U_p^{-1})/8$ has coefficient vector $-\mathbf u/2$ in the
specified generators. Its norm is at most $1/2$. The four leaves give
at most two. Each of six planes has a unit-norm spin row, so the
complete site row has norm at most twelve. At most $2b(5b)^3$ sites
are used. In the counting norm this proves

$$
 \sup_U\|q(U)\|_2\le
 \frac{12\sqrt{250}}{g\sqrt a}\,b\,\|h\|_\infty\|\chi_1\|_\infty .         \tag{2}
$$

For all following bounds use the actual torus graph distance $d\ge1$
between the fermion coordinates of the distinguished row and those of
the other rows. For (1) one can take $d=\lfloor b/2\rfloor$ against the
entire reflected half and also against a positive-time word displaced
by $\lceil3b\rceil$ whose support does not wrap past the reflected
buffer. The gauge coefficient dependence is unrestricted.

## 2. A finite polynomial expansion with exponential error in distance times angle

Write $V=1-2D=-\mathrm{chir}\,\mathrm{polarity}(H)$, a unitary, and
$\rho=(1-m)/(1+m)$. Then $D_m=(1+m)(1-\rho V)/2$. The following
constants apply equally to singular histories. For separated coordinate
sets $X,Y$, use $W$ equal to multiplication by
$\exp(\mathrm{dist}(\cdot,Y)/4096)$. Every one of the eight hopping
terms in $H$ changes under this conjugation in norm by at most
$e^{1/4096}-1\le 1/4095$. The seam signs are unitary. Thus
$\|WHW^{-1}-H\|<1/128$. Using the
[actual kernel bounds and series](../../../overlap_adjoint_20261205/marked_locality.md), §§1–2,
$\|H\|\le13$ and $\|1-H^2/256\|\le511/512$ give

$$
 \begin{aligned}
 \|WHW^{-1}\|&<16,\\
 \|1-WH^2W^{-1}/256\|
 &\le511/512+(26/128+1/16384)/256<1023/1024,\\
 \|WVW^{-1}\|
 &\le(16/16)\sum_{j\ge0}(1023/1024)^j=1024 .
 \end{aligned}
$$

In the last step conjugate the absolutely convergent binomial series,
whose coefficients are $\binom{2j}j/4^j\le1$. With
$n=\lfloor d/65536\rfloor$, the block from $Y$ to $X$ for every
$1\le j\le n$ obeys

$$
 \|1_X V^j1_Y\|\le e^{-d/4096}1024^j\le e^{-d/8192},               \tag{3}
$$

since $\log1024<8$. The constant block has zero cross term.

Take $0<s\le1$, $K=\lceil4\pi/s\rceil$,
$L=\lfloor(n+1)/(K-1)\rfloor$. Define scalar polynomials by

$$
 r(z)=\left(\frac{1+z+\cdots+z^{K-1}}{K}\right)^L
 =\sum_{j=0}^{n+1}p_j z^j,
 \qquad
 P(z)=\frac2{1+m}\sum_{j=0}^{n+1}p_j\sum_{k=0}^{j-1}z^k.
$$

The $p_j$ are nonnegative and sum to one. Empty sums vanish and the
zeroth power is one. Since $(1-z)\sum_{k=0}^{j-1}z^k=1-z^j$,
$D_m P(\rho V)=1-r(\rho V)$. Every coefficient of $P$ is at most two.
For $|\theta|>s$ in $[-\pi,\pi]$,

$$
 |1-\rho e^{i\theta}|^2
 =(1-\rho)^2\cos^2(\theta/2)+(1+\rho)^2\sin^2(\theta/2)
 \ge s^2/\pi^2 .
$$

Hence $|r(\rho e^{i\theta})|\le(2\pi/(Ks))^L\le2^{-L}$. Also
$|D_m(e^{i\theta})|^2=m^2\cos^2(\theta/2)+\sin^2(\theta/2)$ in this
functional calculus. Let $E_s$ denote the spectral projection of $V$
on $|\theta|\le s$. Put

$$
 \begin{aligned}
 B&=E_s r(\rho V),\\
 G&=P(\rho V)+(1-E_s)r(\rho V)D_m^{-1},\\
 D_mG&=GD_m=1-B,\qquad \|B\|\le1,\\
 \|1_XG1_Y\|&\le 2n e^{-d/8192}+\frac\pi{s}\,2^{-L}
 =:\epsilon(d,s).                                               \tag{4}
 \end{aligned}
$$

The inverse in the second line is applied **only** on $1-E_s$.
The bound follows by (3) for the polynomial and the spectral supremum
for the second term. Every exact zero direction at $m=0$ has $B=1$.
No field is projected out of the measure. For $d=\lfloor b/2\rfloor$
and $s=(\log b)^2/b$ the error times $b^p$ tends to zero for every
fixed $p$, since $L\ge ds/(65536\cdot4\pi)-1$.

A separate version for $m>0$ takes $B=0$, $G=D_m^{-1}$.
The first $n+1$ geometric terms give (3), and the remaining series has
norm at most $2\rho^{n+1}/[(1+m)(1-\rho)]$. Thus replace (4) by

$$
 \epsilon_m(d)=2n e^{-d/8192}+m^{-1}e^{-2m(n+1)}.                 \tag{5}
$$

For $m<1$, $\log\rho=-2\int_0^m(1-u^2)^{-1}du\le-2m$.
At $m=1$ the actual cross block is zero.

## 3. Exact reduction of separated readings, including saturated sectors

For any ordered rows $f_1,\ldots,f_k$ let $I_U$ be the undivided
Berezin functional at the original $D_m$. Superscript $\widehat j$
means omit that factor in its original order. Then

$$
 \begin{aligned}
 I_U[(q\lambda)\prod_j(f_j\lambda)]-
 I_U[(qB\lambda)\prod_j(f_j\lambda)]
 =-\sum_{j=1}^k(-1)^{j-1}qG C^{-1}f_j^T
 I_U[\prod_{i\ne j}^{\widehat j}(f_i\lambda)] .                 \tag{6}
 \end{aligned}
$$

Indeed the row difference is $qG C^{-1}CD_m$. The left derivative
of the positive exponential is $(CD_m\lambda)_i$ times itself.
Integrating the derivative of the exponential times the word gives
zero, with signs $(-1)^{j-1}$ on its row derivatives. This argument
never divides by a vanishing Pfaffian. It holds at coincidences with
the full contacts. Distance is needed only for the estimate.

Multiply by any bounded gauge spectator $u$, integrate with the actual
Haar and plaquette density, and divide by the unsquared vacuum $Z_m$.
For each $j$ the absolute error contribution is bounded by

$$
 \epsilon(d,s)\sup_U\|q\|_2\sup_U\|f_j\|_2
 \frac{1}{Z_m}\int\prod_e dU_e\prod_p W_\beta(U_p)
   |u(U) I_U[\prod_{i\ne j}(f_i\lambda)]|.                         \tag{7}
$$

$C^{-1}$ is site diagonal and unitary. For $k=1$ the last factor is
at most $\|u\|_\infty$ even at mass zero. This proves the vacuum
two-row assertion including arbitrary clover spectators. For $k$ odd
and $m>0$ the [full Gram estimate](../../../overlap_adjoint_20261205/pfaffian_gram_bound.md)
bounds the fraction by
$\|u\|_\infty m^{-(k-1)/2}\prod_{i\ne j}\sup_U\|f_i\|_2$.
Use (5) to discard the entire separated reading on the stated positive
mass section, for each fixed degree and polynomial budgets in $b$,
including $1/(g\sqrt a)$. For $k$ even parity gives zero. No clustering
of the gauge field is needed. At $m=0$, a uniform estimate of (7)
for unrestricted higher degrees is open. The distinction matters already
when the omitted word leaves four rows saturating an index-four sector.

## 4. Vacuum vectors in the actual signed two-row form

There is a norm statement stronger than a cancellation between positive
and negative reflected readings. We use an explicit auxiliary completion
for the linear sector. At each cutoff let $\mu_m$ be the original
gauge marginal with the Pfaffian divided by $Z_m$.
For $m=0$ every singular history has nullity at least four. In fact
each chiral kernel dimension is even, by the antiunitary in
[spectral_mass.md, §1](../../../overlap_adjoint_20261205/spectral_mass.md)
which commutes with chirality. Their difference is divisible by four
by the [untwisted index theorem](../../../overlap_adjoint_20261205/nonabelian_center_index.md)
at zero center flux. Their sum differs from the difference by twice
an even number. Hence both the vacuum and every two-row coefficient
vanish on these singular fields. We can use $\mu_m$ for this entire
sector **without** an omitted singular contribution. The same statement
would fail for arbitrary words.

At zero mass the product in
[spectral_mass.md, §2](../../../overlap_adjoint_20261205/spectral_mass.md)
also gives, on nonsingular histories,

$$
 \begin{aligned}
 \frac{[t^2]\operatorname{Pf}(CD_t)}{\operatorname{Pf}(CD)}
 &=\sum_{\operatorname{Im}z>0}
   \frac{\operatorname{mult}(z)}2\,\frac{1-|z|^2}{|z|^2},\\
 \int\|D^{-1}\|^2d\mu_0
 &\le 1+\frac{[t^2]Z_t}{Z_0}.                                  \tag{8}
 \end{aligned}
$$

Here $z$ denotes an eigenvalue of $D$. The largest $|z|^{-2}-1$
is bounded by the sum because each multiplicity is even. A real
nonzero eigenvalue is one. The missing singular histories in that
sum only add a nonnegative coefficient to $[t^2]Z_t$. This proves
square integrability at every cutoff using an actual mass derivative.
It does not bound the ratio uniformly.

Write $F(U)=f(U)^T$ for the column of a linear source, supported in
$1\le t\le N_0/2$ by the projection $P_+$. Start with bounded columns
in the space $L^2(d\mu_m;P_+\mathbb C^{12|\Lambda|})$. Its gauge
coefficients can depend on the entire history. All genuinely supported
positive-time sources are included. For $J=C\gamma_4 r_\theta$, the
signed permutation and spin matrix in the reflection above, define

$$
 \begin{aligned}
 T(U)&=-P_+J D_m(U)^{-1} C^{-1}P_+,\\
 (AF)(U^\theta)&=T(U)F(U),\\
 (A_sF)(U^\theta)&=-P_+J B(U)D_m(U)^{-1}C^{-1}P_+F(U).              \tag{9}
 \end{aligned}
$$

Inverses in (9) are used only almost everywhere under $\mu_m$.
By the actual ordered contraction,
$\langle\Theta(f\lambda)(q\lambda)\rangle_m=
 \langle F,A q^T\rangle$.
For clarity, (16) of the reflection reference gives
$CD_m(U^\theta)=-J\overline{CD_m(U)}J$. Inverting gives
$T(U^\theta)=P_+\overline{(CD_m(U))^{-1}}J P_+=T(U)^\dagger$,
using skewness. Reflection preserves $\mu_m$. Thus $A$ with its maximal
multiplication-and-reflection domain is selfadjoint. Indeed testing its
adjoint against bounded columns on the invariant sets
$\max(\|T(U)\|,\|T(U^\theta)\|)\le j$ gives this same formula, then
letting $j$ increase gives precisely the maximal domain. Also $A^2$
is multiplication by $T(U)^\dagger T(U)$. Bounded columns are in its
square root domain by (8) or $\|D_m^{-1}\|\le m^{-1}$.

The completion after removing null vectors in the norm
$\||A|^{1/2}F\|_2$ retains the exact sign through
$\operatorname{sgn}A$ on the closure of the range. It can include a
vacuum with the original unit norm, orthogonal to linear vectors by
parity. We call the class of $q^T$ its vacuum charge vector. The
gauge-invariant sources form a sector by covariance of (9). This is
a signed realization of all two-row forms, with **no** replacement of
the physical reflection by a positive inner product. Alternatively one
can restrict the test dictionary to any finite-dimensional subspace of
bounded, strictly positive-time gauge and fermion columns containing the
charge in question. Compress both $A$ and $A_s$ by its orthogonal
projection before the following argument, taking the absolute value
**after** compression. Estimates are independent of the dimension and
choice of such dictionary. No equality between different absolute-value
completions is needed.

Take any linear combination $F$ of the columns of (1), including
differences of profiles, components or radii, at distance at least $d$
from the opposite half. Equations (4) and (9) give

$$
 \|(A-A_s)F\|_2\le\epsilon(d,s)\|F\|_2 .
$$

Here $P_+J$ selects the opposite half, and compression on the output
is contractive. No spectral gap or global operator bound on $A$ was
used. At any threshold $\tau>0$ we have the two-sided norm estimate

$$
 \boxed{\left|\||A|^{1/2}F\|_2 -
 \|\mathbf1_{|A|\ge\tau}|A|^{-1/2} A_s F\|_2\right|
 \le\left(\sqrt\tau+\frac{\epsilon(d,s)}{\sqrt\tau}\right)
 \|F\|_2 .}                                                     \tag{10}
$$

Indeed the component of $|A|^{1/2}F$ below $\tau$ has norm at most
$\sqrt\tau\|F\|_2$. Above it, inserting $\operatorname{sgn}A$
preserves the norm and gives
$\mathbf1_{|A|\ge\tau}|A|^{-1/2}AF$. The reverse triangle inequality
now gives (10). It would generally be incorrect simply to take
$|A_s|$ in place of $|A|$.

With $\tau=\epsilon(d,s)$ and the logarithmic window in §2 the error
in (10) vanishes faster than every power for polynomial row budgets.
This gives an equivalent soft-leg test for vanishing in signed norm,
for Cauchy differences at comparable radii and for changes of time
and spatial profiles at those radii. It uses the **full** metric
on the right. For radii of arbitrary ratio the individual vector
errors add, using $\operatorname{sgn}A\,|A|^{1/2}F$ and the corresponding
soft vector with its own threshold for each radius, on the same
space. These are within-box comparisons. An identification of vectors
on distinct boxes requires a separate limit construction.

A simpler sufficient test without the inverse metric is

$$
 \||A|^{1/2}F\|_2^2
 \le \epsilon(d,s)\|F\|_2^2+\|F\|_2\|A_sF\|_2,                \tag{11}
$$

by Cauchy–Schwarz and $\||A|F\|_2=\|AF\|_2$. With (5) the second
term is absent and $\epsilon$ is replaced by $\epsilon_m$. Thus every
fixed component and its reflected partner vanishes in these norms on
the positive-mass section described above, uniformly over boxes and
over profiles of bounded sup norm with the given supports. The statement
for the opposite half follows by reflecting the cut, or interchanging
the sets in (3). The same estimates prevent negative reflected
directions from disguising a growing vector on this section.

## 5. Time shifts, spatial boundary and the signed Ward remainder

Let $\partial^c_\mu$ denote the dimensionless central difference,
with the prescribed thermal continuation. Apply (1) also to $S_i$,
$i=1,2,3$. Summation by parts on the torus gives the exact insertion

$$
 \begin{aligned}
 &\frac1{ag\sqrt a}\sum_{x,t}\frac{h(t/b)}b\chi_1(x/b)
                \sum_{\mu=1}^4\partial^c_\mu S_{\mu,\alpha}(x,t)\\
 &=-\frac1{ag\sqrt a}\sum_{x,t}\frac1b
 \left[
  (\partial^c_4 h(t/b))\chi_1(x/b) S_{4,\alpha}(x,t)
  +\sum_{i=1}^3 h(t/b)(\partial^c_i\chi_1(x/b))S_{i,\alpha}(x,t)
 \right].                                                       \tag{12}
 \end{aligned}
$$

The ghost test is continued antiperiodically. All nonzero differences
are away from the seam in the chosen representatives. The left side
is the actual divergence insertion, so no assumption of conservation
is made. The flux term lies in the shell $b-1\le|x|\le2b+1$ for a
radial plateau as specified. The mean value formula bounds each
profile difference by $\|h'\|_\infty/b$ or
$\|\partial_i\chi_1\|_\infty/b$. The extended support fits
$3b(6b)^3$ sites. Consequently the sum of the four row norms on the
right is bounded by

$$
 \frac{12\sqrt{648}}{ag\sqrt a}
 \left(\|h'\|_\infty\|\chi_1\|_\infty+
 \|h\|_\infty\sum_i\|\partial_i\chi_1\|_\infty\right).          \tag{13}
$$

For the difference of the original row and a time translate by
$|j|\le b/4$, replace the parenthesis by
$|j|\|h'\|_\infty\|\chi_1\|_\infty$ and omit $1/a$, using
$|h((t-j)/b)-h(t/b)|\le |j|\|h'\|_\infty/b$.
All rows still have the half-interval buffer $\lfloor b/2\rfloor$.
Equations (6)–(11) therefore apply separately to time change, boundary
flux and the **entire** divergence. In particular all three vanish on
the positive-mass section for polynomial prefactors, and their errors
outside the angular window vanish at zero mass in the vacuum signed
norm and separated two-row readings. This does not erase any term in
the untwisted Ward identity.

There is also a time-independence implication at precisely zero mass.
Fix $a>0$ and any sequence of boxes and radii as above. If the vacuum
vectors (1), with arbitrary smooth time and spatial tests in a fixed
slightly larger compact support inside the buffer, are pointwise bounded
in the chosen norms, all fixed time differences and all four terms in
(12) tend to zero in those norms at least as fast as $1/b$. To see
this take smooth **joint** profiles on that compact set, with seminorms
the suprema through order $l$, and require pointwise boundedness on
that class. Each row map is continuous by finite sampling and (8).
The closed sets where all norms are at most $j$ cover the complete
test space. Baire's theorem gives an interior point of one such set.
Subtracting its center and rescaling gives a common estimate by
$C\max_{|\alpha|\le l}\|\partial^\alpha f\|_\infty$ for some $C,l$.
Every translated difference or central difference of the profile has
this seminorm at most $\max(1,|j|) /b$ times the next seminorm of $f$.
For flux include the fixed $1/a$. The boundedness premise applies to
all current directions used. By (10) it suffices to verify it on the
soft test vectors, uniformly along that sequence.

The remaining estimates are the massless soft response in (10), the
higher cofactor prices in (7), and the positive graded reconstruction
with the renormalized current. Neither the angular window of $V$ nor
the threshold for $|A|$ is a physical energy projection. The result
does not show that an interacting massless supersymmetric vacuum exists.

## Reproduction

From this directory run `python3 -I -B check_infrared.py`.
The checks concern finite polynomial, orientation, filtration, norm
and summation identities. They do not sample the Haar integral or
prove uniform limits.
