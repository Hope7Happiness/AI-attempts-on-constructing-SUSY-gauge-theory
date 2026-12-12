# Separated overlap sources from a shrinking spectral band, with every zero-mode coefficient

Li Botao (李博滔), operator. ChatGPT GPT-6 /root, internal AI author.
Issue #305, overlap-adjoint-20261205, C14 and D01–D02.
Input b269cb361075db617fe1ebf15dbb9d66de2fc45b.
Here the original massless **interacting** overlap measure is used
at any coupling where it is defined, in particular on its actual
logarithmic sequence. There is no flat-link or Gaussian comparison
of gauge integrals. The spinor is never replaced by a valence field.
The result isolates the remaining weighted infrared estimate. It
does not bound that estimate by assumption.

## 1. A finite formula valid on the kernel strata

Let $D$ denote the original half overlap, $C$ its Majorana charge
matrix, and use the positive Berezin exponent and orientation of
[the measure §§1–3](../../overlap_adjoint_20261205/measure_and_chiral.md).
The gauge law includes the collar, all holonomies and the original
temporal spin seam. From [the November definition and sign square,
lines 52–64](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L52-L64),
$V=1-2D$ is unitary since it is minus the product of two unitary
involutions. Thus $D$ is normal, $D^TC=CD$ and $C^2=-1$.
Spectral functions below are finite matrix functions on this normal
operator. In particular $|D|=(D^\dagger D)^{1/2}$. Transposition
through $C$ extends to all scalar spectral functions by interpolation
on the distinct eigenvalues. No complex conjugation occurs in that
transposition.

Take $0<h\le1$, integers $\ell\ge2$ and $r\ge0$. For this calculation set
\[
 R=\left(\ell^{-1}\sum_{j=0}^{\ell-1}V^j\right)^r,\quad
 S=R\,1_{\{|D|\le h\}},\quad
 K=\frac{1-R^2}{D}+\frac{R^2}{D}\,1_{\{|D|>h\}} .                 \tag{1}
\]
The first fraction is a polynomial, including at zero. The second
is defined to be zero below or at $h$. These are internal spectral
weights only, and $S^2$ is the actual square. The $r=0$ convention
is $R=1$. In particular $S=1$ on all zero modes and $\|S\|\le1$.

Write $I_U(f_1,\ldots,f_{2k})$ for the **undivided** ordered Berezin
coefficient on one gauge field with rows $f_i$ acting on $\lambda$.
The empty list is the original Pfaffian with its orientation.
Then exactly
\[
 I_U(f_1,\ldots,f_{2k})
 =\sum_M \operatorname{sgn}(M)
     \prod_{(i,j)\in M}(f_i K C f_j^T)\,
       I_U((f_i S)_{i\notin M}).                              \tag{2}
\]
Sum over all partial matchings, each pair in increasing order,
with the sign of moving the indicated pairs to the front and
leaving the other slots ordered. The notation $i\notin M$ means
an unmatched index. The empty matching is retained. The same
formula holds with extra ordered scalar coefficients of the gauge
field multiplying the entire expression.

Indeed on invertible backgrounds the ordered covariance
$-(CD)^{-1}=D^{-1}C$ splits as
\[
 D^{-1}C=K C+S D^{-1}C S^T ,
\]
since $C S^T=S C$ and $1-DK=S^2$. Expanding the ordered Pfaffian
gives (2), because the remaining matching sum is precisely the
undivided residual word after restoring the common vacuum.
For a singular $D$ keep $S$ fixed and replace $D$ in the exponential
by $D+\epsilon$ with $\epsilon>0$. This remains skew after multiplication
by $C$ and invertible since $\operatorname{Re}D\ge0$. Use
$(1-S^2)/(D+\epsilon)$ for $K$ in this algebraic argument.
The limit of that quotient is (1) off zero and zero on the kernel.
At first this gives (2) with $K$ **zero** on the kernel.
To see why the polynomial value in (1) is allowed, instead set
$H=(1-R)/D+(R/D)1_{\{|D|>h\}}$ with its polynomial value at zero,
and use
\[
 S_\epsilon=1-(D+\epsilon)H,\qquad
 \frac{1-S_\epsilon^2}{D+\epsilon}=2H-(D+\epsilon)H^2 .
\]
The right side tends to (1) everywhere, because
$2(1-R)/D-D((1-R)/D)^2=(1-R^2)/D$ as a polynomial.
Every undivided coefficient is continuous in both the rows and the
quadratic matrix. Thus both conventions give the same full identity.
Use the polynomial convention for the distance bound. In particular
the residual integral contains every saturation contribution even
if the vacuum is identically zero on a sector. Never differentiate
a sharp spectral projector with respect to a link in this argument.

