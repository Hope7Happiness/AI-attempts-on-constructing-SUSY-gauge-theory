# A coupling bound for the integrated coefficients of each breaking term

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

* [Jets (1)–(7)](overlap_regulator_jets_dec27.md)
  **2e87e557dde4e78770cd8285c1c4b6620f25e8f2**.
* [Supercurrent (1)–(15)](overlap_supercurrent_separated_dec25.md)
  **c7243f773b7215c5e43a3654569860108ad099b8**.
* [Rows (1)–(4)](overlap_complete_breaking_dec26.md)
  **5a929d45142dc5b2042a37236fb186f63c0bc7cb**.
* [Breaking, Lemma 1](overlap_schedule_breaking_dec26.md)
  **0992360b2935d173f30409d694a615f25f76e188**.
* [Tree §§1–4](overlap_window_tree_dec25.md)
  **002b3d6d8e26d18537b122bae1a9df1d572a4d68**.
* [Loop (1)–(4)](overlap_window_loop_dec25.md)
  **adfd5193f2963937adb8c996f1ea587c3362ee59**.
* [Match (1)–(6)](overlap_window_match_dec25.md)
  **e3d30da0d8f82675dcd1fe6be16ec830ece9209b**.
* [Mixed (1)–(5)](overlap_occupied_mixed_dec24.md)
  **0acf56e684731b3bb5b6cabfb00e02c4c1bd8326**.
* [Stationary (1)–(4)](overlap_occupied_stationary_dec24.md)
  **be6db9289afcec35ad04616a858153b785a437dd**.
* [Generated (1)–(3)](overlap_occupied_generated_dec24.md)
  **a13af93f6505d5b66921d18e16d2f1fcfe3a5bcb**.
* [Components (1)–(4)](overlap_occupied_components_dec24.md)
  **78e89b5f5123d3c7a9104642d7f2c4751a5217e4**.
* [Local (1)–(3)](overlap_division_local_dec24.md)
  **4eaabd8fabdb19f3d377fe7701b94e11e091efe7**.
* [Linear (1)–(4)](overlap_division_linear_dec24.md)
  **46cb5a1bb46922831f48fca12c52cc5c390f9c41**.
* [Inherited (1)–(3)](overlap_occupied_inherited_dec24.md)
  **69098102f891afa35f8f070a4ebdbe44ab4218f6**.
* [Startup (1)–(2)](overlap_occupied_startup_dec24.md)
  **71c4234fcddd2237c65bbe7ace0651e1700e4e4d**.
* [Reset (1)–(4)](overlap_occupied_reset_dec24.md)
  **24c9d1a2838b102f244d857bf10b0a29ab61f043**.
* [Integrand §§1–3](overlap_occupied_integrand_dec24.md)
  **2d7533f6e81eb64d8a9b608248764072445d4367**.
* [Wave (1)–(5)](overlap_occupied_wave_dec24.md)
  **98e52052436fd601bd05b5449c38bdfced0c89c0**.
* [Rectangular (6)–(7)](overlap_occupied_determinant_dec24.md)
  **99ccc444c8cc938df7160bc6f07061d8c77ef898**.
* [Support §4](overlap_regulator_support_dec27.md)
  **23f311b25a13055655190bd1f424938a5f5b4290**.
* [Trajectory (1)–(9)](overlap_occupied_trajectory_dec24.md)
  **861e6c03a5bd8857304e336f339076d1115f7b58**.
* [Common (1)–(3)](overlap_schedule_common_dec26.md)
  **c07cdcd69795530093b3566ba10ce8640ca61923**.

## 1. Statement at the fixed ratio

Use the actual original integration of Common at
sufficiently large fixed $L$ with the hypotheses
of Jets. Keep the unmarked fits, including their
dependence on the cutoff and period. Write $N$
for the original depth, $\beta_N$ for the top
coupling as in Jets, $x_j$ for the comparison
inverse coupling of Trajectory, and $h,t_j$
for the slot and link weights of Components.
All rows in this note are divided by $ht_N$.

