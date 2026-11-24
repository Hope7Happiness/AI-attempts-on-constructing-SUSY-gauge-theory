# The actual thin-path gauge block loses a uniform free covariance bound

**24 November 2026. Exact quadratic obstruction to an all-step C11 inference.**

The earlier [thin-edge covariance note](../../stage30_20261124/perturbative/thin_edge_covariance.md)
and guardrail G21 already established linear growth at a specified
nonzero transverse momentum. The present proof strengthens that
recorded obstruction to every closed zero-period Wilson current,
with the explicit constant 16 and a gauge-invariant coarse
plaquette test. It is not credited as a new milestone.

The existing exact gauge block assigns a coarse edge the ordered
product along its straight fine path. After `j` steps that path
has `b=3^j` fine edges. This map preserves the complete compact
integral. Preservation of the integral does not imply that its
successive free Gaussian reference forms have uniform constants.

For the exact quadratic Wilson gauge theory, the variance of the
linear flux around one coarse elementary plaquette obeys

\[
 \boxed{\operatorname{Var}(\text{coarse plaquette flux})
                  \ge\frac{g^2b}{4}.}
 \tag{1}

The statement is for any one unit color test; the full three-color
form is retained. More generally the blocked gauge covariance on
closed, zero-period currents is bounded below by `b/16` in the
ordinary coarse-edge counting norm, before the factor `g^2`.
Consequently its inverse kinetic form is bounded above by `16/b`.
This is incompatible with transferring a fixed positive lower
kinetic bound from the first block to every repeated block in the
same unrescaled variables and unit original coupling.

It is not a theorem that the full interacting compact theory has
the variance (1), or that no running normalization or different
gauge average can work. It identifies a missing input already in
the exact free reference family used by the proposed argument.

## 1. The complete quadratic gauge operator

Use the Pauli normalization of the Wilson action in this stage.
At identity links its quadratic term is

\[
 S_W^{(2)}(A)=\frac12\sum_p
       |(\operatorname{curl}A)_p|^2
       =\frac12\langle A,H A\rangle.
 \tag{2}
\]

Here `A` is the list of all fine-edge Lie-algebra fluctuations,
`curl` is the oriented sum around each elementary plaquette,
and `H=curl^dagger curl`. The inner product sums over every fine
edge and uses the full three-dimensional color inner product.

On the periodic lattice the Fourier symbol of the scalar
Laplacian is

\[
 \widehat\Delta(p)=4\sum_{\mu=1}^4\sin^2(p_\mu/2)\le16.
 \tag{3}
\]

The gauge Hessian has eigenvalues zero and `widehat Delta(p)`
on its full edge space, including each color. Hence

\[
 0\le H\le16\mathbf1.
 \tag{4}
\]

No zero mode is removed to use this inequality. For a temporary
positive number `epsilon`, the inverse of the complete matrix
obeys

\[
 (H+\epsilon\mathbf1)^{-1}
       \ge\frac1{16+\epsilon}\mathbf1.
 \tag{5}
\]

A closed current means an edge test `J` with vanishing discrete
divergence. Require also that its sum in each coordinate direction
vanish; this makes it insensitive to the constant flat modes.
These are conditions on a gauge-invariant observable, not on the
physical field space. For these tests the normalized Gaussian
source coefficient has the finite limit

\[
 g^2\lim_{\epsilon\downarrow0}
       \langle J,(H+\epsilon\mathbf1)^{-1}J\rangle.
 \tag{6}
\]

All redundant gauge and constant factors remain in the full
regulated Gaussian numerator and denominator and cancel there.
The limit in (6) can equivalently be computed by the nonzero
Fourier terms: the stated test conditions make every singular
term's numerator zero. This temporary inverse is used to calculate
the quadratic source coefficient; it does not define a modified
physical compact theory.

## 2. Linearization of the actual composed gauge map

Let `B_b` be the derivative of the actual ordered edge-product
map at identity. It sums the fine `A` variables along the `b`
edges of each coarse path. Its transpose sends a coarse edge
current `J` to the fine current `I_b J` that puts the same
coefficient on each edge of that path.

Different oriented coarse edges use disjoint fine edges. They
can meet at endpoints but do not share an edge. Thus exactly

\[
 \|I_bJ\|_2^2=b\|J\|_2^2.
 \tag{7}
\]

At an interior path vertex its incoming and outgoing
contributions cancel in the divergence. At a coarse vertex the
remaining divergence is the original coarse divergence.
Furthermore the sum of fine current coefficients in direction
`mu` is `b` times the corresponding coarse sum. Therefore a
closed zero-period coarse current gives a closed zero-period
fine current. All three assertions hold for the complete
Lie-algebra-valued current, without a color restriction.

Apply (5) to this lifted current before taking the limit:

\[
\begin{split}
 &\lim_{\epsilon\downarrow0}
 \left\langle J,
 B_b(H+\epsilon\mathbf1)^{-1}B_b^\dagger J\right\rangle\\
 &\qquad=\lim_{\epsilon\downarrow0}
 \langle I_bJ,(H+\epsilon\mathbf1)^{-1}I_bJ\rangle
 \ge\frac b{16}\|J\|_2^2.
\end{split}
 \tag{8}
\]

For the unit oriented boundary of one coarse plaquette,
`||J||_2^2=4`. Inserting the coupling factor in (6) proves (1).
The result holds on every periodic fine lattice with a coarse
plaquette having four distinct oriented edges. It therefore
applies along arbitrary large-volume refinements.

## 3. The actual effective free kinetic form

The Gaussian pushforward has the covariance in (8). On the
space of gauge-invariant, zero-period tests it is strictly
positive. Inversion of positive quadratic forms gives

\[
 H_b^{\mathrm{eff}}\le\frac{16}{b}\mathbf1,
 \tag{9}
\]

where the norm is the same ordinary coarse counting norm as
in (7). Equivalently this is the kinetic form on gauge-field
classes with the flat periods held as background parameters.
Nothing in (9) identifies those background parameters with
zero in the full physical construction.

A proposed fixed lower bound `H_b^eff >= c` with `c>0`
independent of the blocking depth would require

\[
 c\le16\,3^{-j}\quad\hbox{for every }j,
 \tag{10}
\]

which is impossible. The same loss must be dealt with when
using this kinetic family inside subsequent constrained
integrations; the first-step Hessian is not the next step's
original Wilson Hessian.

At a fixed physical coarse spacing, take a fixed number `N_0`
of coarse sites per direction and refine by `N=bN_0`. Along
the declared bare-coupling sequence `g_N^2=K/log N`, the
quadratic result reads

\[
 \operatorname{Var}(\text{coarse plaquette flux})
     \ge\frac{K N}{4N_0\log N}.
 \tag{11}
\]

This diverges. It shows why uniform smallness of the *free
thin-path coarse reference* at fixed physical resolution cannot
be supplied by that bare logarithmic trajectory alone. Using
(11) as an interacting SU(2) variance assertion would be an
invalid interchange of the quadratic and refinement limits.

## 4. Exact scope and the next proof obligation

The first-step compact forest integral, its positive constrained
Hessian, the flat-holonomy atlas and the fine Majorana gap remain
valid. The obstruction concerns a different assertion: their
unproved transfer to the actual Gaussian reference after
arbitrarily many thin-path gauge blocks.

There are concrete possible responses, each requiring proof:

1. Construct a gauge-covariant average with sufficient transverse
   averaging, prove its exact full-density/source block identity,
   and establish uniform free gauge covariances for its repeated
   map.
2. Keep the present map and construct a different joint domain,
   reference decomposition and running normalization that control
   the loss in (8) without asserting an unproved weak-field
   trajectory.

Neither response is part of the existing exact blocking identity.
In particular a uniform all-depth **fermion** fine covariance
does not repair the distinct gauge covariance in (8).

`verify_thin_path_scale_obstruction.py` checks exact path lifting,
divergence, periods, complete finite Fourier sums, and the
constants on the specified finite lattices. Equations (2)--(10)
are the arbitrary-depth proof. This is an obstruction record,
not a C11 completion point or a no-go theorem for supersymmetric
Yang--Mills theory.
