# A curvature estimate for the thermal resolvent and the signed Wilson pressure

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), november-majorana-source-pressure-20261201, Wilson–Majorana.
[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), overlap-adjoint-20261205, adjoint overlap.
C14 and C18. Input main **8d61c01d1bac23727a7857fc99d3d63d059ebe52**.
Li Botao, human operator. OpenAI Codex GPT-6, /root, derivation.
12 December 2026.

## 1. Fieldwise determinant estimate

Use the [original thermal laws](thermal_mass_response_dec12.md) on
$N=32\cdot3^j$, $V=N^4$ with periodic space, periodic gauge links
and antiperiodic temporal spin. Let $E=S_W/4$ be the sum of the
fundamental half-trace deficits. On Wilson take $D_m=D_W(m)$ for
$m$ in a fixed compact interval $J\subset(-1,\infty)$.
On overlap use $D_m=m+(1-m)D$ on the original collar,
$0\le m\le1$. Keep each [charge matrix, exponent and orientation](retained_pressure_dec12.md).
For any such gauge field and $s>0$ put

$$
 F(s)=\tfrac14\operatorname{Tr}\log(D_m^*D_m+s^2).
$$

This trace uses all $12V$ complex coordinates. A subscript $\mathrm f$
indicates identity links at **the same mass**. For $0<s\le1$,

$$
 \boxed{|F(s)-F_{\mathrm f}(s)|
     \le C_J(1+E)[1+\log(1/s)]^2.}                                    \tag{1}
$$

Use the [clipped Majorana product](physical_1212/signed_radius.md)
$C(u)$ with one factor $\max(\sigma_i,u)$ per skew pair with
singular value $\sigma_i$. For the oriented vacuum coefficient $p$,

$$
 \boxed{\left|\log\frac{C(u)}{p(D_m(1))}\right|
       \le C_J\{(1+E)[1+\log(1/u)]^2+Vu^4\},\qquad 0<u\le1 .}         \tag{2}
$$

The free orientation is positive. The unit term permits nontrivial
flat holonomies. The bound includes all exact kernels without a
lower bound on any interacting eigenvalue. Section 6 passes to the
signed Wilson denominator in a window that includes $m=-M/\beta$
for every fixed $M>0$.

The [November Wilson frame with Hermiticity, lines 21–99](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Operator/Gap.lean#L21-L99)
in the respective spin basis gives a Hermitian $A=\mathrm{chir}\,D_m$
with $A^2=D_m^*D_m$. On overlap, with $H$ the Hermitian Wilson
kernel at height one, the [half normalization, lines 52–64](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L52-L64)
and [actual collar estimate (2)](../overlap_adjoint_20261205/plaquette_low_mode_count.md)
give

$$
 A=\tfrac{1+m}2\,\mathrm{chir}+\tfrac{1-m}2\operatorname{sgn}H,
 \qquad H^2\ge\tfrac12 .
$$

## 2. Transport the free resolvent separately in each column

For the periodic graph distance $d$ write $r=1+d(x,y)$.
The free resolvent $G_{\mathrm f}=(A_{\mathrm f}-is)^{-1}$,
a scalar in color, satisfies for each fixed integer $k\ge8$

$$
 \|G_{\mathrm f}(x,y)\|\le C_{J,k} g_s(r),\qquad
 g_s(r)=
 \begin{cases}
 r^{-3}(1+sr)^{-k}&0<s\le1,\\
 s^{-1}r^{-3-k}&s>1 .
 \end{cases}                                                         \tag{3}
$$

Indeed the [free symbol bound (2)](thermal_mass_response_dec12.md)
gives $s_{\min}(A_{\mathrm f}(p)-is)\ge c_J(|p|+s)$
in the principal cube. All derivatives of $A_{\mathrm f}(p)$
up to fixed order are bounded, using the [free gap](../overlap_adjoint_20261205/free_anchor.md)
for overlap. Use a smooth dyadic partition at radii $h\le1$
around zero, stopping at scale $\max(s,1/N)$ for $s\le1$.
Use a ball for the final piece and one periodic outer part.
When $s<1/N$ smoothly remove $|p|\le\pi/(2N)$ using a cutoff
equal to one by $|p|=\pi/N$, changing no thermal sample.
By the inverse product rule the order $l$ derivatives of the
localized resolvent cost at most $C_l h^{-1-l}$.
At most $CVh^4$ samples occur in a piece or any fixed translate
by grid steps. Taking $l$ differences in a largest displacement
coordinate costs $C_l N^{-l}h^{-1-l}$ per sample. The Fourier
multiplier for one difference has modulus at least $c d(x,y)/N$.
Summation by parts on the shifted grid and the direct sum bound
therefore give $C_l h^3(1+h\,d(x,y))^{-l}$ per piece.
Sum the two geometric ranges with $l>3+k$. For $s>1$
all derivatives cost at most $C_l/s$ on the full grid.
This proves (3), keeping the spin seam.

At each column $y$ let $g_y(x)$ map adjoint color from $x$ to $y$
along the increasing-coordinate path based at $y$, using centered
integer displacements and a fixed tie choice. Thus $g_y(y)=1$.
Let $\chi(x,y)$ be one at $d\le N/10$, zero at $d\ge N/5$ and
linear in between. Define the matrix $K$ and its residual $L$ by

$$
 K(x,y)=g_y(x)^*\chi(x,y)G_{\mathrm f}(x,y),\qquad L=(A-is)K-1.
$$

For nearest neighbors $x,x'$ let $B_y(x,x')$ be their adjoint
transport in frame $g_y$ minus identity and let $b_y(x)$ be the
maximum of its Hilbert–Schmidt norms over all eight neighbors.
Put $P_y(x)=g_x(y)^*g_y(x)^*$. For fixed $a=x-y$ with $d(x,y)\le N/3$,

