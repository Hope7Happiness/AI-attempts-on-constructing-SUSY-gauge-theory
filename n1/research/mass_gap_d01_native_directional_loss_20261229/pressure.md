# Which low-space tests can hold in the original law?

Use the simultaneous physical trajectory $n=Bb$, $B=32$,
$b=3^j$, $V=n^4$, $\beta=3\log n/\pi^2$. All four spin signs
are antiperiodic. Take the original gauge weight $d\mu_\beta$,
including the collar, and $Z_0=\int\operatorname{Pf}(CD)\,d\mu_\beta$.
The $N$ in this note is a column on the original links,
as in [Directional](directional.md). It does not include any
independently resampled coarser gauge field.

We use the signed identity of
[the pair calculation, (1)–(2)](../mass_gap_d01_screened_source_range_tail_20261229/D01-actual-signed-Wilson-pair-curvature-low-source-native-observation-600-dec30.md)
and the rooted $\chi_R$ of
[the native derivative estimate, §2](../mass_gap_d01_screened_source_range_tail_20261229/D01-actual-upper-kinetic-native-dual-smooth-derivative-stable-frame-600-dec30.md).
The results address the **hypotheses** of those sufficient
estimates at a physical width. The conditional inequalities
themselves stand.

* For every fixed $\kappa>0$ and $C>0$, on a common event
  with exponentially small exceptional weight, the signed
  upper test $B_{\rm sgn}\le E_t/4$ at $t=\kappa/b$ holds
  **if and only if** $E_t=0$, once $b$ is sufficiently large.
  No positivity of the signed curvature before compression is needed.
* There we have $1-N^*N\ge c_B/\beta$ and $\chi_R^2\ge c_B/\beta$
  on all translated grids and at all roots. The latter holds
  even separately for each order and each unit color tested
  in the loop differences. In particular the sufficient
  condition $\chi_R=O(1/b)$ cannot hold even at a selected root.
* Both last bounds have lower-tail estimates to zero. The
  inverse moments of either minimum, of any fixed positive
  order $h$, are $O_{h,B}(\beta^h)$ in the true massless
  vacuum. The tails also admit absolute undivided words.
  These results do not give an upper bound below one on the
  loss compressed to $E_t$, or a lower bound on $\|D N^*g\|$.

## 1. The event and its normalization

For an event $A$ let
$$
 {\cal M}_I(A)=Z_0^{-1}\int_A |I|\,d\mu_\beta .
$$
Take $I$ to be the vacuum Pfaffian or any fixed-degree
undivided word in [Readout §4](readout.md), with uniformly
bounded rows and gauge spectators. The scalar majorant $I=1$
is allowed even on the zero locus. Exceptional weight $e^{-AV}$
means at most $C_{I,A}e^{-AV}$ in these units, for any
prescribed $A>0$, with event constants allowed to depend
on $A$. There is no bound assumed on the total mass for
arbitrary insertions.

Use the statistic of [Three temporal faces (1)](../overlap_adjoint_20261205/three_temporal_faces.md),
$$
 \lambda(x)=\beta\min_{|v|=1}\sum_{i=1}^3
              |(1-\operatorname{Ad}U_{4i}(x))v|^2,\qquad
 J(u)=\#\{x:\lambda(x)\le u\}.
$$
For $0<u\le u_0$ with $C_1u_0^2<1$ and $m>n^3$,
$$
 {\cal M}_I(J(u)\ge m)
 \le C_I e^{C_0 V}(C_1u^2)^{m-n^3}.                         \tag{1}
$$
To check this on the prescribed spin structure, remove the
peak $e^{6\beta V}$. The lower bound on the denominator is
$e^{-C V}(1+\beta)^{-(9V+3)/2}$ by
[Massless pressure (1)](../overlap_adjoint_20261205/massless_vacuum_pressure.md)
at $\rho=2^{-22}/\sqrt{1+\beta}$, with the
[all-axis Pfaffian anchor §1](../overlap_adjoint_20261205/overlap_spin_regulator_dec25.md).
On the numerator use the absolute row bound, drop the
collars bounded by one and retain only the Wilson tilts on
the $3(V-n^3)$ nonwrapping temporal faces. Conditional on
temporal links and the first spatial slice, the change to
these faces has product Haar Jacobian one successively in
the new spatial links. Their normalizations cost at most
$[12(1+\beta)^{-3/2}]^{3(V-n^3)}$. The uncancelled power
of $1+\beta$ costs $e^{O(V)}$ on this trajectory.

