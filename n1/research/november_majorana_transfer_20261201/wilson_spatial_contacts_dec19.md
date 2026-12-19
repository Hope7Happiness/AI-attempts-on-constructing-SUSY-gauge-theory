# Fixed Wilson quadratic terms on the original link space

[Issue #270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana C14 and C18
at B08, D01 and E07. Li Botao, operator. OpenAI Codex GPT-6 /root,
19 December 2026 UTC. Prior repository inputs at
**8ee87dd7b868d244ba638e31a1dd2d58d59bf86b**.

Use [spatial features (3)–(4)](wilson_spatial_features_dec19.md)
at **9b28e411d7dae173e20fb858655bb9a66f27e92a**, with the
same $B,L_a,K_B,\beta,g,\ell$ and pure measure.
All comparisons of random link functions in this note precede
the Majorana integration. Keep the canonical adjoint Wilson
transport $T_\mu$, flat spin twist and
$K=\operatorname{Re}D_W(0)$. Set $\nabla_\mu=T_\mu-1$.

## 1. Local quadratic forms

At each site $x$ allow a deterministic choice from a fixed finite
list of bounded Hermitian matrix functions $M_x$ on spin and
adjoint color. Each uses a fixed radius of links, transforms by
conjugation at $x$, is smooth near identity and has zero constant
and linear terms there. The required bound is
$$
              \|M_x\|\le C\sum_{\substack{f\\
                         \mathrm{faces\ in\ its\ fixed\ box}}} E_f .
                                                                    \tag{1}
$$
It follows already from the other assumptions on an open box.
In increasing tree gauge each link there has chord at most $C$
times the largest face chord, by adjacent interchanges and
backtracking. Taylor expansion gives (1) near identity, and
boundedness suffices otherwise. Include reflected patterns.

For fundamental generator $-\mathrm i\sigma_j/2$, with
$\sigma_j$ the Pauli matrices, use the adjoint derivative
$A_\mu(x)\times$ for a three-vector of angles $A_\mu(x)$.
Write $M_{x,2}(A)$ for the coefficient of $g^2$ on links with
angles $gA$. It depends only on the oriented four-edge sums
$\mathrm d A$ on the box. Indeed a site rotation by $g$ times
an arbitrary field changes the angles at first order by a
gradient, and conjugation has no effect at order two. In tree
gauge the remaining linear link variables are sums of curls.
Let $\overline M_x$ be the expectation of $M_{x,2}$ in the
infinite-volume limit of the periodic Maxwell Gaussian of
[residual symbol §1](wilson_residual_symbol_dec13.md).
Thus the covariance for $\mathrm d A$ at nonzero momentum is
the projection onto the curl range and is zero at zero momentum.
The limit exists by bounded Riemann convergence of its fixed
Fourier coefficients. Color invariance makes $\overline M_x$
scalar in color, so its comparison with $M_x$ requires no frame.

Let $r$ be the least dyadic integer at least $\ell^5$. Assume
that in every tile $R$ of a partition of the half-open sites
of $B$ into rectangles of $r$ through $2r$ sites per side,
the sum of the means for terms retained there satisfies
$$
        \sum_{\substack{x\in R\\\mathrm{sites}}}\overline M_x
                         \ \ge\ a |R|1 .                             \tag{2}
$$
One may replace $a$ by $a-o(1)$ uniformly. Retained terms use
only links within $B$. Omitted terms are zero in (2).
For any fixed $\epsilon>0$ on every field,
$$
 \boxed{\displaystyle
 \sum_{\substack{x\in B\\\mathrm{half\!-\!open\ sites}}}
           \langle v(x),M_x v(x)\rangle
 \ge (a-\epsilon)g^2\|v\|_{\mathrm{half\!-\!open}}^2
       -\epsilon\langle v,K_Bv\rangle-\langle v,W_B v\rangle .}      \tag{3}
$$
The nonnegative bounded scalar $W_B$ satisfies (4) of spatial
features, including the version majorizing the squared budget
under link perturbations $\le\beta^{-100}$. In this proof
a bound from above uses $-M_x$. All constants may depend on
the finite list, $a$ and $\epsilon$.

### Simultaneous concentration inside tiles

Choose the increasing tree on $R$, remove spin phases and
write $M_x^R$ in the root frame. For $j$ such tiles, their
fixed enlargements of bounded multiplicity, $2L_a\mid N$,
and any $\tau>0$, we claim
$$
 \mathbb P_{\rm g}\!\left\{
  \left\|\sum_{\substack{x\in R\\\mathrm{sites}}}
      (g^{-2}M_x^R-\overline M_x)\right\|>\tau |R|
                 \ \text{on each listed tile}\right\}
                              \le e^{-c_\tau j r^4}.                \tag{4}
$$
The statistic is gauge invariant because the reference mean
is scalar in color. Use a $D=32r$ bond grid. Split by the
sixteen translations and a bounded number of colors as in
[curvature moments §2](wilson_curvature_moments_dec16.md),
so each enlarged tile is strictly interior and there is at
most one mark per cell. Use the largest sublist. Slab Hölder
bounds its joint probability by a product of repeated
probabilities to power $D^4/V$. Thus it suffices to bound a
fully repeated event by $\exp(-c_\tau V)$.

Let $H$ be the largest power of two not exceeding
$\beta^{1/12}$. Eventually $D\mid H$ and $2H\mid N$.
Group the $D$-cells into cubes of $H$ sites as in curvature
moments §3. Each such cube has $k=(H/D)^4$ marks on disjoint
supports with total tile volume at least $H^4/32^4$.
Use the same open chart, mass $G$, tree logarithms $X$ in
fundamental chord units and internal energy $E_{\rm box}$ as
there, from [open charts (2)–(4)](../joint65_20261211/creutz_response_dec12.md).
In particular
$$
 Z_{\rm g}\ge G^{V/H^4} e^{-C V\ell/H},\quad
 \int_{\{\beta E_{\rm box}>A H^4\}} e^{-\beta E_{\rm box}}dU
                       \le G e^{-c_A H^4}
$$
for large fixed $A$. The complement has
$\max |X|\le d=C_A H^{5/2}/\sqrt\beta$ and its integral is
dominated at cost $G e^{C H^3}$ by the normalized curl
Gaussian at precision $\beta(1-C/H)$ in $X$. In particular
write $A'$ for twice the fundamental log coordinates divided
by $g$ in the chosen generator convention. Then $\mathrm d A'$
has Gaussian covariance $(1-C/H)^{-1}$ times the orthogonal
projection onto **open** curls. This uses $g=2/\sqrt\beta$.

In this chart the sum over all marked sites of the norms of
the errors between $g^{-2}M_x^R$ and $M_{x,2}(A')$ is $o(H^4)$.
Here is the estimate including the nonlinear curvature error.
In each fixed support use a local tree aligned at $x$ with
the large frame. Its nontree angles equal the corresponding
linear sums of large-frame curls plus $O(d^2)$, by Taylor
expansion of a bounded number of products. Their squared norms
sum to $O(E_{\rm box})$ by (1)'s tree argument and bounded
overlap. Their maximum is $O(d)$. The additional change to
the tile root has chord $\le C r d$. Taylor through order two,
then Cauchy–Schwarz on the linear times quadratic error, gives
a summed bound
$$
 C\beta\left((1+r)d E_{\rm box}
      +d^2 H^2\sqrt{E_{\rm box}}+H^4d^4\right)
 \le C_A H^4\big((1+r)d+\sqrt\beta\,d^2+\beta d^4\big)=o(H^4).
                                                                    \tag{5}
$$
In particular $\sqrt\beta\,d^2\le C_A/H$. A uniform cubic
remainder in the large tree alone would not give (5).

For every tile choose one element of a fixed finite norming
set of real linear tests on the Hermitian matrices of size
twelve. Include both signs, so a matrix of norm $b$ has
some test value at least $c b$. There are at most $C^k$
choices on the $H$-cube. For fixed choices, testing the sum
of the quadratic expressions gives a real quadratic form on
the curl coordinates, of operator norm at most $C$ by fixed
range and bounded overlap. Its Gaussian mean differs from
the tested sum of $\overline M_x$ by $o(H^4)$, uniformly.
Indeed embed open face coordinates into the periodic list
by zero extension. Removing wrap rows from the periodic curl
matrix gives precisely the open image, since the retained
faces never use wrap edges. The two images share the periodic
curls vanishing on all removed faces, of codimension at most
$C H^3$ in either. Their projections thus differ by rank
$O(H^3)$ and bounded norm. The covariance scalar costs
$O(H^3)$ more. Periodic versus limiting means cost $o(H^4)$
by the finite list and the convergence defining $\overline M_x$.
Reflections simply act on the corresponding oriented links
and real curl components.

If all marks occur, some choice exceeds its Gaussian mean
by at least $c'\tau H^4$ after (5). In standard real Gaussian
coordinates every eigenvalue $\lambda$ of the tested form is
bounded by $C'$ and their number by $C H^4$. For $|t|<1/(4C')$,
$$
  -t\lambda-\tfrac12\log(1-2t\lambda)\le C t^2\lambda^2 .
$$
Choose sufficiently small fixed $t>0$ and use exponential
Markov. The union costs $k\log C=o(H^4)$, giving probability
at most $\exp(-c_\tau H^4)$. Include the two chart costs,
drop crossing Wilson factors, multiply over open cubes,
and divide by the displayed lower bound. This proves the
fully repeated bound and hence (4).

### From a tile average to a field

Mark a tile on failure of the tolerance in (4) or if any
face in its fixed enlargement inside $B$ has $\beta E_f>\ell^4$.
On an unmarked tile the tree link chords, including nontree
edges in that frame, are bounded by $C r^2\ell^2/\sqrt\beta$
by commuting coordinate steps. Write $w$ for the average of
$v$ in the tile frame. The cosine estimate used in spatial
features (9) gives
$$
 \sum_{\substack{x\in R\\\mathrm{sites}}}|v^R(x)-w|^2
 \le C r^2\langle v,K_R v\rangle+
           C r^6\ell^4\beta^{-1}\|v\|_R^2 .
$$
Here $K_R$ uses internal edges only. By (1),
$\sup\|M_x^R\|\le C\ell^4/\beta$. In replacing both columns
by $w$ the error by Young's inequality is at most
$$
 \tau g^2\|v\|_R^2+
   C_\tau\ell^8\beta^{-1}
          \sum_{\substack{x\in R\\\mathrm{sites}}}|v^R(x)-w|^2 .
$$
The latter sum also controls the difference
$\|v\|_R^2-|R||w|^2$ exactly. Equations (2),(4) now give
(3) on these tiles for small $\tau$, since every fixed power
of $\ell$ is $o(\beta)$.

On any marked tile use $C\ell^4/\beta$ on all its sites plus
a fixed multiple of the nearby $E_f$ with $\beta E_f>\ell^4$
on the sites of their fixed supports. These weights dominate
(1) and the missing mean. The squared sum of the first weights
per tile times $\beta$ is $O(r^4\ell^8/\beta)=o(1)$.
The joint probability of $j$ specified marks is at most
$\exp(-c j\ell^4)$ by (4), the distinct-face moment
[energy boxes (6)](wilson_energy_boxes_dec15.md), and the
$O(r^4)$ choices for a face in a tile. Use the larger of the
two sublists and bounded multiplicity. Expand in subsets as
in [spatial features (2)](wilson_spatial_features_dec19.md).
For the high-face contribution use $E_f^2\le2E_f$ in the same
argument. This proves the required squared budget. For the
perturbation majorant halve both thresholds. If there is no
high face at the halved threshold, local trees are in the
smooth region, each local matrix varies by $O(\beta^{-100})$
and the root changes by $O(r\beta^{-100})$, by telescoping.
Thus a perturbed mark requires a mark at these lower thresholds,
and the enlarged weights still satisfy the same moment bound.

## 2. Positive reference form with the Wilson free symbol

Fix $\lambda>0$, $\rho>\lambda$. Use the positive operator $A$
defined by
$$
 \langle v,A v\rangle=(2\rho-\lambda)\langle v,Kv\rangle+
      \frac{\rho}2\sum_{\substack{\mu<\nu\\\mathrm{axis\ pairs}}}
                        \|\nabla_\mu\nabla_\nu v\|^2 .                \tag{6}
$$
In particular the order of the two differences has been fixed.
On each column $0\le A\le C_\rho K$ by $\|\nabla_\mu\|\le2$.
With $\hat q_\mu=2\sin(q_\mu/2)$, $W(q)=\hat q^2/2$ and
$F(q)=W(q)^2+\sum_{\mu\ \mathrm{axes}}\sin^2 q_\mu$, its
free symbol is
$$
 l(q)=(2\rho-\lambda)W(q)+\frac{\rho}2
       \sum_{\substack{\mu<\nu\\\mathrm{axis\ pairs}}}
                          \hat q_\mu^2\hat q_\nu^2
           =\rho F(q)-\lambda W(q) .
$$
The identity uses $\sin^2 q_\mu=\hat q_\mu^2-\hat q_\mu^4/4$.

For the canonical output map in (6) take each first difference
with factor $\sqrt{(2\rho-\lambda)/2}$ and each ordered second
difference with factor $\sqrt{\rho/2}$. On a free periodic cube
let $B_0$ be this map, $P$ projection off its range, and
$\dot B_0(A')w$ its derivative in link angles $A'$ on a
constant column $w$. Define $a_A$ to be the limiting mean
per site of $\|P\dot B_0(A')w\|^2$ on the periodic Maxwell
Gaussian for a unit $w$. Equivalently this is the mean after
minimization over an arbitrary first variation of the column,
as in [residual symbol (1)](wilson_residual_symbol_dec13.md).
The expression is spin independent and color invariant.
The limit exists because the output derivative on constants
is a bounded polynomial multiplier on the links and the
projection has norm one, continuous away from zero momentum.
The omitted ball of radius $d$ contributes at most $C_\rho d^2$
by the same momentum shell count as in residual symbol §2.

For any tiling by the cells of §1, on every field,
$$
 A\ \ge\ (a_A-\epsilon)g^2 1-\epsilon K-
                           \sum_{\substack{B\\\mathrm{cells}}}W_B    \tag{7}
$$
with the same bounded scalar and squared budget conclusions.
As in (3) use only the forward cells for this deterministic
estimate. To prove it fix a large integer $h$ independent of
$\beta$. In a box of $h$ consecutive sites per direction
starting at $x$, retain outputs of (6) supported inside it
and minimize their squared norm over fields taking value $w$
at $x$. Divide by $h^4$. This gives $\langle w,M_x w\rangle$.
It is positive and uniformly bounded by the trial field zero
away from $x$. At identity the pinned free quadratic form on
variations is strictly positive by the internal first differences
and connectedness. Matrix inversion gives smoothness near
identity. A constant trial field gives zero constant and
linear terms. Gauge covariance is exact by transforming all
minimized variables. Remove any flat spin phases on the box.
Keep only boxes within one half-open cell. Every output occurs
at most $h^4$ times, so the full form dominates the sum of
these matrices. The fraction of omitted starts on every tile
is at most $C h/r=o(1)$.

The quadratic coefficient of this local matrix on angles $A'$
is precisely
$$
 h^{-4}\min_\phi
       \|R(B_0\phi+\dot B_0(A')w)\|^2 ,                              \tag{8}
$$
where $R$ keeps the internal output coordinates of an auxiliary
periodic $h$-cube. Indeed the minimizing field is smooth and
constant at zero order. At first order normal equations
minimize the displayed norm with $\phi(x)=0$, which can be
dropped by subtracting a constant. Only internal link angles
enter (8). It is a positive quadratic form of their curls.

We give the lower comparison of its mean with $a_A$.
In the full infinite-volume curl Gaussian the internal face
covariance dominates the projection onto curls generated by
internal links whose **every** incident face is internal.
To see this first use any larger periodic cube, extend the
specified links by zero, and note that all their curls are
supported in the internal faces. The full projected covariance
on that subspace is identity. Pass to the limit.
On the periodic $h$-cube this same subspace has codimension
at most $C h^3$ in the periodic curl range, since one deletes
only that many link columns. Under its unit Gaussian use
(8) on the periodic representatives. Removing output rows
replaces distance from the free range by distance from the
sum of that range and the discarded output space, again losing
at most $C h^3$ dimensions.

For clarity, on the full periodic curl space use the transverse
mean-zero representative and the linear map to
$P\dot B_0(A')w$ with real Gaussian inputs. Removing either
input or output directions loses at most the sum of the
largest $C h^3$ squared singular values, for each removal.
This follows by the projection trace formula, also after
one restriction by contraction. Below $|\hat q|\le d$ the
total squared Hilbert–Schmidt norm is at most $C_\rho h^4 d^2$
by the shell bound. Above it the squared operator norm is
at most $C_\rho/d^2$. Splitting the map and bounding the
squared norm by twice the sum gives total loss per site
at most $C_\rho(d^2+1/(h d^2))$. First take $d$ small and
then $h$ large. Thus the limiting mean of each retained
$M_{x,2}$ for this fixed $h$ is bounded below by
$(a_A-\epsilon/4)1$. Apply (3) with smaller tolerance,
allowing for the at most sixteen cells meeting an edge.
This proves (7). The order of limits only selects a fixed
local form. No auxiliary periodic fermion replaces the actual
one.

## 3. Using a polynomial of the positive form

Fix $M>\sup\|A\|$ over all links and periods, and an integer
$n\ge1$. For $p(y)=(1-y/M)^n$ and $f(y)=y p(y)^2$, (7)
implies
$$
 f(A)\ge(a_A-\epsilon)g^2 1-\epsilon K-
                           \sum_{\substack{B\\\mathrm{cells}}}W'_B .  \tag{9}
$$
Indeed apply (7) to $p(A)v$. The inequality
$1-p(A)^2\le (2n/M)A$ loses at most $C_n g^2 K$.
Also $p(A)Kp(A)\le C_\rho A\le C'_\rho K$ by (6).
Choose the earlier tolerance accordingly. The stencil of
$p(A)$ has fixed radius $2n$ and uniformly bounded entries.
Thus one can take
$W'_B(x)=C_n\sum_{y\in B:\,\mathrm{dist}(x,y)\le 2n\ \mathrm{sites}}W_B(y)$
on the fixed enlargement. The squared sum increases by at
most a fixed constant. Its coefficients still depend only
on links in $B$. To confine the weights to $B$, whenever
$y$ is within $2n$ of a wall, split at $W_B(y)=b$ for
small fixed $b>0$. Below it telescope along a shortest path and use
$$
 W_B(y)|v(x)|^2\le 2 W_B(y)|v(y)|^2+
 C_n b\sum_{\substack{e\ \mathrm{on\ path}\\\mathrm{edges}}}
                                      |\nabla_e v|^2 .
$$
Take $b$ small using bounded path multiplicity.
Above it charge the coordinate projections at all these
$x$, of total rank at most $C_{n,b}\sum_{y\in B\ \mathrm{sites}}W_B(y)^2$,
with bounded coefficients. Their **index lists** depend only
on $B$. This last version uses such additional projections
in (9). It is useful with the phase argument at cell walls.

The [finite tests](check_wilson_spatial_contacts_dec19.py) check free symbols,
polynomial losses and finite curl ranks over the two-element
field. The real covariance and probability bounds are analytic.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