For the charge $-1$ part of one of the six rows
in Rows §1 form the effective vector $w^i$
of Supercurrent (13), with its profile in
Supercurrent (5). There is an exact choice
of the local expansions in that integration,
common to all the rows and the two equations,
such that
$$
   \boxed{\quad
        |w^i|\le C_{L,h}/\beta_N\quad(1\le i\le6).
         \quad}                                                    \tag{1}
$$
The constant is uniform in the period and
cutoff beyond the fixed onsets. Here $w^i$
is in the original integration. No equality
of effective coordinates in two integration
schemes is assumed. Use the signed reflected
construction for the other output. The
coefficients of the physical currents will
be compared by a separated test.

Let $j+1\to j$ be the step under consideration.
Put $m=N-j-1$, $y=x_{j+1}$, $g=y^{-1/2}$,
$b=\lceil(\log x_j)^2\rceil$,
$S_y=\exp((\log\log y)^2)$ and $t=t_{j+1}=g S_y$.
As in Match, $p$ can denote different fixed
polynomials bounded by $C_{L,h}(1+b+S_y)^C$.
On the interval $m+1\le C_0\log x_N$,
$g^2\le C/\beta_N$, and $t,t_j,t_N$ are
within fixed factors. We may take $C_0$ as
large as required at fixed $L$.

Use as comparison at level $j$ the two
lists of Jets divided by $ht_N$, realized
on common good rectangles with actual
transports and flat reading corrections as
in Jets §§3–4. Denote the comparison by
$H_j$. At the top use the open projection
of the raw one-slot row and the full
three-open term of the raw cubic on the
bare wedge. Retain the missing terms in
the exact difference. At other levels these
are insertions in the regular exponent.
One odd marker on the left makes the
coefficient even. The comparisons have
zero readings and norm at most
$C_{L,h}L^{-(N-j)}$. Indeed a transported
based curvature and each of its normalized
derivatives costs $C t_j$ times a fixed
power of its path length on the common
chart. There is at least one curvature in
$G$. The flat three-slot part $Q$ has
factor $\beta_N^{-1}/t_N$, with $h$ fixed.
Use the true length sums of Jets.

Let $T_j$ be linear transfer with the child
sum written explicitly. We prove
$$
  \left\|\sum_{\substack{u\ \mathrm{at}\ o\\\mathrm{children}}}
        T_j H_{j+1}^u-H_j^o\right\|
               \le C_{L,h} \beta_N^{-1} L^{-m}.                    \tag{2}
$$
At $m=0$ take the full raw row in place of
$H_N$ on the left. The norm uses the cubic
directions and third slot moments of Supercurrent
and **five** regular output derivatives. Include
the value norm on the assigned exceptional
sets. The spare derivative on the incoming
unmarked scalar of Reset is used in §4.

The five-derivative version of Supercurrent
(2), (6), (8), (13) holds with the same powers
on this odd channel. In Linear §§2–4 and
Supercurrent §2 the principal one-slot
Taylor remainder with five arguments has
bound $CL^{-5}L^{-3/2}$ per child. Four or
fewer arguments evaluated at zero use the
differentiated gradient identity there.
Three slots need one extra difference or
a link argument, and higher counts and
long inputs already have the stronger bounds.
Every other term uses the product and chain
rules up to the output order, with no loss
of a derivative of the marked input. Thus
reducing the marked order from six to five
also permits iteration on arbitrary errors.
The columns themselves may retain all six
orders. Use a fixed cover reserve in Local
and Linear throughout.

## 2. Which terms must be calculated

All estimates through §5 are linear in the
input size on the right of Jets (1). Suppress
$L^{-m}$ in these estimates. Temporarily
multiply the mark by $ht_N$. In these units
an error $pg^4$ is sufficient. At order
$g^2 t_N$ a constant independent of $y$
is required. In particular one cannot use
a polynomial in $b$ at that order.

Use the additive representation of Match
(2), (4)–(6) on the fixed-ratio unmarked
history. It gives a positive exterior part
$\widehat W_{j+1}+R_{j+1}$, with connected
flat coefficient sums of $\widehat W_{j+1}$
at most $C_{L,h}/y$, and
$$
   \|R_{j+1}\|\le g^{11/4},\qquad |z_j|\le C_{L,h}g^2 .
                                                                    \tag{3}
