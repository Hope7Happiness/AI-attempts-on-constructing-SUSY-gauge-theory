# Antifields and the undivided master defect

## 1. The differential on the original density

Use [the centered proof](centered.md) and [the link connection](marks.md).
All equation slots are included in this note. Give the even link
directions $X_a$ odd antifields $b_a$ and the odd Majorana directions
even antifields $p_i$ as before. The link label includes the site, axis
and color. If $[X_a,X_b]=f^c_{ab}X_c$, sum repeated indices and use

$$
 \delta=L_i\partial_{p_i}+\nabla_a\partial^L_{b_a}
  +\tfrac12 f^c_{ab} b_c\partial^L_{b_b}\partial^L_{b_a}.
 \tag{1}
$$

Here $\nabla_a=\nabla_{X_a}$, all odd letters and odd derivatives
anticommute across lists, and $b_a$ multiplies on the left. On a
coefficient at fixed antifields the scalar gauge weight $w$ is part
of the density. In particular $X_a(wE)$ differentiates both factors.
Admit arbitrary compactly supported smooth coefficients in the
neighborhood where the Wilson kernel has its original gap. The supported
law and its marked derivatives are of this kind. Extension by zero is
used only for supported densities. The integration by parts statement
uses the original invariant product Haar measure.

Define $z_i=\sum_j C_{ij}p_j$. Under $\mathcal T_D=e^A T$ the
differential is exactly

$$
 \delta_0=\partial^L_{\lambda_i}\partial_{z_i}
        + X_a\partial^L_{b_a}
        +\tfrac12 f^c_{ab} b_c\partial^L_{b_b}\partial^L_{b_a}.
 \tag{2}
$$

Indeed $\mathcal T_D L_j \mathcal T_D^{-1}
 =(C^{-1})_{ji}\partial^L_{\lambda_i}$, and
$\partial_{p_j}=C_{ij}\partial_{z_i}$. The paired deletion term
squares to zero and anticommutes with both remaining terms.
On $b_a b_b F$ with no other antifields, the link differential is
$b_b X_a F-b_a X_b F+f^c_{ab}b_c F$. Its next action is zero by
the commutator. On arbitrary wedges disjoint deletions cancel in
opposite orders, the same two-index cancellation applies with
spectators, and each three-index coefficient is the Jacobi sum.
Thus $\delta^2=0$. At zero antifield degree every boundary integrates
to zero. The construction uses an invertible exponential in the odd
letters and **never** a reciprocal scalar gauge weight.

## 2. Gauge symmetry and what the fermion reduction retains

Let the site group act simultaneously on links, Majorana variables,
the auxiliary contact, all actual endpoints and frames, and on $b,z$
by the corresponding change of tangent basis. The adjoint matrices
are real orthogonal. $C$ is preserved, the overlap transforms by
conjugation, the link frame transforms at the outgoing endpoint, and
the structure tensor is invariant. Thus (2), the change of basis and
(1) are equivariant. For formal site ghosts $c^\alpha$, take a Lie
action $R_\alpha$ on the full list with bracket
$g^\gamma_{\alpha\beta} R_\gamma$. Then

$$
 d_{\rm g}=c^\alpha R_\alpha-\tfrac12
 g^\gamma_{\alpha\beta} c^\alpha c^\beta\partial^L_{c^\gamma},
 \qquad d_{\rm g}^2=0,\qquad d_{\rm g}\delta+\delta d_{\rm g}=0.
$$

The first square follows from the action and Jacobi. The mixed
equation follows from equivariance and odd ghost order. This includes
the infinitesimal action on antifields. Applying a ghost differential
only to the scalar source while holding charged slots fixed would not
give that calculation.

At fermionic antifield degree zero one may take the quotient by the
fermionic boundaries. The map is coefficientwise $\omega_D$, also
on the gauge antifields. By [the contraction](centered.md) it is
onto the scalar coefficients, with kernel exactly those boundaries.
There are no higher fermionic homology groups. The residual link
differential is precisely the link part of (2) on these scalar
densities by [Marks (2)](marks.md). To see this also for total
homology, filter by the number of $b$'s. The finite filtration has
first differential $q$, leaving a single row and then this link
differential. All subsequent differentials have zero source or target.
Equivalently the projection which keeps only $p$-degree zero and
applies $\omega_D$ is a chain map inducing this isomorphism.
All maps preserve compact support in the link coordinates. The
computation works on site invariants as well, since simultaneous
compact averaging preserves primitives of invariant boundaries.
The averaging is a projection on source representations.

Before adding positive ghosts the degree-zero answer on the full
supported coefficient module is the scalar densities modulo sums of
the $X_a$ derivatives of supported densities, with invariants taken
if requested. This statement keeps the chosen support neighborhood.
It does not assert that every zero integral on a disconnected
neighborhood is such a sum. Nor does it discard possible higher link
or site ghost homology, or assert a classical regular sequence on the
gauge quotient.

## 3. Coupling the actual supervariations

For an odd vector field $V=v^a X_a+u^i\partial^L_{\lambda_i}$, put
the antifield first and use the following insertion in the bare
coordinates of (2),

$$
 I_V=b_a v^a+z_i u^i,\qquad
 \mathcal L_V=[\delta_0,I_V].
$$

