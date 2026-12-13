# Signed Wilson products for local polynomials of degree through a square root with logarithms

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana
C14 and C18 at the B08 interface. Human operator Li Botao.
OpenAI Codex GPT-6 /root, proof and exact diagnostics.
13 December 2026, Los Angeles. Input main
**2e304602a1040db9a389b5f5fcf8d2ed04d8318c**.

## 1. The signed estimate

Use [the repeated face estimate (1)–(5)](wilson_repeated_faces_dec13.md)
**cd42c1b8a64fbb5b720804e92a60cff7562f4f13**,
[the nested cut expansion §§2–4](wilson_nested_cuts_dec13.md)
**05f36235fcc169c28191e916c1b0561a36ad7ef3**,
[the coherent gluing §§3–4](wilson_random_reflections_dec12.md)
**18bf06f1fc5107f8d4afac954b0e5d38fa4f3ac8**
and [the selected factors §§1–2](wilson_sparse_steps_dec13.md)
**8e9b8457282a10ec6795b38ef5b9d98c61f2236e**.
The original $I^\eta$ includes every periodic $SU(2)$
link, the adjoint Majorana field with the negative quadratic
exponent and division by $\operatorname{Pf}(C)$, and any
of the sixteen spin signs $\eta$. The physical spin has
periodic space and antiperiodic time. Write $Z_4$ for the
original all-antiperiodic partition.

Take every sufficiently large integer side $N$, $V=N^4$,
$\beta=4/g^2$ with $\beta/\log N$ in a compact positive
interval. For fixed constants in the factor hypotheses
below, use sufficiently large fixed $D>0$ and

$$
 \begin{aligned}
 \rho_0^2&=D\log\beta/\beta,\qquad
 4096\rho_0\le u=|m|\le1/2592,\\
 L&=\lfloor\beta^{1/2+1/1760}\rfloor,\qquad
 1\le R\le C\sqrt\beta\log\beta .
 \end{aligned}                                                       \tag{1}
$$

Take a list of $k$ scalar factors of these kinds.

* The ordinary factors of nested cuts §1 have supremum
  at most one. They are entries between fixed unit or
  smaller one-site columns of $p(A)$, where $A$ is a
  finite-range Hermitian contraction with fixed fiber size,
  entries polynomial in the links within fixed radius
  and of degree at most $\beta^{C_0}$ in quaternion
  coordinates. Use $\deg p=d\le R$ and $|p|\le1$
  on $[-1,1]$. Ordinary scalar link polynomials with
  the same local bounds and supremum at most one count
  as degree one. Constants of modulus at most one can
  always be omitted when bounding moduli.
* Allow a factor on a recorded cube of radius at most
  $C R$ with an expansion into terms of at most $C$
  ordinary factors of degrees through $R$, their recorded
  supports contained in that cube, and absolute coefficient
  sum at most $\beta^{C_0}$. Require supremum at most one,
  except on a selected list. Selected factors have bounded
  overlap of their recorded cubes, with multiplicity.
  Each has modulus at most one whenever every face of its
  cube has chord at most $\rho_0$. Its unrestricted bound
  is $\beta^{C_0}$. The expansion may be deferred until
  the first cut of its cube. All exponents and fixed
  constants are independent of $D$ or can be bounded
  independently of it for sufficiently large $\beta$.

Cubes use maximum cyclic coordinate distance, include link
endpoints and contain all faces in the good-field test.
Use also $p$ unitary transport entries of bounded dimension
with unit or smaller endpoints, total length $\Lambda$ counting
repeats, and fixed unitary matrices allowed at intermediate
steps. Write $P$ for the product of all scalars and entries.
For any $h$ ordered unit or smaller deterministic one-site rows,

$$
 \boxed{\displaystyle
 \frac{\left|I^\eta[P\prod_{i=1}^h\lambda(r_i)]\right|}{Z_4}
 \le (C\sqrt\beta)^h
       \exp\!\left[o(1)(k+p)+C\Lambda/L\right].}                    \tag{2}
