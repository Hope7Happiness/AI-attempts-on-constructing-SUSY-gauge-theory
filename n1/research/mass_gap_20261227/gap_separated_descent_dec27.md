# From the overlap chiral ring to the separated two-site identity

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, adjoint overlap, Li Botao, operator. OpenAI Codex GPT-6.
Input main **387424cb8646ff0d0a29a94401ec3675a5fa11a5**. This supplies the
application hypotheses of [Uniform separation §3](gap_curl_locality_dec27.md).
Use the massless half-overlap Majorana integral, periodic links and spin antiperiodic
on all axes of [Common §1](../overlap_adjoint_20261205/overlap_antiperiodic_common_dec25.md),
its common selected limits and the zero vacuum energy density of
[Vacuum energy, Theorem 1](../overlap_adjoint_20261205/overlap_vacuum_energy_zero_dec26.md).
Retain the almost-every-coupling and coupling-dependent period selection.
All cited construction estimates and their November hypotheses remain inputs.

The relevant November bound is [Lemma 125.5](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf),
pp. 1020–1022, blob **693327be07b624cd7c98344da10f6c6bab533fbb**,
lines 55164–55256 of the layout text. Its insertion is bounded, eligible,
even, in a Euclidean slab of width $16Bw h_s$ with end margins $b h_s$ at
fixed resolution $s$ in that source. The proof bounds a reflected alternating
row independently of the preparation resolution by taking the large-power
root after the period limit. For this model use the actual graded extension
[Operators, Propositions 1 and 2](../overlap_adjoint_20261205/overlap_schedule_operators_dec26.md)
and [Energy norm, Proposition 2 and Theorem 2](../overlap_adjoint_20261205/overlap_schedule_expansion_operators_dec27.md).
We only use their energy bounds. In particular a slab norm has no implication
here for the locality of polar truncations at real time.