## 2. Physical resolution, without a distance assumption

Take $r=0$, fine spacing $a$, $h=a\Lambda\le1$ with $\Lambda>0$
fixed in physical units. For the
[ordinary physical rows](../../overlap_adjoint_20261205/physical_valence_rows.md)
$\|f_i\|_2=a^{1/2}M_i$, where $M_i^2=a^4\sum_x|f_i^{\rm test}(ax)|^2$
for a row $a^{5/2}f_i^{\rm test}(ax)$ with unitary dressing. The
same inequality suffices for any other rows. Every deleted pair
costs at most $M_i M_j/\Lambda$ uniformly, with **no** power of the
total volume. At this setting the residual rows of (2) use only
$|D|\le a\Lambda$.

For example normalize all $M_i\le1$ and let $L_{2j}$ be a common upper
bound on the absolute gauge integrals of all sublists of $2j$ such
projected rows divided by the original gauge-integrated vacuum.
Here the absolute value is on the entire undivided coefficient,
not on an individual eigenfunction expansion or a power of the
bare inverse. Take $L_0=1$ by positivity of the overlap vacuum.
One can keep a fixed gauge spectator of modulus at most one.
With $d\nu$ the original bosonic weight including Haar and $Z_0$
the original massless partition,
\[
 \frac{\int |I_U(f_1,\ldots,f_{2k})|\,d\nu}{Z_0}
 \le\sum_{j=0}^{k}
     \frac{(2k)!}{(2j)!\,2^{k-j}(k-j)!}\,
                  \Lambda^{-(k-j)}L_{2j}.                      \tag{3}
\]
The factor chooses the $2j$ survivors and pairs the others.
This is a triangular sufficiency criterion at a **fixed physical
spectral width** through all degrees. It works also for absolute
weights on the residual sublists if the very same weight is
used on the left and the corresponding weighted $L_0$ is retained.
If the input family allows arbitrary gauge-dependent rows with
that counting norm, it is closed under the orthogonal projection,
so a uniform bound on the unrestricted class also implies the
low-band bound. No reverse implication for a locality-restricted
dictionary is presumed. The estimate is not uniform in a subsequent
$\Lambda\downarrow0$ limit. The local current contains additional
curvature weights and cannot be inserted into (3) as a unit test.

## 3. Exponential separation with genuine compact spectral support

A sharp projector alone need not be spatially local. The weight $R$
in (1) lets us put the residual **entirely** below $h$ and make the
removed kernel small across two distant supports. Let $d$ be their
minimum torus graph distance in lattice steps. Put
$\alpha=1/8192$, $B=2^{96}$. Uniformly in admitted links, including
the thermal wrap, for any such two sets $X,Y$ we have
\[
 \|1_X V^j 1_Y\|\le B^j e^{-\alpha d}\quad(j\ge0).                \tag{4}
\]
To check constants use [the original range polynomial (33)–(34)](../../overlap_adjoint_20261205/sources20_temporal_forms.md).
For sites at distance $u\ge4$ choose $k=\lfloor(u-2)/2\rfloor$.
The approximant of range $1+2k$ has zero entry there. The spin-color
block norm is bounded by
$1024(1023/1024)^k\le4096e^{-u/4096}$ for $V$. For $u<4$ use
unitarity. There are at most $(2u+1)^4$ sites in a shell.
Both absolute block row and column sums with weight $e^{\alpha u}$
are bounded by
\[
 2^{12}16\sum_{u\ge0}(u+1)^4 e^{-u/8192}
 \le 2^{16}24(1-e^{-1/8192})^{-5}
 \le 2^{16}24\,2^{70}<B.
\]
Here $(u+1)^4\le24\binom{u+4}4$, and $1-e^{-x}\ge x/2$ for
$0\le x\le1$. Multiply weighted matrices using the triangle
inequality of distance and apply the row-column norm bound
after restriction. This proves (4) without counting the supports.

