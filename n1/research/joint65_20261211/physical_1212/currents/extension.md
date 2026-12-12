# One extension for local products with arbitrary numbers of currents

Li Botao (李博滔), human operator. ChatGPT GPT-6, internal author
`/root/currents`. 12 December 2026 UTC. Tasks E07-wilson (#16),
november-majorana-source-pressure-20261201 (#270) and
overlap-adjoint-20261205 (#305). Input main
`b269cb361075db617fe1ebf15dbb9d66de2fc45b`. Scope is this directory.
The missing input for E10–E13 and E16 here is a simultaneous prescription
for the diagonals of all the Wick graphs on the two actual weak sequences
of [the joint limit](../../seventy_1212/joint.md). We use the expanding
physical boxes and the resulting free four-space limit. For the lattice
matching see [the products proof](../products.md).

## 1. Scalar prescription and continuation

Use the physical components $F,\lambda$ and $S_\mu$ of the
[Wilson calculation](../../seventy_1212/wilson/ward.md) or the
[overlap calculation](../../graded_1212/ward/README.md), with their
respective time indices. The color kernel is the identity. Per color the
spin kernel is $+\gamma\cdot\partial G\,C$ on Wilson,
$-2\gamma\cdot\partial G\,C$ on overlap. The curvature kernel is the
curl in each endpoint of $\delta_{\mu\nu}G$. The factor two follows
from the original positive Majorana exponent and
[WilsonFrame.overlap, lines 52–63](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L52-L63).
The donor defines half the sum of the identity and chirality times the
polar sign. Its GW proof uses the involutions under the safety hypothesis.
Here the full safe operator is used. There is no inverse on a projected
column and no division by its Pfaffian. The continuum coefficients use
the direct symbol limits of joint §4.

Each vertex is a vacuum Wick monomial of arbitrary derivatives of these
fields. Pair distinct vertices only, keeping every ordered slot and
Majorana crossing sign. For each edge use its **own** complex variable $t$
and replace the scalar, **before** any differentiation, by
\[
 G_t(z)=\frac{(\mu^2 |z|^2)^t}{4\pi^2 |z|^2},
 \qquad G=G_0,\qquad z=x-y .
\]
Here $\mu>0$ is one fixed inverse length for every word. This is a choice
of local contact scheme. There is no change of physical field or charge.
For each pairing average the iterated Laurent constant coefficients at
all $t=0$ over the factorially many orders, with unprocessed variables
generic. Include the empty pairing with coefficient one. Denote the
resulting extension by a subscript $R$ in this directory. A single fixed
order without symmetrization need not respect relabelings. For example,
$t/(t+u)$ gives zero in one order and one in the other.

Here is a continuation proof, also giving a finite algorithm. On a graph
of $m\ge2$ labeled vertices translate the first to the origin and use polar
coordinates in the $4(m-1)$ relative variables. An edge with $j$ scalar
derivatives has power $d_e=2+j$, with radial exponent $-d_e+2t_e$.
Take all real parts initially large enough to differentiate ordinary
functions. On the unit sphere near any direction, group equal positions
into clusters. Distinct clusters stay separated in a sufficiently small
patch. Use the internal linear differences within each group and coordinates
along the group centers as smooth coordinates on the sphere. Indeed at
a point with those differences zero the radial vector varies only the
centers. The implicit function theorem eliminates one center coordinate
with nonzero radial derivative. The internal differences remain independent.
Cross kernels, the Jacobian and the partition of unity are smooth there.
Use a finite such cover. Recursively polar-decompose each nontrivial
internal group. Its size decreases strictly. In every resulting integral,
the factor at a cluster $I$ with radial variable $r$ has the form
\[
 r^{4(|I|-1)-1-\sum_{e\subset I}d_e+2\sum_{e\subset I}t_e}
\]
times a smooth amplitude and the other radial powers. This includes
nested groups, since an internal edge takes one power at every enclosing
radius. Clusters with no internal edge have integrable powers.

With a cutoff equal to one at the lower end, subtract the ordinary
Taylor polynomial of each radial amplitude through degree
$\max(0,\sum_{e\subset I}d_e-4(|I|-1))$. For the power $r^j$ integrated
from zero to one the returned term is the Taylor coefficient divided by
\[
 4(|I|-1)+j-\sum_{e\subset I}d_e+2\sum_{e\subset I}t_e .
\]
Changing the smooth cutoff away from zero adds the corresponding regular
integral. The Taylor remainders are integrable on a complex neighborhood
of zero, including any fixed number of logarithms from parameter
differentiation. Nested remainders use mixed derivatives of the original
smooth amplitude. Thus there are only finitely many linear pole factors.
The meromorphic continuation is unique from the initial region, including
on patch overlaps. This proof also works for a disconnected graph.
A compact test seminorm of order
$(m-1)(1+\sum_e d_e)$ suffices locally before any additional exterior
test derivatives. Indeed there are at most $m-1$ nontrivial groups per
chart, and each consumes at most $1+\sum_e d_e$ derivatives. The center
and all radii are bounded on the given compact. One may take each Laurent
coefficient by successive small contours of strictly hierarchical radii
so no sum of their variables vanishes. For each fixed finite graph the
radii can for example decrease by a factor four at each step with largest
radius below $1/8$. Taylor remainder bounds on these contours give
continuity in that seminorm.

## 2. Power counting and compatibility

* Under simultaneous dilation of the relative coordinates by $\rho>0$
  the unextended graph acquires
  $\rho^{-\sum_e d_e}\exp(2\log\rho\sum_e t_e)$.
  This identity continues meromorphically. The averaged constant term
  is $\rho^{-\sum_e d_e}$ times a polynomial in $\log\rho$ of degree
  at most $m-1$. To see finiteness expand the analytic numerators in
  homogeneous Taylor terms. A homogeneous pole through the origin costs
  one degree. There are at most $m-1$ such factors per chart, so no
  term of higher positive total degree can give a constant Laurent
  monomial in any order. For any fixed compact test of the rescaled
  coordinates the bound is consequently a constant times
  $\rho^{-\sum_e d_e}(1+|\log\rho|)^{m-1}$ in the preceding seminorm.
  The singular order at the full diagonal is at most
  $\sum_e d_e-4(m-1)$, in the sense that local extension differences
  at that diagonal use at most this many derivatives of delta.
  Indeed a distribution supported there acts on a finite transverse
  Taylor jet by continuity and Taylor's remainder under a shrinking
  cutoff. Its derivative of order $k$ scales with power $4(m-1)+k$.
* On separated groups cross edges are smooth, with variables independent
  of the internal ones. Their constant terms are the original cross
  kernels. Each internal group uses only its own variables in its own
  relative coordinates. Uniformly permuting all edges gives independent
  uniform induced orders on the disjoint internal edge sets, by counting
  interleavings. In detail, with $q$ cross edges and $k_j$ internal
  edges in cluster $j$, the number of full orders inducing a specified
  internal order in every cluster is
  $(q+\sum_j k_j)!/\prod_j k_j!$. Indeed choose positions for each
  internal list and the cross list by a multinomial, then order the
  cross list in $q!$ ways. The probability is $\prod_j(1/k_j!)$.
  Thus the extension there is exactly the product of
  the extended internal graphs with the smooth factors. This proves
  the same local scaling assertion at every partial diagonal, using
  only its internal powers. It also proves compatibility when a common
  vertex joins graphs in otherwise independent difference variables.
  In particular any forest has the ordinary tensor product extension
  in its edge differences. A smooth addition to a pair kernel is
  handled by expanding it first, keeping its smooth edges outside
  this rule. A smooth edge needs no parameter.
  Apply the counting successively down any tree of separated
  restrictions. At a node the law of the retained internal orders
  is again the product of uniform laws. At the leaves the same
  factors result as from direct restriction to the leaves. An edge
  discarded from the parameter list at an upper node is smooth on
  that chart, so it stays an ordinary multiplier below. For two
  overlapping groups neither containing the other, one does not
  multiply two extensions sharing singular edges. On the intersection
  of their separation charts one uses the common refinement of the
  partitions. All edges between its different cells are smooth by
  at least one separation. At an actual joint collision, two different
  polar covers of any patch give the same distribution on every test
  compactly supported on that patch: the integrals agree on the open
  product of starting right half-planes, hence the meromorphic
  continuations agree, and so does the specified average of constant
  terms. The Ward calculation uses this particular order average and
  the same $\mu$ everywhere. Arbitrary compatible finite changes of
  scheme need not obey it. These facts permit the
  thermal smooth differences in the lattice matching.
* The single edge uses $G_t$ locally integrable and holomorphic near
  zero. Distributional derivatives commute with each constant term.
  This keeps the entire double curl, the gluino derivative contact,
  Bianchi and the Leibniz identity for derivatives of an entire
  vertex. The rule does not declare a product of singular factors to
  equal the product of their individual extensions. In particular an
  equation edge in a cycle must retain its parameter until the joint
  operation. Derivative identities holding at generic parameters pass
  through the operation by linearity.
* The prescription uses a single graph distribution even at overlapping
  diagonals. Different recursive covers continue the same integral.
  On a separated subcluster it restricts to the prescription already
  given there. This is compatibility of local subtractions. It makes
  no claim that singular restrictions to a submanifold can be performed
  in arbitrary orders without counterterms. A new composite at one point
  is specified as a Wick vertex, not as a pullback of the unrenormalized
  product.

## 3. Adjoints and source lists

All real rotations, translations, slot permutations with their fermion
signs and adjoint operations commute with this extension. The reason is
that before continuation the scalar is radial, conjugation replaces
$t$ by $\bar t$, and the permutation of edges also permutes the averaged
orders. For a time reflection with signs $s_\alpha$ equal to $-1$ on
the temporal axis and $+1$ elsewhere, order reversal on a spin pair
requires
\[
 -s_\alpha R_{\rm spin}(\gamma_\alpha C)^T R_{\rm spin}^T
       =\overline{\gamma_\alpha C}.
\]
Here $R_{\rm spin}$ means the reflection matrix called $R$ in the
respective [Wilson](../../seventy_1212/action/README.md) and
[overlap](../../graded_1212/algebra/README.md) proofs, $-C\gamma_0$
and $C\gamma_4$. The identity follows from $C^T=-C$, $C^2=-1$,
$\gamma_\alpha^T C=-C\gamma_\alpha$, Hermiticity and
$\gamma_{\rm time}\gamma_\alpha\gamma_{\rm time}=-s_\alpha\gamma_\alpha$.
The extra minus is reversal of the differentiated argument. Each
curvature index supplies its own reflection sign. The independent
check uses both original bases. In the donor's multiplicative reflection
convention [Cone.lean, lines 23–34](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Reflect/Cone.lean#L23-L34)
the two odd phases and the crossing sign multiply to $i^2(-1)=1$.
Its multiplication lemma needs disjoint reflected support. Here, in
the order-reversing Majorana convention, the same crossing is already in
the reversal of the two odd words. No additional factor of $i$ is used.
Products crossing the reflection plane in the positivity argument have
strictly separated halves, so all local extensions act within the two
halves separately. The adjoint statement alone does not prove positivity.

Color invariants, both parities and every spin component can be selected
after linear extension. An absent source contributes no edge or variable.
Insertion of a unit vertex changes neither the graph nor the constant
term. Thus a restriction of a finite list gives the already specified
coefficient. These properties are needed for the [Ward proof](ward.md).
