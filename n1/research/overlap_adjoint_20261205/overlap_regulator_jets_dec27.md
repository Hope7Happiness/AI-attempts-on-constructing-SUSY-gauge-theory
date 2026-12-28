# Stationary transfer of the six breaking terms through cubic order

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap E07.2.
Li Botao, operator. OpenAI Codex GPT-6 /root, 27 December 2026 UTC.
Input main **0dbd0f4fea2ca8d642bbb20ab43e0678c9dd2626**.

Use the selected massless SU(2) adjoint Majorana half-overlap,
periodic gauge, four antiperiodic spin axes, fixed smooth collar,
trivial imposed center and zero angle. Keep the positive exponent,
fixed orientation, all saturations and original single denominator.
Take the cutoff limit at fixed period before the selected period
limit. Retain the almost-every-coupling and zero-energy selections
and the hypotheses of the cited adjoint results, including
[November §§7–16, 118–120 and 126–127](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02),
PDF blob **693327be07b624cd7c98344da10f6c6bab533fbb**.

* [Common (1)–(3)](overlap_schedule_common_dec26.md)
  **c07cdcd69795530093b3566ba10ce8640ca61923**.
* [Supercurrent (1)–(9a), (13)](overlap_supercurrent_separated_dec25.md)
  **c7243f773b7215c5e43a3654569860108ad099b8**.
* [Rows (1)–(4), Lemmas 1–2](overlap_complete_breaking_dec26.md)
  **5a929d45142dc5b2042a37236fb186f63c0bc7cb**.
* [Breaking, Lemma 1](overlap_schedule_breaking_dec26.md)
  **0992360b2935d173f30409d694a615f25f76e188**.
* [Tree §§1–4](overlap_window_tree_dec25.md)
  **002b3d6d8e26d18537b122bae1a9df1d572a4d68**.
* [Loop (1)–(4)](overlap_window_loop_dec25.md)
  **adfd5193f2963937adb8c996f1ea587c3362ee59**.
* [Linear (2)–(4)](overlap_division_linear_dec24.md)
  **46cb5a1bb46922831f48fca12c52cc5c390f9c41**.
* [Ends (5)–(8)](overlap_occupied_ends_dec24.md)
  **3c27ff60b3809220492baf75556549295d15ff1b**.
* [Stationary (1)–(4)](overlap_occupied_stationary_dec24.md)
  **be6db9289afcec35ad04616a858153b785a437dd**.
* [Rectangular (3)–(8)](overlap_occupied_determinant_dec24.md)
  **99ccc444c8cc938df7160bc6f07061d8c77ef898**.
* [Bands (3)–(4)](overlap_occupied_bands_dec24.md)
  **f7332454fb005e30cec2a97a8cb97eaced2631b5**.
* [Match §§1–3](overlap_window_match_dec25.md)
  **e3d30da0d8f82675dcd1fe6be16ec830ece9209b**.
* [Components §§1–3](overlap_occupied_components_dec24.md)
  **78e89b5f5123d3c7a9104642d7f2c4751a5217e4**.
* [Mixed (1)–(5)](overlap_occupied_mixed_dec24.md)
  **0acf56e684731b3bb5b6cabfb00e02c4c1bd8326**.
* [Words (1)–(3)](overlap_occupied_words_dec24.md)
  **72170af7001bbbb355ebe1409d7f09eb4df5b1f1**.
* [Support (1)–(7)](overlap_regulator_support_dec27.md)
  **23f311b25a13055655190bd1f424938a5f5b4290**.
* [The lattice identity (5), (17)](ward20_current_and_defect.md)
  **b329e53892664337843c780a5750c964309e57af**.

## 1. The comparison on the original history

Fix the original ratio $L$, depth $N$, comparison
inverse couplings $x_j=x+j\ell$ and weights
$h,t_j=\tau(x_j)$ as in Components. Write $\beta_N$
for the actual *top* inverse coupling of Common, before
subtracting the collar shift. Thus $\beta_N$ and $x_N$
are bounded above and below by constant multiples of
one another. In this calculation $N$ denotes $N_1$
of Common. Work first in the plus output, charge
$-1$ channel of Supercurrent. Include the entire
sum over the $L^4$ children in each step. There
is no factor $L^{-1}$ on a child as there was
for the mass tangent of Tree.

