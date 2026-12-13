# Uniform mass disks for the inverse full-current transformation

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana.
C14 and C18 at the B08 interface. Li Botao, human operator.
OpenAI Codex GPT-6 /root, derivation. 12 December 2026, Los Angeles.
Input main **df4358f92cf7496665304329d514e5154c3539c1**.
[Sharp Wronskian (1)–(5)](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/20829331560d93ea52051253a25d0e3baca2d70e/n1/research/november_majorana_transfer_20261201/wilson_wronskian_rate_dec13.md)
**6d49cd3b3c25385441398bd70dac827e2c377329**.
[All-period sheet disk (1)–(7)](../joint65_20261211/wilson_sheet_mass_disk_dec12.md)
**57ac94649b166c73ce2be4c51da5bffcf5a27361**.
[Original common-zero geometry (6)–(20)](../cliff40_20261126/15/b08_actual_tuning_20261128/tuning/original_ward_common_zero_geometry.md)
**878b4443251dbf02417eccb338b9781de718b051**.

## 1. Two different determinants

On the original $3\mid N$, $N\ge36$, $t=N/3$, $\beta=4/g^2=4\log N$
family use the same signed integrations and current components as
in [the full Ward spectrum §1](../joint65_20261211/wilson_ward_spectrum_dec12.md).
Keep both integrations in every quadratic expression. With
$\partial_0^c$ the original unit centered time difference, the
physical partition $Z_N$, full responses $c_i$, electric responses
$\tau_i$, Ward numerator $P$ and mixed determinant $\widehat\delta$ obey

$$
 \frac1{Z_N^2}\binom{P}{\widehat\delta}
 =\begin{pmatrix}
   \partial_0^c c_1&-\partial_0^c c_2\\
             -c_2&c_1
  \end{pmatrix}\binom{\tau_1}{\tau_2}.                                \tag{1}
$$

Denote the displayed matrix by $A$. Its determinant is the
full-current Wronskian $W$. At **every** real center in
$|m|\le1/2592$, put $\tau=\log(1+m)$, $E_*=|\tau|$,
$V=N^4$. Use the complex additive increment $z$ in $\tau$,
thus the actual mass at evaluation is $e^{\tau+z}-1$.
There is a common radius $r_N>0$ with
$\log(1/r_N)/N\to0$ such that uniformly for $|z|\le r_N$,

$$
 \boxed{\begin{aligned}
 Z_N(\tau+z)&\ne0,\qquad
 \left|\frac{W(\tau+z)}{W(\tau)}-1\right|\le\tfrac12,\\
 \frac{\|A(\tau+z)\|}{g^2}&\le\exp[-tE_*+o(N)],\\
 g^2\|A(\tau+z)^{-1}\|&\le\exp[tE_*+o(N)] .
 \end{aligned}}                                                       \tag{2}
$$

The norm is Euclidean operator norm. In particular, for the two
singular values $\sigma_i$ of $A$, **both** satisfy
$t^{-1}\log(\sigma_i/g^2)+E_*\to0$. The estimates allow
the centers to be common zeros of the pair on the left of (1).
No inverse of $\widehat\delta$ is used.

## 2. Entire numerators on a wider disk

Put $p(\tau)=\log Z_N(\tau)$ at real mass and take

