# First pressure correction at each terminal degree and prescribed gauge field

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, adjoint overlap C14 and C18.
Human operator Li Botao. OpenAI Codex GPT-6 /root, derivation
and diagnostics. 12 December 2026, Los Angeles.
Input main **8df77dd2545b8dd2a37a0cc63685adc439a09f75**.

## 1. Positive densities on an exact fiber

Use the untwisted November
[thermal half overlap with positive exponent](measure_and_chiral.md)
**1fd51842e3580d4434ec28a75565c891257b1d13**
at physical mass zero, temporal spin antiperiodic,
gauge and spatial spin periodic. Use the original
[smooth collar](gauge_weight.md)
**b48862a87ad76d1e70707bb647f582671a73238f**.
Keep $N=32b$, $b=3^i$, $V=N^4$, $\beta/\log N$ in
a fixed compact positive interval, terminal rank
$r=12\cdot32^4$ and $x_b=2/(b+1)$. Denote the original
gauge measure by $d\mu_\beta$, its total mass by $Z_{\rm g}$
and the physical vacuum integral by $Z_0$. Prescribe **all**
fundamental products $W$ on the period-32 grid.
Use the disintegration $d\mu_{\beta,W}$ of
[the sector estimate §§1–4](../joint65_20261211/overlap_saturation_dec12.md)
**18644d0a58b77a88735fb0717ff143724e6e7bf5**.
One last positive fine link on each straight terminal edge
is solved in the original order. The other links have
independent Haar probability before restoring the gauge weight.
All estimates are for sufficiently large $N$, uniformly
over every $W$ in these coordinates.

The following choices of density $B$ are treated separately.

* Each $x_b^{2j}p_{2j}^{Q_b}$ for $0\le j\le r/4$, with
  $p_{2j}^{Q_b}=[x^{2j}]p(xQ_b^TQ_b)$ from the
  [centered polynomial (1)–(2)](terminal_quadratic_response.md)
  **9fc9350c7efc6f221c0be465f6d83882d2768f81**.
  This includes $p_0=\operatorname{Pf}(CD)$.
  One may also restrict any of these densities to index zero.
* At each $\nu=4k$, $|k|\le r/8$, the complete terminal
  top $T_b$ restricted to this sector, or the purely chiral
  term $x_b^{2|k|}B_{|k|}$ on this sector of the sign
  specified in the sector estimate. At $|k|=1$ this includes
  the specified two detected quaternionic lines there, with
  the original $b^{-2}$ factor.

For a single centered coefficient take $d=2j$.
For the purely chiral readings take $d=2|k|$.
For the complete top take $d=r/2$. These are bounds
on the numbers of removed skew pairs. In the notation
of [the rough-face estimate (1)–(4)](../joint65_20261211/overlap_physical_tails_dec12.md)
**92039632f5cde84b7544a7acff655c59e5091c05**,
$X_f=\beta(1-\operatorname{tr}_{\mathbf 2}U_f/2)$,
$H_h=\sum_{f\ {\rm faces}}X_f\mathbf1_{\{X_f\ge h\}}$
and, using increasing singular values of $D$ once per
skew pair, $u=\beta^{-1}$,

$$
  C_0(u)=\prod_{i\ {\rm pairs}}\max(u,\sigma_i),\qquad
  L_d=\sum_{\substack{i>d\\{\rm pairs}}}\log^+(u/\sigma_i).
$$

Use $s=\beta^{-221/220}$. With $Z_B(W)=\int B\,d\mu_{\beta,W}$
and normalized expectation $\mathbb E_{B,W}$, we prove

$$
 \boxed{\begin{aligned}
 &\left|\log\frac{Z_B(W)}{Z_0}\right|\le C_r V s,\\
 &\log\mathbb E_{B,W}\exp(H_h/16+L_d)
                         \le C_r V(s+e^{-h/8}),\qquad h\ge0 .
 \end{aligned}}                                                       \tag{1}
$$

The loss is taken by increasing truncations at a zero
singular value. In particular with $p_0(1)$ the free
Pfaffian and $a(0)$ the overlap integral in
[the joint pressure theorem (1), (2), (6), (7)](../joint65_20261211/joint_pressure_integral_dec12.md)
**06912f0508a715ed4c2645317eab7a615b5f79be**,