Consider a single $b_i^{(-)}$ of Rows. Retain
the profile dependence at its original position
and put back the common divisor $ht_N$ only
when passing from a Taylor coefficient to
a representative. Keep two kinds of coefficients,
in unweighted spin and link coordinates.

* Keep the one-slot part of ordinary link
  degrees $1,2,3$ with no bare squared coupling.
  Include the projections on the incoming
  reference bands. At the bare end use the
  open projection of Words. Call these Taylor
  coefficients $G$ in this calculation.
* Keep the flat three-slot part, **including**
  its bare squared coupling. After startup the
  corresponding coefficient $Q$ also includes
  the terms produced by a fluctuation as
  described in §4.

For the collar and the variation of the overlap
operator the first list is empty. The collar
uses the differentiated face with the original
weight, as in Support §4. At the top the second
list comes only from the overlap variation.
It is the projected three-letter part. The raw
one-letter part from normal ordering and any
contraction to one letter at identity vanish by
global color covariance. The remaining terms
with an explicit squared coupling and a link
argument are retained in the error estimate in
the next step calculation.

At each step transport $G$ by the stationary
field $V(B)$ at the coarse potential $B$, using
the exact one open end of Rectangular (7) at
zero wave and the stationary occupied graph.
Take the three Taylor orders of the result.
Transport $Q$ on three flat ends at zero wave.
Add the coefficient in §4 to $Q$ at output.
Use the covering lattice with common signed
placements, as in Tree. These are operations
on derivatives at identity. No approximation
of the full measure by its stationary value
is used.

The norm of a kernel in these assertions is
the absolute coefficient sum at an assigned
root with weight $(1+r)^3 e^{c r}$. Here $r$
is the sum of distances from that root to the
slots and link or curvature arguments in the
units of the kernel. For fixed arities this
is bounded by a fixed multiple of the connected
length in Tree §1, and conversely. Sum the
profile **as a functional**, with the supremum
over tests of norm at most one in Supercurrent
(5). More explicitly, take the norm of the
functional on each fixed set of kernel positions
before summing absolute entries. All its value
positions lie over descendants of the assigned
root. In the estimates of moments one may
therefore replace the profile outside a ball
of fixed dimensionless radius by a cutoff.
The rate $c>0$ may differ between the orders,
as specified below.

**Proposition.** Start with any one of the six
rows. Let $m=N-j$ and restrict initially to
$0\le m\le C_0\log x_N$ with any fixed $C_0$.
For sufficiently large fixed $L$ and then
$h$, the stationary coefficients have the bounds
$$
 \boxed{\quad
 \|G\|+\beta_N\|Q\|\ \le C_{L,h} L^{-m},
 \qquad P_{7/2}G(1)=0,\quad (v,x)(G)=0,\quad
                  P_{9/2}Q(1)=0 .\quad}                           \tag{1}
$$
Use the readings $v,x$ of Supercurrent (4).
The same assertion holds in the reflected channel.
The ratios $t_j/t_N$ are bounded in both
directions on this interval. In fact the
estimate on $G$ will use no coupling.

The rate in (1) is useful because
$\|\mathcal M_s^{-1}\|\le2L^{1/2}$ in
Supercurrent (8). The coefficients here are
auxiliary Taylor data. Passing to that actual
inverse requires a bound on the difference
from the integrated row.

## 2. The linear coefficient

Use **potential** coordinates for the first
coefficient of $G$. Use the full projected
spin tensor, without replacing it by a value
at a site. It kills any gradient of a potential
by gauge covariance and the zero flat value.
At the top the two readings involving a derivative
on the slot or the curvature vanish by Rows,
Lemma 1. For the product, one of the two
differences vanishes in each reading. For
Bianchi the linear curl is closed. For the force
the Wilson incidence and central derivative
have the same value on a linear curl. For the
kinetic term $2D-K$ annihilates affine slots on
the flat cover, with $D$ the half-overlap and
$K$ the central Dirac difference. The profile is
at the root. This proves the initial zeros,
including the affine profile.

