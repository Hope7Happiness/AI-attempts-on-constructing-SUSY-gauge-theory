# Full second connected real jets by fixed-Gaussian reweighting; inverse-closed dependency atoms

Human operator: Li Botao. Author: ChatGPT GPT-6.2, 11 December 2026.
Input main e0db2ff6877dbcad0645d7fe72ad54e410580f7c (#434);
continuation of draft PR #435 at 049d8c47371b0e830cbcda7c1d310e4c7c94013d.
Workstreams #134, #270, #305; C14/C15/C18. Existing joint65 packet.
This is a candidate for distinct analytic review, not an accepted proof or
a scoring submission. No ownership, ledger, field or source changes.

Two advances: (i) a complete connected real-jet bound for the translated
nonquadratic integral, via an exact fixed-background reweighting which
does not differentiate a residual Pfaffian term by term; (ii) an
inverse-closed finite-dependency matrix algebra, applicable to the actual
intrinsic stationary overlap reference and, conditionally on an actual
first-output dependency supplier, to both inherited quadratics and all
Gaussian source blocks. The first result uses the connected-tree lemma
in the preceding draft, whose review is still pending. These are
different norms: a real-jet majorant does not establish actual finite
functional dependency.

## 1. Exact Gaussian reference change with every source

Use the original full lifted exponent in the reviewed
[second lift](second_inherited_lift.md), Section 5. At a fixed real
coarse background B and in its actual right-exponential real coordinates
z, separate the full first scalar (unchanged) and write the exponent
before integrating chi as

\[
\begin{split}
 {\cal A}(z,\chi,\chi_2,\eta)
 ={}&\frac{s}{2}\chi^TC_1L_2(B(z))\chi\\
 &+(\eta^TM_1(B(z))-s\sqrt3\,\chi_2^TC_2Q_2(B(z)))\chi\\
 &+\frac{s}{2}\eta^TH_1(B(z))\eta
   +\frac{3s}{2}\chi_2^TC_2\chi_2 .
\end{split}                                                     \tag{1}
\]
The rest is exactly I(B(z),chi,eta) as in that proof. In particular
no higher-degree interaction or source coefficient has been dropped.
Work with factorial-normalized real coarse jets of a prescribed finite
order k, as in the reviewed
[actual inherited real response proof](overlap/inherited_lift_real_responses.md).
Only the commuting mark degree is truncated for this calculation of
derivatives. All fields and original source variables remain in their
complete exterior algebra.

At z=0 use the actual covariance and actual full linear mean of the
[preceding connected proof](second_connected_and_local_dependencies.md),
equation (1):
\[
 {\cal C}_0=-sL_2(B)^{-1}C_1^{-1},\qquad
 T_0=\sqrt3L_2(B)^{-1}Q_2(B)^\dagger\chi_2+
            sL_2(B)^{-1}C_1^{-1}M_1(B)^T\eta .
\]
Do the complete Berezin translation chi=xi+T_0, fixed at the
reference B rather than differentiated in z. Define the positive-mark
even polynomial and the translated full interaction
\[
 P(z,\xi,\chi_2,\eta)=({\cal A}(z)-{\cal A}(0))(\xi+T_0,\chi_2,\eta),
 \qquad I_0(z)=I(B(z),\xi+T_0,\eta).                            \tag{2}
\]
In particular P contains the difference of the actual inherited mixed
row, the actual contact, the second average and the full actual
quadratic. The constant in xi resulting from translating each term is
included. No assumption that these mixed terms commute as matrices
is made; the exponents commute because they are even Grassmann
polynomials.

Let E_0 be expectation in the complete normalized Berezin Gaussian
with covariance C_0. Translation invariance of the finite Berezin
integral and completion at z=0 give the two exact identities
\[
\begin{split}
 \int d\chi\, e^{{\cal A}(z)+I(B(z),\chi,\eta)}
 &= \left(\int d\chi\,e^{{\cal A}(0)}\right) E_0e^{P+I_0},\\
 \int d\chi\,e^{{\cal A}(z)}
 &= \left(\int d\chi\,e^{{\cal A}(0)}\right) E_0e^P .
\end{split}                                                     \tag{3}
\]
Here the shared factor is the *entire* z=0 Gaussian integral as an
external polynomial; it contains its Pfaffian and every reference
mixed/contact term. It is invertible because its body is nonzero.
Consequently the logarithm W(z) of the actual normalized translated
nonquadratic Gaussian integral (equation (1) of the preceding draft
at background B(z)) satisfies
\[
 \boxed{W(z)=\log E_0 e^{P+I_0}-\log E_0 e^P.}                  \tag{4}
\]
For real z near zero the identity holds in the actual exterior algebra
on the chosen logarithm branch; the estimates below also establish
that branch for the body. It follows as an exact real jet identity
even if the first output is merely smooth. In the full second
logarithm the actual Gaussian logarithm at z remains present:
the right of (4) is added to it, not substituted for it. In particular
the inherited contact in (1) cannot be dropped from the full output
merely because its source-only difference cancels between two terms
of (4). There is no reweighting of the original physical gauge law.

## 2. Rooted marked connected bound

Use precisely the path costs A,D,L,U,J,h,R and positive support
exponent a of (2)-(3) in the preceding connected draft, at the fixed
B and with the fixed translation T_0. The real-mark norm now sums
the absolute factorial-normalized coefficients times rho to the
total mark degree, with the actual mark attachments included in
the connected support. Products take unions of their connected
supports when they touch, multiply the mark weights, and discard
only terms of mark order greater than k. This is a submultiplicative
coefficient norm on the finite jet algebra. The connected-tree proof
uses only multilinearity in the coefficients, the Grassmann parity,
and the unmarked covariance C_0, so it extends literally to these
commuting marks. More explicitly, each coefficient mark and its
attachment is part of the translated vertex support before applying
the Wick tree formula; no differentiation of the residual
interpolated Pfaffian is necessary.

Let epsilon be the full rooted real-jet norm of I before translating,
at retained radius h and the stated original-source radii.
Let p be the corresponding norm of the positive-mark difference
of the complete polynomial (1), with the same h. The norm of P
after translation is at most 2p and the norm of I_0 is at most
2 epsilon, by the path insertion argument of Section 1.1 of the
preceding draft. That argument also counts a root on a mark
attachment: it is a root of the original atom, so it incurs no
additional marked covariance price. Source-only atoms are allowed.
The covariance path cost J is unchanged. Take
\[
                 16J(\epsilon+p)\le\frac12 .                 \tag{5}
\]
The two connected series in (4) converge in the same rooted norm.
The subtraction can be bounded more sharply than two separate
majorants, retaining the actual smallness of I. Indeed in the
difference of the n-vertex multilinear tree coefficients all terms
with only P vertices cancel exactly. In its telescoping expansion
mark one occurrence of I_0, and use either P or P+I_0 at every
remaining vertex (the exact ordered telescoping identity).
The rooted leaf-sum proof of the preceding draft is valid with
different vertex norms: each vertex simply contributes its own
factor, and the incidence factorial and root-path bounds are
unchanged. It therefore gives, writing E=2(epsilon+p),
E_I=2 epsilon and x=8JE, a first order bound E_I and
\[
  2n E_I x^{n-1},\qquad n\ge2.                               \tag{6}
\]
This follows equally for a root on the marked-I vertex, on
another vertex, or on a covariance path: the bound is a product
of the vertex budgets, not a bound that assumes the root occurs
at the I vertex. The labelled tree incidence sum and the factor
1/n! are exactly those in the original argument.

Since x<=1/2, summing (6) yields the complete marked bound
\[
 \|W\|_{\le k,\rho,a}
 \le E_I\left[1+2\left((1-x)^{-2}-1\right)\right]
 \le 7E_I=14\epsilon .                                      \tag{7}
\]
Thus every order n<=k of the actual normalized interaction
logarithm has the corresponding summed-root derivative bound
14 epsilon n! rho^{-n}, with all location choices and all
Grassmann degrees included. For mixed multiindices the exact
factorial product can be used instead of n!. This is not a
Cauchy estimate in a complexified smooth collar.

There is a common positive radius for P. At any old radius
rho_0 at which its marked coefficient norm is bounded by p_0,
all its terms have at least one real mark, so for
0<rho<=rho_0,
\[
                         p\le(\rho/\rho_0)p_0.              \tag{8}
\]
Take epsilon<=1/(64J) and
rho/rho_0<=min(1,1/[64J(1+p_0)]). Then (5) holds.
The positive radius may depend on k; no all-order radius is
claimed. All constants here are conditional lifted constants,
not original-vacuum normalization constants.

### Actual overlap and Wilson inputs

For overlap at m=0, use the reviewed actual second lift and
its [real-response bounds](overlap/inherited_lift_real_responses.md),
equations (1)-(3), (7)-(10), on their strict reduced intrinsic
domain. They give the uniform unmarked covariance norm
15676416 and finite path row/root costs at sufficiently small
a. The real output extraction and the even coupling remainder
give the complete first logarithmic coefficients of D_1,M_1,H_1
and the interaction in factorial-normalized marks at any
prescribed fixed finite order. The first-output extraction,
Section 2, permits the retained radius to be chosen first.
Thus the positive-mark polynomial in (1) has a finite p_0
at the enlarged fixed radius required by the preceding draft.
The scalar first logarithm is not in P: it is carried in the
full output and has its separate exact g^{-2} and log g prices.

More precisely, use the first-output norm selection (6) of the
preceding draft, now with the prescribed finite real jet order.
The even remainder (R) is explicitly in that marked norm.
The source-free stationary endpoint is exactly quadratic;
for arbitrary orbit-dependent rows its higher endpoint
coefficients have positive original-source degree. At fixed
large retained radius their marked norm is finite by full real
output extraction. Reducing their common positive source radius
by delta pays at least delta, with no change of their physical
coefficients. Hence the same selection gives
epsilon<=C_{h,k}g^2+delta C_{h,k,endpoint} for these input
families. The source-dependent endpoint is not called order
g^2. Choose the positive radii and then g so that epsilon
is at most 1/(64J); reduce the real mark radius by (8).
The bound (7) now applies to the actual translated second
overlap interaction at fixed B, including the scalar and new
quadratic terms it generates. This application depends on
review of the first-output enlarged-radius and connected-tree
claims in PR #435. It does not assert a new reviewed result.

On Wilson the same identities and bound apply with its actual
hard-product covariance (inverse bound 559872) whenever the
first hard-law marked interaction is small at the requisite
radius and its complete positive-mark quadratic budget is
finite. Neither the corresponding hard-law marked input nor
its smallness is supplied by the older auxiliary averaged
compact kernel proof. The transfer is explicitly conditional.
Every physical factor of spacing, coupling and current mixing
in the source rows is retained; a fixed raw-source radius is
not an estimate for the full physically normalized hierarchy.

## 3. An inverse-closed algebra of genuine finite dependencies

The following separate lemma addresses a difficulty not solved
by real jets. It uses actual functions on the intrinsic domain,
not local derivative majorants. It generalizes the finite-chunk
inverse argument of the stationary-center part of the preceding
draft to matrices which are *not* themselves finite range.

For any full matrix A on a four-dimensional torus with a fixed
finite coordinate multiplicity per site, suppose each entry is
an absolutely convergent sum of actual functions on connected
finite site sets Y containing the entry endpoints and every
link on which that function depends. Links can be included by
both endpoint sites. Use a positive exponent b and the maximum
of the two norms
\[
 \sup_i\sum_{j,Y}|e^{b|Y|}|\sup_B |A_{ij,Y}(B)|,\qquad
 \sup_j\sum_{i,Y}|e^{b|Y|}|\sup_B |A_{ij,Y}(B)|,               \tag{9}
\]
and the corresponding root norm
\[
 \sup_x\sum_{i,j,Y\ni x}e^{b|Y|}\sup_B|A_{ij,Y}(B)| .        \tag{10}
\]
The harmless bars around the exponential in (9) only emphasize
its positivity. All suprema are over the same intrinsic domain.
The labels Y can retain multiple contributions with identical
support. Products are expanded as matrix products with connected
unions at the intermediate index. These norms obey the usual
row/column product bound and the rooted product rule (3) of
the reviewed real-response proof, now for genuine functions:
split a root according to which factor contains it and sum
the other by its row or column bound. No translation symmetry
of A is needed. Identity and adjoint preserve the algebra
(the adjoint exchanges row and column budgets).

Suppose A has a uniform bound ||A||op<=M and uniform accretivity
Re A>=alpha 1, alpha>0, throughout the same domain. Choose
t=alpha/M^2. Then
\[
 E=1-tA,\qquad \|E\|_{\rm op}^2\le1-\alpha^2/M^2<1 .        \tag{11}
\]
If the right side is zero use any fixed 0<lambda<1 as the
bound; otherwise take lambda=sqrt(1-alpha^2/M^2).
Use the given atom representation for E, including the
onsite identity. At some b>0 its row/column and rooted norms
are finite. Let E_R be the sum of exactly those atoms with
|Y|<=R, where R is a positive integer. This is only an auxiliary
convergent series split, not a change to the physical matrix.
The tail in the row/column norm at b/2 is at most
\[
           e^{-bR/2}\|E\|_b .                               \tag{12}
\]
In particular it also bounds the operator norm of the tail
at each B, by the Schur bound. Thus for all sufficiently
large R, ||E_R||op<=lambda'=(1+lambda)/2<1.

Each entry of E_R^q is now a genuine function of finitely many
links in a ball of radius qR+R about its row anchor. Indeed
every atom of E_R lies within distance R of either endpoint
and the intermediate indices of a q-factor word advance by
at most R at each step. Infinite sums over labels in this
finite ball converge absolutely and are functions only of
those links. Group the *entire* evaluated entry into a single
atom on this ball. This regrouping is crucial: bounding
individual path suprema would not inherit operator contraction.
The ball contains both endpoints, and on short tori cardinality
only decreases under identification. Write d for the fixed
coordinate multiplicity per site. The zero-exponent row and
column norms of these grouped entries are at most
\[
            d(2qR+2R+1)^4(\lambda')^q.                      \tag{13}
\]
For the column estimate the row-anchor ball moves with the
row, but the set of possible rows has the same distance
count. Its full rooted norm is finite for fixed R,q: the
row anchor must lie in the root ball of radius qR+R and
the other endpoint in its own ball. This gives at most the
square of the finite coordinate-count bound in (13).

Choose q=ceil(c log(R+2)), with fixed c>5/[-log(lambda')].
Then (13) tends to zero. Let M_1=max(1,||E||_b) in this paragraph
only (this local constant is not the inherited source matrix
of (1)). The exact noncommuting identity
\[
 E^q-E_R^q=\sum_{j=0}^{q-1}E^j(E-E_R)E_R^{q-1-j}           \tag{14}
\]
has row/column norm at b/2 at most
q M_1^q exp(-bR/2), which also tends to zero.
Every support in (14) is a genuine connected union, and
its root norm at b/2 is finite for each finite R,q by the
same product rule. Choose R large enough that (13) is at
most 1/8 and this tail bound is at most 1/4.
Fix that R and q. Reduce the exponent to a>0 no greater
than b/2, with exp(a times the ball cardinality)<=2.
The sum of the grouped part E_R^q and the *entire* remainder
(14) now represents the actual E^q, with
\[
                   \|E^q\|_a\le1/2,\qquad B_a(E^q)<\infty. \tag{15}
\]
Here B_a denotes (10). Equation (15) is a bound on a particular
atom representation, not merely on the evaluated operator.
All constants are volume independent if the original budgets,
M and alpha are.

Finally expand the literal identity
\[
 A^{-1}=t\left(\sum_{j=0}^{q-1}E^j\right)
                     \sum_{\ell=0}^\infty(E^q)^\ell.        \tag{16}
\]
Use the grouped-plus-tail representation (15) for each chunk.
Its row/column series is geometric; its rooted series is
bounded by B_a(E^q) sum_{\ell>=1} ell (1/2)^{ell-1}
=4 B_a(E^q). The finite short prefactor has the original
finite norms. Consequently (16) is an absolutely convergent
genuine finite-dependency representation of the full inverse
with both budgets finite. The identity follows at every B
from (11); no eigenvector, physical mode, or sector is removed.

The same proof applies to a power series in E with coefficients
bounded by one: write the exponent of E as q ell+j, 0<=j<q,
and use (15) and the fixed finite short powers. The row/root
sums converge, including with any fixed polynomial in ell.
For a uniformly positive Hermitian A, use this with the
binomial series (1-E)^(-1/2) (coefficients binom(2n,n)/4^n<=1)
to obtain A^(-1/2), with the exact factor sqrt(t).
For a uniformly accretive A the principal logarithm is
-log(t)1-sum_{n>=1}E^n/n; hence it has the same genuine
dependency representation. Its trace inherits a rooted scalar
bound directly from (10) by summing diagonal entries. For an
oriented charge-compatible Majorana A, one half that trace
is the logarithm of the Pfaffian relative to the fixed
charge orientation on the accretive homotopy. Indeed the
derivative of the two logarithms along the homotopy
(1-u)1+uA agrees by the full Pfaffian identity, and both
vanish at identity. This is not a determinant-square change
of the measure.

## 4. Applying the dependency algebra without confusing it with the quantum gas

The preceding draft establishes (pending its review) a
genuine dependency series for the actual overlap intrinsic
stationary free-log center, with a weighted anchored bound
and an unused exponent giving the full rooted bound. A
fixed finite word evaluated there has genuine dependency
atoms by the same absolute Taylor composition used for the
stationary action. The analytic derivatives of that local
word, including the stationary Hessian entries, have the
same property. Translation-covariant local templates and the
unused exponent pay the sum of translated anchors as in that
draft. Products with finitely many unitary link words keep
the actual support and holonomy. In particular the stationary
Wilson kernel H_0 of the overlap polar formula is in (9)-(10).
Its full adjoint product H_0^dagger H_0 has a uniform positive
gap on the reduced intrinsic cap by the proof of (9) of the
reviewed second lift. The binomial part of Section 3 above
therefore supplies the full stationary half-overlap
D=(1+H_0(H_0^dagger H_0)^(-1/2))/2 as a genuine dependency
series. No complex analyticity of the physical collar is used.

Use the same positive gap of the original stationary first
lift L=D+Q_1^dagger Q_1 and its actual finite-word Q_1.
Section 3 supplies the genuine stationary inverse and
log Pfaffian, as well as the stationary full retained,
mixed and contact blocks by their exact matrix products
in the reviewed lift. Here raw stationary source rows must
have actual finite-dependency representations with finite
budgets (as for the fixed covariant local words after their
physical prefactors are included); arbitrary whole-history
rows are not assigned such a budget. The stationary Hessian
determinant in the exact endpoint (5) of the first even
remainder is covered by the positive-Hermitian log version
of Section 3. The full classical action remains multiplied
by g^{-2}. The smooth physical collar evaluated at the
stationary center is not inferred to belong to this algebra
by analytic Taylor composition. It needs its own genuine
dependency argument, as do the actual compact gas and orbit
integration.

For the actual integrated quadratic L_2 on either route,
Section 3 gives a new conditional transfer: as soon as the
actual D_1 has a genuine weighted dependency representation
(9)-(10), the reviewed full accretivity bound implies that
its inverse and Pfaffian scalar belong to that algebra.
If M_1,H_1 have the same genuine budgets, all three exact
second Gaussian blocks (14) of the reviewed lift and the
full translation are in the algebra by products and sums.
This transfer does not assume a small perturbation of a
flat or stationary matrix, nor does it require a preexisting
finite-range approximation to its inverse. It does not
turn the reviewed real-response bounds into actual
dependency atoms: (9)-(10) on the integrated input is a
separate hypothesis. The fixed-B residual Pfaffian in the
connected-tree proof still needs an actual dependency
representation or a different connected integration
argument in that norm. The next compact complement remains
unproved.

## 5. Exact checks and scientific boundary

The adjacent check_second_marked_reweighting.js was executed
in the tool-enabled JavaScript runtime: 114109 exact
assertions passed. The checker uses complete finite exterior
algebra on four integrated and four external coordinates
with two commuting real marks through order two. It compares
direct full Berezin integration against fixed-reference
translation/reweighting, including independent mixed rows,
contacts, mixed mark derivatives and higher interactions;
it reconstructs the original numerator from the unmodified
Gaussian denominator and the difference logarithm.
It also tests the difference-tree telescoping bound on
integer budgets and the exact noncommuting power-splitting
and finite chunk identities. These are algebra fixtures, not
physical lattice gauge integrals, not proofs of analytic
uniformity, and not an independent analytic review.
Reproduce with node n1/research/joint65_20261211/check_second_marked_reweighting.js.

The proof and checker are additions to the same open draft
PR #435, no new workstream or scoring PR. A distinct review
must check the earlier connected-tree and enlarged-radius
claims, the marked norm extension (5)-(7), the exact
normalization (3)-(4), and the regrouping/decay constants
(12)-(16) before acceptance. The original physical
critical-trajectory gluino/current source upper ratios,
the hard Wilson small interaction input, the actual
quantum finite-dependency output, and the next overlap
compact complement remain open. Canonical scores remain
Wilson 1502/25 and overlap 287/5. No duplicate component
credit, altered criteria, or arbitrary-depth claim.
