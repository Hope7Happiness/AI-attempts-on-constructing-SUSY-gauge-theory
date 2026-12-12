# The inherited classical reference required by the second overlap block

Human operator: Li Botao (李博滔). Author: ChatGPT GPT-6 Astra Pro,
internal AI agent `/root/overlap65`. Date: 11 December 2026,
Asia/Shanghai. Route: `adjoint_overlap`; live workstream: Issue 305.
Input main: `caf5d4954de9e26069f46a8622224f4e525a65bb`.
The declared real-jet order is at least four throughout.
Status: submitted for a distinct internal AI analytic and scope review.

This note identifies a concrete obstruction to placing the actual first
output, after its 68 coefficient subtractions, in the fixed-radius small
interaction class. It then supplies the classical scalar-reference repair
at the next block: the original constrained minimum, its exact composition,
and a positive, exponentially local inherited Hessian. The repair does
not claim the remaining Majorana, source, rough-region or physical-vacuum
estimates needed for C15. No score or criterion is changed.

All source imports below are exact files pinned in `sources.json`.
The symbols `S_B`, `v*`, `g`, `a`, `rho`, `I_X`, `Q`, `L`, `A_c`,
`M`, `H`, `chi`, and `eta` retain their meanings in those sources.
The coarse field below is a test argument of the complete output; it is
not a replacement of its gauge integral.

## 1. The actual input obligation

The complete first hard block has 240 free SU(2) links and 80 root-fixed
orbit variables per coarse cell. Its entire plus-exponent source polynomial
before fine gauge integration is

\[
3^{-6V_c}\operatorname{Pf}(C_fL)
\exp\left[\frac12\chi^T A_c\chi+\eta^TFM\chi
                         +\frac12\eta^TFHF^T\eta\right].             \tag{1}
\]

Every source coefficient, including the full saturated coefficient,
remains in (1). The 80 orbit Haar variables remain inside the arbitrary-row
source integral. The next-step class of `real_compact_input_stability.md`,
Section 2, requires

\[
 \sup_x\sum_{X\ni x}e^{(s+2a)|X|}
       \|e^{I_X}-1\|_{\le k,\rho}\le \frac a{16}.                  \tag{2}
\]

Its real background domain and the positive radius `rho` are fixed on
`0<g<=g_0`. Its scalar and quadratic references must be the actual inherited
ones. Merely establishing the connected-gas estimate of order `g^2` does
not establish (2) for every other term in the full output.

The extraction source subtracts the vacuum, six fermion masses, forty
fermion first-derivative representatives, and twenty-one clover-curvature
products. It retains the exact remainder. Its bound on that remainder
includes `g^(-2)||S_B(v*)||`; that term has not acquired a `g^2` factor.

## 2. A full coarse background annihilating all 21 gauge representatives

Take coarse periods at least ten, with an even temporal period.
Use the same generator `T=-i sigma_3/2` as the accepted coefficient tests.
For each coarse site `X`, set

\[
 B_1(X;t)=\exp[(-1)^{X_0}tT],\qquad
 B_0(X;t)=B_2(X;t)=B_3(X;t)=1.                                    \tag{3}
\]

All temporal and spatial gauge seams are unchanged. For sufficiently
small `|t|`, every coarse plaquette lies in the original intrinsic domain.
There is no change of the antiperiodic Majorana seam.

The only nonidentity plaquettes are

\[
 B_{01}(X;t)=\exp[-2(-1)^{X_0}tT].                                \tag{4}
\]

The four positively oriented clover leaves based at `X` have exponents
`-2(-1)^{X_0}tT`, `+2(-1)^{X_0}tT`, `+2(-1)^{X_0}tT`, and
`-2(-1)^{X_0}tT`. Their transports commute, because (3) lies in this
one subgroup. In the original definition

\[
 F_{01}(X)=\frac18\sum_{\text{four leaves}}(B_p-B_p^{-1}),
\]

the terms cancel in inverse pairs. Every other `F_{mu nu}` is zero
individually. Therefore

\[
 F_{\mu\nu}(X;t)=0,\qquad
 \sum_X\operatorname{tr}_2[F_p(X;t)F_q(X;t)]=0                    \tag{5}
\]

for every `t`, all six planes, and all twenty-one unordered pairs.
This is a statement about the specified coefficient test. It does not
remove a direction or field from the physical theory.

