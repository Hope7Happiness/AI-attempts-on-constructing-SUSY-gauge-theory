# Signed plaquette sums and the Wilson sign below the square-root scale

19 December 2026 UTC. Li Botao, human operator. OpenAI Codex GPT-6
/root, derivation and checks. [#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270)
november-majorana-source-pressure-20261201, Wilson–Majorana, and
[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305)
overlap-adjoint-20261205, adjoint overlap. C14 and C18 at B08,
D01 and E07. Earlier project results are cited at main
**f2b51c579cf9a6fb72dd770020e76d6913accfc5**.

## 1. A line estimate for the two pure laws

Use [joint strips §§1–2](../joint65_20261211/joint_strip_law_dec12.md)
with periodic $SU(2)$ links on side $N$, $V=N^4$, $\beta=4/g^2$
and $\beta/\log N$ in a fixed compact subinterval of $(0,\infty)$.
Write $\mathbb P_{\rm g}$ for the pure probability on each route
separately. Its crossing on two aligned unit quaternions $X,Y$ is
$$
 e^{-\beta|X-Y|^2/2}w(X^{-1}Y)/w(1),
$$
where $w=1$ for Wilson and $w$ is the
[original convolution square](../overlap_adjoint_20261205/gauge_weight.md)
on overlap. Write $\ell=1+\log\beta$.

Take an ordered oriented pair of coordinate axes. A strip $I$ has
$d$ consecutive elementary faces in the first direction and one
bond in the second direction. Start each face at its near corner on
the same longitudinal edge, going first in the longitudinal direction.
Transport the imaginary quaternion of the oriented plaquette back to
the first corner along that edge by the adjoint link product. Let $S_j$
be the sum of the first $j$ such vectors, $S_0=0$, $M_I=\max_{j\le d}|S_j|$.
Thus their norms are gauge invariant. In temporal gauge in the first
direction the summands are the ordinary three-vectors
$\operatorname{Im}(Y X^*)$, for $X$ the transverse link on the lower
slice and $Y$ the next one. The star denotes quaternion conjugation.

Fix $s\ge1$ bounded by a fixed power of $\beta$ and an integer
$16s\le D\le48s$ with $2D\mid N$. One may use $D=16s$ on regular
Wilson tori. For overlap with $N=32\cdot3^i$ use the least power
of three at least $16s$, which divides $N/2$ eventually.
For a list of $j$ strips with $1\le d_I\le2s$, each geometric face
used at most $b$ times counting all orientations and repetitions,
there are fixed $c,C>0$ independent of $s,b,j$ such that

$$
 \boxed{\displaystyle
 \log\mathbb E_{\rm g}\exp\left[
   \frac{c\beta}{b}\sum_{I\ {\rm listed}}\frac{M_I^2}{d_I}\right]
                                \le C j\ell .}                      \tag{1}
$$

We take $b\ge1$. A useful polynomial statistic is
$$
 Y_I=\frac{|S_{d_I}|^2}{d_I}
        +\frac1{d_I^2}\sum_{\substack{1\le j\le d_I\\{\rm prefixes}}}|S_j|^2,
 \qquad Y_I\le2M_I^2/d_I\le 2d_I.                                  \tag{2}
$$
In (1) the right side can be replaced by $Cj$ for $Y_I$ in place
of $M_I^2/d_I$, with smaller $c$. This assertion concerns the
original pure actions before the two different fermion integrations.

### Rotation at a single crossing

In the real Gaussian feature of joint strips (2) rotate one link
by left multiplication with
$$
 R=\sqrt{1-|t|^2/\beta^2}-t/\beta ,
$$
where $t$ is imaginary and $|t|\le\beta/2$. This unit quaternion
acts by an orthogonal transformation in four real dimensions.
The unitary on the Gaussian feature takes $\phi_Y$ to $\phi_{RY}$
and leaves the collar factor unchanged. The log ratio of the
Gaussian kernels is
$$
 \begin{aligned}
 \beta(X\cdot RY-X\cdot Y)
 &=t\cdot\operatorname{Im}(YX^*)
       +\beta(\sqrt{1-|t|^2/\beta^2}-1)\,X\cdot Y\\
 &\ge t\cdot\operatorname{Im}(YX^*)-|t|^2/\beta .
 \end{aligned}                                                       \tag{3}
$$
Multiplication by the nonnegative collar kernel preserves the
inequality for exponentials, even at a collar zero. On every open
gap use arbitrary such rotations on distinct transverse links.
The modified transfer is $L^* W L$ for the Gaussian and collar
Gram map $L$ including the transverse weight, with $W$ unitary.
Its Schatten $N$ norm is bounded by $\|L\|_{2N}^2$.
Cyclic Hölder and the last Gauss average as in joint strips
(3) and §2 therefore give a joint moment
$$
 \log\mathbb E_{\rm g}
    \exp\left(\sum_{f\ {\rm open\ faces}}
                         t_f\cdot\operatorname{Im}(Y_f X_f^*)\right)
   \le C N^3\ell+\frac1\beta\sum_{f\ {\rm open\ faces}}|t_f|^2.      \tag{4}
$$
The formula uses the same temporal gauge for every term. For
$|t_f|>\beta/2$ the deterministic bound by $|t_f|\le2|t_f|^2/\beta$
allows (4) for unrestricted vectors with coefficient $2/\beta$.

### Localizing the moment

For now use one oriented pair and strips missing the omitted gap.
Fix one prefix $j_I$ on each. Scale $S_{j_I}$ by
$\sqrt{2c\beta/(b d_I)}$ and test by independent standard
three-dimensional normal vectors. At each face add the tests of
the prefixes using it. Cauchy–Schwarz gives
$$
 \sum_{f\ {\rm open\ faces}} |t_f|^2
 \le 2c\beta\sum_{I\ {\rm listed}} |z_I|^2 ,
$$
where $z_I$ are those normal vectors, since at most $b$ terms
meet a face and a prefix has at most $d_I$ sites. Integrating
(4) gives the desired exponential of the fixed squared prefixes
with log bound $CN^3\ell+Cj$ for sufficiently small $c$.
Taking a maximum costs at most $\sum_{I\ {\rm listed}}\log d_I$
by summing the exponentials. For (2) instead take half the
fixed last term and half a uniform prefix, using Jensen and
decreasing the tilt. This costs no logarithm.

Use the two offsets $0,\lfloor D/2\rfloor$ per axis of the
closed grid with $D$ bonds per cell. Each strip lies strictly
inside a cell for some choice because its projection is shorter
than the distance between the two plane sets. Split by these
sixteen choices using Hölder. For one choice place the entire
product of the assigned marks of a cell in that cell. By
[pure reflection and trace Hölder as in local moments §2](wilson_curvature_moments_dec16.md),
the bound is the product over occupied cells of the fully
repeated expectations raised to $D^4/V$. A repeated pattern
uses alternating reflected copies and no identification of
distinct links. The omitted gap can be on a cell boundary.
Split the at most sixteen reflected orientations and all
original orientations by Hölder with fixed loss. For each class
take its own positive directions and hence its own temporal gauge.
The lists within a repeated cell retain face multiplicity $b$.
For a cell with $j_0\ge1$ occurrences the log cost after the root
is at most
$$
         C D^4\ell/N+Cj_0\ell
$$
for the maxima, with $Cj_0$ for (2). The first term tends to zero.
Empty cells cost zero. This proves (1)–(2), including arbitrary
positions, reversals and multiplicities. In particular no power of
the number of parallel strips through a cell enters the tilt.

### The four slab inequalities

Here is the factorization used above. In one axis write $n=N/D$.
The two boundary variables of a slab are the tangential links
on its end slices. Integrate all other slab links against Haar,
with the full plaquette weights for faces outside the end slices
and the square root of each end-slice weight. Multiply by the
product of **all** assigned cell functions before this integration.
Call the resulting kernel of slab $i$ between successive boundary
variables $A_i$. It is bounded on the compact product at fixed
cutoff, hence Hilbert–Schmidt. Adjacent square roots reassemble
the original weight. Reversing the slab in its normal coordinate
swaps the two boundary variables, inverts normal links, preserves
Haar and every unoriented plaquette weight, and reflects the
test paths in order. Thus the conjugate-reflected slab has
kernel $A_i^*$. For even $n$,
$
 \frac{|\operatorname{Tr}(A_1\cdots A_n)|}{Z_{\rm g}}
 \le
 \prod_{\substack{1\le i\le n\\{\rm slabs}}}
 \left(\frac{\operatorname{Tr}[(A_i^* A_i)^{n/2}]}
                 {Z_{\rm g}}\right)^{1/n},
$
where $Z_{\rm g}$ denotes the unmarked integral with the same
weights. The numerator inside each root is exactly the
alternating reflected torus for that slab. The other three
coordinates of every mark keep their cell assignments since
the support is strictly interior in all axes. Repeat on each
new torus in the other axes. The exponent of a repeated cell
is $n^{-4}=D^4/V$. This argument uses one kernel per slab,
regardless of the number of strips assigned to it.

In a reflected cell the edge from which the strip is followed
and the first face both reflect. For each signed ordered pair
of directions orient the slice coordinate forward along its
first direction, using the inverse transverse link if the
second direction is reversed. Temporal gauge on the open
gaps then gives exactly $Y X^*$ for the based face. The
common frame of the prefixes retains their order, including
when the new first corner is the far end in the old coordinates.
Choose the omitted gap abutting one of the grid planes. No
strictly interior strip uses it. At most $4\cdot3\cdot4$ signed
ordered pairs occur, so grouping costs at most this fixed
factor in the exponent. Because reflection is bijective within
each cell and no marks meet its walls, a geometric face occurs
at most $b$ times. This proves the claimed repetition rule for
both pure weights.

## 2. The signed Wilson remainder on a line

From here on use only the original Wilson–Majorana regulator with
negative exponent and divisor $\operatorname{Pf}(C)$ for the
original charge $C$. Write $K=\operatorname{Re} D_W^\eta(0)$,
$H_m=\mathrm{chir}\,D_W^\eta(m)$ with the sixteen real spin seams
$\eta$. The form estimates also allow unitary flat spin phases.
Use the [November WilsonFrame and pair expansion, lines 21–216](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Operator/Gap.lean#L21-L216)
and the [signed remainder (3)–(5)](../joint65_20261211/averaged_curvature_count_dec12.md).
Thus $H_{-1}^2\ge1+\mathcal K$ and $2\langle z,Kz\rangle$
is the sum of squared covariant differences on unordered edges
of the spin-color column $z$. Write $E_f=1-\operatorname{tr}_{\mathbf2}U_f/2$
for the fundamental deficit.

Each term of $\mathcal K$ is a fixed bounded spin matrix times
the difference of paths interchanging two unit steps, with at most
one additional common step. For each geometric face in an axis
pair $i<j$, always anchor at its lower corner $x_f$ using the
positive $i,j$ orientation. At fixed term type the map from the
output to this corner is a translation. Thus the following
linear part uses the **same** spin and color coefficients along
the whole strip.

To verify the reduction, transport both endpoint spinors to
$x_f$ along the common pieces and a part of the boundary, with
the spin phases. The path difference then contains
$\operatorname{Ad}U_f-1$ or its inverse version inside the
pairing. Indeed the two paths followed in opposite order give
the translated oriented face, and moving the base around the
boundary conjugates the loop. The spin seam cancels in it.

More explicitly, write $i,j$ in the next table for positive
steps from the current site and $-i,-j$ for the inverse steps.
In each row the two paths start at the displayed displacement
from $x_f$, with the signed $i$ step first on the first path
and last on the second. The middle column gives a path from
$x_f$ to their start. Follow that path, the first leg pair,
the inverse second pair, and the inverse middle column.

| Start | Path to start | Loop after cancellation |
|---|---|---|
| $0$ | empty | $U_f$ |
| $j$ | $j$ | $U_f^{-1}$ |
| $i$ | $i$ | $U_f^{-1}$ |
| $i+j$ | $i,j$ | $U_f$ |

For example the last word is
$(i,j,-i,-j,i,j,-j,-i)$, reducing to $(i,j,-i,-j)$.
Swapping the two leg pairs inverts the loop. These are all
terms of the cited (3) since $\mathrm{lap}$ and $\mathrm{diff}$
expand into the two signed shifts plus a commuting scalar.
In the half sum containing $S_i=1-T_i$ the extra identity
or shift sits on the other column of the pairing, or the
whole term is its adjoint. Transport the first column along
the middle path and the second along that path followed by
the second leg pair. The difference acting between them is
then exactly the loop minus identity. The optional shift
acts before this column transport. For each axis the number
of forward seam crossings less the number of reverse crossings
on the closed word is zero since it has zero displacement on
the lift. Its phase is therefore
$\prod_{\mu\ {\rm axes}}\eta_\mu^0=1$ for every one of the
sixteen choices and for unitary phases. The separate column
transports still contain their phases. At the common anchor
the two replaced columns have the same phase, which cancels
in the pairing. This proves constancy of the linear spin
factor and of its orientation sign at fixed term type.

Both transported spinors differ from $z(x_f)$ by sums of a
bounded number of transported edge differences. The other factor
in each error can be kept at the original endpoint or the anchor
by telescoping the two replacements. For every $\zeta>0$, Young's
inequality and $\|\operatorname{Ad}U_f-1\|\le\sqrt{8E_f}$ give
total error at most
$$
 \zeta\langle z,Kz\rangle+
 C_\zeta \sum_{x\ {\rm sites}} |z(x)|^2
             \sum_{\substack{f\ {\rm faces}\\
                   f\ {\rm inside\ radius\ five\ of}\ x}} E_f.     \tag{5}
$$
All radii here use maximum coordinate distance. Both paths have
length at most three, so the indicated neighborhood contains
the faces. Incidences of each edge are bounded across terms.

For a unit quaternion $U=a+v$ with imaginary part $v$, acting
on imaginary quaternions with their Euclidean metric,
$$
 \operatorname{Ad}U=1+2a[v]_\times+2[v]_\times^2 ,
 \qquad [v]_\times w=v\times w .
$$
Use $|v|^2=1-a^2\le2(1-a)$ and $|a-1|=E_f$. Replacing the
difference by $\pm2[v]_\times$ therefore adds only the second
cost of (5). In a common frame along a strip the remaining
terms are real parts of
$$
 \sum_{\substack{1\le j\le d\\{\rm faces\ of}\ I}}
    \langle z_j,B(S_j-S_{j-1})z_j\rangle,                            \tag{6}
$$
where $B$ is a fixed real-linear matrix function of norm
$\|B(v)\|\le C|v|$, including the spin matrix. Here $z_j$ is
the transported column at the $j$th anchor, with flat spin phase
removed. Adjoint rotations preserve the cross product.
No estimate of the absolute sum of the original face chords
has been used in (6).

Write $\mathcal E_I=\sum_{\substack{1\le j<d\\{\rm line\ edges}}}
 |z_{j+1}-z_j|^2$ and $\|z\|_I^2$ for the sum of squared lengths
at these $d$ anchors. Subtract $S_d/d$ from each increment.
The resulting prefixes $P_j=S_j-(j/d)S_d$ have $P_0=P_d=0$.
Summation by parts gives
$$
 \begin{aligned}
 &\sum_{\substack{1\le j\le d\\{\rm anchors}}}
 \langle z_j,B(P_j-P_{j-1})z_j\rangle\\
 &\quad=\sum_{\substack{1\le j<d\\{\rm line\ edges}}}
 \left(\langle z_j-z_{j+1},B(P_j)z_j\rangle+
        \langle z_{j+1},B(P_j)(z_j-z_{j+1})\rangle\right).
 \end{aligned}
$$
Consequently the absolute value of (6) is bounded by either
right side below, with the same arbitrary fixed $\zeta>0$,

$$
 \begin{aligned}
 &\zeta\mathcal E_I+
       C_\zeta(M_I/d+M_I^2)\|z\|_I^2,\\
 &\zeta\mathcal E_I+C\sqrt{Y_I/d}\,\|z\|_I^2
          +C_\zeta d^2 Y_I(d^{-1}\|z\|_I^2+d\mathcal E_I).          \tag{7}
 \end{aligned}
$$
For the second line use $\sum_{j\ {\rm prefixes}}|P_j|^2\le4d^2Y_I$
and $\max_j |z_j|^2\le2d^{-1}\|z\|_I^2+2d\mathcal E_I$
by telescoping from each anchor and averaging.

## 3. A small-cell sign test

Let $C_*$ and $c_0$ be fixed positive constants and take
$$
 \begin{gathered}
 c_0\ell^8\beta^{-2/3}\le u=|m|,\qquad \beta u^2\le C_*,
 \qquad r=\lceil u^{-1/2}\rceil,\quad L_a=2^{\lceil(\log_2\beta)/3\rceil},\\
 s=2^{\lceil\log_2(K_1\ell^2/(\beta u^2))\rceil}
 \end{gathered}                                                      \tag{8}
$$
for fixed $K_1\ge1$. Then $s\to\infty$,
$32s\mid L_a$, $8r\le L_a$ eventually, and uniformly
$$
 \frac{s}{r}\le C\frac{\ell^2}{\beta u^{3/2}}\to0,\qquad
 \frac{s^3\ell^2}{\beta}\le C\frac{\ell^8}{\beta^4u^6}\to0,
 \qquad \frac{r^4\ell}{s}\le \frac{16\beta}{K_1\ell}.              \tag{9}
$$

Use closed cells of $L_a$ bonds on $N=nL_a$ with even $n$.
In each cell partition the lower corners in its half-open site
cube into $s$-face strips in direction $i$ for each $i<j$.
Every face is available inside the closed cell including those
reaching the top boundary. Each lower corner is assigned once
per plane. Split any such strip of length $d$ into equal halves
if $d^2 M_I^2>1$. At length one $M_I\le1$ so this terminates.
A leaf obeys
$$
 d(M_I/d+M_I^2)^2\le4M_I^2/d .
$$

Require every contained face to have $E_f<\delta$, and for every
closed cube of $3r$ bonds per side inside the cell require
$$
 \sum_{\substack{I\ {\rm leaves}\\
          {\rm parent\ strip\ of\ length}\ s\ {\rm meets\ cube}}}
                M_I^2/d_I
 +\sum_{\substack{f\ {\rm faces\ inside\ cube}\\
                         \beta E_f>T\ell}} E_f
             <\delta .                                              \tag{10}
$$
Take $\delta>0$ sufficiently small below, $T$ sufficiently large.
Include all sixteen cell reflections of these tests. Let $G$
be the resulting passage indicator. We prove

$$
 \begin{aligned}
 \mathbb P_{\rm g}(\text{all }j\text{ specified distinct cells fail})
                   &\le e^{-c\beta j},\\
 \text{on passage in every cell},\qquad
 \sigma_{\min}(D_W^\eta(-b))&\ge b/2,\qquad
 \operatorname{Pf}(-C D_W^\eta(-b))/\operatorname{Pf}(C)>0
                  \quad(u\le b\le1).                               \tag{11}
 \end{aligned}
$$

### Cost of choosing the leaves

For a fixed collection of $i$ cube witnesses in distinct cells
there are at most $C i r^4/s$ initial strips. Indeed the number
of transverse positions is at most $C r^3$ per plane and a
longitudinal interval meets at most $2+3r/s$ initial strips.
For any resulting forest write $X$ for the sum of $M_I^2/d_I$
over the leaves. An internal parent of length $d$ obeys
$$
 d^{-3}< M_{\rm parent}^2/d
           \le \sum_{I\ {\rm leaves\ below\ parent}} M_I^2/d_I .
$$
To see the second inequality, decompose the maximizing prefix at
the child boundaries. Every portion is a rotated entire leaf
or a rotated prefix of the last leaf. Cauchy–Schwarz uses the
sum of the leaf lengths $d$. Thus at each length there are at
most $d^3 X$ internal parents. Summing the geometric series shows
that the leaf count $k$ is at most $C i r^4/s+C s^3 X$.
At fixed $k$ there are at most $4^k$ ordered forests for these
roots by the binary preorder record of length at most $2k$.

The leaves of any fixed candidate have bounded face multiplicity,
also for reflected witnesses from different cells. The dependence
of the realized leaves on the links is handled by this union.
For $X\ge i\delta/2$ the log cost by (1) and Markov is at most
$$
       C k\ell - c\beta\max\{i\delta/2,\,
                         (k-C i r^4/s)_+/(C's^3)\}.
$$
For $k\le 2C i r^4/s$ the positive cost including the counting
is $o(i\beta)$ by (9). Above that count, spend half the negative
exponent on $i\delta/2$ and half on $k/(2C's^3)$, and sum the
resulting geometric series using $\beta/(s^3\ell)\to\infty$.

For the high faces use [energy boxes (6)](wilson_energy_boxes_dec15.md)
on distinct faces. In a list of $m'$ face occurrences of bounded
multiplicity the joint exponential of the sum of
$c\beta E_f\mathbf1_{\{\beta E_f>T\ell\}}$ has log moment at
most $C m'e^{-c' T\ell}$. Indeed expand the product of one plus
the excess on each distinct face. On the chosen subset double
the small tilt to gain $e^{-c'T\ell}$ per face and apply (6).
Here $m'\le C i r^4$ for the cubes in question. Thus $T$ can
be fixed to give a log cost at most $-c\beta i$ on exceeding
$i\delta/2$. The single-face witnesses obey the same bound by
(6). Of $j$ failed cells at least $j/3$ have the same witness
type and there are at most $e^{Cj\ell}$ choices of witnesses.
This proves the first line of (11).

### The form on passing cells

Use only the forward partition in (6). At every anchor collect the
nonnegative site weights in the first line of (7), summed over the
bounded number of terms. Add the high-face part of (5). The lower
faces cost at most $C_\zeta T\ell/\beta=o(u)$ at each site.
On each of the site rectangles of side lengths in $[r,2r]$ in
[energy boxes §2](wilson_energy_boxes_dec15.md) the squared sum
of the collected weights is at most $C_\zeta\delta$. Indeed
each good leaf contributes at most $C_\zeta M_I^2/d_I$, and
$E_f^2\le2E_f$. The rectangle enlarged by six sites meets at
most two cells in each axis and its intersection with each can
be covered inside that closed cell by a $3r$-bond cube.
All faces of (5) in this neighborhood have a containing cell,
and all relevant leaf ancestors meet one of the tested cubes.
Overlaps and repeated sites cost only a fixed factor.

Cauchy–Schwarz and the scalar Sobolev inequality (4) of energy
boxes on $|z|$ bound the resulting form by
$C_\zeta\sqrt\delta\,\langle z,(K+u1)z\rangle$, since the
internal scalar differences are at most the covariant differences
and $r^{-2}\le u$. Choose $\zeta$ small first, then $\delta$
small with $\sqrt{2\delta}<1/960$. From (5)–(7),
$$
 |\langle z,\mathcal K z\rangle|
                    \le \tfrac1{10}\langle z,(K+u1)z\rangle .
$$
For a unit column with $\|H_{-b}z\|\le b/2$ the real part of
$D_W^\eta(-b)$ gives $\langle z,Kz\rangle\le3b/2$. Hence
$$
       1-b/4\le\|H_{-1}z\|^2\le(1-b/2)^2\le1-3b/4 .
$$
This contradiction works along the spin-phase interpolation too.
At $-1$ the [untwisted index](../overlap_adjoint_20261205/nonabelian_center_index.md)
in the strict collar gives $6V+\nu$ negative eigenvalues with
$\nu\in4\mathbb Z$. Their count is preserved to $-b$ and each
real seam. The [charge congruence §3](wilson_restricted_sign_dec12.md)
gives sign $(-1)^{\nu/2}=1$. This proves (11). At positive mass
$+u$ use the real part and continuation from large positive mass
on every field.

## 4. Pressure for both mass signs

Use the original signed partition $Z_i(m)$, $i=1,4$ for time
antiperiodicity only or all axes antiperiodic. Keep
$P_m^\eta$ for the oriented fixed-field Pfaffian,
$f(m)=\log P_m^{(1)}(1)$ and $C_m^\eta(\beta^{-1})$ for the
product of singular values floored at $\beta^{-1}$, once per
skew pair. The positive-mass probability with all signs
antiperiodic is $\mathbb P_{+u}^{(4)}$. At (8) set $\rho=u/\beta$.
For all large **integer** $N$, $m=\pm u$, fixed $p\ge1$ and
all real seams,

$$
 \boxed{\begin{aligned}
 \left|\log\frac{Z_i(m)}{Z_4(+u)}-f(m)+f(+u)\right|&\le C V\rho,\\
 \log \mathbb E_{+u}^{(4)}
 \left(\frac{Z_4(+u) C_m^\eta(\beta^{-1})}
              {Z_i(m)P_{+u}^{(4)}}\right)^p&\le C_p V\rho .
 \end{aligned}}                                                      \tag{12}
$$
On the regular grid of §3, (11) also transfers to
$\mathbb P_{+u}^{(4)}$ with a possibly different positive $c$.

### The regularized mass difference

In [iterated transport (1), (7)–(9)](wilson_iterated_transport_dec13.md)
take its depth parameter equal to four, so $q=\beta^{-4/9}$.
On its pure event of failure probability at most $e^{-2Vq^2}$
the singular count through $v$ is at most $CV(v^4+q^4)$.
For the thermal seam write $A=H_m$, $G_t=(A-\mathrm i t)^{-1}$
and $F_m(t)=\tfrac14\operatorname{Tr}\log(A^2+t^2)$.
Free quantities carry subscript $\mathrm f$. For $0<t\le u$
and all masses in $[-u,u]$,

$$
 V^{-1}\left(
 |\partial_m(F_m(t)-F_{m,\mathrm f}(t))|+
 |\partial_t(F_m(t)-F_{m,\mathrm f}(t))|\right)
                      \le C(\beta^{-1}+q^4/t).                     \tag{13}
$$

Indeed use the transported free column $K_t$ of iterated transport
§5 with the free inverse at height $t$ and put
$L_t=(A-\mathrm i t)K_t-1$. Since the scalar height commutes
with every color contraction it cancels in the residual calculation.
The free bound $Cr^{-3}$ at graph distance $r-1$ in
[projected residual (4)](../joint65_20261211/joint_projected_residual_dec12.md)
is uniform at both signs of height. Thus the dyadic shell estimates
of iterated transport §5 give
$$
 |\operatorname{Tr}\Gamma K_{-t}^*L_t|\le CV/\beta,\qquad
 \|P L_{\pm t}\|_{\rm HS}^2\le C V v^{7/4}/\beta
$$
for $\Gamma=1,\mathrm{chir}$ and any projection of rank at most
$Vv^4$, $q\le v\le4$. The first trace uses only the common
free-color identity and the product of the two free decay bounds.
Use [lower height (2)](wilson_lower_height_dec16.md),
$G_t=K_t-K_{-t}^*L_t+L_{-t}^*G_t L_t$.
The diagonal of $K_t$ is free. Up to modulus $q$ the last
trace costs at most $CV q^{7/4}/(\beta t)=CV q^4/t$.
On dyadic bands from $v$ to $2v$ above $q$ it costs
$CV v^{3/4}/\beta$, enlarging the rank parameter by a fixed
constant or using the full projection. These terms sum to
$CV/\beta$. Taking half the real trace against chirality and
half the imaginary trace against identity gives (13).

Integrate horizontally at $t=u$ then vertically at both ends
to $\beta^{-1}$. The error divided by $V$ is at most
$C(u/\beta+q^4\ell)$. By the free inverse square sum of
[thermal mass response §2](../joint65_20261211/thermal_mass_response_dec12.md)
the remaining free step to zero costs $C\beta^{-2}$, so
$$
 V^{-1}|F_{-u}(\beta^{-1})-F_{+u}(\beta^{-1})-f(-u)+f(+u)|
 \le C(u/\beta+\ell\beta^{-16/9}+\beta^{-2})\le C'\rho .           \tag{14}
$$
In particular $16/9>1+2/3$. This comparison needs no
lower spectral gap on the negative-mass integration path.

### Returning to the unmodified signed denominator

Apply [two pressures §§2–4](wilson_curvature_pressure_dec16.md)
with (11), (14), center zero and error $\rho$. Here are the
estimates that check this substitution. On the regular grid of
$M=(N/L_a)^4$ cells use the scalar reflection seminorm
$\|F\|_{\square,m}^M=|I^{(4)}[\mathcal R F]|/Z_4(m)$, where
$\mathcal R$ repeats by alternating reflection and conjugation.
By (11) and Cauchy–Schwarz with the
[clipped second moment (2)](wilson_signed_marks_dec12.md),
$$
 \|1-G\|_{\square,m}^M
   \le\exp(C V\beta^{-221/220}-c\beta M/2)\le e^{-c'\beta M}.
$$
Indeed $L_a^4\beta^{-221/220}=o(\beta)$. The signed slab inequality
on specified cells at $+u$ proves the asserted probability bound.
At either sign the triangle inequality gives
$1-e^{-c'\beta}\le\|G\|_{\square,m}\le1+e^{-c'\beta}$.
On full passage both Pfaffians are positive by (11).

On the pure event of (13) the regularized log dominates the
log clip and changes by $O(N^3\ell)$ between seams by rank.
With gap $u/2$ the cost of removing the regularizer is at most
$C V\beta^{-2}$, since the count and rank perturbation bound the
inverse square sum per volume by
$C(1+q^4/u^2+1/(Nu^2))\le C'$. This always applies at $+u$.
Consequently for
$$
 X=e^{f(+u)-f(m)}C_m^\eta(\beta^{-1})/P_{+u}^{(4)}
$$
we have $\log X\le CV\rho$ on the event and the lower bound
$-CV\rho$ there on full passage. The complement contributes at
most $e^{-Vq^2/3}$ to $\mathbb E_{+u}^{(4)} X^p$ for any fixed
$p\ge0$, by the all-field comparison of two pressures §3.
Explicitly the fixed-power free-subtracted log moment costs
$C_p V\ell^2/\beta$ using the total energy exponential there.
The positive denominator is unclipped, so its power $1-p$
is allowed and $\ell^2/\beta=o(q^2)$.

These bounds give the upper partition comparison by orientation
and $p=1$. For the lower one, the positive probability of full
passage intersected with the pure event is at least
$\tfrac12(1-e^{-c'\beta})^M$ since $e^{-c'\beta}/L_a^4=o(q^2)$.
Use the lower estimate for $X$ on this intersection and the
upper bound on $\|G\|_{\square,-u}$ to get
$$
 \frac{Z_4(-u)}{Z_4(+u)}
 \ge\frac12\left(\frac{1-e^{-c'\beta}}{1+e^{-c'\beta}}\right)^M
               \exp(f(-u)-f(+u)-CV\rho).
$$
Here $M e^{-c'\beta}=o(V\rho)$ and $V\rho\to\infty$.
This argument keeps the failures in the signed denominator.
For arbitrary $N$ compare to $2L_a\lceil N/(2L_a)\rceil$
at the same $\beta,u$. The signed and free density errors are
$O(1/N)=o(\rho)$ by two pressures §4 and
[signed surface (1)](../joint65_20261211/signed_surface_dec12.md).
The same comparison covers both thermal choices. Applying the
moment bound on $X$ with the restored partitions proves (12).

The [next estimate](wilson_line_penalty_dec19.md) uses (7) on
every field. The controlling weight in (12) still has an
extensive exponent. It supplies a signed cell bound when its
volume cost fits the failure exponent.

[Exact checks](check_wilson_covariant_strips_dec19.py) test the
rotation, line form, binary cost and scale inequalities.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
