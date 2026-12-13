# A lower edge for the covariant Wilson Laplacian in all absolute minor laws

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana
C14 and C18 at the B08 interface. Human operator Li Botao.
OpenAI Codex GPT-6 /root, analysis and exact diagnostics.
13 December 2026, Los Angeles. Input main
**2d52866867a67410928b43a1cee60bc93e99553d**.

## 1. Thermal lattice and statement

Use the [angular estimate (1)–(2)](wilson_angular_moment_dec13.md)
**8c61d191f92e930d7d02bc487107a062a5aeb294**.
Let $\mathbb P_{|J|}$ be any of its absolute laws with
positive normalization. This includes the vacuum and all
coordinate minors of the original signed Wilson–Majorana
integral, uniformly over the bare fermion mass.

On the periodic four-torus of side $N$, $T_i$ is the
unitary forward covariant shift along axis $i$ using the
adjoint transport and the spin seam. Use
$\nabla_i=1-T_i$. For the proof of the form identity use
the November [WilsonFrame.lap, lap_factor and star_inc](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Operator/Gap.lean#L20-L78)
**db71bd3e8cf38dc64154e75552717e434acbc64d**.
The shift is unitary, commutes with spin, and the Euclidean
gamma matrices are self-adjoint. Thus the symmetric
part of each increment is $1-(T_i+T_i^\dagger)/2$ since
the spin difference is skew. In the original convention,

$$
        K=\operatorname{Re}D_W(0)=
           \tfrac12\sum_{i\ {\rm axes}}\nabla_i^\dagger\nabla_i .
$$

For each fixed $0<c<1/320$ there are positive
$a_c,b_c,g_c$ such that for $0<g<g_c$, $N\ge a_c/g$,

$$
 \boxed{\displaystyle
 \mathbb P_{|J|}\!\left\{\min_{\eta\ {\rm spin\ signs}}
           \lambda_{\min}(K^\eta)\le c g^2\right\}
                        \le N^4\exp(-b_c/g^4) .}                     \tag{1}
$$

The minimum uses all sixteen choices of periodic or
antiperiodic spin. Gauge links stay periodic. In
particular the event is common to the signed thermal
functional and its parity comparison. At
$g^2=K_0/\log N$ with fixed $K_0>0$ the right side
decays faster than every inverse power of $N$.
The [prior explicit gap in §4](../wilson_compact_ward_root/README.md)
**db24747377d456be179062246e3d747adc75891a**
used $g^2/146279772979200$. Our new coefficient concerns
all sufficiently small couplings. We do not assert an
explicit onset or identify the critical mass.

## 2. Boxes and a bound on the rough faces

Choose a small constant $a>0$ to be specified by strict
inequalities below. Take $R=\lfloor a/g\rfloor$ and
$N\ge2a/g$. Cut each periodic axis into intervals with
integer lengths between $R$ and $2R$ by absorbing the
remainder into the last interval. Their products give
boxes $B$ of volume $n=|B|$. Discarding the crossing
edge terms gives a deterministic lower bound on the
full quadratic form by a direct sum of free-boundary
forms. On every box the spin signs can be removed,
and only the real three-dimensional color form is
needed since its matrix is real symmetric and
independent of spin. The same boxes thus work for
every seam. The probability below is for the original
integral, with no action or measure cut at the boxes.

Call a face rough when its fundamental chord exceeds
$g^{1/4}$. For any fixed $\epsilon>0$, the probability
of more than $\epsilon n$ rough internal faces of $B$
is bounded by $\exp(-b_\epsilon n)$ for small $g$,
even conditional on all links other than the internal
ones.

Here are details that account for the arbitrary polynomial.
For a single quaternion polynomial of degree at most four,

$$
 \int_{\{|1-U|\le g\}} |J(U)|\,dU
                    \ge c_*g^{11}\int |J(U)|\,dU .                  \tag{2}
$$

Use stereographic coordinates $z\in\mathbb R^3$ with
quaternion $((1-|z|^2),2z)/(1+|z|^2)$. Then
$P(z)=(1+|z|^2)^4 J(U)$ has degree at most eight.
The largest coefficient bounds the supremum of $|J|$
on the sphere up to a fixed factor, by the denominator
and continuity. On $|z|\le g/4$ the chord is at most
$g$ and the Haar density and inverse fourth power of
the denominator base are bounded below by positive
constants. Rescale to the unit ball. The integral of
$|P(gz/4)|$ there dominates the largest coefficient
of $P(gz/4)$ up to a constant by equivalence of norms.
That coefficient norm is at least $(g/4)^8$ times
the original one. The Jacobian supplies $g^3$.

Conditionally with the exterior fixed, omit terms of
$S_W$ independent of internal links. The remaining
action is nonnegative. Repeated integration of (2)
costs at most $(c_*g^{11})^{-4n}$ in a comparison
to the full unweighted absolute integral. On the
small-link product all internal faces cost in total
at most $Cng^2$ in the action, and all touching
boundary faces at most $Cn/R$ since their number
is at most that order. On the rough event the cost
is at least $2\epsilon n g^{1/2}$ because a face
contributes twice its chord squared. The log probability
is at most

$$
    -2\epsilon n g^{-3/2}
       +C n(1+|\log g|)+ C n/(R g^2).
$$

Since $R\ge a/(2g)$ eventually, this proves the bound.
All conditional comparisons concern nonzero marginal
normalizations.

## 3. Simultaneous tests on the face holonomies

Tile each $B$ further into rectangular cells with
side lengths between $L$ and $2L$, where
$L=\lceil\log(1/g)\rceil$. Fix in each cell a geometric
tree with paths of length at most $8L$ to its root.
Use all faces internal to individual cells, a set
$\mathcal F$ of size $6n+O(n/L)$. For $i<j$ and face
with lower vertex $x$ write $y=x+e_i+e_j$ for its
opposite vertex, with $e_i$ the unit coordinate step.
The two path matrices in $T_iT_j$ and $T_jT_i$ from
$y$ to $x$ are real orthogonal. Denote by $H_f$ the
inverse of the second times the first. This is the
adjoint holonomy at $y$. In particular

$$
        |([T_i,T_j]v)(x)|=|(1-H_f)v(y)| .                            \tag{3}
$$

For each cell choose a unit real color vector at its
root. Transport it to every site along the tree,
writing $w_y$ for the result. Define the nonnegative
test on each face by

$$
       Y_f=\min\big(g^{-2}|(1-H_f)w_y|^2,1/30\big).
$$

Except on a set of probability at most $\exp(-b'_\epsilon n)$,
for **every** choice of the root vectors,

$$
  \sum_{f\in\mathcal F\ {\rm faces}}Y_f
                 \ge (1/60-\epsilon)|\mathcal F| .                  \tag{4}
$$

To prove this, first restrict the root vectors to a
fixed chord $g^2$ net of the unit sphere of size at most
$C g^{-4}$. A maximal separated set suffices by disjoint
half-radius caps. Split the faces into twelve classes
by plane and parity of $x_i+x_j$ in box coordinates.
Each class has pairwise disjoint **edge** sets and at
least $n/4$ faces eventually. For each of its faces
choose one edge outside the cell tree, possible because
a tree has no cycle. Within this class no chosen link
occurs in any other test or in any tree path.

Fix one assignment from the nets. Given all links
except the one chosen for $f$, $H_f$ uses its adjoint
or inverse adjoint with fixed rotations on both sides.
Inversion preserves the one-link hypotheses since
quaternion conjugation is linear. Hence (2) of the
angular proof gives
$\mathbb E(Y_f\mid\text{other links})\ge1/60-\epsilon/4$
for small $g$. For each small positive $\lambda$,

$$
 \mathbb E(e^{-\lambda Y_f}\mid\text{other links})
       \le 1-\lambda(1/60-\epsilon/4)+\lambda^2/1800 .
$$

For the product over one class the same right side
is raised to the class size by conditioning successively,
since the remaining tests are measurable in the other
links. Exponential Markov with $\lambda$ small compared
with $\epsilon$ bounds the probability of an average
below $1/60-\epsilon/2$ by $\exp(-b''_\epsilon n)$.
The union over the assignments costs at most
$\exp(Cn\log(1/g)/L^4)$ and there are twelve classes.
Finally $\min(t^2,1/30)$ for $t\ge0$ is Lipschitz
with constant $2/\sqrt{30}$, and replacing the vectors
by the net changes each $t$ by at most $2g$. This
proves (4), also when the optimizing directions depend
on the gauge field.

## 4. The curl estimate and its constant

Let a real field $v$ on $B$ have squared norm $n$ and
internal energy at most $c g^2 n$. Then the sum of
squared internal edge differences is at most $2cg^2n$.
Extend the array $A_i(x)=\nabla_i v(x)$ of internal
edges to the whole torus by zero on all other edges.
Also set it to zero at vertices $x$ on the box boundary
or incident to any rough internal face. Only this
auxiliary array is modified. Use the uncut unitary
shifts on the full lattice, with periodic signs after
the box reduction. Take the ordinary real inner product
on fields. Direct expansion gives

$$
 \begin{aligned}
 \sum_{i<j\ {\rm planes}}\|\nabla_i A_j-\nabla_j A_i\|^2
  ={}&\sum_{i,j\ {\rm axes}}\|\nabla_i A_j\|^2
      -\left\|\sum_{i\ {\rm axes}}\nabla_i^\dagger A_i\right\|^2\\
    &+\sum_{i,j\ {\rm axes}}\langle A_j,
                  [\nabla_j,\nabla_i^\dagger] A_i\rangle .
 \end{aligned}                                                       \tag{5}
$$

Indeed the cross term before rearrangement is
$-\sum_{i,j\ {\rm axes}}\langle A_j,\nabla_i^\dagger\nabla_j A_i\rangle$.
The commutator in (5) is $[T_j,T_i^\dagger]$. For
$i\ne j$, wherever $A_j(x)\ne0$, the face at $x$
in these two signed directions is internal and has
chord at most $g^{1/4}$. The two paths thus differ
by at most $2g^{1/4}$ in adjoint norm. The common
input site is a permutation of $x$. For $i=j$ the
commutator vanishes. Consequently (5) is at most

$$
     (16+8g^{1/4})\sum_{i\ {\rm axes}}\|A_i\|^2
                     \le(32+16g^{1/4})c g^2 n .                     \tag{6}
$$

Here $16=4\cdot 2^2$ uses the four differences of
unitary shifts, and the negative square was discarded.

Let $\mathcal F'$ keep those faces of $\mathcal F$
none of whose vertices were excluded in defining $A$.
Under the bound in §2 at most $C(\epsilon+R^{-1})n$
faces are lost. On every retained face the curl in
(5) equals $[T_i,T_j]v$ at its lower vertex.
Thus (6) bounds the sum of the squared right sides
of (3) on $\mathcal F'$.

## 5. Comparison to the normalized field

Write $h(x)=|v(x)|$. On the box,

$$
           \sum_{x\in B\ {\rm sites}}(h(x)-1)^2\le C a^2 n .         \tag{7}
$$

For the average $\bar h$ the sum about $1$ is
$2n(1-\bar h)\le2n(1-\bar h^2)$ by normalization.
On an interval of length at most $2R$, the variance
sum is at most $4R^2$ times the sum of squared
successive differences, by telescoping between
pairs and applying Cauchy–Schwarz. Apply successive
averaging in the four axes, decomposing the variance
into orthogonal differences and using contraction
of the earlier averages in each later difference
norm. Each scalar edge difference is bounded by
the covariant vector difference, proving (7).

At each cell root $o$ take the direction of $v(o)$
when nonzero, arbitrary otherwise. Write $h_o=|v(o)|$,
constant on the cell. Telescoping the tree transports
and summing over the sites of each cell gives

$$
     \sum_{y\in B\ {\rm sites}} |v(y)-h_o w_y|^2
          \le C L^5 g^2 n .                                         \tag{8}
$$

In fact each path costs at most its length times
the sum of squared differences on that path, and
a cell has at most $(2L)^4$ sites. In particular
$\|h_o-1\|_2\le C(a+L^{5/2}g)\sqrt n$ by (7).

On a retained face the following pointwise bound
uses the small chord only on the error vector,

$$
 \sqrt{Y_f}\le\frac{|(1-H_f)v(y)|}{g}
   +2g^{-3/4}|v(y)-h_o w_y|+\frac{|1-h_o|}{\sqrt{30}} .
$$

Indeed first multiply $\sqrt{Y_f}$ by $h_o$ and
bound the difference by the last term. By (6)–(8)
and the Euclidean triangle inequality over faces,
each site occurring at most six times as $y$, we
obtain for fixed $a,\epsilon$ as $g\downarrow0$

$$
 \sqrt{6(1/60-\epsilon)}-o(1)
 \le \left(\frac1n\sum_{f\in\mathcal F\ {\rm faces}}Y_f\right)^{1/2}
 \le \sqrt{32c}+C a+C\sqrt{\epsilon}+o(1).                          \tag{9}
$$

The little errors include $g^{1/4} L^{5/2}$ and
$R^{-1/2}$. The constants multiplying $a$ and
$\sqrt\epsilon$ can be taken absolute for $c<1/320$.
Choose first $\epsilon>0$ and $a>0$ sufficiently
small that the limiting lower bound exceeds the
limiting upper bound, possible since $32c<1/10$.
This excludes such a field on every box satisfying
§§2–3. Union over at most $N^4$ boxes, each with
$n\ge(a/(2g))^4$ eventually, proves (1).

[Finite checks](check_wilson_covariant_edge_dec13.py)
test plane classes, edge orientations, the commutator
term, rough vertices and the constants. The estimate
is on a kinetic form. It does not give a low-energy
lower bound for the interacting Ward denominator.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
