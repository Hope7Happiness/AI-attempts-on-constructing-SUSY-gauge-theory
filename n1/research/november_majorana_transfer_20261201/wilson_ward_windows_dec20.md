# Subextensive loss on every inverse polynomial Wilson mass interval

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana
C14 and C18 at B08 and D01. Human operator Li Botao.
OpenAI Codex GPT-6 /root, analysis and exact checks.
20 December 2026, UTC. Input main
**e8fa68d6d2d2de7153ab5a35c53cb42816e5c5d6**.

## 1. Physical quantities and conclusion

Use [the construction manifest](../cliff40_20261126/15/b08_bv_current_defect_20261201/construction_manifest.json)
**a220d46f9b2b9331fda57c727d194036b121e7f4**
and [the original hopping polynomials §1](wilson_hopping_arc_dec13.md)
**d1dcefa1c7fd8e76c784ec2fb97879cf683d0250**.
Keep $3\mid N$, $N\ge36$, $V=N^4$, $t=N/3$,
$\beta=4/g^2=4\log N$, periodic gauge and spatial spin,
antiperiodic temporal spin and the original signed Majorana
Pfaffian with negative exponent and division by $\operatorname{Pf}(C)$.
Use the point probe, complete spatial sink, both clover orders,
unit centered time difference and both independent full
integrations in each physical determinant. Write $Q$ for each
of the mass polynomials in this table, $d$ for additive degree,
$b$ for the number of vacuum factors and prime for the original
additive mass derivative.

| $Q$ | $d$ | $b$ |
|---|---:|---:|
| $Z_N$ | $6V$ | 1 |
| $P$ | $12V-2t$ | 2 |
| $\widehat\delta$ | $12V-2t-1$ | 2 |
| $P'\widehat\delta-P\widehat\delta'$ | $24V-4t-2$ | 4 |

For $s=\beta^{-501/2000}$ and $M=Vs^4=V\beta^{-501/500}$
we prove for all sufficiently large required $N$,

$$
 \boxed{\#\{m\in\mathbb C: |m|\le s,\ Q(m)=0\}\le C M,\qquad
             M\log N=\tfrac14 V\beta^{-1/500}.}                     \tag{1}
$$

The count is with multiplicity. Let $I\subset[-s,s]$ be any
real mass interval of length $w>0$ and $0<\alpha<1$. For a
set of centers in $I$ of length at least $(1-\alpha)w$,
each of the following four physical functions $Y$,

$$
       P/Z_N^2,\quad \widehat\delta/Z_N^2,\quad
       P/\widehat\delta,\quad (P/\widehat\delta)',
$$

is nonzero and finite on the common complex additive disk about
$m$ of radius $r=c\alpha w/M$, with

$$
 \boxed{\begin{aligned}
  |\log |Y(m)||&\le C M(1+\log(2s/(\alpha w))),\\
  |Y(m+z)/Y(m)-1|&\le 1/2,\qquad |z|\le r.
 \end{aligned}}                                                       \tag{2}
$$

In particular for fixed $A>0$ and $\alpha w\ge N^{-A}$ the
log cost is at most $C_A V\beta^{-1/500}=o(V)$.
This holds at arbitrarily prescribed polynomial resolutions,
including around $-\alpha_*g^2$ with the coefficient of
[one-loop exclusion §1](wilson_one_loop_exclusion_dec13.md)
**8356333b95a52ba2c8135ff5ea0c855ca514ebca**.
The [previous estimate (1)–(2)](wilson_physical_zeros_dec13.md)
**a6127a132fae6b6387bef27eb4f6926b3a3332fa** at its smallest
radius had $M\log N=V\beta^{1/5}/4$.

## 2. Centered Jensen estimate

Write $Z_{\rm g}$ for the pure gauge integral, $p_{\rm f}$
for the free Pfaffian and use the analytic center $h$, contour
$\zeta$, $\rho$, $\ell$, $\varepsilon$ and field set $\Omega$ of
[centered hopping (1)–(2)](wilson_ward_hopping_dec20.md)
**92b1047aeabbebb4bf478a1c5660b1fe7f6c526a** at
**6e39617d2c13e5aad5fba392f85aa028d58cedb5**.
Throughout that estimate $P_m(U)$ on a ray means evaluation of
the same fixed-field mass polynomial at $m=4/z-4$, with the
ratio continued to $z=0$. Fix $B=2$ there. For $z=4/(4+m)$ use the reversed function

