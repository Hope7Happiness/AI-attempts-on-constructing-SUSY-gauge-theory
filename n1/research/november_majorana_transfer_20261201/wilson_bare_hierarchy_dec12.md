# A full-sequence limit for bare Wilson paths, ordinary gluinos and equations

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), november-majorana-source-pressure-20261201, Wilson–Majorana.
C14, C18, D01–D04 and D11. Li Botao, human operator.
OpenAI Codex GPT-6, /root, derivation. 12 December 2026.
Input main **d65fb0c241e1230ee64617846ee531ca4fd7ebfd**.
[Graph propagation (1)](wilson_graph_propagation_dec12.md)
**8933f0e28d35a64d058473a63ef193ce1943b246**.
[Original equation prescription (3)–(12)](wilson_equation_distributions_dec07.md)
and [center identity (4) and calendar (5)](wilson_center_limits_dec07.md)
at **154e3f550b563977d207c7684456a7356dab35a7**.

## 1. Which coexisting limits are fixed

Use the same joint physical calendar in the original
thermal Wilson law with zero angle, no background,
periodic gauge and space, antiperiodic gluino time,

$$
 a_n=(36\cdot3^n)^{-1},\qquad L_n=3^n,\qquad
 N_n=36\cdot3^{2n},\qquad \beta=4\log N_n .
$$

Take the original choice $m_n=0$ or any sequence
eventually in the union

$$
 \left[-1/2592,-m_0\right]\ \cup\
                         \left[-b/\beta,\infty\right) ,
 \quad 0<m_0\le1/2592,\qquad 0<b<b_{\rm pole},                       \tag{1}
$$

with fixed constants. Always use the original signed
partition in that box. The three estimates in the graph
propagation proof are uniform on their respective
pieces with $K=1$. None is asserted across the missing
interval. No nonzero renormalized soft mass or
interacting coupling has been fixed by (1).

Use $k$ equations $D_W\psi$ followed by $l$ ordinary
gluinos $\psi$, with their original smeared factors
$a_n^{3/2}$ and $a_n^{5/2}$ respectively, at independent
positions. Use unit or smaller spin-color covectors
in all twelve components, extended multilinearly.
Apply the **same single subtraction**
$\exp(+\xi^T D_W C^{-1}\xi/2)$ of the equation proof
to the whole list of odd source tags, before extracting
any coefficient. Use $u$ additional independent gauge
base points with weight $a_n^4$ each and a smooth joint
test $\Phi$ in all $k+l+u$ four-vectors supported in
the product of $[-R,R]^4$. Use $R\ge1$. A fixed Borel
function $F$ of finitely many fundamental path matrices
can accompany the entire word, with $\|F\|_\infty\le1$.
For example it can carry the actual color transport
between any two insertion points. Tensor-valued
dressings are read entrywise. Finite sums and the
products already prescribed at a common base point
use their full joint graph.

Each path is a fixed finite concatenation of
axis-parallel segments. For each vertex coordinate
allow an integer affine combination of the position
coordinates with constant in
$\bigcup_s(36\cdot3^s)^{-1}\mathbb Z$.
Use segments parallel to their declared axis for
all positions. This includes fixed anchored paths,
translated polygons and coordinate-ordered paths
between variable endpoints. Zero length gives the
identity. All coordinates are exactly on the fine
lattice at lattice test points eventually, in a
fixed compact subset of the growing box.

For each set of positions subdivide on every common
line into nonoverlapping elementary segments using
all endpoints there, with any further cuts at
intersections. Assign independent fundamental Haar
matrices to distinct positive elementary segments.
Use the same matrix for every occurrence and its
inverse for a reversal. Write $\mathcal H(F)$ for
the integral of $F$ under this rule. The result
does not depend on further subdivision by invariance
of Haar and independence. For a permutation $\pi$
of the $k$ ordinary labels when $k=l$, the subscript
$\pi$ identifies the $i$th equation position with
the $\pi(i)$th ordinary position, **before** forming
this graph. Put $M_{ij}=f_i C^{-1}g_j^T$ for the
corresponding equation and ordinary covectors.

