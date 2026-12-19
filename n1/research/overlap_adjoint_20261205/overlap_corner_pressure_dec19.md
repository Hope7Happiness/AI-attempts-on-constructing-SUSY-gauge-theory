# The unrestricted overlap pressure and complex coefficient laws

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14 and C18 at B08.5,
D01, D02 and E11. Li Botao, operator. OpenAI Codex GPT-6 /root,
19 December 2026 UTC. Prior repository inputs at
**fcf3f2d092f3446d3b4547941baa4109aa82f4bf**.

Use the thermal grid, $\mathbb P_{\rm g}$, original smooth gauge
measure $d\mu_\beta$, $p_m,C_m(u)$ and $0\le m\le1$ of
[corner frames (1)](overlap_corner_frames_dec19.md). In particular
$V=N^4$, $N=32\cdot3^i$, $u=\beta^{-1}$, $\ell=1+\log\beta$,
$\beta/\log N$ in a fixed compact positive interval. Write
$Z_{\rm g}=\int d\mu_\beta$, $Z_m=\int p_m\,d\mu_\beta$ and
$p_{m,\mathrm f}$ for the free thermal Pfaffian.
Use $a(m)$ of [pressure variation (1)](overlap_pressure_variation_dec19.md).
Put
$$
                     s=\ell^{33}/\beta^{3/2},\qquad
                     \eta=\beta s=\ell^{33}/\sqrt\beta .
$$

## 1. Normalizing the full integral

For every fixed $p\ge1$,
$$
 \boxed{\begin{aligned}
 \left|\log\frac{Z_m}{Z_{\rm g}p_{m,\mathrm f}}-
                      \frac V\beta a(m)\right|&\le C V s,\\
 0\le\log\mathbb E_{\rm g}\sup_{0\le m\le1}
       \left(\frac{Z_{\rm g} C_m(u)}{Z_m}\right)^p
                        &\le C_p V s .
 \end{aligned}}                                                      \tag{1}