$$
        F_Q(z)=(4/z)^{6bV-d}
             \frac{Q(4/z-4)}{Z_{\rm g}^b p_{\rm f}(4/z-4)^b}
                         e^{-b h(z)} .
$$

It is holomorphic on the unit disk and
$\log|F_Q(0)|\ge-CN$ by the original leading coefficients
since $h(0)=0$. We claim

$$
 \int_{-\pi}^\pi \log^+|F_Q(\zeta(\rho e^{{\rm i}\theta}))|
             \frac{d\theta}{2\pi}\le C V\beta^{-1-51/200}\ell^{10}.  \tag{3}
$$

On the boundary $|z|\ge(1-\varepsilon/2)\rho$, so the reversal
has log cost $O(N)$. A field coefficient of $2k$ unit rows is
bounded in modulus by $|P_m|(4(1-|z|))^{-k}$ by the complementary
skew product and the hopping contraction. The original readouts
have at most polynomial total row cost. An additive derivative
inserts one further pair with total cost $C V$, by differentiating
the original exponent. Thus on $\Omega$ the positive log after
centering is bounded by $C N$ plus $b$ times the common pointwise
log error of centered hopping (1).

For the complement put $E=S_W/4$ and $d_z=1-|z|$.
On **all** fields we have

$$
 \left|\log(P_m/p_{\rm f}(m))\right|
                   \le C(1+E)\ell^2 d_z^{-4\varepsilon}.           \tag{4}
$$

Indeed the hopping disk §3 proof of its (4) bounds the complex
log derivative in modulus before radial integration. The only
long-distance cutoff there is the tail beyond $N/3-1$,
bounded even after $C V^2 d_z^{-2}$ by the power
$|z|^{\lfloor N/3\rfloor-1}$ also for $d_z\ge s/4$ here.
Its free grid estimate requires only $d_z\ge1/N$.
Use $\phi/d_z\le C d_z^{-\varepsilon}$ from centered hopping.
As $\log\mathbb E_{\rm g}\exp(\beta E/2)\le9V\log 2$,
concavity bounds the log second moment of the modulus of
$(P_m/p_{\rm f})e^{-h(z)}$ by $C V\ell^2 s^{-4\varepsilon}/\beta$,
including $|h(z)|$ by expectation in (4). This is
$o(V\beta^{-4/5})$. Cauchy–Schwarz absorbs the exceptional
probability in each original integration, including the
polynomial row costs. No sign restriction was introduced.
The angular integral of the common error proves (3).

By Jensen centered at zero on the $w$-disk, the integral of
the negative part of $\log|F_Q\circ\zeta|$ is at most (3)
plus $C N$. Boundary zeros have integrable log by factoring
locally. At $\theta=0$ the ratio $(4/z-4)/s$ tends to $5/4$,
and on $|\theta|\le c_0s$ the mass has $|m-s|\le s/2$
for small fixed $c_0$ and large $N$ by bounded derivatives.
At some such point $m_0$, possibly different for each polynomial,

$$
 \log\left|\frac{Q(m_0)}
 {Z_{\rm g}^b p_{\rm f}(m_0)^b e^{b h(4/(4+m_0))}}\right|
 \ge -C N-C V\beta^{-1-51/200}\ell^{10}/s\ge -C' M.                 \tag{5}
$$

The power comparison is $1+51/200-5(501/2000)=1/400>0$.

## 3. A common entire comparison through the mass origin

Write $f_s$ for the degree-four Taylor polynomial of
$\log p_{\rm f}$ at mass $s$, $h_s=h(4/(4+s))$, and
$C_m(s)$ for the product of singular values of $D_W(m)$,
once per skew pair, each raised to at least $s$. The constant
$h_s$ is real by positivity at positive mass. We prove for any
fixed $p\ge1$,

$$
  \log\mathbb E_{\rm g}
    \left[\sup_{|m|\le32s}
       (C_m(s)e^{-\operatorname{Re} f_s(m)-h_s})^p\right]\le C_p M.   \tag{6}
