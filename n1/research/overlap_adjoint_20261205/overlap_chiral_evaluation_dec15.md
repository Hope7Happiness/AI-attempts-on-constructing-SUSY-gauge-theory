# Simultaneous point evaluation of the charged overlap kernel

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14 and C18
at D01, D02 and E11. Human operator Li Botao.
OpenAI Codex GPT-6 /root, analysis and exact checks.
15 December 2026, Los Angeles. Input main
**b3da1888b995c2c71798c42c49218e4749b12270**.

## 1. A smooth field at specified physical positions

Use [the ordered chiral coefficient (1)–(3)](overlap_chiral_positions_dec15.md)
**c480bc750f47d20342d9b38fca2e3aedcc6e1d87**
at **5fca3f95658c2a8f1e97124bda8eed37971401c4**.
Keep the original thermal adjoint half overlap $D$,
positive Majorana exponent, collar, charge and full
orientation, $N=32\cdot3^j$, $a=1/N$, $V=N^4$.
For an integer $k\ge1$ put $d=2k$ and fix the chirality.
Let $K$ be a compact set of ordered $d$-tuples on
the unit physical torus on which no four entries
coincide. For instance $K$ can require each group
of four to have diameter at least a fixed $\rho>0$.
There is no separation condition for $d=2$.
Prescribe all fundamental terminal transports $W$ on
the period-32 lattice in the
[exact fiber convention](prescribed_terminal_fibers.md)
**718d246e8b1b3efb296092be155404560c2f35f7**.

For all sufficiently large $N$, every such $W$ and
every tuple $(x_1/N,\ldots,x_d/N)\in K$ of fine sites,
there are true edge transports of a smooth connection
in this fiber with exactly $4k$ complex zero modes of
the specified chirality, no other zero modes and
next singular value at least $c/N$. For the
orthonormal kernel frame $E$ there is a choice $I$
of one color line per label, distinct at repeated
sites, such that the $2d$ complex evaluation rows
$E_I$ obey

$$
 \boxed{\displaystyle
 cN^{-2}\le\sigma_{\min}(E_I)\le\|E_I\|\le C N^{-2},
 \quad
 cN^{-4d}p_{\rm red}
 \le B(\mathbf1_{x_1},\ldots,\mathbf1_{x_d})
 \le C N^{-4d}p_{\rm red}.}                                         \tag{1}
$$

The indicator denotes the physical grid point of the
stated site. Here $p_{\rm red}$ is the product of
square roots of nonzero singular values, and $B$ is
the fixed-field centered coefficient. The constants
depend on $K,k$. The smooth fields come from finitely
many compact families. No average over positions or
assumption of a smooth typical gauge field occurs.

The [thermal comparison (1)–(2)](smooth_thermal_singular_values.md)
**154a1450f519a8c53060da8484afc4ce9901749d**
gives strong square-integrable compactness and the
gap at a minimal kernel. Point evaluation needs more.
We prove a continuum rank assertion first, then
construct a corrected sample with unweighted lattice
error $O(a^3)$ even at a single site.

## 2. Continuum fields on the prescribed fiber

