# Admissible representatives and the minimal mass coefficient

All local citations use [the fixed source tree](README.md#sources-and-replay).
Use the four-axis AP prescription of [regulator §§1–2](../overlap_adjoint_20261205/overlap_spin_regulator_dec25.md)
and the original [weight §1](../overlap_adjoint_20261205/gauge_weight.md).
The lattice has $V=N^4$ sites, $N$ even. Write $d\mu_B$ for product probability
Haar times $\prod_p W_\beta((-1)^{B_p}U_p)$, at $\theta=0$. Thus
$W_\beta(U)=e^{\beta\operatorname{Tr}U/2}\int f(V)f(U^{-1}V)dV$
with the original radius $1/240$ bump. The links are periodic $SU(2)$ variables.
The fundamental trace is unnormalized. The holonomies below specify integration
neighborhoods and reference matrices. No reduction of the integration group is made.

Write $b_{\mu\nu}$ for the six periods of a closed binary face field $B$,
$h=(b_{12}b_{34}-b_{13}b_{24}+b_{14}b_{23})\bmod 2\in\{0,1\}$.
Use the existing [A09 theorem](../overlap_adjoint_20261205/nonabelian_center_index.md)
with its four-sign transfer. The index is $2h\bmod 4$ on the entire closed
support. We use two consequences.

* Link signs changing $B$ by a coboundary preserve all adjoint hops,
  Haar and corrected faces. In particular take the representative with
  $B_{\mu\nu}(x)=b_{\mu\nu}$ on the intersection of the two outgoing
  wraps and zero elsewhere. Its face sum on each coordinate plane has
  the desired period. The six periods determine the class by the product
  cell structure of the torus. General spectators always undergo pullback.
* The two chiral kernel dimensions are even, by the real adjoint
  quaternionic symmetry. For $q=\dim_{\mathbb C}\ker D$, $q/2=h+2j$ for
  an integer $j\ge0$. Here $H=\Gamma H_0$ is the mass-one Hermitian Wilson
  matrix, $D=(1+\Gamma\,\mathrm{sign}(H))/2$, $D_m=D+m(1-D)$,
  $C=\mathrm{spinJ}^{-1}\Gamma$, and $p_m=\mathrm{Pf}(CD_m)$.

The increasing site, spin, color order, positive Berezin exponent
$+\lambda^T CD_m\lambda/2$ and $\mathrm{Pf}(C)=1$ are those of
[measure §§1–3](../overlap_adjoint_20261205/measure_and_chiral.md).
The signed polynomial satisfies [spectral mass §2](../overlap_adjoint_20261205/spectral_mass.md).
Indeed $2D-1$ is unitary and $\Gamma D\Gamma=D^\dagger$.
The nonreal conjugate pairs of eigenvalues $z,\bar z$ contribute
$(|z|^2+(1-|z|^2)m^2)^{\mathrm{mult}(z)/2}$, with even multiplicity.
Zeros contribute $m^{q/2}$ and ones contribute one. This proves positivity
by continuation from $m=1$ and coefficient nonnegativity. Define
$$
 p^\natural_m=
 \begin{cases}m^{-h}p_m&m>0,\\ [m^h]p_m&m=0,\end{cases}
 \quad Z^\natural_{B,m}=\int p^\natural_m\,d\mu_B,
 \quad Z_{B,m}=\int p_m\,d\mu_B .
$$
For $0\le m\le1$ one has $0\le p^\natural_m\le1$. Equivalently
$p^\natural_m$ is the square root of the product of the singular values of
$D_m$ in increasing order **after skipping the first $2h$ slots**, since
$D_m^\dagger D_m=m^2+(1-m^2)D^\dagger D$. This is an identity for the
original polynomial. At $m=0$ it vanishes if $q>2h$. For $h=1$,
$Z_{B,0}=0$ exactly. Every massless source numerator is still the original
undivided polynomial. Its mass powers need not be those of the vacuum.

## 1. One magnetic period at every even side

Take $b_{12}=1$ alone. Set each outgoing wrap in axis 1 to $I=-i\sigma_1$,
in axis 2 to $J=-i\sigma_2$, and all other links to one. This defines
$Q$ on the periodic graph, with projective fundamental holonomies $IJ=-JI$.
The only negative plaquettes occur at the double wrap where
$IJI^{-1}J^{-1}=-1$. Every corrected plaquette is one, with
$W_\beta(1)>0$. In particular this field is admissible, is flat in
the represented connection and cannot be obtained from the identity
by periodic link signs. In the color axes of the Pauli matrices the three
spin times adjoint characters are
$$
 (-,+,-,-),\qquad (+,-,-,-),\qquad (+,+,-,-).
$$
Each has the full four-spin block at each momentum. A negative character
gives $(2k+1)\pi/N$ and a positive one gives $2k\pi/N$.
Writing $b=-1+\sum(1-\cos p_i)$, $r^2=b^2+\sum\sin^2p_i$ gives
$r^2=1+2\sum_{i<j}(1-\cos p_i)(1-\cos p_j)\ge1$.
The squared singular value is $s(p)^2=(1+b/r)/2\ge\sin^2 p_4/4$,
by splitting at $b=0$. Each four-spin block contributes $s(p)^2$
to $p_0(Q)$, accounting for the half power. The AP sine-square product
is $2^{4-2N}$ since the roots of $z^{N/2}+1$ are the doubled angles
with multiplicity two. Thus
$$
 s_{\min}(D(Q))\ge\tfrac12\sin(\pi/N),\qquad
 p_0(Q)\ge 2^{-12V(1-1/N)}.
$$
Any single period works by relabeling, with a spectator AP axis.

For $\Delta=\min(1/3840,\sin(\pi/N)/64)$, take every fundamental link within
operator chord $\Delta$ of its displayed reference. Each corrected face is
within $4\Delta$ of identity by telescoping. Each of eight Wilson hops
changes by at most $2\Delta$, so $\|\Delta H\|\le16\Delta$.
The sign resolvent difference on the two endpoints, both with
$H^2\ge1/2$, gives $\|\Delta D\|\le 8\sqrt2\Delta\le\sin(\pi/N)/4$.
Every singular value is at least half its reference value. Haar translation
of the [link-ball computation §§1–3](../overlap_adjoint_20261205/quantitative_normalization.md)
and the same bump integral over the $1/960$ ball yield, for every $\beta\ge0$,
$$
 Z_{B,0}\ \ge\
 (\Delta^3/24)^{4V}\,2^{-18V+12V/N}
 \left(\frac{\exp[\beta(1-1/(2\cdot960^2))-8/3]}{24\cdot960^3}\right)^{6V}>0.
 \tag{1}
$$
The complement contributes nonnegatively. This estimate alone incurs a
$\log N$ loss per site. A positive uniform lower bound on $p_0(U)$ for
every admitted field has not been used.

A warning about extrapolating the flat example is useful. With wraps
$(I,I,J,J)$ the binary skew form is the cross between the first two
and the last two axes, so $h=0$. Color 3 now has periodic combined
character on all four axes. The flat field has four exact complex zeros.
This is an admissible counterexample to inferring flat invertibility from
even parity alone.

## 2. A smooth reference for each of the 64 labels

We require, for all sufficiently large even $N$, reference links $Q$
with the following properties. Let $E$ consist of all outgoing wraps.
$$
 \begin{gathered}
 |E|\le4N^3,\quad \|1-Q_e\|\le C_*/N\ (e\notin E),\quad
 \|1-(-1)^{B_p}Q_p\|\le C_*/N^2,\\
 q(Q)=2h,\qquad \sigma_{2h+1}(D(Q))\ge c_*/N,\qquad
 \#\{j>2h:\sigma_j(D(Q))\le t\}\le C_* Vt^4\quad(t>0).
 \tag{2}
 \end{gathered}
$$
The single-period flat reference above also satisfies these estimates.
For the general construction choose an integral skew lift $M$ of $b$ with
$\operatorname{Pf}M=h$ over the integers. In order $12,13,14,23,24,34$
write the bits as $a,b',c,d,e,f$. Negate the $13$ entry when $af=0$,
negate the $14$ entry when $af$ and $b'e$ differ. The first two terms
of the Pfaffian then sum to their binary XOR, and addition of the signed
third term gives $h$. See `CenterFlux.integralLift`.

Use the unit torus as an auxiliary reference for this construction. In
real phase units take the potential
$$
 A=2\pi\sum_{\mu<\nu} M_{\mu\nu} x_\mu\,dx_\nu+\alpha\cdot dx.
$$
Here $\alpha$ is a fixed real constant to be chosen below. The oriented
real plane of this line and a trivial real line give the three colors.
For integer site coordinates $0\le x_\mu<N$ put
$$
 \phi_\nu(x)=
 \frac{2\pi}{N^2}\sum_{\mu<\nu}M_{\mu\nu}x_\mu+\alpha_\nu/N
 -\mathbf1_{x_\nu=N-1}\frac{2\pi}{N}\sum_{\rho>\nu}M_{\nu\rho}x_\rho ,
 \qquad Q_\nu(x)=\exp(-i\sigma_3\phi_\nu(x)/2).
$$
These are genuine periodic link variables on the finite graph. In the
adjoint the two charged lines see opposite phases. The last term is the
transition on the unit cell since $A(x+e_\nu)-A(x)$ is the differential
of $2\pi\sum_{\rho>\nu}M_{\nu\rho}x_\rho$. For $\mu<\nu$ the forward
curl of $\phi$ is $2\pi M_{\mu\nu}(N^{-2}-
\mathbf1_{x_\mu=N-1}\mathbf1_{x_\nu=N-1})$. Thus the elementary
fundamental sign on the double wrap is exactly the required one.
This proves the first line of (2) and strict positivity of the actual
gauge product eventually. Only the represented transports are used
in the following smooth spectral argument.

**Continuum nullity.** The neutral color has the ordinary four-axis AP
gap. In the charged lines the curvature is constant with real matrix
$\pm 2\pi M$. In an oriented orthonormal frame put this real matrix
in two skew blocks with entries $f_1,f_2$. The frame need not preserve
the period lattice. Its directional derivatives are defined globally.
On one block write $X,Y$ for the skew-adjoint derivatives with
$[X,Y]=i f$. Then $-X^2-Y^2\ge|f|$ by expanding
$(X\pm iY)^\dagger(X\pm iY)$. The Dirac square in positive convention
has block contribution $-X^2-Y^2-i f\gamma_X\gamma_Y$.
For nonzero $f$ a zero must lie in the $-1$ eigenspace of
$-i\,\mathrm{sign}(f)\gamma_X\gamma_Y$.

If $h=1$, both blocks are nonzero. The two required spin eigenvalues
fix one chirality, unchanged on reversing both charges. The continuum
Dirac index has magnitude one per line by the torus index formula
$\left|\int c_1^2/2\right|=|\operatorname{Pf}M|$
(the same Dirac index theorem used in [A09 §4](../overlap_adjoint_20261205/nonabelian_center_index.md)).
The spin line is flat. Hence there is exactly one zero per charged
line. If $h=0$ there is a nonzero primitive integer vector $v$ in the
kernel of $M$, also when $M=0$. The holonomy along the closed $v$-flow
is constant in the base point since contraction of curvature with $v$
vanishes. Choose $\alpha\cdot v$ off the finitely many phases modulo
$2\pi$ giving trivial combined holonomy for either charge. A zero would
have to be covariantly constant along $v$, by the nonnegative block
bounds and the free directions. Such a section vanishes. This gives
continuum nullity $2h$ in all cases.

**Excluding extra lattice zeros.** We only need the upper bound on
small-mode multiplicity. Apply the compactness argument of
[smooth singular values, (2) and the last section](../overlap_adjoint_20261205/smooth_thermal_singular_values.md)
to the represented bundle and the flat four-sign spin line. Here is the
extension in detail. Its hypotheses are smooth local unitary frames,
smooth edge transports and $O(N^{-2})$ represented face errors. They
hold in these bundles without a global fundamental lift of the continuum
connection. The form bound [low-mode count (3)](../overlap_adjoint_20261205/plaquette_low_mode_count.md)
uses only signed unitary hops and gives, with $\nabla_Q$ denoting
unscaled forward differences,
$$
 \tfrac12\|\nabla_Q u\|^2\le14\|Du\|^2+C N^{-2}\|u\|^2.
$$
If $N\sigma_{2h+1}\to0$ along a subsequence, take $2h+1$ orthonormal
right singular vectors from these slots. Localize by fixed smooth
cutoffs in charts. In those frames each link differs from one by
$O(N^{-1})$, and first differences of the cutoffs have the same bound.
Piecewise constant extensions of $N^2u$ now have bounded physical
difference quotients in $L^2$. Multilinear interpolation has bounded
$H^1$ norm by averaging those quotients and is $O(N^{-1})$ away in $L^2$.
Compactness on finitely many charts gives orthonormal strong limits
(the frame changes vary by $O(N^{-1})$ on a cell).

For smooth test sections sampled with $J_N f=N^{-2}f|_{\rm grid}$,
Taylor expansion of the transported tests gives
$H_0J_N f=-J_N f+N^{-1}J_N\not\nabla f+O_f(N^{-2})$
and the opposite first derivative for $H_0^\dagger$. Thus
$(H_0^\dagger H_0-1)J_N f=O_f(N^{-2})$. By the spectral gap, replacing
$(H_0^\dagger H_0)^{-1/2}$ by one on this test costs $O_f(N^{-2})$.
Using the literal half gives $2ND^\dagger J_N f=-J_N\not\nabla f+O_f(N^{-1})$.
Duality forces every limit into the continuum kernel, a contradiction.
A09 supplies at least $2h$ exact lattice zeros, so the first two spectral
assertions follow. On the subspace with $\sigma\le t$, the signed
Laplacian $L=\nabla_Q^\dagger\nabla_Q/2$ costs $\le14t^2+C/N^2$
in quadratic form. The diagonal heat bound for $L+N^{-2}$ from
[low-mode count](../overlap_adjoint_20261205/plaquette_low_mode_count.md)
is $192s^{-2}$ at time $s$, by absolute path weights on the periodic scalar
lattice. Min–max at $s=(t^2+N^{-2})^{-1}$ gives count at most
$C V(t^2+N^{-2})^2$. Below $c_*/N$ only the skipped slots occur.
This proves (2). The constants and onset may be chosen over the finite
list of labels. No numerical cutoff for that onset is asserted.

By continuity, (2), the all-field parity and the strict gauge collar,
$p^\natural_0$ is positive on a Haar-open neighborhood. In particular
$[m]Z_{B,m}>0$ eventually for **each odd label**. The pressure proof
uses much more of the integral than this neighborhood.