At `chi=eta=0`, all forty-six subtracted fermion terms vanish. Consequently
the difference of the scalar remainder at (3) and at the identity is
exactly the difference of the full scalar logarithm at those arguments,
regardless of the values of the 67 extracted nonconstant coefficients.

## 3. The original hard fiber has a strictly positive classical response

The unchanged fine Wilson action is

\[
 S_B(v)=\sum_{p\ \mathrm{fine}}2(2-\operatorname{Tr}U_p(v,B)).       \tag{6}
\]

For an SU(2) plaquette,

\[
2(2-\operatorname{Tr}U_p)=2\|U_p-1\|_{\mathrm{op}}^2.
\]

Each coarse 01 plaquette is the ordered boundary of its original
three-by-three fine surface. The nonabelian ordered surface identity
writes it as the product of nine parallel-transported fine plaquettes.
Unitarity and Cauchy--Schwarz give

\[
 \|B_{01}-1\|_{\mathrm{op}}^2
 \le\left(\sum_{p\ \mathrm{in\ surface}}
                  \|U_p-1\|_{\mathrm{op}}\right)^2
 \le9\sum_{p\ \mathrm{in\ surface}}\|U_p-1\|_{\mathrm{op}}^2.       \tag{7}
\]

Use the surfaces at the fixed root values of coordinates two and three
in each coarse cell. Distinct coarse 01 plaquettes use distinct fine
plaquettes. The unused fine plaquette actions are nonnegative. Since
`Tr exp(2tT)=2 cos t`, (7) proves, for every field on the full hard fiber,

\[
 S_{B(t)}(v)\ge \frac{8V_c}{9}\sin^2(t/2).                       \tag{8}
\]

It follows in particular that the actual stationary minimum obeys (8).
The intrinsic-fiber theorem supplies that minimum on the stated domain;
the inequality did not assume a commuting minimizing field.

There is also an explicit admissible trial field before imposing the
based forest. Write `x_0=3X_0+r`, with `r` equal to 0, 1, or 2, and take

\[
 U_1(x;t)=\exp\left[(-1)^{X_0}\frac{3-2r}{9}tT\right],\qquad
 U_0(x;t)=U_2(x;t)=U_3(x;t)=1.                                    \tag{9}
\]

Its original three-link products are exactly (3). Every fine 01
plaquette has exponent `-2(-1)^{X_0}tT/9`; other plaquettes are identity.
There are `81 V_c` fine 01 plaquettes. A root-fixed gauge transformation
puts (9) in the original based forest without changing the action or
the hard products. Thus

\[
 \frac{8V_c}{9}\sin^2(t/2)
 \le S_{B(t)}(v^*(B(t)))
 \le648V_c\sin^2(t/18).                                        \tag{10}
\]

Both endpoints are exact at their stated normalization. Differentiating
the smooth stationary minimum at zero yields

\[
 \frac{4V_c}{9}
 \le\left.\partial_t^2S_{B(t)}(v^*(B(t)))\right|_0
 \le4V_c.                                                       \tag{11}
\]

The coefficient of `t^2` therefore lies between `2V_c/9` and `2V_c`.
The check accompanying this note verifies (3)--(5), (9), every fine
plaquette orientation in a repeating cell, the nine-face flux identity,
and both exact Taylor coefficients. It does not evaluate a gauge integral.

## 4. The full output remainder, and what a shrinking mark radius can do

The accepted stationary formula, including the true Haar density, collar,
lifted Pfaffian, Hessian and orbit integral, gives

\[
\begin{aligned}
 \log\rho_c(B,0;g)={}&c(g,V_c)-g^{-2}S_B(v^*)
 -\frac12\log\det D_v^2S_B(v^*)\\
 &+\sum_e\log J(v_e^*)+\sum_p\log w(P_p(v^*))
 +\log\operatorname{Pf}(C_fL_{v^*})
 +\Delta(B;g),                                                  \tag{12}
\end{aligned}
\]

where `c(g,V_c)` is independent of `B`. Here `Delta` means precisely the
full connected-gas logarithm at `g` minus its stationary value at zero,
with its scalar coefficient read after the full source polynomial is
formed. The already proved bound is

\[
 \|\Delta(\cdot;g)\|_{\le k,\rho}\le\frac{a g^2}{2r_g^2}.         \tag{13}
\]