$$

On $\Omega$ use [smoothed transport (1)–(2)](wilson_smoothed_transport_dec13.md)
**56b8bcd110ac5a454d97577885003321cd1de5c7**.
At positive $a\in[s,3s/2]$ the fieldwise derivative of
$\log(P_a/p_{\rm f}(a))$ costs at most
$C V(\beta^{-1}+\beta^{-8/5}/s)$ by the gap $a$, choosing
the spin chirality for the trace test. At $s$,
with $G=D_W(s)^{-1}$ and $K_u$ the full singular count
through $u$, the dyadic estimate gives

$$
 K_{34s}+s^5\operatorname{Tr}|G|^5
      \le C V(s^4+\beta^{-8/5})\le C'M .
$$

Indeed for the moment sum $2^{-5j}$ times the count through
$2^{j+1}s$ for each integer $j\ge0$. The free estimate follows
from the thermal grid. Therefore the proof of physical zeros
§2 gives on $\Omega$, for $|m|\le32s$,

$$
 \log C_m(s)\le\log P_s+\operatorname{Re} f_s(m)-f_s(s)+C M.         \tag{7}
$$

For precision, fill the deficient skew pairs at $m$, at rank
cost at most $K_{34s}$ and norm at most $s$. In the determinant
ratio to mass $s$ the perturbation times $G$ has norm at most
$34$. After the quartic trace terms the log upper remainder
costs its fifth singular moment, at most $34^5s^5\operatorname{Tr}|G|^5$
times a constant. Removing the filling in the polynomial costs
$C K_{34s}$ by telescoping. At $a=s(1+j/8)$, $0\le j\le4$,
use the unfilled two-sided series with remainder $C M$.
Subtract the free series. The change in log ratio from $s$
to any of these nodes costs at most
$C V(s/\beta+\beta^{-8/5})\le C'M$ by the fieldwise derivative.
The trace coefficients are real by chirality Hermiticity.
Interpolation on the fixed scaled disk gives (7).
On $|m-s|\le s/2$ the unfilled complex log series also has
absolute remainder $C M$. Thus

$$
 \left|\log(P_m/p_{\rm f}(m))-\log(P_s/p_{\rm f}(s))\right|
       +|\log p_{\rm f}(m)- f_s(m)|\le C M                           \tag{8}
$$

on $\Omega$ there, using continuation from the positive center.
On arbitrary fields the small disk log ratios cost at most
$C V\ell$ by hopping contraction, since $\operatorname{Re}m\ge s/2$.
Taking expectation in (8) for the first term gives
$|h(4/(4+m))-h_s|\le C'M$ on the small disk.

The second line of centered hopping (1) at $s$ turns (7)
into the upper bound in (6) on $\Omega$ since
$V\beta^{-11/10}\le M$. On its complement use the all-field
physical zeros (3),
$\log C_m(s)-\operatorname{Re} f_s(m)
 \le C[Vs^4+(1+E)\ell^2]$.
The argument there uses the transported determinant at floor
$s^2$, $Ns^2\to\infty$, and the count at heights from $s$
to one. The old lower restriction on $s$ was needed to pay
the energy moment by $Vs^4$ **after** that bound.
Here its log moment at fixed power $2p$, including $|h_s|$
by (4) on the positive ray, costs at most
$C_p V(s^4+\ell^2/\beta)=o(V\beta^{-4/5})$.
Cauchy–Schwarz proves (6).

These bounds use the actual gauge integral. In particular at any
field and any complex mass, the undivided original coefficient
of $2k$ unit rows has modulus at most $s^{-k}C_m(s)$,
$0\le k\le6V$, by the complementary skew product including
null pairs. The exponent $k$ here is retained.

## 4. Factoring all four polynomials

Define the centered entire function
$Q(m)/(Z_{\rm g}^b e^{b(f_s(m)+h_s)})$ for each row of
the table. By (6) its log modulus on $|m|\le32s$ is at most
$C M$, with the same insertions and fixed polynomial costs
as in §2. By (5) and (8) it is at least $-C M$ at $m_0$.
Jensen about $m_0$ on a radius between $24s$ and $25s$
therefore bounds the zero count through radius $12s$ by
$C M$ since each zero costs at least $\log 2$. This proves (1).

