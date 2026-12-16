# Signed pressure, simultaneous source bounds and local counts of zeros

Li Botao (李博滔), human operator. OpenAI Codex GPT-6 /root/wilson_review,
derivation, 16 December 2026.
[Issue #270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana C14 and C18
at B08. Input [#597](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/pull/597)
8f2aedb329ce6c829ef812f7db3e3de8fb8064ac on main
26b129885a391399e506eb9781f6badb5f4d6e26.

## 1. Real signed bounds

Use [the singular-value and trace bounds (1)](wilson.md) on the
thermal Wilson torus of any sufficiently large integer side $N$,
$V=N^4$, $\beta=4/g^2$ with $\beta/\log N$ in a fixed positive
compact interval. Keep periodic gauge links and spatial spin,
antiperiodic temporal spin, the negative exponent and
$\operatorname{Pf}(C)$ divisor. Use the [cap slopes conventions](../november_majorana_transfer_20261201/wilson_cap_slopes_dec13.md)
for the actual oriented fieldwise vacuum $P_m$, its integral
$Z_1(m)$, the pure weight $d\mu_\beta$, and the log pressures

$$
 \tau=\log(1+m),\qquad p(\tau)=\log Z_1(m),\qquad
 f(\tau)=\log P_m(1).
$$

The argument $1$ denotes identity links. Put
$\ell=1+\log\beta$, $q=\ell/\sqrt\beta$, $a_0=q^2$,
$a_1=(\log\beta)/\sqrt\beta$. Uniformly on $|m|\le1/2592$
and a fixed slight enlargement,

$$
 \boxed{\frac{|p'(\tau)-f'(\tau)|}{V}\le C
 \begin{cases}
  q^2,& |m|\le a_0,\\
  q^2+\sqrt{|m|/\beta},&-a_1<m<-a_0,\\
  \beta^{-1}+q^4/m,& m>a_0,\\
  \beta^{-1},&m\le-a_1 .
 \end{cases}}                                                       \tag{1}
$$

In particular the first bound applies to every prescribed
$|m|\le M/\beta$ for fixed $M$. It also bounds the positive
side uniformly up to a constant. The positive trace error $q^4/m$
can be as large as $q^2$ at the inner boundary.

Use the [clipped product convention](../november_majorana_transfer_20261201/wilson_compact_pressure_dec12.md)
$C_m(u)=\max_{0\le k\le6V}u^k W_k$, where $W_k$ is the
maximum modulus of the undivided coefficient on $2k$ unit
rows on a given field. Equivalently this is the product of
singular values of $CD_W(m)$ raised to at least $u$, one
per skew pair, with kernel pairs included. We obtain

$$
 \boxed{\displaystyle
 0\le\frac1V\log\frac{\int C_m(q^2)\,d\mu_\beta}{Z_1(m)}
       \le C q^4=C\frac{\ell^4}{\beta^2},\qquad |m|\le q^2.}          \tag{2}
$$

The maximum is **inside** the integral. This compares all
source degrees at the same mass, including gauge-dependent
rows and singular histories. The estimate is extensive.
It cannot alone bound the ratio by a cutoff-independent constant.

## 2. Exceptional probability and outer masses

The new pure event has failure probability at most
$\exp(-BV\ell^3/\beta)$ for any fixed $B>0$ and corresponding
constants. Its use under a vacuum weight requires another check.
For the real vacuum use [cap slopes §2](../november_majorana_transfer_20261201/wilson_cap_slopes_dec13.md)
at floor $\beta^{-1}$. On all fields with $E=S_W/4$,

$$
 \log\frac{|P_x|}{P_x(1)}
    \le C[(1+E)\ell^2+V\beta^{-4}],\qquad
 \log\mathbb E_{\rm g} e^{\beta E/2}\le 9V\log 2.
$$

For any fixed $K>0$, taking the concave power
$2K\ell^2/\beta$ gives
$\log\mathbb E_{\rm g}e^{K\ell^2 E}
\le18KV\ell^2(\log2)/\beta$ eventually. The second moment
log cost is bounded by
$C[\ell^2+V\beta^{-4}+V\ell^2/\beta]=o(V\ell^3/\beta)$.
The log of $Z_1(x)/(Z_{\rm g}P_x(1))$ has absolute value
at most $CV/\beta$ by
[compact pressure (1)](../november_majorana_transfer_20261201/wilson_compact_pressure_dec12.md)
**040aac2f82b0fb505e4b23cd6bafa513cf13ef2d**.
Thus Cauchy–Schwarz bounds the exceptional **absolute**
contribution divided by the signed partition by
$\exp(-BV\ell^3/(3\beta))$ eventually.

For $m>a_0$ the thermal vacuum is positive with gap at least $m$.
On the pure event, taking $s=0$, $J=\mathrm{chir}$ in
[the trace bound](wilson.md) gives

$$
 V^{-1}|\partial_m\log P_m-\partial_m\log P_m(1)|
 =\frac1{2V}|\operatorname{Tr}\mathrm{chir}
                         (A^{-1}-A_{\rm f}^{-1})|
 \le C_B(\beta^{-1}+q^4/m).
$$

Indeed $D_W(m)^{-1}=A^{-1}\mathrm{chir}$ and the charge
divisor is mass independent. On the exceptional set use
$C/m$ per volume. Integrate in the positive probability and
multiply by $1+m$.

For $m\le-a_1$ apply [cap slopes §2, (3)](../november_majorana_transfer_20261201/wilson_cap_slopes_dec13.md)
on $n=8\lceil N/8\rceil$ with $u=|m|$ and **fixed** restriction
radius $u/4096$ throughout $|x-m|\le u/4$. Its multiplier
is between zero and one and the sign is positive on its
support with gap at least $u/4$. The restricted log partition
per site differs from the original on $n$ by at most

$$
 C e^{-cnu}/(nu)+C\beta^{1536}e^{-c\beta u^2/4096^2}+C/n .
$$

This is smaller than every inverse power of $\beta$ eventually.
Thus the same exceptional estimate holds for the restricted
positive law using $n^4$ as volume. The trace estimate on
its support gives $C_B(\beta^{-1}+q^4/u)\le C_B'/\beta$
since $\beta q^4/a_1\to0$. On the complement of the event
inside the support use $C/u$. As in the cited §2, the
original signed and free log densities each change by at
most $C/N$ in going from side $N$ to $n$.
Take both one-sided secants in $\tau$ of width $\beta^{-3}$.
All the comparison costs divided by this width are $o(\beta^{-1})$.
The restricted slopes bound the change of the difference
on side $n$. On side $N$ use $p''\ge0$ and $|f''|\le CV$
from cap slopes §1 to bound the derivative between the two
secants with free error at most $CV\beta^{-3}$. This proves
the outer estimates without differentiating any restriction cost.

## 3. Comparing both signs in a smaller disk

Fix $a_0\le a\le a_1$ and put $b_a=q^4+a/\beta$.
As in [inner slopes §§3–4](../november_majorana_transfer_20261201/wilson_inner_slopes_dec13.md)
let $f_a$ be the fourth Taylor polynomial of $\log P_x(1)$
about $x=a$ in additive mass. We prove

$$
 \boxed{\displaystyle
 \frac{\int C_z(a)\,d\mu_\beta}{Z_1(a)}
              \exp[f_a(a)-\operatorname{Re}f_a(z)]
       \le \exp(CV b_a),\qquad |z|\le32a.}                           \tag{3}
$$

In [quartic comparison §§2–3](../joint65_20261211/wilson_quartic_dec12.md)
the original threshold on $a$ was larger. Here
$Na\to\infty$, $1+|\log a|\le C\ell$ and $a^4\le q^4$.
With $G=D_W(a)^{-1}$ and $K_r$ counting all singular slots
through $r$, the new common pure event gives

$$
 \begin{aligned}
 K_{34a}+a^5\operatorname{Tr}|G|^5
 &\le C_B V\left[(34a)^4+q^4+
       \sum_{j\ge0}2^{-5j}((2^{j+1}a)^4+q^4)\right]
 \le C_B' Vq^4,\\
 \sup_{a\le x\le3a/2}
 \left|\log(P_x/P_a)-\log(P_x(1)/P_a(1))\right|
 &\le C_B V(a/\beta+q^4).
 \end{aligned}
$$

The sum uses $\|G\|\le1/a$ and the second line integrates
the fieldwise trace estimate from §2. At complex mass $z$
filling the skew blocks below $a$ adds a matrix $E_z$ after
charge removal of norm at most $a$ and rank at most $K_{34a}$
by singular-value perturbation. For $Y=((z-a)1+E_z)G$,
$\|Y\|\le34$ and the log clipped ratio to $P_a$ is
$\frac12\log|\det(1+Y)|$. The scalar bound
$\log|1+w|\le\operatorname{Re}(w-w^2/2+w^3/3-w^4/4)+C|w|^5$
on this ball costs at most $C a^5\operatorname{Tr}|G|^5$
in total remainder by the Schur estimate in quartic comparison.
In each of the four polynomial terms dropping $E_zG$ costs
at most $C K_{34a}$ by telescoping and rank. At the five
real nodes $z=a(1+j/8)$, $0\le j\le4$, the unfilled log
expansion has two-sided remainder at most $C_B Vq^4$ on
the event, and $C V a^4$ on the free grid. The polynomial
coefficients are real by chiral Hermiticity. The second
displayed estimate then bounds the difference of the two
quartics at each node by $C_B Vb_a$. Interpolation in
$(z-a)/a$ bounds it by $C_B' Vb_a$ on the disk.
Consequently on the pure event

$$
 C_z(a)\exp[f_a(a)-\operatorname{Re}f_a(z)]
                              \le P_a\exp(C_B Vb_a).
$$

On the complement use the **all-field** argument of
[cap slopes §3 after the interpolation](../november_majorana_transfer_20261201/wilson_cap_slopes_dec13.md).
It gives
$\log C_z(a)-\operatorname{Re} f_a(z)
  \le C[Va^4+(1+E)\ell^2]$
using the real comparison with floor $a^2$ and the count
through heights in $[a,1]$. These require only the bounds on
$Na$ and $|\log a|$ above. Since
$a^4\le q^4=o(\ell^3/\beta)$, §2's second moment and normalization
estimates bound the exceptional contribution in (3) by
$\exp(-BV\ell^3/(3\beta))$. This proves (3).

## 4. Zeros first, then secants

Since $|P_z|\le C_z(a)$, (3) applies to the modulus of the entire
function
$F(z)=Z_1(z)e^{f_a(a)-f_a(z)}/Z_1(a)$ with $F(a)=1$.
Use the November source
[Disk.Valid and its radii](https://github.com/yang-mills-group/OpenAI-QCD-20261104/blob/53f81cafe5cb9cd18cd0d5b49b8364cce50a0fe7/proof/YM/Massive/Pressure/Disk.lean#L74-L77)
**8a0ca92e06ca0c4c1975f959a078364390e1a897**, lines 20–22 and 74–77,
and [Disk.harnack](https://github.com/yang-mills-group/OpenAI-QCD-20261104/blob/53f81cafe5cb9cd18cd0d5b49b8364cce50a0fe7/proof/YM/Massive/Pressure/Interior.lean#L26-L49)
**b86bb6c1ef7bc0aa08598ab4ee7499800f88c40a**.
On $|\zeta|\le2$, normalize $F(a+12a\zeta)$ by
$e^{-CV b_a}$ and divide by
$2(\zeta-p_j)/(4-\overline{p_j}\zeta)$ for **each** zero
$p_j$ on $|\zeta|\le3/2$ with multiplicity. Removable singularities
are filled. Each factor has modulus one at the outer circle and
at most $3/4$ at zero. The quotient is bounded by one throughout,
holomorphic inside and continuous up to the boundary. Its central
modulus is at least $e^{-CVb_a}$, and at most one implies at
most $CVb_a/\log(4/3)$ removed zeros. The quotient has no zero
on the closed core. The donor estimate therefore gives a lower
bound $e^{-5CVb_a}$ on $|\zeta|\le1$ by the Poisson kernel
bound $(3/2+1)/(3/2-1)=5$ for its negative log modulus.

For real $x=e^y-1$, $|x|\le3a$, the discarded factors have
moduli comparable to $|y-y_j|/a$,
$y_j=\log(1+a+12a p_j)$ with principal log. This follows
from the denominator bounds and the power series of the
exponential on this shrinking disk. Use
$|\log P_x(1)-f_a(x)|\le CVa^4$ by the free grid split of
[quartic comparison (8)](../joint65_20261211/wilson_quartic_dec12.md).
Real positivity of the thermal partition then gives

$$
 p(y)-f(y)-p(\log(1+a))+f(\log(1+a))
            =\sum_j\log\frac{|y-y_j|}{a}+O(V b_a).
$$

For $|m|\le a$ use adjacent averaged secants of logarithmic
width $d=\sqrt{b_a}/8$. **The factor $1/8$ matters at the inner
end.** In fact $b_a/a^2\le 1+1/\ell^2$ on this range, so
$2d<a/2$ and $|e^y-1|\le3a$ on $|y-\tau|\le2d$ eventually.
Convexity bounds $p'(\tau)$ between the mean slopes of width
$d$ ending in $[\tau-d,\tau]$ and starting in
$[\tau,\tau+d]$. The free error is at most $2CVd$.
As in [cap slopes §4](../november_majorana_transfer_20261201/wilson_cap_slopes_dec13.md),
each logarithm costs at most $C/d$ because the difference of
integrals of $\log|s-b|$ over $[0,1]$ and $[1,2]$ is bounded
uniformly in complex $b$. For $|b|\ge4$ subtract $\log|b|$,
and otherwise bound the positive part by $\log 6$ and integrate
the negative part against distance from $\operatorname{Re}b$.
The uniform remainder costs $CV b_a/d$. Hence
$|p'-f'|/V\le C(d+b_a/d)\le C'\sqrt{b_a}$.
Taking $a=\max(a_0,|m|)$ proves the inner claims of (1).

Finally take $a=a_0$. Throughout $|m|\le a$ the two pressures
have slope difference bounded by $CVq^2$. Integrating between
$\log(1+a)$ and $\log(1+m)$ costs at most $CV q^4$.
The free approximation costs $CVa^4\le CV q^4$ and
$b_a=q^4+q^2/\beta\le2q^4$. These three bounds and (3)
give (2), whose lower bound follows from the triangle
inequality and the degree-zero term.

## 5. Local counts at the displacement scale

Fix $M,R>0$. At **every** real center $|m|\le M/\beta$
the number of partition zeros in logarithmic mass within
$R/\beta$, counting multiplicity, satisfies

$$
 \boxed{\displaystyle
   \#\{\text{zeros}\}\le C_{M,R}V\ell^2/\beta^2 .}                     \tag{4}
$$

The same holds in additive mass, enlarging $R$ by a fixed
factor in the proof. For the physical family $3\mid N$,
$t=N/3$, $\beta=4\log N$, the estimate also holds for
the entire undivided $Z_N^2 W$ of [the two-history system (1)](wilson_add.md).
For $P$ or $\widehat\delta$ individually it holds provided the
corresponding central modulus divided by $Z_N^2g^4$ is at least
$e^{-K N}$ for fixed $K$, allowing the constant to depend on $K$.
Either polynomial floor of the physical clock suffices for its
own product. Here $Z_N=Z_1(m)$ at the specified thermal period.

Indeed take complex logarithmic increment $z$, $s=\operatorname{Re} z$,
$|z|\le2R/\beta$ and center by $L(z)=Z_1(m)e^{z p'(\tau)}$.
The entire real interval used in the estimate lies in
$|e^{\tau+s}-1|\le q^2$ eventually. Thus

$$
 0\le p(\tau+s)-p(\tau)-sp'(\tau)
          \le CV(q^2 |s|+s^2)\le C_R V\ell^2/\beta^2 .
$$

Use the [unnormalized transfer comparison of analytic inverse §2](../november_majorana_transfer_20261201/wilson_ward_analytic_inverse_dec13.md)
through its trace bound, at this larger radius. In detail,
$|Z_1(e^{\tau+z}-1)|\le Z_1(e^{\tau+s}-1)$ by the operator
contraction. Each entire $Z_NY$, with $Y=c_i/g^2$,
$(\partial_0^c c_i)/g^2$ or $(\partial_0^c e_i)/g^2$, has
modulus at most $C\beta^2 Z_1(e^{\tau+s}-1)$.
Indeed in [sheet disk §§2–3](../joint65_20261211/wilson_sheet_mass_disk_dec12.md)
**57ac94649b166c73ce2be4c51da5bffcf5a27361** the real half transfers
use the mass at $\tau+s$, the unmarked complex slices contract
by its (5), and the marked slices retain its two coherent letters
(6) with uniform decay. The required real parts of $w+e^{\tau+z}$
for $0\le w\le6$ exceed $1/2$, and the inverse walk ratio
$3/|3+e^{\tau+z}|$ is bounded away from one, uniformly here.
This justifies the same trace estimate at $|z|\le2R/\beta$.
Translation uses the two unit spatial profiles and all clover
placements. There is no division by a complex partition.

The centered partition divided by $L(z)$ has central value one.
The three undivided products divided by $L(z)^2g^4$ have log
upper bound $C_R V\ell^2/\beta^2+C\log\beta$ by the two
independent integrations. At the center the log of $W/g^4$
is at least $-CN$ by [the actual lower estimate (7)](wilson_add.md),
and the other two products use the stated individual hypotheses.
Jensen's bound at radius $2R/\beta$ charges each zero of the
inner disk at least $\log2$, taking a radius limit if needed.
Since $N+\log\beta=o(V\ell^2/\beta^2)$ this proves (4).

## 6. All-center source disks on the side with a shifted gap

Under **all** the hypotheses of
[residual disks (1)–(6)](../november_majorana_transfer_20261201/wilson_residual_disks_dec13.md),
including $0<c<c'<\alpha_*$, $m+cg^2>0$ and $m\le m_1$,
the same conclusions hold with radii

$$
 d_0=\frac{\kappa}{V q^2},\qquad
 d_I=\frac{\kappa}{\sqrt V}\min\left\{
     (1+\log(1/g^2))^{-1/2},
     \sqrt{\frac{\alpha w}{w+q^2}}\right\}.
$$

Here $d_0$ applies at every center, $d_I$ outside a common
subset of logarithmic interval length at most $\alpha w$
on an interval of length $w$. In particular the original
zero exclusion on these disks, ordered-row estimates through
degree $12V$, seam choices and differentiated winding retain
the same other factors. For $r=2048d_0$ the two real tests
in (4) there, centered by the free additive slope, cost
$CV(q^2r+r^2)\le1$ for small fixed $\kappa$ by (1).
For $r=2048d_I$ the interval enlarged by $2r$ on both ends
has integrated $p''$ at most $CV(w+q^2)$ by (1) at the two
ends and $|f''|\le CV$, since $r\le C/\sqrt V=o(q^2)$.
Both enlargements stay in the slope range with cost $Cq^2$,
as the negative endpoint is above $-cg^2=-4c/\beta$ before
enlargement. Integrating the bound for the real tests as in
§3 there costs $CVr^2(w+q^2)\le\alpha w$.
The remaining conditions $r\le(c'-c)g^2/8$ and
$C_0 V(1+\log(1/g^2))r^2\le1$ follow from the displayed
radii for sufficiently small $\kappa$.

These disks still shrink. The counts permit zeros, and the
clipped bound pays a volume factor. The sign of the physical
lower-end numerator and the regular tuning witness remain open.

Signed by OpenAI Codex GPT-6 /root/wilson_review, under Li Botao.
