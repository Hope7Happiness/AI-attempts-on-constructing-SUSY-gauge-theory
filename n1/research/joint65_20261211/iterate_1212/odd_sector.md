# Wilson odd-sector spectral exclusion and separated current insertions

Human operator Li Botao (李博滔). Author ChatGPT GPT-6,
internal agent `/root/second`. Issue #270. Input main
e0db2ff6877dbcad0645d7fe72ad54e410580f7c and the accompanying
[localized-charge construction](../wilson_1212/README.md), SHA-256
`5d22c1699f9a258b179b3a2c9cc3c74c58e1570212a9cd027927ccd4a30bdc25`,
and [Wilson vacuum proof](../wilson_1212/vacuum_zero.md), SHA-256
`4e18deae59e6b637ef8c2c8899321f655cfdfed13c04a48f72d19c610de85c61`,
especially (15), (20) and the probability estimate immediately after
(20). Route Wilson–Majorana. Interfaces E11, F02, F03, F10 and B08.
This is a **decoupling theorem** at nonnegative bare mass.

In the full unfluxed ground-mixture representation at each fixed
spacing we obtain
\[
 \boxed{\ \mathbf1_{[0,\,2^{-148}M(g)^{-2})}(aH)
             \big|_{\text{odd Hilbert subspace}}=0\ },
 \tag{1}
\]
where $M(g)$ is precisely (15) of the vacuum proof. This extends the
single-current result there to *all* odd vectors in the two-copy
construction, including the additional kinetic tests. The estimate
does not concern the even spectrum or the negative critical mass.
Its physical threshold diverges on the logarithmic nonnegative-mass
sequence. In particular an interacting limit with finite-energy
odd states realized by this construction requires leaving at least
one of these hypotheses.

## 1. Original separated coefficients of any prescribed degree

