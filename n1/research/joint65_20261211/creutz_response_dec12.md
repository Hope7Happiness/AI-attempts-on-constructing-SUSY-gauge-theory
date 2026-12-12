# A Creutz ratio in the two original thermal integrals

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), november-majorana-source-pressure-20261201, Wilson–Majorana.
[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), overlap-adjoint-20261205, adjoint overlap.
C14, C16 and C18. Input main **bd90f3b276f005664e51824c187ce37bf34cb9d9**.
Li Botao, operator. OpenAI Codex GPT-6, author. 12 December 2026.

## 1. Observable, scales and claims

The [existing overlap rectangles](../overlap_adjoint_20261205/running_rectangle_coulomb.md)
compare widths $R$ and $2R$ at long time. Here we take a mixed
one-link difference of four log expectations. A term depending only
on one side, in particular a perimeter term or a common corner term,
cancels identically. We need accuracy on the scale $1/(\beta R^2)$
in each log. For Wilson we also need to recover a **signed** derivative
from an absolute-integral upper bound.

Use the thermal torus $N=32\cdot3^j$, $V=N^4$, with periodic gauge
and space, antiperiodic gluino time. Put $u=\beta/\log N$ in a fixed
compact subinterval of $(0,\infty)$. In [the two original
integrals](retained_pressure_dec12.md) keep each route's own
$d\mu_\beta$, oriented $p(D)$ and $Z=\int p(D)d\mu_\beta$.

* Wilson has $\beta=4/g^2$, the full negative Majorana exponent,
  division by $\operatorname{Pf}(C)$ and $|m|\le M/\beta$ for each
  fixed $M$. No positivity of $p(D)$ at negative $m$ is assumed.
* Overlap has zero mass, the [original convolution collar](../overlap_adjoint_20261205/gauge_weight.md),
  positive exponent and the [November half overlap](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L52-L64).
  The formulas keep all index sectors.

In a fixed spatial plane let $W_{l,t}(x)$ be half the fundamental
trace around the $l$ by $t$ rectangle based at $x$. Here $t$ is the
second spatial length. Write $W_{l,t}$ without an argument for its
site average. Use $\langle\cdot\rangle$ for the original gauge and
Majorana expectation. Translation invariance gives the same vacuum
mean for any base site. For overlap the result also holds with all
four means taken under the complete [physical terminal top density](../overlap_adjoint_20261205/terminal_normalization_equivalence.md)
$T_b\,d\mu_\beta/\int T_b\,d\mu_\beta$, $b=N/32$, using the site
average. In that case either axis can be time. Use the site average
also when centering an exponential below.

Set $R=\lfloor(\log N)^{1/144}\rfloor$ before varying the coupling.
All four means are positive eventually. Define the reading by
the conventional negative logarithm of the Creutz ratio, multiplied
by $R^2\log N$. Uniformly on the indicated intervals,

$$
 \boxed{\begin{aligned}
 H_N(u)&=-R^2\log N\,
 \log\frac{\langle W_{R+1,R+1}\rangle\langle W_{R,R}\rangle}
               {\langle W_{R+1,R}\rangle\langle W_{R,R+1}\rangle},\\
 \left|H_N(u)-\frac{3(2+\pi)}{4\pi^2 u}\right|&\le C_M/R .
 \end{aligned}}                                                     \tag{1}
$$

The comparison is at the level of the actual integrals. Section 5
selects a **common measured value** with a derivative bounded away
from zero on each route, with separate bare couplings and a regular
massless overlap Ward fit. Section 3 gives exponential suppression
of the exceptional spatial averages in original vacuum units for
*all* retained coordinate words at once, including the physical stop.
On Wilson only the signed mean in (1) requires the spatial restriction.