$$
 \left|\frac{\beta}{V}
        \log\frac{Z_B(W)}{Z_{\rm g}p_0(1)}-a(0)\right|
                                      \le C_r\beta^{-1/220}.
$$

This identifies a common first correction. The bound on the
log ratio in (1) still grows with $V$.

## 2. Transfer of the clipped product to a prescribed field

In this proof remove the same factor $e^\beta w(1)$ per
face from all measures, so every face factor is at most one.
Every displayed ratio is unchanged. For fixed real $p\ge1$,

$$
 \frac1{Z_{\rm g}}\int
    \left(\frac{Z_{\rm g}C_0(u)}{Z_0}\right)^p
             e^{H_h/16}\,d\mu_{\beta,W}
       \le \exp[C_{r,p} V(s+e^{-h/8})].                              \tag{2}
$$

To prove it, first discard into an error the fields where
some face touching a solved bond has $w(U_f)/w(1)<e^{-V^2}$.
The mark consumes at most $1/16$ of the Wilson exponent.
Also $C_0(u)\le1$, $Z_{\rm g}\ge e^{-CV(1+\log\beta)}$
by putting each link within $\beta^{-1}$ of identity,
and $Z_0/Z_{\rm g}\ge e^{-CV}$ by the pressure theorem
and its free thermal count. Thus this part in (2) costs
at most $e^{-V^2/2}$.

On the remaining part allow every solved bond independently
to vary in a geodesic ball of radius $\rho=N^{-20}$
around its solved value. There are $4\cdot32^4$ such
bonds, hence the conditional Haar volume is at least
$e^{-C_r\log N}$. This is an integration in the ambient
fine links with all other coordinates unchanged.

Here are details controlling the collar. For its defining
bump $f=\exp(-1/t)$ at $t>0$ the derivative along a
unit-speed group curve has modulus at most
$C f|\log f|^2$ since $t$ has bounded derivative.
At zero take the continuous extension. For
$F=f(V')f(U^{-1}V')$ this gives the bound
$CF|\log F|^2$. The function $x\log^2 x$ is concave
on $[0,e^{-2}]$ and $F$ takes values there.
Jensen in the Haar variable $V'$ therefore gives

$$
                 |\partial w|\le Cw|\log w|^2 .
$$

Where $w>0$, $1/|\log w|$ is Lipschitz along the curve
with constant $C$. Affected faces move a distance at most
$4\rho$. Since $|\log w|$ initially is at most
$V^2+|\log w(1)|$, they remain positive with log magnitude
at most $2(V^2+|\log w(1)|)$ by continuity. The log change
is at most $C\rho V^4$ per affected face. In particular
the total gauge log change is at most $C_r\rho(V^4+\beta)$.

The change of $D$ has operator norm at most $C\rho$ by
the finite stencil, the uniform gap $H^2\ge1/2$ and
the resolvent identity for the sign. Each ordered
singular value changes by at most this norm, so the log
of the clipped product changes by at most
$C V\beta\rho$. Each $X_f$ changes by at most $C\beta\rho$.
The original $H_h$ is at most $H_{\max(0,h-1)}$ on
the varied field plus $C_r\beta\rho$. Integrating over
these balls therefore costs at most $e^{C_{r,p}(1+\log N)}$
against the unrestricted measure. By Cauchy–Schwarz use
(2) of the joint pressure theorem with $2p$ and (4) of
the rough-face estimate at $\max(0,h-1)$. This proves (2).

We will also use the following direct consequence.
Outside a set of **unnormalized** fiber gauge mass
at most $Z_{\rm g}e^{-c V\beta^{-99/100}}$,

$$
 \left|\log\frac{Z_{\rm g} C_0(u)}{Z_0}\right|\le C_r V s .           \tag{3}
$$

Indeed (7), (6) and (1) of the joint pressure theorem
give this inequality in the ambient pure probability
outside that probability bound. Increase the threshold
by a factor of two on the fiber. Every one of the
preceding variations of a violating field still violates
the ambient bound by the clipped log estimate.
Use the ball volume, the gauge comparison and the
discarded-face bound, decreasing $c>0$ once.

## 3. An event in the same fiber with large enough gauge mass