$$
Consequently at any two masses in $[0,1]$,
$$
 \left|\log\frac{Z_{m'}p_{m,\mathrm f}}{Z_m p_{m',\mathrm f}}\right|
     \le C V(|m'-m|/\beta+s),\qquad
                0\le\log(Z_m/Z_0)\le C V(m^2+s).                    \tag{2}
$$
The new error divided by $\beta^{-53/50}$ in
[reflected pressure (1)](overlap_reflected_pressure_dec16.md)
is $\ell^{33}\beta^{-11/25}\to0$. The product $Vs$ still diverges.

Indeed on the common event $\mathcal B$ of
[vertical trace (5)](overlap_vertical_trace_dec19.md) with $B=1$,
at the $H,t$ of pressure variation, write $W=F_m(t)-F_{m,\mathrm f}(t)$.
Then
$$
 \left|\log(C_m(u)/p_{m,\mathrm f})-W\right|\le C V s,\qquad
 \mathbb P_{\rm g}(\mathcal B^c)\le e^{-V\ell^4/\beta},
$$
since $t^2\ell q^2\le9s$, $\ell q^4=\ell^{17}/\beta^2\le s$.
Here $q=\ell^4/\sqrt\beta$. The all-field estimate
[transported resolvent (2)](../joint65_20261211/transported_resolvent_dec12.md)
bounds the absolute log of the free-normalized clip by
$C[(1+E_{\rm tot})\ell^2+V\beta^{-4}]$. The pure energy
log moment at $\beta/4$ is at most $C V$ by
[the face estimate](../joint65_20261211/overlap_physical_tails_dec12.md).
Convexity at tilt $C_p\ell^2$ therefore bounds the $2p$
log moment of the free-normalized clip by $C_p V\ell^2/\beta$.
Cauchy–Schwarz on $\mathcal B^c$ costs at most
$\exp(-V\ell^4/(3\beta))$ for the $p$th moment. On $\mathcal B$
use the positive tilt in pressure variation (1). As $a(m)$ is
uniformly bounded,
$$
              \log\mathbb E_{\rm g}(C_m(u)/p_{m,\mathrm f})^p
                          \le p V a(m)/\beta+C'_p V s .
$$
This proves the upper partition bound at $p=1$.

For the lower bound let $\mathcal A$ be exactly the event of
corner frames (1). Then $\mathbb P_{\rm g}(\mathcal A\cap\mathcal B)
\ge\frac12 e^{-C V\ell^{16}/\beta^2}$ eventually. On it
$\log(p_m/p_{m,\mathrm f})\ge W-C V s$ simultaneously. The
negative tilt in pressure variation (1) gives
$$
 \begin{aligned}
 \frac{Z_m}{Z_{\rm g}p_{m,\mathrm f}}
 &\ge e^{-C V s}\mathbb E_{\rm g}
                   [\mathbf1_{\mathcal A\cap\mathcal B}e^W]\\
 &\ge e^{-C V s}
       \frac{\mathbb P_{\rm g}(\mathcal A\cap\mathcal B)^2}
                        {\mathbb E_{\rm g}e^{-W}}
 \ge \exp\left(\frac V\beta a(m)-C' V s\right).
 \end{aligned}
$$
In the second line use Cauchy–Schwarz with $e^{W/2},e^{-W/2}$.
No absolute value or restriction has been made in the denominator.

This proves the first line of (1) and the second at each mass.
Partition by increments at most one in $\log Z_m$ as in reflected
pressure §6. The free grid bound gives $\log(Z_1/Z_0)\le C V$.
The clip and partition are increasing by the circle identity,
so the supremum on each interval is bounded by $e$ times the
right endpoint ratio. The log of the number of endpoints is
$O(\log V)=o(Vs)$. This proves the upper bound with the supremum.
The lower follows from $C_m(u)\ge p_m$ and Jensen. The Lipschitz
estimate on $a(m)$ and the free inverse square sum in
[overlap pressure §2](../joint65_20261211/overlap_pressure_integral_dec12.md)
and [thermal grid §2](../joint65_20261211/thermal_mass_response_dec12.md)
give (2), using $2m/\beta\le m^2+\beta^{-2}$.

## 2. Coefficients through positive density

Keep the untwisted quartet hypothesis and the original orientation of
[coefficient laws §§1–2](overlap_coefficient_laws_dec13.md).
Use its coefficients $p_{2j}=[m^{2j}]p_m$, $P_{2j}=\int p_{2j}d\mu_\beta$
in coefficient notation. With $v_i$ the squared singular value of
$D$ once per quartet, the field polynomial is
$\prod_{i=1}^{3V}(v_i+m^2(1-v_i))$. For each integer
$0\le j\le j_{\mathrm f}(1/2)$ use the free matching mass
$j_{\mathrm f}(m)=j$, $0\le m\le1/2$ there. For the simultaneous
imaginary shifts $U_e({\rm i}\tau)=e^{{\rm i}\tau X_e}U_e$ with
all fundamental anti-Hermitian traceless generators of norm at
most one, inverse reverse hops, and $|\tau|\le u$,
$$
 \boxed{\begin{aligned}
       e^{-C V s}&\le m^{2j}P_{2j}/Z_m\le1,\\
 \mathbb E_{\rm g}\left[
   \left(\frac{Z_{\rm g}}{P_{2j}}\sup_{X,|\tau|\le u}
                   |p_{2j}(U({\rm i}\tau))|\right)^2\right]
                          &\le e^{C V s}.
 \end{aligned}}                                                      \tag{3}
$$
At zero take $m=0$, $0^0=1$. For the first line,
coefficient laws (3) now holds with the present $s$ by (1).
The real matching interval still gives $c V m^2\le j\le C V m^2$.
We detail the uses of the smaller error in the proof.

* On the event $E$ of at least $dV$ quartets in $[d,1-d]$
  the middle factors contribute at least $(cV)^j/j!$ to
  $p_{2j}/p_0$ when $p_0>0$, for $1\le j\le K V s$ and fixed
  $K$, since $Ks\to0$. Its vacuum probability is at least
  one half by (1) and $\mathbb P_{\rm g}(E^c)\le e^{-B V}$
  of coefficient laws §2. Thus (2) and $j!\le j^j$ prove
  the desired lower bound there.
* For $j>K V s$, tilt the sea mark count $J$ by
  $z\in[-1,1]$, changing $m$ to $m e^{z/2}$. The free
  generating function centered at $j$ costs $C j z^2$
  in log by the Bernoulli variance bound of coefficient laws §3.
  Equation (2) adds $C V(m|z|/\beta+s)\le C'(jz^2+Vs)$.
  The two tilts $\pm\sqrt{Vs/j}$ thus put the conditional
  mean within $C_1\sqrt{jVs}$ of $j$ with probability at
  least $3/4$ by Jensen and Markov. By (1), $E$ also has
  sea probability at least $3/4$. On the intersection
  the tilted conditional variance is at least $c'j$ on the
  unit interval from the middle factors. Choose
  $K>(C_1/c')^2$. A conditional tilt of absolute value
  at most $C_1\sqrt{Vs/j}/c'$ therefore reaches mean $j$.
  Its probability of that integer is at least $1/(36V^2)$
  by the consecutive-support argument there, including
  deterministic marks. Removing the tilt costs at most
  $C_1^2 V s/c'$ in negative log. Since $\log V=o(Vs)$ this
  gives (3), first line. The upper bound is positivity of the
  polynomial coefficients.

## 3. The imaginary link and complex mass estimates

For a real mass, [imaginary shifts (1)](imaginary_link_shifts_dec12.md)
bounds the shifted clip at $u$ by $(1+A u^2)^{3V}p_{m'}$
on the original real field, $m'^2=(m^2+A u^2)/(1+A u^2)$.
The free log increment is at most $C V u^2$ by the free
inverse square sum, and $|m'-m|\le\sqrt A u$.
By (1)–(2) the normalized second moment of the supremum
of this shifted clip in $Z_m$ units is at most $e^{CVs}$.
This includes the case $j=0$ of (3).

For positive coefficient degree use the circle $w=m e^{\mathrm i\theta}$
and take $D_\pm=D(U(\pm\mathrm i\tau))$. Write
$$
 Y_+=D_++w(1-D_+),\qquad
 Y_-=D_-+\bar w(1-D_-),\qquad
 B_m=D^*D+m^2(1-D^*D).
$$
These are the matrices of [coefficient laws §4](overlap_coefficient_laws_dec13.md).
They obey the equal-singular-list relation for $Y_+,Y_-$ and
$$
   \left\|\tfrac12(Y_+^*Y_++Y_-^*Y_-)-B_m\right\|
                        \le C(u^2+um|\sin\theta|).                  \tag{4}
$$
It is essential to improve the inverse powers of $m$ used
with (4) in that proof. Direct substitution there of the
present smaller $\eta$ in $u^2/\eta^4$ would not suffice.

For $m\le\eta$, take $h=C(u^2+um)\le C's$. For the whole
circle, by log determinant concavity and (4),
$$
 \sup_{X,\tau,\theta}|\operatorname{Pf}(C Y_+)|^4
   \le\det(B_m+h1)=(1+h)^{12V}p_{m'}^4,
                  \qquad m'^2=(m^2+h)/(1+h).
$$
The free log increment is at most $CVh$ and
$|m'-m|\le\sqrt h$. Equations (1)–(2) give a normalized
second moment at most $\exp(C V(h+\sqrt h/\beta+s))\le e^{C'Vs}$.
These estimates hold also with $h=C(u^2+um)\le C'u$ at
larger matching masses, with log cost $C V u$ at the fourth
moment. Use that fourth moment on $(E\cap\mathcal B)^c$.
Cauchy–Schwarz gives a second-moment contribution at most
$\exp(C V u-c V\ell^4/\beta)\le1$ eventually.

On $E\cap\mathcal B$, for $\eta<m\le1/2$ the
[projected count (2)](../november_majorana_transfer_20261201/wilson_plane_scale_dec19.md)
on $D$ gives
$$
 \operatorname{Tr}B_m^{-1}
 \le C V\left((m^4+q^4)/m^2+
       \sum_{\substack{v=2^j m\le1,\ j\ge0\\\mathrm{bands}}}
                                   (v^4+q^4)/v^2\right)
 \le C' V(1+q^4/m^2)\le C'' V .                                    \tag{5}
$$
Here $q=\ell^4/\sqrt\beta$, $q^4/\eta^2=\ell^{-50}/\beta$,
and $B_m\ge m^2 1+\tfrac34 D^*D$. All complex slots are
included in the first term.

Put $T_\pm=B_m^{-1/2}Y_\pm^*Y_\pm B_m^{-1/2}$. At the real
links the normalized factors before squaring have norm at
most $\sqrt2$ by the circle identity. The perturbations
$(1-w)(D_+-D)B_m^{-1/2}$ and the corresponding minus term
have operator norm at most $C u/m=o(1)$ and squared
Hilbert–Schmidt norm at most $C u^2\operatorname{Tr} B_m^{-1}$.
Consequently the $T_\pm$ have bounded operator norms and
$$
 \begin{aligned}
 T_\pm-1&=\pm B_m^{-1/2}{\rm i}m\sin\theta(D^*-D)B_m^{-1/2}
                      +\mathcal R_\pm,\qquad
                     \|\mathcal R_\pm\|_{\rm HS}^2\le C V u^2,\\
 \tfrac12\operatorname{Tr}(T_++T_--2)
      &\le C(u^2+u m|\sin\theta|)\operatorname{Tr}B_m^{-1}.
 \end{aligned}
$$
The first term on the first line has squared norm
$$
 16m^2\sin^2\theta\sum_{\substack{1\le i\le 3V\\\mathrm{quartets}}}
 \frac{v_i(1-v_i)}{[v_i+m^2(1-v_i)]^2}
            \ge16d^3 V m^2\sin^2\theta
$$
on $E$, using all four slots of each quartet. The inequality
$\|T_\pm-1\|_{\rm HS}^2\ge8d^3 V m^2\sin^2\theta-C V u^2$
and $\log y\le y-1-c(y-1)^2$ on the bounded positive spectral
interval therefore give
$$
 \begin{aligned}
 4\log\frac{|\operatorname{Pf}(C Y_+)|}{p_m}
 &=\tfrac12(\log\det T_++\log\det T_-)\\
 &\le C V(u^2+um|\sin\theta|)-c' V m^2\sin^2\theta
 \le C'' V u^2 .
 \end{aligned}
$$
At a vanishing shifted Pfaffian use the upper bound directly.
The two-sign quadratic loss is what permits a supremum over
the phase after estimating the trace. In particular the final
bound uses $u^2$ even at $m$ just above $\eta$.
Combining with (1) gives a normalized second moment at most
$e^{C V s}$, uniformly over the contour. Cauchy extraction
costs $m^{-2j}$ and division by $P_{2j}$ is paid by the
first line of (3). This proves (3).

## 4. Physical source contours

For the terminal width $b=N/32$ at any origin retain all
$4l=12\cdot32^4$ rows of the physical coisometry $Q_b$,
$x_b=2/(b+1)$ and $P=Q_b^*Q_b$ at real links.
For $0\le r\le1$ keep the whole
[strength polynomial](terminal_quadratic_response.md)
$p(r x_b P)$, including its contact. On the complex contour
use algebraic transpose for the return path. Its modulus is
bounded by
$$
              (1-rx_b+rx_b e^{16bu}/u)^{2l} C_0({\rm i}\tau;u)
$$
by the [thermal calculation §1](overlap_thermal_chart_dec19.md).
Here $C_0({\rm i}\tau;u)$ denotes the shifted clip. The log
of the prefactor costs $C_l(1+N/\beta+\ell)=o(Vs)$.
The real integral is at least $Z_0$ by the nonnegative
polynomial including its kernel residues. Hence the second
moment in either the original $Z_0$ units or its own
normalization is bounded by $e^{C V s}$. For each undivided
terminal coordinate coefficient use
[imaginary shifts (4)–(5)](imaginary_link_shifts_dec12.md) at
the same cost in $Z_0$ units. This covers individual origins
as well as averaging them. No contour has moved the smooth
gauge collar to a complex argument.

The [transfer calculation](overlap_corner_transfer_dec19.md)
uses these estimates on the actual coefficient and strength
laws. [Exact checks](check_overlap_corner_pressure_dec19.py)
cover the two-sign matrix comparison and the powers.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
