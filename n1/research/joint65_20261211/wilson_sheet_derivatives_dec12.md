# Joint mass derivatives and physical time differences of Wilson sheets

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), november-majorana-source-pressure-20261201, Wilson–Majorana.
C14 with C18 and current interfaces. Li Botao, human operator.
OpenAI Codex GPT-6, /root, derivation. 12 December 2026.
Input main **f05edd12652ce05f09b14cd6e60ed7b399e4714e**.
[Complex sheet bound](wilson_sheet_mass_disk_dec12.md)
**a46a7b483c31400c0ec1bf78fa1d860ad42baa18**,
[time moments](wilson_sheet_rosters_dec12.md)
**6e3952499c9c7de555dab31db2e1e9c9b807f720**,
[full pair](wilson_sheet_pair_dec12.md)
**a7da9e8990881faf99d4100a041da7cc3f6e57a2**.
The earlier [fixed mass derivatives](wilson_current_mass_response_dec12_second.md)
by ChatGPT GPT-6 Astra Pro use the complete scalar insertions
and volume factors for point profiles.

## 1. Estimates in the original units

Use the [mass family of the complex bound](wilson_sheet_mass_disk_dec12.md),
$V=N^4$, $\tau=\log(1+m)$, $m$ in the fixed interior range,
$4\le\beta=4/g^2\le B_0\log N$, $\beta\to\infty$.
Take $r$ from (2) of that proof at every center, or from
(3) at the admitted centers. Set

$$
                    R=\frac{r}{128(1+\log\beta)} .
$$

In particular on the uniform choice
$R\ge c_J\beta^{1/20}/[V(1+\log\beta)]$
for all sufficiently large $\beta$. Let $A_z$ be the
complete ordered $k$-sheet coefficient at mass
$e^{\tau+z}-1$ with the spatial profiles, current components
and time continuations of [the time estimate (1)](wilson_sheet_rosters_dec12.md).
Write $A=A_0$. Keep its least time distance $d$,
fixed orders $j_i$ of centered differences and total $j$.
For every fixed integer $\ell\ge0$, let $\partial^\ell$
denote either the $\ell$th logarithmic mass derivative
or the $\ell$th original additive mass derivative at the
real center, with the coupling fixed. For $k\ge2$ use
$1\le p<2(k-1)/(k-2)$, allowing all finite $p\ge1$
when $k=2$. We prove

$$
 \boxed{\displaystyle
 \frac1{N^k}\!
 \sum_{\substack{0\le t_1,\ldots,t_k<N\\\mathrm{center\ times}}}
   \sup_{m,f_i}
 \left| R^\ell(1+d)^j \partial^\ell
      \prod_{i=1}^{k}(\partial_{t_i}^c)^{j_i} A\right|^p
                   \longrightarrow 0.}                             \tag{1}
$$

On $d\ge\delta N$ for any fixed $\delta>0$ the convergence
holds in supremum with $N^j$. For a pair and $\ell\ge1$
we also have $\sup_{m,t_i,f_i} R^\ell|\partial^\ell A|\to0$
even at the contact. All suprema use the applicable centers.
The radius in (1) multiplies the derivative **after** it
is taken. Neither the profiles nor the center-selection
rule is differentiated.

## 2. Continuation with real-time information

We give the argument because applying Cauchy's estimate
directly to the complex polynomial bound would lose both
the powers of $\beta$ and those of $d$.

Suppose a scalar function $H$ is holomorphic on the closed
mass disk $|z|\le r/4$ with supremum at most $M\ge1$,
and has bound $b\le M$ on the real diameter. In either
half disk the harmonic measure of the circular edge,
written with $w=4z/r$, is

$$
               \omega(w)=\frac2\pi\left|
                 \arg\frac{1+w}{1-w}\right|.
$$

Indeed the fraction maps the upper half disk to the first
quadrant, the diameter to its real ray and the semicircle
to its imaginary ray. Use conjugation on the lower half.
The maximum principle for $\log |H|$ gives

$$
              |H(z)|\le b^{1-\omega(w)}M^{\omega(w)}.               \tag{2}
$$

For $b=0$ use the identity theorem. For positive $b$, the
bound at the two corner points follows in the upper-limit
comparison by continuity there and $|H|\le b$ at the
corners. Zeros in the interior only decrease the subharmonic
function. For $|w|\le1/2$ use
$|\arg((1+w)/(1-w))|\le 2|w|/(1-|w|^2)$ to get
$\omega(w)\le4|w|$. On $|z|\le R$ it follows that

$$
        0\le\omega(w)\le\theta=\frac1{8(1+\log\beta)} .
$$

