# A compact unit of charge with two independent far fields

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14 and C18 at B08.5,
D01, D02 and E11. Li Botao, operator. OpenAI Codex GPT-6 /root,
19 December 2026 UTC. Prior main **10e9360503826775fbeb999443673ab4233d4023**.

Use the original half overlap, with $D_f$ its value on identity
links on $\mathbb Z^4$. The space at one site of one chirality has
three quaternionic dimensions, from the three adjoint colors and
the two complex Weyl spin entries paired by the real structure.
The question is whether a compact change of links producing four
complex zero modes can couple both quaternionic lines to constant
spinors of the opposite chirality.

## 1. Statement and finite-support reduction

There is a fixed finite replacement of identity links, of either
choice of index change $4$ or $-4$, strictly in the positive
[gauge collar](gauge_weight.md), with
$$
 E_{\rm W}=\sum_{\substack{p\\\mathrm{plaquettes}}}
           (1-\operatorname{Tr}U_p/2)<2\pi^2 .                       \tag{1}
$$
The change of index is measured on all sufficiently large thermal
tori. The infinite-volume overlap $D'$ of the replacement has
precisely four complex square-summable zero modes, all of that
chirality. On this kernel the map
$$
     v\ \longmapsto\
       \sum_{\substack{x\in\mathbb Z^4\\\mathrm{sites}}}
                      [(D'-D_f)v](x)                                \tag{2}
$$
is injective into the **opposite** Weyl space. Its smallest singular
value on unit kernel vectors is strictly positive. All the constants
here are for one frozen finite pattern.

We use [locality of the index difference](local_charge_insertion.md),
[the infinite-lattice zero modes](microscopic_defect_zero_modes.md)
and the [free Green kernel (3)](separated_link_quadratic_vertex.md).
Write $G_f$ for that inverse kernel. It sends exponentially decreasing
columns to square-summable columns, is bounded by $C(1+|x-y|)^{-3}$
in site blocks, and solves $D_fG_f=1$ on those inputs. The free
symbol has no square-summable kernel. Write
$D'-D_f=B H B$ with $B$ multiplication by $e^{-\kappa |x|}$ for
sufficiently small fixed $\kappa>0$. Here $H$ denotes only the
middle factor of this difference. The two Wilson resolvents at
the changed stencil give exponential decay at **both** exterior
ends. Consequently $H$ is bounded and real analytic in the
finitely many links on the open admissible component. Indeed the
same resolvent estimate holds in a small complex neighborhood
of each point, with inverse hops analytically continued and with
the exponential weights on the two outer resolvents. The gap
is uniform. All these assertions also hold for compact changes
of the replacement on a fixed larger finite set.

The operator
$$
                     K=1+B G_f B H                                  \tag{3}
$$
is identity plus trace class by the two exponential factors and
the bounded Green entries. Its kernel is exactly $x=Bv$ for zero
modes $v$ of $D'$. In one direction $v=-G_f B H x$ gives the
inverse map. In the other, apply uniqueness of the free
square-summable solution to $D_f v=-BHBv$. The same argument
for adjoints identifies $\ker K^*$ with the vectors $H^*Bv$ for
$v\in\ker D'^*=\ker D'$ by normality. Indeed
$G_f^* B H^* Bv=-v$, and for $y\in\ker K^*$ take $v=-G_f^* B y$.
For a chiral zero mode, the projection of (2) onto its own
chirality vanishes. In Fourier variables the off-diagonal part
of $G_f$ near zero is $-2\mathrm i\gamma^\mu p_\mu/|p|^2+O(|p|)$,
where $p$ is the Fourier momentum and the slash uses the Euclidean
metric. The diagonal part is identity. The opposite chiral
component of $v=-G_f(D'-D_f)v$ is zero. A nonzero same-chirality
value of the Fourier transform of $(D'-D_f)v$ at zero would give
an unbounded pole there against a bounded opposite component.
The transform is smooth by exponential decay. This proves the
claimed chirality.

Every pattern in this component with the prescribed finite
index change has at least four square-summable modes of that
chirality. The cited zero-mode proof applies with the same fixed
buffer and the identity incoming field. The finite thermal null
vectors have uniformly small squared tails outside large balls
by the cubic Green bound, so the four limits stay orthonormal.
Signs are interchanged by a spatial reflection.

## 2. A smooth seed with independent evaluation at infinity

We first require a smooth compactly supported connection on
$\mathbb R^4$ in an exterior frame, with a possibly different
interior frame as in [the clutching construction](thermal_charge_one.md).
Compactify conformally to the round unit four-sphere. Call its
added point $o$. Take a small fixed ball inside the original
coordinate region of that construction. Use its cutoff BPST
connection of sufficiently small fixed size, flat near $o$.
On the round sphere the opposite-duality component seen by one
Weyl square is still bounded by $C\rho^2$, with $\rho$ the size,
since the curvature support is a fixed compact subset of the
Euclidean chart and duality of two-forms is conformally invariant.
The round spin Lichnerowicz formula there gives
$$
       \|\not\nabla_A f\|_2^2
          \ge \|\nabla_A f\|_2^2+(3-C\rho^2)\|f\|_2^2 .
$$
The scalar curvature is twelve. The twisted index theorem gives
absolute index four, since $\int_{S^4}p_1=0$ and the adjoint
degree-four character is $-4c_2$ as in the clutching calculation.
Thus the other Weyl kernel has quaternionic dimension two. The
gap and this dimension persist under small smooth changes of
the connection. We use the ordinary spin Dirac conformal law
$\not\nabla_{\Omega^2 g}(\Omega^{-3/2}v)
=\Omega^{-5/2}\not\nabla_g v$ under the orthonormal spin
identification, the spin Lichnerowicz and index theorems,
elliptic regularity and the local Green parametrix as analytic
inputs. We detail the local use of the last one below.

We can make evaluation of this kernel at $o$ have quaternionic
rank two, keeping a flat neighborhood of $o$. Suppose the rank
is below two. Choose a nonzero kernel vector $v$ vanishing at
$o$. Write $D_A$ here for the continuum Weyl map from the kernel
chirality to the other. It is onto, with right inverse
$D_A^*(D_A D_A^*)^{-1}$. A variation $\dot A$ away from $o$
gives a derivative of a smoothly continued kernel vector,
modulo the old kernel, equal to
$$
         -D_A^*(D_A D_A^*)^{-1}
                    \gamma^\mu\operatorname{ad}_{\dot A_\mu} v .     \tag{4}
$$
This follows by differentiation, using the kernel projection
$1-D_A^*(D_A D_A^*)^{-1}D_A$ to continue the vector. All frames
and evaluations may be taken smooth by elliptic regularity.

In geodesic normal coordinates about $o$ and a parallel spin
frame the right inverse at $(o,y)$ has leading kernel
$\pm\gamma(y/|y|)/(2\pi^2|y|^3)$ in the two chiral slots, times
identity in color, with error $O(|y|^{-2})$. Indeed the order
minus one principal symbol is the inverse Clifford symbol and
the leading kernel is the Dirac derivative of
$1/(4\pi^2|y|^2)$. The remainder has symbol of order minus two,
with any smooth finite-rank projection term harmless. Summing
its dyadic kernel bounds $C_j 2^{2l}(1+2^l|y|)^{-j}$ over
frequency levels $l\ge0$ gives the indicated error for $j>2$.
A smooth change of frame or volume density equal to identity at
zero preserves this error. Near $o$ the connection is flat, so
in conformal coordinates the kernel equation becomes the free
Dirac equation. The solution has a first nonzero Taylor term
of some finite order by harmonic analyticity in that chart
and weak unique continuation for the smooth Dirac equation.

Take a ray where this term is nonzero and write $u$ for its
spin-color value. For one fixed unit coordinate direction of
$\dot A$, the spin factor in the leading integrand of (4)
is invertible and quaternionic linear, independent of the
real adjoint direction $X$ of $\dot A$. The quaternionic span
of $\operatorname{ad}_X u$ has dimension at least two. To see
this take a nonzero quaternion entry of $u$ and permute its
color to the third position. Rotations around the first two
axes give two columns with that nonzero entry, up to fixed
nonzero real multiples, in separate slots among the first two,
and zero in the other of those slots. They are independent
over the quaternions. At least one leading integrand thus lies
outside the old image, of dimension at most one. Choose a
sufficiently close point of the ray, different from $o$, and
a smooth bump near it. By continuity the integral in (4) has
a component outside the old image. A formerly independent
set of evaluations, together with this vanishing column,
then has larger rank for sufficiently small nonzero real
perturbations, by dividing the new column by the perturbation
parameter. Iterate at most twice, preserving the gap.

After stereographic projection all changes have compact support
in the exterior frame. Dilation can put the support strictly
inside the small coordinate ball of the thermal construction.
For a smooth spherical solution the flat spinor in that frame has
leading term $2^{3/2}|x|^{-3}\gamma(x/|x|)$ times its value at
$o$ in a fixed spin identification, with error $O(|x|^{-4})$.
Indeed the conformal factor is $2/(1+|x|^2)$ and the derivative
of inversion, after its scalar factor is removed, is the
reflection perpendicular to $x$. Its Clifford lift is
$\gamma(x/|x|)$ up to a fixed reflection identifying the two
oriented frames. A fixed dilation only changes the nonzero
scalar. Conversely every square-integrable flat zero mode
defines a spherical mode. On the punctured spherical chart
its squared integral is the flat squared integral weighted
by the conformal factor, hence finite. Cutting out a ball
of radius $r$ at the puncture costs at most $Cr$ times its
local $L^2$ norm in the weak Dirac equation, using a cutoff
derivative $C/r$ and volume $Cr^4$. The equation extends across
the puncture and elliptic regularity applies. We obtain precisely
four complex flat zero modes. For a smooth scalar cutoff $\chi$
zero near the support and one outside a larger ball, the map
$$
            v\ \longmapsto\ \int_{\mathbb R^4}
                          \gamma^\mu(\partial_\mu\chi)v\,d^4x         \tag{5}
$$
is injective on them. The divergence theorem gives the flux
of $\gamma(x/|x|)v$ on large spheres. Its limit is the preceding
nonzero scalar times $2\pi^2$ times evaluation at $o$ in the
fixed identification. The connection vanishes wherever $\chi$
is nonzero.

## 3. Infinite lattice refinement at one fixed smooth seed

Use its true links with spacing $1/n$ on $\mathbb Z^4$, with
identity exterior links. On the torus of period $n$ the
[smooth index bridge](smooth_index_bridge.md) gives the
prescribed index change for all sufficiently large even
$n=32\cdot3^j$. The finite pattern can then be read on every
sufficiently large thermal torus by the local index trace
argument of §1. Its stencil size is $O(n^4)$ and a buffer of
$C\log n$ fits in the flat exterior. In particular each of
these infinite-lattice operators has at least the four modes
in §1.

Use $v_n$ for a normalized zero vector on that infinite lattice.
On every compact physical set, the piecewise constant sections
with values $n^2 v_n$ are precompact in $L^2$ in the local frames
of [the smooth singular-value proof](smooth_thermal_singular_values.md).
Indeed the unscaled covariant difference norm is at most $C/n$
by the local Wilson form inequality there. It holds on the
infinite lattice by approximation of finitely supported tests
in larger tori, polynomial approximation of the gapped sign
and density. Local multilinear interpolation and Rellich
compactness give the assertion. Testing against sampled smooth
compactly supported spinors by (2) there gives the continuum
equation on every chart. The Taylor and gapped inverse estimates
in that consistency proof hold on the infinite lattice as well,
since the fixed smooth tests have compact support.

We verify that no norm escapes to infinity. Write $\chi_n(x)=
\chi(x/n)$ with $\chi$ chosen zero on a ball containing the
support with a fixed positive extra margin. In an ambient site
frame agreeing with the fixed exterior frame there,
$$
    D_f(\chi_n v_n)=[D_f,\chi_n]v_n-\chi_n(D'-D_f)v_n .              \tag{6}
$$
The free commutator has operator norm at most $C/n$ by the
Lipschitz cutoff and exponential kernel. Its output outside
a ball of radius $C_1 n$ about the origin is bounded by
$C e^{-c|x|}$ for large enough fixed $C_1$, since only inputs
inside the cutoff ball contribute there. The last term has
$\ell^2$ norm at most $C e^{-cn}$ with the same type of
exterior bound by the two Wilson resolvents and the margin.
Thus the entire right side has $\ell^1$ norm at most $C n$
by Cauchy–Schwarz in the ball. Applying $G_f$ by uniqueness
and using its cubic decay gives, for $|x|\ge2C_1 n$,
$$
             |v_n(x)|\le Cn(1+|x|)^{-3},\qquad
     \sum_{\substack{|x|\ge Rn\\\mathrm{sites}}}|v_n(x)|^2
                   \le C R^{-2}\quad(R\ge2C_1).                    \tag{7}
$$
This yields strong convergence along subsequences with norms
and orthogonality retained. Five orthonormal vectors along
any subsequence would give five continuum modes, which is
impossible. Thus the kernel has exactly the required dimension
for large $n$.

Finally $D_f((1-\chi_n)v_n)$ has site sum zero since the input
has finite support and the free symbol vanishes at zero. Hence
the value of (2) divided by $n$ equals
$$
              -\frac1n\sum_{\substack{x\in\mathbb Z^4\\\mathrm{sites}}}
                                D_f(\chi_n v_n)(x)
      \ \longrightarrow\
              -\frac12\int_{\mathbb R^4}
                         \gamma^\mu(\partial_\mu\chi)v\,d^4x .        \tag{8}
$$
To check this take a constant test column times a smooth
compactly supported scalar equal to one through radius
$2C_1$ in physical units. The exponential tail of (6)
allows this change. Pair its $n^{-2}$ samples against
$n D_f(\chi_n v_n)$ and move the operator to the test.
The free adjoint consistency calculation gives precisely
the half in (8), using strong convergence on the fixed support
and the continuum equation outside the clutching ball.
By (5) this limit is nonzero for every such unit limit.
Compactness proves injectivity at all sufficiently large
$n$ for this smooth seed.

## 4. Achieving the strict action saving at fixed lattice size

The smooth seed and the cheaper discretized connection in
[neutral patches, §3, (4)–(6)](overlap_neutral_patches_dec16.md)
can be chosen in the same admissible component on one **fixed**
large finite set of links. Here are the details. First undo the
small smooth perturbations in §2, keeping a fixed compact
support. The dilation can be common to the whole smooth path,
so the remaining connection is the radial clutching connection
with a fixed annulus. Then vary its size from a fixed small
$\rho_0$ down to $n^{-2/3}$ and vary the grid offset continuously.
The first path has uniformly bounded curvature. The second
has plaquette chords at most $C(n\rho)^{-2}\le C n^{-2/3}$.
The entire path has a common collar margin for large $n$.
The vertex frames can be chosen continuously on this interval
of parameters, fixed outside the compact ball. Use a slightly
larger fixed ball throughout, still of diameter less than
half a period. The estimate there obtained by averaging over
one offset cube is
$$
          2\pi^2+C\rho^4-c(n\rho)^{-4}
            =2\pi^2+C n^{-8/3}-c n^{-4/3}<2\pi^2 .
$$
In particular some endpoint has (1). The copied index
change stays fixed along the path, including in a small
neighborhood in the finite set of links. This also follows
by putting any such path on sufficiently large tori and
using the uniform sign gap.

At this fixed $n$ take the connected open component of the
strictly admitted links on the chosen finite support. View
(2) on $\ker K$ as $x\mapsto\sum_{z\ {\rm sites}}(B H x)(z)$,
and denote this bounded finite-row map on the whole space by
$L$. The real analytic operator $K^*K+L^*L$ differs from
identity by a compact operator and is invertible exactly when
$L$ is injective on $\ker K$. It is invertible at the smooth
sample by §3. The invertible set is dense in this strict **collar** component
containing the smooth seed. We do not require the path from
the seed to lie in the strict action sublevel.
Indeed, near each parameter choose a finite-dimensional
projection so that the complementary compression of the
operator is invertible by a Neumann series. Its finite Schur
determinant is real analytic and detects invertibility.
If singularity held on an open set it would propagate along
overlapping connected coordinate balls by the real analytic
identity theorem, contradicting the smooth sample. Each ball
can use its own projection and determinant. On the open
overlap their zero sets agree by the same operator test.

Therefore there is an injective pattern inside the strict
energy sublevel (1). For completeness, injectivity by itself
would allow an extra opposite chirality. We also impose
$\dim_{\mathbb C}\ker K\le4$ by the same argument, adding
to $K^*K$ the fixed orthogonal projection onto its
four-dimensional kernel at the smooth sample. Invertibility
of this second operator implies the dimension bound and
holds on another dense open set. Intersect the two open
dense sets with the sublevel. The index argument of §1
supplies the reverse inequality and the chirality. Freeze
one such pattern. This proves (1)–(2) with both required
quaternionic columns.

## 5. Detecting any two independent incoming columns

Let $W$ be the two-dimensional quaternionic range of (2)
in the three-dimensional opposite Weyl space. If $E$ is any
other quaternionic two-plane there, a constant adjoint color
rotation $R$ makes the projection from $E$ onto $R W$
invertible with a common lower bound on its least singular
value. In fact take unit quaternionic normals $u$ to $E$
and $v$ to $W$. Under Haar probability on $SO(3)$,
$$
                   \int |u^* R v|^2\,dR=\tfrac13 .
$$
This follows by the second moments of the real three-dimensional
rotation matrix in an orthonormal color frame, using
$\sum_{i\ {\rm colors}}|u_i|^2=\sum_{i\ {\rm colors}}|v_i|^2=1$.
The least projection singular value is $|u^* R v|$ since
the squared norm lost on a unit input $x\in E$ is
$|(Rv)^*x|^2$. Thus a finite set of rotations suffices with
a fixed positive lower bound by compactness. Each rotation
lifts to a constant $SU(2)$ conjugation of the finite template.
This preserves its action, gap and support. No auxiliary
fermion is inserted.

Signed by OpenAI Codex GPT-6 /root.