The reference in [November QCD, Runs.lean, lines 76–134](https://github.com/yang-mills-group/OpenAI-QCD-20261104/blob/53f81cafe5cb9cd18cd0d5b49b8364cce50a0fe7/proof/YM/Massive/Pressure/Runs.lean#L76-L134)
separates conservation, an analytic upper bound and a common real
lower anchor. Our marker is a gauge observable, with the complete
original source algebra still present. Equation (7) gives a complex
upper bound and an exact anchor for this marker at all fully
integrated stops. It gives no complex mass selection or control of
the prescribed scalar extraction of a running interacting action.

## 2. Open charts with an error of order $(1+\log\beta)/\beta^{1/12}$

Let $E_f=1-\operatorname{Tr} U_f/2$ be a fundamental face deficit
and $E$ their sum. Remove the common constant $e^{6\beta V}w(1)^{6V}$
on overlap throughout comparisons. On Wilson this factor is one.
The remaining gauge weight is $e^{-\beta E}$ times the product of
collar quotients, identically one on Wilson. Each quotient is at
most one and its log is bounded below by $-C E_f$ near identity
by smoothness and inversion symmetry.

Partition each circle into intervals of lengths between
$L=\lfloor\beta^{1/12}\rfloor$ and $2L$. Set
$\eta=(1+\log\beta)/L$. Use the increasing-coordinate rooted tree
of [the open-box proof](../overlap_adjoint_20261205/open_box_pressure.md)
in each product box. A box with $v$ sites has $h$ off-tree internal
links. Write $X_e$ for a link logarithm, zero on the tree, and
$BX$ for its linear curl on internal faces. Use the original real
three-color norm $|X_e|=\|X_e\|_{\rm op}$ and normalized Haar
density at zero $J_0=1/(2\pi^2)$. The Gaussian integral is

$$
 G=\int \exp(-\beta\|BX\|_2^2/2)
           \prod_{e\ \mathrm{off\ tree}}J_0\,d^3X_e .
$$

For the open box, $B$ is injective by path integration with tree
values fixed. Its norm is at most $\sqrt{24}$ from the four
entries per row and six per column. In particular
$G\ge(c\beta^{-3/2})^h$.

**A whole-box energy cut.** For internal energy $E_{\rm box}$,
call the box good if $\beta E_{\rm box}\le A v$, with $A$ a
sufficiently large fixed constant. Exactly $h$ internal plaquette
holonomies can be used as independent Haar variables for class
integrals. Fix all edges in the last direction to one by a forest,
then use every mixed face between successive slices to replace
the later transverse edges by group differences. The base slice
retains product Haar and the construction there repeats in one
dimension less, ending with no off-tree edge in dimension one.
Indeed the forest together with the base-slice tree spans the box,
and each later transverse edge gives one face. All changes are
Haar translations, inversion or site rotations. No wrapping edge
is used. Dropping the other internal faces therefore gives

$$
 \int_{\rm bad} e^{-3\beta E_{\rm box}/4}\,dU_{\rm box}
 \le e^{-Av/4}(C\beta^{-3/2})^h\le G e^{-c_A v},                     \tag{2}
$$

where $c_A$ can be arbitrarily large by choosing $A$ first. We used
the one-face integral at $\beta/2$ from the radial Haar density.
This comparison with the **same number** of Gaussian coordinates
permits the larger boxes.

Every tree-gauge internal link is a product of conjugates of at
most $6L$ elementary faces with bounded multiplicity. Commute its
extra unit step past the later runs of the path to its starting
vertex. At each interchange the axis and level identify the crossed
step. Cauchy–Schwarz gives squared link chord at most $CL E_{\rm box}$.
Consequently on a good box the logarithms exist with

$$
 \max_e |X_e|\le d=C_A L^{5/2}/\sqrt\beta,\qquad
 \sqrt\beta\,d^2\le C_A/L.
$$

The four exponentials of a face differ in product from
$1+(BX)_f$ by at most $C d^2$. Using the operator norm of the
fundamental chord and $2E_f=\|U_f-1\|_{\rm op}^2$ gives, on
this entire log chart,

$$
 \left|\beta E_f-\tfrac12\beta|(BX)_f|^2\right|
 \le \frac C L\left(1+\tfrac12\beta|(BX)_f|^2\right).                \tag{3}
$$

The Haar density costs at most $Cvd^2$ in log modulus relative
to $J_0^h$. Changing the Gaussian precision by a relative $C/L$
costs at most $Cv/L$ in log mass by scaling all $3h$ coordinates.
With (2), dropping crossing factors gives an upper comparison with
the product of $G$'s of log cost at most $CV/L$.

For the lower bound restrict every internal log to this same chart,
every off-tree link incident to the boundary and every crossing
link to radius $\beta^{-1}$. A crossing face has four such links
or tree identities. Its action costs at most $C/\beta$.
There are at most $CV/L$ crossing links and faces and boundary
coordinates. Internal collar log losses are bounded by $Cvd^2$.
Use (3) with the larger Gaussian precision. For a single real
coordinate the tree curl filling has squared coefficient norm
at most $CL$, so its variance is at most $CL/\beta$ by the
orthogonal projection onto the curl range. Multiply the Gaussian
by $\exp(-\beta^3|X_\partial|^2/2)$ on the boundary coordinates.
The lost mass factor is the inverse square root determinant of
$1+\beta^3\operatorname{Cov}(X_\partial)$, at least
$\exp[-C(v/L)(1+\log\beta)]$ by the diagonal bound. Variances
can only decrease and the boundary ones become at most $\beta^{-3}$.
Gaussian tails and a union bound over $Cv$ coordinates leave
probability at least $1/2$ in each restricted box since
$\beta d^2/L\ge c L^4$. The multiplier is at most one.
Including crossing Haar balls gives for the pure gauge integral
$Z_{\rm g}$, with the same common constant removed,

$$
 \left|\log Z_{\rm g}-\sum_{\rm boxes}\log G\right|\le C V\eta .       \tag{4}
$$

All constants are uniform under translations of the entire partition.

## 3. A marked integral and the exceptional set for physical source words

Let $l,t\in\{R,R+1\}$ and put $S=V\beta(1-W_{l,t})$.
For one real color let $P$ be the orthogonal projection onto
periodic curls in the face coordinates, and $A$ the linear map
sending face values to their oriented sums over every translate
of the $l$ by $t$ filling. Thus $\|A\|\le lt$ by the triangle
inequality for translations. The reference mean per site is
$\mu_{l,t}=3\operatorname{Tr}(APA^*)/(2V)$.

At nonzero periodic gauge momentum the curl sends an edge array
to its exterior product with the forward-difference vector.
Its nonzero squared singular values equal the scalar Laplacian
symbol. The curl adjoint of a filling is its boundary. Thus with
$J_{l,t}$ the signed unit current around this boundary and the
Fourier transform using $e^{-ik\cdot x}$,

$$
 \mu_{l,t}=\frac{3}{2V}
 \sum_{\substack{k\ne0\\\mathrm{periodic\ momenta}}}
 \frac{|\widehat J_{l,t}(k)|^2}
 {4\sum_{\nu\ \mathrm{axes}}\sin^2(k_\nu/2)}
 \le C R .                                                         \tag{5}
$$

For the bound, separate the four straight pieces. At fixed
longitudinal momentum the transverse three-dimensional mean of
the reciprocal symbol is bounded uniformly, omitting the zero
vector of the full momentum. Indeed at transverse shell index $q\ge1$
there are at most $C q^2$ modes and the reciprocal is at most
$C N^2/q^2$. The zero transverse mode costs at most $C/N$
in this mean. The longitudinal mean of the squared geometric sum
equals the length of that piece by orthogonality.

First consider the pure gauge integral. For $|a|R^4\le c$ with
$c$ sufficiently small, we claim

$$
 \frac1V\log\frac{\int e^{a(S-V\mu_{l,t})}\,d\mu_\beta}{Z_{\rm g}}
 \le C\left(\eta+|a|R^4/L+a^2R^5\right) .                           \tag{6}
$$

Here $a$ is a real tilt. For a translated partition keep only
rectangles wholly internal to one box. Each rectangle is kept
in a fraction $\rho=1-O(R/L)$ of the translations, independent
of its position. Thus $S$ is exactly the average of the internal
sums divided by $\rho$. Apply convexity of the exponential before
integration. This works for either sign and avoids a bound by
$\beta$ on discarded loops.

On one box the internal sum is at most $(lt)^2\beta E_{\rm box}$.
Indeed the chord of a rectangle is bounded by the sum of its
face chords by successive gluing. Squaring costs $lt$, and each
face occurs at most $lt$ times. Thus the exponential tilt leaves
at least $3/4$ of the original action in (2). On a good box
the product around a rectangle differs from one plus the sum
of its oriented link logs by at most $C R^2d^2$, by expansion
of at most $C R$ exponentials with $R d\to0$. If $Y$ is half
the squared norm of that linear sum times $\beta$, then

$$
 |\beta(1-W_{l,t}(x))-Y|\le C(Y+R^4)/L .
$$

Under the Gaussian reference the three independent colors of $\sqrt\beta BX$ are
orthogonal projections of standard normals. Extend the internal
face projection by zero on crossing faces and denote it by
$P_{\rm box}$ for the direct sum over boxes, one color at a time.
Write $A_{\rm int}$ for $A$ with the noninternal output rows set
to zero. For the Gaussian tilted sum the matrix on each color is
$P_{\rm box} A_{\rm int}^* A_{\rm int}P_{\rm box}$, with quadratic
exponent carrying the factor $1/2$.

The rank of $P-P_{\rm box}$ is at most $CV/L$. In fact restriction
of the periodic curl range to internal faces gives exactly the
open ranges, by extension of edge fields and subtraction of tree
gradients. The subspace of periodic curls zero on crossing faces
has codimension at most the number of those faces in either space.
The trace with $A_{\rm int}^*A_{\rm int}$ therefore changes by
at most $CVR^4/L$. Under $P$ the retained diagonal trace is exactly
$\rho$ times the full one by translation invariance. Consequently
the Gaussian matrix has norm at most $C R^4$, trace at most $CVR$
by (5), and trace of its square at most $CVR^5$. For the separate
box comparison in (2) we use just the following weaker bound.
Each box has trace at most $C v R^4$ by dimension and operator norm.

For completeness, (3) lowers the precision by a relative $C/L$
for the upper integral, at log cost $CV/L$. After restoring unit
precision the coefficient of the Gaussian sum is $a/\rho$ up to
$C|a|/L$, and the additional scalar log cost is at most
$C|a|V R^4/L$. For each eigenvalue $\lambda$ the log integral at
coefficient $s$ is $-\log(1-s\lambda)/2$ per color. Its difference
from $s\lambda/2$ is bounded by $C s^2\lambda^2$ for
$|s\lambda|\le1/2$. This gives the quadratic term in (6), and the
linear term cancels $a V\mu_{l,t}$ up to $C|a|VR^4/L$.
For each box the Gaussian tilted integral divided by $G$ before
centering is at least $e^{-C v}$ by the weaker trace bound or
Jensen. The constants in this last lower estimate can be taken
independent of the fixed energy threshold for sufficiently large
$\beta$, since the relative changes tend to zero. The additive
bad cost in (2) can thus be absorbed at log cost $CV e^{-c' L^4}$
by fixing the threshold sufficiently large. Apply (4) for (6).

**Original denominators.** Write $C(u')$ for the all-degree
clipped Majorana product in [§1 of the retained pressure proof](retained_pressure_dec12.md),
where $u'$ is a clipping height, distinct from the coupling variable
$u$. For every fixed $C_0$ and $0<u'\le C_0/L$,

$$
 \boxed{
 \frac1Z\int C(u')\,
       |e^{z(S-V\mu_{l,t})}|\,d\mu_\beta
 \le \exp\!\left[C V\left(\eta+|\operatorname{Re}z|R^4/L
                      +|\operatorname{Re}z|^2R^5\right)\right],
 \quad |\operatorname{Re}z|R^4\le c .}                             \tag{7}
$$

Here $D_0$ is the free massless thermal matrix. On $\beta E\le A' V$ the contractive comparison of §3 of
that proof gives
$C(u')/p(D_0)\le\exp[CV(\beta^{-1/2}+u'^2\beta^{-1/4}+u'^4)]$
by the free count. Its equation (5) gives the original lower
anchor $Z\ge p(D_0)Z_{\rm g}\exp[-CV(1+\log\beta)/\sqrt\beta]$.
Both costs fit inside $CV\eta$. Off that shell use
$C(u')\le10^{6V}$, $S\le (lt)^2\beta E$ and reserve $\beta E/4$
for the tail while keeping $\beta E/2$ in the gauge integral.
The gauge partition ratio at $\beta/2,\beta$ with common constants
removed is at most $e^{CV}(1+\beta)^6$. The free log and centering
costs are at most $CV$. Taking $A'$ large absorbs this whole tail.
These estimates prove (7) with the original orientation on Wilson.
The gauge marker is entire at finite volume. Each complete normalized
blocking conserves the original integral after the remaining variables
are integrated. The centered vacuum ratio without clipping equals
one at $z=0$ at every such stop.

Put $a=\sqrt{\eta/R^5}$, so that $aR^4\to0$ and
$a R^4/L\le\eta$ eventually. For any fixed $A_*>0$ one can choose
$K$ independent of the cutoff such that outside the simultaneous
four inequalities

$$
 \left|\frac{S}{V}-\mu_{l,t}\right|\le K R^{5/2}\sqrt\eta ,
 \qquad l,t\in\{R,R+1\},                                           \tag{8}
$$

the integral of $C(C_0/L)$ divided by $Z$ is at most
$e^{-A_* V\eta}$. This is (7) with both signs and a union bound.
In particular this is an **absolute bound in vacuum units** on
the exceptional integral, even on signed and vacuum-null strata.

For every ternary width $L\le b\le N/32$ the retained mean row
has norm $1/\sqrt b$, since $Q_b$ is a coisometry. Any $2k$ such
rows in the undivided integral cost at most $b^{-k} W_k$
with $W_k$ the complementary comass in the clipping identity.
This is at most $C(1/L)$, where here the letter $C$ with an
argument denotes the clipped product. The contact covariance on
either route has norm $c_b=(1-b^{-1})/2\le1$.
Every principal contact Pfaffian has modulus at most one by its
determinant square. Expanding a coordinate word on any subset of
the $r=12V/b^4$ retained variables thus costs at most
$2^r C(1/L)$, including all coincident contractions. Summing even
over all subsets and all these widths costs at most
$(1+\log_3 N)4^{12V/L^4}$, absorbed by increasing $A_*$.
The result includes arbitrary gauge spectators of modulus at most
one for each coefficient. It concerns the complement of (8).
No supremum over prescribed gauge fibers or estimate inside (8)
has been used.

For the Wilson vacuum take the original signed logarithm of the
real tilted partition near zero, centered as above. It is real and
convex on the entire real axis by [the spatial transfer argument,
§1](../wilson_signed_magnetic_contact/README.md). Explicitly, if
$T$ is the positive potential-centered transfer and $F$ the
centered multiplication on one slice, then
$Z(a)=\|T^{1/2}e^{aF/2}\|_{2N}^{2N}$ in the physical Schatten norm.
The imaginary part of the parameter produces a right unitary,
giving log convexity by three lines. The factors repeat on every
time slice. At $a=0$ the derivative of the
normalized log is exactly the signed mean of $S-V\mu_{l,t}$.
The two secants in (7) give

$$
 \left|\beta(1-\langle W_{l,t}\rangle)-\mu_{l,t}\right|
 \le C R^{5/2}\sqrt\eta .                                           \tag{9}
$$

One cannot obtain this signed mean estimate by ignoring the sign
inside (8). For the overlap vacuum use ordinary Jensen. For the
top density use its contact expansion in (7) and
$T_b\ge2^{-r/2}p(D)$ from
[the terminal determinant](../overlap_adjoint_20261205/terminal_spectral_probability.md),
with $r=12\cdot32^4$ fixed there. Jensen now proves (9) also for
that probability, including all extra topological terms.

## 4. Mixed lattice difference and the square coefficient

Let $G_4(h,t)$ be the infinite four-dimensional lattice Green
function evaluated at $(h,t,0,0)$, defined by the normalized
Fourier integral of the inverse symbol in (5) with phase
$e^{i(hk_1+tk_2)}$. For $|h|+|t|\le 4R+4$ the corresponding
periodic sum with zero mode removed differs by at most
$C(1+R)/N$. In the finitely many cells touching zero the error
is at most $C/N^2$ by the integrable radial singularity. Elsewhere
the gradient costs $C(|k|^{-3}+R|k|^{-2})$, with distance to zero
on the torus. Summing cell oscillations in shells gives the stated
bound. The boundary current has at most $C R$ unit edges.
Consequently, by pairing the parallel sides in (5),

$$
 \left|\mu_{l,t}-3\left[
 \sum_{\substack{0\le i,j<l\\\mathrm{first\ side\ steps}}}
 (G_4(i-j,0)-G_4(i-j,t))
 +
 \sum_{\substack{0\le i,j<t\\\mathrm{second\ side\ steps}}}
 (G_4(i-j,0)-G_4(i-j,l))\right]\right|
 \le C R^3/N .                                                       \tag{10}
$$

The two copies of each self term and of the interaction between
oppositely oriented sides cancel the $1/2$ in (5). Orthogonal
directions never contract. For a function of two lengths write
$\Delta_l,\Delta_t$ for their forward unit differences. Increasing
$l$ by one adds the signed offsets $-l,\ldots,l$ exactly once
to the first double sum. After both differences at the square,

$$
 \left|\Delta_l\Delta_t\mu_{R,R}
 -6\sum_{\substack{-R\le h\le R\\\mathrm{side\ offsets}}}
     [G_4(h,R)-G_4(h,R+1)]\right|\le C R^3/N .                      \tag{11}
$$

Integrate the momentum in the second direction first. For the
other three components $q$ let $\omega\ge0$ satisfy
$2\cosh\omega=2+4\sum_{\nu\ \mathrm{transverse\ axes}}
 \sin^2(q_\nu/2)$. Summing the geometric Fourier series of the
one-dimensional inverse gives $e^{-R\omega}/(2\sinh\omega)$
away from $q=0$. The forward subtraction multiplies by
$1-e^{-\omega}$, so

$$
 G_4(h,R)-G_4(h,R+1)
 =\int_{[-\pi,\pi]^3}
 e^{ihq_1}\frac{e^{-R\omega}}{1+e^\omega}\frac{d^3q}{(2\pi)^3}.
$$

On this cube $\omega\ge c |q|$ and
$|\omega-|q||\le C|q|^3$ by Taylor expansion near zero and
compactness elsewhere. Replacing the integrand after its phase
by $e^{-R|q|}/2$ costs at most
$C e^{-c R|q|}(|q|+R|q|^3)$ pointwise. Extension of the latter
radial integral to $\mathbb R^3$ costs an exponentially small tail.
Integration in polar coordinates gives, uniformly in $h$,

$$
 \left|G_4(h,R)-G_4(h,R+1)
       -\frac{R}{2\pi^2(R^2+h^2)^2}\right|\le C R^{-4}.
$$

Indeed the radial expression is
$(4\pi^2 h)^{-1}\int_0^\infty s e^{-Rs}\sin(hs)\,ds$,
with the continuous value at zero. The integral is
$2Rh/(R^2+h^2)^2$. Using (11) and the Riemann sum on $[-1,1]$
with mesh $1/R$ yields

$$
 \left|R^2\Delta_l\Delta_t\mu_{R,R}
 -\frac3{\pi^2}\int_{-1}^1\frac{dy}{(1+y^2)^2}\right|\le C/R,
 \qquad
 \int_{-1}^1\frac{dy}{(1+y^2)^2}
 =\left[\frac{y}{2(1+y^2)}+\frac{\arctan y}{2}\right]_{-1}^1
 =\frac{2+\pi}{4}.                                                   \tag{12}
$$

By (5) and (9) each mean tends to one and
$|-\beta\log\langle W_{l,t}\rangle-\mu_{l,t}|
 \le C(R^{5/2}\sqrt\eta+R^2/\beta)$.
Multiplication of the mixed difference by $R^2$ costs an error
bounded by $C(R^{9/2}\sqrt\eta+R^4/\beta)\le C'/R$ since $L$
is bounded above and below by fixed multiples of $R^{12}$.
Equation (12) proves (1).

## 5. One prescribed reading for two locally invertible measurements

Write $f(u)=3(2+\pi)/(4\pi^2 u)$ for the leading function in (1).
At the [one-loop subtraction slope](../overlap_adjoint_20261205/ward_root_near_physical_coupling.md)
$u_0=3/\pi^2$ one has

$$
 f(u_0)=(2+\pi)/4,\qquad D_*=-f'(u_0)=\pi^2(2+\pi)/12 .
$$

Here $D_*$ denotes this fixed slope magnitude. At each cutoff
choose **any** Wilson mass $|m_N|\le M_0/\log N$ with $M_0$ fixed,
and hold it fixed while varying $u$. The comparison applies with
a larger fixed $M$ on a neighborhood of $u_0$. Keep mass zero
on overlap. For every sufficiently large $N$ there is a *single*
real target $y_N$ in
$(f(u_0)+R^{-1/2},f(u_0)+2R^{-1/2})$
with separate solutions on both routes satisfying

$$
 H_N(u_N)=y_N,\qquad
 0<u_0-u_N<3R^{-1/2}/D_*,\qquad H_N'(u_N)<-D_*/12 .                \tag{13}
$$

Here only vacuum expectations enter. The overlap solution can
simultaneously satisfy the original two-column Ward condition
$\delta_N(0)\ne0$, $\mathfrak m_N(0)=0$.
In fact the set of such common targets has Lebesgue measure at
least $R^{-1/2}/2$.

To prove it use $d_N=R^{-1/2}$ and the interval
$I_N=[u_0-3d_N/D_*,u_0]$. The endpoint values strictly bracket
the entire target interval on each route by (1) and Taylor's
formula, since the error is at most $C d_N^2$. Each reading is
real analytic on a neighborhood of this interval by compact
integration, strict positivity of the original partition, and
positivity of the four means. The image of the subset where
$|H_N'|\le D_*/12$ has length at most
$(D_*/12)|I_N|=d_N/4$ on each route. This follows by summing
the variations on monotonicity intervals, or from the one-dimensional
area formula. Discard both images.

At $6\mid N$ the [compact residue result](../overlap_adjoint_20261205/ward_mass_compact_residue.md)
and [Ward perturbation theorem](../overlap_adjoint_20261205/ward_root_near_physical_coupling.md)
give two entire nonidentically zero undivided readings in the
overlap determinant $\delta_N(0)=-c_{2,N}(0)\tau_{1,N}(0)$.
The target values at their zeros on this compact interval are a
finite set. Discard those also. The remaining length is at least
$d_N/2$. At the first crossing of each remaining value, the
derivative must be negative by the direction of crossing and
the exclusion of zero slopes. This proves (13) with the stated
overlap Ward fit. By continuity there is a neighborhood of the
chosen reading in which each selected inverse has derivative
bounded by $24/D_*$. The proof does not give a cutoff-independent
neighborhood size.

This calibration cancels the separate side terms of the four
log expectations. The logarithmic bare slope follows from a
short-distance measurement. At fixed physical box side the
measured length in physical units tends to zero. The same
calculation does not give the coupling at fixed positive physical
length, a Wilson critical Ward zero, control of all source words
on (8), or the required recursion of the generated interactions.
C14, C16 and C18 remain open to further estimates at their existing
partial grades.

Signed by OpenAI Codex GPT-6, /root, under Li Botao.
