# Gauge equations, the physical test and extra ghost classes

In this note take all fermion equations and work on any invariant
open neighborhood $\mathcal U$ of the support inside the admitted
Wilson gap, with compactly supported smooth coefficients on
$\mathcal U$. Let $E$ count positive oriented links, $V$ sites
and $n_g=3E$. The finite lattice graph is connected. Use the
original $\mathrm{SU}(2)^E$ with the product orientation and
normalized Haar volume $\Omega$. The coefficient space includes
all finite polynomials of [Master §§1–2](master.md), with its
site Chevalley–Eilenberg (CE) ghosts when specified. No dynamical
ghost variables, gauge-fixing prescription or conjugate sources
for the site ghosts are introduced here.

Give the link and fermion antifields degree $-1$ and the
ordinary site CE ghosts degree $+1$; all physical coordinates
have degree zero. Write $D_{\rm tot}=\delta+d_{\rm g}$.
A physical coefficient may itself be odd in the original
Majorana letters. The graded tensor product uses the original
parities, independently of the displayed integer degree.

**Two different answers.**

1. Without CE ghosts, degree zero on the simultaneous invariants
   is detected exactly by the integral of $\omega_D$ on each
   connected component of $\mathcal U$. The image in total
   cohomology of invariant sources with no ghosts and no
   antifields has this same classification.
2. With CE ghosts the full total degree-zero group is
   $$
   H^0(D_{\rm tot})\ \cong\
      \bigoplus_{j=0}^{V}
        \Lambda^j\mathbb C^{V}\otimes
                 H_c^{\,n_g-3j}(\mathcal U;\mathbb C).\tag{1}
   $$
   Here $H_c$ is compactly supported de Rham cohomology and
   negative degrees are zero. Already on a single component,
   there are at least $\binom{2V-1}{V-1}$ independent classes,
   with invariant representatives. Classes with positive
   ghost count can be invisible in the physical test of part 1.
   We give representatives also with the original scalar weight
   as a factor near a positive configuration.

These statements concern the explicitly declared complex. In
particular (1) is not a claim about a larger complex containing
ghost antifields or about a restricted list of local renormalized
operators.

## 1. Reducing to differential forms

The projection of [Mixed §1](mixed.md) followed by $\omega_D$
on commuting degree zero intertwines the full link differential
with the link part of [Master (2)](master.md). It is a homotopy
equivalence even on simultaneous invariants, by the equivariance
there. The scalar output is even since the fermion dimension is
$12V$, and all parities of the intermediate steps are retained.
The residual complex is the space of compactly supported
multivectors in the invariant link frame. With the $b$-letters
written first, identify
$$
 b_{a_1}\cdots b_{a_m} f\ \longmapsto\
 \iota_{X_{a_1}}\cdots\iota_{X_{a_m}}(f\Omega).
 \tag{2}
$$
The order is the displayed operator order. This is an isomorphism
to forms of degree $n_g-m$. Cartan's formula
$d\iota_X=\mathcal L_X-\iota_X d$ and the commutator
$[\mathcal L_X,\iota_Y]=\iota_{[X,Y]}$ show that the differential
is exactly $d$. Indeed moving $d$ to the right gives each
derivative of $f$ with its deletion sign since
$\mathcal L_{X_a}\Omega=0$. Moving each Lie derivative past
later contractions gives exactly the pair part of Master (2).
On $b_a b_b f$ these are $b_b X_a f-b_a X_b f+f^c_{ab} b_c f$,
fixing the sign of every pair. The same commutator identifies the
simultaneous infinitesimal gauge action with the Lie derivative
of forms under the actual gauge flow $Y_\alpha$. Haar volume is
invariant at both ends of each link.

