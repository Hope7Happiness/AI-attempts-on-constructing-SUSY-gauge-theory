# Three-dimensional transport of the Wilson electric curvature

[Issue #270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana C14 and C18
at B08, D01 and E07. Li Botao, operator. OpenAI Codex GPT-6 /root,
19 December 2026 UTC. Prior repository inputs at
**8ee87dd7b868d244ba638e31a1dd2d58d59bf86b**.

## 1. An augmented pure gauge expectation

Use the original pure Wilson probability of
[energy boxes §1](wilson_energy_boxes_dec15.md), periodic $SU(2)$
links, $\beta=4/g^2$, $V=N^4$, $\ell=1+\log\beta$, with
$\beta/\log N$ in a compact positive interval. Fix an ordered
pair of signed axes and call the first time, the second $i$.
At an oriented time gap write $X_e$ for a spatial link in the
starting slice and $Y_e$ for its successor carried to that slice
along both time edges. For any directed spatial bond set
$$
 F_e=\operatorname{Im}(Y_e X_e^*).
$$
The star is quaternion conjugation. The loop starts with time.
Reverse a spatial bond by conjugating $X_e,Y_e$. Identify
imaginary quaternions with the adjoint three-space.

Choose a set of target $i$-bonds at each gap. On the other spatial
bonds at that gap draw independent real four-dimensional normal
variables $z_e$ of means $(X_e+Y_e)/2$ and covariance $1/(4\beta)$
times identity, conditionally on the links. Use
$\zeta_e=z_e/|z_e|$ almost surely, reversing by conjugation.
The same draw is used throughout a gap. Site rotations at the
two ends act on $z_e$ by left and inverse right multiplication,
preserving the conditional prescription. This defines the
augmentation before fixing any gauge.

In one gap let $I$ be a nonempty set of targets. At an anchor
take the sum
$$
 S_I=\sum_{\substack{e\in I\\\mathrm{targets}}}
                  \operatorname{Ad}(P_e) F_e ,
 \qquad X_I=\beta |S_I|^2/|I| ,
$$
where $P_e$ is any path product of complementary $\zeta$ from
the anchor to the start of $e$. Thus $|S_I|$ is gauge invariant.
The paths may meet, coincide or backtrack. They and the anchor
may be randomly chosen independently of all fields. The products
can also use measurable covariant choices based on the complementary
features alone, with support restricted as below.

Suppose $2D\mid N$, $D$ at most a fixed power of $\beta$.
For $j$ sets in any gaps, with disjoint target faces and all paths
and targets of each set in a box of at most $D/8$ bonds per axis,
$$
 \boxed{\displaystyle
 \log\mathbb E\exp\!\left(c
      \sum_{\substack{I\\\mathrm{sets}}} X_I\right)\le Cj .}          \tag{1}
$$
For one orientation and gap all targets are disjoint from **all**
paths in the list at that gap. A bounded number of such classes
with their own target sets, orientations and draws are allowed
by Hölder. Only their marginal joint laws within classes matter.
In particular the same conclusion holds with $X_I$ replaced by
its conditional mean given the links. The expectation in (1)
contains no fermion weight.

### One unitary for the entire gap

Put all but one time gap in temporal gauge as in
[joint strips (1)–(3)](../joint65_20261211/joint_strip_law_dec12.md).
For this calculation take only marks missing the omitted gap.
The Gram map $L$ there uses
$\phi_X(z)=(2\beta/\pi)\exp(-\beta|z-X|^2)$ on each bond.
Dividing $\phi_X\phi_Y$ by its integral gives precisely the
conditional normal above. For a real three-vector $t_e$ of norm
at most $\beta/2$ depending on all complementary features, on
the target feature use left rotation by
$$
 R_e=\sqrt{1-|t_e|^2/\beta^2}-t_e/\beta .
$$
Here $t_e$ in the quaternion expression is imaginary. Pull back by
$R_e^{-1}$, leaving complementary coordinates fixed. This gives
a single unitary $W$ by conditional preservation of Lebesgue
measure on the product of target coordinates. No derivative of
$t_e$ occurs. On integrating those coordinates the kernel ratio
inside the remaining normal expectation is the product over
targets of
$$
 \exp\{\beta(X_e\cdot R_eY_e-X_e\cdot Y_e)\}
 \ \ge\ \exp\{t_e\cdot F_e-|t_e|^2/\beta\}
$$
by [line sign (3)](wilson_line_sign_dec19.md). For a larger test
use identity there and the bound
$t_e\cdot F_e\le 2|t_e|^2/\beta$.

Take $t_e=\sqrt{2c\beta/|I|}\operatorname{Ad}(P_e)^{-1}v_I$
for $e\in I$, zero elsewhere, with fixed vectors $v_I$.
The sum of squared tests is exactly
$2c\beta\sum_{I\ \mathrm{sets}}|v_I|^2$. Thus we can remove
the entire error bound from the normal integrals. For each
gap $\|L^* W L\|_N\le\|L\|_{2N}^2$ in Schatten norms.
Use cyclic Hölder, the last Gauss projection and the
unprojected trace comparison of joint strips §2. The log
expectation of the exponential of the sum of $t_e\cdot F_e$
is at most
$$
 C N^3\ell+4c\sum_{\substack{I\\\mathrm{sets}}}|v_I|^2.
$$
Integrating independent standard normal $v_I$ gives (1) with
the extra $C N^3\ell$ on this open list for $8c<1$.

### Removing the surface

Choose the two translations $0,\lfloor D/2\rfloor$ per axis
of the $D$-bond grid. Assign each set and its paths strictly
inside one cell for one of the sixteen translations and split
the translations by Hölder. Within one grid first integrate
the auxiliary normals conditionally on the links. Different
cells use disjoint feature coordinates, so their scalar factors
multiply. Keep the complete joint integral within each cell.
The four slab inequalities of [line sign §1](wilson_line_sign_dec19.md)
bound each cell's contribution by its alternating reflected
repetition to power $D^4/V$. Lift these scalar factors back to
independent conditional draws per copy. In reversed time use
the reflected starting frame and the corresponding signed time
axis. Reflected spatial bonds use conjugate features when reversed.
Split the at most sixteen reflected orientations by Hölder. For
each such list, targets still avoid the paths, an omitted gap
at a wall misses every mark, and the preceding transfer bound
applies. For a cell with $j_0\ge1$ sets the rooted log cost is
at most $C D^4\ell/N+Cj_0$. Empty cells have cost zero.
This proves (1). For arbitrary independent choices of paths
first freeze all choices. Conditional Jensen also gives the
following useful consequence. Write $\mathbb E_0$ for expectation
over paths, anchors and features given the links. For $T$ large,
$$
 \log\mathbb E_{\rm g}\exp\!\left(c'
  \sum_{\substack{I\\\mathrm{sets}}}
      \mathbb E_0[X_I\mathbf1_{\{X_I>T\}}]\right)
       \le Cj e^{-c'T}.                                             \tag{2}
$$
Indeed before taking the conditional means expand the product
of one plus the excess over one on the selected events. Apply
(1) to each selected subset at $2c'\le c$ and sum the binomial.

## 2. Smoothing on a fixed spatial scale

Let $L_a$ be a dyadic integer between $16\sqrt\beta$ and
$32\sqrt\beta$. A closed cell $B$ has between $L_a$ and
$2L_a$ bonds in each of the four axes. Its half-open sites
omit the far end in each axis. Each such site starts one
time-$i$ face in $B$. Use its $F_e$ in the starting frame.
Write $K_B$ for half the sum of squared adjoint differences
on internal edges of the closed cell, with flat spin phases,
acting on twelve-component columns $v$. Use any fixed
Hermitian real-linear function $B(F)$ of $F$ with fixed spin
matrices and color factor cross product by $F$, as in
[line sign §2](wilson_line_sign_dec19.md). The cell argument
on $B$ distinguishes it from the matrix argument on $B(F)$.

Fix an integer $L\ge2$ independent of $\beta$. In each starting
slice take spatial boxes of lengths between $s$ and $2s$ sites,
$s=L\,2^k$ with $k$ least such that $s\ge\beta^{3/8}$.
Use consecutive intervals of $s$ sites with any remainder added
to the last. Split each side in halves differing by at most
one until depth $k$. Thus at a level of scale $d$ each side
has between $d$ and $2d$ sites, $d=L,2L,\ldots,s$.

At any level group targets by the parity of their starting
coordinate on one fixed spatial axis $j\ne i$ in this cell.
Operate on the two parities separately, with their own
complementary draws. For one parity any two sites of a box can
be joined within it by first taking coordinate runs, replacing
each forbidden $i$-step by a detour to an adjacent $j$-layer,
the same signed $i$-step there and a step back. Use the next
layer when possible, the previous otherwise. Complementary
links used by the detours lie in the same gap, including both
slice representatives. The target starting on the last $i$-site
can extend one bond beyond the box, inside $B$.

Choose independently a uniform anchor $y_I$ on all sites of
each node $I$, including the smallest ones. For the smallest
nodes take $S_I$ as in §1 by the indicated paths from $y_I$
to all target starts of that parity in $I$. At the next node
transport each child sum to its new anchor by the same path
rule in the parent and add. Continue to the top. All words
use only complementary features. Here and below $I$ indexes
the box, and $X_I$ uses the **number of targets** of this
parity in it, between $d^3/3$ and $8d^3$. Write
$$
 \mathcal S_B(v)=
 \sum_{\substack{I\\\mathrm{smallest\ boxes,\ slices,\ parities}}}
       \mathbb E_0\langle v(y_I),B(S_I)v(y_I)\rangle .
$$
The expected pairing is a function of the original links.
At linear order about identity without the Gaussian noise
each target is distributed uniformly over its own smallest box.
The finite-$\beta$ interpretation is made precise below.

For every $\epsilon>0$ and every sufficiently large fixed $L$,
there is a nonnegative site multiplier $W_B$ on $B$ such that
on **every** field
$$
 \boxed{\displaystyle
 |\mathcal S_B(v)|\le \epsilon\langle v,K_B v\rangle+
        \frac{\epsilon}{\beta}\|v\|_B^2+
        \langle v,W_B v\rangle,\qquad 0\le W_B\le C .}             \tag{3}
$$
Here the norm counts all sites of the closed cell. For a list of
$j$ such cells of bounded site multiplicity, with any fixed
coordinate reflections, on regular tori $2L_a\mid N$,
$$
 \boxed{\displaystyle
 \log\mathbb E_{\rm g}
    \exp\!\left(\frac{c\beta}{\ell^3}
       \sum_{\substack{B\\\mathrm{listed\ cells}}}
       \sum_{\substack{x\in B\\\mathrm{sites}}} W_B(x)^2\right)
 \le C_p j\beta^{-p}\qquad(p>0).}                                    \tag{4}
$$
The construction is local to the closed cell, independent of
the spin seams. Constants can depend on fixed data and the
multiplicity bound. All fields in (3) include fields with a
plaquette equal to the central element $-1$.

### Cost of one change of anchor

Take a child $I$ at scale $d$, parent $J$, and use the parent
path to compare $v(y_I)$ with $v(y_J)$. Let $\Delta$ denote
the column difference in one frame using feature transport
and the original flat phases. Conditional on all feature
coordinates and the links, averaging just these two anchors gives
$$
 \mathbb E_{\rm anchors}|\Delta|^2
 \le \frac C d \sum_{\substack{xy\subset J\\
                \mathrm{complementary\ spatial\ edges}}}
                |v(x)-T^\zeta_{xy} v(y)|^2 .                         \tag{5}
$$
Here $T^\zeta$ uses adjoint feature transport and the phase.
In a coordinate run the two transverse coordinates are fixed
by coordinates of the endpoints, each with point probability
at most $1/d$. The coordinates are independent even when both
belong to the same rectangular endpoint set. Every original
edge is therefore used with probability at most $1/d^2$.
A detoured edge has boundedly many original preimages since
each is within one step of it. The path length is at most $Cd$.
Telescoping unitaries and Cauchy–Schwarz prove (5).
Since $|\zeta_e-X_e|\le2|z_e-X_e|$, conditional feature
averaging on the right costs at most
$$
 C |v(x)-T_{xy}v(y)|^2+
       C(\beta^{-1}+E_f)|v(y)|^2                                    \tag{6}
$$
per edge, where $T$ is the actual transport, and
$E_f=|X_e-Y_e|^2/2$ for the corresponding time face. In fact
$\mathbb E_0|z_e-X_e|^2=1/\beta+E_f/2$, and adjoint chord
is at most twice fundamental chord. The edge orientation
in (6) can be fixed before drawing the path.

Put $T_0=\ell^4$. For $X_I\le T_0$ the absolute difference
of the two pairings of this child sum is bounded by
$$
 \kappa d^{1/2}|\Delta|^2+
 C_\kappa d^{-1/2}|S_I|^2
             (|v(y_I)|^2+|v(y_J)|^2).                               \tag{7}
$$
This follows by subtracting the two quadratic forms in the
same frame and applying Young's inequality. In the first term
drop the indicator. Summed over children at one level, (5)–(6)
give $C\kappa d^{-1/2}$ times the ordinary energy, the mass
$\beta^{-1}\|v\|_B^2$ and the face-weighted site sum in (6).
No independence of $S_I$ from either anchor has been used.

For the second term its site density after expectation is
$C_\kappa d^{-1/2}/\beta$ times
$$
 a_I(x)=n_I\mathbb E_0\!\left[
 X_I\mathbf1_{\{X_I\le T_0\}}
       (\mathbf1_{\{y_I=x\}}+\mathbf1_{\{y_J=x\}})\right],
 \qquad n_I=\#\{\text{targets in }I\}.
$$
Hence $a_I\le C T_0$ by the two marginal uniform laws, and
$\sum_{x\in J\ \mathrm{sites}}a_I(x)\le 2n_I\mathbb E_0 X_I$.
For $X_I>T_0$ keep both pairings directly, with site weight
$$
 w_I(x)=C\mathbb E_0\!\left[
 |S_I|\mathbf1_{\{X_I>T_0\}}
       (\mathbf1_{\{y_I=x\}}+\mathbf1_{\{y_J=x\}})\right].
$$
Cauchy–Schwarz at each fixed $x$ with the anchor indicator
gives
$$
 \sum_{\substack{x\in J\\\mathrm{sites}}} w_I(x)^2
       \le \frac C\beta\mathbb E_0[X_I\mathbf1_{\{X_I>T_0\}}].         \tag{8}
$$
Indeed each marginal point probability is at most $d^{-3}$.
The same proof applies at a root using just its own anchor.
There the regular part costs at most
$C\sqrt{T_0/(\beta s^3)}=o(1/\beta)$ per site.

After telescoping, use (2) with $D=L_a$ on one level at a
time. The paths for a node stay inside it. Within one cell
and parity all targets avoid all paths, and target faces at
a fixed level are disjoint. Color cells with intersecting closed
supports separately. Bounded site multiplicity and their
comparable side lengths bound the degree of this intersection
graph by counting all sites in a fixed enlargement. Split
reflections and parities as well. Thus (8) summed over the
$O(\ell)$ levels gives (4) for the sum of the $w_I$,
by bounded overlap per level, Cauchy–Schwarz over levels
and Hölder over levels. The number of tests per cell is
at most $C L_a^4\ell$. This proves the tail bound even for
trees with very many intersecting transport paths.

### Regular densities and their excess

Use consecutive tiles of between $r$ and $2r$ sites in each
axis of the half-open cell, $r=\lceil\ell^{18}\rceil$. For a
nonnegative density $a$ on one tile $R$ with $m_R$ sites and
average at most $A$, write $|v|$ as its scalar average plus
the deviation. This gives
$$
 \sum_{\substack{x\in R\\\mathrm{sites}}}a(x)|v(x)|^2
 \le 2A\|v\|_R^2+C r^2\|a\|_\infty\langle v,K_Rv\rangle .            \tag{9}
$$
Indeed scalar differences are dominated by covariant ones.
The first nonconstant eigenvalue in the cosine calculation of
[plane form (8)](wilson_plane_form_dec19.md) is at least
$1/(2r^2)$.

At $d>\ell^{12}$ the sum of the regular densities in (7)
already costs at most $C_\kappa\ell^{-2}/\beta$ pointwise,
by the dyadic sum. At smaller $d$ there are at most
$C r^4/d^3$ nodes with parent meeting $R$. Mark the tile at
that level if
$$
 \sum_{\substack{I:J\cap R\ne\varnothing\\
                  \mathrm{children\ at\ scale}\ d}}
              \mathbb E_0 X_I > A_0 r^4/d^3                         \tag{10}
$$
for a sufficiently large fixed $A_0$. On other tiles (9)
applies to the sum of $a_I$ with $A=C A_0$ and supremum
$C T_0$. For the face weights of (6) separate $\beta E_f>T_0$,
charging $C E_f$ at the indicated site. This cost satisfies
(4) by $E_f^2\le2E_f$, [energy boxes (6)](wilson_energy_boxes_dec15.md)
and the same subset argument as (2). For the remaining
weights mark the tile if the sum of $\beta E_f$ over all
edges charged there exceeds $A_0 r^4$. On unmarked tiles
use (9) as above.

For a specified list of $l$ distinct tiles at a single level,
the probability of their simultaneous marks is bounded by
$\exp(-c l r^4/d^3)$, with $d=1$ for the face test.
For (10) each node occurs at most a bounded number of times,
since $d\le\ell^{12}$, and the union contains at most
$C l r^4/d^3$ nodes. Use (1) and Jensen on this union and
Markov with $A_0$ large. The same argument uses energy boxes
(6) for faces. Cell coloring works as above. On each marked
tile use the density $C_\kappa T_0/\beta$ directly. Its
squared sum times $\beta$ is at most
$C_\kappa r^4 T_0^2/\beta=o(1)$. Expanding the exponential
over selected marked tiles and using the joint probability
gives (4), since $r^4/d^3\ge\ell^{36}$ and there are at most
$C L_a^4$ tiles per cell at a fixed level. For their sum use
the two factors $O(\ell)$ as after (8).

Now (9) costs $O_\kappa(r^2 T_0/\beta)=o(1)$ in kinetic
energy. In units of $K_B+\beta^{-1}1$ the other regular
costs are at most
$C(\kappa+C_\kappa)(1+A_0)L^{-1/2}+o(1)$ by dyadic summation.
Take $\kappa=1$ and then $L$ large. Each (8) weight is bounded
by a constant since $|S_I|\le n_I$ and the marginal anchor
probabilities are at most $d^{-3}$. To keep the **sum** bounded,
use the following truncation.
If the sum of the raw weights over all exceptional contributions
exceeds one at $x$, their total contribution there can be
replaced by a fixed constant *after the following localization*.

Let $A$ be the set of those sites. Split $v$ into its restrictions
to $A$ and the complement, extended by zero. The original
$\mathcal S_B$ is onsite and bounded at every site by a
constant, by $|S_I|\le n_I$ at the smallest level and the uniform
anchor. Use this bound on $A$ and the proved raw estimate on
the complement. Its kinetic cost on edges leaving $A$ is bounded
by twice the original cost plus $C\sum_{x\in A\ \mathrm{sites}}|v(x)|^2$
by the triangle inequality and bounded vertex degree. Begin with
half the requested kinetic tolerance. The resulting bounded
$W_B$ is at most a fixed multiple of the raw weight. This
proves (3)–(4).

## 3. Finite paths and stability

For fixed $L$ there is a useful replacement of $\mathcal S_B$.
In its smallest boxes replace the conditional feature transport
by the product of the **normalized midpoints**
$(X_e+Y_e)/|X_e+Y_e|$ in the same order on each path.
Use $X_e$ when the midpoint vanishes. Call the resulting
onsite pairing $\mathcal S'_B$. It also obeys (3)–(4).
For $|X_e-Y_e|\le1$ on the path, the expected adjoint product
differs in norm from this deterministic product by $C_L/\beta$.
Indeed regard the product as a smooth function of the distinct
feature variables inside a fixed radius about their means,
which have norm at least $\sqrt3/2$. Taylor expansion through
first order, mean zero, the second moment $1/\beta$ and the
normal tail outside the radius give the bound, also with
repeated bonds. Multiplication by $|F_e|$ of the target gives
$o(1/\beta)$ if its chord is below $\beta^{-1/4}$. In every
other case charge all sites of the affected smallest box. There must then be a face in the closed cell
with $\beta E_f\ge\sqrt\beta/2$. To obtain (4), **charge
only $C_L/\beta$** if all complementary chords on this path
are at most one, and a constant only when one exceeds one.
In the former case $\beta(C_L/\beta)^2\le C_L\beta E_f$
on the indicated event, and in the latter
$\beta C_L^2\le 2C_L^2\beta E_f$. Each face is used a
bounded number of times for fixed $L$. The same truncated
energy estimate as in §2 proves (4). This replacement keeps
the term of second order from the midpoint itself.

The squared budgets in (4) may be majorized uniformly when
each link is allowed chord perturbations at most $\beta^{-100}$.
Here are explicit choices. Use the upper bounds in (8) and
the marked tile costs, before summing over levels. For the
right side of (8) take twice the conditional expectation of
$(X_I-T_0/2)_+$, where the subscript denotes the positive part.
The subset estimate (2) applies with threshold $T_0/2$.
For all expectations of $X_I$ and these positive parts,
a link perturbation of size $\tau$ changes a target face
by at most $4\tau$. With features frozen, the change of
$X_I$ is at most $C\beta n_I\tau$. For each conditional
normal the change in total variation is at most
$C\sqrt\beta\,\tau$ by integrating the absolute derivative
of its translated density. There are at most $C L_a^4$
such coordinates and $X_I\le\beta n_I$. Thus all these
expectations change by at most $C\beta^6\tau$. This argument
uses the actual frame at each gap, with the same deterministic
paths, and requires no derivative of a normalized feature
at zero. The number of terms including all levels per cell
is below $\beta^4$ eventually. Use half the deterministic
thresholds for tile and high-face tests in the majorant,
taking $A_0$ initially twice as large. For the high-face
weights use $2E_f$ there. Enlarge the raw squared budget
by $\beta^{-50}$ per cell for the additive errors.
In (4) with this last enlargement the right side is
$C j\beta^{-49}$, sufficient for any integer rank test.
The unperturbed estimate (4) holds for all $p$.

Run `python3 -I -B n1/research/november_majorana_transfer_20261201/check_wilson_spatial_features_dec19.py` for the [finite checks](check_wilson_spatial_features_dec19.py) of the rotation,
frame change, detours, anchor congestion and powers.
These do not test the analytic transfer or uniformity.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