For each tilted face write $a=2\sqrt\beta\sin\theta\,e$,
using the fundamental eigenangle and uniform axis. The
squared displacement with the factor $\beta$ is $|a\times v|^2$.
Under the tilt, $\mathbb E|a|^{-2}\le C$ for $\beta\ge1$
by the angular integrals in Three temporal faces. If the
minimum for the triple is at most $u$, choose the longest
vector. The other two have perpendicular distance at most
$2\sqrt u$ from its axis, by resolving along the minimizer
and using the length ordering. For each of the three choices,
now drop the ordering and condition on the chosen vector.
Each other cap event costs at most $4u\,\mathbb E|a|^{-2}$.
Independence gives $C_1u^2$ per bad triple. There are $n^3$
omitted sites, and the subset count $2^V$ is absorbed in $C_0$.
This proves (1). Neither the triangular change of variables
nor the cap computation depends on a spin sign.

For every unit fine spinor let $q=\langle u,L_{\rm cov}u\rangle$.
There are two deterministic consequences used below,
$$
 \sum_x\lambda(x)\|u(x)\|^2\le48\beta q,\qquad
 1\le C_S\sqrt{J(s)}(q+n^{-2})+48\beta q/s.                  \tag{2}
$$
The first follows by telescoping four transported bond
differences on each plaquette. The time bonds occur six
times, each other bond twice, and the full sum of squared
bond differences is $2q$. All spin signs cancel on a face.
The real minimum remains a lower bound on complex colors
with spin. For the second use Cauchy–Schwarz on the small
sites and the scalar torus Sobolev bound of
[Physical covariant Laplacian (3)](../overlap_adjoint_20261205/physical_covariant_laplacian.md)
on the periodic site norms, whose differences are bounded
by the actual signed covariant differences.

## 2. Signed curvature on the actual low space

By (1) with $s=1/n$, except at weight $e^{-AV}$ we have
$J(s)\le K V/\log n$ for some fixed $K=K(A)$. In (2) this
gives
$$
 1-C_S\sqrt{K/\log n}\le
   (C_S\sqrt{K/\log n}+48\beta/n)n^2 q.
$$
Thus $n^2 L_{\rm cov}\ge c\sqrt{\log n}$ simultaneously for
all spinors. This is the cited Laplacian argument on the
all-axis measure. Now use the signed identity
$L_{\rm cov}\le14H+C_{\rm sgn}$ with $H=D^*D$. For
$E_t=\mathbf1_{[0,t^2]}(H)$, $t=\kappa/b$, it implies
$$
 b^2 E_t C_{\rm sgn} E_t\ge
 (c B^{-2}\sqrt{\log n}-14\kappa^2) E_t.                   \tag{3}
$$
Every additional positive term, in particular $E_t K_N E_t$
in the stated test, preserves the lower bound after multiplying
(3) by $C>0$. Once the coefficient exceeds $1/4$, the upper
test fails on every nonzero such space. If $E_t=0$ the test
holds identically. This does not assert that a typical
configuration has a nonempty window. It locates the scale of
the compensation on **any** surviving window. In particular,
improving a positive curvature majorant down to this exact
signed term still leaves the obstruction. The test in
[Directional (2)](directional.md) avoids the diverging factor.

## 3. The least loss of the smooth comparison

For $N$ on any translated grid, nonnegative weights and
uniform residues give
$$
 \|Nu\|\le b^{-2}\sum_x\|u(x)\|,\qquad
 \sup_x\|(N^*g)(x)\|\le b^{-2}\|g\|.
$$
Indeed the sum of the path probabilities over roots at any
fixed fine site is $b^{-4}$, before multiplying by $b^2$.
If $u$ is unit with $\|Nu\|\ge1/2$, the first norm of $u$
is at least $d\sqrt V$ with $d=1/(2B^2)$. When
$J(s)<d^2V/4$, the complementary sites have squared mass
at least $d^2/4$ by Cauchy–Schwarz. By (2) this forces
$q\ge s d^2/(192\beta)$. By [Directional (5)](directional.md)
we also have $q\le12(1-\|Nu\|^2)$.