$$
For the second inequality use Loop (4) and
Match (5). Keep the actual scalar regular
input of size at most $C_{L,h}g^2 S_y$,
the actual flags and the entire unmarked
wave $z_j$. These estimates are at the
physical fit. The unmarked reexpression
is independent of the odd mark.

Here and in the three-slot calculation
use the excitation convention of Rectangular.
By Supercurrent (9) the three centered letters
on the ket have relative sign $\mathrm i^2=-1$
after the common one-letter phase is removed.
Thus the negative cubic in the overlap
**breaking** in field order enters the
bare three-open ket with positive coefficient
$g_0^2/4$. Use the two one-slot terms with
the sign of the breaking in (9a). The double
contraction is impossible on a three-slot
vertex. A single pairing of the three bare
letters at a fixed fine field may be made
by Rectangular (7) directly, with the raw
contraction. Equivalently, project on the
incoming wedge first with its internal
pairing, then transfer the three excitation
slots with their projected contraction.
These agree by applying the two identities
to the same ordered word. In particular the
raw contraction must not be added to both.

In the regular connected sums count degree by
November (14.13). Each ordinary link argument
or Gaussian displacement has degree one,
each explicit $\beta_{j+1}$ in the classical
action has degree $-2$. The mark starts at
degree one, except for $Q$ which starts at
degree two. Count $\widehat W_{j+1},z_j$ and
the incoming regular scalar as degree two.
We retain only the following terms.

1. For $G$ alone retain the first three
   degrees in the fine and coarse fields.
   With one unmarked occurrence retain its
   degrees one and two against $G_1$, and
   its degree one against $G_2$. With two
   retain only two first degrees against
   $G_1$. Use connected moments. For this
   list the required *unmarked* gauge
   degrees are at most four in the classical
   action, two in the unscaled terms.
2. With $Q$ retain its flat and first link
   terms, and its flat term with one
   unmarked first degree. Keep all pairings
   inside the mark.
3. With one $\widehat W_{j+1}$, one wave
   derivative or one incoming regular
   scalar only $G_1$ is required. Treat
   these three cases separately.

To justify this truncation apply Components
§§3–5 and Match §2 at a single marked root.
The mark after removing its divisor has
zero constant one-slot term. On common
short rectangles its analytic rows have
the same fixed derivative bounds as the
projected ends in Match. For a remainder
of order four after five normalized output
derivatives, at most three differentiated
arguments need Taylor completion to four.
Each additional differentiated argument
already has a weak factor. For the linear
terms carrying $\beta^{-1}$ only the
order-two remainder is required. In bare
infinite kernels first cut the block chains
of Breaking, Lemma 1. At fixed degree the
polynomial in chain length from derivatives
is paid by their spare exponential. For the
collar use Support §4, including the
undivided derivative on the complementary
flag. Its nonlinear part costs
$C_{L,h}g^2 t^3$ times a fixed polynomial
in $1+b$ before division and its linear
part is treated with the explicit squared
coupling terms.

Use the rescaling disk of Match §2, with
one extra retained degree for the mark.
The unmarked majorant on that disk is the
same as there. A single mark has polynomial
cost, paid first by a label radius and then
by removing that radius once. Unused terms
therefore have bound $pg^4$. A factor
$R_{j+1}$ contributes at most $p g^{11/4}$
times $p g$ from the mark by Local and
Components, hence $p g^{15/4}$. Both bounds
are smaller than $g^2t_N$ eventually. The
regular scalar is estimated in its given
norm, without a Taylor assumption on it.

