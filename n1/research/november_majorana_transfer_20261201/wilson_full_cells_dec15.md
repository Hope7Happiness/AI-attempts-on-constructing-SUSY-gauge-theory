# Signed Wilson products at the square-root scale on every integer torus

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201. Wilson–Majorana
C14 and C18 at B08, D01 and E07. Human operator Li Botao.
OpenAI Codex GPT-6 /root, analysis and exact checks.
15 December 2026, Los Angeles. Input main
**e44ad93339fb660ee185daee73dc0e9892415fd5**.

## 1. The products

Use [the closed cell bound (1)–(7)](wilson_cell_seminorm_dec15.md)
**88274f3741579bf313441e193abba53de222231a**
at **f15cb09b2735b75c2099e6d97a861464c05dbfcc**.
Keep its original signed Wilson–Majorana integral
$I^\eta$, all sixteen spin signs, periodic gauge
links, negative exponent and charge divisor.
Here $N$ is **any** sufficiently large integer.
Use $V=N^4$, $Z_4(N)$ with four antiperiodic signs,
$\beta=4/g^2$ with $\beta/\log N$ in a compact
positive interval, $\ell=1+\log\beta$ and

$$
 A/\sqrt\beta\le u=|m|\le1/2592,\quad
 r=\lceil u^{-1/2}\rceil,\quad
 R\ge1,\qquad \max(4r,R\ell^5)\le L\le\sqrt\beta\,\ell^{D_0},
 \qquad 8\mid L .
$$

Here $R,L$ are integers, $A$ as in the closed cell
bound, $D_0$ fixed. We allow the following factors.

* An ordinary factor is a fixed-cube polynomial of
  supremum at most one, or an entry between unit or
  smaller single-site columns of a polynomial of
  degree $1\le d\le R$ bounded by one on $[-1,1]$
  applied to a Hermitian contraction on all links.
  Use [nested cuts §1](wilson_nested_cuts_dec13.md)
  **05f36235fcc169c28191e916c1b0561a36ad7ef3**
  for the fixed fiber dimension, hopping range and
  local polynomial hypothesis on its entries. Link
  degrees in these local hypotheses are bounded by
  a fixed power of $\beta$. Count the first kind
  with $d=1$. Record each support in a cube of
  radius $r_1 d+r_0$ at its start with fixed
  $r_1,r_0$ bounding the hop and link radii.
* Also allow a factor recorded on a cube of radius
  at most $C_1 R$ with modulus bounded by a product
  of $1+\beta^a Q_i$ as in the closed cell bound.
  The small cubes of those $Q_i$ lie in its recorded
  cube. Bound their multiplicity per center over
  the **entire list** by a fixed constant. On first
  expansion the factor must be a linear combination
  of products of at most $C_1$ ordinary factors,
  with sum of absolute coefficients at most
  $\beta^{C_1}$. All their recorded cubes must
  lie inside the parent. The fixed constants can
  be increased before selecting $T$ in the closed
  cell bound. The product majorant may be empty.
* In addition allow $p$ entries of unitary gauge
  transport of total length $\Lambda$, with bounded
  fixed dimensions, endpoints of norm at most one
  and possible fixed intervening unitary matrices,
  as in [the path proof §2](wilson_shrinking_mass_dec13.md)
  **7d138650ae1835598e391ad8628442637ecbe4b9**.
  Count repeated traversals and allow turns.

Let $P$ be their product, $k$ counting the first
two kinds together. For $h$ ordered deterministic
unit or smaller site rows and every fixed $\epsilon>0$
we prove, uniformly over lists and lengths,

$$
 \boxed{\displaystyle
 \frac1{Z_4(N)}
  \left|I^\eta\!\left[P\prod_{j=1}^h\lambda(v_j)\right]\right|
      \le (C\sqrt\beta)^h\exp[\epsilon k+C(p+\Lambda/L)].}          \tag{1}
$$

We first incur a surface error for an irregular
grid. We will use it only for a nonempty word
after a separate sequence of random reflections.

## 2. One long interval and the surface error