For each child use the flat stationary potential
extension of November (8.18)–(8.19), modulo a
gradient, and the flat spin end of Ends (7).
Their absolute row sums with a small fixed
exponential in the displacement from the parent
and the first three coarse distance moments obey
$$
 \begin{array}{ll}
  C L^{-1-k} &\text{on }k=0,1,2,3\text{ fine differences of the potential},\\
  C L^{-3/2-k}&\text{on }k=0,1,2\text{ fine differences of the spin end}.
 \end{array}                                                       \tag{2}
$$
For the first line use November p. 57, with
gauge smoothing index at least six. In the
second, the four boxes in Ends (7) give,
for a difference of order two, the convergent
majorant
$$
 C L^{-3/2-2}\!
 \sum_{\substack{l\in\mathbb Z^4\\\mathrm{aliases}}}
      (1+|l|)\prod_{\substack{\mu=1,\ldots,4\\\mathrm{axes}}}
                          (1+|l_\mu|)^{-4}.
$$
The cell factor is $L^{-2}$. A crossing of a
cell boundary is included in the fine difference.
The phases are bounded on the common strip of
Ends. Fourier inversion in coarse variables on
a smaller strip proves (2) with rates and
constants fixed before $L$.

The lifted constant and affine spin tests are
constant and affine, respectively, on the fine
sites. The constant factor is $L^{-3/2}$ and
the slope factor $L^{-5/2}$. On a coarse
potential of degree at most two the lifted curl
is affine, with factors $L^{-2}, L^{-3}$ on
the constant and the slope, with a possible
additional constant from the slope. These
facts follow by differentiating the principal
alias, since the other aliases have all these
zeros. Translating the expansion center only
adds lower tests. The input tensor lies in the
projected band. Thus it acts on an affine
spin test by its projected test in the sense
of Supercurrent §2, including any constant
produced by differentiating the projection.
An affine profile at the parent becomes a
constant plus $L^{-1}$ times the corresponding
affine profile at the child. The output tests
therefore pair only with the input zero readings.
This proves their exact propagation.

Here is the norm estimate on that subspace.
For a child at $o$ expand a coarse profile
in fine units about $o$. Its constant, linear
and remaining parts have functional costs
$C,C/L,C/L^2$ on the bounded descendant set,
including derivatives up to three. For the
constant part expand the potential row through
quadratic degree and the spin row through
linear degree in their fine positions about
$o$. Use forward difference interpolation on
lattice polynomials. A discrete curl of a
quadratic is affine. Constant, curl-free
linear and curl-free quadratic potentials are
gradients on the cover. Equivalently the
polynomial with a prescribed affine closed curl
is unique modulo a gradient. Hence after the
gradient identity the potential costs are
$CL^{-2}, CL^{-3}, CL^{-4}$ for the constant
curl, linear curl and remainder. On the spin
side they are $CL^{-3/2},CL^{-5/2},CL^{-7/2}$.
In the product, all costs larger than
$CL^{-11/2}$ are precisely the three zero
readings with constant profile. With the linear
profile only the constant curl times constant
spin test must be dropped. That is the zero
$v$ reading. With the remaining profile,
$L^{-2}L^{-2}L^{-3/2}=L^{-11/2}$ already.

For precision, the subtraction at a common
position is made **inside** the two kernel
sums. The subtracted polynomial terms are
full sums, so their vanishing uses only the
readings just proved. Each retained Taylor
remainder at distance $r$ has the powers of
$L$ above times at most $C(1+r)^5$ from
telescoping. This also holds for distances
larger than $L$ by separate bounds, or by
telescoping with shifted centers along the
entire segment. By (2) the outgoing weight
costs at most $C(1+r)^3 e^{Ccr/L}$ besides
the attached row weights. Choose $c$ small
and fixed before $L$, with $C/L\le1/2$
in the exponent. The input exponential
pays all remaining powers. We get a bound
$CL^{-11/2}$ per child in the **same**
weighted coefficient norm, hence
$$
                 C L^4 L^{-11/2}=C L^{-3/2}                        \tag{3}
