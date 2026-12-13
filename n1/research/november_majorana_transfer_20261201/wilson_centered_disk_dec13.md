# A larger complex mass disk for the full normalized Wilson source array

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana
C14 and C18 at the B08 interface. Human operator Li Botao.
OpenAI Codex GPT-6 /root, analysis and exact diagnostics.
13 December 2026, Los Angeles. Input main
**35acdbb7e3b8adbaa034f16573adc366e185650c**.

## 1. Uniform radius and all derivatives

The [complex-mass proposal by Li Botao and ChatGPT GPT-6.2](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270#issuecomment-7670618548)
uses polynomial absorption and a weighted resolvent on the
real good event. We verify the submitted radius in §2.
Centering the gauge densities by a common scalar exponential
allows an enlargement by a factor of order $\beta^{5/3}$.

Use [the full exterior coefficients (1)–(4)](wilson_exterior_edge_dec13.md)
**f3d78af4382a42ef9dcbe48d0dbc83b989024a2d**.
Thus $V=N^4$, $n=6V$, $\beta=4/g^2$ with $\beta/\log N$
in a fixed compact positive interval. Use every sufficiently
large integer $N$, periodic links and any real spin signs
$\eta$, in particular periodic space and antiperiodic
gluino time. Fix $0<c<c'<1/320$ and a real mass satisfying

$$
 |m|\le1/2592,\qquad b=m+c g^2>0,\qquad
 a=\log(1+b),\qquad D=1/[(c'-c)g^2].
$$

Write $p_\eta(z)$ for the original Wilson–Majorana
Pfaffian at complex additive mass $z$, negative exponent
and division by $\operatorname{Pf}(C)$, and
$Z_\eta(z)=\int p_\eta(z)\,d\mu_{\rm g}$ for its full
gauge integral. For $0\le h\le n$ use the undivided
ordered coefficient $J_{2h}^\eta(z)$ of $2h$ unit rows,
with $J_0^\eta=p_\eta$. For arbitrary lists set $H=1$.
For two odd lists of lengths $l,2h-l$ at cyclic axis
separation at least $s$ set $H=l(2h-l)e^{-as}$.
The supremum below is over the corresponding family of
lists, in any prescribed order. Rows may be measurable
functions of all links, held fixed under differentiation.

There is $\kappa>0$ independent of $N,m,\eta,h,l,s$
such that with $d=\kappa\beta^{2/3}/V$,

$$
 \boxed{\begin{aligned}
 Z_\eta(z)&\ne0 &&(|z-m|\le d),\\
 \int\sup_{\rm lists}
  \left|\frac{J_{2h}^\eta(z)}{Z_\eta(z)}\right|d\mu_{\rm g}
      &\le4 H(2D)^h &&(|z-m|\le d),\\
 \int\sup_{\rm lists}\left|
   \partial_m^j\frac{J_{2h}^\eta(m)}{Z_\eta(m)}\right|d\mu_{\rm g}
      &\le4j!d^{-j}H(2D)^h &&(j=0,1,\ldots).
 \end{aligned}}                                                       \tag{1}
$$

The last bound includes every derivative of the original
vacuum denominator. The integral controls arbitrary
mass-independent gauge spectators of modulus at most
one. In particular for fixed $j,h$, if $m\ge-c_0g^2$
with $0<c_0<c$ and $s/(\log N)^2\to\infty$, the last
bound for separated odd lists is smaller than every
fixed inverse power of $N$ eventually. Indeed $as$ then
dominates $\log N$, while the log cost of all other terms
is $O_{j,h}(\log N)$.

## 2. Analytic comparison before centering

Use the free-box event $G$ at $c'$ of the exterior
estimate. For every complex polynomial array of degree
at most four per link in the original real quaternion
coordinates, and every fixed seminorm of that array,
the complementary integral of its seminorm is at most
$\varepsilon=N^4 e^{-b_{c'}/g^4}$ times the complete
seminorm integral. Here $b_{c'}>0$ is fixed. This holds
also for differences with complex scalar coefficients,
by the supporting linear functional argument there.
The seminorm taking the supremum over unit lists of a
prescribed support class is fixed even when the optimizing
list depends on the field. Every array used in this
absorption is taken **before** evaluating any such list.

On $G$ the Dirac matrix has real part at least
$(b+D^{-1})1$ at $m$. The weighted conjugations of
exterior (4) consume at most $b$. Thus for $|z-m|\le1/(2D)$,
the weighted and unweighted inverses have norm at most
$2D$ by the Neumann series. The cross compression costs
at most $2D e^{-as}$. The full contraction is complex
skew and the Gram determinant argument of exterior §3
still applies. For separate odd lists multiply the two
off-diagonal blocks by the same scalar in $[0,1]$.
This interpolates between two contractions of norm at
most $2D$, since block erasure is the average with its
sign conjugate. At zero the ordered Pfaffian vanishes.
Each derivative term uses one cross contraction and
$h-1$ remaining pairs. For $s=0$ use the unrestricted
bound. Consequently on $G$,

$$
             \sup_{\rm lists}|J_{2h}^\eta(z)|
                         \le |p_\eta(z)| H(2D)^h .                  \tag{2}
$$

There $p_\eta(m)>0$ by continuation from large positive
mass. Also $\int |p_\eta(m)|d\mu_{\rm g}\le
Z_\eta(m)/(1-2\varepsilon)$ by absorption at real mass.
The fieldwise log derivative in this disk is
$\operatorname{Tr}D_W^\eta(z)^{-1}/2$, of modulus at
most $2nD$. At $|z-m|\le1/(32 nD)$ integration on the
segment gives

$$
  |p_\eta(z)/p_\eta(m)-1|
     \le e^{1/16}-1<1/15\qquad\text{on }G.
$$

Absorb the difference itself. For $\varepsilon\le1/8$,
the full integral of its modulus is at most
$Z_\eta(m)/[15(1-\varepsilon)(1-2\varepsilon)]
\le2Z_\eta(m)/15$. Thus $|Z_\eta(z)|\ge13Z_\eta(m)/15$.
Absorbing (2) on the left gives at this radius the second
line of (1) since
$16/[13(1-\varepsilon)(1-2\varepsilon)]<4$.
This verifies the submitted disk. No field inverse has
been used on $G^c$.

## 3. A sufficient two-sided pressure test

Let $Z_1$ denote the physical thermal partition. Suppose
a positive $r$ and real $\gamma$ satisfy

$$
 \begin{aligned}
     2D r&\le1,\qquad 2nD^2r^2\le1,\\
     \log Z_1(m\pm r)-\log Z_1(m)\mp\gamma r&\le1.
 \end{aligned}                                                       \tag{3}
$$

Under this test we claim (1) with $d=r/2048$.
In its proof we need the real comparisons only at the
three masses $x=m,m\pm r$. On $G$ the common kinetic
bound at coefficient $c'$ gives
$\operatorname{Re}D_W^\eta(x)\ge (b+1/(2D))1$.
It holds with unit complex seam phases by the box
argument of [shifted winding §§2–3](wilson_shifted_winding_dec13.md)
**c8815192cf1f7bee3da09a3f96e0fa79f205287f**.
Hence its Laurent annulus proof with lower bound $1/(2D)$
gives $|\log(p_\eta(x)/p_1(x))|
\le96N^3(1+1/(2D))^{-N}=o(1)$ there.
The proof only needs that kinetic lower bound, so the
two neighboring real masses may lie just beyond the
original cap. Real absorption for each of the two
orientations gives

$$
  \int_G p_\eta(x)d\mu_{\rm g}=(1+o(1))Z_1(x),
       \qquad Z_\eta(x)=(1+o(1))Z_1(x).
$$

For example, $\int_{G^c}|p_\eta(x)|d\mu_{\rm g}
\le\varepsilon\int_G p_\eta(x)d\mu_{\rm g}/(1-\varepsilon)$,
and similarly for $p_1$. These errors are uniform.

On $G$ put $Y=\partial_m\log p_\eta(m)-\gamma$, real.
Write $w=z-m$. The analytic log equal to zero at $w=0$
satisfies

$$
 \log\left(e^{-\gamma w}\frac{p_\eta(m+w)}{p_\eta(m)}\right)
      =w Y+E(w),\qquad
 |E(w)|\le 2nD^2 |w|^2\le |w/r|^2\quad (|w|\le r).                \tag{4}
$$

Indeed the second derivative is
$-\operatorname{Tr}(D_W^\eta(m+w)^{-2})/2$ and the
inverse has norm at most $2D$. Apply (4) at the two
real displacements and integrate the positive
Pfaffians there. By (3),

$$
 \frac1{Z_\eta(m)}\int_G p_\eta(m)e^{r|Y|}d\mu_{\rm g}
 \le\frac{e}{Z_\eta(m)}
  \sum_{\epsilon=\pm1\ {\rm sides}} e^{-\epsilon\gamma r}
      \int_G p_\eta(m+\epsilon r)d\mu_{\rm g}
 \le 2e^2(1+o(1))\le20 .                                             \tag{5}
$$

The log on the left of (4) has modulus at most
$(1+r|Y|)/2048$ throughout $|w|\le r/2048$.
By convexity, $e^{u/2048}-1\le (e^u-1)/2048$ for
$u\ge0$. Use this and (5), then absorb the polynomial
$e^{-\gamma w}p_\eta(m+w)-p_\eta(m)$ on $G^c$. We get

$$
 \int\left|e^{-\gamma w}p_\eta(m+w)-p_\eta(m)\right|d\mu_{\rm g}
 \le\frac{20e}{2048(1-\varepsilon)}Z_\eta(m)
      <\frac18 Z_\eta(m).                                           \tag{6}
$$

In particular $|e^{-\gamma w}Z_\eta(m+w)|\ge7Z_\eta(m)/8$.
For (2) multiply both sides by $|e^{-\gamma w}|$,
and apply absorption to its left side. Its integral
after division by the centered partition is at most

$$
       \frac{8}{7(1-\varepsilon)}
          \left(\frac1{1-2\varepsilon}+\frac18\right)H(2D)^h
                    \le4H(2D)^h.
$$

The common exponential cancels exactly. Thus the bound
holds for the original normalized polynomial quotient.
Apply the scalar Cauchy formula on the boundary circle
for each fixed list, take the supremum after bounding
by the integral of absolute values, then integrate in
the links. The finite-dimensional list suprema are
measurable by compactness and continuity. This proves
the claim including every derivative in (1).

## 4. The larger disk on the entire indicated band

Let $P_{\rm f}(x)$ be the thermal identity-link
Pfaffian and take $\gamma=\partial_m\log P_{\rm f}(m)$.
Use the [full-cap slope (1)](wilson_cap_slopes_dec13.md)
**9f092de01a8e055852fca9d999021e825214418d**,
including the stated fixed enlargement of the cap.
By the chain rule from $\log(1+x)$ to $x$ and
[the thermal grid (2)](../joint65_20261211/thermal_mass_response_dec12.md)
**8ce6b397e8c87036f9fdb1c252c96a0a04980f4c**,

$$
 \left|\partial_x\log Z_1(x)-\partial_x\log P_{\rm f}(x)\right|
    \le C V\beta^{-2/3},\qquad
 \left|\partial_x^2\log P_{\rm f}(x)\right|\le C V .
$$

Consequently each real difference in (3) is at most
$CV(\beta^{-2/3}r+r^2)$. Choose
$r=2048\kappa\beta^{2/3}/V$ for sufficiently small
fixed $\kappa$. This gives the required bound for large
$N$ and $2nD^2r^2=O(\beta^{10/3}/V)\to0$. Thus (3)
proves (1). The resulting disk is larger than the
submitted disk by the exact factor
$32nD\kappa\beta^{2/3}/V=48\kappa\beta^{5/3}/(c'-c)$.
The exponential in (6) matters. There is no assertion
that $Z_\eta(m+w)/Z_\eta(m)$ itself stays close to one
on the larger disk.

[Exact checks](check_wilson_centered_disk_dec13.py)
test the disk, signed absorption, two-sided moment,
normalization, all-order quotient recursion and powers.
The radius still tends to zero. Nothing here gives
the sign at the negative endpoint, the source estimate
at an interacting critical trajectory, or the existence
of that trajectory.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