We use the [large box frame §§2–4](../joint65_20261211/overlap_large_frames_dec12.md)
**2329ed4ed2b03197588092f2a03a57d37b38b7fb** with the
[transport parameters (1)–(3)](../joint65_20261211/overlap_transverse_transport_dec12.md)
**c8fe8cd4573bc29961c4aade5e47efafc16ccd54**.
We show that the following set, for each specified $B$,
has gauge mass at least $Z_{\rm g}\exp(-C_r V\beta^{-51/50})$,

$$
                B\ge C_0(u)\exp(-C_r V\beta^{-51/50}).               \tag{4}
$$

For a centered coefficient (including its index-zero
restriction) take the seed of
[the thermal alias bound (1)–(2)](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/b8eb8269b529f9445ee4e0bc3723876eb8249c1c/n1/research/overlap_adjoint_20261205/overlap_terminal_aliases_dec13.md)
**43a56df71ff324e93c20dae78b5378c8e02d5621**.
It differs from the identity only on straight terminal
lines and the modified links are within $C/\sqrt b$ of
identity. The seed is invertible, its positive singular
count through $t>0$ is at most $C_r V t^4$, and at the
seed $B/p_0$ is bounded below by $c_r>0$.
For the purely chiral terms use the smooth seeds of
[the prescribed product construction](prescribed_terminal_fibers.md)
**718d246e8b1b3efb296092be155404560c2f35f7**
as in §3 of the sector estimate. They have $4|k|$ exact
zero modes of the selected chirality, detection bounded
below and the same positive count. In the cut-open frame
the smooth seed links are within $C_r/N$ of identity
off the wraps and bonds touching terminal roots.
For $k=0$ use the preceding vacuum seed. The bound for
the complete sector top follows at the end by positivity.

Let $q$ be the largest ternary power at most
$\lfloor\beta^{103/100}\rfloor$. Eventually $q\mid b$
and $N/q$ is even. Tile by aligned boxes of side $q$.
Reserve every box meeting either endpoint of a fine bond
of a straight terminal line, with at most $C_r N q^3$
reserved vertices. Every solved bond is a crossing bond.

In ordinary boxes use the good bin of the large box frame
§3 including its alternate reflections. In the resulting
site frame $g$ the interior link logarithms are bounded by
$C\beta^{-27/100}$ and the frame has Lipschitz constant
at most $C q\beta^{1/5}$ in maximum norm.
Use $g=1$ in reserved boxes. For a free link $e$ from
$y$ to $x$ set $X_e=\log(g_x^{-1}U_e g_y)$. Require
$|X_e|\le N^{-4}$ at every free bond incident to reserved
vertices and $|X_e|\le1/\beta$ at other crossings.
Integrate the ordinary interiors with their open weights
and all other free links with Haar measure on these sets.
Write $d\lambda$ for this reference integral. By the good
bin bound relative to the open integral, the crossing
ball volumes, and the bound one for a deleted open integral,

$$
 \int d\lambda\ge Z_{\rm g}
     \exp\!\left[-C_r\left(
       V(1+\log\beta)/q+N q^3(1+\log N)\right)\right].              \tag{5}
$$

Here dropping crossing weights bounds $Z_{\rm g}$ above
by the product of unrestricted open integrals.

With $S_e$ the chosen seed links, use exactly the map
of (7) in the sector estimate,

$$
            U'_e(z)=g_x S_e\exp(zX_e)g_y^{-1}
$$

on free bonds. Solve the last bonds from the prescribed
$W$ on the entire ray. All line vertices have $g=1$.
In the $g$ frame, solved links and inverses on $|z|\le4$
differ from their seed values by at most $C bN^{-4}$
by telescoping unitary seed factors and the exponentials.
Other links and inverses differ by at most $C\beta^{-27/100}$.
At $z=0$ we obtain the seed in that frame. On the real
interval $[0,1]$ all faces remain inside the positive
collar for large $N$, by the seed face bounds and the
small displacement. The index is fixed along this interval.

