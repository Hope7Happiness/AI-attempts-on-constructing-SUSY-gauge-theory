# Cutting the Wilson curvature polynomial at surface cost

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201. Wilson–Majorana
C14 and C18 at B08, D01 and E07. Human operator Li Botao.
OpenAI Codex GPT-6 /root, analysis and exact checks.
16 December 2026, UTC. Input main
**663477021a165941173251130af3282fbbb93757**.

## 1. The improved length requirement

Use [the sparse shift §§1–6](wilson_curvature_penalty_dec16.md)
**0149a5a228fe3bacfc55431c344ca658182f1994**
and [transfer (1)–(7)](wilson_curvature_transfer_dec16.md)
**0c2f0a95bdbad4add0bd7bc2590b94cad53e838c**
at **b9f68bb59aea0d4fb7a985ed37963a4fff49c24f**.
In the latter notation $\beta=4/g^2$ with
$\beta/\log N$ in a compact positive interval,
$V=N^4$, $\ell=1+\log\beta$, $m=\pm u$ with $u>0$,
$H=2^{\lfloor(\log_2\beta)/9\rfloor}$,
$L_a=2^{\lceil(\log_2\beta)/3\rceil}$ and
$\rho=u\beta^{-1-1/2000}$. Use all integer sides
$N$ sufficiently large. For the shift's degree
cap $R$, power $s$ of two and integer $L$ in bonds
require

$$
 \begin{gathered}
  \beta u^2\le C_*,\quad
  \beta u^2 H\ge K_0\ell,\quad \beta u^2s^4\ge K_1\ell,\quad
  1\le s\le\beta^{1/32},\\
        L_a\mid L,\qquad R s^3\ell^5\le L,\qquad
                              \rho L^4=o(\beta).                   \tag{1}
 \end{gathered}
$$

Keep the fixed constants, thresholds and overlap
requirements in transfer §5. In the signed
Wilson–Majorana integral $I^\eta$ retain periodic
gauge links, every real spin seam, the negative
exponent and original charge divisor. Use $Z_4(m)$
for the all-antiperiodic vacuum. Use the external
product $P$ of $k$ ordinary **fixed link radius**
factors and $p$ transport entries of total length
$\Lambda$ in [full cells §1](wilson_full_cells_dec15.md)
**fb43f6125c0b54d4362ebb291d9676814ad0f26f**,
with ordinary degrees up to $R$ and fixed stencil
link radii even when degrees grow. Use the shift's
additional factors $F_i$ including any allowed
endpoint polynomials, with prices $b_i$ in its §6.
Then for every $\epsilon>0$ and $h$ ordered unit
or smaller deterministic site rows,

$$
 \boxed{\displaystyle
 \frac{1}{Z_4(m)}\left|I^\eta\left[
       P\prod_{i\ {\rm additional}} F_i
           \prod_{j=1}^h\lambda(v_j)\right]\right|
     \le e^{\epsilon k+C(p+\Lambda/L)} (C\sqrt\beta)^h
                      \prod_{i\ {\rm additional}}(2 b_i).}          \tag{2}
$$

Transfer used $R s^4\ell^5\le L$. We improve
the power only for the indicated link dependence.
The degree of a polynomial in the link coordinates
can still be a fixed power of $\beta$.

## 2. A bounded decomposition on two sets of links

At a plane in a lifted cube partition its original
links into sets with assignments $x,y$ respectively.
Suppose a polynomial $F(x,y)$ bounded by one in
modulus is a sum of at most $D$ products of a
polynomial on each side. Coefficients in this
description can have arbitrary magnitudes. Then
one has

$$
          F(x,y)=\sum_{\substack{1\le j\le d\\
                    {\rm independent\ sections}}}
                           A_j(x) B_j(y),\qquad d\le D,
             \qquad |A_j|,|B_j|\le1 .                              \tag{3}
$$