Partition each axis at sites into intervals of
$L$ bonds with possibly **one** longer interval
$L+v$ where $0<v<L$. For zero remainder take
only ordinary intervals. Each interval is closed
as in the closed cell bound. A product cell $B$
has a scalar $F_B$ satisfying exactly the majorant
there, on the actual cell. Write $k_{\rm c}$ for
the number of active cells, meaning a nonconstant
or specified scalar in place of the empty cell.
Then

$$
 \frac1{Z_4(N)}
 \left|I^\eta\left[\prod_{B\ {\rm cells}}F_B
                          \prod_{j=1}^h\lambda(v_j)\right]\right|
 \le (C\sqrt\beta)^h\exp[\beta^{-20} k_{\rm c}+C N^3L\ell].           \tag{2}
$$

Use precisely the slab construction in closed
cell §2. In a direction with interval lengths $b$,
trace Hölder uses exponents $N/b$, whose reciprocals
sum to one. For each slab operator $A_b$ bound its
Schatten norm by the one of the largest even
integer order below or equal to that exponent,

$$
   n_b=2\lfloor N/(2b)\rfloor,\qquad
   \|A_b\|_{N/b}\le\|A_b\|_{n_b}
              =(\operatorname{Tr}(A_b^*A_b)^{n_b/2})^{1/n_b}.
$$

This is the monotonicity of sequence norms of
singular values. Thus the power $1/n_b$ now
refers to an integral on an axis of length $b n_b$,
between $N-2b$ and $N$. All previously untreated
axes still have length $N$. The intermediate
rectangular integrals use exactly the gauge action,
seam conversions and normalization per site
of the [rectangular transfer and surface bound (1)–(2)](../joint65_20261211/signed_surface_dec12.md)
**57d14e93a5474be5fd5cf7591344fdd4e6ce8c2f**.
In particular any common per-slice normalization
is included in the slab. All exponents are applied
to the **unnormalized** integrals here.

As in closed cell §2, expand and take the largest
term at each choice of spin basis before applying
trace Hölder. The powers cease to be probabilities,
but each retained row is now counted $n_b$ times
with exponent $1/n_b$. The sum of the terminal
row counts multiplied by their powers is exactly
$h$, and the total log price for basis changes
is at most $2h\log 12$. Indeed before repetition
the slab lists partition the current rows,
including the two ordered lists on a shared slice.
At a zero factor the bound already holds.

After four axes the logarithmic contributions are
indexed by the initial cells, with powers the
products of the four reciprocals. Each repeated
array has alternating reflected copies from a
single initial cell and antiperiodic signs on all
axes. If the four lengths are all $L$, the resulting
torus has equal sides $N'=Ln_L$ divisible by eight.
There are $n_L^4$ cells, with exponent $1/n_L^4$.
Apply closed cell (1) to the repeated word,
allowing arbitrary positions of the rows on it.
The constants apply uniformly since $\beta/\log N'$
stays in a compact positive interval. Each such
initial cell costs at most $\beta^{-20}$ in log
if active and zero otherwise, besides the rows
and its share of the partition.

For all other arrays we can use a crude bound on
the unnormalized modulus by $\exp(CV\ell)$. There
are at most $CV$ exceptional polynomial slots by
the fixed multiplicity and shared vertices, each
costing at most $1+\beta^a$. The gauge weight is
at most one and the Haar volume one. The absolute
undivided fermion coefficient of any number of
unit site rows is at most $9^{6V}$ by exterior
compression, using the stencil norm below nine
and the unit charge divisor. The bound includes
singular fields. In a single axis the sum of
the reciprocals $1/n_b$ is at most $1+C L/N$
because $b\le2L$. The possible longer interval
has weight at most $C L/N$. Thus all arrays with
any longer interval cost at most $C N^3 L\ell$
in the logarithm.

If there are $j$ intervals of length $L$ in
one axis, the regular-array partition contribution
after division by the original partition is