As in physical zeros (8), take a radius between $10s$ and $12s$
avoiding boundary zeros and divide by its disk Blaschke factors.
The harmonic log of the quotient is bounded above by $C M$
and below at the center by $-C M$. Harnack and the interior
gradient bound applied to the difference from the upper bound,
then replacing each denominator by $32s$, give on $|m|\le4s$

$$
 \frac{Q(m)}{Z_{\rm g}^b e^{b(f_s(m)+h_s)}}=
    e^{G_Q(m)}\prod_{\nu\ {\rm listed\ zeros}}
                         \frac{m-m_\nu}{32s},\qquad
 |\operatorname{Re}G_Q|+s|G_Q'|\le C M.                             \tag{9}
$$

Indeed the new denominators cost bounded log modulus and
log derivative at most $C/s$ per zero since
$|m-m_0|\le11s/2$. All lists retain multiplicity.

Use [the relative mass response §§1–2](../joint65_20261211/wilson_ward_response_dec12.md)
**23fa2f9c68f09924072175fad3be96b027509e95**, whose covering
and reciprocal estimates there only need (9) and the list
lengths. With $h=\alpha w/(32s)$ in that covering, outside the
excluded real set the $j$th distance in increasing order for
the combined list of length $n$ is at least $j\alpha w/(96n)$.
For each individual list, on the common set of length at least
$(1-\alpha)w$, the absolute signed reciprocal sum is at most
$C M/(\alpha w)$ and the sum of squared reciprocal moduli
at most $C(M/(\alpha w))^2$. Empty lists require no exclusion.
Using $n!\ge(n/e)^n$ proves the log bound for each centered
function. The first reciprocal sum bounds the linear log change
of each product on the stated disk by $C c$, and the second
bounds the remaining log change by $C c^2$ for $c$ small.
The analytic factor costs $C c$ by (9). All centered functions
thus stay within a factor $e^{C c}$ in modulus there, with the
complex log change bounded by $C c$. The common exponential
and gauge powers cancel in all four ratios, including the fourth
polynomial divided by $\widehat\delta^2$. Decrease $c$ to obtain
(2). This also gives the same lower log bound for each centered
function throughout each disk.

## 5. Excluding rare fields and locating zeros

Let $0\le\Phi\le1$ be any mass-independent gauge multiplier with
$\mathbb P_{\rm g}(\Phi\ne1)\le e^{-D}$. Insert it in **each**
original integration, writing the resulting polynomial $Q_\Phi$.
By (6) at power two, Cauchy–Schwarz and telescoping the products,

$$
  \sup_{|m|\le4s}
    \frac{|Q_\Phi(m)-Q(m)|}
         {Z_{\rm g}^b e^{b(\operatorname{Re} f_s(m)+h_s)}}
                  \le \exp(-D/2+C M).                               \tag{10}
$$

No symmetry of $\Phi$ is needed. Its mass independence keeps
the derivative products exact. If $D\ge C_0 M(1+\log(2s/(\alpha w)))$
for sufficiently large $C_0$, all the disks in (2) satisfy
$|Q_\Phi/Q-1|\le e^{-D/4}$ by (9)–(10). In particular for any
fixed $A,\eta>0$, $\alpha w\ge N^{-A}$ and $D\ge\eta V$
this holds eventually. The signs of the four real polynomials
and hence of the original real quotients and their stated
response are unchanged on the selected centers. The same
centers work for every such multiplier.

In fact every zero of either $Q_\Phi$ or $Q$ inside $|m|\le s$
can be matched, respecting multiplicities there and allowing
partners outside that disk, within distance

$$
                      s\exp(-c_0 D/M)                               \tag{11}
$$