Take $\ell=\lceil2/h\rceil$, $r=\lfloor\alpha d h/(8\log B)\rfloor$
and $m=2r(\ell-1)$, a polynomial degree unrelated to the bare mass.
For a scalar eigenvalue $v$ of $V$,
\[
 \left|\frac{1-v^\ell}{\ell(1-v)}\right|
       \le\frac1{\ell |D|}\le\tfrac12\quad (|D|>h).
\]
In this scalar formula $|D|$ denotes $|1-v|/2$.
Hence the second term of $K$ has norm at most $4^{-r}/h$.
Write $R^2=\sum_{j=0}^m p_j V^j$ with $p_j\ge0$, $\sum p_j=1$.
The first term of $K$ is
$2\sum_j p_j\sum_{i=0}^{j-1}V^i$ and $m\log B\le\alpha d/2$.
Thus
\[
 \|K\|\le 2m+4^{-r}/h,\qquad
 \|1_X K C 1_Y\|\le
         2m e^{-\alpha d/2}+4^{-r}/h .                         \tag{5}
\]
The charge matrix acts at one site. This estimate is uniform even
at exact kernel crossings, without continuity of the projector.

## 4. Consequences for the actual physical two-current reading

For two separated rows of norm at most one, integrate (2). The
deleted pair multiplies the nonnegative vacuum and hence has
normalized magnitude bounded by (5). For an arbitrary sum of such
pairs with gauge-dependent coefficients of total supremum cost
$A_N$, the error on keeping **only**
$I_U(f_1 S,f_2 S)$ in that sum is at most
\[
 A_N(2m e^{-\alpha d/2}+4^{-r}/h).                             \tag{6}
\]
No absolute integral estimate of a lower nonempty minor is needed.
Take the full clover-spinor currents, including their engineering
powers and compact tests on disjoint supports. Expansion in site,
spin and color components gives such a sum. With inverse spacing
$n$, $g=2/\sqrt\beta$, $A_N\le C_f n^7\beta$ since the clover is
bounded on the compact gauge group and site quadrature over compact
supports costs a constant. The same argument includes finite
polynomial rescalings and fixed differences. Take $d\ge c_0 n$,
$\beta\le C\log n$ and $h=(\log n)^2/n$ for large $n$. Then $r$
grows at least as a positive constant times $(\log n)^2$ minus one,
$m\le\alpha d/(2\log B)$, and (6) tends to zero faster than any
fixed inverse power of $n$. If only a minimum separation is known,
use its lower bound in choosing $r$ and $m$.

Equivalently at fixed physical separation one may take
$h=A\log n/n$ for any one target power. If $A_N\le C n^p$,
the second error is bounded by
\[
 \frac{4C}{A\log n}\,
  n^{p+1-A\alpha c_0\log(4)/(8\log B)}.
\]
For a desired $n^{-q}$ bound take
$A>8\log B\,(p+1+q)/(\alpha c_0\log4)$.
Consequently a separated reading of the actual massless opposite
Weyl pair or the supercurrent and its conjugate has a finite limit
**if and only if** the displayed weighted low-band reading has that
limit. Their cluster values agree even if there is no convergence.
A nonzero limit requires precisely such a signed contribution.
This gives the high-band cancellation at physical distances under
the actual gauge integral. It is a smooth-weighted separation, not
a bound on the sum of absolute sharp high-band contributions.
In particular actual data on this infrared window would test the
spectral input to [the charge criterion](charges/README.md) only
after the continuum and volume limits there. A bare Dirac eigenvalue
is not identified with a Hamiltonian energy.