The stationary terms in the second line and the Hessian term have finite
rooted real-jet bounds independent of `g`. Equation (12) retains them;
none is silently absorbed into a numerical normalization. The radius
`rho` below is no larger than the actual radii of these five inputs.

Let `K` be the following explicit, finite supplier bound:

\[
 K=\frac{81}{\rho^2}\left[
 \frac12\|\operatorname{Tr}\log D_v^2S_B(v^*)\|
 +\left\|\sum_e\log J(v_e^*)\right\|
 +\left\|\sum_p\log w(P_p(v^*))\right\|
 +\|\log\operatorname{Pf}(C_fL_{v^*})\|
 +\frac{a g_0^2}{2r_g^2}\right].                                \tag{14}
\]

The norms are the rooted real-jet norms of the pinned extraction and
stationary sources. The factor 81 safely counts fine roots per coarse
cell; if the chosen norm roots directly on coarse sites it may be removed.
The global marked direction in (3) has coefficient magnitude at most one
at every marked link. Summing its Taylor coefficients is therefore bounded
by the full marked norm, followed by the sum over at most `81 V_c` roots.
This proves that the absolute `t^2` coefficient per coarse cell of all
terms in (12) other than the Wilson minimum is at most (14).

Let `R` denote exactly the full remainder after the 68 existing tests.
Equations (5), (11)--(14) give

\[
 \frac1{V_c}|[t^2]R(B(t),0;g)|
 \ge\frac{2}{9g^2}-K.                                          \tag{15}
\]

In particular the left side is unbounded on `0<g<=g_0`. This is a
classical background response retained by the actual full output, not
an omitted fermion loop.

Here is a necessary activity bound stated directly in the actual norm.
Take `0<a<=1`, as one may when selecting the support reserve, and suppose
that this complete remainder could be written as the scalar part of atoms
satisfying (2). Each atom has norm `||exp(I_X)-1||<=a/16<=1/16`.
The convergent logarithm in the finite jet coefficient algebra gives

\[
 \|I_X\|\le\frac{16}{15}\|e^{I_X}-1\|,
 \qquad
 \sup_x\sum_{X\ni x}e^{(s+2a)|X|}\|I_X\|\le\frac a{15}.           \tag{16}
\]

The input class requires each scalar atom to be real on real fields.
Thus its exponential has the unique real logarithm equal to that scalar
atom; no arbitrary multiple of `2 pi i` is allowed. The finite nilpotent
source and jet logarithms extend this same branch. Taking the direction
(3) and summing the rooted norms proves

\[
 \rho^2\left(\frac{2}{9g^2}-K\right)\le\frac{81a}{15}.            \tag{17}
\]

For fixed `rho>0`, (17) fails whenever

\[
 0<g^2<\frac{2/9}{K+81a/(15\rho^2)}.                             \tag{18}
\]

Thus the finite representative subtraction is not a proof of (2).
There is no contradiction with the existing input theorem, which explicitly
requires the inherited scalar reference and does not claim reentry.

If one proposes a radius depending on `g` instead, (17) shows a necessary
condition, when `g^2 K<=1/9`,

\[
 \rho(g)\le9\sqrt{3a/5}\,g.                                    \tag{19}
\]

This necessary condition for the second jet is not sufficient. The norm
in (2) also takes the supremum of its unmarked coefficient over its real
background domain. At every fixed allowed `t!=0`, (8) and (12) give

\[
 \lim_{g\downarrow0}\frac{g^2}{V_c}
 \{R(B(t),0;g)-R(B(0),0;g)\}
 =-\frac{S_{B(t)}(v^*(B(t)))}{V_c}
 \le-\frac89\sin^2(t/2)<0.                                    \tag{20}
\]

Shrinking only a mark radius does not change this zeroth-order value.
Shrinking the physical background domain would introduce a different
domain and would require an estimate on its full excluded gauge integral.
It cannot be used to delete those fields. The present input theorem's
fixed domain and fixed radii do not already provide such an estimate.

## 5. Constructive repair: keep the whole constrained classical action

Retain `S_B(v*(B))/g^2` as part of the next scalar reference, before any
small-interaction estimate. This is exactly the inherited classical action,
including all of its momentum dependence. The 21 extracted coefficients
can still be recorded as physical matching readings. Recording those
readings does not require transferring the rest of that classical action
into (2).