$$
on the linear coefficient. We did not bound
separate curvature coefficients before using
the linear Bianchi relation.

## 3. The two higher orders

Use Tree §3 with one open end. Complete the
linear tensor in the ambient space by the
following fixed linear rule. Express each link
argument modulo gradients by the based axial
circulations of Stationary §3. On a lifted path
the elementary identity is the sum of its
oriented plaquettes and the potential difference
of the two endpoints. The latter sums to zero
against the tensor. Replace each circulation
by the actual based curvature and transport
the spin index from the root, averaging axis
orders as for the original stencils. Include
the actual projection. These operations leave
the target first derivative unchanged. They
cost only a polynomial in true length per
fixed derivative. This completion is used to
supply higher orders, while (3) keeps the
original potential coefficient.

Subtract the completion from the prescribed
second jet. This difference kills a gradient
in either argument and lies in the flat spin
band, by differentiating covariance and
projection and using the lower zeros. Apply
the same axial rule in both slots. Do this
once more at order three, subtracting both
completed lower orders. The resulting higher
coefficients can be kept in based curvatures.
In particular no bounded inverse to a curl
at zero momentum is needed.

To bound a transfer at order $k=2,3$, retain
the incoming order-$k$ curvature coefficient
as a separate linear term. Its sole propagation
uses $k$ copies of the stationary linear curl
row $\Psi$ of Stationary (2)–(3) and the flat
end. Keep this expression for the inherited
coefficient at the next root. Its completion
may be used when processing higher orders.
The first omitted order after this change
of representation is $k+1$. The outgoing
weight is paid by the attached rows and
$C(1+r/L)^3 e^{Ccr/L}$. Since the curl
row costs $C L^{-2}$, with the same bound
for any fixed moments at a smaller rate,
the inherited bound with all children is
$$
            C L^{4-3/2-2k}\le C L^{-3/2}.                         \tag{4}
$$
No axial conversion is iterated on this part.

The other contributions at this order are
linear in the incoming **lower** tensors.
They include the negative completions of
all lower output terms. Their maps are
bounded by $C_L$ in a smaller positive rate.
Here are the derivative requirements for
this assertion.

* A Taylor coefficient of the transferred
  one-spin term always has at least one
  argument in the marked vertex. Consequently
  only two derivatives are needed on the open
  end, including the incoming stationary graph
  and the actual reference projections. Use
  Stationary (1), Rectangular (6)–(8) and
  the inverse differentiation in Tree §3.
  The order-three change of the unmarked
  occupied graph is unnecessary.
* The fine stationary field itself is needed
  through degree three. In the slice coordinates
  of Mixed (2) write $S_3,S_4$ for the third
  and fourth homogeneous parts of the classical
  action, $a_{\rm lin}$ for the first response
  and $a_2$ for its quadratic term. The cubic
  term in the fine variable is exactly
  $$
   -C_{\rm id}(0)
      \left(\partial_a S_4(a_{\rm lin}(B),B)
       +\partial_a^2S_3(a_{\rm lin}(B),B)\,a_2(B)\right).           \tag{5}
  $$
  This is the degree-three part of
  $\partial_a S=0$, since its linearization
  is $C_{\rm id}(0)^{-1}$. Compose with the
  original fine-link predictor. The slice gap
  (8.37), paths and contractions of November
  §§14.2–14.3 bound these products in connected
  length with the response root fixed.
* In a product, sum first over the incoming
  positions, then along the attached kernels
  keeping their touching index fixed. The
  output span is bounded by the joined lengths.
  An axial conversion or a change of transport
  adds only paths of length $C(1+r)$ with a
  fixed polynomial number of positions. Reserve
  a rate for each **generated** order, first for
  order two and then for three. The bound (4)
  is uniform at these smaller rates since it
  needs no extra powers on the input positions.

A change of slice fixes the coarse root values
and acts on the spin and gauge arguments of a
mark together. Thus the stationary transferred
jet is independent of the tree by Stationary
§2. This is needed also for an insertion with
nonconstant profile.