$$
 R=N\beta^{1/20}/V,\qquad
 L(z)=Z_N(\tau)\exp[z p'(\tau)].
$$

The prime denotes logarithmic mass differentiation. For a single
current pair $Y$ take any $c_i/g^2$, $(\partial_0^c c_i)/g^2$
or $\tau_i/g^2$. Use their analytic **undivided** functions
$Z_NY$ from the original Berezin polynomial at mass $e^{\tau+z}-1$.
The centered functions below are entire. For $|z|\le R$ we have

$$
 \left|\frac{Z_N(\tau+z)}{L(z)}\right|
 +\left|\frac{(Z_NY)(\tau+z)}{L(z)}\right|
 \le e^{CN}.                                                         \tag{3}
$$

Here are the details of extending the absolute estimate before
division. Set $s=\operatorname{Re}z$. By the all-period sheet disk
(1) on a fixed slightly larger real interval,

$$
 p(\tau+s)-p(\tau)-s p'(\tau)
       \le 2A_0 V\beta^{-1/20}|s|+L_0 V s^2/2\le CN
$$

for its response and free curvature constants $A_0,L_0$. The
[transfer contraction (6)–(8)](../joint65_20261211/wilson_centered_mass_disk_20261212.md)
gives $|Z_N(\tau+z)|\le Z_N(\tau+s)$ using only positivity of
the operator coefficients, valid for arbitrary integer $N$.

For a pair use §§2–3 of the all-period sheet disk **through the
unnormalized trace bound**. Explicitly every unmarked slice uses
$F_s^{-1/2}F_z F_s^{-1/2}$ of norm at most one, with $F_s,F_z$
the real and complex canonical Fock densities there.
The marked slices use the two letters in its (6), then that
same contraction. The walks there require
$3/|3+e^{\tau+z}|<1$ uniformly and the hole inverse requires
$\operatorname{Re}(w+e^{\tau+z})$ bounded below for $0\le w\le6$.
Both hold on the wider disk since $R\to0$ and $\tau$ lies in a
fixed compact interval. All real half powers, spin-label bounds
and contact sums there use mass $e^{\tau+s}-1$. Derivatives in
an electric leaf still hit the complete density before factoring,
with mass-independent differentiated hopping. Thus the same
$2N$ real half transfers in that proof bound the unnormalized
pair by $C_\eta\beta^{1+\eta} Z_N(\tau+s)$ for any fixed
$\eta>0$. The original spatial sum against a point uses two
constant unit profiles by translation. Fixed shifts and finite
spin sums cost a fixed factor. This proves (3). The small radius
for the partition **lower** bound in the sheet disk has not
been enlarged.

## 3. Recovering the exponential scale at complex masses

At real $\tau+s$ still in the cap, the positive eight-output
threshold form bounds the mixed matrix elements by
Cauchy–Schwarz. By [the current identities (8)](wilson_current_threshold_dec12.md)
and (3) of the sharp Wronskian argument at $t,t\pm1$,

$$
                 |Y(\tau+s)|\le\exp[-t|\tau+s|+o(N)] .
$$

On the real segment $|s|\le R\beta^{-1/80}$ the centered
pressure cost above is $o(N)$ and $t|s|=o(1)$. From every
center, even an endpoint, a segment of at least this length
on **one** side stays in the cap. It follows that

$$
 \boxed{\displaystyle
 \sup_{|z|\le R\beta^{-1/40}}
 \left|\frac{(Z_NY)(\tau+z)}{L(z)}\right|
                 \le\exp[-tE_*+o(N)] .}                              \tag{4}
$$

To prove the uniformity at the endpoints rotate the qualifying
segment to the negative real axis, then rescale its length to one.
On the disk cut along this segment use the principal square root
$\zeta$ of the rescaled argument. This gives the right half unit
disk. The subharmonic logarithm of the modulus has upper bound
$-tE_*+o(N)$ on its diameter and $CN$ on the outer arc by (3).
The harmonic function

$$
              \frac4\pi\operatorname{Re}\arctan\zeta
$$

is zero on the open diameter and one on the open arc. Indeed
$\arctan\zeta=(2i)^{-1}\log((1+i\zeta)/(1-i\zeta))$
and the ratio has imaginary part $2\operatorname{Re}\zeta/|1-i\zeta|^2$ and
real part $(1-|\zeta|^2)/|1-i\zeta|^2$ away from the two corners. The two corners can be omitted in the maximum
principle by adding a positive multiple of
$\log(4/|1+\zeta^2|)$ to the majorant and decreasing that
multiple to zero. For $|\zeta|\le1/2$ the harmonic function
is bounded by $C|\zeta|$ by its power series. In (4),
$|\zeta|\le\beta^{-1/160}$, so the additional logarithmic
cost is $o(N)$. No real input beyond the cap is needed
for the sharp rate.

## 4. Zero count, inverse and original physical ratios

Use $\ell=R\beta^{-1/40}=N\beta^{1/40}/V$ and the entire
function

$$
 Q(z)=\frac{(Z_N^2 W)(\tau+z)}{L(z)^2 g^4}.
$$

The undivided product in this formula is formed before
continuation, so it passes through partition zeros.
Equations (1) and (4) and the real lower bound for $W$ give

$$
 \sup_{|z|\le\ell}|Q(z)|\le e^{-2tE_*+o(N)},\qquad
             Q(0)=e^{-2tE_*+o(N)}>0 .                                \tag{5}
$$

For the centered partition $Z_N(\tau+z)/L(z)$ the upper bound
on this disk is $\exp(o(N))$ already by the pressure estimate
and contraction, and its central value is one. Jensen's formula
therefore gives **$o(N)$ zeros counting multiplicity** in
$|z|\le\ell/2$ for each of the two entire functions, uniformly
at every real center. Indeed each such zero contributes at
least $\log2$ at the outer radius, taking a radius limit at
boundary zeros. This assertion concerns $Z_N$ and the undivided
full-current Wronskian. It does not count zeros of $P$ or
$\widehat\delta$.

Let $D_N$ be the supremum over the real cap and $|z|\le\ell$
of the larger of $|Q(z)/Q(0)|$ and $|Z_N(\tau+z)/L(z)|$.
Then $1\le D_N=\exp(o(N))$. Set $r_N=\ell/(100D_N)$.
By Cauchy's coefficient bound, both functions normalized
to one at zero differ from one by at most $1/99$ on
$|z|\le r_N$. Thus the relative error for $W$ is at most

$$
             \frac{3/99+1/99^2}{(1-1/99)^2}<\frac12 .
$$

Equation (4) bounds the four entries of $A/g^2$ after division
by the centered partition. Its inverse uses precisely these
four entries in the adjugate divided by $W/g^4$. This proves
(2). In particular for each fixed nonnegative integer $j$,

$$
 \begin{aligned}
  g^{-2}\|\partial_\tau^j A\|+
     g^{-2}\| \partial_\tau^j(\tau_1,\tau_2)\|
                      &\le e^{-tE_*+o(N)},\\
  g^2\|\partial_\tau^j A^{-1}\|&\le e^{tE_*+o(N)},\\
  g^{-4}\left\|\partial_\tau^j
               \left(\frac{P}{Z_N^2},\frac{\widehat\delta}{Z_N^2}\right)
                              \right\|&\le e^{-2tE_*+o(N)}
 \end{aligned}                                                       \tag{6}
$$

at every real center by Cauchy's formula, since
$j!\,r_N^{-j}=\exp(o(N))$. Fixed additive mass derivatives
obey the same estimates by $\partial_m=e^{-\tau}\partial_\tau$.
This gives a common scale for both products without inferring
a lower bound for a mixed entry from an absolute derivative.

On the whole smaller disk the holomorphic pairs in (1) generate
the same ideal, by the explicit holomorphic inverse. In particular
every complex common zero there has the same minimum order for
the two pairs. If the first nonzero electric Taylor vector there
has degree $k$, the other vector of that degree is its product
by $A$ evaluated at that point, with no lower Taylor terms.
The two-sided bounds on its norm relative to that electric
vector are $g^2\exp[-tE_*+o(N)]$, uniformly even for moving
orders. The assertion uses comparison of the leading vectors,
without applying (6) with unbounded $j$.

At a real mass with $\widehat\delta\ne0$, (1)–(2) give

$$
 \boxed{\displaystyle
 \frac{|\widehat\delta|}{Z_N^2 g^2}
     \sqrt{1+\left|\frac P{\widehat\delta}\right|^2}
       = e^{-tE_*+o(N)}\sqrt{|\tau_1|^2+|\tau_2|^2}.}                 \tag{7}
$$

Thus this comparison also holds at regular residual witnesses
with $N|P/\widehat\delta|\to0$, where the square-root factor on
the left tends to one. It does not authorize division at a
common zero. The radius has a sublinear logarithmic cost with
no asserted power-law lower bound. Neither the relative size
of the electric response nor the existence of the witnesses is
supplied by (2).

[Exact checks](check_wilson_ward_analytic_inverse_dec13.py)
test the normalized inverse, the disk estimates, the half-disk
map and the leading Taylor coefficient at degenerate zeros.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