This scalar reference is gauge invariant on the full coarse field. A
coarse site gauge transformation maps the corresponding complete hard
fiber bijectively to the transformed fiber and leaves (6) invariant.
The minimum, with the original hard products, is therefore unchanged.
This uses every color direction of the minimizing problem. It is not a
restriction to the commuting diagnostic (3).

The next scalar-reference Hessian can be obtained from an actual composed
fiber, without declaring the inherited action to be a new bare Wilson
action. Two factor-three hard products compose to the same original
ordered factor-nine products. In one factor-nine cell the exact counts are

\[
\begin{aligned}
 &9^4=6561\quad\text{fine sites},\qquad 4\cdot9^4=26244
       \quad\text{positive fine links},\\
 &6561-1=6560\quad\text{root-fixed orbit variables},\\
 &26244-6560-4=19680\quad\text{free SU(2) links},\\
 &19680=81\cdot240+240,
 \qquad6560=81\cdot80+80.                                      \tag{21}
\end{aligned}
\]

Thus sequential elimination and elimination on the composed fiber use
identical physical variables and ordered hard products. There are
`59040=3*19680` real free-link coordinates, split as `58320+720`.
No orbit volume or source polynomial is replaced in this counting.

### 5.1 The composed local stationary chart

For the two-step result take a terminal lattice with all periods at least
ten and an even temporal period. Its intermediate periods are three times
the terminal periods, and its original fine periods are nine times those
terminal periods. This is a specified two-step family; no divisibility
claim is made for arbitrary old finite lattices.

Choose the increasing-coordinate tree in each nine-cell. For the edge in
direction \(i\) based at local coordinates \(r_j\) between zero and eight,
an internal edge closes with \(\sum_{j>i}r_j\) elementary interchanges,
at most 24. A crossing edge closes with
\[
 9\sum_{j<i}r_j+\sum_{j>i}r_j\le216.                              \tag{22a}
\]
Move its last hop through the higher-coordinate suffix, join the complete
nine-edge run, and move that run through the lower-coordinate prefix.
The paths before and after each interchange have length at most 33.
Each interchange inserts its actual conjugated elementary plaquette.
All paths lie in the same pair of neighboring nine-cells. This is an
explicit sequence of noncommutative group identities.

The step reference is identity on internal fine edges and equals the
terminal coarse link at a cell crossing. Each reference plaquette is
identity or a terminal plaquette. The full supported original fiber obeys
\[
 \|U_e(U_e^0)^{-1}-1\|_{\mathrm{op}}
 \le216/120=9/5<2.                                               \tag{22}
\]
Use the larger principal-log ball of chord radius \(19/10\).
A quantitative global logarithm bound follows directly from SU(2).
Write \(u_0=\operatorname{Tr}U/2\). Its principal logarithm is
\(f(u_0)(U-U^\dagger)/2\), where
\[
 f(u_0)=\int_0^\infty\frac{ds}{s^2+2u_0s+1},\qquad
 u_0\ge-161/200.
\]
The denominator is at least \(39(1+s)^2/400\), so
\[
 |f|\le400/39,\qquad |f'|\le160000/4563,\qquad
 2(400/39+160000/4563)=413600/4563<100.
\]
The trace scalar difference and the anti-Hermitian-part difference each
have norm at most the original matrix difference. Also
\(\|(U-U^\dagger)/2\|_{\mathrm{op}}\le1\).
In the existing Lie coordinates \(T_a=-i\sigma_a/2\), this proves
\[
 |v-w|\le100\|\exp(v_aT_a)-\exp(w_aT_a)\|_{\mathrm{op}}.
\]
The exponential itself obeys the global bound in the opposite direction
with factor \(1/2\), by its integral derivative. Every fixed higher
logarithm derivative is bounded on the same strictly interior principal
domain.

