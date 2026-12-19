# The absolute Wilson pressure from the ranks of the exceptional cells

[Issue #270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana C14 and C18
at B08, D01 and E07. Li Botao, operator. OpenAI Codex GPT-6 /root,
19 December 2026 UTC. Prior repository inputs at
**45e030aaf409e7a36fb2bfb38bf1d0644ed6ae8b**.
Use [plane form (1)–(10)](wilson_plane_form_dec19.md) at
**3a9af9c77aad70190a51ab5da91f1cff98aa0f4f** with its regular
periods, $N=nL_a$, $n$ even, and either sign of $m$.
The gauge integral is $d\mu_\beta=e^{-\beta E}dU$ with product
probability Haar and Wilson energy $E$ the sum of half-trace deficits.
Use the original negative exponent and divisor $\operatorname{Pf}(C)$
for charge $C$. Write $P_m^\eta=\operatorname{Pf}(-C D_W^\eta(m))/
\operatorname{Pf}(C)$, $Z_\eta(m)$ for its integral, and $Z_4(m)$
for all four signs antiperiodic. The product $C_m^\eta(1/\beta)$
uses the singular values of the original matrix, floored at
$1/\beta$, once per skew pair.

## 1. Result

For $\ell=1+\log\beta$ and $\ell^{80}/\beta\le |m|=u\le1/\sqrt\beta$
there is a constant $c>0$ independent of $N,u$ such that
$$
 \boxed{\displaystyle
  \frac1{Z_4(m)}\int C_m^\eta(1/\beta)\,d\mu_\beta
      \le \exp\!\left(V e^{-c\beta/\ell^6}\right).}                  \tag{1}
$$
This includes all sixteen real seams. At the four-antiperiodic
seam the same ratio with $|P_m^{(4)}|$ replacing the clip lies
between one and this upper bound. Inserting any $k$ unit Majorana
rows, even gauge-dependent at fixed links, in the **unshifted**
integrand costs at most $\beta^{k/2}$ times the clip by the
[complementary minor bound](wilson_signed_marks_dec12.md).
An exact kernel causes no division. The right side of (1) can
grow with $N$. Its logarithm divided by $V$ is smaller than every
fixed inverse power of $\beta$.

We prove a more useful estimate. Write $h_B$ for the integer budget
in plane form (7). Set $\Omega=\{h_B=j_B\ \text{for every cell }B\}$
for prescribed nonnegative integers $j_B$ and
$h=\sum_{B\ \mathrm{cells}}j_B$. Use $G_B=\mathbf1_{\{h_B=0\}}$.
For a closed cell let $U_B\ge 1$ be any bounded Borel majorant
supported on its links. First take $U_B=1$. The proof also applies
if for every product $\mathcal R U_B$ obtained by alternating
reflections in the $M=(N/L_a)^4$ cells, one has
$$
 \log E_{\rm g}(\mathcal R U_B)^4\le M,\qquad
       \|G_B U_B\|_\square\le e^\epsilon,\quad \epsilon\ge0,           \tag{2}
$$
where $\|F\|_\square^M=|I^{(4)}[\mathcal R F]|/Z_4(m)$ uses the
original signed integral and conjugation as in
[signed cells §2](wilson_cell_seminorm_dec15.md).
Then for sufficiently large $\beta$
$$
 \boxed{\displaystyle
  \frac1{Z_4(m)}\int_\Omega C_m^\eta(1/\beta)
           \prod_{B\ \mathrm{cells}} U_B\,d\mu_\beta
        \le \exp\left(M\epsilon-c h\beta/\ell^6\right).}            \tag{3}
$$
The crucial distinction is that the event of one failed cell is
charged in the small grid. The scalar in the integral may depend
on links arbitrarily far from that cell once its absolute value
has been bounded by the indicated product.

## 2. The signed estimate for local factors

Let $F_B$ be any scalar on the closed links of $B$ bounded by
$U_B\mathbf1_{\{h_B=j_B\}}$. For $k$ ordered unit site rows $v_i$
in arbitrary positions,
$$
 \frac1{Z_4(m)}
 \left|I^\eta\!\left[
    \prod_{B\ \mathrm{cells}}F_B\prod_{i=1}^k\lambda(v_i)\right]\right|
       \le (C\sqrt\beta)^k\exp(M\epsilon-c_1 h\beta/\ell^6).         \tag{4}
$$
Use the coherent slab inequalities with rows of signed cells §2.
On the repeated cell with $j_B>0$ use the
[clipped second moment (2)](wilson_signed_marks_dec12.md),
(2) here and the simultaneous tail (9) of plane form.
At $k'$ rows on the repeated torus, Hölder with powers $2,4,4$
gives the bound
$$
 \beta^{k'/2}
   \exp\left(C V\beta^{-221/220}+M/4-c' M j_B\beta/\ell^6\right).
$$
The event on the reflected copies requires $h_B=j_B$ in all
of them because the integer test includes all cell reflections.
The first term in the exponent divided by $M$ is at most
$C u^{-2}\beta^{-221/220}=o(\beta/\ell^6)$ by (1) of plane form.
When $j_B=0$ the repeated field has positive orientation and
inverse bound $2/u$ by (10) there. In this integral one can
bound the rows by $(2/u)^{k'/2}$ times the true vacuum factor
by the compressed inverse determinant inequality. The remaining
bound is $\|G_B U_B\|_\square^M$. The mean row count over the
slab choices is $k$, with spin basis factor at most $12^{2k}$.
Taking the cell roots gives (4).

For $U_B=1$ the same bad-cell estimate for $\mathbf1_{\{h_B>0\}}$
uses (9) with threshold one. The scalar triangle inequality and
$\|1\|_\square=1$ give (2) with
$\epsilon=e^{-c_2\beta/\ell^6}$, independently of (3).
At $m=+u$ the clip is the positive Pfaffian everywhere and (4)
with $k=0$ proves (3) directly. It also proves (3) at $-u$ when
$h=0$. The next sections deal with $m=-u$, $h>0$.

## 3. A reference field by changing only marked links

Fix a small fundamental chord bound $\delta_*=1/8192$.
We show that fixed $M_0$ dyadic and $\delta>0$ in plane form
can be chosen so that every original field has a reference field
$U'$ with
$$
 \max_f |1-U'_f|\le\delta_*,\qquad
 U'_e=U_e\ \text{on every edge of every unmarked }M_0\text{-cube}.
                                                                    \tag{5}
$$
The remaining links number at most $C h$ on $\Omega$. Their new
values can be taken in a fixed finite net in $SU(2)$.
There is no restriction on the original field. The reference is
used for a phase calculation only.

Here is the filling argument. Call a face of the cubical subdivision,
in any dimension, fixed if it belongs to an unmarked four-cube.
Its entire boundary is then fixed. On any fixed cell one can put
its links in a frame with chords to identity at most $C M_0^2\delta$.
Use coordinate-order paths from a corner. Commuting an additional
step through the ordered runs and canceling opposite steps compares
the two paths using at most $C M_0^2$ plaquettes of that cell.
For $\delta\le M_0^{-3}$ this gives a bound $C/M_0$.

Fill the remaining cells by increasing dimension. Free edges of
the subdivision can have all their links equal to one. On a
free square the boundary links can be put within $\pi/(4M_0)$
of identity by distributing a $4M_0$-th root of their holonomy
around the cycle. Indeed successively choosing vertex frames
achieves that root on every bond, with the final condition
given by its $4M_0$-th power, up to the initial conjugation.
Choose arbitrary frames on interior vertices and prescribe the
new internal links to be identity in that frame. In the original
variables this leaves every previously fixed link unchanged.

For the three- and four-cubes the following elementary frame
construction suffices. On each closed facet there is already a
frame giving link chords at most $C/M_0$, by the construction
or the fixed-cell bound. Choose a single frame on their combined
boundary with the same estimate up to a dimension-dependent
constant. Begin on vertices of the subdivision with arbitrary
frames and then work on successive faces of that boundary.
On a face of dimension $k=1,2,3$ take its own available small
frame. On its boundary the change from that frame to the one
already chosen has successive differences at most $C'/M_0$,
by the triangle inequality on each transformed link.
For $k=1$ interpolate the two endpoint frames by a shortest
great-circle arc. For $k=2,3$ the boundary data on the rescaled
unit cube have a Lipschitz extension to the cube with bound
independent of $M_0$, as proved below. Restrict to the grid and
apply the extended change to the face frame. The new links on
that face have chords at most $C''/M_0$. The new frames agree
on common faces since the boundary values were already fixed.
This operation is carried out separately to fill each free cell.
Only its new links are prescribed. There is no requirement to
extend a continuous map of the boundary of a four-cube to its
interior. At that last step choose arbitrary interior vertex
frames and internal links equal to identity in those frames.

For the extension claim interpolate the boundary values in
$\mathbb R^4$ on a common subdivision into simplices, then project
radially to the unit three-sphere. Before projection each value
has norm at least $1-C/M_0$ by the edge bound. With $M_0$ sufficiently
large the resulting Lipschitz bound depends only on the incoming
constant and the dimension. Intrinsic boundary distance is bounded
by a fixed multiple of ambient distance on these cube boundaries
(by unfolding neighboring faces, and using the diameter for
opposite faces). For every small $\rho>0$ the image is covered
by at most $C'\rho^{-(k-1)}$ balls of radius $\rho$ by subdividing
the faces. The union of balls of radius $2\rho$ then has
three-sphere volume at most $C''\rho^{4-k}$. Choose a fixed
$\rho$ making this less than the whole volume. Stereographic
projection from a point outside that union is bounded and
Lipschitz on the image. Extend each of the three real coordinates
by the infimum of its boundary values plus the Lipschitz
constant times distance to the boundary argument. The inverse
stereographic map is globally Lipschitz in Euclidean chord.
This proves the extension with the required constant.

All these constants can be chosen successively before fixing
$M_0$, since the number of stages is at most four. Choose it large
enough for each projection and $4C/M_0\le\delta_*/2$ in the final
frames, then reduce $\delta$ for the fixed cells and plane form.
Every plaquette now has chord at most $\delta_*/2$. Replace each
new link by a point of a fixed $\delta_*/8$-net. Four unitary
telescoping terms give (5). Periodic identification causes no
extra condition since all common boundary links were preserved.

For later integration first fix the list of marked cubes within
each $B$. Each such list is determined by links in $B$. The number
of lists on a sector is at most $\exp(C h\ell)$, because the number
of choices per marked cube is $O(L_a^4)$ in its cell, their count
in that cell is at most $C j_B$, and no cube is marked at $j_B=0$.
The latter follows either from the rank budget or from the marked
site bound. On each list sum over **all** successful net assignments
in (5), at most $\exp(C h)$ choices. This covers the sector, with
possible overcount in an upper bound on a positive integral.
Success is an intersection of single-cell events by assigning
each plaquette to one closed cell containing it. In that cell
each link is the original one or a fixed net element. This is
why no choice of a global minimizing reference field is needed.

## 4. An invertible path of skew matrices

Use $J=C\,\mathrm{chir}$. Write the skew matrix as $-J M(t)$,
where the path parameter $t$ is local to each of the three
segments below. Keep the operator $Q$ of plane form (7) at
the **original** field throughout. Its rank is at most $h$.
The real symmetric site and color factors and the spin identity
ensure that $JQ$ is skew. Apply the same seam $\eta$ throughout.

* At $b=1/2$ take $M(t)=H_{-b}(U')+\mathrm i t Q$,
  $0\le t\le1$. At $t=0$ the gap is at least $1/4$ and the
  normalized Pfaffian is positive by
  [restricted sign §§1–3](wilson_restricted_sign_dec12.md):
  $\delta_*<b/2048$. For the other real seams use the same
  flat phase interpolation of the Hermitian matrices. Its gap
  stays open and the charge congruence applies at the endpoints.
* Next use $M(t)=H_{-1/2}(U')+t[H_{-1/2}(U)-H_{-1/2}(U')]
  +\mathrm i Q$, $0\le t\le1$. The Hermitian interpolation is
  linear in the two operators. The difference has bounded norm
  and is supported at the marked sites in both slots.
  The coordinate projection there is bounded by $Q$.
* Finally use $M(t)=H_{-b}(U)+\mathrm i Q$,
  $b=1/2-t$, $0\le t\le1/2-u$.

For unit $z$ put $v=\|M(t)z\|$. On the first two segments
$\|H_{-1/2}(U')z\|\le v+C\sqrt v$. In fact the imaginary
pairing bounds the expectation of $tQ$ or $Q$ by $v$, hence
its action in norm by $C\sqrt v$, and on the second segment
also the norm of the marked coordinates by $\sqrt v$.
Thus $v\ge c$. On the third segment the real part after
multiplication by chirality gives $\langle z,Kz\rangle\le b+v$,
since $\mathrm{chir}\,Q$ is Hermitian. For $v\le1$,
$$
 \begin{aligned}
  1-\tfrac1{10}(b+v+u)-C v
   &\le \|H_{-1}z\|^2\\
   &\le \left(v+
       \|[(1-b)\mathrm{chir}+\mathrm i Q]z\|\right)^2
     \le (1-b)^2+C'v.
 \end{aligned}                                                      \tag{6}
$$
The lower bound uses plane form (7). The square inside the norm
on the second line equals $(1-b)^2+\|Qz\|^2$, by commutation,
and $\|Qz\|^2\le\|Q\|v$. Since $u\le b\le1/2$, (6) gives
$v\ge c b$. This holds trivially for $v>1$. In particular the
whole path has norm at most a constant and least singular
value at least $c u$.

At the endpoint put
$$
 p=\operatorname{Pf}(-J[H_{-u}(U)+\mathrm i Q])/\operatorname{Pf}(C).
$$
In this section $M(t)$ is the matrix on the path, while $M$
without an argument is the grid count in (2).
A continuous phase starting at zero is
$$
 \Theta=\frac12\int_{\rm path}
                  \operatorname{Im}\operatorname{Tr}(M(t)^{-1}M'(t))\,dt,
              \qquad p=e^{\mathrm i\Theta}|p| .                      \tag{7}
$$
This follows by differentiating the square of the nonzero Pfaffian.
The first two derivative matrices have rank at most $C h$ and
bounded norm. On the last segment $M'=\mathrm{chir}$, and
$$
 \operatorname{Im}\operatorname{Tr}(M^{-1}\mathrm{chir})
        =-\operatorname{Tr}((M^{-1})^* Q M^{-1}\mathrm{chir}).
$$
Here the matrix before chirality on the right equals
$-(M^{-1}-(M^{-1})^*)/(2\mathrm i)$, has rank at most $h$
and norm at most $C/b$. Consequently
$$
                       |\Theta|\le C h\ell .                         \tag{8}
$$
Using the full volume instead of the rank in this trace would
prevent the argument below.

Let $a_j$ and $b_j$ be the descending singular values of $H_{-u}$
and $H_{-u}+\mathrm i Q$ on the $12V$ complex slots. The rank
inequality gives $a_{j+h}\le b_j$ whenever the left side exists,
by intersecting a test subspace with the kernel of $Q$.
Also $b_j\ge cu>1/\beta$ eventually. Thus
$$
 C_{-u}^\eta(1/\beta)\le (C/u)^{h/2}|p|.                             \tag{9}
$$
Indeed use the rank or $\min(h,12V)$ for the comparison, bound
the first displaced singular values by a constant and restore
the same number of bottom values at cost $(cu)^{-1}$ each.
Take the square root of the full product. This proof requires
no inverse at the original unshifted matrix.

## 5. A uniform polynomial approximation to the phase

On a sector with fixed lists and a successful choice in (5),
we construct an expression $F$ with
$$
 \left|F-e^{-\mathrm i\Theta}\right|\le 1/2,\qquad
 F=\int\prod_{B\ \mathrm{cells}} f_B\,d\nu,\qquad
 |f_B|\le1,\qquad
 \int|d\nu|\le \exp(C h\ell^3/u).                                    \tag{10}
$$
Each $f_B$ in an integrand depends only on links in the closed
cell $B$. The measure notation allows finite sums and the path
parameter integrals. The expression is used only on the stated
sector. The bounds on individual scalar factors hold everywhere.

For the inverse use the Hermitian dilation with off-diagonal
blocks $M(t),M(t)^*$ and zero diagonal. Its square has spectrum
in $[a^2,L^2]$ with $a=c u$ and $L$ fixed. For real $x$ let
$$
 p_j(x)=\frac{T_j((L^2+a^2-2x^2)/(L^2-a^2))}
                  {T_j((L^2+a^2)/(L^2-a^2))},\qquad
 R_j(x)=\frac{1-p_j(x)}{x}.
$$
$T_j$ is the Chebyshev polynomial with $T_j(\cos t)=\cos(jt)$.
Since $p_j(0)=1$, $R_j$ is polynomial with $R_0=0$. The denominator
is $\cosh(j\log((L+a)/(L-a)))$, hence on $a\le|x|\le L$,
$|R_j(x)-x^{-1}|\le 2a^{-1}e^{-2aj/L}$.
Take the appropriate block of the series of differences
$R_j-R_{j-1}$ for $j\ge1$. Each summand has norm bounded by
$C u^{-1}e^{-c'u j}$ on the sector. Its polynomial has degree
at most $2j$ and monomial coefficient sum at most $C^{j+1}$
by the three-term recursion with $L^2-a^2$ bounded below.
Use the adjoint series for the adjoint inverse.

In (7) use **the rank formula** on the third segment, with two
such series. On the first two segments use one series. Group
by the sum of the series indices, writing $\Theta=\sum_{j\ge1}\theta_j$.
Each trace still contains $Q$ or a marked-link difference,
so its absolute value is bounded by $Ch$ times the product of
the operator norms. For a sufficiently small fixed $\gamma>0$,
$$
  \sum_{\substack{j\ge1\\\mathrm{series}}} e^{\gamma u j}|\theta_j|
                  \le C h u^{-4}.                                  \tag{11}
$$
Each inverse costs at most $C u^{-2}$ in this norm.

The term $\theta_j$ has a separated expression of the kind in
(10) with coefficient sum at most $h\beta^{C(j+1)}$. To see this,
start each trace at one of the $Q$ summands from a positive-budget
cell or at a marked-link entry of the difference. There are at most
$h$ such cells and $C h$ marked links. In a cell even the full
list of matrix entries has at most $C L_a^8$ choices. A subsequent
factor uses the Wilson stencil, a reference link, a fixed spin
matrix or one of the projections from cells containing the current
site in their closure or marked enlargement. There are a bounded
number of these cells, each with at most $C L_a^4$ possible
next sites. Each normalized entry is a bounded function of one
cell. In particular the local projection is calculated only from
that cell, even when its output index belongs to a shared wall.
Decompose each sum in $Q$ separately, use an assigned containing
cell for an ordinary link and the predetermined constants for
reference substitutions. All bounds are fixed powers of $\beta$
per step. Multiply entries belonging to the same cell, and include
conjugation when extracting the imaginary part. This proves the
coefficient estimate, with no term charging $V$ for a trace start.

Take the Taylor polynomial of $e^{-\mathrm i\Theta}$ through
$k=\lceil C_2 h\ell\rceil$ for a large fixed $C_2$. By (8) its
error is at most $1/4$ since the real-axis remainder is at most
$|\Theta|^{k+1}/(k+1)!$. In the products of the series discard
terms whose **total** index exceeds $D=\lceil C_3 h\ell^2/u\rceil$.
By (11) the absolute discarded sum is at most
$$
 e^{-\gamma u D}\sum_{\substack{0\le p'\le k\\\mathrm{Taylor\ orders}}}
              \frac{(C h u^{-4})^{p'}}{p'!}
                  \le \exp(-\gamma uD+C_4 h\ell^2)\le 1/4
$$
for $C_3$ sufficiently large. In the middle estimate use
$h^{p'}/p'!\le e^h$ and $\log(1/u)\le\ell$.
The retained products of order $p'$ have at most $2^D$ choices
of positive indices with sum at most $D$ for that order, by
the composition count. Their coefficient sum including factorials
is at most
$$
       2^D\,\beta^{C(D+k)}
           \sum_{\substack{0\le p'\le k\\\mathrm{Taylor\ orders}}}
                       h^{p'}/p'!\le\exp(C h\ell^3/u).
$$
This proves (10) even for $h$ growing as a power of the volume.
A separate error requirement of order $1/h$ at each location
is unnecessary.

## 6. Restoring the original integration

On each successful assignment, (10) gives
$|p|\le 2\operatorname{Re}(p F)$. By (9) it suffices to integrate
this upper bound times $(C/u)^{h/2}$ and the majorants.
The characteristic functions specifying the sector, marked lists
and successful assignment are products of closed-cell functions.
The path parameter integrations are over finite intervals, and
(10) has a finite absolute coefficient sum at fixed cutoff.

In $p$ restore the original Grassmann exponential by expanding
the factor $\exp(-\mathrm i\lambda^T JQ\lambda/2)$. Each local
projection summand of rank $k_B$ gives a skew form of rank $k_B$,
whose powers above $k_B/2$ vanish in the exterior algebra by
skew normal form. Even forms commute. Its power series therefore
uses at most $j_B$ rows in total for the projections of cell $B$.
Expand the powers in ordinary site coordinates after this truncation.
Each entry has modulus at most a fixed constant and comes from
one cell. At most $C L_a^8$ coordinate pairs are available per
factor. The total coefficient cost over all cells is bounded by
$\exp(C h\ell)$, including the number of possible powers. The
terms use at most $h$ ordered rows. The only remaining Grassmann
integral is $I^\eta$ in (4), with the original charge divisor.
This also covers the coordinate projections assigned to enlarged
cells. Their scalar coefficients are local, and (4) allows rows
at any sites.

Use (4) on each term. The factor $(C\sqrt\beta)^h$, all sector
and assignment costs, (9) and the scalar expansion (10) together
yield
$$
 \frac1{Z_4(m)}\int_\Omega C_m^\eta(1/\beta)
                \prod_{B\ \mathrm{cells}}U_B\,d\mu_\beta
 \le \exp(M\epsilon-c_1 h\beta/\ell^6+C h\ell^3/u).
$$
Since $\ell^9/(\beta u)\le\ell^{-71}$, (3) follows. Summing the
geometric series of nonnegative integer budgets separately in
each cell gives (1), decreasing $c$ if necessary. The net fields,
the complex path and the additional projections have all been
removed. No positivity assumption on the original negative-mass
integrand, even away from its exact zeros, enters this summation.

Run `python3 -I -B n1/research/november_majorana_transfer_20261201/check_wilson_plane_phase_dec19.py`.
The [37,771 exact checks](check_wilson_plane_phase_dec19.py) include
skew-pair Pfaffians of both signs and an exact zero, the phase
derivative, inverse polynomial and aggregate truncation estimates.
The filling and signed integral bounds use the arguments above.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