Throughout this proof $M$ can be taken as $C\beta^C$ by
[complex sheet bound (7)](wilson_sheet_mass_disk_dec12.md),
including for any fixed number of finite differences.
Thus $M^\theta$ is bounded. The real estimates on the
diameter are uniform since the mass remains in a fixed
larger compact interval. We may always replace an upper
bound $b$ exceeding $M$ by $M$ before applying (2).

When $d$ is large let $d_i$ be the successive positive
center gaps in cyclic order, and put

$$
                 B_*=\prod_{i=1}^{k}
                         \sqrt{\frac{N}{d_{i-1}+d_i}}\ge1.
$$

Let $E_{i,h}$ translate center $i$ by $h$ with the
antiperiodic continuation and write
$\Delta_h^{\boldsymbol n}=\prod_i(E_{i,h}-1)^{n_i}$
for a tuple of nonnegative integers of total $n$.
Use $n\le j+1$, integer $h\ge1$, with $(j+1)h\le d/64$.
Allow the starting time tuple to differ from the stated
centers by at most $d/32$ in each coordinate. At real
mass we have

$$
        |\Delta_h^{\boldsymbol n} A_z|
            \le C_{J,k,j} B_* (h/d)^n .                              \tag{3}
$$

Indeed use the analytic time disks of [time moments
(8)–(9)](wilson_sheet_rosters_dec12.md) at this real mass.
Every evaluation of the mixed derivative in the integral
formula for the differences is within $3d/64$ of the
original centers. Radius $d/16$ is available in every
variable, and the difference integrals have volume $h^n$.
On $d\ge\delta N$ the entire prefactor in (3) can be
replaced by a positive $b_{N,\delta}\to0$, uniformly
under these shifts, by the same time disks.

For $|z|\le R$, (2) gives

$$
       |\Delta_h^{\boldsymbol n} A_z|
           \le C_{J,k,j} B_* (h/d)^{n(1-\theta)},                    \tag{4}
$$

with the prefactor again replaceable by a vanishing one
on $d\ge\delta N$, using $b_{N,\delta}^{1-\theta}$.
In particular, for $n=j+1$ the exponent is at least
$j+1/2$ for sufficiently large $\beta$. The time disks
used to reach (4) were only at real masses.

## 3. Recovering the full time powers

For $j>0$ take $d\ge128(j+1)$ and the largest dyadic
integer $H\le d/[64(j+1)]$. Use $\boldsymbol j=(j_1,\ldots,j_k)$.
For $h=1,2,\ldots,H$ running through powers of two set
$D_h=h^{-j}\Delta_h^{\boldsymbol j}$. The identity

$$
 D_{2h}-D_h=
 \left[\prod_{i=1}^k
       \left(1+\tfrac12(E_{i,h}-1)\right)^{j_i}-1\right]D_h
                                                                    \tag{5}
$$

holds on the lifted time grid. In the bracket telescope the
$j$ factors one at a time. Each term contains one extra
difference divided by two and at most $j-1$ translation
averages. At the starting tuple shifted back by $j_i$
in each variable, these translations stay within $d/32$
of the original centers since $j+jh\le2jh$. Thus (4)
at order $j+1$ yields

$$
 d^j |(D_{2h}-D_h)A_z|
 \le C B_* (h/d)^{1/2},\qquad h<H,\quad |z|\le R.
$$

At $H$ use $d/H<128(j+1)$ and (4) at order $j$.
Summing (5) down to $h=2$ costs a bounded geometric
series. At the indicated shifted tuple $D_2$ is exactly
the original product of centered differences. For $j=0$
use (4) directly. We obtain

$$
 \sup_{|z|\le R}(1+d)^j
 \left|\prod_{i=1}^k(\partial_{t_i}^c)^{j_i} A_z\right|
       \le C B_* .                                                   \tag{6}
$$

On $d\ge\delta N$ the right side can again be replaced
by a quantity tending to zero. The extra order in (5)
is essential here. Continuing only the order $j$ unit
difference would have cost $d^{j\theta}$.

Cauchy's formula in $z$ now pays $\ell! R^{-\ell}$.
For the original mass use $z=\log(1+u/(1+m))$ on
$|u|\le(1+m)R/2$, so $|z|\le R$ for large cutoffs.
This changes the bound by at most a fixed factor at
each order. For $d<128(j+1)$ apply the
[full complex contact estimate (7)](wilson_sheet_mass_disk_dec12.md)
directly. The contribution to (1) is bounded by
$C\beta^{p(k/2+1)}/N\to0$. For the other tuples apply
[the gap count in §5](wilson_sheet_rosters_dec12.md)
to (6). The region $d<\delta N$ there contributes at most
$C\delta^{1-p(k-2)/(2(k-1))}$ for $0<\delta<1/k$.
The remaining contribution tends to zero at each fixed
$\delta$. This proves (1) on letting $\delta$ decrease
to zero.