For a conjugated plaquette, the exact difference identity in the pinned
intrinsic proof bounds the difference by its plaquette difference plus
\(\theta\) times the sum of coordinate differences along its conjugating
path. Apply the factor 100, square using \((x+y)^2\le2x^2+2y^2\), and use
the maximum counts 216 and 33. A fixed edge or face can occur in words
rooted in at most nine neighboring nine-cells, with at most 19680 free-edge
words per cell. Repeated occurrences are included. One enlarged constant
bounds both resulting incidence sums:
\[
 C_9=20000\cdot216^2\cdot33^2\cdot9\cdot19680
    =179983619481600000.                                        \tag{22b}
\]
For a comparison field \(w\) with plaquette chords at most \(\theta\),
the result is
\[
 \sum_e|v_e-w_e|^2
 \le C_9\sum_p\|U_p(v)U_p(w)^{-1}-1\|_{\mathrm{op}}^2
       +C_9\theta^2\sum_e|v_e-w_e|^2.                            \tag{23}
\]
The other field \(v\) may be any supported field in the principal chart.
The small curvature hypothesis is on the comparison field. The constant
is independent of volume and terminal holonomy.

At the step reference, differentiate (23). The positive part of the
Wilson Hessian is four times the squared operator norm of each plaquette
differential. The signed curvature error is at most \(24\theta\) times
the coordinate squared norm: a plaquette has four edges and an edge
belongs to six plaquettes. Thus, when \(\theta\le1/(24C_9)\), the
reference Hessian lies between \(1/C_9\) and 48. Its force has sup norm
at most \(12\theta\). The Hessian changes by at most
\(48\|v\|_\infty\) in both row-sum and spectral norm. For this last bound,
differentiate the four-edge Wilson word three times; a Lie-coordinate
insertion has operator norm \(|u|/2\), and the same four-edge/six-plaquette
incidences bound the sum of its mixed matrix blocks.

An explicit inverse row-sum bound at that reference is the rational
number obtained by putting
\[
 q=1-\frac1{49C_9}
\]
and
\[
\begin{aligned}
 L_{9,0}=\frac{12}{49}\bigg[
 &\frac{256q(1+11q+11q^2+q^3)}{(1-q)^5}
  +\frac{256q(1+4q+q^2)}{(1-q)^4}\\
 &+\frac{96q(1+q)}{(1-q)^3}
  +\frac{16q}{(1-q)^2}+\frac1{1-q}\bigg].                         \tag{22c}
\end{aligned}
\]
The inverse series with scalar 49 has its \(n\)-th term supported within
fine distance \(2n\). A row has at most \(12(4n+1)^4\) scalar entries
there and its operator norm is at most \(q^n\).
Summing \(12(4n+1)^4q^n/49\) gives (22c) exactly.

The stationary equation is a contraction on the coordinate sup ball
of radius \(24L_{9,0}\theta\) provided
\[
 \theta\le\frac1{2304L_{9,0}^2},\qquad
 \theta\le\frac1{2304C_9L_{9,0}}.                                \tag{22d}
\]
The first inequality makes its Lipschitz constant at most \(1/2\);
the second keeps the stationary Hessian at least \(1/(2C_9)\) and at most
49. The stationary plaquette chords are at most
\((1+48L_{9,0})\theta\): the four fine link changes contribute at most
twice the coordinate sup radius.

Let \(\theta_{\rm pos}>0\) be the original strictly positive stationary
collar bound and \(\theta_{\rm first}>0\) the original first-step intrinsic
coarse cap, as fixed in the pinned intrinsic/gas inputs. Choose the
terminal factor-nine cap to satisfy (22d) and
\[
 \theta\le\frac1{24C_9(1+48L_{9,0})},\qquad
 \theta\le\frac{\theta_{\rm pos}}{1+48L_{9,0}},\qquad
 \theta\le\frac{\theta_{\rm first}}{18(1+48L_{9,0})}.               \tag{22e}
\]
These are explicit positive cutoff-independent restrictions. The last
places every first retained plaquette of the composed stationary field
inside the original first cap with a factor-two margin: its nine-face
word has chord at most \(9(1+48L_{9,0})\theta\).
The first stationary branch used in the Schur complement below is
therefore the actual previously proved branch. For each such intermediate
field, the first stationary theorem identifies its constrained minimum;
the composed stationary point belongs to that fiber. Sequential
minimization and minimization on the composed fiber agree.