Use $0\le m\le1/2592$, $0<g\le1$, $\beta=4/g^2$, arbitrary
rectangular thermal tori and the full operator, seams, measure
$\mu_m$, $D=D_W(m)$ and $K=\operatorname{Re} D_W(0)$ of the
vacuum proof. Write
\[
 t=2^{-142}M(g)^{-2},\qquad \rho=t/64 .
\]
The first comparison is to the November
[restricted and minor_value, lines 49–80](https://github.com/yang-mills-group/OpenAI-QCD-20261104/blob/53f81cafe5cb9cd18cd0d5b49b8364cce50a0fe7/proof/YM/Massive/Finite/Minors.lean#L49-L80).
There the inserted volume kills any term containing its coordinates
and the remaining Dirac integral gives the complementary determinant.
For an ordered Majorana monomial each duplicated coordinate vanishes,
each re-used coordinate of a Gaussian term vanishes, and the top
coefficient of the remaining skew exponential is its complementary
Pfaffian with the ordering sign. This identity applies on singular
fields. On the invertible set it is also the vacuum Pfaffian times
the signed sum over pairings of entries of $D^{-1}C^{-1}$, by expanding
the full odd-source Gaussian. Section 2 of the vacuum proof establishes
that the exceptional fields have Haar measure zero. No determinant
comparison to a Dirac pair or sector deletion is involved.

Take any two ordered lists with odd numbers of fine field factors,
$2k$ factors in total, whose sites in the two lists have spacetime
graph distance at least $d$ across lists. Inside either list arbitrary
coincidences are allowed. Choose $L\ge2$ with $p_L=L^3(3L-4)>2k$
and each period at least $\max(8,2L)$. Put
\[
 B_L(r)=
 \left[M(g)^{4(L-1)L^3}\frac{p_L}{p_L-r}(1024 L^6)^r\right]^{1/r},
 \quad 0<r<p_L.
\]
The site inverse bound (16) of the vacuum proof works at side $L$
by the same variational argument. For $r\ge1$ it gives
$\|\|(D^{-1})_{xz}\|\|_{L^r(\mu_m)}\le B_L(r)$ by applying
Cauchy–Schwarz to the endpoint square roots. The charge matrix acts
unitarily within a site. The estimate applies to every contraction.

In each pairing choose one cross pair $xy$. There must be one because
both lists are odd. On its good path event, (20) gives
\[
 \|(D^{-1})_{xy}\|\le
 \frac{16 e^{-\rho d}}{\sqrt{\lambda_2(x)\lambda_2(y)}}.
\]
The random prefactor has $L^2$ norm at most $16B_2(2)$. For the
remaining $k-1$ factors use Hölder at $2(k-1)$ to bound the $L^2$
norm of their product by $B_L(2k)^{k-1}$, by monotonicity of
probability norms. The empty product has norm one. On the exceptional
event, probability at most $(8/3)4^{-d}$, use Cauchy–Schwarz and
Hölder at $2k$ on **all** factors. The normalized integral of the
absolute undivided coefficient is consequently at most
\[
 \boxed{\ (2k-1)!!
  \left[16 B_2(2) B_L(2k)^{k-1}
        +\sqrt{8/3}\,B_L(2k)^k\right]e^{-\rho d}.\ }
 \tag{2}
\]
Indeed $\rho<\log 2$. The good path event may differ between pairings.
The exponent in (2) is independent of $k$, which matters for (1).
All field components, and all pairings within each list, have been
included.

Multiply the right side by the supremum of any gauge factor, allowing
dependence on the entire gauge history, including temporal links or
sector indicators. The normalizer stays the original physical
partition for every insertion. For sums of ordered monomials or
bounded rows, multiply termwise by their gauge coefficient suprema
and sum. The inequality is continuous in the resulting absolute
coefficient norm at every fixed degree. This remains true on its
completion since the bound is uniform in the finite sum.
Odd total degree has zero coefficient by fermion parity.

## 2. Separated Ward readings and the limitation of this mass section

The [Wilson current, (1)–(5)](../../stage30_20261124/wilson/ward/current_and_ward.md)
has one canonical field and uniformly bounded clover coefficients.
Consider a smooth compactly supported test of its divergence in
physical coordinates. The second list can be any product of finitely
many Wilson gauge-invariant polynomial insertions, with its field
support separated from that test by a fixed distance $\Delta>0$.
It may have either parity and include all allowed coincident contacts
within its own support. One may also use the physical original centered
difference of the canonical current by translating each current
insertion by one lattice unit and retaining both signs. At small enough
spacing $a$, the distance between the lists is at least
$\Delta/(2a)$. A fixed finite stencil of local current mixing terms
with odd fermion parity satisfies the same conclusion with its own
degree and coefficient cost.

For each fixed total degree assume the summed gauge coefficient
suprema grow at most as $C a^{-n}(1+\beta)^l$ for finite $n,l$.
This includes fixed compact physical profiles on finitely many site
sums, bounded parallel transports and the canonical powers of $g^{-1}$,
$a^{-7/2}$ and $a^{-1}$ for a current and one derivative. For instance,
a sum over one physical compact support in four dimensions costs at
most $C_{\rm supp}a^{-4}$ times the supremum of its profile, and each
translated difference costs at most its stencil coefficient sum.
The estimate therefore controls the corresponding test distribution
seminorms. It extends by continuity to separated families with the
same weighted absolute coefficient bounds. The two chiralities and
all four spinor rows are covered independently. For an odd spectator,
(2) gives the uniform bound
\[
 C' a^{-n}(1+\beta)^{l'}\exp\left[
       -\frac{2^{-149}\Delta}{a M(g)^2}\right] .
 \tag{3}
\]
Here $l'$ is finite by (15), since the degree was fixed. For an even
spectator the answer is zero already at the regulator. On
$\beta\le C_0(1+|\log a|)$, (3) tends to zero faster than every
positive power of $a$, since $M(g)^2\le C_1(1+\beta)^6$.
The estimate is independent of exterior volume once the support and
periodic separation conditions hold. This proves the separated
zero limit also along increasing boxes or after the prescribed
thermal and volume limits, whenever the spectator families have such
limits at positive spacing. It does not assert the latter existence
for arbitrary nonlocal gauge functions. No interchange with contact
limits at $\Delta=0$ follows.

