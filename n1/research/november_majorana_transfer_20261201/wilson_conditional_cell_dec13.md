# A conditional compact cell estimate for the Wilson residual

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana
C14 and C18 at the B08 interface. Human operator Li Botao.
OpenAI Codex GPT-6 /root, analysis and exact diagnostics.
13 December 2026, Los Angeles. Input main
**e5ee1838c405d909faaca2b7bbe1d19eccd61a8a**.

## 1. Statement with the exterior fixed

Use the original gauge law of [the angular estimate,
§1](wilson_angular_moment_dec13.md)
**8c61d191f92e930d7d02bc487107a062a5aeb294**.
Each fundamental face of chord $|1-U_f|$ costs
$2|1-U_f|^2$ in $S_W$, and the weight is
$e^{-S_W/g^2}$ against product Haar. Use a cube of
$L^4=n$ sites inside the periodic torus of side $N>2L$.
Take each positive edge with both ends in the cube,
and each positive face with all four vertices there.
Untwist spin on this contractible cube. For a complex
spin and adjoint color field $v$ on the cube put

$$
 \mathcal E(v)=
 \tfrac12\sum_{(x,\mu)\ {\rm internal\ edges}}
             |(T_\mu v)(x)-v(x)|^2+
 \rho\sum_{x\ {\rm interior\ sites}} |(D_W(0)v)(x)|^2 .              \tag{1}
$$

Interior sites have all eight neighbors in the cube.
Only the form test omits boundary outputs. The original
action is not cut. Call the cube smooth if all internal
fundamental face chords are at most $g^{1/4}$.

Fix a lattice spanning tree of the cube, for instance
one reaching each site by steps in increasing axis order
from the lower corner. The free links are internal
nontree edges **all** of whose incident plaquettes are
internal. Condition on every other link. Allow an extra
positive weight $W$ in the density with

$$
  |\log W(U)-\log W(V)|\le C
       \sum_{e\ {\rm free\ edges}} |U_e-V_e|                         \tag{2}
$$

when only free links change, with a fixed $C$.
Use the quaternion chord for the distance.

For every $0<c<\alpha_*$ there exists fixed $\rho>0$
such that for every fixed $C$,

$$
 \boxed{\displaystyle
 \lim_{L\to\infty}\limsup_{g\downarrow0}
   \sup_{N,W,\,{\rm exterior}}
   \Pr\{\text{smooth and }\min_{\|v\|^2=n}\mathcal E(v)
                               \le c g^2 n\mid{\rm exterior}\}=0 .}   \tag{3}
$$

Here and below the exterior includes the tree and the
remaining fixed internal edges. Use the [residual
minimum (1)–(4)](wilson_residual_symbol_dec13.md)
**9651b85ba674f31e42fba0a50e92872f6205a1c5**,
with a strict intermediate constant $c<c_1<\alpha_*$
in its (2). In particular $\rho$ is fixed before $L,g$.

## 2. The conditional Gaussian

Consider only exteriors admitting a smooth completion.
Using the fixed tree define frames with tree transports
equal to the identity. This is a product of fixed left
and right rotations on the free quaternions, preserving
Haar and (2). In a smooth completion every internal link
in this frame has chord at most $C_L g^{1/4}$ from the
identity. Indeed the tree paths and the edge give a loop
in the cube. One may commute successive steps in distinct
axes by inserting conjugates of elementary faces,
and cancel reversed steps. The interchanged intermediate
site is in the cube because each of its coordinates
is one of the endpoint coordinates of the two-step
path. With each swap costing at most the face chord,
the finite bound follows. This applies to the fixed
internal links as well.

Use real exponential coordinates $x_e$ near identity
with fundamental generator $-\mathrm i\sigma_j/2$,
so that the adjoint derivative is $x_e\times$ in
the Pauli basis. For the free variables let $J$ be
extension by zero to all internal edges. The internal
action at zero values of the fixed coordinates has
quadratic term

$$
                       \tfrac12\|\mathrm d Jx\|^2 .                 \tag{4}
$$

In fact the chord to first order is half the length
of the oriented curl. There is no exterior plaquette
in the conditional action depending on a free link.
The real Hessian of (4) is strictly positive. If the
curl vanishes, the same exchange and cancellation of
steps makes every path integral between fixed sites
independent of the path. The tree increments are zero,
so every free increment vanishes.