The short cuts, common-rectangle changes
and their negative copies use the proof
of Match §2 on the actual masks. The mark
has fixed arity before its products, one
distinguished root and absolute sums with
positive rate. In the retained terms at
most two other small vertices touch it
directly or by a third vertex. An overlapping
support costs at most a power of $1+b$ at
fixed arities and fixed $L$. A long attached
path costs $p e^{-c_L b}$. A forced failure
uses the price in Components (3) or Startup,
with the polynomial placement bound of
Support §2 for the bare chains. Only one
marked radius is removed. Each such error
is smaller than $g^4$ in the stated norm.
For the short polynomials remove the
interior profiles by Generated §2 on the
common union. The finite union of read lists
has polynomial size and the discarded cost
is bounded by
$g^{-C}p\exp(-c_L S_y^2/(1+b)^C)$,
also with five derivatives. The scalar
case on longer supports is detailed in §4.

## 3. The conditional polynomial calculation

At fixed tags apply the normalized Gaussian
calculation of Mixed §1 to the first list.
Write $G(a,B)$ in this paragraph for the
open one-letter image at fixed links, before
the Gaussian expectation, including the
incoming one-letter coefficient. The fine
slice coordinate $a$ is relative to the
predictor at the coarse potential $B$,
as in Mixed. One may treat $G$ as a single
additive insertion in the outgoing exponent
before integrating the slice. Indeed
Rectangular (7) gives the open letter on the
common displaced ket. The odd marker moves
with it. The coefficient after integration
is the normalized first moment in the
commuting even algebra, with the even
occupied exponent of Mixed still present.

In the following calculation take the fixed
tags first. Use the actual marginal covariance
on every list. At second order in the
unmarked vertices the logarithm gives half
the joint third cumulant with $G$. In a
Gaussian product the disconnected contractions
cancel. For three labelled vertices the
subtractions are the three pair-times-single
terms with coefficient $-1$ and the product
of singles with coefficient $2$. Thus the
net coefficient is $1$ on connected pairings,
$1-1=0$ on the two-component ones, and
$1-3+2=0$ on the three-component ones.
This remains true with the original exterior
order since the marked factor including
its marker is even.

If $q$ classical interaction vertices supply
$\beta_{j+1}^q$ and there are $k$ pairs, the
resulting power is $r=q-k$. Connectivity
gives $k\ge q$ including self-pairings in
the count. A term of external link degree
$n$ is retained through $n-2r=3$. Hence
only
$$
            r=0,\quad n\le3,\qquad
            r=-1,\quad n\le1                                      \tag{4}
$$
can occur. Here the incoming scalar, wave
and $\widehat W$ cases of list 3 are still
excluded. A change of the Gaussian mean or
covariance uses its actual dependence on
$B$ when assigning $n$.

**The term with no inverse coupling.**
For $r=0$ every other vertex is classical
and the connections form a tree, possibly
with no edges. To verify its value directly
write $\bar a=\bar a_{\rm id}(B)$ and
$C=C_{\rm id}(B)$ for the ideal affine
Gaussian center and unit covariance in
November (14.6). In this paragraph only,
write $R=R_{\rm int}$ for the classical
interaction in (14.7). It occurs with
**negative** sign in the exponent. Evaluate
$G,R$ and all their indicated fine derivatives
at $(\bar a,B)$. The tree terms through degree
three are
$$
  \left[G-(\partial_aG) C\,\partial_a R
       +(\partial_a G) C\,(\partial_a^2 R) C\,\partial_a R
  \right]_{\le3}.                                                 \tag{5}
$$
The notation $[\,]_{\le3}$ keeps Taylor
degrees zero through three in $B$. A single
edge differentiates each of its endpoints.
With two edges and $G$ at an end there are
two choices for its neighbor, removing the
factor $1/2$. With $G$ at the middle the
two derivatives of $R$ each have degree
at least two, so the product has degree
at least four. This accounts also for
terms from differentiating the mean and
the covariance with respect to $B$.

The stationary equation is
$a-\bar a=-C\,\partial_a R(a,B)$, since
the residual coarse square and the coarse
action have no fine derivative. Iterating
twice gives to degree three
$$
 a-\bar a=-C\,\partial_a R
                + C\,(\partial_a^2 R) C\,\partial_a R .
$$
The quadratic term of $G$ in this difference
starts at degree four. Thus (5) is exactly
the three stationary jets in Jets §§1–3.
One must use the affine center in the
conditional expectation leading to (5).
Using the stationary center there as well
as the two corrections would repeat the
shift.