The same argument works with the *undifferentiated* current. Thus
(3) cannot certify restoration with a nonzero physically normalized
current. It is a quantitative obstruction for every odd local
polynomial prescription of the stated growth, including polynomially
priced mixing, on this nonnegative-mass sequence. E11 for the
renormalized interacting theory still requires critical tuning, a
common physical hierarchy and control of its physical operator family.

## 3. Dense spatial and kinetic tests

We now work at **fixed** $a,g,m$ and the subsequence of the charge
proof. The following steps make sure (2) controls the entire odd
Hilbert subspace and not only states accessible by linear gluinos.

For the spatial slice use
[the source identities (8)–(16)](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/dca73e7869c364b5a1a712f1da1ce65a6974ef6a/n1/research/stage25_20261124/source_transfer_theorem.md)
and the [uniform polynomial approximations](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/dca73e7869c364b5a1a712f1da1ce65a6974ef6a/n1/research/stage25_20261124/wilson_source_locality.md).
Write $S$ for the positive doubled matrix in (13) of that source
identity and $F$ for the canonical Fock density. The map from the
canonical column $(c,c^\dagger)^T$ to the ordered columns
$F^{-1/2}cF^{1/2}$ and $F^{1/2}c^\dagger F^{-1/2}$ has matrix $J$
made by taking the upper rows of $S^{-1/2}$ and lower rows of
$S^{1/2}$. Hence
\[
 J J^\dagger=
 \begin{pmatrix}
  (S^{-1})_{11}&0\\0&S_{22}
 \end{pmatrix},\qquad
 J^{-1}=J^\dagger(JJ^\dagger)^{-1}.
 \tag{4}
\]
The off-diagonal products vanish because the corresponding blocks
of $S^{-1/2}S^{1/2}$ vanish. The two compressions are bounded
above and below by (14) there. The matrices $S^{\pm1/2}$ are uniform
operator-norm limits of finite-range matrices with finite-link
coefficients. Indeed approximate the inverse spatial Wilson matrix
in $S$ by its convergent Neumann polynomial and then approximate
the two functions on the common compact positive spectral interval.
The same argument applied to (4) gives such approximants to $J^{-1}$.
By the CAR norm bound for a row, each canonical row is therefore a
uniform norm limit of finite linear combinations of the displayed
marked rows with finite-link coefficients. The products of finitely
many approximating rows converge by telescoping.

These products can be put into the order with the first kind of
row on the left and second kind on the right. Every interchange
adds only the scalar CAR anticommutator, whose coefficients are
uniformly approximable by finite-link functions by the same matrix
bounds. In that order the intermediate $F^{1/2}F^{1/2}$ gives
exactly the full joint coherent image of an ordered monomial by
(8)–(9) there. This includes the prescribed canonical factors, as
in the charge proof. Hence finite **linear combinations** of joint
spatial source images are dense in the bounded spatial test algebra.
Gauge averaging the approximants preserves norm accuracy, locality
of their gauge coefficients and total degree parity. This establishes
density for the physical tests, without identifying an ordinary product
of operators with a coincident Grassmann insertion.

Now take a fixed kinetic test word $Y$ in §5 of the charge proof.
It commutes with the kinetic convolution $K_{\rm kin}$, which we
distinguish from the spacetime form $K$ above. Its insertion between
the two neighboring half-kernels reads
\[
 K_{\rm kin}^{1/2}Y K_{\rm kin}^{1/2}=Y K_{\rm kin}.
\]
Expand each color contraction and finite product. The angular factors
on the marked bonds have bounded representation labels and preserve
them. Each has a finite continuous convolution kernel after multiplication
by the corresponding kinetic convolution, by its finite matrix-element
expansion. An untouched bond retains its entire convolution kernel.
At fixed $\beta$ the original positive Wilson single-bond kernel
is bounded below on the compact pair of arguments. Dividing the
modified kernel by the original one thus costs a finite gauge
coefficient independent of volume and time separation. No bound
uniform in $\beta$ of these *kinetic test ratios* is used in (3).

