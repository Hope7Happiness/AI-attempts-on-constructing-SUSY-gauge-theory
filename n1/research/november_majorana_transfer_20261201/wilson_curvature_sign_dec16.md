# A reflected cell test for the Wilson Pfaffian below the inverse square-root scale

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201. Wilson–Majorana
C14 and C18 at B08, D01 and E07. Human operator Li Botao.
OpenAI Codex GPT-6 /root, analysis and exact checks.
16 December 2026, UTC. Input main
**663477021a165941173251130af3282fbbb93757**.

## 1. Statement

Use [the local moment (1)–(3)](wilson_curvature_moments_dec16.md)
**ec5eb99a596247421947407c622f763b7bdd33bd**
at **51e09bf306fc50d1b19bca7476232312e0632c5e**,
and [the scalar Sobolev and face estimates (3)–(6)](wilson_energy_boxes_dec15.md)
**b1bcef7376f87e88649e32644270481923556a33**.
Keep the original unmodified Wilson gauge action,
$\beta=4/g^2$, $V=N^4$, the twelve-component Wilson
operator $D_W^\eta(m)$ with all sixteen real spin
seams $\eta$, and the Majorana sign for negative
exponent with charge divisor $\operatorname{Pf}(C)$.
Use $\ell=1+\log\beta$, $H$ the largest power of
two at most $\beta^{1/12}$. Let $u>0$ obey

$$
       \beta u^2\le C_*,\qquad
       \frac{\beta u^2 H}{\ell}\longrightarrow\infty .
$$

Take $r=\lceil u^{-1/2}\rceil$, $N=nL$ with $n$
even, $H\mid L$, $8r\le L\le\beta$. Use the closed
cells of $L$ bonds per axis on a common translated
grid. We give a test using only the links in each
closed cell, invariant under each of its coordinate
reflections. Under the pure gauge probability, for
any $j$ distinct specified cells,

$$
       \boxed{\mathbb P_{\rm g}(\text{all }j\text{ fail})
                                          \le e^{-c\beta j}.}         \tag{1}
$$

On every field where every cell passes, simultaneously
for $u\le b\le1$ and every real seam,

$$
 \boxed{\displaystyle
    \sigma_{\min}(D_W^\eta(-b))\ge b/2,\qquad
     \frac{\operatorname{Pf}(-CD_W^\eta(-b))}
                       {\operatorname{Pf}(C)}>0 .}                  \tag{2}
$$

For instance these apply at $u=\beta^{-1/2-\epsilon}$
for $0<\epsilon<1/24$. The probability in (1)
concerns specified cells, without a claim of high
probability that every cell passes.

## 2. A bound within a rectangle

Keep $K=\operatorname{Re}D_W^\eta(0)$ and
$H_m=\mathrm{chir}\,D_W^\eta(m)$, distinct from the
chart length $H$. Take any path list on $Q$ allowed
in the local moment result, with $s$ through $8s$
sites per axis and $1\le s\le H/32$. Use the
Hermitian part when taking the real part of the form.
Write $\mathcal E_Q(z)$ for the sum of squared
covariant differences of the spin-color column $z$
on internal unordered nearest-neighbor edges. The
phase seam can be any flat one. On a good rectangle
$\beta E_Q\le A_0 v_Q$ we have, for fixed $\zeta>0$,

$$
 \begin{aligned}
 |\langle z,\mathcal K_Q z\rangle|
  \le\zeta\mathcal E_Q(z)
       +\left(\|\overline{\mathcal K}_Q\|_{\rm HS}
                   +C_\zeta s^4/\beta\right)\|z\|_Q^2              \tag{3}
 \end{aligned}
$$

for sufficiently large $\beta$. Here and below
the subscript $Q$ on a norm restricts the site sum.

Indeed in the rectangle's tree frame, with the
seam removed inside, each represented link differs
from identity by at most $d=C s^{5/2}/\sqrt\beta$.
Use the open tree path with $O(s)$ elementary
interchanges and Cauchy–Schwarz. Decompose $z=z_0+z_1$
on this rectangle into its mean and mean-zero parts.
Telescoping and averaging along each coordinate as
in [the original compression (10)–(11)](../joint65_20261211/averaged_curvature_count_dec12.md)
**4c5a5a08ba7912aea4124441828933f82f5d63ab**
give