The limit of the ordered physical coefficient on
the entire sequence is zero if $k\ne l$. If $k=l$
it is exactly

$$
 \boxed{\displaystyle
 (-1)^{k(k-1)/2}
 \sum_{\pi\in S_k\ \mathrm{permutations}}
  \operatorname{sgn}(\pi)
  \left(\prod_{i=1}^k M_{i,\pi(i)}\right)
  \int_{\mathbb R^{4(k+u)}}\!
             \Phi_\pi(x)\,\mathcal H(F_\pi)(x)\,d^{4(k+u)}x .}       \tag{2}
$$

The empty lists are included. For odd-source
coefficients instead use the sign $(-1)^{k(k+1)/2}$.
The physical mixed contact has coefficient $+C^{-1}$.
The same rule is used on coincident path data.
For example a fundamental matrix followed by its
inverse on the mixed diagonal is the identity
before integration. Independent resampling on
the diagonal would give the wrong contact.

## 2. A uniform estimate when ordinary rows remain

The finite source identity (4) of the equation proof
is a polynomial identity before division, valid
also for a negative scalar mass: shift the mass
upward as an indeterminate until invertible and
compare the two polynomials. Therefore $k>l$ gives
zero and for $k\le l$ each equation pairs with a
distinct ordinary label at the same site. There
are $l!/(l-k)!$ such assignments with their actual
Grassmann signs. Each mixed pair leaves the measure
factor $a_n^4$ and contraction $M_{ij}$. The remaining
ordinary minor is the **complete** one, including
kernel saturation. Odd remaining degree vanishes.

Write $l-k=2h>0$. If the path list has $P$ segments,
a safe bound on the number of nonempty elementary
edges is $J=P(3P+2)$: on each original segment
there are at most $2P$ collinear endpoints and
at most $P$ individual transverse intersections.
The graph propagation estimate at $k_{\rm local}=0$
bounds every site reading against $F$ by