The preceding Hessian bound is at, and in a smaller neighborhood of, the
stationary point. It is not a Hessian bound throughout the large supported
chart. There is a separate global relative-energy estimate. In the exact
relative action identity of the pinned intrinsic proof, the stationary
linear term cancels and the signed quadratic Taylor error is at most
\(12(1+48L_{9,0})\theta\sum_e|v_e-v_e^*|^2\).
Combining (23) and (22e) therefore gives
\[
 S(v)-S(v^*)\ge\frac1{2C_9}\sum_e|v_e-v_e^*|^2
\]
for every original supported field in the chart. This uses small
curvature of the comparison field \(v^*\), with no such assertion about
the other field. It retains the full compact complement.

The hierarchical union of the two factor-three forests is another based
tree: it has 6560 edges, is connected, and has no cycle. Both its root
paths and those of the increasing-coordinate nine-cell tree have at
most 32 fine edges. A root-fixed gauge change therefore expresses each
physical free link by a word of at most 65 physical links.

The actual first fine logarithms are relative to the variable intermediate
coarse field, and this must be included in the coordinate count. In the
forward map each physical fine link is its fine exponential times either
a fixed reference or one intermediate coarse link. That coarse link is
its own next-coordinate exponential times a fixed terminal reference.
Thus a 65-physical-link word has at most 130 independent variable factors.
In the inverse map, a fine relative coordinate is its gauged physical
link times the inverse of its intermediate reference link. Each has a
word of at most 65 original physical links: in the actual hierarchical
based forest the first two links of every intermediate three-link hard
product are tree identities, so that intermediate link is exactly its
solved last physical link. Thus the bound 130 applies again. These
reference links belong to the same two neighboring nine-cell
neighborhoods; the preceding incidence bound is unchanged.

For gauge-coordinate matrices in Sections 5.1--5.4, a row or column sum
means the sum of the operator norms of its three-by-three blocks over
free links. The norm `|v_e|` is Euclidean and the sup norm is
`sup_e |v_e|`. The spectral bounds follow from the block row/column
Schur bound. The scalar-entry count in (22c) is an enlarged bound for
this same block convention.

The logarithm and exponential bounds give a Jacobian row sum at most
\(50\cdot130\). A column sum is at most this number times
\(9\cdot19680\). Both the Jacobian and its inverse consequently have
row-sum, column-sum and spectral norms at most
\[
 J_9=50\cdot130\cdot9\cdot19680=1151280000.                        \tag{22f}
\]
At the stationary point the coordinate maps are within the declared
principal ball. The canonical coordinate radius is at most
\(1/(96C_9)\) by (22d). The chord variation of a 130-factor word is
therefore at most \(65/(96C_9)<1/10\).
At a stationary point Hessians transform by congruence with no force
term. In the actual hierarchical coordinates one may consequently take
\[
 b_{9,-}=\frac1{2C_9J_9^2},\qquad b_{9,+}=49J_9^2,\qquad
 0<b_{9,-}1\le D^2S\le b_{9,+}1.                                 \tag{24}
\]
These deliberately enlarged constants concern the stated fixed nine-cell
word system; they are not asserted uniform in an unbounded blocking
factor. Fixed real derivatives follow by differentiating the stationary
equation and its finite-word coordinate change.

### 5.2 The actual inherited Hessian, rather than a replacement kernel

Partition the full Hessian in (24) into the original first-step free
variables and the next 240 free coarse links. Write its corresponding
four blocks as `D^2_{vv}S`, `D^2_{vB}S`, `D^2_{Bv}S`, `D^2_{BB}S`.
The fine coordinates include the actual relative intermediate-field
reference just accounted for in (22f). Thus the first block is the actual
first stationary Hessian. All coarse derivatives in this subsection are
with respect to the 240 independent next hard-fiber links, with the
terminal hard products fixed. Differentiating
its stationary equation gives the exact inherited quadratic form

\[
 D_B^2\{S_B(v^*(B))\}
 =D^2_{BB}S-D^2_{Bv}S\,(D^2_{vv}S)^{-1}D^2_{vB}S.                \tag{25}
\]

For an arbitrary full next-link variation `z`, complete the square:

\[
\begin{aligned}
 &\left\langle z,
 \{D^2_{BB}S-D^2_{Bv}S(D^2_{vv}S)^{-1}D^2_{vB}S\}z\right\rangle\\
 &=\min_y\left\langle(y,z),D^2S(y,z)\right\rangle.                \tag{26}
\end{aligned}
\]