when $D/M$ is sufficiently large. To see this, apply the
complex product covering of physical zeros §4 with
$h=e^{-2c_0 D/M}$, for sufficiently small $c_0$.
Outside disks of total radius at most $hs$ in the plane,
the log modulus in (9) is at least $-CM(1+\log(1/h))$
on $|m|\le2s$, by the same ordered-distance bound.
Thus (10) is strictly smaller than the original modulus
in those units. Enlarge disks by a factor between one and
two, then merge intersecting closed disks into enclosing
disks of at most the summed radii, until disjoint. The final
boundaries avoid the original exceptional disks. Every final
disk meeting $|m|\le s$ lies within $|m|\le2s$.
Rouché gives equal counts on it, and its diameter is at most
$4hs\le s e^{-c_0 D/M}$. This proves (11) separately for each
polynomial. At $D=\eta V$ the distance is smaller than every
fixed inverse power of $N$. The pairing need not preserve real
roots or coincidences between different polynomials.

## 6. Actual regular masses

For $w\ge N^{-A}$ use (2) on the middle half of $I$ with
$\alpha=1/2$. For every sufficiently large $N$, a rational
mesh of spacing $N^{-\lceil A\rceil-5}$ has a point in a
selected disk still inside $I$, since $r\ge c w/(4M)$
and $M\le N^4$. The four quantities and the four centered
functions at this point satisfy the same log bounds with
enlarged constants. The relative signs under deletion hold
there as well. For example take the interval of length $1/N$
about $-\alpha_*g^2$, eventually inside the physical cap and
$[-s,s]$. Every sufficiently large required $N$ has a regular
mass in this interval with denominator dividing $N^6$.
This is independent of any sign assumption.

A selection throughout the required cutoffs can avoid using an
unknown threshold for the estimates. For all $N$ search the
open physical cap at $55V$ distinct rational interior points
for simultaneous nonvanishing of the four polynomials. Their
total degree is less than $54V$ and they are nonzero polynomials
by [the all-cutoff leading terms (1) and cited (5)](../joint65_20261211/wilson_leading_pressure_dec12.md)
**eb1b7d0b5a1bfb6837f438c7bf87ab340066fe82**.
An open subinterval can
equally be used for these points. For a prescribed computable
interval of length at least $N^{-A}$ inside the cap and $[-s,s]$,
the sharper asymptotic selection can use that mesh and the
strict tests
$e^{-V\beta^{-1/1000}}<|Y|<e^{V\beta^{-1/1000}}$
for all four $Y$. They hold with slack eventually. On any
given finite mesh the integrals can be enclosed to arbitrary
precision by compact quadrature, using the original polynomials
in fundamental link coordinates times the known Wilson density
and product Haar on three-spheres. For instance polar angles
with their sine Jacobians on the compact angular boxes give
computable uniform derivative bounds at each fixed $N$.
Use simultaneous refinement for strict tests. For the one-loop
center the defining integral is computable by excising a ball
of radius $u$ about zero at error $C u^2$, since
$\hat q^2$ and the Wilson symbol denominator there have explicit
quadratic lower bounds from the sine inequalities.

More explicitly, to cover small and large cutoffs in one procedure
for this example, search both the $55V$ points of the cap and
the $N^{-6}$ mesh in its interior. Use the latter only within the
open $1/N$ interval. At each mesh point use an absolute enclosure
of the center to $N^{-8}$ to certify inclusion, and enclose each
real polynomial there to absolute error $e^{-V^2}$. Accept any
mesh point passing the strict ratio tests by these enclosures,
giving it priority. The selected disk in the middle half has
a mesh point certified inside eventually. Its four polynomial
moduli are at least $e^{-C V(1+\beta)}$ by (9) and the disk
bounds. Indeed $Z_{\rm g}\ge e^{-12\beta V}$, $|h_s|$ is bounded
by (4) in expectation, and $|f_s(m)|\le C V(1+|\log s|)$ by
the free gap at $s$ and $|m-s|\le2s$. Thus the stated absolute
precision suffices there eventually, even for both denominator
powers. If no such point passes, take the first certified
simultaneous nonzero point in the $55V$ search, refining all
of them together until one passes. This fallback terminates for
every $N$ and is needed only for a finite prefix. No efficiency
claim is made.

Neither nonvanishing nor (11) proves a negative lower signal
or $N|P/\widehat\delta|\to0$. In particular, the existence of
these regular masses does not settle the tuning requirement.

[Exact checks](check_wilson_ward_windows_dec20.py) test the
threshold powers, centered polynomial factors, mesh, deletion
and multiplicity bounds.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