$$
        4 C^{2h}(C'\beta^6)^J e^{-D}.                                \tag{3}
$$

Here $D$ is the least sum of the prescribed pair
distances of just the $2h$ remaining sites. Use
one constant $c_*>0$ making each distance at least
$c_*/\beta$ times periodic graph distance in all
three cases, since the fixed-mass rates stay positive.
The bound holds at every choice of positions,
even when the paths depend on the unmatched sites.

Write $a=a_n$ for the rest of the proof. Bound
$e^{-D}$ by the sum of the pairing weights.
For one pair choose its first site inside the test
cube. The second sum over the whole torus is at most

$$
 \left(1+2\sum_{j\ge1\ \mathrm{steps}}e^{-c_*j/\beta}\right)^4
      \le(1+2\beta/c_*)^4.
$$

Hence the measured cost per surplus pair is at most
$a^5(2R/a+2)^4(1+2\beta/c_*)^4$.
With $B_R=(2R+2)^4$, the absolute integrated reading
is bounded by

$$
 \frac{l!}{(l-k)!}\frac{(2h)!}{2^h h!}
  4 C^{2h}(C'\beta^6)^J B_R^{k+u}
  \left[a B_R(1+2\beta/c_*)^4\right]^h\|\Phi\|_\infty .              \tag{4}
$$

This tends to zero for every fixed list and is a
uniform order-zero distribution bound on that list.
Every power of $\beta$ in (4) is paid because
$\beta=4\log N_n$ and $N_n=1/(36a^2)$.
There is no fixed-graph assumption on the positions.

## 3. Determine the balanced limit before smearing

At $k=l$ the finite identity (6) of the equation proof
gives exactly the alternating readings of the graph
vacuum with the sign in (2) and mixed measures as
above. It remains to take those vacuum limits,
including after each identification of positions.

Fix a permutation and use the $k+u$ independent
four-vectors on this diagonal. In each coordinate
form the differences of the resulting endpoint
coordinate functions. Ignore identically zero
differences, keeping those equalities in the path
construction everywhere. A nonzero constant difference
has a fixed positive absolute value. The remaining
functions have a nonzero integer coefficient of at
least one variable. Away from their zero hyperplanes
the ordering of all endpoints in each coordinate
determines the entire graph, including tangencies,
coincidences, repetitions and orientations. Thus
$\mathcal H(F_\pi)$ is constant on each resulting
open region, even for a Borel $F$.

Let $A_\pi$ be the number of nonconstant differences,
at most $4(2P)^2$. Outside their strips of width
$|\mathrm{difference}|\le\sqrt a$, all nonempty
edges have at least $a^{-1/2}$ fine bonds eventually.
An intersection coordinate also comes from an
endpoint coordinate on a transverse segment. By (1)
of graph propagation with no rows or polynomials,
the error against $F_\pi$ relative to Haar is at most

$$
        4[(1+C e^{-c/(\beta\sqrt a)})^J-1] .                         \tag{5}
$$

Inside the strips use the absolute cost
$4(C'\beta^6)^J$ from (3) at $h=0$. For each strip,
hold all but one coordinate with nonzero coefficient
fixed. Its section has length at most $2\sqrt a$
and at most $2/\sqrt a+2$ grid points. Thus the
total grid measure inside is at most
$4 A_\pi B_R^{k+u}\sqrt a$. The analogous continuum
volume has the same bound. Comparing the cell
integral to the sampled test costs at most
$4(k+u)a\|\nabla\Phi_\pi\|_\infty$ per unit volume,
using the maximum coordinate derivative. A cell
meeting a boundary hyperplane starts in one of the
strips eventually, since the finite affine slopes
are fixed. Taking the test to be zero off its support,
the union of contributing cells has volume at most
$B_R^{k+u}$. If there are no variables, all nonzero
differences are constants and (5) applies directly.

These bounds prove (2), and give a uniform absolute
bound without derivative loss. For example each
permutation costs at most

$$
 B_R^{k+u}\|\Phi\|_\infty
 \left(1+4[(1+C e^{-c/(\beta\sqrt a)})^J-1]
       +16 A_\pi\sqrt a(C'\beta^6)^J\right),
$$

eventually, with at most $k!$ permutations. The
derivative enters only in estimating the convergence
error. In particular the old balanced and excess
equation restrictions can now be removed on this
family. No limiting ordinary propagator has been
multiplied by a contact distribution.

## 4. Joint meaning and scope

The finite Haar graph laws are consistent under
subdivision, reversal, concatenation and omission.
On the countable fixed grids they therefore give
one probability law by the extension theorem for
consistent finite-dimensional distributions.
Every gauge-only anchored finite list converges
in variation to its graph reading by (5), with
the graph products applied after taking the
density. For independent translated cylinder bases,
distinct cylinders have no common bond outside
a finite union of hyperplanes. Their joint Haar
reading factorizes there. In particular a bounded
translated cylinder smeared over its base has
limiting first and second moments of the constant
Haar reading. At a prescribed common base one
instead retains the single joint graph. These are
statements on readings, without asserting finite
signed laws positive or taking point values of
weak-star classes. At $m_n\ge0$ positivity also
gives convergence in mean square for those smears.

The common limits respect the finite source-list
restrictions, order signs and conjugation, since
the original identities are simultaneous on this
sequence and use the common contact subtraction.
In the [compact exact center identity, §§2–4](wilson_center_limits_dec07.md)
a fixed closed polygon disjoint from the boundary
of the prescribed surface acquires its same linking
sign. For translated closed polygons the bounded
sign functions converge almost everywhere as in
that proof. On every pairing diagonal with independent
translations use (5) outside the strips and the
vanishing strip bound inside. The joint Haar law
is itself invariant under fixed edge sign changes.
This does not determine relative thermal flux weights.

The nonzero term in (2) is a local equation contact
times a bare transport law. The calculation does
not give an interacting separation witness, the
critical trajectory, the complete renormalized
local composite family or its supersymmetry
currents. In particular taking the entire sequence
in (1) does not solve the renormalized D01–D04 or
D11 requirements.

[Exact finite checks](check_wilson_bare_hierarchy_dec12.py)
test contact order, graph identifications, strip counts
and the measure factors for unmatched rows.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