## 4. Three spin slots

At fixed fine and coarse links the one-spin
transfer after stripping the common displacement
is a single open end. Use the order-one
homogeneous term of this mark in the two
link variables, denoted here by $G_1(a,B)$
with the parent and all its children included.
Use the unmarked term $W_1(a,B)$ of Mixed (1)
summed over translates. Both terms are in the
actual output excitation coordinates. With
$Z$ the centered real slice Gaussian of covariance
$C_{\rm id}(0)$, the flat source for three
spin slots at step $j+1\to j$ is
$$
 \frac{1}{\beta_{j+1}}\,
             \mathbb E\big(G_1(Z,0)\,W_1(Z,0)\big).                \tag{6}
$$
The product retains the marked slot first. As
in Loop (2) one may give it an odd source on
the left so the whole factor is even. The two
orders in the half variance add. The scalar
part of $W_1$ is zero and its exterior part has
degree two. When contracting the two link
arguments against the covariance the two
vertices are joined. In particular (6) has
norm at most $C_L\beta_{j+1}^{-1}$ times the
linear input norm, with a smaller fixed rate.
Its value is slice independent by the linear
root-fixing change of Loop §2. The term uses
the actual varying coupling at this step.

A flat one-spin output from contracting two
slots within $Q$ is zero by color invariance.
For the three open ends, the total projected
constant-slot coefficient of $Q(1)$ vanishes
by Supercurrent, Lemma 2. Here the sum of
the flat kernel over all three positions is
already in the three zero-momentum bands.
With constant profile subtract the product
of the three ends at the input root. This
sums to zero against the alternating tensor.
A telescoping difference on one slot costs
$CL^{-5/2}$ by (2). With the nonconstant
profile remainder there is a factor $L^{-1}$
instead. For this estimate the projected
constant tensor vanishes at each child after
its internal sum, prior to the displacements
of the children. It has the required proper
signed symmetries at that child by the
averaged placements. Thus, as in Tree (2),
the estimate in the same rate is
$$
              C L^4 L^{-9/2-1}=C L^{-3/2}.                        \tag{7}
$$
Use the factor $(1+r)^3$ in the input
norm for the displacement. If $r>L$,
the separate end bound costs a polynomial
$C(1+r/L)^3$ and
$(1+r/L)^3\le 8(1+r)^3/L$.
For $r\le L$ the extra displacement factor
$r/L$ suffices. In particular the constant
in (7) does not deteriorate if the fixed
rate supplied by (6) is small.

At the bare end the local terms and their
fixed Taylor derivatives have bounded connected
sums by the block chains of Breaking, Lemma 1,
and the projected free strip. The linear
coefficient needs its pre-ratio rate also on
the kinetic difference, supplied by the fixed
bare Wilson gap at identity. The coefficient
of the overlap term uses
$g_0^2=4/(\beta_N-2\kappa)$, so the initial
norm of $\beta_N Q$ is bounded. The ratios
$\beta_N/\beta_{j+1}$ are bounded on the
specified interval, by the fitted running
bounds of Common and Components. Multiply
all four recurrences by $L^m$ and the last
one also by $\beta_N$. Their diagonal bounds
are $C/\sqrt L<1/2$, and their off-diagonal
bounds are fixed at $L,h$, from earlier
orders only. Taking the supremum first for
the linear coefficient, then for the other
three in order, proves (1).

In (1) one can evaluate the ideal jets on
a finite short chart as in Match §1. The
part beyond connected length $\delta_L b$
for small fixed $\delta_L>0$ costs
$C_{L,h}L^{-m}e^{-c_L b}$ after a rate
decrease. The difference of a periodized
stationary input and the covering calculation
has the stronger side error of Tree §4.
There are only finitely many arities here,
with at most one more response (5) than in
Tree. Keep each exponential discrepancy in
the difference when changing charts. For
a finite projected reading one can correct
to the exact zeros in (1) with the bounded
stencils of Supercurrent (7), at this same
exponential cost. These statements about
jets concern the regular chart. The terms
on its complement belong to the full step
estimate.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