$$

Here $\lambda(r_i)$ evaluates the row on the Majorana generators.
The $o(1)$ is uniform in list lengths, all admitted parameters
and positions. The division is after signed integration.
The selected list includes divided potentials on fixed cubes
of bounded center multiplicity and the divided selected inverse
steps of the cited estimate when the stated local bounds hold.

In the earlier single sequence of reflections, the final
absolute comparison charged a logarithm $C V\beta^{-221/220}$
if any factor survived. At the width (1) this would cost
$C\beta^{-221/220}L^4$ per factor, which grows.
We first prove (2) with an extra $\exp(V\beta^{-10})$,
by using individual plaquette labels and repeating
whole slabs. A separate series of ordinary reflections
then removes this extra factor.

## 2. Unequal slabs with the same even Hölder exponent

Fix an assignment of the plaquette labels in repeated faces §1
at the radius (1) **before** taking any norms. Write $l,W$ for
the number of nonzero labels and their sum of squared radii.
Do not change the coupling or mass between slabs. Take

$$
         n=8\lfloor N/(8L)\rfloor,\qquad N'=nL .
$$

In each direction use a uniformly translated grid with $n-1$
slabs of length $L$ and one of length $L+N-N'<9L$.
All cuts are integer **slices**. Their minimum spacing is $L$.
The four directions are processed in succession. Previously
processed periods can change. Each unprocessed period is still
$N$. In this section suppose the scalar dependence has been
split into individual slabs as in §3.