**The inverse-coupling terms.**
At $B=0$ a one-slot result vanishes by
color. The only way to leave more slots at
$r=-1,n=0$ is the product of the two linear
terms $G_1,W_1$ of Mixed, with a single
Gaussian pair. This is precisely Jets (6).
The normalization divides by the unmarked
integral, so an open product with no joining
pair is absent. For $r=-1,n=1$ it suffices
to bound the ordinary first derivative of
the full coefficient. Its rooted connected
length sum is at most $C_{L,h}/\beta_{j+1}$.
Indeed the Gaussian contractions join the
rooted kernels, with any unused arguments
filled by the mean or its derivatives.
An exterior pair carried by $W$ stays
attached to its vertex. Sum along a
spanning tree of the contractions with
the mark fixed as in November (14.10).
All rates may decrease a fixed number
of times. In a based axial frame at the
mark, a linear coarse potential at distance
$r'$ is bounded by $C(1+r')^C t_j$ from the
plaquettes of that frame. The same bound
holds on normalized directions with the
cubic growth in the norm. Frame rotations
of the output slots use paths to their
positions, paid by the same moments.
Consequently the cost on the regular chart
is $C_{L,h}g^2 t_j$ including the derivatives.
Here a bound by the diameter of the whole
rectangle would lose a power of $b$.

**Localizing these formulas.**
For the actual no-hole tensors use the three
replacements of Generated §3 on all the
labelled products above. At fixed tags a
connected term can be summed over all
unmarked positions. Disjoint Gaussian read
sets with independent marginals give exactly
zero. For the cut terms with window
covariance keep every overlap before
replacing this covariance by the ideal
one. The three-vertex version is valid
because a connected contraction contains
paths from the mark to both roots. Restore
the tails of the marked ends, the occupied
terms, and the classical cubic and quartic
as in November §§14.2–14.3. Through degree
three on the mark use the full chain rule
for the frame, including the second-order
frame acting on the first-order argument
and the cubic part of the argument itself.
It gives the original analytic germ by
equality on a neighborhood of identity.
A discrepancy from a cut row is bounded
by $C_{L,h}(1+b)^C e^{-c_L b}$, in the
rooted coefficient norm, by telescoping
the connected product.

For clarity the affine mean itself here
is needed through **third** order, one
order beyond the comparison in Generated §3.
Write the mean as the window inverse times
the negative normal-equation right hand
side, as in November (10.19). The right
hand side vanishes at identity, so only
two derivatives of the inverse enter.
The third derivative of the right hand
side is a finite product of path derivatives
of the no-hole rows. The true-length cut
uses the same power-times-exponential
bound in (14.12). For example in a product
of two inverses and a differentiated Gram
row, replace each of the three factors in
turn. Both endpoints and every derivative
position are kept. A window discrepancy
crosses a boundary at distance at least
$c_L b$ and a path discrepancy has this
much missing true length. The extra powers
from derivatives are paid by a rate
decrease. The same computation applies
to the first derivative of the covariance.
At the finitely many retained orders this
proves the claimed replacement error,
also on returning to the common axial
frame. A term omitted by the Taylor
cutoff in the coarse field has the bound
$p g^4$ by the proof of Generated (3),
keeping degrees through $3+2r$ before
cancellations. For the raw moments this
can require degree seven if $r=2$.
That case has two classical cubics and
one linear mark and needs just their
leading field arguments. The common
frame changes, five direction derivatives
and polynomial sizes of the overlapping
root lists are included in $p$.