The lower bound in (24) gives at least `b_{9,-}||z||^2`. Taking `y=0`
and using the upper bound in (24) gives at most `b_{9,+}||z||^2`.
Hence the **actual inherited coarse Hessian** satisfies

\[
 b_{9,-}\,1\le D_B^2\{S_B(v^*(B))\}\le b_{9,+}\,1.              \tag{27}
\]

This proof keeps every matrix block. The off-diagonal correction in
(25), which is generally nonlocal, has not been dropped. Its determinant
also obeys the exact identity

\[
 \det D^2S=\det D^2_{vv}S\,
                \det D_B^2\{S_B(v^*(B))\}.                      \tag{28}
\]

This is the Gaussian normalization identity required when reorganizing
two consecutive stationary integrations. It precludes counting the first
Hessian determinant a second time.

### 5.3 Decay and real derivatives of the inherited response

In hierarchical coordinates the full Hessian has a fixed finite range,
because every fine Wilson term and every coordinate-change word has fixed
support. For any fixed `M>b_{9,+}`, its fine block inverse is the convergent
identity

\[
 (D^2_{vv}S)^{-1}
 =M^{-1}\sum_{n=0}^{\infty}(1-D^2_{vv}S/M)^n.                    \tag{29}
\]

The `n`th matrix has norm at most `(1-b_{9,-}/M)^n` and vanishes beyond
`n` times the fixed range. Counting the polynomial number of sites at each
distance shows that every exponential weight with rate strictly below
`-log(1-b_{9,-}/M)` divided by that range has finite row and column sums.
Substitution in (25) preserves an exponential row and column bound.
The inverse of the coarse Hessian has the same bound: it is exactly the
`BB` block of `(D^2S)^{-1}`, to which (29) applies with the full Hessian.

For a coarse derivative, differentiate each inverse by the exact formula

\[
 \partial(D^2_{vv}S)^{-1}
 =-(D^2_{vv}S)^{-1}(\partial D^2_{vv}S)(D^2_{vv}S)^{-1}.            \tag{30}
\]

Successive derivatives are finite sums of these inverse and local-vertex
products, including the differentiated stationary center. Their rooted
exponential sums converge after a finite reserve reduction at each fixed
declared order. Every spin-independent gauge response here is the response
of the original Wilson minimum; no new bare plaquette action is inserted.

This supplies the actual second-block **classical scalar-reference**
coercivity, gauge covariance, determinant matching, and locality suppliers.
The construction retains the full classical remainder which caused (15).

### 5.4 A local stationary reference for the actual conditional scalar

The scalar reference allowed by the existing input class is the actual
inherited scalar, not merely its classical leading term. Its next local
stationary chart also follows from the preceding bounds and the already
proved complete first output. This statement is local near the composed
classical center. It does not assert a bound on the whole next compact
complement.

In the next 240-free-link coordinates, the exact inherited scalar action,
after removing only the background-independent constant in (12), is

\[
 -g^2\{\log\rho_c(B,0;g)-c(g,V_c)\}
 =S_B(v^*(B))-g^2 F(B)-g^2\Delta(B;g),                            \tag{31}
\]

where the previously displayed stationary prefactor is, in full,

\[
 F(B)=-\frac12\log\det D_v^2S_B(v^*)
 +\sum_e\log J(v_e^*)+\sum_p\log w(P_p(v^*))
 +\log\operatorname{Pf}(C_fL_{v^*}).                              \tag{32}
\]

The source bounds in (14) and the fixed local coordinate change give
rooted bounds for the first three real derivatives of (32) and (13).
For precision, take `C_1` and `C_2` to be their sums of absolute rooted
first-derivative and second-derivative coefficients, respectively, after
that actual coordinate change and with the chosen smaller positive
support exponent. Use the stationary terms in (32) and replace the
gas term in each bound by `a g_0^2/(2r_g^2)`, with the corresponding
inverse powers of the common real-jet radius. These are finite explicit
supplier bounds, independent of volume; the finite chain rule includes
all derivatives of the second hard-product solve. Thus

\[
 \|D_B(F+\Delta)\|_\infty\le C_1,
 \qquad\|D_B^2(F+\Delta)\|_{\mathrm{rooted}}\le C_2.              \tag{33}
\]