The continuum argument follows [Kai Xu, arXiv:2612.20720v2](https://arxiv.org/abs/2612.20720v2),
§§4–6 and Appendices A.4, B, C, source
`SYM_mass_gap_reviewed.tex` SHA-256
**8fc6803b050660df6e5c27e270f16cbc398f0145cf8c6dd6f942a8a4dfdb3b66**,
lines 778–1068 and 1422–1890.

## 1. Descendants with the original coefficients

Let $\varphi=\mathsf M_+$ be the chiral gluino bilinear and $R$ the axial vector
of [Algebra (13)–(18), (32)–(33)](../overlap_adjoint_20261205/overlap_supercharge_algebra_dec25.md).
Use [Curl (1)–(3)](../overlap_adjoint_20261205/overlap_curl_identity_dec27.md).
In the chosen pair of spin frames $\alpha,\beta=1,2$ and $\dot\beta=+,-$
are component labels. The dotted supersymmetry variations are
$q=\bar{\mathsf Q}_-$ and $q'=\bar{\mathsf Q}_+$, the undotted ones
$\mathsf Q_\alpha$. The derivatives are $p_\alpha=\partial_{\alpha+}$,
$d_\alpha=\partial_{\alpha-}$, with $\mathfrak c>0$ the coefficient of
$\partial_{\alpha\dot\beta}$ in the mixed bracket.
With the antisymmetric spin form $\epsilon$, the nonzero current coefficient
$\bar r$ and $\Lambda_\beta=\mathsf Q_\beta\varphi$, one obtains
$$
 \begin{aligned}
 q q' R_{\beta\dot\beta}
 &=-\tfrac{2\bar r\mathfrak c}{3}
   (\epsilon_{+\dot\beta}d_\beta+\epsilon_{-\dot\beta}p_\beta)\varphi
    +\tfrac{4\bar r}{3}\epsilon_{+\dot\beta}q\Lambda_\beta\\
 &=-\tfrac{2\bar r\mathfrak c}{3}\epsilon_{-+}
       \partial_{\beta\dot\beta}\varphi ,\\
 q'R_{\beta-}-q R_{\beta+}
 &=-2\bar r\epsilon_{+-}\Lambda_\beta
    +\tfrac{8\bar r}{3}\epsilon_{+-}\Lambda_\beta
  =-\tfrac{2\bar r}{3}\epsilon_{-+}\Lambda_\beta .
 \end{aligned} \tag{1}
$$
Thus the one-form in Xu's descent, evaluated with the source charges, satisfies
$$
 \begin{aligned}
 a_\mu&=-\frac{3}{2\bar r\mathfrak c\,\epsilon_{-+}}q'R_\mu,
 &q a_\mu&=\partial_\mu\varphi,\qquad q\varphi=0,\\
 a_{\beta+}&=\mathsf a_\beta,
 &a_{\beta-}&=\mathfrak c^{-1}\mathsf Q_\beta\varphi
       -\frac{3}{2\bar r\mathfrak c\,\epsilon_{-+}}q R_{\beta+},\\
 d_\beta a_\mu-\partial_\mu a_{\beta-}
 &=q\left(\mathfrak c^{-1}\mathsf Q_\beta a_\mu
        +\frac{3}{2\bar r\mathfrak c\,\epsilon_{-+}}\partial_\mu R_{\beta+}\right),\\
 p_1a_{2+}-p_2a_{1+}&=qB_* .
 \end{aligned} \tag{2}
$$
Here $\mu$ is a vector component, $B_*$ the spin-two primitive in Curl,
Theorem 1. Use these primitives for the two-form $b$ with
$\partial_\nu a_\mu-\partial_\mu a_\nu=q b_{\nu\mu}$, antisymmetrizing
with factor $1/2$ when both slots are minus. They are linear in the
component labels of a two-form for the fixed spin frame.

For almost every sector of
[Sectors, Theorems 3 and 4](../overlap_adjoint_20261205/overlap_schedule_sectors_dec26.md)
the real-time fields have the domain, spectrum, adjoints, graded locality and
charge variations in Operators (5)–(9). The local vectors are a core for all
energy powers. Indeed convolve their time translates with a compact smooth
kernel. This is a bounded map from Hilbert norm to each graph norm. Riemann
sums converge there for each smooth local vector, and then an approximate
identity gives graph density. The shifted field $\sigma=\varphi-v$ uses
the individual sector expectation $v=z_\varphi(\lambda)$, with $\lambda$
the sector label.

## 2. The finite part and the two sectors of spin

Take the two sites $x=X+rw/2$, $y=X-rw/2$ about the center $X$,
initially on a Euclidean unit direction $w$. The subscript on a
field will also denote contraction with a direction when indicated.
Use the center derivative $\partial_\mu$ and set, as in Xu (5.1)–(5.3),
$$
 \Phi_r=\varphi(x)\varphi(y),\quad
 U_\mu(r)=a_\mu(x)\varphi(y)+\varphi(x)a_\mu(y),\qquad
 qU_\mu(r)=\partial_\mu\Phi_r .
 \tag{3}
$$
For displacements $d_1,d_2$ of the two sites $x_1=x,x_2=y$
(the $d_i$ in this calculation are vectors), $a_{i,d_i}$ denotes
$d_i^\nu a_\nu(x_i)$. Write $V,Z'$ for the displacement primitives.
The product rule gives
$$
 \begin{aligned}
 V&=a_{1,d_1}\varphi(y)+\varphi(x)a_{2,d_2},\\
 Z'_\mu&= b_{1,d_1\mu}\varphi(y)+\varphi(x)b_{2,d_2\mu}
           +a_{1,d_1}a_{2,\mu}+a_{2,d_2}a_{1,\mu},\\
 \delta U_\mu&=\partial_\mu V+qZ'_\mu .
 \end{aligned} \tag{4}
$$
For example the variation of $a_{1,d_1}a_{2,\mu}$ is
$(\partial_{d_1}\varphi)(x)a_{2,\mu}-a_{1,d_1}(\partial_\mu\varphi)(y)$.
The minus cancels the derivative on the other factor in $\partial_\mu V$.
All products are kept at distinct sites.

For the collision use
[Expansion, Theorem 1](../overlap_adjoint_20261205/overlap_schedule_expansion_dec27.md)
and Energy norm (5), (20). They give a common finite-dimensional space
of local coefficients including the identity with remainder between
powers of $1+H$ bounded by $c r^\delta$ for some $\delta>0$ at spatial
separation, by choosing the order above the sum of field dimensions.
The absolute power is uniform on compact sets of the disjoint shapes.
Use the rotation average (20) before taking finite parts. Each angular
coefficient is a finite sum of spherical harmonics, since the field
labels and spaces of coefficients carry finite-dimensional
representations. Fix one linear extension of ordinary limits to the span
of the finitely many radial functions, including the scalar expectations,
their primitives integrated from the lower endpoint to one with measure
$dr/r$, and the components of $Y_r$ below. Such an extension exists by
extending a basis of the subspace of convergent combinations. Include
the rotated tensor components and the conjugate functions, using a real
extension on real and imaginary parts. On the remainders use the ordinary
limit. This prescription preserves all finite linear identities.
For example if a combination of local fields has a limit in all separated
tests, its coefficients modulo null fields converge by a finite separating
family of tests. Center derivatives, adjoints and charge variations preserve
the error with larger fixed energy weights by the polynomial bounds and
the spectral theorem. For the charge action in separated Euclidean tests
one can equivalently insert the fixed surrounding current shell of
[Symmetry (1)–(2)](../overlap_adjoint_20261205/overlap_schedule_symmetry_dec26.md).
At zero vacuum energy it acts without a scalar shift.

Take the angular mean with normalized rotation measure, then this finite
part, denoted by subscript zero. By [Ring, Theorem 2](../overlap_adjoint_20261205/overlap_chiral_ring_relation_dec27.md)
the separated difference $\Phi_r^{\rm av}-\xi\,1-qY_r$ tends to zero,
where $Y_r$ belongs to the indicated finite-dimensional space of
left scalars of dotted weight $1/2$. Hence, with $Y$ its finite part,
$$
             \Phi_0=\xi\,1+qY,\qquad q(U_{0,\mu}-\partial_\mu Y)=0 .
 \tag{5}
$$
For clarity, although the coefficients of $Y_r$ may diverge,
the averaged local expansion of $\Phi_r$ differs from $\xi\,1+qY_r$
by a coefficient vector tending to zero, by the same separating tests.
In a sector its expectation tends to $v^2$, because the two chiral
insertions have that expectation for every separation by Sectors (6).
One may take the finite part in the common theory first and only then
disintegrate. To justify the expectation assertion without assuming
convergence for nonspatial separations on each fiber, at every fixed
small $r$ the expectation of the covariant local expansion on the sector
is independent of $w$ by invariance. At a spatial direction its difference
from $v^2$ tends to zero by the energy remainder. Thus $v^2=\xi$ for
almost every sector. The identity and field parts are fixed in the
original algebra, even when the map to the sector has a kernel.

The $\alpha+$ component in (5) has left spin $1/2$ and right weight one.
By Ring, Theorem 1(a), it equals $q$ of a left spin-$1/2$ field of
right weight $3/2$. Indeed the projection onto that spin and weight in
a primitive suffices, since $q$ preserves the left representation and
lowers the right weight by $1/2$. Split $Y$ into dotted spin $1/2$,
linear in the polarization $z$, and $Y_>$ of dotted spins at least
$3/2$. The latter may also involve the second spinor of the frame.

For angular motion take $d_1=r\delta w/2$, $d_2=-r\delta w/2$ in (4).
The two displacement primitives are one-forms on the sphere. Superscript $0$ denotes
their directional finite parts. Integrate (4) against angular tests,
moving the derivative onto the tests before the finite part. On the
nonconstant harmonics the inverse Laplacian exists. With
$\mathcal L=\Delta_{S^3}^{-1}\operatorname{div}_{S^3}$ of mean zero,
$$
 U_\mu^0(w)-U_{0,\mu}
      =\partial_\mu\mathcal L V^0+q\,\mathcal L Z'^0_\mu .
 \tag{6}
$$
This use of the sphere is entirely on local coefficients.
For radial motion now use a spatial $w$ and $d_1=rw/2$, $d_2=-rw/2$.
Integrate (4) from a positive lower endpoint to one with $dr/r$ and
take the same finite part. This is legitimate for the remainders since
$\int_0^1 r^\delta dr/r=1/\delta$. On spatial rays Energy norm §6
identifies the products with real-time forms at spacelike separated sites.
Identities for center derivatives at a common time follow by covariance
and the energy powers. Equivalently take a smooth center time smear
before the two endpoint limits.

Choose the null direction $n=u z$, with $u$ conjugate to $z$ in the
real null frame, $n^0=1$, $n\cdot w=0$. Combining (5), (6) and the radial
integral yields
$$
                U_n(1)=\partial_n K_w(z)+qZ_{w,n}+\partial_n Y_>.
 \tag{7}
$$
Here $K_w$ consists of the spin-$1/2$ part of $Y$, the angular primitive
$\mathcal L V^0$ and the radial primitive from $V$. Each is linear
in $z$ before taking the derivative. $Z_{w,n}$ consists of the primitive
of (5), the angular primitive in (6) and the radial primitive from $Z'_n$.

Under the boost fixing $w$, with the sign convention of Uniform separation
§2, the two plus directions have weight $1/2$ each and the two minus
directions $-1/2$. In (2), $a_n$ has weight $3/2$, $a_w$ weight $1/2$.
For $b_{wn}$ the two transverse components are supplied respectively by
$B_*$ and by the mixed primitive of (2) with the highest undotted index.
Both have weight two. Hence the radial primitive $Z_{w,n}$ has weight
two, as does the primitive of (5). For the angular primitive note that
the tensor formula (2) is equivariant with the spin frame transformed
along with the indices. The map $\mathcal L$ commutes with rotations.
At fixed $w$ the finite-dimensional local coefficient maps intertwine
the stabilizer and hence its complexified Lie algebra. Taking the boost
fixing $w$ gives the same weight, including the transverse displacement
slot contracted in the angular divergence. A fixed boost preserves the
energy remainder with an enlarged constant by the spectrum condition.
Thus the finite-part integrals have the announced covariance.

## 3. Bounds and locality of all the smears used in (7)

For a point form with polynomial energy bounds, localized in a bounded
region, the block estimate (13) of Uniform separation follows in the same
way in any fixed units. In particular compact time smears of a point field
at fixed spatial position are operators on $\mathcal D_\infty$. One can
first mollify in space with $L^1$ cost one. On a fixed band the mollifier
tends to the identity in norm since the spatial momenta are bounded.
Increasing the energy weight absorbs the remaining tails. Graded locality
extends by composition on the smooth domain. The point bound used here
is Energy norm (6), converted to powers by (19) there.

Here is the separated-product bound needed for arbitrary intermediate
energies. Work in units in which a finite number of sites have spatial
distance bounded below and each factor has uniform polynomial point bounds.
For their product between external energies at most $L$, resolve the
time transfers by a smooth dyadic partition according to the largest
modulus $K$. For $K>c(1+L)$ the total transfer is at most $L$ in modulus,
so some factor lowers by at least $c'K$. Cover the contributing compact
set after division by $K$ by finitely many product boxes of small fixed
width so that a specified factor in each lowers by at least $c'K/2$.
One such decomposition is to take a difference of products of low
cutoffs at $2K$ and $K$ and telescope it into products with one annular
factor. Partition each interval into subintervals of width less than
$1/(20k)$ in the divided variable for $k$ sites, with a sufficiently
small support enlargement. Boxes missing the possible total transfer
give zero by the spectral theorem, and the width can be further reduced
depending only on $k$. The time kernels of the boxes have the form
$K h(Kt)$ with $h$ from a bounded Schwartz family.

Move the lowering factor to the right with graded signs. To justify
each exchange, truncate the kernels of both participating factors to
time supports shorter than one quarter of the lower spatial distance.
The truncated factors graded commute. For each fixed seminorm and
each $N$ the tails have that seminorm bounded by $c_N K^{-N}$,
by Schwartz decay. The other factors cost at most fixed powers of
$1+K$ by the block bounds applied successively, allowing higher input
energy powers. The exchanged full factor at the right annihilates
the band for $K$ sufficiently large compared with $L$. The finite
number of shells up to $c(1+L)$ costs a polynomial in $1+L$ by
the same block bounds. This proves a uniform polynomial estimate
without deleting high intermediate bands. The proof works with any
fixed number of charge variations and derivatives, which have the
corresponding polynomial bounds from the algebra and spectral condition.

To see locality in the precise domain sense, replace the individual
time deltas first by compact mollifiers of width less than one eighth of
the spatial margin. The preceding proof is uniform for these mollifiers
by convolution of the box kernels, using truncation outside one third
of the margin. At fixed external energy, use the summable tail first,
then convergence on the finitely many boxes. For a common smooth compact
center time smear the block bounds (13) pass this convergence to maps
on $\mathcal D_\infty$, with uniform control of each output energy norm
by a fixed higher input norm. This identifies the product with the
spacelike restriction obtained by continuation in Energy norm §6,
since the mollified spacelike Wightman functions have the ordinary
restriction on the local core. The supports converge into every
slight enlargement of the segment. Products of these operators, their
adjoints, rotations and charge variations therefore obey graded
locality at positive spacelike margin.

For the finite-part $Z_{w,n}$ the same argument applies on the segment
with a fixed positive lower endpoint. As that endpoint goes to zero,
subtract the integrated local coefficients explicitly and add their
finite parts. All subtractions are supported at the center. The
remaining error from $0$ to $b$ is bounded by $c b^\delta/\delta$
between fixed energy powers. Charge variations, time derivatives
and adjoints obey the same bound with larger powers. After compact
time smearing, (13) again gives convergence in each output graph norm
with a higher input norm. This proves the same locality and polynomial
bounds for the primitive, its adjoint and every fixed number of variations.
It also proves them for products of the relatively translated smears
on bounded sets of translations used in (3)–(4) of Uniform separation.

## 4. The large end and the transfer identity

On $[0,E]$ with $0<E\le1$, (7) of Uniform separation applied to the axial
vector, and the absence of its vacuum mean, give $\|P_E R_\mu P_E\|\le cE^2$.
Equation (2) gives $\|P_E a_\mu P_E\|\le cE^{5/2}$.
For $\sigma$ divide $q a_n=\partial_n\varphi$ on a transfer shell of radius
$t$ by the component of modulus at least $ct$. The bound is
$c\sqrt E E^{5/2}(t/E)^{3/2}/t=c E^2(t/E)^{1/2}$, since $a_n$ is an
extreme component of weight $3/2$. Sum and center in the sector.
The mixed primitive in (2) is bounded by $cE^3$ by a charge or a
derivative. For $B_*$ use the point bound (7) of Uniform separation
at dotted spin two, with zero vacuum mean. Thus
$$
 \|P_E\sigma P_E\|\le cE^2,\qquad
 \|P_E b_{\nu\mu}P_E\|\le c E^3 .
 \tag{8}
$$
A field of exponent $\Delta$ in these inequalities, multiplied by
$r^\Delta$ in units of energy $rH$, has uniform polynomial bounds
for $r\ge1$. For energies $L\le r$ use the low bound at $L/r$.
For $L>r$ absorb $r^\Delta$ in $L^\Delta$. Each variation by a scaled
charge costs at most $c\sqrt L$ on the band. Hence §3 applies uniformly
to the scaled fields at separation one.

With $d_1=rw/2$, $d_2=-rw/2$ in (4), replace the two undifferentiated
$\varphi$ factors in $V,Z'_n$ by $\sigma$, keeping both quadratic odd
terms unchanged. This gives $N_r,M_r$ respectively. Then
$$
 \begin{aligned}
 W_r&=a_n(x)\sigma(y)+\sigma(x)a_n(y),\\
 \frac{dW_r}{d\log r}&=\partial_n N_r+qM_r,\\
 2v\cos(k\cdot w/2)a_n
   &=\partial_n\left(K_w+\int_1^R N_r\,\frac{dr}{r}\right)
     +q\left(Z_{w,n}+\int_1^R M_r\,\frac{dr}{r}\right)
     +\partial_nY_>-W_R .
 \end{aligned} \tag{9}
$$
The last line subtracts $W_1$ from (7), using the two translation
phases at unit distance at transfer $k$. The removed terms are
exactly the linear fluctuations. For $r^4 M_r$ the powers are
$4+1-3-2=0$ and $4+1-5/2-5/2=0$. For $r^{9/2}W_r$ one has
$9/2-5/2-2=0$. Section 3 proves precisely the uniform bounds used in
(8) of Uniform separation. No integral estimate for $N_r$ is needed.

## 5. Eliminating the separate gradients

Assume $v\ne0$. On all sufficiently small transfer shells, the inverse
of $2v\cos(k\cdot w/2)$ and its derivatives in the divided momentum
are bounded for unit $w$. For each such spatial direction the first
term of (9), after division, is the derivative of a spinor linear in $z$.
The spinor can depend on $w$. Use Xu C.3 as follows.

Write the polarized descendant as $A(u,z)=u^\alpha A_\alpha(z)$
with $A_\alpha(z)$ quadratic in $z$, and the component of transfer as
$k(u,z)=u^t k z$, with $k$ the two by two spin matrix.
On the circle $u^t w z=0$ the difference from $k(u,z)Y_w(z)$, with
$Y_w$ linear, is measured by (9) without its gradient. To determine the
kernel, assume all these differences vanish. The matrix $w$ is invertible.
Substitution of the skew rotation of $wz$ for $u$ gives a binary cubic.
Four distinct projective samples force it to vanish. Dividing out
the bilinear equation of the circle gives
$$
 A(z)=kz\,Y_w(z)+wz\,L'_w(z)
$$
with $L'_w$ linear. Indeed the entries of $wz$ are coprime independent
linear forms, so the vanishing determinant implies this last factorization.
The cubic $\det(kz,A(z))$ is divisible by $\det(kz,wz)$.
At nonzero $k$ the latter quadratics range over at least a pencil on
the spatial hyperplane. For invertible $k$ the kernel of the linear
map in $w$ is the line of $k$. For rank one it consists of matrices
with image in the image line of $k$, and the trace constraint removes
one dimension since trace is nonzero on some such matrix. Thus the
complex rank on the spatial hyperplane is at least two, also giving
infinitely many projective classes on its real form.
Four nonproportional nonzero quadratic divisors of a binary cubic
are impossible. Hence the determinant vanishes, and $L'_w=0$ on
each chosen circle. In particular this proves divisibility by $kz$
even for rank one.

Choose four circles with those distinct quadratics and four distinct
samples per circle away from the zeros of $k(u,z)$. The kernel of the
joint measurement on $A$ and the four independent $Y_w$ is just the
two-dimensional common gradient. After rescaling $k$ to unit length
and absorbing its modulus into each unknown gradient, the rank is
constant locally. Invert a nonzero maximal minor and use that the curl
annihilates the kernel. A finite partition on the compact transfer sphere
gives smooth uniformly bounded recovery multipliers on each divided
shell. Restoring the modulus for the curl costs one factor of the shell
radius. There is no division by invariant mass.

The remaining application of (9) is [Uniform separation](gap_curl_locality_dec27.md).
The hypothesis $v\ne0$ enters at the division in this section.