## 4. Stronger result for two sheets

For $k=2$ and every fixed $j,\ell$ with $\ell\ge1$,

$$
 \boxed{\displaystyle
 \sup_{m,f_1,f_2,t_1,t_2}
 R^\ell (1+d)^j
 \left|\partial^\ell\prod_{i=1}^2(\partial_{t_i}^c)^{j_i} A\right|
                 \longrightarrow0 .}                              \tag{7}
$$

Indeed on the entire real diameter, uniformly in the
centers and profiles, $|A_z-A_0|\le b_N\to0$.
Use [the full pair comparison (1)](wilson_sheet_pair_dec12.md)
twice. For the free term differentiate its thermal Wilson
inverse once. Its norm after differentiation is bounded by
$C_J/|(p-k,v)|^2$ in the momentum variables of §4 there.
The other factor is bounded, and the normalized sum is
uniformly bounded by [the thermal shells (2)](thermal_mass_response_dec12.md).
This is independent of every time phase. The change in
real mass is at most $C_J r\to0$ for either radius,
including (3) since $L\ge1$. Thus (2) applied to the
difference gives a bound tending to zero even for
$|z|\le R$. This suffices at bounded $d$.

For the remaining $d$, $B_*=1$. At $h=H$ in the proof
of (6) use the vanishing difference bound for $A_z-A_0$
instead. In (5) each term, after multiplication by $d^j$,
is bounded both by $C(h/d)^{1/2}$ and by
$C(d/h)^j\sup|A_z-A_0|$. For $h/d<\alpha$ the sum
is at most $C\sqrt\alpha$. For $h/d\ge\alpha$ it
vanishes uniformly for each fixed $\alpha>0$ since the
number of those dyadic scales is bounded in terms of
$\alpha$. Send $\alpha$ to zero and apply Cauchy's
formula to $A_z-A_0$. Every positive derivative is
unchanged by the subtraction. This proves (7), including
arbitrary time differences across the antiperiodic seam.

## 5. The two physical determinants

Use [the prescribed readouts and signs](wilson_ward_spectrum_dec12.md),
$3\mid N$, $t=N/3$, $\beta=4\log N$, $|m|\le1/2592$.
Each constant pair of profiles $N^{-3/2}$ gives exactly
the required spatial sum against the point by translation.
The factor $g^2$ restores the two original currents.
The electric part is included by the linear relation
$2T_0=\gamma_0\chi-S_0$. At every fixed order $\ell\ge0$
we therefore have, uniformly at the applicable centers,

$$
 \begin{aligned}
 &\frac{R^\ell}{g^2}\left(
  |\partial^\ell c_i|+N|\partial^\ell s_i|+
                         N|\partial^\ell \tau_i|\right)\longrightarrow0,\\
 &\boxed{\displaystyle
 \frac{R^\ell}{g^4}\left(
 N^2\left|\partial^\ell\frac{P}{Z_N^2}\right|
 + N\left|\partial^\ell\frac{\widehat\delta}{Z_N^2}\right|
                                  \right)\longrightarrow0 .}         \tag{8}
 \end{aligned}
$$

Indeed the first line uses the separated supremum of (1)
for spatially constant profiles. For the second line
differentiate $s_2\tau_1-s_1\tau_2$ and
$c_1\tau_2-c_2\tau_1$ by the ordinary product rule.
In each term the same radius splits as
$R^a R^{\ell-a}$ for the two independent integrations.
The derivatives act on the **normalized** expressions,
including every denominator derivative of
[the scalar insertion formula (10)](wilson_current_mass_response_dec12_second.md).

More strongly, by (6) the two quantities inside the
absolute values at order zero, with the displayed $N,g$
weights, vanish uniformly throughout the complex disk
$|z|\le R$. For an increment of modulus $\le qR$,
$0<q<1$, truncation of either weighted holomorphic
expression at order $l$ thus has remainder bounded by
$o(1)q^{l+1}/(1-q)$, by summing Cauchy's coefficient
bounds. This controls mass variation on the stated disks.
It supplies no sign of $P$, relative accuracy for a
cancellation, or lower bound on $|\widehat\delta|$.

[Finite checks](check_wilson_sheet_derivatives_dec12.py)
test the lifted differences, telescoping, chain rule
and differentiated determinant signs.

Signed by OpenAI Codex GPT-6, /root, under Li Botao.