Write $\mathcal D=\gamma^\mu\nabla_\mu$ for the
continuum thermal adjoint Dirac operator, with the
Euclidean action of [the November Weyl blocks, lines 12–33](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Cliff.lean#L12-L33)
**aaea3fc5d8732937cb78b2bf3ab4575ca3fae30d**.
Use its restriction $T$ from the selected Weyl
chirality to the other. Apply the disjoint-ball
construction at the beginning of
[chiral saturation](full_chiral_saturation.md)
**8a588c150559a6fea12a66a8c7740a39c4cb06f9**.
Only its smooth construction is used, so the
terminal projection rank does not limit $k$.
In detail put $k$ small disjoint charge-one balls
of the same duality inside one terminal cell and
keep a flat thermal cylinder. By
[the clutching and coercivity calculation](thermal_charge_one.md)
**0fe92b78b7991192b601a93c7a769c1a06405871**
the unwanted Weyl square is bounded below by half
the covariant gradient square for sufficiently small
instanton sizes at fixed balls. The cylinder gives
a fixed Poincaré bound. Choose the duality for which
$T^*$ has no kernel and the adjoint index gives
$\dim_{\mathbb C}\ker T=4k$. In an open subball the
curvature has two linearly independent real color
components at every point. Indeed the uncut inner
potential has leading term
$\operatorname{Im}(\bar x\,dx)/\rho^2$ at its center
for size $\rho$. The three radial-coordinate planes
there have curvatures in the three imaginary quaternion
directions with magnitude $2/\rho^2$.

To obtain $W$, perturb the connection in disjoint
short tubes around the middle parts of the terminal
edges, outside this subball. In a parallel frame along
each edge use a longitudinal bump with integral one
times a Lie algebra logarithm of the required relative
transport, with the sign for that transport. Its norm
is at most $\pi$. A transverse cutoff equal to one
on the edge gives exactly the required transport.
For fixed longitudinal length, shrinking the transverse
radius sends the fourth-power integral of the perturbation
to zero uniformly in $W$. There are finitely many edges.
Indeed the volume per tube is bounded by a constant
times the cube of its transverse radius. For an
opposite Weyl field $v$, the original coercivity and
the four-dimensional Sobolev bound give
$\|v\|_4+\|v\|_2\le C\|T^*v\|_2$ using the scalar
gradient inequality for $|v|$. Hölder then absorbs
the change of $T^*$ into half this lower bound, in
the sense $\|\Delta T^* v\|_2\le\|T^*v\|_2/2$.
The index is unchanged. All sufficiently small smooth
perturbations supported in the interior subball also
preserve surjectivity and the two curvature directions.

## 3. Why an evaluation deficiency can be removed

Fix one physical tuple in $K$ and $W$. Choose one real
unit color at each label, orthogonal colors at repeated
points, in smooth local frames. Let $L$ evaluate a
smooth selected Weyl field on those lines. Its target
has $2d=4k$ complex coordinates. The adjoint $L^*$
on this target gives a sum of point distributions.
It is injective by the chosen orthogonality.
Vary the smooth gauge connection only in an open
ball in the curvature subball missing all marked points.
Work in a small open set of perturbations preserving
§2. Choose one with largest complex rank of
$L|_{\ker T}$, possible since the ranks are integers.

Suppose the rank is deficient. Take nonzero
$\psi\in\ker T$ with $L\psi=0$ and a nonzero
$\eta$ in the target perpendicular to the image.
Let $G=T^*(TT^*)^{-1}$ be the right inverse with
image perpendicular to $\ker T$. For a smooth adjoint
one-form $b$ supported in the variation ball write
$\dot T=\gamma^\mu\operatorname{ad}(b_\mu)$ where
$\operatorname{ad}$ is the color bracket. Nearby
kernels have the frame
$(1+tG\dot T)^{-1}|_{\ker T}$ for the perturbed
operator $T+t\dot T$, since $TG=1$. This formula
holds for small $t$ in any fixed high Sobolev norm
by the elliptic estimate. Rank is locally constant at
the maximum since a full-rank minor of the image
persists. Therefore

$$
         \langle\eta,L G\dot T\psi\rangle=0 .                       \tag{2}
$$

In fact choose independent columns of the image at
zero. The varying image of the column starting at
$\psi$ is their varying linear combination with
coefficients zero at zero. Its derivative is in the
old image. This proves (2) with the derivative sign
removed. It holds also for the quaternionic partner
of $\psi$, since the Weyl operator intertwines the
two spin antiunitaries and $L$ uses real colors.

The distribution $\chi=G^*L^*\eta$ satisfies

$$
                    T^*\chi=L^*\eta.
$$

Indeed $GT=1-\Pi_{\ker T}$ and $\eta$ annihilates
the tested kernel. Thus $\chi$ is smooth away from
the evaluation points. It cannot vanish identically
off them. A distribution supported on finitely many
points is a finite sum of derivatives of delta functions
at those points. At a point of top order $l$ the
principal symbol of $T^*$ multiplies the nonzero
top polynomial by an invertible matrix for every
nonzero real covector, giving nonzero order $l+1$,
whereas $L^*\eta$ has order zero.
By local unique continuation, justified below,
$\chi$ and $\psi$ are both nonzero on a common
nonempty open subset of the variation ball. The
punctured torus is connected.

At each point of this subset, in an oriented orthonormal
real color frame, the bracket is a fixed nonzero
multiple of the vector cross product. As in
[the Weyl variation (1)](quartet_gauge_variation.md)
**7311109c0dc60b901a274c73524ca15ec7efff62**,
the four Clifford maps between Weyl spaces span
all complex two by two matrices over the complex
numbers. In the literal frame they are the identity
and the three imaginary Pauli matrices up to signs.
Equation (2) for arbitrary real compactly supported
$b$ is a complex equation. Test each color generator
and each direction independently and take complex
linear combinations. For every spin component of
$\chi$ and every spin component of $\psi$ the two
complex color triples satisfy

$$
             \overline{\chi_i}\times\psi_j=0,\qquad
             \overline{\chi_i}\times\overline{\psi_j}=0 .           \tag{3}
$$

Here $i,j$ label spin components only. The second
relation uses the partner, whose two components
are conjugates interchanged up to signs.
Choose nonzero components. The common complex color
line is conjugation invariant and hence locally
spanned by a smooth real unit vector $n$.
Write $\psi=n\otimes w$ for a nonvanishing Weyl
spinor $w$. Project $T\psi=0$ onto any real color
$v$ perpendicular to $n$. This gives

$$
  \gamma^\mu\langle v,\nabla_\mu n\rangle w=0,\qquad
  0=\left|\langle v,\nabla n\rangle\right|^2 |w|^2 .
$$

The second equality uses Clifford isometry for
a real covector. Thus $\nabla n=0$ by unit length,
and all curvature components commute with $n$.
The centralizer of a nonzero adjoint vector is
its real line, contradicting §2. The rank is full.

## 4. The continuation and regularity used in §3

The local first-order operator in a flat coordinate
ball is $D_{\rm f}=\gamma^\mu\partial_\mu$ plus a
smooth multiplication, on the appropriate Weyl summand.
For the adjoint use the opposite summand and a sign.
The Euclidean symbol has all singular values $|\xi|$
at covector $\xi$. Thus the Fourier estimate on a
compactly supported section bounds its Sobolev norm
of order $l+1$ by a constant times the order-$l$
norms of itself and its image under $D_{\rm f}$.
This holds also for negative integral $l$ by inserting
the Fourier weight $(1+|\xi|^2)^{l/2}$. Cutoffs on
nested balls and the product rule give interior
regularity by iteration from a distributional solution
of finite local order. On the compact torus a finite
partition gives the same global estimate with a
lower norm term. The $L^2$ inverse bound on the
kernel complement follows from the gap, or by this
estimate and compactness of the unit first Sobolev
ball in $L^2$. Iteration gives the asserted bounds
for $G$ and the smooth dependence of the finite kernel
frame. Pairings against point evaluations may be
taken in order greater than two.

For local continuation, use the full Clifford matrices
and extend a Weyl field by zero in the other slot.
In a ball about the origin let $r=|x|$, $t=\log r$,
$\gamma_r=\gamma^\mu x_\mu/r$. In orthonormal
Euclidean coordinates,

$$
 \begin{aligned}
 D_{\rm f}&=r^{-1}\gamma_r(\partial_t+\Gamma),\\
 \Gamma&=\sum_{i<j\ {\rm coordinate\ pairs}}
       \gamma^i\gamma^j(x_i\partial_j-x_j\partial_i),\\
 \Gamma\gamma_r+\gamma_r\Gamma&=3\gamma_r,\qquad
             2\Gamma-\Gamma^2=\Delta_{S^3}.
 \end{aligned}
$$

The first identity expands $r\gamma_r D_{\rm f}$.
For the anticommutator use
$D_{\rm f}\gamma_r+\gamma_r D_{\rm f}=3/r+2\partial_r$
as operators. Squaring gives the last identity
by the polar Laplacian. The angular operator is
symmetric since both factors in each product are
skew-adjoint and commute. It preserves spherical
harmonics of degree $j$ by rotation invariance of
the scalar Laplacian. On these the eigenvalues
of $\Gamma$ are among $-j,j+2$ by the polynomial
identity and $\Delta_{S^3}=-j(j+2)$. The harmonic
spaces span a dense subspace since polynomials on
the sphere do and homogeneous polynomials decompose
into harmonics times powers of $r^2$.

For $\lambda$ a positive half-odd-integer and $v$
smooth and supported strictly inside an annulus, use
$L^2(dt\,d\omega)$ with spherical area $d\omega$.
Integrating the cross term in $t$ gives

$$
 \|r^{1-\lambda}D_{\rm f}v\|_2^2
  =\|\partial_t(r^{-\lambda}v)\|_2^2+
    \|(\Gamma+\lambda)r^{-\lambda}v\|_2^2
  \ge\tfrac14\|r^{-\lambda}v\|_2^2 .
$$

For a solution of $D_{\rm f}v=Mv$ with bounded
smooth matrix $M$, suppose the solution is zero in a neighborhood of the center.
Take a radius $R$ in the chart with $R\|M\|_\infty\le1/4$.
Apply the last estimate to the solution multiplied by
a cutoff supported in this ball equal to one through
$R/2$. Absorb the $M$ term. On $r<R/4$ the unweighted
norm is bounded by $C2^{-\lambda}$ times the norm on
the outer annulus by the support of the cutoff derivative.
The solution is zero on $r<R/4$. Moving the center
along a compact path in a connected region by steps
smaller than this radius proves the continuation used
above, with a uniform small radius along the path.

## 5. Correcting the smooth samples before projection

Keep the unscaled
[November Wilson matrix, lines 37–48](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Operator/Gap.lean#L37-L48)
**db71bd3e8cf38dc64154e75552717e434acbc64d**
$A=H_0$, so $2D=1+A(A^*A)^{-1/2}$. For the samples
$J_N v(x)=a^2v(x/N)$ in unitary frames, the
forward and reverse hops have Taylor coefficients
$(\pm a)^l\nabla_\mu^l/l!$ on a fixed smooth test,
by differentiating the transported section along
a straight edge. Put

$$
 W_2=-\tfrac12\sum_{\mu\ {\rm axes}}\nabla_\mu^2,\qquad
 W_3=\tfrac16\sum_{\mu\ {\rm axes}}\gamma^\mu\nabla_\mu^3 .
$$

The repeated derivative in each summand is along
one chosen coordinate axis. The following expansions
denote action on $J_N v$ with the right sides sampled
by $J_N$ and remainder in unweighted lattice norm,

$$
 \begin{aligned}
 A&=-1+a\mathcal D+a^2 W_2+a^3 W_3+O_v(a^4),\\
 A^*&=-1-a\mathcal D+a^2 W_2-a^3 W_3+O_v(a^4),\\
 A^*A-1&=a^2(-2W_2-\mathcal D^2)
                 +a^3(W_2\mathcal D-\mathcal D W_2)+O_v(a^4).
 \end{aligned}
$$

For each multiplication apply the outer expansion
to the fixed smooth coefficients of the inner one
and its uniform operator bound to the remainder.
In particular $(A^*A-1)^2J_N v=O_v(a^4)$.
On the spectral interval $[1/2,49]$ of $A^*A$ from
the [smooth comparison](smooth_thermal_singular_values.md),
$x^{-1/2}-1+(x-1)/2$ divided by $(x-1)^2$
has a bounded continuous extension. Hence the inverse
square root on these samples equals
$1-(A^*A-1)/2$ up to the same fourth-order error.
Multiplying in the indicated order gives

$$
 \begin{aligned}
 2D={}&a\mathcal D-\tfrac12a^2\mathcal D^2\\
 &+a^3\left[W_3+\tfrac12(W_2\mathcal D+
             \mathcal D W_2+\mathcal D^3)\right]+O_v(a^4).
 \end{aligned}                                                       \tag{4}
$$

If $\psi\in\ker T$, the quadratic term vanishes.
The cubic term $(W_3+\mathcal D W_2/2)\psi$ lies
in the opposite chirality. By surjectivity solve

$$
       \psi_2=-G(W_3+\mathcal D W_2/2)\psi,\qquad
       \|D J_N(\psi+a^2\psi_2)\|_2\le C a^4.
$$

The [smooth index bridge](smooth_index_bridge.md)
**c8f58df9632f992f9c1404a3302be2ca14ce7ca6**
and thermal comparison give exactly $4k$ zero modes
and next gap at least $c a$. This uses the external
smooth index theorem specified in that bridge.
Write $\Pi_0$ for the orthogonal lattice kernel projection.
By the singular decomposition,

$$
 \|(1-\Pi_0)J_N(\psi+a^2\psi_2)\|_2\le C a^3,\qquad
 \sup_x|[\Pi_0 J_N(\psi+a^2\psi_2)](x)
                          -a^2\psi(x/N)|\le C'a^3 .                  \tag{5}
$$

The second estimate uses the first **without** any
factor of the number of sites and the smooth correction
of size $a^4$ at a site. The uncorrected consistency
error in the thermal comparison alone gives only
$O(a)$ in lattice norm after division by the gap.

## 6. Simultaneity and compactness

At a fixed tuple and $W$, take a smooth family
realizing nearby terminal transports by a further
small middle-edge bump on each edge. A local logarithm
of the relative correction through identity suffices.
Surjectivity persists. The frame construction of
§3 in high Sobolev order and orthonormalization give
continuous dependence on the parameters, with as
many bounded derivatives of the fields as needed
in (4) on a smaller compact neighborhood. At a
repeated location use distinct colors of one local
orthonormal frame. Continue that same frame on the
group of nearby positions, with disjoint neighborhoods
for distinct initial positions. The square continuum
evaluation remains invertible on a neighborhood of
the tuple and $W$ by continuity. Passing between
frames is allowed since the three lines in the
site source have the same strength. In particular
the chosen line directions need not be coordinate
directions in a cut-open bundle chart.

Take a finite subcover of the compact tuple and
terminal product space, shrinking neighborhoods
inside their bounds. The spectral conclusions apply
uniformly. Indeed along parameters tending to a
limit the difference of the two overlap matrices
in common frames is at most $Ca$ times the maximum
connection difference by parallel transport and the
uniform sign gap. Thus their singular values after
division by $a$ differ by a quantity tending to zero.
The index is unchanged along the short connection
segment since the sign kernel remains gapped.
This proves uniformity by contradiction using the
fixed limiting connection. In particular the families
have uniformly bounded curvature and plaquette
chords at most $C a^2$, strictly inside the collar.

Project the corrected samples of an orthonormal
continuum kernel basis. Their Gram matrix tends
uniformly to identity by smooth Riemann sums and
(5). In an orthonormalized lattice frame the chosen
evaluation matrix divided by $a^2$ has singular
values bounded above and below by fixed positive
constants, by (5) and the compact continuum margins.
A change to any other paired orthonormal kernel frame
preserves these singular values. Each row at any
fine site has norm $O(a^2)$. The single chosen set
of lines in the ordered probability formula contributes
at least $c a^{4d}p_{\rm red}$ by its complex determinant
of size $2d$. Every contributing choice at the indicated
positions has determinant at most $C a^{4d}$ and
there are at most $3^d d!$ such assignments.
This proves (1), including double and triple
coincidences. At four identical fine sites the
coefficient vanishes by the source polynomial.
The result is a smooth reference-field estimate.
Controlling the original gauge integral is a further step.

[Exact diagnostics](check_overlap_chiral_evaluation_dec15.py)
test the Clifford and adjoint variation algebra,
the angular identities and the noncommuting stencil
expansion through the corrected sample.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
