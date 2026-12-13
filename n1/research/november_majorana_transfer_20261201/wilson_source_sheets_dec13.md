# The complete Wilson exterior on sheets and lower-dimensional source sets

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana
C14 and C18 at the D01 and E07 interfaces. Human operator Li Botao.
OpenAI Codex GPT-6 /root, proof and exact diagnostics.
13 December 2026, Los Angeles. Input main
**09a22d2ea31b56907b659506461cf7ced2b321fd**.

## 1. Statement

Keep the original signed comparison and fixed scaled
spectators $S$ of [scaled spectators §§1–2](wilson_scaled_spectators_dec13.md)
**9e9a85cdeffc86036a063e461849d0be59a195cf**. Thus $V=N^4$,
$\beta=4/g^2$ with $\beta/\log N$ in a compact positive
interval, $-cg^2<m\le1/2592$ with $0<c<c'<2G_0+4I_W$
fixed. Keep the periodic links and spatial spin,
antiperiodic time spin, negative Wilson–Majorana
exponent, original $12V$ tags, gauge weight $d\mu_\beta$,
charge division by $\operatorname{Pf}(C)$ and original
signed partition $Z_m$. The full undivided polynomial
is $Z$ and the comparison $\mathcal F_T$ includes its
actual vacuum $P_m$. Use the Hilbert coefficient norm
$\|\cdot\|_1$ at squared radius one. Spectator
placements are arbitrary and fixed independently
of the field.

For a deterministic real diagonal envelope $W$ let
$u(x)$ be the sum of squared weights on site $x$.
For $z$ in the periodic lattice put

$$
       D(z)=\sum_{x\ {\rm sites}}u(x)u(x+z).
$$

With $\operatorname{dist}$ periodic graph distance,
assume for some fixed $0\le d<4$ and $M\ge0$ that

$$
      \sum_{\substack{z\ {\rm displacements}\\
                     \operatorname{dist}(z,y)\le R}} D(z)
                        \le M R^d\qquad (y\ {\rm arbitrary},\ R\ge1).
                                                                         \tag{1}
$$

Let $q=(\log\beta)/\sqrt\beta$. Use

$$
       b_d=
       \begin{cases}
       q &0\le d<2,\\
       q\sqrt{1+\log(1/q)} &d=2,\\
       q^{(4-d)/2} &2<d<4 .
       \end{cases}
$$

Uniformly for every measurable complex rectangular
substitution $TT^\dagger\le W^2$ and all large $N$,

$$
 \boxed{\begin{aligned}
  Z_m^{-1}\int |S|\|Z(T\eta;U)-{\cal F}_T\|_1\,d\mu_\beta
        &\le C_d e^{C_d M}(\sqrt M b_d+Ve^{-\kappa/g^4}),\\
  Z_m^{-1}\int |S|\|Z(T\eta;U)\|_1\,d\mu_\beta
        &\le C_d e^{C_d M}(1+Ve^{-\kappa/g^4}).
 \end{aligned}}                                                       \tag{2}
$$

Indeed for a fixed number of parallel spatial sheets
at arbitrary times, $D$ is supported on that fixed
set of time differences, and
$D(z)\le D(0)\le12\sum_{i\ {\rm coordinates}}w_i^4$.
Thus $d=3$ applies with $M$ a constant times this
fourth-power sum. Arbitrary bounded fourth-power
sums give convergence at rate $\sqrt q$, even for
weights $N^{-3/4}$ across a full spatial slice. More
generally, if the support of $u$ meets every ball of
radius $R\ge1$ in at most $C R^d$ sites, (1) holds
with $M=C\sum_{x\ {\rm sites}}u(x)^2$. For each
ordered pair contributing in the ball use twice
its product bounded by the sum of the two squares,
then the local count at each end.

## 2. A heat estimate on displacements

Use the kinetic operator
$B=\operatorname{Re}D_W(0)+g^2$ of
[fourth-power sources §2](wilson_fourth_sources_dec13.md)
**070e77da99cfc1004e06080a046130ac43c7dfac**
with the actual spin seam. For $0<v\le16$ put

$$
        k_d(v)=
        \begin{cases}
           1&d<2,\\
           1+\log(1+1/v)&d=2,\\
           v^{1-d/2}&d>2 .
        \end{cases}
$$

For any spinor $\psi$ and site $y$,

$$
 \boxed{\displaystyle
       \sum_{x\ {\rm sites}}D(x-y)|\psi(x)|^2
              \le C_d M k_d(v)\langle\psi,(B+v)\psi\rangle .}        \tag{3}
$$