More generally let two separated clusters both be odd, with total
degree $2k$. Every term of (2) either leaves a projected row on each
side or has a cross pair. In fact having no cross pair leaves an odd
number of projected rows on both sides. For unit rows a term with
$j\ge1$ deleted pairs and a specified cross pair costs at most
\[
 (2m e^{-\alpha d/2}+4^{-r}/h)
 (2m+4^{-r}/h)^{j-1}
 \frac{\int|I_U((f_i S)_{i\notin M})|\,d\nu}{Z_0}.
\]
Multiply by at most $j(2k)!/[(2k-2j)!2^j j!]$ and the maximum
over residual lists to bound their sum. Thus at the squared-log
window polynomial bounds on **lower degrees** alone suffice to
discard cross-pair errors for each new degree. This last implication
is conditional for $k>1$. It supplies no such bound for the
unknown residual list. In particular four ordinary rows can
saturate a charged sector invisible to the vacuum. This is the
specific remaining C14 obstruction, not an error term in (2).

## 5. Uniform physical spectral tails for ordinary gluino rows

The logarithmic enlargement in §4 pays for growing local current
weights. There is a stronger fixed-resolution conclusion for the
ordinary smeared rows of §2, including unitary dressings and bounded
gauge spectators. Let the two supports have fixed minimum physical
gap $\rho>0$, so $d\ge\rho/a$. Take $h=a\Lambda\le1$ and
$r=\lfloor\alpha\rho\Lambda/(8\log B)\rfloor$, using the lower
bound on the distance. If $I_{\rm low}$ is the normalized reading
of the two surviving rows in (2), and $I$ that of the full pair,
then with $M_1,M_2\le1$ and a gauge spectator of modulus at most one,
\[
 |I-I_{\rm low}|
 \le \frac{\alpha\rho}{\log B}\,e^{-\alpha\rho/(2a)}
       +\frac4\Lambda
          \exp\!\left[-\frac{\alpha\log4}{8\log B}\rho\Lambda\right].        \tag{7}
\]
Indeed $2a m\le\alpha\rho/\log B$ by the chosen degree and each
pair contains two factors $\sqrt a$. For any $\Lambda\ge1$ the
first exponential is bounded by $e^{-\alpha\rho\Lambda/2}$ over
**every** cutoff with $a\Lambda\le1$. Therefore the supremum of
the difference over those cutoffs and all volumes tends to zero
exponentially as $\Lambda\to\infty$. This result has no power
of $N$ and does not assume bounds on pointwise gluino moments.

In particular for any unbounded increasing list of fixed physical
widths $\Lambda_j$, the difference of two low readings at two
widths is bounded by the sum of the two right sides of (7) on the
common tail. If the low readings converge at each $\Lambda_j$
along a given cutoff and volume sequence, these limits are Cauchy,
and the original reading converges to their limit. More generally,
it suffices that the limiting oscillation at width $\Lambda_j$
tends to zero with $j$, where oscillation is the limit of the
supremum of absolute differences on tails of the sequence. Necessity
follows from the same estimate and convergence of the original
reading. This is a two-way reduction of convergence at separated
supports to the *low-window oscillation*, without interchanging
a limit of unbounded sharp resolvents. The weak rate of any single
low reading is not prescribed.

A smooth joint test with support in two separated fixed compact
boxes obeys the same conclusion with a fixed test seminorm in place
of the unit factor if the two dressings are fixed per leg and the
bounded spectator is common. Extend the test by zero to the inside
of larger rectangular boxes, multiply each Fourier mode by fixed
one-leg cutoffs supported in still separated neighborhoods and
equal to one on the slots in the support. Use the smaller gap of
these neighborhoods. The modulated rows have unchanged quadrature
norms. Integrate ten times in a largest frequency coordinate to
bound the absolute Fourier coefficients by a constant times
$(1+|k|)^{-10}$ times the maximum of test derivatives through order
ten in eight variables. Their sum is finite. Thus (7) passes by
the triangle inequality. No assumption of translation invariance
of a gauge-fixed fermion propagator is used.