It remains to justify taking these
**conditional** expressions for the
actual tag average. Expand the conditional
marked moment and the conditional unmarked
integral in the order variable of (14.13).
The marked conditional moment starts in
order one. Its coefficients of orders one
and two, summed at the marked root, are
tag independent up to
$p e^{-c_L b}$. Indeed they are the
stationary linear and quadratic terms,
the zero flat one-slot contraction and
Jets (6). The stationary terms are
independent by Stationary §2. The Gaussian
covariance in Jets (6) joins two first
derivatives of internally gauge-invariant
kernels at fixed coarse root values.
The linear slice change in Loop §2
identifies the two covariances. This proves
the assertion at the marked root, with
uniform errors from the replacements just
proved. In the ratio of the tag averages
the contributions through third order,
apart from the mean of the conditional
moment, are its lower coefficients in
connected tag products with the first
and second unmarked coefficients. Use
the logarithm for the unmarked coefficients.
The disconnected products cancel by
the same two- and three-vertex formulas.
Independence of disjoint tag lists bounds
the number of placements in a connected
product by a fixed power of $1+b$ per root.
Include zero covariances to sum the whole
marked list first, using one common ball
containing all its tag reads. Subtract
its tag-independent coefficient as in
Mixed §3. The resulting bound is
$p e^{-c_L b}$, also after both other
root sums. The averaging of the conditional
third coefficient itself preserves the
uniform connected bound. This proves (4)–(5)
for the required calculation, with no
comparison of a disconnected extensive
moment on its own.

## 4. Scalar input at full strength

List 3 includes the incoming regular scalar
with norm at most $C_{L,h}g^2 S_y$ by Reset.
Dividing a bare norm bound for this product
by $t_N$ would lose $S_y$. We use its
**conditional covariance** with $G_1$.

For a scalar on a cover of size $n>(1+b)^2$
use the spare cover exponential of Local
and Inherited before enlarging any chart.
The total error costs $p e^{-c(1+b)^2}$.
Otherwise the union of the two read lists
has polynomial size in $1+b$. Keep the
actual marginal of this union, at fixed
tree tags. Remove the short interior profile
of the mark as in §2, keeping the scalar
and **its** profiles. A fine scalar on an
assigned exceptional branch has already
been estimated separately. No regular
scalar is required to have an analytic
Taylor expansion on its good domain.

Write $a=\bar a_{\rm cut}(B)+g Z$ as in
Components §2. The covariance of $Z$ is
$y C_{\rm cut}/\beta_{j+1}$ with the
appropriate window compression. We denote
this matrix on the joint read list by
$C_Z$. Its entries and the normalized
derivatives needed below have bounds
polynomial in $1+b$ on these lists by
Components §2. For the conditional
covariance the term of $G_1$ independent
of $Z$ cancels exactly. Denote an incoming
scalar occurrence including its interior
profiles by $E$. With the covariance
viewed as mapping a covector to a vector,
Gaussian integration by parts gives
$$
  \operatorname{Cov}_{Z}(G_1(a,B),E)
       =g\,(\partial_aG_1) C_Z\,\mathbb E_Z\,\partial_Z E .          \tag{6}
$$
Use the real physical coupling here. A
$Z$ derivative acting on a fine argument
costs $C_L(1+b)^C g/t$ in the normalized
directions on the relevant list. Indeed
the affine displacement has derivative
$g$ and is composed with the bounded
chart maps, while the input norm tests
directions in units $t$. A derivative of
a smooth interior cutoff can instead be
bounded by its tail from Components §2.
One may apply (6) first with the smooth
interior extensions. The extension and
all boundary derivatives used for this
calculation occur on the same discarded
Gaussian tail. The hard tests at output
are held fixed, and the exceptional packing
is never differentiated.

After any of the five normalized output
derivatives there are at most six derivatives
on $E$. The derivatives hitting the marginal
density are controlled by Components §2.
Higher sensitivities of the actual input
use the chain rule of Inherited §2. Each
output direction through the mean in units
of the input costs at most $C_L(1+b)^C$
since $t_j/t$ is bounded. Slot moments,
overlap choices, and the number of coordinates
on a union of the stated size give only
powers of $1+b$. Therefore the sum of the
costs of (6), with support weights and
with the mark still undivided, is at most
$$
    C_{L,h}(1+b)^C\,g\,\frac{g}{t}\,g^2 S_y
        = C_{L,h}(1+b)^C g^3
        = o(g^2t_N).                                               \tag{7}