Here $|\cdot|$ is the fiber Euclidean norm.
For the proof let $p_s(z)$ be the scalar periodic
continuous-time walk at time $s$ with rate $1/2$
to each neighbor starting at zero. The expansion in
[thermal disks (3)](wilson_typical_disks_dec13.md)
**a12a594219b1012da0853143f69559edc1854712**
gives $\|(e^{-sB})(x,x')\|\le e^{-g^2s}p_s(x-x')$
in operator norm and $\sup p_s\le C[(1+s)^{-2}+V^{-1}]$
by the same Fourier sum. Also, with
$r=\operatorname{dist}(z,0)$,

$$
       p_s(z)\le C[(1+s)^{-2}+V^{-1}] e^{-c r/\sqrt{1+s}} .          \tag{4}
$$

Indeed in the convolution at time $s/2$ one of the
two displacements has distance at least $r/2$.
Use the supremum for the other factor. The lifted
walk must have one coordinate of modulus at least
$r/8$. Its exponential moment at either sign of
$\theta=(1+s)^{-1/2}$ is
$\exp[(s/2)(\cosh\theta-1)]\le C$ from the two
Poisson jump counts. Markov gives (4).

For $s\le N^2$, split at radius $\sqrt{1+s}$ and
then its doublings. Equations (1),(4) give uniformly
in $x,y$