$$
 \left(\frac{j}{n_L}\right)^4\log Z_4(N')-\log Z_4(N).
$$

The ratio $j/n_L$ differs from one by at most
$C L/N$. The cited surface bound (1) and
[spin comparison (1)](wilson_signed_pressure_dec12.md)
**893f67f7d8ca929e450324d9ac63a467876355fd**
give a common log density up to $C/N$, at the
same $\beta,m$, of magnitude at most $C\ell$
by the pure comparison (2) there in the surface
proof. The displayed difference is bounded in
modulus by $C N^3 L\ell$. This finishes (2).

## 3. Cutting into the common grid without a quadratic degree cost

We apply (2) after putting all the scalar factors
inside cells. We need estimates also for later
products generated by a half-space reflection.
Use the support count $D$ equal to the sum of
the ordinary degrees plus $C_2 R$ per intact
factor of the second kind with $C_2\ge C_1+1$.
An elementary single-link entry of a unitary
representation of dimension bounded by a fixed
power of $\beta$ has count $1/B_0$, where $B_0$
bounds the number of links of a degree-one cube.
These entries have modulus at most one. They
include those from the Haar expansion in nested
cuts §2. This count cannot increase in a scalar
split. The path length is counted separately.

In each axis choose a common translation of
**all** its grid planes. Here is the version of
[the separated bands (4)](wilson_inner_propagation_dec15.md)
**580ce258c6600b0fe9d6e758fd974064726990ad**
needed for this grid. Let $j_0$ be least with
$2^{j_0}\ge R$, and put
$W_j=B_1(j+1)2^j$ for $0\le j\le j_0$, with
$B_1$ a sufficiently large fixed integer.
The top band contains $W_{j_0}$ consecutive
possible translations, starting uniformly modulo
$N$. Its width is $O(R\ell)=o(L)$. From level
$j>0$ descend to the first or last $W_{j-1}$
translations with equal probabilities. At level
zero draw a uniform singleton. Every band's
location has uniform translation marginal.

An ordinary degree $d$ enters at the least level
with $2^j\ge d$. An intact second-kind factor
enters at $j_0$. If the recorded cube cannot meet
a grid plane at any translation of the current
band, leave it intact for this axis. On a possible
hit at positive level split an ordinary degree
greater than one by the binary expansion of
nested cuts (2). There are at most two children
per term with degrees at most $2^{j-1}$ and
sum at most the parent degree. This follows by
expanding in first-kind Chebyshev polynomials,
splitting into the two half degrees and inserting
intermediate coordinates. The number of such
coordinates per split is bounded by $C(1+d)^4$
by the hop range. The log of the absolute
coefficient sum costs at most $C\ell$. Keep
degree one through that step. On the first hit
of a second-kind factor first apply its assumed
expansion and immediately split the resulting
ordinary factors at that same level. This costs
$C\ell$ and gives at most $2C_1$ children. At
level zero test the actual singleton and use
the fixed-cube Haar expansion of nested cuts §2
on a hit, including the first expansion if needed.
Each elementary link is assigned whole at a site
plane. All recorded child cubes lie in the parent.

At each level use linearity and take a term
maximizing the **uncut** integral in modulus
after charging the absolute coefficient sum,
before drawing the next independent bit. Other
factors, including any waiting to enter, remain
in that integral. The first test of an initial
degree therefore has its uniform marginal. Its
hit probability is at most $C d\ell/L$, or
$C R\ell/L$ for an intact second-kind factor,
by the number of planes. For a child at the
next level only one family of translated planes
can reach it in the parent band since the original
planes are at distance at least $L$. The interval
of possible hits has diameter at most
$2r_1 2^{j-1}+2r_0+2$. It cannot intersect both
next bands since

$$
                W_j-2W_{j-1}=B_1 2^j
                            >2r_1 2^{j-1}+2r_0+2 .
$$

Consequently the conditional mean hit count from
each ordinary success is at most one, and from
the first expansion at most $C_1$. The number
of levels is at most $C\ell$. The mean log cost
is therefore at most $C D\ell^3/L$ per axis.
No conditional translation law was used for
a factor already hit at a larger level.

Previous axis assignments are preserved by the
nested supports. At a plane a tangential link
can be assigned to either side, consistently
with earlier axes. Choose each axis translation
independently. Split a path by inserting a color
basis between consecutive links assigned to
different slabs. At least one of them then meets
a grid plane. Each visited link has probability
at most $C/L$ of meeting a plane, so the mean log
price is at most $C\Lambda/L$ and the expected
number of subpaths at most $p+C\Lambda/L$.
This uses the path proof §2 also for paths with
turns and deterministic intervening matrices.
No link is bisected in this grid operation.

Each surviving intact second-kind factor is
inside one cell with all its exceptional factors.
Products in that cell meet the majorant hypothesis,
since first expansion removes the original
exceptional list of that occurrence. There are
at most $C D$ ordinary, intact and elementary
factors altogether. Taking mean logs in (2)
and adding the costs bounds the log modulus
in $Z_4(N)$ units by

$$
 h\log(C\sqrt\beta)+C D\ell^3/L+C\Lambda/L
       +C\beta^{-20}(D+p+\Lambda/L)+C N^3 L\ell .                    \tag{3}
$$

The bound is valid with the extra elementary
entries just specified and for arbitrary orders
of the original site rows.

## 4. Paying the surface error only on a nonempty reflection word

Before applying (3) make $\lceil N/L\rceil$
random half-space reflections per axis with
[coherent gluing §§3–4](wilson_random_reflections_dec12.md)
**18bf06f1fc5107f8d4afac954b0e5d38fa4f3ac8**.
These are the two opposite mirrors on the
continuous circle, the first at a bond midpoint.
There is a shared slice for odd $N$.
Use the same bands as in §3 for this translation,
now with just the two mirrors. The first hit
probabilities change to $C d\ell/N$ and $C R\ell/N$.
The child argument uses distance $N/2$ in place
of $L$. At the actual cut pay also $C\ell$ on
a bisected elementary link, with probability at
most $2/N$ per existing occurrence. For the two
retained copies of a half link change variables
to their product with one inverted and an auxiliary
Haar variable as in nested cuts §2. At fixed
auxiliary variable one copy is constant and the
other is a single entry with a unitary absorbed
in an endpoint. Take the supremum over this
variable after the triangle inequality, using
the same variable on the entire bond.

Only after choosing the term maximizing the
product of the two reflected norms choose the
fair side. An unbisected elementary factor occurs
twice or zero times. A bisected elementary factor
requires at most one new occurrence in either
choice. Thus $D$ has nonincreasing conditional
mean including elementary and ordinary splits.
Intact second-kind cubes miss the mirrors and
are reflected entirely into disjoint interiors,
preserving the multiplicity assumption for their
exceptional lists. Reflection acts by substitution
and conjugation on the full recorded local functions.
A reflected Hermitian contraction remains such
by reflecting the stencil and coordinate labels.
Mean row count is preserved with basis change
cost $Ch$ over all axes. Use the crossing-link
version of the path proof §2. Mean total length
does not increase, and each split has bounded
log cost and adds a bounded number of fragments.
Their mean total count at the end is at most
$p+C\Lambda/L$, since the sum of the conditional
mean split counts is at most $C\Lambda/L$.
Thus the total mean log cost of these preliminary
operations is at most $C(kR\ell^3/L+h+\Lambda/L)$.

The final integral is all-antiperiodic. Use (3)
only when at least one insertion remains. For
the empty word the normalized value is one.
With the original counts, by coherent gluing
(6)–(7) and the path covering in the path proof,

$$
     \Pr(\text{nonempty})\le
          C(k+h+p+\Lambda/L)L^4/N^4 .                               \tag{4}
$$

Indeed every retained copy lies over an initial
footprint under the successive folds, including
the midpoint of a bisected bond. The image arc
on each axis has mean length at most $8+32L$,
uniformly translated. The axes are independent
since the final mirror translations and side
draws are independent of previous steps. Each
initial cube has radius $O(L)$, and each path
of length $l$ is covered by at most $1+l/L$
cubes of radius $2L+2$ by splitting its list
of links into segments. This proves (4) regardless
of maximizations in the expansions.

The last term of (3) consequently costs at most

$$
       C(k+h+p+\Lambda/L)\frac{L^5\ell}{N}
                              =o(1)(k+h+p+\Lambda/L) .
$$

All other costs use mean $D\le C kR$, the mean
row and path counts and the mean length bound.
Since $R\ell^3/L\le\ell^{-2}$ and $R\beta^{-20}$
tends to zero, the total fits (1) for every
fixed $\epsilon>0$ eventually. This separates
the price of the irregular grid from the
large-cell pressure estimate.

[Exact checks](check_wilson_full_cells_dec15.py)
test the rounded slab exponents, row accounting,
translated planes, split supports and surface cost.
The result is a bound for integrated products.
It does not compare the absolute and signed
partitions by a cutoff-independent constant.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