$$
 \begin{aligned}
 \|z_1\|_Q&\le C s(\mathcal E_Q(z)^{1/2}+d\|z\|_Q),\\
 \|\mathcal K_Q\|&\le C s^2/\sqrt\beta,\qquad
 \|\mathcal K_Q z_0\|_Q\le C\|z_0\|_Q/\sqrt\beta .
 \end{aligned}
$$

The operator norm uses the largest face chord.
For the last norm, square the bounded number of
path terms per site and sum. Each face occurs a
bounded number of times and each input has length
$\|z_0\|_Q/\sqrt{v_Q}$. Thus in addition to the
compressed term the form costs at most

$$
 C \frac{s^4}{\sqrt\beta}
                 (\mathcal E_Q(z)+d^2\|z\|_Q^2)
 + C\frac{s}{\sqrt\beta}\|z\|_Q
                   (\mathcal E_Q(z)^{1/2}+d\|z\|_Q).
$$

Here $s^4/\sqrt\beta\to0$,
$s^4d^2/\sqrt\beta\le C s^4/\beta$ since
$s^5\le\sqrt\beta$, and $s d/\sqrt\beta\le C s^4/\beta$.
Young's inequality gives (3). The result holds
also on rectangles smaller than the $s$ used below
by applying it at their own scale.

## 3. The cell test

For the rest of this note take $s$ the largest
power of two at most $\beta^{1/32}$. Eventually
$32s\mid H$, $s/r\to0$, $s^4/\beta=o(u)$.
In the lift of a cell with coordinates $0$ through
$L$ take the disjoint $s$-site boxes partitioning
$[0,L-1]^4$ on sites. For a box take $Q$ to be
its enlargement by four sites in each direction
intersected with the closed cell. Its side lengths
lie in $[s,8s]$, with bounded overlap over the grid.

Expand the Wilson remainder $\mathcal K$ as an
ordered sum of path differences as in local moments
§1. At every output in the box at distance at least
four from **all** walls of this cell, assign its
terms to this $Q$. Both paths are inside $Q$, since
their lengths are at most three. Take the Hermitian
part on each $Q$. Taking the real part of every
summand of the original Hermitian form makes this
an exact allocation for the assigned terms. Leave
the terms at the walls and in the remaining fixed
strip unassigned. In particular no term on a shared
wall is counted twice.

Use $Y_Q$ of local moments §1 with this assignment.
The wall strip of faces of a cell consists of those
contained in it with a vertex at distance at most
twelve from at least one of its walls. Fix a small
$\delta>0$. A cell fails if one of these tests fails.

* Every contained face must have $E_f<\delta$.
* For every closed cube $B$ of $3r$ bonds per axis
  inside the cell require

$$
 \sum_{\substack{Q\ {\rm in\ cell}\\Q\cap B\ne\varnothing}}
                 Y_Q
   +\sum_{\substack{f\ {\rm wall\ strip}\\ f\ {\rm contained\ in}\ B}}
                 E_f <\delta .                                     \tag{4}
$$

Include the tests pulled back under all sixteen
coordinate reflections including identity. Thus a
repetition by reflections always tests the same
event in its new cell. In particular the forward
allocation suffices in proving (2). We do not
assume that the pair remainder or its tree frame
is reflection invariant.

## 4. Probability of failure

For a failed cell choose a witnessing face or
a reflected cube and one of the two sums in (4)
of size at least $\delta/2$. There are at most
$C(L+1)^4$ choices. In a specified witness list for
$j$ cells keep the most numerous of these three
types, with count $i\ge j/3$.

For faces use the exponential moment (6) of the
scalar face estimates. A face belongs to at most
four cells, since only two transverse coordinates
can be shared. The same multiplicity bound applies
to the wall sums. Each cube meets at most $Cr^3$
wall faces, by the fixed strip width. Thus in either
case the log probability is at most
$-c\delta\beta i+C i(1+r^3)$. Here
$r^4\le16/u^2=o(\beta H/\ell)$, so $r^3=o(\beta)$.