The degrees on each side are at most the corresponding
degrees of $F$. To prove this, take the dimension
$d$ of the span of $F(\cdot,y)$ over complex numbers.
It is at most $D$. Omit a zero function. Choose
$x_i,y_j$ maximizing $|\det(F(x_i,y_j))|$ over
the two products of compact link spaces. It is
positive since independent sections admit independent
evaluations, by taking the span of their value vectors.
Use $A_j(x)=F(x,y_j)$. For $B_j(y)$ use the ratio of
the determinant with column $j$ replaced by
$(F(x_i,y))_i$ to the maximizing determinant.
The maximum bounds its modulus by one. Cramer's
rule proves (3) first on the evaluations and hence
on the full domain by their independence. These
determinants use no divisions by field-dependent
values.

Call the least product count the rank across the
partition. This rank is subadditive under sums,
submultiplicative under products and invariant
under complex conjugation. We next bound it for
the specific Wilson polynomials.

## 3. One tree and one plane

In a lifted rectangle $Q$ of the sparse shift
there are $s$ through $8s$ sites per axis. Choose
one coordinate plane through sites or bond midpoints.
For a site plane put the shared sites on one side
in the partition, including all links tangential
to that slice. All links joining opposite vertex
sets can be put wholly on either incident side,
in the site-plane case on the side of the endpoint
off the plane. For a midpoint plane these are
precisely the links to be bisected later. The number
of joining links and the number of sites within
any fixed distance of the plane are both $O(s^3)$.
The assigned link sets are disjoint as sets of
original variables.

Take first the side containing the root of the
increasing-coordinate tree. For $E_Q$, the internal
face energy, record as functions of this side the
sum of all its internal face deficits and the link
coordinates within six layers of the cut. The
remaining variables on the opposite side together
with these functions determine $E_Q$ polynomially.
Indeed a face meeting both sides is within those
layers.

For the other statistic use
[the compressed commutator §1](wilson_curvature_moments_dec16.md)
**ec5eb99a596247421947407c622f763b7bdd33bd**.
After removing the flat seam, a summand of the
compressed matrix before Hermitian symmetrization
is the difference of represented paths, each of
length at most three, multiplied by the tree
transports to the two endpoints, with fixed spin
factors and normalization $1/v_Q$ for $v_Q$ sites.
Here the path order and common steps are kept.
Use the following additional functions on the
root side.

* Take the entries of the sum of terms of individual
  paths contained entirely on this side, with their
  tree transports. The tree path to a vertex on
  this side stays on it by coordinate monotonicity.
  The matrix dimension is twelve.
* Take the entries of all root transports to the
  sites on this side within six layers of the cut.
  Include the root-side link coordinates there as
  above, including any joining links assigned to
  this side.

There are $C s^3$ functions at most, counting real
and imaginary parts separately. A root path to any
vertex on the opposite side crosses the partition
once, so its prefix through the last root-side
site is recorded. Its suffix uses only the joining
link and opposite-side variables. A short path
meeting both sides only uses the recorded local
links and opposite-side variables. Any endpoint
on the root side of such a short path is among
the recorded sites. These observations also cover
backtracks and inversion of any link. Thus all
remaining terms are polynomials of bounded degree
in the recorded functions, with polynomial
coefficients on the other side. The same holds
after taking the Hermitian part and then
$v_Q\|\overline{\mathcal K}_Q\|_{\rm HS}^2$.
Reflections of a tree preserve the single crossing
property. The cut can also miss $Q$, in which
case its statistic has rank at most one.

In particular for the binomial filters of the
shift the degree in these functions is bounded
by a fixed power $\beta^{C_1}$, as is the actual
link degree. Expanding in monomials of the recorded
functions gives rank at most

