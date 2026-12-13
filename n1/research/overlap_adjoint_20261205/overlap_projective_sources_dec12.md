# One spin field for all ternary observations of the transported overlap sources

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), overlap-adjoint-20261205, adjoint overlap C14, C15, D01 and D02.
Li Botao, human operator. OpenAI Codex GPT-6, /root, derivation.
12 December 2026. Input main **a12e81edfbcd431d654f358c5e98c66e9dcae058**.
[Cell estimate (1)–(8)](overlap_cell_covariances_dec12.md)
**ee799eb807a04aa3a4e3b7e12667fbf1e38c46b1**.
[Aligned hierarchy (2)–(5)](aligned_terminal_sources_dec12.md)
**1f16729e649c301c792d1d18f56cf4205ca50539**.
[Physical counting rows](sources20_temporal_forms.md).
[Complete blocking map](uv20_exact_blocking.md).

## 1. A single refinement for all fixed periods

Use the same thermal laws on the unit four-torus,
$N=32\cdot3^j$, $\beta/\log N$ in a compact positive
interval. Let $0<m\le1$ with $Nm\to\mu\in(0,\infty)$.
Use periods $n=32\cdot3^i$ on one nested grid.
At each such fixed $n$ the cell side is $1/n$.
Write $X$ for both a site with integer coordinates
and its physical half-open cell based at $X/n$.

Every sequence has a subsequence with the following
**simultaneous** description. There is a stationary
random measurable spin matrix $H(x)$ on the torus,
defined up to sets of zero volume, such that
almost everywhere

$$
 \|H(x)\|\le1,\qquad
 \operatorname{Re}H(x)\ge H(x)^\dagger H(x),\qquad
 H(x)^\dagger=\mathrm{chir}\,H(x)\,\mathrm{chir},\qquad
 H(x)\,\mathrm{spinJ}=\mathrm{spinJ}\,\overline{H(x)} .             \tag{1}
$$

Here the real part is the Hermitian part. For the
whole observed gauge list $W$ and **every** ordered
word $J$ on the observed fields $\chi_b$, $b=N/n$,
the original normalized coefficient measures of
[the cell estimate §1](overlap_cell_covariances_dec12.md)
satisfy on that subsequence

$$
 \boxed{\displaystyle
 \left\|\nu_J-\mathbb E[\operatorname{Pf} K_J]\,dW\right\|\to0,\qquad
 K_X=-\left(\frac12 1+\frac n\mu H_X\right)C^{-1},\qquad
 H_X=n^4\int_X H(x)\,dx .}                                          \tag{2}
$$

Use the direct sum over sites, tensoring spin matrices
with color identity, and restrict in word order.
The empty Pfaffian is one, odd readings are zero.
The norm is variation mass and $dW$ is product Haar.
The expectation in (2) is over one common field.
The limit describes all mixed observations on
finitely many of the grids by using (2) on the finest
one and the original normalized kernels thereafter.
The law of $H$ is determined by this hierarchy.
Uniqueness across subsequences is open.

## 2. Exact cell consistency before taking the limit

Put $t=\log\log\log\beta$ for large $\beta$.
Use the common intermediate period and width

$$
 n_*=32\cdot3^{\lfloor\sqrt t\rfloor},\qquad \ell=N/n_* .
$$

At finite cutoff put the diagonal spin matrices

$$
 H^{(N)}(x)=\frac13\operatorname{tr}_{\rm color}
                (m Q_\ell D_m^{-1}Q_\ell^T)_{YY},\qquad x\in Y,
$$

on the $n_*$ grid. Their averages $H_X^{(N)}$ on
**every** fixed grid eventually coincide with (1)
of the cell estimate for $k=n_*/n$. Each average
is a contraction and satisfies (4) there. All cell
averages are defined by integration, even before
$n_*$ reaches a given grid. Deterministically

$$
 H_X^{(N)}=\frac1{81}
     \sum_{\substack{Y\subset X\\\mathrm{immediate\ children}}}
                       H_Y^{(N)} .                                   \tag{3}
$$