Choose a fixed next-link ball of radius `r>0` around the composed
classical stationary point so that its intermediate coarse fields lie
in the original first-step intrinsic domain. This is possible: at the
composed identity the intermediate field is identity; the stationary
response bounds above give a volume-independent sup bound proportional
to the terminal plaquette cap. The cell-crossing reference at general
terminal holonomy has intermediate plaquettes either identity or a
terminal plaquette, and the same bound applies relative to that reference.
Reduce the terminal cap and then `r` once.

Let `L_9` be the exponential row-sum bound for the inverse of the inherited
classical Hessian at its stationary point, established in Section 5.3.
Let `C_3` bound the rooted third derivative of the inherited classical
action on this ball, obtained from (30) and the local vertex bounds.
Take the ball smaller if needed so that

\[
 L_9 C_3 r\le\frac14.                                           \tag{34}
\]

Use the inverse classical Hessian to write the stationary equation of
(31) as a fixed-point equation about the classical center. Its image
has sup norm at most

\[
 L_9 g^2 C_1+\frac12 L_9 C_3 r^2,
\]

and its Lipschitz constant is at most

\[
 L_9 C_3 r+L_9 g^2 C_2.
\]

Consequently the explicit sufficient conditions

\[
 L_9g^2 C_1\le r/2,\qquad L_9g^2C_2\le1/4                       \tag{35}
\]

give an invariant ball and a contraction factor at most `1/2`.
There is a unique local stationary point of the **full actual inherited
conditional scalar** in that ball. The same contraction equation, with
the fixed-point value on both sides and Lipschitz constant at most `1/2`,
bounds its displacement by

\[
 2L_9 C_1 g^2.                                                  \tag{36}
\]

Choose the fixed ball also so that the classical Hessian there has
spectral lower bound `b_{9,-}/2`, using its third-derivative bound. With

\[
 g^2 C_2\le b_{9,-}/4,                                         \tag{37}
\]

the Hessian of (31) at the new stationary point is at least
`b_{9,-}/4`. Its weighted inverse is also controlled. If necessary
decrease the support exponent first and let `L_9` now include the uniform
classical inverse bound throughout this smaller ball. Under
`g^2 L_9 C_2<=1/2`, expand its inverse about that classical inverse in a
weighted Neumann series. Its exponential row-sum norm is at most
`2L_9`. The finite higher-jet identities follow by differentiating the
actual stationarity equation and this inverse, with a finite reserve
reduction at each declared order.

Equations (31)--(37) verify the local stationary-center, positive-Hessian
and exponentially decaying response hypotheses for the actual inherited
scalar at the second block. All Hessian, Haar, collar, lifted Majorana
Pfaffian and full compact-gas corrections are included. This is a
coefficient-level statement about the full conditional output (1), not
a claim that its scalar coefficient is the original physical vacuum.

## 6. What still prevents C15 and a physical score change

The exact reorganization is to keep the inherited constrained classical
action and its stationary factors in the reference, keep the inherited
quadratic Majorana kernel and mixed/contact source blocks, and then test
the remaining complete interactions in the next norm. Equations (25)--(37)
establish only the stated scalar-reference part of that program.

The following obligations are still present in the same original theory:

1. The inherited Majorana quadratic and every source block must have the
   required next lifted inverse, finite-dependency network and real-jet
   bounds with their actual physical row normalizations.
2. The complete generated interactions must obey (2) after that next
   fermion integration and all support, coordinate and radius changes.
   The order-`g^2` first gas by itself does not prove this claim.
3. The next compact integral includes intermediate fields outside the
   first small-coarse domain. Their original contribution must be bounded
   by a compatible large-field expansion. Neither (19) nor the local
   stationary chart excludes them from the physical integral.
4. The original unlifted physical vacuum and all retained source ratios
   still require their common-history estimates. The scalar body in (12)
   is only a coefficient of the complete conditional density; it is not
   identified with that physical vacuum.
5. The fixed factor-nine result does not prove bounds through arbitrarily
   many steps. In particular the word bound `3b(b-1)/120<2` used in (22)
   already fails at `b=27`. Iterating by simply increasing one global
   principal chart is not a proved repair.

The new result therefore adds an original-regulator obstruction and a
constructive scalar-reference supplier. It does not complete C15, C16,
C17 or C18, which were already partial, and supplies no additional default
partial credit. Distinct review must assess both the finite-word extension
and the scope of the inherited Hessian before publication.