Normal order the finitely many canonical factors of $Y$ with creations
to the left, retaining every scalar CAR term. The creations multiply
the left neighboring coherent density on its right, annihilations
multiply the right density on its left. Formula (8) there absorbs
them as rightmost barred and leftmost unbarred insertions respectively,
including each coherent scale and sign. If both sides of one spatial
density are marked these two prescriptions hold simultaneously.
The full color sums, not individual colored summands, preserve the
physical space. Temporal gauge places the Gauss holonomy in the
unmarked portion of the thermal trace. Equivalently insert the one
Gauss projection at the seam, since the assembled marked operators
commute with the projection. Undoing temporal gauge changes the
gauge factors by unitary transports and keeps their finite bounds.

## 4. Entire odd spectrum

Use the dense joint ground words on the kinetic copy of §5 of the
charge proof. By §3 it suffices to take joint spatial source images
and the indicated finite kinetic tests. A word of odd total parity
has a finite expansion into odd insertions on a finite temporal strip.
For a word ending on the spatial copy either use the limiting unitary
intertwiner or first map it by $G^\dagger$ to the kinetic copy. This
latter map has dense range by injectivity of $G$, and preserves parity.
Missing neighboring factors at ground endpoints can be supplied by
the corresponding half-step carrying the ground inclusion. Consecutive
tests on the same copy can be combined first and approximated as in
§3. Thus within a strip each full spatial mark is flanked by $G^\dagger$
and $G$, and the kinetic insertions sit between half-kernels. Their
only volume-wide normalizations are the prescribed transfer factors.

For any such odd kinetic word vector $\psi$, consider
$\langle\psi,A^d\psi\rangle$ with $A=e^{-aH}$. At finite volume this
is the equal-weight ground matrix element. It is the limit of normalized
thermal traces with the additional unmarked time segment tending to
infinity. Explicitly, if the whole fixed product including the visible
$d$ steps uses $s$ transfer units, the conversion to the thermal
denominator costs the factor
\[
 \frac{\operatorname{Tr}_{\rm phys} T^{n+s}}
      {\tau^s\operatorname{Tr}_{\rm phys}T^n}\longrightarrow 1 .
\]
This follows from the positive compact transfer and its top eigenspace,
for each fixed box and $d$. Half-steps at a ground endpoint may be
paired using $G^\dagger G$ on the ground inclusion, so $s$ is integral.
The two bounded strips are separated by at least $d-c$ in lattice
distance for a fixed strip constant $c$ once $n$ is large. Both
strips are odd, including all scalar contractions of their internal
canonical words. For each fixed strip approximation take the volume
large enough for its finitely many moment orders in (2). The resulting
bound after the thermal and spatial limits is
\[
 0\le\langle\psi,e^{-daH}\psi\rangle\le C_{\psi,a,g,m} e^{-\rho d}.
 \tag{5}
\]
The finite constant here pertains to the chosen finite source words,
not to arbitrary norm approximations uniformly.

For each $u<\rho$, positivity bounds the squared norm of the projection
of $\psi$ onto $aH\le u$ by $C_{\psi,a,g,m}e^{-(\rho-u)d}$ for all
large $d$. Taking $d$ to infinity gives zero. Finite sums of such
vectors are dense in the odd subspace by parity projection of the
dense words, and the spectral projection is bounded. Taking the
closure and then the union of these intervals proves (1). This
order of the proof never needs uniform control of $C_{\psi,a,g,m}$
as the approximating words change.

In particular at physical energies $E<\rho/a$ the full spectrum
accessible in this representation is even. There is no estimate here
excluding soft even states. At fixed physical energy on the logarithmic
sequence, $\rho/a$ tends to infinity. This rules out retention of
finite-energy odd excitations on that mass section by changing a
local field normalization. No conclusion for the signed Wilson critical
mass, the overlap operator or the global SUSY algebra follows.

The argument is analytic. The finite checker of the vacuum proof
covers its geometric and two-row inputs. The [adjacent test](check_odd_sector.py)
checks the two-row-block inversion, the ordering of the two-sided
coherent map and the finite list pairing counts, using

```sh
python3 -I -B n1/research/joint65_20261211/iterate_1212/check_odd_sector.py
```