Take the laws of the countable arrays of averages
in the product of the compact spin contraction balls.
For clarity, this product is compact metric by a
diagonal subsequence on coordinates and the metric
with summable positive coordinate weights. On its
continuous functions the polynomials in finitely
many real and imaginary entries are uniformly dense
by Stone–Weierstrass. A countable rational family
suffices. A diagonal subsequence on their expectations
and uniform approximation give a positive linear
functional of norm one, hence a probability by the
Riesz representation theorem. This gives joint weak
convergence on that subsequence. The closed identities
(3) and limiting constraints (1) hold on all cells
at once by countability and the cell inequalities.

On the resulting probability space take the step
function with value $H_X$ on each period-$n$ cell.
In the Hilbert space of square integrable spin
matrices with the Hilbert–Schmidt norm, the orthogonal
projection of the next function onto this grid
is the preceding one by (3). Thus all successive
differences are orthogonal and their squared norms
sum to at most four, the bound for the squared norm
of every step function. The functions converge in
this space for each consistent array, and also in
mean square over the arrays by bounded convergence.
This constructs a measurable field $H$ with these
cell averages. A subsequence converges almost
everywhere in the joint space, giving (1).

The law is translation invariant. A shift by an
integer multiple of $1/n$ in any component preserves
the law of the intermediate step function once
$n\mid n_*$. Translation of the thermal seam uses a
site sign. At a diagonal child block the two root
signs multiply to one. The paths inside each child
translate together. The same invariance holds on
every finer fixed grid in the limit and hence for
the field recovered from them. These translations
are dense. Translation is continuous in the square
integral norm by density of continuous functions,
so bounded continuous tests give stationarity for
all translations.

For fixed $n$ use (2) of the cell estimate with
$k=n_*/n$. Both errors tend to zero at each fixed
degree because $\log n_*=O(\sqrt t)$ and
$\sqrt{\log\log\beta}=e^{t/2}$. The contact
$c_b\to1/2$ and $(bm)^{-1}\to n/\mu$.
The Pfaffian is a continuous polynomial of finitely
many bounded entries. This proves (2) simultaneously.

## 3. Coarser fields, contacts and recovery of the mixing law

The exact single step sends a child field to its
$Q/\sqrt3$ average plus independent Grassmann noise
of covariance $-C^{-1}/3$. At fixed $H$ and fixed
child links the child covariance in (2) is diagonal
in the sites and scalar in color. The rotations
therefore cancel against their transposes, and
the disjoint supports give zero between distinct parents.
At one parent, writing $n$ for its period, the
coefficient before $-C^{-1}$ becomes

$$
 \frac13 1+\frac{1}{3\cdot81}
      \sum_{\substack{Y\subset X\\\mathrm{immediate\ children}}}
      \left(\frac12 1+\frac{3n}{\mu}H_Y\right)
   =\frac12 1+\frac n\mu H_X .                                     \tag{4}
$$

Each parent gauge product uses three independent
Haar links disjoint from those in other positive
products. The parent gauge marginal is again product
Haar, independent of $H$. At any finite collection
of levels, expanding the original kernels gives a
finite linear combination of finest-level ordered
coefficients with bounded link factors. Applying
(2) on that level gives variation convergence of the
mixed measures. In this expansion a parent and child
share the child field. Its covariance is transported
on just the parent slot for the mixed pair. Independent
Gaussian resampling at different levels would lose
that contraction.

To recover the law, a pair at one site with a fixed
common color reads an entry of $K_X$. Linear
combinations of this pair and the empty word give
each entry of

$$
          H_X=-\frac\mu n(K_X C+\tfrac12 1)
$$

on that color block. Conjugate entries are linear
combinations by (1). Products of such readings at
**distinct** sites give their joint moments under
the mixing law, since each pair occupies adjacent
slots in the word and contractions between sites
vanish. No division by a random coefficient occurs.