$$
The last equality uses $(1+b)^C/S_y\to0$.
The constants do not include the diameter
of the torus. The scalar sum is first an
overlap sum against the marked root.
For an input anchor different from that
root and $n\le(1+b)^2$, its distance to
the marked list is bounded by a polynomial
in $1+b$.

The covariance of the two conditional means
in the tag law has the extra small factor
from the order-one conditional coefficient
in §3. To see it directly, replace the
conditional mean of $G_1$ by its stationary
linear term. The discrepancy is bounded
by $p(g^2+e^{-c_L b})$ from the quadratic
mean correction and the cut comparison,
before division. Its product with the
scalar norm, even with the overlap cost,
is bounded by $pg^4$. The stationary
linear term is tag independent. This
proves (7) with all tag contributions.
In particular the scalar estimate does
not require replacing the incoming scalar
by zero.

## 5. The other terms with an explicit coupling

For $Q$ use all three flat ends and the
one-slot term of Rectangular (7). The
latter has zero coefficient at identity
by color. The flat three-open term is
the inherited term of Jets §4. Its
linear response and the linear response
of the paired term have connected
coefficient norms at most
$C_{L,h}/\beta_N$ by the fixed-length
bounds of that section and differentiation
of the ends and contraction. There is
no extra small-degree term from a first
unmarked vertex. At flat mark order the
coefficient is independent of integration
variables and cancels in the cumulant.
In particular it must be pulled out on
the common transports with its derivative
restored in the linear response. The
first variation of the chosen output
representative of the inherited term has
this same bound. Their difference at a
coarse field thus costs $C_{L,h}g^2 t_j$
by the first-derivative estimate of §3.
Further terms have cost at most $pg^4$.

For the wave variation the only leading
term is the wave derivative of the end
against the one-link term of $G$. Use
Loop §3 and (3), so its cost is at most
$C_{L,h}g^2t_j$. For the incoming
$\widehat W_{j+1}$ use Loop (1) with
the marked single open slot in place of
the mass pair. A product without a
pairing to the mark cancels, and all
remaining terms have the crossing kernel
of that formula. A derivative on this
kernel at the order in question would
multiply the zero one-slot value. Thus
the only field argument is in the mark.
Its mean through first order gives
the linear field term just estimated.
The absolute connected sum uses Loop
(4). The finite wave restoration copies
of Match §1 have equal stencils and
opposite signs on the common rectangle.
Their profile and mask differences use
the estimates in §2. This gives the
same $C_{L,h}g^2 t_j$ bound for this
last insertion.

At startup the coefficient with one
slot in (9a), the paired raw correction
and the cubic with its first link
argument all have precisely the same
bound. In fact each zeroth-order
one-slot value is an invariant color
covector, hence zero. The link derivative
of the unweighted coefficient uses the
exponential sum at the varied link,
including both orders of the two ends,
as in Breaking, Lemma 1. The force from
the linear collar multiple has one
link and coefficient
$2\kappa/(\beta_N-2\kappa)$. Its derivative
has the same bound. These assertions
use the original startup on the first
integration, including the corrections
to the flat projections. They do not
estimate a differentiated logarithm
at a zero of the weight.

This finishes the local comparison.
Subtract the representative for (5) with
its matched three Taylor orders. Its
remainder is at most $pg^4$ by the same
Taylor estimate as in §2. The flat
three-slot terms are exactly the other
representative to the order retained.
All the remaining costs are bounded by
$C_{L,h}g^2 t_N$ before restoring the
divisor. Reinsert $1/(ht_N)$ and the
input size in Jets (1). This proves (2)
as an estimate in the actual increment
norm.

## 6. Accumulating errors in the actual transport