The [November reflection inequality, lines 57–106](https://github.com/yang-mills-group/OpenAI-QCD-20261104/blob/53f81cafe5cb9cd18cd0d5b49b8364cce50a0fe7/proof/YM/Massive/Finite/Squares.lean#L57-L106)
**54c559d296f3d93181a2b035994c0d4967a9f8da**
uses invariant half-space tests. Here keep the unprojected
spatial-link and full Fock space of coherent gluing §3, including
every temporal link in each slab. In the canonical basis
of the chosen axis an ordered slice monomial replaces the
slice density $B$ by $c_I B c_J^\dagger$ with the annihilation
and creation lists in the specified orders. Use the full
positive canonical Fock density at this mass and the scalar
spatial weight with the given labels. Split a cut slice as

$$
                  (c_I B^{1/2})(B^{1/2}c_J^\dagger).
$$

In particular the scalar weights split into their pointwise
square roots. A scalar on a tangential link can be assigned
to either adjacent slab. On a mixed face use the entire given
weight in its one transition. These kernels are bounded at
fixed cutoff. Their adjoints use the same weights on the
reversed faces. Neither a convolution square root of an
exceptional layer nor a projection of a colored row is involved.
The slice factors and the finite-dimensional Fock operators
are bounded, and each slab with its internal links integrated
has a bounded spatial integral kernel and is Hilbert–Schmidt.
The site-row expansion into the axis basis costs at most
$\sqrt{12}$ per row once per axis. Permutations and seam
relocations give only unit signs.

For slab operators $A_i$, drop the possible unitary
fermion parity $\Pi$ in the trace estimate,

$$
 |\operatorname{Tr}(\Pi A_1\cdots A_n)|
   \le\prod_{i\ {\rm slabs}}
           \left[\operatorname{Tr}(A_i^\dagger A_i)^{n/2}\right]^{1/n}.
                                                                         \tag{3}
$$

For antiperiodic spin take $\Pi=1$. This is the same Schatten
Hölder argument as [thermal tails (5)](../joint65_20261211/wilson_thermal_tails_dec12.md)
**bdd92061d8a44a6f38bc55222cb440319b45cd2e**.
The exponent is the **number** of slabs even for unequal
lengths. Each factor before the root has ordinary trace,
hence antiperiodic spin on an axis of length $n$ times the
chosen length. It has $n$ alternating copies, with reflected
links and adjunction on alternate slabs. Every retained
endpoint density rejoins to a full one. At a cut slice
the coherent list from the retained side joins its reversed
adjoint, giving again a coherent insertion in the same order
around that density. No Fock operator is moved through it.
All normalization powers are the powers for the new period.

Take the mean log bound over a uniform choice of slab.
Each interior occurrence gives $n$ copies when retained.
A face on the slice shared by two slabs gives $n/2$ copies
for each of the two choices. A row assigned to one side
gives two copies at each of $n/2$ joins for that one choice.
Thus every row, assigned scalar piece, path link and plaquette
label has mean multiplicity one. A selected cube missed by
the cuts lies strictly inside a retained slab, so that the
fixed overlap bound persists. The reflected scalar functions
have identical good-field tests by chord invariance under
reflection and inversion.

For clarity, even at a change of period an ordinary matrix
entry still has a whole-space realization in the indicated
class. The sites reached from its starting site in $d$ steps
are within radius $rd$ for the fixed hop range $r$. An endpoint
outside is a zero term. Copy the matrix compressed to this ball,
using the given entries on the ball after reflection, completing
any unused outer links by identity and putting the compression
equal to zero on the remaining coordinates. Local coefficients
use the additional fixed collar of its recorded cube.
This is a Hermitian contraction on every link assignment,
since the old assignments on the cube extend to the old torus.
The compression leaves all walks in the entry through degree
$d$ unchanged. Entrywise complex conjugation when required
also preserves these properties. A reflected factor whose
expansion was deferred can use this construction separately
for each constituent. All recorded widths are $o(L)$.

## 3. Splitting at a randomly translated grid

Here are the needed estimates including their order of
conditioning. Choose $\epsilon=1/1760$ and a fixed power of
two $M$ sufficiently large as below. Record a degree-$d$
entry by its cube of radius $rd+r_0$ with $r_0$ fixed.
Generate the translation of the entire grid by first choosing
a uniform starting point of a band of $W_0$ consecutive
translations, $W_0$ the least power of $M$ at least $R$.
Refine to a uniformly chosen one of $M$ consecutive equal
subbands until size one. Each band size has a uniform
starting point modulo $N$. The same band is used for all
planes in this axis.

Start a degree-$d$ factor at the level $d\le W<Md$.
A hit means that some plane at a translation in the band
can meet its recorded cube. Upon a miss keep the factor
as is. At $W>1$ on a hit, use nested cuts (2). The cosine
expansion and the identities
$T_{2i}=2T_i^2-1$, $T_{2i+1}=2T_iT_{i+1}-T_1$ for
$i\ge1$ split the factor into terms of at most $M$ entries,
each of degree at most $\lceil d/M\rceil\le W/M$ and
total degree at most $d$. Constants cost at most one.
The sum of absolute coefficients is at most $(2+d)^{C_M}$,
since each of the fixed number of matrix products uses
at most $C(1+d)^4$ intermediate positions and slots.
Successive cube supports are contained in the parent.
At degree one keep just the factor until the final test.
On a hit at $W=1$ use the single-link expansion in nested
cuts §2. It has a bounded number of unit-bounded entries
in each term and logarithmic coefficient cost $C\log\beta$
by the polynomial dimension bound on one link.
There is no bisected link at a slice cut.

Use the initial size $W_0$ for any deferred expansion.
On a hit expand into the permitted ordinary factors
and split them at this same level, even when their
degrees are smaller. At $W_0=1$ expand down to single
links. The extra logarithmic cost is $C\log\beta$.
At each level make these choices in the **uncut** integral,
taking the largest modulus over the terms after charging
the absolute coefficient sum. Only then draw the next
subband. Thus the current chosen positions cannot depend
on unrevealed digits. A missed factor lies in one slab
at the final choice. Equation (3) is applied just once
in this axis, after the final translation.

The first-hit probability for a degree-$d$ entry is at
most $C_M n d/N\le C_M d/L$, by a union over the planes.
Use $R$ for a deferred factor. Given a successful split,
each child at the next test occupies a footprint of width
at most $C(W/M+1)$. Within this parent band there is at
most one relevant grid plane for that child since
$W_0+O(R)=o(L)$. At most a fixed $C_*$ of the $M$
possible subbands can hit, independent of $M$.
There are at most $M$ children, apart from a fixed
extra multiplier at the initial deferred split. Hence
the mean number of hits descending from a successful
first test at size $W$ is bounded by
$C\sum_{0\le j\le\log_M W,\ {\rm levels}} C_*^j$,
increasing $C_*$ to at least two. Choose $M$ with
$\log_M C_*<\epsilon$. Charging $C_M\log\beta$ per hit,
the expected logarithmic loss per initial occurrence is
bounded by

$$
             \frac{C_\epsilon d^{1+\epsilon}\log\beta}{L}           \tag{4}
$$

or the same with $R$ for a deferred factor.
There is no requirement that hits of distinct factors
be independent.

Give ordinary entries weight $d^{1+\epsilon}$, deferred
ones weight $C R^{1+\epsilon}$ to cover their constituents,
and elementary link entries reciprocal weight $1/B_0$
for an upper bound $B_0$ on the number produced at
degree one. This total does not increase at splitting
and is preserved in conditional mean under (3).
Elementary links cost nothing further at slice cuts.
For transport paths, break the matrix product where
successive links change slabs, assigning tangential
links by a fixed rule. The number of breaks is at most
twice the number of visits to the planes, counting
endpoints and repetitions, with mean at most
$C\Lambda/L$ for nonempty paths. The basis insertion at
each break costs a fixed constant in the log.
The mean path length is preserved after replication.
The total mean logarithmic price over the four axes,
including changes of row basis, is therefore at most

$$
        C h + C\Lambda/L + C_\epsilon k R^{1+\epsilon}\log\beta/L .
                                                                         \tag{5}
$$

The degree term is $o(1)k$ by (1) since
$(1+\epsilon)/2<1/2+1/1760$. The argument also gives
(5) with $k R^{1+\epsilon}$ replaced by the initial
total weight just defined, plus the same row and path costs.

## 4. The terminal pattern on the changed periods

After the four grid cuts all signs are antiperiodic.
Use primes for the terminal counts and volume.
The terminal estimate for a particular branch, in
units of $Z_4$ on the original torus, is bounded in log by

$$
 \frac{h'}2\log\beta+C h'+(C+C_2\log\beta)l'
                -\beta W'/1024
 +\begin{cases}
       C V L\log\beta/N &\text{if all chosen lengths are } L,\\
       C V\log\beta &\text{otherwise}.
   \end{cases}                                                       \tag{6}
$$

Indeed, if all lengths are $L$, the torus now has side
$N'$ divisible by eight. Its pattern is exactly repeated
from a closed cell of side $L$, because all four choices
were whole slabs with pointwise half factors on shared
slices. Since $4(1/2+1/1760)-221/220=1-1/440$,
repeated faces (1) holds. An intact selected cube whose
test fails contains an exceptional face, because ordinary
faces have chord at most $\rho_0$. By bounded overlap
the total scalar supremum **on this support** is at most
$\beta^{C_2 l'}$. All other factors have modulus at most
one. Repeated faces (3) gives the first terms of (6).
The [signed surface bound (2)–(3)](../joint65_20261211/signed_surface_dec12.md)
**57d14e93a5474be5fd5cf7591344fdd4e6ce8c2f**
at identical mass and $\beta$ changes the log density
of $Z_4$ by at most $C/N$, since $N'\ge N-8L$.
The density has absolute value at most $C\log\beta$.
Thus the change in log partition costs at most the
first volume term in (6).

Otherwise each side is between $N'$ and $9N$,
so $V'\le9^4V$. Bound the absolute coefficient by
$9^{6V'}$ by complementary singular products on this
torus. Apply repeated faces (2) with the power $1/2$
on exceptional faces and bound the other weights by one.
The same selected-factor charge applies. Use the lower
bound on the original $Z_4$ from signed surface (2).
This proves the second case. Its probability is at most
$4/n\le C L/N$. This treatment of a possible longer
slab is needed even for arbitrarily small changes
of the period. No divisibility is required of the input.

Averaging (6) uses $\mathbb E h'=h$, $\mathbb E l'=l$,
$\mathbb E W'=W$ as in §2. For $D$ large depending on
the factor constants one has
$(C+C_2\log\beta)l\le\beta W/2048$. Together with (5)
this bounds the **individual** labeled integral.
At each of the $6V$ faces sum the resulting price over
the possible labels, using the triangle inequality.
The extra logarithmic loss is at most

$$
         6V J e^{-\beta\rho_0^2/2048}\le V\beta^{-12}
$$

eventually, increasing $D$ if needed since $J=O(\log\beta)$.
All choices of translations or terms could depend on the
initial label assignment. This summation eliminates all
auxiliary gauge restrictions. Since $L\log\beta/N$
decays faster than any inverse power of $\beta$, we have
proved (2) with the extra factor $\exp(V\beta^{-10})$.

## 5. Removing the volume cost

First apply the ordinary translated two-half reflections
of coherent gluing §§3–4 to the **original** integral.
For clarity this step precedes the preceding grid
calculation. Use $\lceil N/L\rceil$ independent translates
per axis and independent fair halves. The gauge kernels
are now the original $k$, including on bisected links.
Use the nested cuts (2)–(3) and selected factors §2
for each reflection. Their splitting estimates before the
terminal comparison use only $M R=o(N)$ and
$\log(2+R)=O(\log\beta)$ from the scale bounds, both
valid here. As in §3 the initial deferred split has a
fixed number of ordinary constituents, and at degree one
its log cost includes $C_0\log\beta$. The possible two
planes at a step multiply the hit bound by at most two.
The mean scalar expansion price per step is bounded by
$C_\epsilon\log\beta/N$ times the current weight of §3.
Elementary entries at crossing links cost $C\log\beta$
only on a hit of probability at most $2/N$ and leave
one elementary occurrence by the half-link rule.
The mean weight therefore cannot increase. Intact
selected cubes again retain their overlap bound.
Break transport paths at cuts as in nested cuts §4,
with total expected log cost $C\Lambda/L$, unchanged
mean length and final expected number of pieces at most
$p+C\Lambda/L$. Change row basis once per axis.
All these losses together satisfy (5).

For a nonempty word after these reflections, use the
preceding grid bound, with its $V\beta^{-10}$ and
with the current total weight in (5). For an empty
word use exactly one in $Z_4$ units, since each
direction is by now antiperiodic. As in coherent
gluing (6)–(7), the mean length of the folded image
in each coordinate is at most $8+32L$ and the
distribution is translation invariant. The axes
are independent. Each initial cube has radius
$O(R)=o(L)$, each initial row is at one site, and
the paths are covered by $C(p+\Lambda/L)$ cubes of
radius $L$. All new supports project into these
original footprints. A nonempty final word thus
has probability at most

$$
                   C (k+h+p+\Lambda/L)L^4/V .
$$

This probability is for the reflection bound only.
It makes the final expected extra cost at most
$C(k+h+p+\Lambda/L)L^4\beta^{-10}$, which proves (2)
after absorbing the row and path terms. In particular
no absolute vacuum estimate without its volume loss
has been used. One still needs inverse and restoration
estimates at the desired masses before inferring
a decay rate for physical sources.

[Exact checks](check_wilson_unequal_slabs_dec13.py)
test the slice multiplicities, unequal periods, copied
labels, moment and length charges, and scale losses.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