Let $X$ be the minimum of $1-\|N\|^2$ over all translations.
If $\beta X\le x$ with $0<x\le x_0$ and $\beta\ge1$, a unit
maximizer on the selected grid satisfies the preceding visibility
condition for $x_0\le1/2$. Taking $s=4608x/d^2$ forces
$J(s)\ge d^2V/4$. We choose $x_0$ small enough that $s\le u_0$.
The argument is simultaneous, without a union cost over grids.

## 4. A separate obstruction at every root

Fix a root $R$, a single coordinate order and any unit color
$v$ there. Set $u(x)=T_{R,x}^*v$ using that one path on the
local lift. The spin transition is included. The same proof
works for a spin-color vector. Write
$$
 \chi^2(R,\pi,v)=\sum_{\mu,x}p(x+e_\mu-R)
       \|T_\mu u(x+e_\mu)-u(x)\|^2
$$
where $T_\mu$ here denotes the edge matrix, and $p$ is
the four-dimensional product law in Directional (1).
Use the paths on the cover also at the outermost neighbor.
The derivative test $\chi_R^2$ averages the squared operator
norms over orders, so dominates the average of these readings.
It suffices to bound the **minimum** $Y$ of the displayed
quantity over roots, orders and unit vectors.

Take $S_R=\{R+z:\|z\|_\infty\le\lfloor b/8\rfloor\}$.
All endpoints on the three faces at each such site are
inside $\|z\|_\infty\le b/4$ for large $b$. There the
probability $p(z)\ge c_0 b^{-4}$ with an absolute $c_0>0$.
For one coordinate restrict the first three centered digits
to $|j|\le\lfloor b/32\rfloor$. Their sum has modulus at most
$3b/32$, leaving an allowed fourth digit for any target
of modulus at most $b/4$. Multiply the four lower bounds.
The modulus of $u$ is exactly one. Telescoping just the
faces based in $S_R$ gives
$$
 \sum_{x\in S_R}\lambda(x)
     \le 24 c_0^{-1}\beta b^4\,\chi^2(R,\pi,v).              \tag{4}
$$
Indeed each directed positive bond contributes at most six
times in the face sums, and squaring a four-edge sum costs
four. Thus if $\beta Y\le x$, at least half of this cube
has $\lambda\le C_B x$ for a fixed $C_B$, since $|S_R|\ge c b^4$.
Hence $J(C_B x)\ge a_B V$ for fixed $a_B>0$ independent
of the root or order selected. Working on interior edges
eliminates any additive inverse-width error in (4).

## 5. Lower tails and inverse moments

In §§3–4 we have the same implication for $Z=\min(X,Y)$,
$$
 \{\beta Z\le x\}\subset\{J(C_B x)\ge a_B V\}
 \quad(0<x\le x_0).
$$
Decrease $x_0$ if needed and use $a_B V-n^3\ge a_B V/2$
eventually. By (1), with constants changed,
$$
 {\cal M}_I(\beta Z\le x)
   \le C_I e^{C_B' V} x^{a_B V}.                            \tag{5}
$$
This exceptional weight is at most $C_I e^{-AV}$ at a
sufficiently small fixed $x_*>0$. Intersection with the
event of §2 gives the simultaneous assertions. The same
calculation gives, for each $h>0$ with $h<a_B V$,
$$
 Z_0^{-1}\int_{\beta Z\le x_*}(\beta Z)^{-h}|I|\,d\mu_\beta
 \le C_I e^{C_B'V} x_*^{a_B V-h}\frac{a_B V}{a_B V-h}.
$$
Use the layer integral down to zero. In the normalized
vacuum, bounding the other part by $x_*^{-h}$ proves the
moment statement. No inverse of a conditional fermion
matrix was used. The result is for the loss and the rooted
loop test. It does not bound the inverse of an observed
low singular value, which would require control at the
**other** end of the loss spectrum.