Here $v$ is odd, $u$ is even, $I_V$ is an even multiplication, and
brackets are graded commutators. On a density with no antifields,
$\mathcal L_V=V+(X_a v^a+\partial^L_{\lambda_i}u^i)$.
For an even field $W=w^a X_a+t^i\partial^L_{\lambda_i}$ put
$I_W=b_a w^a-z_i t^i$. The minus is needed for the left derivative
of an odd coefficient. In the centered coordinates all multipliers
in bare letters become the same polynomials in $\ell$. In particular
the even exponential $e^A$ adds no extra multiplier to $I$.

For two odd fields $V,V'$ one has

$$
 [\mathcal L_V,I_{V'}]=-I_{[V,V']},\qquad
 [\delta_0,\mathcal L_V]=0,\qquad
 [\mathcal L_V,\mathcal L_{V'}]=[\delta_0,I_{[V,V']}]. \tag{3}
$$

Here is a direct sign check. After subtracting its zero-order
divergence $\mathcal L_V$ is a derivation extending $V$ and its
antifield actions are

$$
 b_d\longmapsto b_a X_d v^a+z_i X_d u^i-f^c_{ad} b_c v^a,\qquad
 z_j\longmapsto -b_a\partial^L_{\lambda_j}v^a+
                         z_i\partial^L_{\lambda_j}u^i .
$$

For example, in $\delta_0(b_a v^a b_d)$, moving $v^a$ across $b_d$
gives the minus on the bracket. The ordinary first-order product
rule for the displayed extension follows by canceling the terms
where both derivatives in (2) fall on the test instead of on
$I_V$. Acting on $I_{V'}$ gives the first identity of (3), including
the bracket of the invariant frames. The other two follow by the
square-zero identity and graded Jacobi. In particular, for a formal
commuting linear combination $Q$ of the original odd charges,

$$
 e^{-I_Q}\delta_0 e^{I_Q}
  =\delta_0+\mathcal L_Q-\tfrac12 I_{[Q,Q]}. \tag{4}
$$

The next commutator vanishes by supercommutativity. This is a formal
power series in external sources. The same equation holds by conjugation
on the centered side with (1). It is compatible with the gauge ghosts
for equivariant supervariations. The differential in (4) still squares
to zero. Its value on the regulated density need not vanish. Its
linear coefficient is the complete Ward defect computed
[below in physical units](ward.md). Its quadratic coefficient retains
the entire finite-lattice bracket, including any equation, gauge,
translation and residual terms.

For example, expand $Q=\sum_\alpha t^\alpha Q_\alpha$ with commuting
spinor components. The link component of $[Q_\alpha,Q_\beta]$ is
$Q_\alpha v_\beta^c+Q_\beta v_\alpha^c+
 f^c_{ab}v_\alpha^a v_\beta^b$. The gluino component is
$Q_\alpha u_\beta^i+Q_\beta u_\alpha^i$. These include variation
of the transported endpoint and all clover leaves. A specified
translation vector and gauge vector can be subtracted from these
two expressions and carried as their own insertions by linearity.
No identification of their difference with zero is used here.
The consistency equation obtained by applying the differential in
(4) twice is exact, including at a vanishing scalar weight.

## 4. Why the first insertion cannot be computed on the scalar quotient

The homological reduction of §2 does not turn the supervariation
itself into an operation on its scalar answer. On degree-zero
densities in the bare coordinates, for the physical variation of
[Ward (11)](../overlap_adjoint_20261205/ward20_current_and_defect.md)
one has

$$
 \{\mathcal L_Q,\partial^L_{\lambda_i}\}
     =(\partial^L_{\lambda_i}v^a)X_a.
$$

Indeed the divergence is zero, $u$ is independent of $\lambda$, and
the terms differentiating the test twice cancel. Consequently the
partial Berezin value of the varied source depends on its first
bare moments. The correction is precisely the mixed antifield
coefficient of (3).

There is an obstruction on invariant sources already. Choose a
smooth real gauge-invariant plaquette test $f$ with $Qf=w_i\lambda_i$
nonzero on a supported open set. Such a test exists on an ordinary
box with distinct plaquette vertices. Vary just one link of this
plaquette by a small nonzero angle in one color inside the open
collar, take $\xi$ at its starting corner, and choose a nonzero
spinor. The two incident outgoing derivatives at that corner have
opposite nonzero coefficients in the same color. The spin matrix
$C(\gamma_\mu-\gamma_\nu)$ is invertible by the Clifford relation.
Thus the chosen derivative is nonzero. Take a smooth nonnegative
invariant density $a$ supported there and positive somewhere on this
nonzero set, using the invariant neighborhood and compact averaging.
Let $\Lambda$ be the oriented top monomial and take

$$
 F=a\sum_i\bar w_i\,\partial^L_{\lambda_i}\Lambda .
$$

The real orthogonal transformations on each color triplet preserve
the contraction and the top form. The unmarked Berezin value of $F$
vanishes pointwise. But with the Haar integration included,

$$
 \int f\,\mathcal L_Q F=-\int(Qf)F=-\int a\sum_i|w_i|^2\ne0.
$$

Here $\lambda_j\partial^L_{\lambda_i}\Lambda=\delta_{ij}\Lambda$,
and the first equality uses the exact zero divergence. The example
can be written as a weighted source without dividing by the weight.
Choose $a=w\,a_0$ inside the positive collar and apply
$T^{-1}e^{-A}$ to the coefficient $a_0\sum_i\bar w_i\partial_i\Lambda$.
It is a finite polynomial at that volume. This is a counterexample
on the full regulated algebra, without a bounded-degree continuum
claim. A scalar reduction made before recording the transformation
moments cannot recover them from that scalar alone.