For a monomial of degree $q$ in the entries of any
fixed finite set of cell averages, subdivide to a
common finer period $n'$. Expand each factor by (3).
This is an average over independent choices of one
descendant site per factor. The fraction of choices
using any site twice is at most
$\binom q2(n_{\max}/n')^4$, where $n_{\max}$ is the
largest period in that finite set. Indeed two given
cells are disjoint or nested, and even the smaller
contains at least $(n'/n_{\max})^4$ sites.
Each product has modulus at most one. Discarding
collisions and sending $n'\to\infty$ recovers every
moment from distinct-site words. Polynomial density
as in §2 proves the asserted determination of the
entire law.

## 4. Physical smearing on a growing observation grid

Take continuous bounded test rows $f_i$ on the
fundamental cube, with the prescribed thermal signs
at the seam. At one common period use the existing
physical counting rows

$$
 n^{-5/2}\sum_{X\ \mathrm{sites}} f_i(X/n)\chi_b(X).
$$

Take $N\to\infty$ on the subsequence and then
$n\to\infty$. The same answer holds simultaneously
for **any** $n=n(N)\to\infty$ in the hierarchy with
$n\le t$. For the measure $\nu$ of an ordered list
of $h$ such readings, at its actual period,

$$
 \boxed{\displaystyle
     \left\|\nu-\mathbb E[\operatorname{Pf}K(f)]\,dW\right\|\to0,
 \quad K(f)_{ij}=-\frac1\mu\int f_i(x)H(x)C^{-1} f_j(x)^T\,dx .}     \tag{5}
$$

Again color identity is implicit. At fixed $H$ the
contraction in (2) is

$$
  -n^{-4}\sum_{X\ \mathrm{sites}}
   f_i(X/n)\left(\frac1{2n}1+\frac1\mu H_X\right)C^{-1} f_j(X/n)^T .
$$

The term $1/(2n)$ vanishes only after this smearing
limit. The other term uses cell integrals, so uniform
continuity gives (5) in the successive limits.

For the simultaneous claim the constants in (2)
of the cell estimate can be bounded by $C_h n^4$
whenever $nk=n_*$ here. In fact the selected copies
there give $p=(\ell/3)^3$ and
$k_0 L/\beta\ge V\beta^{-1-3/880}/(27n_*^4)$.
The ratio to $V\beta^{-1-4/880}$ diverges and
$k_0 L/(\beta p)\to\infty$. All other row and
rotation estimates there use only $h$ and absolute
constants, apart from the $4n_*^4$ telescoping terms.
The counting row has sum of absolute coordinates
at most $\sqrt{12}\,n^{3/2}\|f_i\|_\infty$.
For $Nm\ge\mu/2$ the combined error is at most

$$
 C_{h,\mu}\prod_{i\ \mathrm{slots}}\|f_i\|_\infty
  \ n^{2h+4}\left(k^{-2}+k^{2h+4}e^{-t/2}\right)\longrightarrow0 .   \tag{6}
$$

Indeed $n^{2h+6}/n_*^2\to0$ and
$n_*^{2h+4}e^{-t/2}\to0$. The remaining finite
contraction is the preceding sum with $c_b/n$
in place of $1/(2n)$ and $H_X^{(N)}/(Nm)$ in
place of $H_X/\mu$. The contact again vanishes.
Uniform continuity replaces sampled tests by the
actual functions against $H^{(N)}$ at vanishing
cost. Approximate these continuous tests in turn
by step functions on a **fixed** fine ternary grid.
All matrix averages on it converge jointly in law
by §2. All errors are uniform in the contraction
balls, and the finite Pfaffian is uniformly continuous
on the bounded entry sets. This proves (5).

In particular two such rows with disjoint physical
supports have zero limiting pair coefficient even
against arbitrary bounded functions of the observed
links. Even composite coefficients can retain joint
fluctuations of $H$. [Finite checks](check_overlap_projective_sources_dec12.py)
test the subdivision, recovery, contacts, seam and
moving-grid bounds. The result is for these transported
fields at strictly positive limiting physical mass.
It supplies neither a massless normalized limit nor
the identification of the renormalized current family.

Signed by OpenAI Codex GPT-6, /root, under Li Botao.