For fixed $z\in I=[1-\beta^{-6},1]$ the map is injective.
On ordinary interiors its difference from identity has
Lipschitz bound $C_r q\beta^{1/5}(N^{-1}+\beta^{-6})$
by subtracting the middle factors as in the sector
estimate. All modified thin-line bonds are reserved.
All wraps are crossings. The same bound holds for the
change of differential in translated tangent bases.
On reserved interiors and then the free crossing links
at fixed interiors the map is a log dilation with fixed
left and right translations. Its log Haar Jacobian costs
$C\beta^{-6}$ per bond. These diagonal blocks give the
whole determinant. In the solved coordinates there is
no further determinant. In particular writing $J_z$
for the absolute Jacobian and $w_\beta$ for the original
gauge weight in the common units,

$$
     w_\beta(U'(z))J_z\,dU
               \ge e^{-C_r V\beta^{-51/50}}d\lambda ,                \tag{6}
$$

where $dU$ is free product Haar. Indeed the ordinary
internal gauge log change is at most
$C_r V(1+\beta)(N^{-1}+\beta^{-6})$. The ordinary crossing
faces away from wraps and reserved boxes have chord
at most $C_r/\beta$ by the reflected bin and crossing
balls. Their total log cost is at most $C_r V/(q\beta)$
by the Wilson deficit and the smooth even collar.
All other faces cost at most
$C_r(1+\beta)(N^3+N q^3)$ together. These errors,
$V q\beta^{1/5}(N^{-1}+\beta^{-6})$ from the Jacobian
and the exponent in (5) are bounded by $C_r V\beta^{-51/50}$.

## 4. Simultaneous removal of the spectral cutoff and restoration of the coefficient

Write $A(z)=\mathrm{chir}\,D(U'(z))$ in the $g$ frame,
with analytic inverse hops and the Wilson sign contour.
The uniform seed gap and stencil give
$\|A(z)-A(0)\|\le D_0=C_*\beta^{-27/100}$ for $|z|\le4$.
Raise the eigenvalue moduli of $A(0)$ below $D_0$ to $D_0$,
preserving sign and using positive sign at zero. Call the
result $B_*$. Use $Y_t=(A(z)-it-B_*)B_*^{-1}$,
$\mathcal T(Y)=-Y+Y^2/2-Y^3/3$. For $0\le t\le D_0$,

$$
 \|Y_t\|\le3,\qquad
 \|Y_t\|_4^4\le C_r(1+V D_0^4(1+\log\beta)).
$$

The second norm is Schatten. Sum the bound
$(3D_0)^4\operatorname{Tr}|B_*|^{-4}$ over dyadic
shells of the positive seed count and the finitely many
zeros. For complex $z$ the coefficient $B(z)$ uses
ordinary transport transposes in the holomorphic
extension. Any index restriction is imposed on the
real interval, where it is automatic for this seed.

Set

$$
 f(z)=\frac{B(z)^2}{|\det B_*|}
                 \exp\operatorname{Tr}\mathcal T(Y_0).
$$

For $H=C_r V D_0^4(1+\log\beta)$ with sufficiently large
constant,

$$
                \log|f(z)|\le H,\qquad
                \log|f(0)|\ge-H .                                   \tag{7}
$$

For the upper bound, expand the centered polynomial
$(1-x)^{r/2}\operatorname{Pf}(C[D+xQ_b^TQ_b/(1-x)])$.
Selecting $a$ added pairs leaves a complementary Pfaffian
deleting $2a$ coordinates, multiplied by
$x^a(1-x)^{r/2-a}$ and the selected skew Pfaffian.
Only $a\le2j$ can contribute to $[x^{2j}]$.
The same argument uses the selected chiral rows for
the purely chiral coefficient. The number of terms
is at most a polynomial in $V$ of degree bounded by $C_r$.
Each transport has at most $4b$ factors of norm at most
$\exp(C D_0)$, including inverses, since the seed factors
are unitary. Thus in logarithms all scalar and row factors
cost at most $C_r(1+\log V+b D_0)$. This is bounded by $H$
after increasing its constant. The squared modulus of
a complementary Pfaffian is bounded by the norm of the
$(12V-2a)$th exterior power of $A(z)$. Factor
$A(z)=(1+Y_0)B_*$ and apply (3) of the sector estimate
to $1+Y_0$. The cost for $B_*$ relative to its determinant
is at most $2a\log(1/D_0)$. This proves the first part
of (7), including the trace subtraction.

At the seed, $B(0)^2$ is bounded below by the positive
singular product of $A(0)$ times $c_r$ for the centered
coefficients by (2) of the thermal alias bound. For
the chiral terms use the detected volume and the physical
power at cost $C_r(1+\log N)$ in negative log. Clipping
the positive slots costs at most
$\int_0^{D_0} C_r V t^4\,dt/t$ in log magnitude.
The zero slots of $B_*$ contribute factors $D_0$ in
the denominator. At zero the trace subtraction costs
at most $C_r(1+V D_0^4)$. This proves (7).

Jensen at radius four now bounds the number of zeros
in radius three by $C H$. Divide out the zeros inside
a circle of radius between two and three with no zero
on its boundary by disk Blaschke factors. Their boundary
moduli are one. Harnack applied to $H$ minus the resulting
harmonic log gives a lower bound $-C H$ for that log on
$I$. Each removed factor costs at most $C+6\log\beta$
in negative interval mean log by integration of
$\log|z-z_0|$ for its zero $z_0$. Consequently
$\mathbb E_I\log|f|\ge-C H(1+\log\beta)$.

At $t=\beta^{-2}$ the zero-deletion case of the same
exterior estimate gives
$\log|\det(A(z)-it)|-\log|\det B_*|
+\operatorname{Re}\operatorname{Tr}\mathcal T(Y_t)\le H$.
The trace change from $Y_0$ is at most $C Vt/D_0$.
On the real ray at most $C_r(1+V(u+D_0)^4)$ singular
values are below $u$ by perturbation from the seed.
For each such value replacing $\sqrt{\sigma^2+t^2}$
by the clipped value costs at most $\log(u/t)$ in log,
and slots above $u$ can only decrease. Hence pointwise,

$$
 2\log(C_0(u)/B(z))
 \le H+C Vt/D_0+C_r(1+V D_0^4)\log\beta-\log|f(z)|.
$$

The right side is nonnegative, by (7). Real zeros are
isolated and have integrable log. Taking the mean bounds
the positive part of the log ratio by
$C_r V\beta^{-27/25}(1+\log\beta)^2$. At least half of
$I$ satisfies (4) by Markov. Integrate this indicator
against $d\lambda$, use (5)–(6) at each fixed $z$ and
the injectivity of the map. This proves the claimed
gauge mass of (4). For the finite list of centered
coefficients one may sum the positive parts before
Markov to use the **same** event, since their seed
and path are common.

By [the two-chirality formula (2)](terminal_chiral_strength_and_index.md)
**fd1a1bf6106bc8a4d4a3db9e99b877132464ee90**
on sector $4k$ the complete top dominates the purely
chiral term times $[(1+b^{-1})/2]^{r/2}$.
This gives (4) for the sector top with enlarged constant.

## 5. Returning to the original vacuum

Intersect (4) with (3). Since $51/50>99/100$ the
intersection retains at least half the lower gauge mass
for large $N$. Since $51/50>221/220$, its contribution
is at least $Z_0 e^{-C_r V s}$.

Conversely, on every real field
$B e^{L_d}\le C_r C_0(u)$ using truncated losses.
For a centered coefficient the expansion in §4 selects
at most $d=2j$ pairs. Its order-$a$ terms before the
physical factor have absolute sum at most
$C_r\prod_{i>a\ {\rm pairs}}\sigma_i$ by expanding in
an orthonormal output charge-pair basis, pulling back
the selected rows by $Q_b$ and using the maximal minor
bound of the rough-face estimate. Here the number of
choices is bounded in $r$, without a power of $V$.
Use $L_d\le L_a$, $x_b\le u$ and
$x_b^{2j}\le u^a$. The chiral case uses the same
argument with $b^{-2}\le x_b^2$ on the two lines.
The top is the sum with its fixed scalar, and index
indicators can only reduce the upper bound. Integrate
using (2) at $p=1$. With $h>2\beta$ the face mark is
zero, giving the upper bound in (1). With general $h$
divide by the lower bound just proved to complete (1).

The rates also hold after integrating the prescribed
products against any common probability, in particular
normalized product Haar. No unbounded change of density
from a singular sector to the massless vacuum at a fixed
field was used. A uniform bound on $Z_B/Z_0$ itself
in the interacting theory remains open.

[Finite diagnostics](check_overlap_prescribed_pressure_dec13.py)
test the scale costs, the deleted pairs, the clipping
inequality, the collar comparison and the ordered
product coordinates.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