$$
       (1+\lceil\beta^{C_1}\rceil)^{C s^3}
                             \le\exp(C' s^3\ell).                    \tag{4}
$$

This counts monomials regardless of their
coefficients. Passing to the bounded decomposition
uses (3). A polynomial on a fixed-radius cube
has rank at most $\exp(C\ell)$ directly by its
bounded number of link variables.

## 4. Matrix steps at the last level

Use the expansion of the sparse shift §6. For
a factor divided by its price the first expansion
has coefficient sum bounded by a fixed power of
$\beta$ and produces a bounded number of ordinary
factors in each term. The polynomial inverse
uses [the dilation §3](wilson_onsite_gap_dec13.md)
**89c53902ee31f6907ab494645780a8e091989663**.
Before division by a scalar its steps use only
the fixed range Hermitian dilation of
$H_m+\mathrm i(q+t1)$ for $H_m=\mathrm{chir}\,D_W^\eta(m)$,
site multiplication $q$ of the sparse shift and
integration parameter $t\ge0$. The quadratic
polynomial of this dilation there also has fixed
range. Stencil entries use only a fixed number
of additions and products of local Wilson entries,
scalar coefficients and $q_x$ at sites within a
fixed distance. For $t>\beta^2$ the separate
residual has the same property. The scalar $q_x$
uses only a fixed-radius list of faces, except at
the initial corners of the boxes of the shift.
At such a corner it includes the two rectangle
filters of §3. Corners in each reflected or
unreflected stencil are spaced at least $s$ in
maximum site distance.

Apply the binary splits of
[stopped cuts §§3–4](wilson_curvature_products_dec16.md)
**be703b1e86630894579f864860e28ca66d066f99**
down to degree $s$ as there. A surviving ordinary
factor of degree at most $s$ has link support in
a cube of radius $C s$, link degree bounded by a
fixed power of $\beta$ and supremum at most one.
We claim its rank at **any one** coordinate plane
is at most $\exp(C s^3\ell)$.

For a matrix entry expand its polynomial into powers,
then into walks through the fixed stencil and fiber.
The number of resulting products, expanding the
bounded sums inside a stencil step, is at most
$C^{s+1}$ for a sufficiently large fixed $C$.
Each product uses at most $C s$ fixed-radius
polynomials and $C s$ factors $q_x$ in this cube.
Only a bounded number of **distinct** rectangle
corners occur in one walk, by spacing. After
collecting powers at each such corner, all
occurrences at that corner are one polynomial
of fixed-power degree in the two statistics and
the local face variables. The proof of (4) applies
to that polynomial at once, also when conjugates
occur. Its power does not multiply the number of
recorded variables. Thus the rank of a product
is at most $\exp(C s\ell+C s^3\ell)$, and summing
the products proves the claim. This argument also
applies to ordinary entries with just fixed-radius
data, to a single normalized stencil entry and to
the ordinary factor $q_x$ from a potential.
It does not require a bound on the coefficients
of the power expansion. The supremum used in (3)
is that of the original ordinary factor before the
power expansion. The binary splits only use smaller
degrees of the same contraction. A reflection of
an intact factor changes its entire stencil by the
same geometric substitution, so spacing within
one walk persists.

## 5. Retaining bounded polynomials on the two sides

At the last level of a hit there is at most one
plane in the support. Apply (3) to the partition
in §3. The log price for the sum of moduli is
at most $C s^3\ell$. For a site plane the two
unit-bounded polynomials are now on the two
closed sides of the plane. The links on the shared
slice may be assigned as described in §3.

At a midpoint plane separate out the $O(s^3)$
bisected links from the two resulting polynomials
before gluing. For a polynomial of supremum at
most one use the product Haar expansion of
[nested cuts §2](wilson_nested_cuts_dec13.md)
**05f36235fcc169c28191e916c1b0561a36ad7ef3**
**only in those links**. In the orthonormal basis
each coefficient as a function of the other links
is a polynomial of supremum at most one by
Cauchy–Schwarz, with degree no larger than the
original. There are at most $\beta^{C s^3}$
terms. Converting the basis factors to unitary
entries and splitting the bisected links also
costs log at most $C s^3\ell$ since the dimension
per link is at most a fixed power of $\beta$.
Use the same auxiliary Haar variable for every
occurrence of a given bond on rejoining. As in
stopped cuts §4, after reflection each bisected
entry leaves at most one elementary entry with
a unitary endpoint change, by fixing the auxiliary
variable after the triangle inequality.

In either case each term leaves at most two
unit-bounded polynomials before the fair side is
chosen, besides $C s^3$ elementary entries. Call
each such polynomial a remaining piece. Its link
support is contained in the part of the original
cube on that side. Record the clipped rectangle,
of diameter at most $C s$. If this piece is hit
at a **later** cut, expand on all of its at most
$B_0=\lceil C_2 s^4\rceil$ links as in stopped
cuts §2, for sufficiently large fixed $C_2$.
This costs log at most $C s^4\ell$ and leaves
only elementary entries. The later expansion
uses no rank assertion on the piece.

All new variables are on the original links or
their two halves. Terms can be chosen by the
absolute coefficient sum and maximization before
drawing the fair side. At preliminary folds an
unbisected piece is copied twice or discarded,
preserving the number in mean, including
tangential variables on a shared slice. At the
final grid every factor stays on its already
assigned sides of the earlier axes. At a bond
midpoint only the elementary entries depend on
the two half links. These facts also preserve the
original footprints under projection through the
folds.

## 6. Counting repeats of the cuts

Use the count $D'$ of stopped cuts §3 with one
additional charge. Charge $\max(d,s)$ for an
ordinary degree $d$, $C_3 R$ for an initially
intact factor, $s/B_0$ per elementary entry and
**$s^2$ per remaining piece**. The initial count
is at most $C k'R$ with $k'$ the total of $k$
and the number of additional scalars. Indeed
$R\ge s$ eventually and no piece is present.
Use $T=N$ for a preliminary fold and $T=L$ for a
grid axis.

For ordinary and initially intact factors use the
same translated bands and levels as in stopped
cuts §3, with the last level $2^{j_s}=s$.
The top width $O(R\ell)$ is $o(T)$. The initial
test of a degree $d$ costs hit probability at most
$C\max(d,s)\ell/T$, and that of an intact factor
at most $C R\ell/T$. Each child hit interval can
meet at most one of the two next bands as there.
Thus the conditional expected number of successes
at all levels is at most $C D'\ell^2/T$ given
the word **before** the cut. The first expansion
creates only boundedly many ordinary factors.
The count increase at each binary split is at
most $2s$. At the final split, §5 increases it
by at most $C s^2$ in mean, since
$s^3 s/B_0\le C$. The log cost per success is
at most $C s^3\ell$ throughout.

A remaining piece already present has actual hit
probability at most $C s/T$ by the uniform final
translation and diameter. Its contribution to mean
log price is at most $C s^5\ell/T$ per piece and
the mean count does not increase at this expansion
since $B_0(s/B_0)=s\le s^2$. The piece test uses
its support on entry, with no conditioning on
the results in other factors. Prior elementary
entries cost at most $C\ell/T$ each in mean, with
at most $B_0 D'/s$ occurrences. This yields

$$
 \begin{aligned}
    \mathbb E[D'_{\rm new}\mid\text{input}]
            &\le (1+C s^2\ell^2/T)D',\\
    \mathbb E[\text{scalar log price}\mid\text{input}]
            &\le C D's^3\ell^3/T .                                 \tag{5}
 \end{aligned}
$$

The fair-side averaging here concerns preliminary
folds. For the grid count the factors directly
without duplication. The deliberate extra $s$ in
the charge on a piece pays for the full expansion
in a later axis.

Over $\lceil N/L\rceil$ preliminary folds per
axis and four final grid cuts the mean count is
therefore at most $C k'R\exp(C s^2\ell^2/L)\le C' k'R$.
The total mean scalar log price is at most
$C k'R s^3\ell^3/L\le C k'\ell^{-2}$. The
transport and row costs of stopped cuts §4 are
unchanged. The expected active cell count is
at most $C(B_0 k'R+p+\Lambda/L)$. The extra
pieces have modulus at most one. Intact listed
tests keep the overlap bound because their
parent cubes have missed each preceding mirror.

Use transfer §§2–4 for the regular repeated
arrays and the irregular surface estimate. Its
pure input for the shift and all pre-integration
price bounds hold by transfer §5 using (1).
The surface log price is paid only on nonempty
words as in stopped cuts §4, since the projection
property in §5 preserves the bound
$C(k'+h+p+\Lambda/L)L^4/N^4$ on their probability.
Finally $B_0R\beta^{-20}\to0$ and
$L^5\ell/N\to0$. Using $\min(\epsilon,\log 2)$
for the cost per counted initial factor gives (2).

[Exact checks](check_wilson_surface_rank_dec16.py)
test section normalization, single crossings,
repeated filters and costs on successive axes.
The surface estimate uses the sparse placement of
rectangle potentials. It does not apply to an
arbitrary bounded polynomial of all the links in
a growing cube.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