For completeness the top compactly supported quotient is one
copy of $\mathbb C$ per connected component, with finite support
over components. In a chart box a compactly supported top
coefficient $f$ splits as
$$
 f(x_1,x')-\rho_1(x_1)\!\int f(t,x')\,dt
  +\rho_1(x_1)\!\int f(t,x')\,dt
$$
with $\rho_1$ smooth, supported inside the coordinate interval
and of integral one. The first part has a compactly supported
primitive by integrating in $x_1$. Iterate in the remaining
coordinates. Only the product bump times the total integral
remains. Cover the compact support by finitely many such boxes
and a partition of unity. Unit bumps in intersecting boxes are
equivalent by comparing both to a unit bump in the intersection.
A finite chain of boxes along a path thus moves all contributions
in a component to one bump. Necessity is Stokes' theorem.
The original site group is compact and connected. Each orbit
stays in one component. Averaging a primitive of an invariant
top form gives an invariant primitive with compact support, and
averaging a unit bump preserves its integral. This proves the
first statement without ghosts.

An invariant ghost-free degree-zero cycle is also closed for
$D_{\rm tot}$. A primitive in the invariant complex just
constructed is already a total primitive. Conversely if a
ghost-free source is a total boundary, its ghost-free part is
a $\delta$-boundary since $d_{\rm g}$ only increases ghost
degree. This proves the assertion about the physical image
without having to choose representatives of (1).

## 2. Untangling the site ghosts

Write $d_0=-\tfrac12 g^\gamma_{\alpha\beta}
c^\alpha c^\beta\partial^L_{c^\gamma}$ for the pure site ghost
differential. On the residual forms the total differential
is $d+d_0+c^\alpha\mathcal L_{Y_\alpha}$ with the tensor
sign, so $d$ anticommutes with the odd $c$. Introduce the even
operator $A=c^\alpha\iota_{Y_\alpha}$ with ghosts first.
Using the actual sign in $[Y_\alpha,Y_\beta]=
g^\gamma_{\alpha\beta}Y_\gamma$ gives
$$
\begin{split}
 [A,d]&=c^\alpha\mathcal L_{Y_\alpha},\\
 [A,d_0]&=\tfrac12 g^\gamma_{\alpha\beta}
               c^\alpha c^\beta\iota_{Y_\gamma},\\
 [A,c^\alpha\mathcal L_{Y_\alpha}]&=
            -g^\gamma_{\alpha\beta}c^\alpha c^\beta\iota_{Y_\gamma}.
\end{split}
$$
All further brackets vanish because the contractions anticommute.
In particular the two quadratic terms cancel in
$$
 e^A(d+d_0)e^{-A}=d+d_0+c^\alpha\mathcal L_{Y_\alpha}.\tag{3}
$$
Both exponentials terminate. The equivalence preserves total
degree, smooth support and simultaneous invariance, and requires
no orbit regularity.

For a single site $\mathfrak{su}(2)$, $d_0$ takes the three
one-letter ghosts to the three complementary two-letter words
with nonzero signs. It kills the two- and three-letter words
by repetition. Thus the middle degrees form a contractible
pair and the constants and oriented ghost volume survive.
Tensor over the $V$ commuting sites. Every summand containing
a contractible pair is contractible also after tensoring with
compactly supported forms: use the inverse on that pair with
the graded tensor sign. Only the exterior algebra on the $V$
degree-three volumes remains. An entry of ghost degree $3j$
in total degree zero must pair with form degree $n_g-3j$ by
(2). This proves (1).

The degree-three generators are invariant. For the remaining
forms, a gauge motion along a smooth path from the identity
acts trivially on cohomology by the integral of the Cartan
homotopy along that path. To average this identity, cover the
compact group by finitely many neighborhoods on each of which
a path to the group element can be chosen smoothly (concatenate
a fixed path and a local exponential segment). Integrate the
homotopies with a partition of unity. The union of the moved
supports is compact. Thus every surviving class has an invariant
representative. Averaging a primitive also proves injectivity
from the invariant complex.

## 3. Explicit surviving classes on the original lattice

Choose any rooted spanning tree. Use as coordinates the ordered
products $P_x$ along the tree from the root to each other site
and the links $P_x U_{xy} P_y^{-1}$ for the nontree bonds,
with $P_{\rm root}=1$. This is a global diffeomorphism with
explicit inverse: the tree coordinates give the corresponding
links $P_x^{-1}P_y$ in their stored orientations and the
other links undo the two multipliers. The inverse of a link
is used when a path runs backwards. Since $\mathcal U$ is
gauge invariant, in these coordinates
$$
 \mathcal U\simeq\mathrm{SU}(2)^{V-1}\times\mathcal U_* .
$$
Indeed the site transformation by $P_x$ sends all tree links
to one. This is a change of coordinates for computing cohomology,
with no change of the functional. A general site transformation
$g$ sends $P_x$ to $g_{\rm root}P_x g_x^{-1}$ and the other
coordinates to a common root conjugate. No quotient by that
conjugation is made. Let $\theta_x$ be normalized Haar three-volume
on a tree factor and let $\eta_*$ be a compactly supported top
form on one component of $\mathcal U_*$ of integral one,
averaged under the root conjugation.

For a set $I$ of $j$ nonroot sites take
$$
 \alpha_I=\bigwedge_{x\notin I,\ x\ne{\rm root}}\theta_x
                      \ \wedge\eta_*,
$$
in fixed order. This closed invariant form is detected up to
orientation by wedging with $\bigwedge_{x\in I}\theta_x$ and
integrating. The same test kills all other $\alpha_{I'}$ of
that degree by repetition and kills exact compactly supported
forms by Stokes. Thus there are at least $\binom{V-1}{j}$ such
classes. Multiply by any $j$ of the site ghost volumes and
apply $e^A$ of (3), then the inverse of (2) and the section of
[Mixed](mixed.md). The independent count is at least
$$
 \sum_{j=0}^{V-1}\binom Vj\binom{V-1}j=\binom{2V-1}{V-1}
$$
by the binomial convolution. For $j>0$ every representative
constructed this way has zero part at ghost count zero, since
$e^A$ only adds ghosts. It is invisible to the scalar physical
test.

On a component with $w>0$ somewhere one may take
$\eta_*$ proportional to $w$ times a smooth nonnegative
invariant bump times a positive volume form, normalized by
its integral. Gauge invariance makes $w$ independent of the
tree factors in these coordinates. The contractions in (3)
are pointwise, as are (2) and the corrected section in
[Mixed](mixed.md). Therefore the lifted coefficients retain
$w$ as an explicit factor without division at a zero. The
test proves that a general assertion of scalar-only
degree-zero cohomology would fail for this combined complex,
even in a positive component and allowing the original weight.
The construction uses volume-dependent supports and degrees.
It makes no claim that those classes occur among a bounded
list of physical counterterms.