$$
 \begin{aligned}
 \sum_{y\ \mathrm{sites}} b_y(y+a)^2&\le C r^2 E,\\
 \sum_{y\ \mathrm{sites}}\|P_y(y+a)-1\|_{\rm HS}^2&\le C r^4 E .
 \end{aligned}                                                       \tag{4}
$$

For the first bound commute the appended step across the later
coordinate runs and combine it with its own run, cancelling a
reverse pair where necessary. This uses at most $r$ face swaps.
For the second, reversal of the return path reverses the run
order, which costs at most $r^2$ swaps. The chord of a product is
bounded by the sum of the chords by unitarity. Each squared
adjoint chord costs at most a constant times the fundamental
deficit. One factor of the swap count enters by Cauchy–Schwarz
and the second by summing the translated list over $y$.
The argument includes wrapping links. Spin signs are unchanged.
Outside this range use boundedness of the matrix differences.

## 3. The residual and its first trace

For $0<s\le1$ we prove

$$
 \|L\|_{\rm HS}^2\le C_J(1+E)[1+\log(1/s)],
 \qquad |\operatorname{Tr} KL|\le C_J(1+E)/s .                      \tag{5}
$$

For $s>1$ both costs are at most $C_J(1+E)/s^2$.
Write $A^{(y)}$ for $A$ conjugated by the site frame $g_y$.
The two parts of column $y$ of $L$ in this frame are

$$
 [A_{\mathrm f},\chi(\cdot,y)]G_{\mathrm f}(\cdot,y),
 \qquad
 (A^{(y)}-A_{\mathrm f})\chi(\cdot,y)G_{\mathrm f}(\cdot,y).
                                                                    \tag{6}
$$

The Wilson operator has range one. For the overlap sign use the
Riesz integral on a fixed contour around the positive interval of
the spectrum of $H$, separated from both spectral intervals.
Its resolvents have block norms at most $Ce^{-c d(x,z)}$ between
$x$ and $z$ in any frame and also at identity. Indeed conjugate by
multiplication by $e^{a d(\cdot,z)}$. The Wilson stencil changes by
at most $Ca$ in both row and column sums for $0<a\le1$. The
conjugated resolvent therefore costs at most twice its original
norm for small fixed $a$. Undo the conjugation at $(x,z)$.
This also gives the exponential bound for $A_{\mathrm f}$.

