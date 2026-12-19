# Restoring split Wilson strips in signed products

19 December 2026 UTC. Li Botao, human operator. OpenAI Codex GPT-6
/root, derivation and checks. [#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270)
november-majorana-source-pressure-20261201, Wilson–Majorana. C14 and C18 at B08,
D01 and E07. Earlier project results are cited at main
**f2b51c579cf9a6fb72dd770020e76d6913accfc5**.

## 1. Product estimate

Use [the line sign and pressure (8)–(12)](wilson_line_sign_dec19.md)
and [the site potential (1)–(7)](wilson_line_penalty_dec19.md).
Thus $I^\eta$ is the original Wilson–Majorana integral, with
negative exponent, charge divisor, periodic gauge links and any
of the sixteen real spin signs. Use $Z_4=I^{(4)}[1]$ with all
four signs antiperiodic. Keep every sufficiently large integer
side $N$, $V=N^4$, $\beta=4/g^2$, $\beta/\log N$ in a fixed
compact positive interval, $\ell=1+\log\beta$ and
$c_0\ell^8\beta^{-2/3}\le u=|m|\le\sqrt{C_*/\beta}$.
For $s,L_a,R$ there set

$$
 L=L_a\lceil R\ell^4/L_a\rceil,\qquad \rho=u/\beta .
$$

The two length comparisons used below are
$$
 \begin{aligned}
 \rho(16s)^4&\le C\ell^8/(\beta^5u^7)=o(1),\\
 \rho L^4/\beta&\le C\ell^{20}/(\beta^2u^3)
                         \le C' \ell^{-4}=o(1).                     \tag{1}
 \end{aligned}
$$
Indeed $R\le C\ell/u$, $L_a\le R$ eventually and $L\le\beta$.

Use $P$ for the product of $k$ ordinary fixed link radius
factors of [full cells §1](wilson_full_cells_dec15.md) with
degrees through $R$, and $p$ transport entries of total length
$\Lambda$ there. The $F_i$ are the additional scalars of site
potential §§3–4 with prices $b_i$, including its assigned lists,
fixed selection overlap and fixed explicit potential multiplicity.
Let $h$ count ordered deterministic site rows $v_j$ of norm at
most one. For any fixed $\epsilon>0$, with the constants in the
site potential chosen as specified below,

$$
 \boxed{\displaystyle
  \frac{1}{Z_4}\left| I^\eta\left[P
   \prod_{i\ {\rm additional}} F_i
   \prod_{j=1}^{h}\lambda(v_j)\right]\right|
 \le e^{\epsilon k+C(p+\Lambda/L)}(C\sqrt\beta)^h
                           \prod_{i\ {\rm additional}}(2b_i).}      \tag{2}
$$

In particular the price does not have a factor $s$ multiplying
the degree $R$ in the required length $L$. The proof must
allow an unbounded number of occurrences of the same polynomial
in different matrix elements.

## 2. The positive-mass probability at the short scale

On regular tori of side $N'=n L$, $n$ even, write $V'=(N')^4$
and use the same parameters in the slightly enlarged coupling
range. We first prove (1) and the polynomial version (2) of the
line sign note under the full probability $\mathbb P_{+u}^{(4)}$.
Here $32s\mid N'$. For any list of $j$ faces with multiplicity
at most $b\ge1$ the same argument gives
$$
 \log\mathbb E_{+u}^{(4)}
       \exp\left(\frac{c\beta}{b}
                      \sum_{f\ {\rm listed}} E_f\right)\le C j.     \tag{3}
$$

Use the canonical [signed transfer (2)–(3)](wilson_signed_pressure_dec12.md)
and [coherent gluing §3](wilson_random_reflections_dec12.md)
in the longitudinal coordinate. Retain the full Fock space.
In the slice-centered convention the open-gap Gram operator
is the gauge feature tensored with the identity on Fock
space, composed with multiplication by the positive slice
density to power $1/2$. The gauge kinetic convolution acts
on links, hence the feature rotation in (3) of the line sign
note acts identically on the Fock factor. With temporal links
fixed to one on open gaps, its matrix kernel multiplies the
full original kernel by the same scalar ratio. The last gap
uses the joint link and Fock gauge rotation with Haar average.
Consequently Schatten Hölder costs at most the unprojected
thermal trace divided by $Z_4(+u)$. No comparison of a signed
negative-mass integrand by a pointwise exponential occurs.

To bound this quotient let $Z(g)$ be the integral at fixed
remaining temporal links $g$, a list of $(N')^3$ holonomies.
By the coherent kernel before the gauge average, $Z(1)$
is the unprojected trace and $\int Z(g)\,dg=Z_4(+u)$.
The positive mass gives $\operatorname{Re}D_W(+u)\ge u1$
and positive orientation everywhere. Restrict each $g$ to
the ball of geodesic radius $\beta^{-1}$ about identity and
interpolate along the short geodesics in unit time. The
action changes by at most $C(N')^3$, by incidence. The
derivative of $D_W(+u)$ has operator norm at most $C/\beta$
and rank at most $C(N')^3$ since only seam hops change.
The logarithmic Pfaffian derivative is half the trace of
$D_W(+u)^{-1}$ times that derivative in matrix order, so its
modulus is bounded by $C(N')^3/(u\beta)$. The latter is
$O((N')^3)$. The Haar volume per link is at least $c\beta^{-3}$.
Integrate this lower bound at each transverse history. It gives
$$
                     Z(1)\le e^{C(N')^3\ell} Z_4(+u).              \tag{4}
$$

Now (4) of the line sign note follows at $+u$ exactly as
there. The scalar expectation is positive, so the pointwise
bound on the tilt and the Gaussian integrations are legitimate.
For (3) use the feature translations of
[joint strips (2)](../joint65_20261211/joint_strip_law_dec12.md)
and four-dimensional Gaussian tilts for
$E_f=|X-Y|^2/2$ at each gap. With multiplicity at most $b$
the summed tilt squared is bounded by $b$ times the sum of
the individual squares. The Gaussian cost is at most
$Cj$ in log for small fixed $c$ besides the cost of (4).
Repeat grouped cell marks as in line sign §1, now by
[signed cells (2)](wilson_cell_seminorm_dec15.md) at $+u$.
The residual log cost per occupied cell is
$C(16s)^4\ell/N'=o(1)$. This proves both assertions.

In particular for any fixed $A_0$ and any chosen power $D_1>0$
we may fix $T$ so that the joint probability of $j$ events
$$
       \beta Y_I>T\ell^2/16 \quad\text{or}\quad
       \beta E_f>T\ell^2/16                                         \tag{5}
$$
with a specified test at each occurrence and face multiplicity
at most $A_0\ell$ is at most $\beta^{-D_1j}$. Use the larger
class of occurrences in (3) or the polynomial line bound.
Increasing $T$ pays $C j$ and the requested power since
$\ell^2/(A_0\ell)=\ell/A_0$. In all applications $A_0$ includes
shared faces and the bounded number of reflections in the
different grids.

## 3. One cut of a strip

A site grid of spacing at least $16s$ cuts the interior of a
strip only in its longitudinal direction, at most once. All
transverse lengths in bonds are zero or one, so there is always
a common choice of transverse cells, including at shared links.
For a split into lengths $a,b>0$ with $a+b=d$, use $S_j$ for
prefixes of the first piece and $S'_k$ for those of the second,
each in its own initial frame. Let $O$ transport the second
frame to the first along the longitudinal edge. The concatenated
prefixes after the cut are exactly $S_a+O S'_k$. Thus
$$
 \begin{aligned}
 d^2Y_I={}&d|S_a+O S'_b|^2+
             \sum_{\substack{1\le j\le a\\{\rm prefixes}}}|S_j|^2\\
 &+b|S_a|^2+
   2 S_a\cdot O\sum_{\substack{1\le k\le b\\{\rm prefixes}}} S'_k+
             \sum_{\substack{1\le k\le b\\{\rm prefixes}}}|S'_k|^2,\\
 Y_I&\le5(Y_{\rm left}+Y_{\rm right}).
 \end{aligned}                                                       \tag{6}
$$
For the last line use $|v+w|^2\le2(|v|^2+|w|^2)$ both at
the end and at each suffix prefix. The identity and inequality
hold also on the product of independent link spaces for the
pieces, with two copies of a shared transverse link. Define
the extended statistic there by concatenation. Every increment
still has norm at most one, so $0\le Y_I\le2d$ throughout.

For a polynomial in $Y_I$ of degree $m$ the rank across the
two pieces, meaning the number of separated products needed,
is at most $(C(1+m))^{C}$ for an absolute constant. In (6) the
data on one side have a fixed number of real entries, and
monomials in these entries of degree through $Cm$ give the
bound. It holds on arbitrary product subsets. For a kernel of
modulus at most $B$ on such a subset, use a bounded separation
with the same rank and coefficient sum at most twice the rank
times $B$. Indeed take independent evaluations of its sections
with determinant at least half the supremum in modulus.
Cramer's rule bounds each interpolation coefficient by two.
The sections themselves have modulus at most $B$. This is the
[bounded rank decomposition (3)](wilson_surface_rank_dec16.md)
without a compactness requirement on the sets. The separated
functions can be extended by zero off their respective sets.
All are Borel. At the end identify the copies of the shared
link by evaluation, retaining the same product formula and
the original Haar integration.

Apply this to $Q_Y(h)P(Q_Y(h))$ where $Y=Y_I$, $h=1,2$ and
$P$ is a one-variable polynomial bounded by one on $[0,1]$
of degree at most $m$. Partition the two sides by their
individual events (5). When neither occurs,
$\beta Y_I\le10 T\ell^2/16$ and (2) of the site potential
bounds the entire function by $\beta^{-D_0}$. On each other
product set a specified side has its event. With coefficient
sum at most $\beta^{C}(1+m)^C$, the result is a sum of
products of two unit-bounded functions, each product having
one of the following extra factors:

* a scalar $\beta^{-D_0}$,
* the indicator of (5) on one of its two pieces.

The constant in the power here is independent of $T,K_1,D_0$,
using $\lceil\beta d\rceil\le\beta^2$ eventually.
If the strip lies entirely in one cell, one may leave the
factor $Q_Y(h)$ intact in that cell and use $|P|\le1$.
A single face always lies in one cell.

## 4. Signed small tests and arbitrary bounded cell functions

Use a regular grid of $L$-bond cells on the torus of §2, with
$M_L=V'/L^4$ cells. The letter $\mathcal R$ repeats by alternating
reflection and conjugation. Allow a cell list of the following
nonnegative functions $q_i\le1$:

* genuine $Q_Y(h)$ for faces or strips supported in that closed
  cell,
* indicators (5) of strip pieces ending or starting on a
  longitudinal wall of the cell and having length at most $2s$.

Assume face multiplicity at most $C_0\ell$ within a cell.
This includes arbitrary fixed choices of reflected orientations.
A repeated pattern has multiplicity at most $16C_0\ell$.
For every fixed $D_2>0$ the following holds at sufficiently
large choices of the tail powers and $T$:
$$
 \frac1{Z_4(m)}
 \left|I^{(4)}\left[\prod_{i\ {\rm listed}}q_i\right]\right|
                \le\beta^{-D_2 j}                                   \tag{7}
$$
for any such lists on the grid with $j$ total occurrences.
Use (7) for both signs of the mass. We detail why the smaller
length in (1) suffices.

Subdivide the $L$-cells into closed cells of $16s$ bonds.
Every existing indicator lies in one such cell, because it
starts or ends at a longitudinal wall, has length at most $2s$
and transverse width one. Cut the genuine filters by §3 only
if they cross an internal plane, using $P=1$. Thus the product
has a separated expansion costing at most $\beta^{Cj}$ in
absolute coefficient sum. Every occurrence supplies either a
small scalar, a retained genuine filter or an indicator now
inside a single small cell, besides factors of modulus at most
one. No new face outside an original strip is used.

Use the scalar inequality of signed cells §2 on this small grid.
In the repetition of an occupied small cell let $j_0$ count its
retained filters and indicators and $M'=V'/(16s)^4$.
A retained filter is bounded by
$\beta^{-D_0}+\mathbf1_{\{\text{its event in (5)}\}}$.
For each fixed large $D_3$ the squared modulus of the repeated
product has expectation under $\mathbb P_{+u}^{(4)}$ at most
$\beta^{-2D_3 j_0 M'}$, using (5) on every sublist, choosing
$D_0,D_1>2D_3+2$. All overlaps remain at most a fixed multiple
of $\ell$. If $j_0=0$ use one. By (12) of the line sign note
with $p=2$ and Cauchy–Schwarz the signed modulus after taking
the $M'$th root is bounded by
$$
                     e^{C(16s)^4\rho}\,\beta^{-D_3 j_0}.
$$
The exponential is bounded by (1). There are at most $2j$
occupied cells, including cells bearing only unit-bounded
partners, and empty cells have seminorm one. Choosing
$D_3>D_2+C+3$ with the rank exponent above proves (7).
In particular this step never spends a comparison to the
pure probability on every large cell.

For a fixed $a_0\ge1$ form the majorant
$U_B=\prod_{i\ {\rm in}\ B}(1+\beta^{a_0} q_i)$.
Take $D_2>4a_0+200$.
Use (7) on repetitions of every sublist in the triangle
inequality for the large-cell seminorm, and separately at
positive mass using $(1+\beta^{a_0} q_i)^4\le1+15\beta^{4a_0}q_i$.
There are at most $C L^4\ell$ entries per cell. Hence
$$
 \|U_B\|_{\square,m}\le1+\beta^{-100},
 \qquad \log\mathbb E_{+u}^{(4)}(\mathcal R U_B)^4
                                          \le M_L\beta^{-100}.       \tag{8}
$$

For a large cell to pass require every constituent $L_a$-cell
of the line sign test to pass. On full repeated failure choose
one failed subcell per large cell. There are $(L/L_a)^{4M_L}$
choices, so (11)–(12) of the line sign note give probability
at most $e^{-c\beta M_L}$ at $+u$. For any scalar $|F|\le U_B$
and $h'$ ordered unit or smaller site rows after repetition, use
the complementary minor bound even at kernels. The normalized
modulus of its repeated failing part is at most
$$
 \beta^{h'/2}\exp(C V'\rho+M_L\beta^{-100}/4-c\beta M_L/4)
                 \le\beta^{h'/2}e^{-c'\beta M_L}.                  \tag{9}
$$
This is Hölder with exponents $2,4,4$ on the normalized clip
in line sign (12), the majorant of (8) and the failure event,
using $\rho L^4=o(\beta)$.

On repeated passage the actual orientation is positive and
the inverse norm is at most $2/u$. With $G$ the large-cell pass
indicator, the absolute value of the repeated passing part in
the same units is at most
$(2/u)^{h'/2}\|G U_B\|_{\square,m}^{M_L}$ by the volume bound
on the compressed inverse. By (8)–(9) and the scalar triangle
inequality,
$\|G U_B\|_{\square,m}\le1+\beta^{-100}+e^{-c'\beta}$.
Expand each active cell in its two parts before slab Hölder.
For empty cells the row-only estimate of
[signed cells §4](wilson_cell_seminorm_dec15.md) costs
$(C\sqrt\beta)^{h'}$ including value one at zero rows.
Taking the $M_L$th roots, summing the binary choices and
using the mean row count and spin basis price there gives
the bound
$$
          (C\sqrt\beta)^h\exp(\beta^{-80} k_{\rm c})                \tag{10}
$$
in $Z_4$ units for products of these arbitrary closed-cell
functions in $k_{\rm c}$ active cells. The proof in particular
bounds each terminal repeated scalar with any positions of rows.

## 5. A grid on an arbitrary period

Write $k'$ for $k$ plus the number of additional scalars and
divide these scalars by their prices. We first bound a final
grid calculation allowing extra single-link unitary entries of
dimension at most a fixed power of $\beta$. Denote their number
by $e_0$. Permit reflected copies of uncut scalars and their
lists with the bounded multiplicity specified in §7 below.

Partition each axis into $L$-bond intervals with at most one
longer interval of length less than $2L$, closed on the boundary
sites. For products **already** assigned to cells, (10) applies
with the additional log cost
$$
                          C N^3 L\ell^2 .                            \tag{11}
$$
Use [full cells §2](wilson_full_cells_dec15.md). In each direction
a slab of length $d$ has Hölder exponent $N/d$, rounded down
in its Schatten norm to $n_d=2\lfloor N/(2d)\rfloor$. For a cell
of all ordinary lengths the terminal repeated side is
$N'=L n_L$, with exponent $1/n_L^4$. At the same $\beta,u$ all
bounds of §§2–4 apply, including the small-grid divisibility and
the passage test. Each initial row is repeated $n_d$ times at its
step with weight $1/n_d$. The spin basis changes cost at most
$12^{2h}$ in total. Any cell involving a long interval may use
the bound $\exp(CV\ell^2)$ on the unnormalized repeated integral
since there are at most $CV\ell$ majorant slots, the other scalar
factors are bounded by one and the undivided minor costs at most
$9^{6V}$. Its total weight over such cells is $O(L/N)$. The regular
partition difference has log cost $O(N^3 L\ell)$ by the signed
surface and spin comparison in that §2. This proves (11), even
for nonconstant cells supported only on shared links.

### Splitting the local stencil

Use translated grid planes independently per axis. Keep each
additional scalar intact until the first possible hit on its
recorded cube of radius $4R$ (enlarged by a fixed factor if
necessary), with the majorant of site potential (7). On a hit
apply the first expansion there. In ordinary matrix factors,
including those so produced, temporarily regard **one** value
$q_x\in[0,1]$ per site in a stencil as a formal local variable.
No inverse inequality is applied to these formal variables.
The ordinary factors are uniformly bounded on their full cubes
of variables, and their hop and link radii are fixed. In an
actual integral restore (1) of the site potential with its
complete list. All selections of maximizing terms below
refer to integrals with that substitution.

Use the degree splitting of full cells §3. For clarity let
$j_0$ be least with $2^{j_0}\ge R$. A common band of consecutive
translations has width $W_j=B_1(j+1)2^j$. Its initial location
is uniform modulo $N$ and each child is the leftmost or rightmost
band of width $W_{j-1}$ with equal probability. At level zero
choose a uniform singleton. For an ordinary degree $d$ enter at
the least $j$ with $2^j\ge d$, for an intact additional scalar
at $j_0$. Test possible hits in the band, testing the actual
plane at level zero. Each ordinary hit at positive level splits
a degree greater than one into at most two children per term by
the Chebyshev identity and a sum over intermediate coordinates.
Each degree is at most $2^{j-1}$ and the sum is at most the
original degree. The intermediate site is within the first
child's range by finite propagation. Degree one may be carried
to the next level. A first expansion at the top level introduces
a bounded number of ordinary factors immediately split at that
level, with fixed-cube variables treated as degree one.
Each hit costs $C\ell$ in log coefficient sum. Child support
cubes in the formal description lie in their parents.

At an actual hit of a degree-one cube use the
[Haar expansion §2](wilson_nested_cuts_dec13.md) in the fixed
number of actual links and one-dimensional cosine interpolation
in the fixed number of site variables $q_x$. The latter uses the
shifted Chebyshev basis on $[0,1]$ with coefficients bounded by
twice the supremum per variable. It yields products of bounded
one-site polynomials and unitary link entries at cost $C\ell$
in log, since the degrees are bounded by a fixed power of
$\beta$. A whole link or a formal site value meeting a plane
can be assigned to a closed side. Preserve earlier assignments
by support containment. The individual filters forming $q_x$
have not yet been separated. In particular one does not pay
a tensor interpolation price in a growing number of variables
at every hit.

At each level maximize the original integral modulus over
the expansion terms after paying the coefficient sum, before
drawing the next bit. The initial test of each ordinary factor
has probability at most $Cd\ell/L$ and that of each intact
one at most $CR\ell/L$, by the uniform marginal. Conditional
on a split, a child's possible-hit interval has diameter at
most $2r_1 2^{j-1}+2r_0+2$, with the fixed hopping and radius
bounds $r_1,r_0$. This is strictly smaller than
$W_j-2W_{j-1}=B_1 2^j$ for sufficiently large fixed $B_1$.
Only one family of grid planes can reach it because the full
width is $O(R\ell)=o(L)$. Thus it meets at most one child
band. The expected next hit count per ordinary success is at
most one and a first expansion multiplies this by a fixed
constant only once per branch of descent. The number of ordinary
factors weighted by their degrees, charging $C R$ per unexpanded
additional scalar, is at most $C k'R$ over all four axes.
Indeed the degree sum does not increase on a binary split,
and the final one-site and link factors need no further
degree splitting. This gives mean log cost $C k'R\ell^3/L$.
The $e_0$ initial elementary entries are assigned whole.
For the separate transport products insert color resolutions
when consecutive links enter different slabs. The mean log
cost is $C\Lambda/L$ and the mean number of fragments is at
most $p+C\Lambda/L$ as in full cells §3.

## 6. Activating one filter at a time

After this operation a formal ordinary factor belongs to one
cell. For each actual site value in it substitute the product
formula (1) of site potential in variables $Q_Y(2)$.
Its supremum bound still holds when these filter variables are
given independent values in $[0,1]$. If the true strip or face
does not lie inside the assigned cell of every ordinary occurrence
of that label, put the variable on a list for expansion. Other
variables can stay inside all the relevant cells. Multiple uses
of a label in the ordinary factors use **one** list entry.
Intact additional scalars keep their true link dependence as
separate multipliers even if the same test also appears in them.

Let $m_j$ be the sum of upper bounds on the degree in a listed
variable over the ordinary factors, counting only positive
degrees. The sum of $m_j$ is bounded by $\beta^{C_1}k'$ for a
fixed $C_1$. Indeed there are at most $C k'R$ such factors,
each with at most $C R^4$ sites and $C\ell$ local labels per
site, and every degree in the formal description is bounded by
a fixed power of $\beta$. The extra $e_0$ entries carry no such
variables. The exponent $C_1$ may be enlarged uniformly before
$T,K_1$ are chosen, using $s,R\le\beta$ eventually.

For a polynomial $f$ of degree at most $m_j$ in the one variable,
interpolate at the $m_j+1$ shifted zeros $t_\nu$ of the Chebyshev
polynomial of degree $m_j+1$ with Lagrange basis $l_\nu$.
Use the exact identity
$$
 f(t)=f(0)+t\sum_{\substack{1\le\nu\le m_j+1\\{\rm nodes}}}
             c_\nu(t)f(t_\nu),\qquad
 c_\nu(t)=\frac{l_\nu(t)-l_\nu(0)}{t}.                               \tag{12}
$$
The quotient is polynomial including at zero. Discrete cosine
orthogonality gives the expansion of each $l_\nu$ in shifted
Chebyshev polynomials with coefficients bounded by $2/(m_j+1)$.
A shifted basis polynomial of order $k$ has derivative bounded
by $2k^2$ since $|\sin(k\theta)|\le k|\sin\theta|$.
Thus $\|c_\nu\|_\infty\le C(1+m_j)^2$.

Apply (12) to the joint product of ordinary factors, tensoring
over the listed variables. Evaluation at zero or a node preserves
the individual bounds on **every** cell. An activated variable
has the exterior factor $t c_\nu(t)$ with $t=Q_Y(2)$.
If its support fits in some cell assign that factor there
after removing the polynomial bound on $c_\nu$.
Otherwise apply (6) and the separation in §3. On any term it
produces, besides bounded cell factors, a genuine filter,
a side indicator or a small scalar. Their coefficient sum
for this activation, including the nodes, is at most
$\beta^{C_2}(1+m_j)^{C_2}$ with $C_2$ fixed independently of the
number of occurrences. This procedure also covers a strip
lying on a transverse wall whose initial site had been assigned
to the other side. Its cell assignment after interpolation
is independent of that initial choice.

For each genuine activated filter or indicator extract a factor
$\beta^{-a_0}$ and bound the remaining scaled factor by the
corresponding slot of $U_B$. Choose $D_0>a_0$ for small
scalars. The intact selected or explicit lists satisfy the
same majorant for $a_0\ge40A$. The list multiplicity, including
new slots, is checked below. Taking (10)–(11) on each term,
the absolute expansion therefore costs a factor bounded by
$$
 \prod_{j\ {\rm listed}}
   \left[1+\beta^{C_2-a_0}(1+m_j)^{C_2}\right] .                    \tag{13}
$$
For uniformity in the degree of the entire word, take
$B=C_1+10$. For every $m_j\ge1$,
$$
 (1+m_j)^{C_2}\le \beta^{B C_2}
                       \exp(C_2 m_j/\beta^B).
$$
In each bracket move the exponential outside. Since the
number of listed variables is at most $\beta^{C_1}k'$, the log
of (13) is $o(k')$ for $a_0>C_2(B+1)+C_1+10$.
The active count for (10) may also be bounded directly.
Every assigned ordinary factor or new filter lies in the
radius-$C R$ cube of its original scalar, hence meets at most
a fixed number of cells. In fact all factors for one such
scalar together meet at most a fixed number, since $R=o(L)$.
The other cells come only from the $e_0$ entries and the
transport fragments. Thus a common upper bound in mean is
$C(k'+e_0+p+\Lambda/L)$, independent of the interpolation
choices. This justifies taking the active-cell cost outside
the sum in (13).

## 7. Preliminary folds, labels and the empty integral

For the calculation on an arbitrary period make preliminary
folds **before** §§5–6. Take $L_0=\lceil\beta^{20}\rceil$.
In each axis use $\lceil N/L_0\rceil$ independent uniformly
translated pairs of opposite mirrors with the first at a bond
midpoint. The second is a site plane when $N$ is odd.
Use the coherent inequality and gluing of
[full cells §4](wilson_full_cells_dec15.md) with its fair side
chosen after maximizing the two reflected norms. This step uses
no large-cell comparison at $L_0$.

For a hit on any still intact original scalar, including an
ordinary one, expand on **all** actual links in its original
cube of radius $C R$. Their number is at most $C R^4$.
The bounded-degree hypothesis and site potential §§3–4 give
link degree at most a fixed power of $\beta$ and supremum at
most a fixed power of $\beta$ for the divided factor. For
explicit potentials the latter follows directly from
$0\le q_x\le1$. For $t>\beta^2$ the scalar $1/t$ cancels.
The Haar expansion costs $C R^4\ell$ in log and creates at most
$C R^4$ unitary entries of polynomial dimension per term.
For a bisected bond use the representation basis on the two
halves. On rejoining, one auxiliary Haar variable common to
the entire bond leaves at most one new elementary entry per
original entry at fixed auxiliary value, as in
[nested cuts §2](wilson_nested_cuts_dec13.md). Take the supremum
in that value after the triangle inequality. No test label is
assigned to the expanded scalar after this operation.

The conditional hit probability is at most $C R/N$. An
unhit scalar is copied twice or discarded with equal
probabilities, so each step has mean intact count at most
$k'$ before averaging over earlier steps. Existing elementary
entries have hit probability at most $2/N$, log cost $C\ell$
on a hit and nonincreasing mean count apart from new entries.
It follows that the mean number $e_0$ at the end is bounded by
$C k'R^5/L_0$, and the total mean scalar log cost by
$C k'R^5\ell/L_0=o(k')$. The coherent rows have unchanged
mean count and cost $C h$ in mean log. Transport lengths
have nonincreasing mean. The basis insertions and split
counts on paths cost $C\Lambda/L_0$ in mean log and add at most
$C\Lambda/L_0$ to their mean number. This includes repeated
traversals and the midpoint case.

Here is the multiplicity bookkeeping. Initially take **one**
label per oriented node of each tree for the auxiliary stencil,
and one per attached face occurrence. All stencils use the
same label at repeated appearances of that filter. This
family has face multiplicity at most $C\ell$, regardless of
how many scalars use it. The majorant slots in intact (7) of
the site potential form a separate list with the same bound
by the selection and explicit multiplicity hypotheses. At a
preliminary hit remove all uses by the scalar hit. The true
support of each label still used by an intact scalar lies
strictly inside its uncut half, because the recorded cube
included all strip links. For the chosen half keep each
surviving label once, giving its reflected copy a separate
label used jointly by the reflected scalars. The two retained
families occupy disjoint interiors. A shared label of two
uncut scalars cannot be on opposite sides before the choice,
since both contain its support. Thus the two multiplicities
are preserved, including when one original scalar has been
copied many times.

At the final grid the formal splittings may create many uses
of such a label, all with its original true support. Indeed
each child stencil used in splitting a polynomial of degree
$d$ is evaluated only within the original reach of its walks.
The recorded original cube allows the additional $2s+5$
for the true links. Label sharing is retained at a split.
Intact majorants are either kept or discarded. Interpolation
then adds at most one exceptional slot per distinct activated
label, on its support or a substrip. A slot on a wall is
assigned once. Repetition in (7)–(10) can increase these bounds
by a fixed factor at shared vertices. This proves the required
$C_0\ell$ and $A_0\ell$ multiplicities. All statements here
also hold for reflected orientations by reversing the
corresponding paths and their order together.

Apply the final grid only to a nonempty word. The empty
normalized integral after the folds is one. The
[image-arc bound (6)–(7)](wilson_random_reflections_dec12.md)
and full cells (4) give
$$
 \Pr(\text{nonempty})\le C(k'+h+p+\Lambda/L_0)L_0^4/N^4 .
$$
Indeed all surviving entries lie over original footprints,
including any new elementary links, and the path cover may
use segments of length $L_0$. The image arc has mean length
at most $8+32L_0$ on each axis with uniform translation.
The mirrors and the fair choices are independent across steps
and axes, even though the maximizing terms depend on previous
choices. The averaged cost of (11) is therefore bounded by
$$
 C(k'+h+p+\Lambda/L)\, L L_0^4\ell^2/N
                                  =o(1)(k'+h+p+\Lambda/L).
$$
For a zero integral the estimate holds directly. In all other
cases these mean log inequalities are iterated on nonzero
terms, as a zero factor of a geometric mean gives a zero bound.

Finally $R\ell^3/L\le1/\ell$, the elementary entry count fits
the cost of (10), and $L\le L_0$. Thus for any prescribed
positive scalar log budget per original occurrence, all
scalar costs fit eventually. Take that budget at most
$\min(\epsilon,\log 2)$ and restore the prices to obtain (2).

The order of choices is the fixed external data and overlap,
the uniform polynomial exponents and $a_0$ of §6, $D_2$ of §4,
then $D_3,D_0,D_1$ large enough for the two rank uses,
(2) of the site potential and the decay estimates there.
Choose $T$ for (5), then $K_1$ for the form, then the large
period threshold. No choice depends on the word length.

The [restoration](wilson_line_endpoint_dec19.md) applies (2)
before summing the ordered paths. The [finite checks](check_wilson_covariant_strips_dec19.py)
test the two-piece statistic, the interpolation at zero, repeated
labels and the power budgets.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