Use the actual columns $\mathcal D_j$ and
matrices $\mathcal M_j$ of Supercurrent (8)
on this unmarked history. The subtraction
of the comparisons above is additive.
On the good rectangle it is the difference
of the two functions, and on a mask change
it has the two compensating entries of
Linear §2. The sums at every link argument
are unchanged. Choose the indicated common
rectangle and its signed images before
forming any of the six rows. Use those same
operations in the equation identities and
extend the one-mark step linearly to the
labels just constructed. The coefficient
of an independent marked variable is
linear at the fixed unmarked fit. Thus the
new comparisons need not be declared to
be columns. For example a sum of a multiple
of $\mathcal D_j$ and a separate error may
be transferred by the two respective
placements and the two signed compensations,
then added. This is the one-mark version
of the reentry in Match §3. It keeps exact
the original Ward identity, including a
linear combination written in two different
ways. Use the same expansion of the fields
$S,T$ when converting a divergence in the
last step of Supercurrent §5.

Take $M=\lfloor C_0\log x_N\rfloor<N$.
Decompose the row after the first step by
subtracting $H_{N-1}$ in (2), reading the
difference, and subtracting its column.
Denote the reading by $z_{N-1}$ and the
unread difference by $G'_{N-1}$. Proceed
inductively. The part of the row outside
the transported columns at $j+1$ is
$H_{j+1}+G'_{j+1}$. At $j$ apply (2) to
the first term and Supercurrent (6) to
the second. The norm of a reading and the
norm of subtracting its column are bounded
independently of $L$ in the contraction of
Supercurrent (13). We have, with
$G'_N=0$ in this recursion,
$$
   |z_j|+\|G'_j\|
       \le C L^{-3/2}\|G'_{j+1}\|
          +C_{L,h}\beta_N^{-1} L^{-(N-j-1)}
                   \qquad (1\le N-j\le M).                        \tag{8}
$$
The first step of (8) uses the whole
unsubtracted raw input. The sum of its
bare reading propagated by $\mathcal M_{N-1}$
and the regenerated reading in Supercurrent
(13) is exactly the reading used here.
This convention counts the small bare
reading only once.

Multiplication by $L^{N-j}$ makes the
homogeneous coefficient $C/\sqrt L<1/2$.
In particular
$$
     |z_j|+\|G'_j\|\le C_{L,h}\beta_N^{-1}L^{-(N-j)} .
$$
At $N-M$ the full unread part including
$H_{N-M}$ has norm at most $C_{L,h}L^{-M}$.
Below that level use Supercurrent (13)
without the comparison, with the
five-derivative version from §1. Thus
$|z_j|$ at $j<N-M$ is bounded by
$C_{L,h} L^{-M}(C L^{-3/2})^{N-M-j}$.
The ordered lift from $j$ back to the
top is
$(\mathcal M_j\cdots\mathcal M_{N-1})^{-1}$.
Its norm is at most $(2\sqrt L)^{N-j}$.
Consequently
$$
 \begin{aligned}
 |w^i| &\le
  C_{L,h}\beta_N^{-1}
      \sum_{\substack{1\le l\le M\\\mathrm{upper\ steps}}}
                     (2/\sqrt L)^l\\
 &\quad + C_{L,h}(2/\sqrt L)^M
      \sum_{\substack{l\ge1\\\mathrm{lower\ steps}}}(2C/L)^l .
 \end{aligned}                                                     \tag{9}
$$
Choose $2C/L<1$, $2/\sqrt L<1$ and
$C_0\log(\sqrt L/2)>2$. The second
line is at most $C_{L,h}x_N^{-2}$.
This proves (1). The same argument gives
an upper bound tending to zero for the
tail of $\beta_N w^i$ after any number
of upper steps tending to infinity.

For use with a separated test one also
has the ordinary, stronger contraction
for the full unread part from the first
step, without keeping the small coefficient
in (8). Indeed the raw rows have bounded
norm and the linear subtraction in
Supercurrent (13) gives this bound
directly when that representation is
used. Alternatively (8) already supplies
$C_{L,h}L^{-M}$ at $N-M$, and the below-
interval recurrence then gives
$C_{L,h}L^{-(N-j)}$ for every $j$,
also inside the upper interval by (1)
of Jets. In Supercurrent (15) each
further inverse costs $2\sqrt L$, so
the latter bound holds also for the
difference between the entire row
and the bare column $\mathcal D_N[w^i]$
propagated to $j$. This last version is
sufficient for separated expectations.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