For the first sum in (4) the list has at most
$C i(r/s)^4$ rectangles, by counting the disjoint
inner boxes near each witness. Its site overlap is
uniformly bounded, including at shared vertices
since we use only one reflected allocation per cell.
Using local moments (1) the log probability is at
most

$$
 -c\delta\beta i+
                C i r^4(s^{-4}+\ell/H) .
$$

The positive term is $o(\beta i)$ since
$s^4\ge\beta^{1/8}/16$ and
$r^4=o(\beta H/\ell)$. Summing over the witness
choices costs $O(j\ell)$ in the log. This proves (1).

## 5. A global form on passing cells

For a good $Q$ in the forward allocation place the
constant $\|\overline{\mathcal K}_Q\|_{\rm HS}$ on
all its sites. On any bad $Q$ use the scalar cost
of its assigned paths, placing on both endpoints
half the absolute coefficient times the represented
chord of the interchanged face, with the operator
norm for a spin coefficient. Do the same for
unassigned paths. Let $B_0(x)$ be the sum of
these nonnegative costs at $x$ including the good
constants. On any bad $Q$ the sum of squares of
its placed costs is at most $C E_Q$, by bounded
path multiplicity. Every face charged by an
unassigned path is within the wall strip of a
cell containing it. Indeed all outputs of those
paths are within three sites of some grid plane
and the face is reached within three steps. This
also applies across the periodic identification.

Partition the whole torus into site rectangles $P$
with $r$ through $2r$ sites per axis as in energy
boxes §2. Each enlargement of $P$ by six sites
meets at most two cells per axis in the lift.
Within each cell the intersection is covered by
a single $3r$-bond cube there. Any $Q$ meeting $P$
therefore contributes its entire $Y_Q$ to at least
one tested sum. Every face charged by an unassigned
path with one endpoint in $P$ is wholly within the
enlargement and contained in at least one such
cell, as elementary faces cannot strictly straddle
a plane of sites. Choose a containing cell whose
wall is near that face. The fixed-width claim
above holds on either side of a containing plane.
Hence by bounded overlap and (4),

$$
             \sum_{x\in P\ {\rm sites}} B_0(x)^2\le C\delta .
$$

Use Cauchy–Schwarz and the scalar inequality (4)
of energy boxes for $|z(x)|$ on each $P$. Sum the
internal differences using unitarity, $r^{-2}\le u$
and the identity of total covariant edge energy
with $2\langle z,Kz\rangle$. Adding (3) with bounded
overlap gives

$$
 \begin{aligned}
 |\langle z,\mathcal K z\rangle|
 &\le C\sqrt\delta\,\langle z,(K+u1)z\rangle
       +C\zeta\langle z,K z\rangle+C_\zeta s^4\|z\|^2/\beta\\
 &\le \tfrac1{10}\langle z,(K+u1)z\rangle .                          \tag{5}
 \end{aligned}
$$

Choose $\delta,\zeta$ small with $\sqrt{2\delta}<1/960$,
then $\beta$ large. This is a bound on the signed
remainder. It does not bound the sum of the absolute
chords by the same form.

For a unit column with $\|H_{-b}z\|\le b/2$ the real
part gives $\langle z,Kz\rangle\le3b/2$. By (5) and
the original positive square at mass minus one,

$$
          1-b/4\le\|H_{-1}z\|^2
                  \le (1-b/2)^2\le1-3b/4 ,
$$

a contradiction. Every fundamental face is inside
the strict collar. Use the [untwisted index at the thermal seam](../overlap_adjoint_20261205/nonabelian_center_index.md)
**2d17682fdcb527df320e3797973cdd1b4a13802c**.
The number of complex negative eigenvalues of
$H_{-1}$ is $6V+\nu$ with $\nu\in4\mathbb Z$.
The gap along the mass and phase path preserves
the count. At each real seam [charge congruence §3](wilson_restricted_sign_dec12.md)
**14f86db51fda6831c02d9430ae7229d6d4124eb2**
gives the sign $(-1)^{\nu/2}=1$, proving (2).
The interpolation uses only Hermitian matrices.

[Finite checks](check_wilson_curvature_sign_dec16.py)
test the allocation, walls, sign and exponent budgets.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