In the commutator in (6), jumps shorter than $N/40$ contribute
only for $N/20\le d(x,y)\le N/4$, at cost $C g_s(r)/N$ per
entry by the Lipschitz constant. We used
$g_s(1+d(z,y))/g_s(r)\le(1+d(x,z))^{k+3}$ and absorbed that
polynomial in the exponential. Longer jumps cost at most
$Ce^{-c'N}/\max(1,s)$ per entry. For $s\le1$ the squared
Hilbert–Schmidt cost is bounded by
$CVN^4 N^{-8}(1+sN)^{-2k}+CV^2 e^{-c'N}\le C$.
The trace pairing with $K$ costs at most
$CN(1+sN)^{-2k}+CV^2 e^{-c'N}\le C/s$.
For $s>1$ use (3) to obtain $C/s^2$ for both.

For the second term in (6), on Wilson a changed hop consists of a
fixed spin matrix times the seam sign and $B_y(x,x')$.
On overlap put $\Delta=H^{(y)}-H_{\mathrm f}$, whose hops have
that same form with the appropriate spin matrices. For the
contour resolvents $R=(\zeta-H^{(y)})^{-1}$ and $R_{\mathrm f}$
use both identities

$$
 R-R_{\mathrm f}=R\Delta R_{\mathrm f}
  =R_{\mathrm f}\Delta R_{\mathrm f}
   +R_{\mathrm f}\Delta R\Delta R_{\mathrm f}.                      \tag{7}
$$

The first bounds the second term of (6) in row $x$ by

$$
 C g_s(r)\sum_{z\ \mathrm{sites}} e^{-c d(x,z)} b_y(z).
$$

The same bound holds for the single Wilson stencil. Here and below
decrease $c$ to absorb polynomial factors. For $d(x,y)>N/4$
use the support of $\chi$ instead to bound this term by
$Ce^{-c'N}/\max(1,s)$. In the remaining range square by weighted
Cauchy–Schwarz. The part with $d(z,y)>N/3$ is exponentially
small. For fixed displacements $x-y,z-x$, (4) bounds the sum of
$b_y(z)^2$ over $y$ by $C(r+d(x,z))^2 E$ in the permitted range.
Summing $z-x$ against the exponential and counting at most $Cr^3$
displacements at each radius gives the additional squared cost

$$
 C E \sum_{\substack{1\le r\le 2N+1\\\mathrm{distance\ shells}}}
       r^5 g_s(r)^2 + C V^2 e^{-c'N}/\max(1,s)^2 .                   \tag{8}
$$

In the trace pairing $\operatorname{tr}[K(y,x)L(x,y)]$ use the
second identity in (7). For the term linear in the changed hop,
including the Wilson case, the only color trace is
$\operatorname{tr}[P_y(x)B_y(z,z')]$. All other factors are free.
For real orthogonal $O$ one has
$\operatorname{tr}(O-1)=-\|O-1\|_{\rm HS}^2/2$. Thus

$$
 |\operatorname{tr}[P_y(x)B_y(z,z')]|
 \le b_y(z)^2/2+\|P_y(x)-1\|_{\rm HS} b_y(z).
$$

At fixed displacements the sum over $y$ costs
$C E(r+d(x,z))^3$ by (4). The two-hop remainder of (7), with
changed hops starting at $z,w$, contributes at most

$$
 C g_s(r)^2 e^{-c[d(x,z)+d(z,w)]} b_y(z)b_y(w)
$$

inside the trace, by the three exponential resolvents and (3).
The sum over $y$ of the two bond norms multiplied together costs
$C E(r+d(x,z)+d(z,w))^2$ by (4). In both arguments the support
of $K(y,x)$ forces $d(x,y)\le N/5$, so reaching outside (4)
costs an exponential. Summing the displacements shows that the
additional trace cost is bounded by

$$
 C E\sum_{\substack{1\le r\le 2N+1\\\mathrm{distance\ shells}}}
       r^6 g_s(r)^2 + C e^{-c''N}/\max(1,s)^2 .
$$

For $s\le1$ the sums in (8) and here are bounded respectively by
$C[1+\log(1/s)]$ and $C/s$. For $s>1$ both are at most $C/s^2$.
This proves (5).

## 4. From the resolvent to all skew degrees

For $G=(A-is)^{-1}$ the identity $K=G(1+L)$ gives
$G=K-KL+GL^2$ even if $1+L$ is singular. The diagonal of $K$
is the free one. Hence

$$
 \begin{aligned}
 |\operatorname{Tr}(G-G_{\mathrm f})|
 &\le|\operatorname{Tr}KL|+s^{-1}\|L\|_{\rm HS}^2,\\
 F'(s)&=\tfrac12\operatorname{Im}\operatorname{Tr}G .
 \end{aligned}                                                       \tag{9}
$$

At every fixed volume $F(s)-F_{\mathrm f}(s)$ tends to zero at
infinity. Integrating (9) from there with (5) proves (1).

For a squared singular value $x\ge0$ let $f(v)=\log(x+v u^2)$.
Then

$$
 f(4)-3f(3)+3f(2)-f(1)
 =2\int_{[0,1]^3}\frac{u^6\,d^3t}{[x+(1+t_1+t_2+t_3)u^2]^3}.
$$

This is bounded below by $u^6/[32(x+u^2)^3]$ and above by
$2u^6/(x+u^2)^3$. The free trace of $u^6/(x+u^2)^3$ costs
at most $C_J V u^4$ by the free count $C_J V h^4$ through
singular height $h$, summing dyadic heights starting at $u$.
Apply (1), using (9) for arguments above one, to all four terms.
We obtain

$$
 \operatorname{Tr}\frac{u^6}{(A^2+u^2)^3}
 \le C_J[Vu^4+(1+E)(1+\log(1/u))^2]\quad(0<u\le1).                  \tag{10}
$$

For $x\ge u^2$ the third difference starting at zero gives

$$
 |3f(1)-3f(2)+f(3)-\log\max(x,u^2)|
       \le C u^6/(x+u^2)^3 .
$$

For $0\le x<u^2$ divide every log argument by $u^2$ and use
boundedness. The clipped log trace divided by four is $\log C(u)$.
By (10) its difference from $3F(u)-3F(\sqrt2 u)+F(\sqrt3 u)$ is
bounded by a constant times the right side of (10). Compare the
three terms using (1), then apply the scalar estimate to the free
matrix. The free gain over the vacuum is at most $C_J V u^4$
by integrating the free count against $dh/h$ up to $u$.
This proves (2).

## 5. A sharp count on every field of the energy shell

We give a coefficient as well as a bound. Take $\beta/\log N$
in a compact positive interval. Fix $A_0>0$ and suppose
$\beta E\le A_0 V$. If $u\to0$ with
$\beta u^4/(1+\log\beta)\to\infty$, and $m/u\to0$, then,
uniformly over these fields, the number $K_u(D_m)$ of singular
values at most $u$, with all complex multiplicities, satisfies

$$
 \boxed{\lim\frac{K_u(D_m)}{V u^4}
   =\begin{cases}
     3/(8\pi^2)&\text{Wilson},\\
     6/\pi^2&\text{overlap}.
     \end{cases}}                                                     \tag{11}
$$

In the same regime the differences between the interacting and
free clipping **gains relative to the smooth product** obey

$$
 \log C(u)-3F(u)+3F(\sqrt2 u)-F(\sqrt3 u)
 -
 [\,\log C_{\mathrm f}(u)-3F_{\mathrm f}(u)
             +3F_{\mathrm f}(\sqrt2 u)-F_{\mathrm f}(\sqrt3 u)\,]
 =o(Vu^4).                                                           \tag{12}
$$

For the proof write $x_i$ for the eigenvalues of $A^2/u^2$,
put $y_i=1/(1+x_i)$, and on $[0,1]$ take the finite measure

$$
 \nu=\frac1{Vu^4}\sum_{i\ \mathrm{eigenvalues}} y_i^3\delta_{y_i}.
$$

The analogous free measures converge weakly. Indeed the
[free squared symbols](thermal_mass_response_dec12.md)
at $p=u k$, divided by $u^2$, tend locally uniformly to
$|k|^2$ and $|k|^2/4$ respectively. The momentum cell size
divided by $u$ tends to zero. The free count gives a bound
$C/R^2$ for the weighted mass from $|p|>Ru$ for $R\ge1$
by dyadic summation. The limiting integral uses $12\,d^4 k/(2\pi)^4$
and the corresponding $y^3$ factor.

For the third difference at arguments $v,v+h,v+2h,v+3h$
of $4F(u\sqrt v)/(Vu^4)$, keep $v,h>0$ fixed. The difference
from the free third difference tends to zero. In fact the
coefficients sum to zero, so integrating (9) just over this
fixed multiplicative range costs at most
$C_{J,v,h}(1+E)(1+\log(1/u))/(Vu^4)$. Taking $v=h=1$ first
shows bounded total mass by the integral in §4. Any subsequential
weak limit of $\nu$ therefore agrees with the free limit on
the integrals of

$$
 2\int_{[0,h]^3}
   [1+(v-1+t_1+t_2+t_3)y]^{-3}\,d^3t .
$$

Divide by $2h^3$ and let $h\downarrow0$. Differentiating
at $v=1$ recovers all polynomial moments. Uniform polynomial
approximation proves equality of the measures.
The limit gives no mass to $y=1/2$, so integrate
$y^{-3}\mathbf1_{\{y\ge1/2\}}$. The four-ball of radius one
has volume $\pi^2/2$ and that of radius two has sixteen times
this volume. This proves (11), including the factor twelve.
The scalar difference in §4 between the clipped and three-log
expressions, divided by $y^3$, is continuous up to $y=0$ by
the third difference integral, and also at $y=1$ by clipping.
This gives (12). A failing sequence of fields would give the
same weak limits and hence contradict the failed estimate,
proving uniformity.

## 6. Original normalization

Write $Z_{\rm g}$ for the pure integral of the respective route
and $Z_m$ for its original Majorana partition. The [November
pressure inputs, lines 74–135](https://github.com/yang-mills-group/OpenAI-QCD-20261104/blob/53f81cafe5cb9cd18cd0d5b49b8364cce50a0fe7/proof/YM/Massive/Pressure/Runs.lean#L74-L135)
separate the common lower anchor from upper bounds on marked
integrals. Here we can pay both at the following real masses.
For Wilson take $-M/\beta\le m\le m_1$ with $M,m_1>0$ fixed.
For overlap take $\beta^{-a}\le m\le1$ with any fixed $a>0$.
Then

$$
 \boxed{\begin{aligned}
 \left|\log\frac{Z_m}{p(D_m(1))Z_{\rm g}}\right|
       &\le C V(1+\log\beta)^2/\beta,\\
 0\le\log R(u)&\le C V\big[(1+\log\beta)^2/\beta+u^4\big],
                   \qquad 0<u\le1 ,
 \end{aligned}}                                                       \tag{13}
$$

where $R(u)=\int C(u)\,d\mu_\beta/Z_m$ with the original Haar
and gauge weight $d\mu_\beta$. This keeps the signed denominator
even outside the strict Wilson subpole interval.

For a mass $m\ge\beta^{-a}$, $s_{\min}(D_m)\ge m$ on both
routes by Wilson accretivity and the overlap circle. The
oriented Pfaffian is positive there by the respective
[Wilson continuation](thermal_mass_response_dec12.md) and
[overlap orientation](../overlap_adjoint_20261205/measure_and_chiral.md).
Use $s=\beta^{-a-1}$ in (1). Then
$0\le F(s)-\log p(D_m)\le 3V s^2/m^2\le3V/\beta^2$ on every
field and at the free point. Work on $\beta E\le A_0 V$ for
a sufficiently large fixed $A_0$. The [pure tail estimate of
§2](retained_pressure_dec12.md) makes the omitted probability
at most $e^{-B V}$ for any prescribed constant $B$ by increasing
$A_0$. Since the free log modulus is bounded by $C_J V$ and
$C(u)\le (10+\max_{m\in J}|m|)^{6V}$, the omitted upper cost
in free units is at most $e^{-V}$ with this choice, also for
overlap using $J=[0,1]$. This proves the first line in this
mass range. On Wilson take $a=1$ and use the [signed
transfer derivative (10)](../november_majorana_transfer_20261201/wilson_signed_pressure_dec12.md)
from $\beta^{-1}$ down to $-M/\beta$. Its log cost is bounded
by $6V$ times the change in $\log(1+m)$ in absolute value.
The free log change is bounded by $C V|\Delta m|$ by the first
inverse moment in [the free estimate §2](thermal_mass_response_dec12.md).
This proves the first line throughout the stated Wilson window.

For the upper bound on $R(u)$ use (2) at $\max(u,\beta^{-1})$
on the shell and the same omitted estimate. The lower bound uses
$C(u)\ge|p(D_m)|$ before integration. This proves (13).

If $m=o(u)$ in (13), $u\to0$ and
$\beta u^4/(1+\log\beta)^2\to\infty$, then

$$
 \lim\frac{\log R(u)}{V u^4}=
 \begin{cases}
  3/(64\pi^2)&\text{Wilson},\\
  3/(4\pi^2)&\text{overlap}.
 \end{cases}                                                         \tag{14}
$$

Indeed (1) and (12) give $\log C(u)-\log C_{\mathrm f}(u)=o(Vu^4)$
uniformly on the shell. Its pure mass is at least $1-e^{-BV}$
and the omitted term is exponentially small in free units.
Apply the first line of (13). The remaining free log gain is
one half the integral of the free complex count against $dh/h$
through $u$. At $h=u v$ use (11) at the free field for each fixed
$0<v\le1$ and dominate after division by $Vu^4$ by $C v^4$.
The coefficient in (11) is therefore divided by eight.

The fieldwise estimates (1), (2), (11), (12) include zero overlap
mass. The proof of (13) for overlap uses the positive lower
mass. A passage to the actual massless denominator must control
the loss from the bottom singular values. Even (13) allows a
growing total logarithm. Uniform physical source ratios and
Wilson tuning remain open.

[Exact checks](check_transported_resolvent_dec12.py) cover the
finite path, trace, resolvent and clipping identities. The
uniform estimates above are analytic.