Keep $L$ fixed. The implicit function theorem at zero
gives a stationary point $x_*$ for the conditional action
with $|x_*|\le C_Lg^{1/4}$, depending only on fixed data.
Take a fixed small coordinate ball about zero. On this
ball for all small $g$ the Hessian is bounded below by
a positive constant depending on $L$, by continuity.
With $x=x_*+g\xi$ the action difference from $x_*$,
divided by $g^2$, converges on bounded sets to
$\|\mathrm d J\xi\|^2/2$ by Taylor's formula and is
bounded below by $b_L|\xi|^2$ on the ball, $b_L>0$.
The smooth positive Haar Jacobian and $W$ divided
by their values at $x_*$ tend to one on bounded sets
and remain bounded on the ball by (2). These statements
are uniform for fixed $L,C$.

Restrict just the denominator to this ball in bounding
the conditional probability above. Every smooth numerator
already lies there. After renormalizing on the ball the
law of $\xi$ converges in total variation to the Gaussian
of (4), uniformly in the data. Indeed the indicated
bounds give a common integrable Gaussian tail and uniform
convergence on each bounded set, with a nonzero limiting
integral. No assertion on the conditional probability
outside the ball is necessary.

## 3. Comparison to the periodic cell

Identify the cube sites with an auxiliary periodic cell.
Extend $J\xi$ further by zero on wraps. No wrap face can
use a free edge. Hence its full periodic face norm is
exactly the one in (4). Projecting the periodic edge
array off gradients and constants preserves this norm.
At nonzero momentum the curl kernel is the line of the
gradient, by the face identity of residual minimum §1.
The resulting map is an isometry from the real free
space in (4) into the transverse mean-zero space there.

There are $4(L-1)L^3$ internal edges, $n-1$ tree edges,
and at most $24 L^3$ more edges touching noninternal
faces, since for each direction at least one of the
three transverse coordinates must be on the boundary.
Thus the dimension of the image is $9n+O(L^3)$, including
the three colors, in an ambient space of dimension
$9(n-1)$. The image of the limiting Gaussian is exactly
the restricted Gaussian of residual minimum (2).

Let $B,\dot B$ be its free output map and derivative.
Let $R$ retain the outputs of (1) in the periodic output
space and set all other rows to zero. Write $B_*$ for
the pair of outputs at the minimizing links and fixed
data, padded with zeros in the same way. For any smooth
completion and trial field in (3), some unit $w$ satisfies

$$
             v=w+g\phi,\qquad \|\phi\|\le C_L .
$$

Indeed the edge differences on the tree bound the
distance from the root value by $C_Lg$. Normalization
then bounds the difference of its length from one by
$C_L g$, and for small $g$ it can be normalized.
Uniformly for bounded $\xi$, the actual pair of outputs
on $v$ divided by $g$ equals

$$
        g^{-1} B_* w+ R B\phi + R\dot B(J\xi)w + o_L(1).            \tag{5}
$$

For the term acting on $\phi$ all actual links converge
to identity. The difference on the constant vector
uses the derivative along the segment from $x_*$ to
$x_*+g\xi$, which converges to the flat derivative.
The first term in (5) retains the **entire** deterministic
drift. Expanding it to first order in the fixed angles
would leave an uncontrolled error after division by $g$.

Project orthogonally off the following combined span.

* The range of $B$ and all coordinate rows discarded by
  $R$, the latter numbering $O(L^3)$.
* The image of the twelve constant inputs under $B_*$,
  and all constant output arrays (one value per output
  type, spin and color).

The projection $P'$ depends only on the exterior. It
satisfies $P'R=P'$ and removes at most $C_0L^3$ further
directions after projecting off the range of $B$.
It kills $\dot B$ of gradients by (1) of the residual
minimum and of constant links by translation invariance
on constant inputs. Thus in (5) its only surviving main
term is $P'\dot B(A)w$ with $A$ the transverse mean-zero
projection of $J\xi$ just constructed. The event in (3)
therefore implies on every fixed bounded set of $\xi$

$$
          \min_{\|w\|=1}\|P'\dot B(A)w\|^2\le c_1 n
$$

for small enough $g$ at fixed $L$. Use the total variation
comparison, then let the bounded sets exhaust the free
space at fixed $L$. The supremum of the resulting Gaussian
probabilities tends to zero by residual minimum (2).
This proves (3), allowing optimization after observing
the links.

[Exact checks](check_wilson_conditional_cell_dec13.py)
test the cube incidence, periodic extension, curl
injectivity and normalization. A comparison for the full
Majorana integral still has to supply (2) for its auxiliary
weight and remove that weight.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
