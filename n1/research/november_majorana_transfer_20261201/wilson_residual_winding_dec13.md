# Wilson winding through singular sectors at the residual edge

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana
C14 and C18 at the B08 interface. Human operator Li Botao.
OpenAI Codex GPT-6 /root, analysis and exact diagnostics.
13 December 2026, Los Angeles. Input main
**e5ee1838c405d909faaca2b7bbe1d19eccd61a8a**.

## 1. The full seam differences

Use [exterior restoration (1)–(5)](wilson_defect_exterior_dec13.md)
**0c714bb29691da2bb622e73988fe60d271efcd0e**
with fixed $0<c<c'<\alpha_*=2G_0+4I_W$, $b=m+cg^2>0$,
$m\le m_1$, $a=\log(1+b)$, $q=e^{-aN}$,
$D=2/d$, $d=(c'-c)g^2$, $|z-m|\le d/4$.
For $N^3 q\le1/1000$ and all sufficiently large $N$,
take any of the sixteen spin sign choices $\eta,\xi$.
Then

$$
 \boxed{\displaystyle
  \int |p_\eta(z)-p_\xi(z)|\,d\mu_{\rm g}
              \le C N^3 q\int_G |p_\xi(z)|\,d\mu_{\rm g}.}           \tag{1}
$$

Here $G$ is the common event that no box is bad.
For $2h$ arbitrary ordered unit rows supported in a
product of cyclic intervals each of endpoint diameter
at most $s\le N-3$, take common frames there with seams
outside. For the same lists on both sides,

$$
 \boxed{\begin{aligned}
 &\int\sup_{\rm lists}|J_{2h}^\eta(z)-J_{2h}^\xi(z)|\,d\mu_{\rm g}\\
 &\quad\le C D^h\left(N^3 q+
          \binom{2h}{2}D e^{-a(N-s-2)}\right)
                           \int_G |p_\xi(z)|\,d\mu_{\rm g}.
 \end{aligned}}                                                      \tag{2}
$$

Both hold for the **original unshifted** polynomials,
including the complementary sectors. At $z=m$ the same
bounds, with another fixed $C$, hold with each polynomial
divided by its own $Z_\eta(m)$ or $Z_\xi(m)$ and the
integral on the right replaced by one.

## 2. One sign and the shifted vacuum

Fix the exact bad set $S$ with $n_S$ sites, the projection
$P_S$ and shift $h_0=c'g^2$ of [the sector comparison (1)–(4)](wilson_defect_cost_dec13.md)
**ddf655349c3d4c094d74a606e9473ce096e3d07a**.
First let $\eta,\xi$ differ by just one axis sign.
At complex mass $z$ use $M(w)$ for the shifted Dirac
matrix with forward seam factor $w$ on this axis and
backward factor $w^{-1}$. By the [weighted inverse §3](wilson_residual_inverse_dec13.md)
**6d453ad30ab30b8d115e12e9153796c43f855654**
it is invertible for $q\le |w|\le q^{-1}$.
Indeed distribute the modulus by diagonal similarity,
leaving a unit scalar seam phase. The change of the hops
has norm at most $b$, with $d/4$ still available for
the complex mass displacement. The same similarity
commutes with $P_S$.

The [single-axis Laurent argument §2](wilson_shifted_winding_dec13.md)
**c8815192cf1f7bee3da09a3f96e0fa79f205287f**
applies at this complex mass. Transposition keeps
both site scalars, and the two seam ranks are at most
$6N^3$. Thus $\det M(w)$ is reciprocal and factors
into at most $6N^3$ pairs $(1-u w)(1-u/w)$ with
$|u|\le q$, times a nonzero constant. At the two
real signs its square-root ratio is a product of
$(1-u)/(1+u)$ or their inverses up to sign.
The log of the indicated product from the power
series has modulus at most
$6N^3\log((1+q)/(1-q))\le24N^3 q$. Thus the ratio
is in one of two disjoint disks about $\pm1$ of radius
$48 N^3 q$. At real $z=m$ both shifted Pfaffians are
positive. Continuity on the mass disk, with neither
zero anywhere there, selects the disk about $+1$,

$$
            |p_{\eta,S}(z)/p_{\xi,S}(z)-1|\le48 N^3 q .             \tag{3}
$$

Only determinants are used at general seam factors.
Telescoping at most four changes gives ratios bounded
by two in either direction for every pair of shifted
vacua on this same field.

## 3. Removing the shift in the vacuum difference

Restore the site shift by replacing $M(w)$ with
$M(w)-t h_0P_S$. For $|t|\le2$ let

$$
  \Delta(w,t)=\det(1-t h_0 P_S M(w)^{-1}P_S)
$$

on the projected space. It is analytic in $w$ on the
annulus above, including a neighborhood of its boundary.
Compute the determinant after the same diagonal similarity.
The compressed trace norm in residual inverse (2)
therefore gives

$$
          |\Delta(w,t)|\le e^M,\qquad M=C_1g n_S                     \tag{4}
$$

with $C_1$ fixed, enlarged also to cover the one-sided
trace estimates of exterior restoration §3. Cauchy on
the outer and inner circles bounds each Laurent coefficient
of order $j\ne0$ by $q^{|j|}e^M$. Hence

$$
             |\Delta(1,t)-\Delta(-1,t)|
                           \le 4q e^M/(1-q).
$$

For $\nu=\eta,\xi$ write $\Delta_\nu(t)$ for the
corresponding sign value, and $p_\nu(t)$ temporarily
for the Pfaffian with the remaining site shift
$(1-t)h_0P_S$ at mass $z$. In particular
$p_\nu(0)=p_{\nu,S}(z)$ and
$p_\nu(t)^2=p_\nu(0)^2\Delta_\nu(t)$.
Using (3)–(4) we obtain on $|t|\le2$

$$
       |p_\eta(t)^2-p_\xi(t)^2|
                     \le C N^3q e^M |p_\xi(0)|^2 .                  \tag{5}
$$

Set $\Gamma(t)=(p_\eta(t)+p_\xi(t))/(p_\eta(0)+p_\xi(0))$.
It is polynomial with $\Gamma(0)=1$ and
$|\Gamma|\le C e^{M/2}$ by (3)–(4). Consequently

$$
   |\Gamma(t)[p_\eta(t)-p_\xi(t)]|
                      \le C N^3 q e^M |p_\xi(0)|.
$$

Apply the polynomial division estimate (2) of exterior
restoration at $t=1$, with divisor $\Gamma$. This bounds
the unshifted difference by $C N^3 q e^{C_2 g n_S}|p_\xi(0)|$.
In particular this step did not take a square root of
an unshifted determinant ratio at a singular field.

## 4. Smeared sources in common frames

Move the changed seam to a bond with both ends at
distance at least $\lfloor(N-s-1)/2\rfloor$ from
the support interval in that axis. Moving a seam
through the complementary interval acts by site signs
equal to one on support, preserving the Berezin
orientation and the site shifts. In these frames let
$G_{\nu,t}$ be the Wick contractions at the two signs
where both determinants are nonzero. Set
$Q_\nu=e^M/|\Delta_\nu(t)|\ge1$. By exterior restoration
(4) each weighted $k$th exterior norm is at most
$Q_\nu D^k$. The resolvent identity between the two
contractions inserts the seam difference of norm at
most two between two inverses, with the charge matrix
unitary and site diagonal. Weight each leg between
support and seam by its own distance function. On
compression to the support the contraction difference
has norm at most

$$
               2 Q_\eta Q_\xi D^2 e^{-a(N-s-2)} .                    \tag{6}
$$

Interpolate linearly between the two compressed
contractions. Every intermediate one is an isometric
compression of the direct sum, using square roots of
the two convex weights. Its $k$th exterior norm is at
most $Q_\eta Q_\xi D^k$ by the same direct-sum splitting
as in exterior restoration §4. Denote the Wick
Pfaffians on the list by $W_{\nu,t}$. Differentiating
the interpolation and using (6) once gives for $h>0$

$$
       |W_{\eta,t}-W_{\xi,t}|
       \le 2\binom{2h}{2}(Q_\eta Q_\xi)^{3/2}
                     D^{h+1} e^{-a(N-s-2)} .
$$

For $h=0$ this difference vanishes. We also have
$|W_{\eta,t}|\le Q_\eta^{1/2}D^h$. Split the unnormalized
source difference $f(t)$ as
$(p_\eta(t)-p_\xi(t)) W_{\eta,t}
                 +p_\xi(t)(W_{\eta,t}-W_{\xi,t})$.
Multiply by the polynomial

$$
             B(t)=\Gamma(t)\Delta_\eta(t)^2\Delta_\xi(t)^2 .
$$

Then $B(0)=1$, $|B|\le C e^{5M}$. All negative
determinant powers are canceled in the bound, giving

$$
 |B(t) f(t)|\le C e^{6M}|p_\xi(0)|D^h
      \left(N^3q+\binom{2h}{2}D e^{-a(N-s-2)}\right).
$$

For instance $|\Delta_\eta\Delta_\xi|^2
(Q_\eta Q_\xi)^{3/2}\le e^{4M}$.
The estimate extends by polynomial continuity to the
entire disk. Again use exterior restoration (2) to
remove $B$ at $t=1$, costing at most $C e^{C_3 g n_S}$.

Take the supremum, telescope up to four seams using
(3) to compare intermediate shifted vacua, and integrate
on each $\Omega_S$. The sector estimate (1) absorbs
the entire exponential loss on the nonempty sets.
On $G$ it is one. This proves (1)–(2). At the real center
use sector estimate (2), and bound
$|Z_\eta-Z_\xi|$ by (1). In estimating the normalized
difference divide the unnormalized one by $Z_\xi$ first.
The remaining term costs at most
$|Z_\eta-Z_\xi|/Z_\xi$ times the normalized absolute
source bound $2D^h$ from exterior restoration.
This proves the real normalized assertions.

[Exact checks](check_wilson_residual_winding_dec13.py)
test the annulus algebra, polynomial multipliers, seam
placement and distance costs. The comparison alone
does not give a lower bound on odd thermal probabilities.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
