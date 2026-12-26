# Comparing the actual sector integrals

Notation and ground-state references are in [anchors](anchors.md). Every
source import is at the immutable [input](README.md#sources-and-replay).
Write $A=N^3$, $V=N^4$ and $N=32\cdot3^i$.
Assume $\beta/\log N$ stays in a fixed compact subinterval of $(0,\infty)$.
Take $\ell=1+\log\beta$, $s=\ell^{33}\beta^{-3/2}$, $u=\beta^{-1}$,
$\epsilon=\ell^4/\sqrt\beta$ for sufficiently large $N$.
The constants below are uniform over closed backgrounds and $0\le m\le1$.
Put $G_B=\int d\mu_B$, $P_{g,B}=\mu_B/G_B$, and
$P^\natural_{B,m}=p_m^\natural\mu_B/Z^\natural_{B,m}$.

**Theorem.** For every such $N$ past a common onset,
$$
 \boxed{\begin{aligned}
 \left|\log\frac{Z^\natural_{B,m}}{Z_{0,m}}\right|&\le C V s,\\
 \left|\log\frac{G_B}{G_0}\right|
   &\le C\left(V\epsilon^4+(1+\beta)A\right),\\
 0\le\log\mathbb E_{g,B}
       (G_B p^\natural_m/Z^\natural_{B,m})^2&\le C V s .
 \end{aligned}}\tag{3}
$$
In the denominator the first subscript $0$ always means **untwisted**.
For positive $m$ the unadjusted log ratio differs by exactly $h\log m$.
For $m=0,h=1$ the first numerator is $[m]Z_{B,m}$. All of (3) uses the
same $\beta,N$ and the same four-axis AP spin. In particular the
logarithmic error per fine site is $o(1/\beta)$, while $Vs\to\infty$.
There is no area-scale or finite nonzero limiting ratio in this estimate.

## 1. Inputs on the untwisted ensemble

For any supported field let $C_m(u)$ be the square root of the product of
all singular values of $D_m$ after replacing each below $u$ by $u$.
Write $C_m^\natural=C_m(u)/\max(m,u)^h$ on sector $B$. This skips precisely
the slots in [anchors](anchors.md) and $p^\natural_m\le C_m^\natural$.
We spell out the untwisted estimates used in the argument, since the signs,
the reference probability and the exceptional exponents matter.

1. By [AP pressure (3)](../overlap_adjoint_20261205/overlap_spin_pressure_dec25.md),
   with $R_m=Z_{0,m}/G_0$,
   $\mathbb E_{g,0} C_m(u)^j\le R_m^j e^{C Vs}$ for $j=1,2$.
2. There is an untwisted pure event $\mathcal B$ with
   $P_{g,0}(\mathcal B^c)\le e^{-V\ell^4/\beta}$ and
   $$
        \mathbb E_{g,0}\mathbf1_{\mathcal B}/C_m(u)
                        \le R_m^{-1}e^{CVs}.                         \tag{4}
   $$
   To check this particular direction, take the auxiliary time-AP,
   space-periodic **clipped** operator on the same links, denoted by T.
   Only this proof of (4) uses that auxiliary spin. The comparison
   [AP pressure (1)](../overlap_adjoint_20261205/overlap_spin_pressure_dec25.md)
   costs $C A/u$ in log clips, from the trace norm of the changed
   seam hops and the gapped sign resolvent. In
   [corner pressure §1](../overlap_adjoint_20261205/overlap_corner_pressure_dec19.md)
   lines 45–53, [vertical trace (5)](../overlap_adjoint_20261205/overlap_vertical_trace_dec19.md)
   gives on $\mathcal B$
   $\log(C_{m,\mathrm T}(u)/p_{m,f,\mathrm T})=W+O(Vs)$
   at $t=\ell^2/H_{\rm box}$, $\beta^{1/4}/(3\ell^{10})<H_{\rm box}\le
   \beta^{1/4}/\ell^{10}$. Here $W$ is the free-subtracted
   $\operatorname{Tr}\log((\Gamma D_{m,\mathrm T})^2+t^2)/4$.
   [Pressure variation (1)](../overlap_adjoint_20261205/overlap_pressure_variation_dec19.md)
   at $p=-1$ bounds $\log\mathbb E_{g,0}e^{-W}$ from above by
   $-Va(m)/\beta+O(Vs)$ with its original momentum integral $a(m)$.
   The free values at identity links obey
   $|\log(p_{m,f,\mathrm{AP}}/p_{m,f,\mathrm T})|\le C(\beta A+V\beta^{-4})$
   by AP pressure (2). Its (3) gives
   $\log R_m=\log p_{m,f,\mathrm{AP}}+Va(m)/\beta+O(Vs)$.
   These inequalities imply (4). There is no inverse moment of $p_0$ here.
3. On a second untwisted pure event $\mathcal G$,
   [corner frames §§1–3](../overlap_adjoint_20261205/overlap_corner_frames_dec19.md)
   give $P_{g,0}(\mathcal G)\ge\exp(-CV\epsilon^4)$ and periodic
   $g_x\in SU(2)$ with
   $U_e=g_x\exp(X_e)g_y^{-1}$, $\|X_e\|\le C\epsilon$, $e=(x,y)$.
   In maximum link norm, the maps $U\mapsto g,X$ have Lipschitz
   constants and local differential norms $\le C r$ there,
   $r$ the largest power of three at most $\epsilon^{-1}$.
   The input uses pure probability Haar, its full smooth weights,
   and $N/r$ even. It requires the rectangle and **corner-edge**
   events on every cube. The latter cost $O((N/r)^4)$ in the log by
   reflected pure slabs. Merely imposing local plaquette bounds does
   not furnish this global periodic frame.

For context, the logarithmic geometry gives $A\beta=o(Vs)$,
$V\epsilon^4\ell=o(Vs)$, and $\epsilon^4=o(\ell^4/\beta)$.
All three untwisted inputs are used in their original domains, with
no assumed estimate on an ensemble with nonexact $B$.

## 2. Upper comparison through a common open integral

Choose the double-wrap representative. For $j=0,1,2$ put
$I_{B,j}=\int C_m(u)^j d\mu_B$. We claim
$$
                 I_{B,j}\le I_{0,j}\exp(C(1+\beta)A).                \tag{5}
$$
Divide each face weight by $e^\beta w(1)$ for this proof, so the factors
are at most one by Cauchy–Schwarz. This cancels on returning to (5).
Split each axis into two tiles of length $N/2$, with all wraps on cuts.
Use the polynomial sign approximation of
[regulator §1, lines 58–65](../overlap_adjoint_20261205/overlap_spin_regulator_dec25.md),
of range at most $1+2k$ and norm error $512(1023/1024)^k$ in the overlap.

A single bulk truncation can pay an additional logarithm from the boundary
rank. Instead compare by distance to the cut with a gapped extension.
Write $M=\Gamma D_m$.
Reflect each open tile independently in its four
walls to make an untwisted torus of side $N$, with seam edges set to
identity. Adjacent tangential links are identical at each reflection,
so all crossing faces are identity. Every internal face is conjugate to
the original or its inverse. Take $M_Q$ to be the principal submatrix
on the original tile of this reflected torus's exact $\Gamma D_m$ with
four-axis AP, with the spin seams on the outer wraps. It is a function
of that one tile. The difference between the original $M$ and
$\bigoplus_Q M_Q$ has trace norm $O(A)$. To see this, take an interior site at distance
$d$ from a wall. The row blocks agree in every finite stencil of
range $<d$ by signed path equality, and hence differ by $Ce^{-cd}$
in row Hilbert norm by the approximation above. This compares the
whole row, padding the compressed part by zeros. The bound holds also
at a wall by contraction. Sum the trace norms of the rank-one row
matrices, using $O(A)$ rows per distance. Lipschitz singular-value
comparison for the clipped log thus costs $CA/u$. Equivalently use
ordered Hermitian eigenvalues and the even function above. This
argument avoids an extra $\log\beta$ in (5).

Define the open integral $J_j$ using just the internal faces, internal
links and $\exp\operatorname{Tr}[(j/2)\log\max(u,|M_Q|)]$.
To see why the open integral is reflection invariant, reflect the entire
doubled arrangement about the center of the original
tile, move any displaced AP cut by diagonal site signs, and conjugate
the spin by $\Gamma\gamma_\nu$. The signed Wilson difference reverses
in that axis, $\Gamma$ changes sign, and $M_Q$ is conjugated with an
overall minus, leaving the even trace invariant. Thus each tile uses
the same scalar integral under all required reflections. The comparison
removes no spin or color multiplicity.
Dropping the shifted seam factors and integrating seam bonds proves
$I_{B,j}$ in shifted units is at most $e^{CA/u}J_j^{16}$.

In the other direction glue **untwisted** tiles by the boundary bins of
[box pressure §2](../overlap_adjoint_20261205/overlap_thermal_boxes_pressure_dec23.md).
Keep a heaviest joint bin of all boundary tangential links of a tile
in a fixed chord mesh of diameter $\eta$, of fraction at least $e^{-CA}$.
Draw independent copies restricted to the bin and reflect alternate tiles
in each direction. Integrate joining links in a fixed $\eta$ ball about
one. On each crossing face either the two tangential links match within
$\eta$ or all four are joining links. For $4\eta<1/960$ the corrected
untwisted faces therefore cost at most $C(1+\beta)$ each in negative log.
There are $O(A)$ of them. Apply the same trace comparison in reverse.
This proves (5), including the pure bound $j=0$. Attempting to put two
noncommuting seam matrices directly into this last bin construction
could violate the collar because a tangential link need not commute
with either matrix.

## 3. Lower comparison by replacing the wraps

Take $U\in\mathcal G$ and a reference $Q$ from [anchors (2)](anchors.md).
Independently for $e\in E$ sample Lie algebra variables $Y_e$ uniformly
in the Euclidean ball of radius $\beta^{-1/2}$, with product law $d\rho$.
Write $J=[1-\beta^{-6},1]$ and average uniformly in $z\in J$.
In the same periodic frame set $U'_e(z)=g_x R_e(z)g_y^{-1}$, where
$$
 R_e(z)=
 \begin{cases}
 Q_e\exp[z\,\log(Q_e^{-1}\exp X_e)]&e\notin E,\\
 Q_e\exp(zY_e)&e\in E .
 \end{cases}                                                       \tag{6}
$$
The logarithms are principal and $O(\epsilon)$, by (2). At $z=0$
these matrices are exactly the reference in this frame. At $z=1$
every nonwrap is the original link. Throughout $J$ the corrected
faces are $O(\epsilon+N^{-2})$ from identity by telescoping. Thus
eventually the real paths are strictly inside the original collar.
In fact this holds for $0\le z\le1$.

For each fixed $z\in J$ we have the bound below for every
nonnegative measurable test $F$ on links.
$$
 \int_{\mathcal G} d\mu_0(U)\int F(U'(z))d\rho
          \ \le\ \exp\{C[V\beta^{-5}+(1+\beta)A]\}\int F\,d\mu_B .
 \tag{7}
$$
First change the nonwraps by (6) and **keep the original wraps**.
This full dimensional map equals the identity plus a displacement
of supremum norm $O(\beta^{-6})$ and Lipschitz constant $Cr\beta^{-6}$
on $\mathcal G$. Indeed subtract the framed formula at $z=1$ and
integrate its $z$ derivative, whose first derivatives in the two frames
and $X$ are uniformly bounded on this small chart. Use the frame bounds
of §1 and leave $Q$ fixed. This proves injectivity even on different
components. The same calculation on the smooth frame neighborhoods,
in right-translated tangent bases, gives a differential $1+T$ with
$\|T\|_\infty\le Cr\beta^{-6}$. The log Jacobian has modulus $\le CVr\beta^{-6}$
by the trace series in dimension $12V$. The area formula applies by
local inverse charts and injectivity. The logarithm of the original
gauge product changes by at most $CV(1+\beta)\beta^{-6}$, since its
faces along this partial deformation are near one and $\log w$ has
bounded derivative there.

Now fix that image, including its old wraps. The conditional redraw of
the new wraps in (6) has Haar density at most $(C\beta^{3/2})^{|E|}$
by the exponential-coordinate Jacobian and $z\ge1/2$. This estimate
is uniform in the frame recovered from the preimage. Only $O(A)$
faces use a wrap. For these the old weight is at most $e^\beta w(1)$
and the new corrected weight on the redraw is bounded below by the
positive collar estimate in [anchors §1](anchors.md). Their ratio
costs $e^{C(1+\beta)A}$. The other face weights agree. Extend the new
integral by positivity and integrate out the old wraps with product
probability Haar. This proves (7) without assigning a Jacobian of one
to a field-dependent seam change. Taking $F=1$ proves the lower pure
bound in (3).

On these same real paths,
$$
 |\log C_m(u;U'(z))-\log C_m(u;U)|
                 \le C\beta(A+V\beta^{-6}).                         \tag{8}
$$
The Wilson difference on $O(A)$ changed hops costs $CA$ in trace norm.
The remaining hops change by $O(\beta^{-6})$ in operator norm.
Both endpoints have $H^2\ge1/2$, so the sign resolvent identity of
[AP pressure §1](../overlap_adjoint_20261205/overlap_spin_pressure_dec25.md)
bounds the trace norm difference of half overlaps by the same orders.
Apply the singular-value log clip with Lipschitz constant $1/u$.
No gap of the physical massless $D(U)$ is used.

## 4. The small singular values, including two obligatory zeros

Here we need a lower bound after the redraw, even though the clipped
comparison (8) by itself could hold on fields with identically zero
massless Pfaffian. Fix the input $U,Y$. Continue (6) to $|z|\le4$,
using the inverse for a reverse link and complexified adjoint transport.
No Haar factor or bump is continued. In the frame of (6) let
$K(z)=\Gamma D(R(z))$. For sufficiently large fixed $C_0$,
$$
                  \|K(z)-K(0)\|\le d=C_0\epsilon .
$$
Indeed each of eight Wilson hops differs by $O(\epsilon)$, and the
reference has absolute Wilson spectrum in $[1/\sqrt2,13]$.
A rectangular contour with real endpoints $1/3,14$ and imaginary
endpoints $\pm1$ separates its positive band. The resolvent Neumann
series on this contour is uniform in the disk and on a neighborhood.
Twice the contour projection minus one continues the sign and gives
the bound by the resolvent identity. On the real interval $K$ is Hermitian.

Split at the reference spectral subspace $P$ of $|K(0)|$ through $4d$,
of rank $n\le 2h+CVd^4$ by (2). In the order $P,1-P$ the high block
$K_{22}$ has inverse of norm at most $1/(3d)$. The off-diagonal blocks
have norm at most $d$. Hence
$$
 S=K_{11}-K_{12}K_{22}^{-1}K_{21},\qquad \|S\|\le6d,\qquad
 K=\begin{pmatrix}1&K_{12}K_{22}^{-1}\\0&1\end{pmatrix}
 \begin{pmatrix}S&0\\0&K_{22}\end{pmatrix}
 \begin{pmatrix}1&0\\K_{22}^{-1}K_{21}&1\end{pmatrix}.
$$
Both triangular inverses have norm at most $4/3$. The crucial change
from [corner frames §4](../overlap_adjoint_20261205/overlap_corner_frames_dec19.md)
is to take an order $n-2h$ minor. Select the principal submatrix $S_+$
on the **fixed** complement in $P$ of the $2h$ reference null vectors.
Use
$$
                       f(z)=\det(S_+(z)/(6d)).
$$
Empty determinant means one. This holomorphic function has modulus at
most one. At zero the full reference is diagonal in the splitting, so
$$
 -\log |f(0)|=\sum_{2h<j\le n}\log(6d/\sigma_j(D(Q)))
        \le\int_0^{6d} CVt^4\,dt/t\le C Vd^4 .                     \tag{9}
$$
A determinant of the whole low block would vanish identically in the
odd case. This fixed minor need not track a moving kernel.

At real $z\in J$, $S$ has at least $2h$ zero slots by (6), A09 and the
invertible factors above. Restrict first to $f(z)\ne0$. There are then
exactly $2h$ zero slots. The product of the remaining singular values of
$S/(6d)$ dominates $|f(z)|$ by the norm of its $(n-2h)$th exterior power.
For ordered singular values $a_j$ of $K$ and $b_j$ of
$\operatorname{diag}(S,K_{22})$, one has $a_j\ge9b_j/16$ by min–max.
Skip the initial $2h$ on both lists. The log loss for slot $j$ is at most
$\log^+(16u/(9b_j))$. High-block values cost zero since $16u/9<3d$.
A low-block value costs at most $\log(6d/b_j)$.
Thus for every $m$ in the theorem,
$$
 0\le \log\frac{C_m^\natural(U'(z))}{p_m^\natural(U'(z))}
 \le \log\frac{C_0^\natural(U'(z))}{p_0^\natural(U'(z))}
 \le -\tfrac12\log |f(z)|.                                         \tag{10}
$$
The first comparison follows by monotonicity of each unskipped singular
value. Zeros of $f$ can be assigned infinite upper bound.
The cross-multiplied finite inequality for the low slots is checked in
`Flux.lean`. The analytic ordering and the minor bound are separate.

For completeness, Jensen at radius four (or a nearby smaller fixed radius
above three) gives at most $CVd^4$ zeros through radius three. Choose
$2<R<3$ free of boundary zeros. Remove all interior zeros $\zeta$ with
the factors $R(z-\zeta)/(R^2-\bar\zeta z)$, of boundary modulus one.
The negative log modulus of the quotient is nonnegative harmonic.
Its value at zero is at most (9) and its value on $J$ is at most three
times this by Harnack. Each removed factor costs in interval average
at most $C+6\log\beta$ by integrating $-\log|z-\operatorname{Re}\zeta|$
on an interval of length $\beta^{-6}$, maximized around the singularity.
Thus on at least half of $J$, for each $U,Y$,
$$
             p_m^\natural(U'(z))\ge e^{-CV\epsilon^4\ell}
                                   C_m^\natural(U'(z)).             \tag{11}
$$
These are lower integration subsets only. The full ensemble on each
side keeps every admitted component.

## 5. Return to the original normalization

Take $F=p_m^\natural$ in (7) and average over $J$. By (8), (11) and
$C_m^\natural\ge C_m(u)$, we obtain
$$
 \frac{Z^\natural_{B,m}}{G_0}
    \ge\tfrac12 e^{-CVs}
              \mathbb E_{g,0}\mathbf1_{\mathcal G\cap\mathcal B} C_m(u).
$$
Cauchy–Schwarz and (4) bound the last expectation below by
$P_{g,0}(\mathcal G\cap\mathcal B)^2 R_m e^{-CVs}$.
The intersection probability is at least
$\frac12 e^{-CV\epsilon^4}$ eventually since $\epsilon^4=o(\ell^4/\beta)$.
This proves the lower partition bound with its original orientation.

For the upper bound and the second moment use, for $j=1,2$,
$$
 \int(p_m^\natural)^j\,d\mu_B
  \le u^{-hj} I_{B,j}
  \le e^{CVs}G_0 R_m^j ,
$$
by (5) and §1. Together with the lower bound just proved and the pure
bounds this gives (3), with Jensen for the direction at zero log cost.
In particular
$$
       \operatorname{Ent}(P^\natural_{B,m}\mid P_{g,B})\le CVs        \tag{12}
$$
by Jensen under the first law. None of these comparisons uses a
Radon–Nikodym derivative of one full flux sector against another.
That attempted shortcut fails already for two canonical representatives
differing on a face, since their fundamental collars there are disjoint.