$$
     \sum_{x'\ {\rm sites}} p_s(x-x')D(x'-y)
                             \le C_d M(1+s)^{d/2-2}.
$$

Beyond $N^2$ use $D\le M$ and $e^{-g^2s}$.
Their integrated cost is at most $M e^{-g^2N^2}/g^2$.
Through $N^2$ integrate the last bound with
$e^{-v s}$, splitting at $1/v$ and then its doublings.
The total is at most $C_d M k_d(v)$. This bounds the
operator norm of
$\sqrt{D(\cdot-y)}(B+v)^{-1}\sqrt{D(\cdot-y)}$.
Indeed in its quadratic form majorized by the scalar
kernel use
$2\sqrt{D_iD_j}a_i a_j\le D_j a_i^2+D_i a_j^2$,
with $D_i$ the respective translated weights and
$a_i$ the absolute fiber norms. Factoring the
operator as a product with its adjoint gives (3).

We also need

$$
                 \|B^{-1}(x,x')\|\le C(1+r)^{-2},
                    \qquad r=\operatorname{dist}(x,x').
                                                                         \tag{5}
$$

Integrate (4) with the same $e^{-g^2s}$. Up to
$N^2$ use $(1+s)^{-2}$ times the exponential in
$r$ and substitute $(1+r)/\sqrt{1+s}$ for $r\ge1$.
The cost beyond $N^2$ is at most $C V^{-1}/g^2$,
which is bounded by $C(1+r)^{-2}$ since $r\le2N$.

## 3. All sectors before averaging

Use the exact sets of bad boxes and shifted charged
inverse $G_S$ of [full remainder (1)](wilson_exterior_remainder_dec13.md)
**7da3123227c4ac05c641441b8b5232e962a77e7d**.
Here the subscript denotes boxes, separate from
the scalar spectator. By [residual inverse (1)](wilson_residual_inverse_dec13.md)
**6d453ad30ab30b8d115e12e9153796c43f855654**
the operator $B^{1/2}G_S B^{1/2}$ is uniformly
bounded, including by accretivity above its upper
endpoint. The spin factor commutes with $B$.
With $\|\cdot\|_4$ the fourth Schatten norm, (5)
gives

$$
 \begin{aligned}
   \|B^{-1/2}W\|_4^4
      &=\sum_{i,j\ {\rm coordinates}}w_i^2 w_j^2
                                     |(B^{-1})_{ij}|^2\\
      &\le C\sum_{z\ {\rm displacements}}
                         D(z)(1+\operatorname{dist}(z,0))^{-4}
       \le C_d M,\\
   \|W G_S W\|_{\rm HS}^2&\le C_d M .
 \end{aligned}                                                        \tag{6}
$$

The dyadic sum converges because $d<4$. The last
line is Schatten Hölder. The transported comparison
$W K\,\mathrm{chir}\,C^{-1} W$ has the same bound
by its kernel decay of power three in scaled
spectators §1's geometric input. Also
$\sum_{i\ {\rm coordinates}}w_i^4\le D(0)\le M$.
Thus the Gaussian exponentials cost $e^{C_d M}$
in the exterior norm even at squared radius two
and the nonempty-sector multiplier costs at most
$e^{CM}$ times its fixed-radius norm by
[localized sources (2)–(3)](wilson_localized_sources_dec13.md)
**5b20357f95401a8a7230d5d7bec8b9a125533472**.

## 4. The weighted error on the good event

Write $A=\mathrm{chir}\,D_W(m)$,
$X=A^{-1}-K$, $Y=X\,\mathrm{chir}\,C^{-1}$,
$\nu=|P_m|d\mu_\beta/Z_m$. Use $G\cap\mathcal A$
of scaled spectators §3. We prove

$$
          \int_{G\cap\mathcal A}\|W Y W\|_{\rm HS}^2\,d\nu
                            \le C_d M b_d^2 .                       \tag{7}
$$

Translate both weights by the same site, writing
$W_z$ for this diagonal and $\mathbb E_z$ for the
uniform translation average. On invertible fields,

$$
 \mathbb E_z\|W_z Y W_z\|_{\rm HS}^2
      \le V^{-1}\sum_{x,y\ {\rm sites}}D(x-y)\|Y(x,y)\|_{\rm HS}^2 .
                                                                         \tag{8}
$$

This is just the sum of squared entries, bounding
each squared weight by its site sum. No independent
translation of the two ends is used.

For a dyadic band $v<|A|\le2v$ let $E_v$ be its
spectral projection. On its range,

$$
      \langle\psi,(B+v)\psi\rangle
            \le (3v+g^2+\max(0,-m))\|\psi\|^2\le C v\|\psi\|^2
$$

for nonempty bands by the residual gap on $G$.
Here $\|D_W(m)\psi\|\le2v\|\psi\|$ and $\psi$ need
not be an eigenvector of $B$. Apply (3) to each
column of $E_v Y$. In the square root of the
right side of (8) its contribution is at most

$$
        C_d\sqrt{M v k_d(v)}\ \|E_v X\|_{\rm HS}/\sqrt V .           \tag{9}
$$

By [inverse moments (3)–(5)](wilson_inverse_moments_dec13.md)
**fda4b2906c2c1e2b73718868e30acaf7fb063b7d** and
[diffuse sources §2](wilson_diffuse_sources_dec13.md)
**3ad8274b4ac47574d13d6dd2ed699f9055a93571**,
take dyadic bands separately from $q^2$ downward,
from $q^2$ up to $q$ and from $q$ upward, cutting
at the endpoints. On $G\cap\mathcal A$,

$$
 \|E_v X\|_{\rm HS}/\sqrt V
    \le C
    \begin{cases}
     1+q &2v\le q^2,\\
     q^2/v+q &q^2\le v<q,\\
     \beta^{-1/2}\log(2+1/v) & v\ge q .
    \end{cases}                                                       \tag{10}
$$

Indeed the kinetic and geometric counts give
$CV\min(v^2,q^4)$ through $q$ on these bands.
Multiply the square root by $1/v$ for the inverse,
and use the list cost $C\sqrt V q$ for $K$.
Above $q$ use $X=-A^{-1}(AK-1)$ and the list
bound for the residual on $CVv^4$ rows. The
spinor dimension cuts this at $12V$.

Sum (9) by the triangle inequality. For $d\ne2$
the first factor apart from $\sqrt M$ is at most
$C_d v^\theta$ with
$\theta=\min(1/2,1-d/4)>0$. The first two sums
cost $C_d(q^2)^\theta$ because $q\le q^2/v$
on the second and $\theta<1$. The last costs
$C_d/\sqrt\beta$ by the positive power of $v$.
At $d=2$ include $\sqrt{1+\log(1+1/v)}$ in each
sum. Below $q^2$, moving down $j$ bands costs an
extra factor at most $C\sqrt{1+j}$ relative to
the logarithm at $q^2$, summable against $2^{-j/2}$.
This proves the bound $C_d\sqrt M b_d$ for the
square root in (8).

To integrate, extend $Y$ by zero on singular fields
or wherever the **right side** of (8) exceeds
$C_d M b_d^2$ with the proved constant. This is a
translation-covariant prescription preserving $Y$
on $G\cap\mathcal A$. For the extended matrix
translation invariance of $\nu$ identifies the
integral of the original weighted square with the
integral of its average. As $\nu(1)\le2$, this
proves (7).

On $G\cap\mathcal A$ apply the exterior difference
inequality of localized sources (2), (6), and
Cauchy–Schwarz with (7) and the second scalar
moment of scaled spectators (2). On the remaining
sets use (6) and the multiplier estimate of §3 in
the exceptional integration of scaled spectators
§4. This proves (2), including every saturated
coefficient. The deterministic envelope is applied
before rectangular contraction. No critical mass
bound or physical continuum rescaling is inferred.

[Exact checks](check_wilson_source_sheets_dec13.py)
test translation on periodic fibers, the kinetic
weight inequality, sheet counts and band powers.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
