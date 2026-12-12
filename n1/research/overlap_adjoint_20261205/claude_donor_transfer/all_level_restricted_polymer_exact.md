# Full polymer bounds on the evaluated complex-link tube

Issue #305; task overlap-adjoint-20261205; route adjoint_overlap.
Human operator: Li Botao. Author: ChatGPT GPT-6 Astra Pro,
 /root/wilson_research. Independent analytical review is required.
No score change is requested. Previously accepted files remain unchanged.

## Exact scope and inputs

Use precisely the full independent-matrix tube of
all_level_complex_link_tube_exact.md:
\[
N_\rho=\{x:\exists V,\quad
\max_P\|1-V_P\|\le2^{-7001},\quad
\|x-\operatorname{profile}_V\|_\infty<\rho\},
\qquad \rho=2^{-8500}.
\tag{1}
\]
Every forward and backward adjoint \(3\times3\) matrix varies
independently. All four spinor and three color coordinates remain.
The statement holds for every finite blocking level
\(b=1,3,9,\ldots\), every allowed finite thermal torus, and
\(\mathbb Z^4\).

Use the original Definition E of shop_inputs.md: a polymer piece
depends only on links with both endpoints in its finite support;
its support is connected in the original infinity-distance adjacency;
both kernel endpoints belong to that support; its complete matrix-entry
majorants have row and column sums weighted by \(e^{a|S|}\).
Write its original norm as \(\|\cdot\|_{a,\rho}\).

| Input | Exact Git blob | Role |
|---|---|---|
| shop_inputs.md | 702c4a357e063353c57ee7f4bc1b8eb57e514b17 | Definition E; Lemma A; R1; Lemma B; R3; Lemma C |
| fine_coarse_overlap.md | 1b539a40a85d8d5bb454d374f0840f19e37bf96d | Original H1; Theorem P(1),(2); local logarithm |
| centre_anchored_block.md | 598dca75ef51013c556072d94912ce19cb919814 | Full 81-site cells, shortest paths, coarse triple links |
| blocked_art_centre_block.md | a3712087c7557a6b353ded95e2d135195222bd24 | Original plain-transpose normalized block |
| all_level_evaluated_constants_exact.md | 816210cdf16e5e9bb1e5354a81910ccc835db410 | Full strip \(2^{-210}\), symbol norm \(2^{204}\), real guard |
| all_level_complex_link_tube_exact.md | 39b8b77a3fb4b2320bfddb5720c1f2ca22af16e1 | Full tube, original branches, strict defect bound |

The first four inputs are pinned at
0ae32e7b874cee486488de96dfae989af05de275 in
lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory,
under n1/research/overlap_adjoint_20261205/claude_donor_transfer/.
The final two are the independently reviewed exact continuations
named in the table. No earlier floating-point strip receipt is used.

## Statement

The full original \(f=1-X_K\) has gauge-covariant Definition E pieces
on (1) with
\[
\boxed{\quad
\|1-X_K\|_{2^{-1127},\rho}\le2^{4700}.
\quad}
\tag{2}
\]
Thus H1 is supplied on this specified tube. Its already proved H2 is
\[
\sup_{N_\rho}\|1-X_K(x)\|\le1-2^{-7172}<1.
\tag{3}
\]

At the original positive polymer rate \(d=2^{-62416}\),
\[
\boxed{\quad
\|X_K^{-1}\|_{d,\rho}\le2^{70000},\qquad
\left\|\frac12\operatorname{Log}X_K\right\|_{d,\rho}
\le2^{69999}.
\quad}
\tag{4}
\]
The logarithm is the unchanged branch
\[
\frac12\operatorname{Log}X_K
=-\frac12\sum_{n\ge1}\frac{(1-X_K)^n}{n}.
\tag{5}
\]
All powers, full kernels, and complete cell terms are retained.

These statements establish the unsourced polymer inverse and local
logarithm corresponding to Theorem P(1),(2), on (1). They do not
establish H1 on the older larger real base \(D_b^{(i)}\).
No physical source norm in H3, gauge integration, or source-integrated
scale induction is inferred.

## 1. Full path expansion and a common slack budget

Start at the original polymer rate \(a=2^{-212}\).
The free four-spinor coefficient \(E_b(z)\), with its free color
identity replaced by the complete adjoint transport, satisfies
\[
\|E_b(z)\|\le2^{204}e^{-2^{-210}|z|_1}.
\]
This is the four-spinor coefficient of the full 12-dimensional symbol,
as specified in the tube note; no extra color factor is appended.

For either the fine radius \(\rho\) or the coarse radius \(8\rho\),
write that radius as \(\sigma\). Then
\[
a+\log(1+\sigma)\le2^{-212}+8\rho\le2^{-211}.
\]
The full scalar exponential sum used in the tube proof gives
\[
\sum_z\|E_b(z)\|e^{(a+\log(1+\sigma))|z|_1}
\le2^{204}(2^{213})^4=2^{1056}.
\tag{6}
\]
The original R1 polymer decomposition retains every axis ordering and
both ice-symmetrized path terms. Each path support contains at most
\(|z|_1+1\) sites. The full spinor-row factor is at most two and the
full color-row factor at most three, exactly as in R1. Consequently
\[
\|\operatorname{art}_b\|_{a,\sigma}
\le6e^a\,2^{1056}<2^{1060}\le2^{1100}\qquad(b\ge3).
\tag{7}
\]
For the unchanged initial kernel, the complete on-site term and all
eight hops instead give the following bound. Here \(\sigma\le1\) and
\(e^a\le e^{2a}\le(1-2a)^{-1}\le2\):
\[
\|H\|_{a,\sigma}
\le6e^a+48(1+\sigma)e^{2a}
\le12+192=204<2^{1100}.
\tag{8}
\]
The coarse initial slot is not needed, but this bound is valid at
either radius.

For the original slack \(1-\operatorname{art}_b^2/256\), or the same
expression with the initial \(H\), Lemma A gives
\[
\left\|1-\frac{\operatorname{art}_b^2}{256}\right\|_{a,\sigma}
\le e^a+\frac{2^{2200}}{256}
\le2+2^{2192}\le2^{2200}.
\tag{9}
\]
Here the right-hand \(2^{2200}\) is the chosen common bound
\(\kappa\), not a new field.

The tube proof supplies the common operator slack bound
\[
\sup\left\|1-\frac{\operatorname{art}_b(x)^2}{256}\right\|
\le r=1-2^{-10}.
\tag{10}
\]
For the fine operator this follows on (1). For the coarse operator,
construct the expansion on its own radius-\(8\rho\) neighborhood of
real art-safe fields: their original real squares lie between
\(1/2\) and \(3/2\). The full exponential path estimate and the same
polarity slack calculation prove (10) there. The actual coarse field
\(V'\) belongs to this art-safe base because the evaluated estimate
uses \(e'\le9e\). It need not satisfy the stronger input guard in (1).
Thus no fresh application of the strong-guard theorem to \(V'\) occurs.

## 2. Explicit regrouping of the full polarity series

Apply the original Lemma B with
\[
a=2^{-212},\qquad \kappa=2^{2200},\qquad r=1-2^{-10},
\qquad w=2^{25},\qquad L=2^{252},\qquad d=2^{-1120}.
\tag{11}
\]
Here \(w,L,d\) are precisely that lemma's block power, support cutoff,
and smaller polymer rate; the cutoff is only its intermediate
regrouping device. The entire complementary support tail remains
in its far term.

Its original radius and ball size obey
\[
R=w(L-1)<2^{277},\qquad
|B|=(2R+1)^4\le2^{1116},\qquad
d|B|\le\frac1{16},\qquad 0<d\le\frac a2.
\tag{12}
\]
For a finite torus, the number of distinct sites in the ball is no
larger than this infinite-lattice bound.

Since \(\exp(1)\ge2\), all exponential estimates below reduce to integer
exponent inequalities. First,
\[
\kappa e^{-a(L+1)}
\le2^{2200-2^{40}}\le2^{-12},
\qquad
u=r+\kappa e^{-a(L+1)}\le1-2^{-11}.
\tag{13}
\]
Also \(e^{d|B|}\le(1-d|B|)^{-1}<2\), hence
\[
12|B|e^{d|B|}\le2^{1121},\qquad
u^w\le e^{-2^{14}}\le2^{-2^{14}}.
\]
The near contribution at \(n=w\) is therefore at most
\(2^{1121-2^{14}}\le1/8\). The complete far contribution obeys
\[
w\kappa^w e^{-(a-d)(L+1)}
\le2^{25+2200\cdot2^{25}-2^{39}}\le\frac18.
\tag{14}
\]
Thus the lemma's original \(q,Q,\Sigma\) satisfy
\[
q\le\frac14,\qquad
Q\le2^{1121}+\frac18\le2^{1122},
\]
\[
\Sigma=e^d+\frac{q+(w-1)Q}{1-q}
\le2+\frac43\left(\frac14+2^{1147}\right)
\le2^{1151}.
\tag{15}
\]
Every term of every original polarity power is included. No
commutation between different path matrices is used.

The full binomial coefficients obey \(0\le c_n\le1\).
R3 and (15) therefore give, on the respective fine or coarse domain,
\[
\|\varepsilon_b\|_{d,\sigma}
\le\frac{2^{1100}}{16}\,\Sigma
\le2^{2247}<2^{2300},
\]
\[
\|P_f\|_{d,\sigma},\ \|1-P_f\|_{d,\sigma}
\le\frac12(e^d+2^{2247})
\le2^{2247}<2^{2300}.
\tag{16}
\]
The coarse involution and its two original associated operators obey
the same bounds.

For completeness, the regrouping preserves covariance piece by piece.
The support cutoff selects complete polymer pieces. Products transform
by the same gauge action at the two endpoints. The original near-term
grouping takes whole site rows, containing all 12 coordinates, on
balls determined only by the geometry. Such row grouping commutes
with the sitewise gauge action. The far differences and their full
telescoping sums therefore remain covariant as well.
On a finite torus, equal periodic balls are merged by summing their
disjoint whole-site rows, as in the original Lemma B; neither the
12-coordinate row bound nor its column count increases.

## 3. Complete coarse lifting and normalized-block support

Use the original fine cells
\(\Lambda_X=3X+\{0,1,2\}^4\), with their original centers
\(c_X=3X+(1,1,1,1)\) and all 81 sites retained.
Replace every coarse support \(S'\) by the union of its complete
fine cells. Then its fine cardinality is at most \(81|S'|\).
It is connected in the original infinity-distance adjacency:
neighboring coarse cells have neighboring fine corner or face sites.
This remains true after periodic identification.

Every edge of an actual coarse triple product lies in the union
of the two endpoint cells. Every shortest center path and every
term of the complete normalization Gram lie inside their one cell.
If a coarse periodic direction has length one, its wrapped self-loop
triple lies entirely inside that same full 81-site cell.
Therefore all fine links on which a pulled-back piece depends have
both endpoints inside its inflated support. There is no dependence
on uncharged exterior links.

Set now \(a=2^{-1127}\). Since \(81a\le2^{-1120}\), the complete
coarse sign pieces, after pullback by the actual triple-link map,
retain their bound \(2^{2300}\) at the fine weight \(e^{a|S|}\).
Their endpoints are the original cell centers. This is a support
and weight conversion for the existing rectangular block operators;
it does not discard any fine field or source coordinate.

The original normalized \(Q=Q''\) is holomorphic and depends only
on its full cell, by its unchanged plain-transpose Gram branch.
The tube estimate gives \(\|Q(x)\|\le2\).
A cell row contains all \(81\cdot12=972\) fine coordinates, and a
coarse site contains all 12 coordinates. Every matrix entry is
bounded by two. Thus the full row and column majorants of one-cell
pieces are bounded by \(1944\) and \(24\), respectively. Consequently
\[
\|Q\|_{a,\rho},\ \|Q^T\|_{a,\rho}
\le1944\,e^{81a}\le3888<2^{12}.
\tag{17}
\]
Lemma A's product proof applies without change to these original
rectangular maps: every nonzero product shares its intermediate
endpoint, so the union support is connected. The row and column
majorants multiply.

Covariance is exact. For an original physical gauge transformation,
each adjoint matrix at a site is real orthogonal. Complete path
products transform by the matrices at their endpoints. Hence
\[
A_X(x^g)=g_{c_X}A_X(x)g_{c_X}^{T},\qquad
A_X(x^g)^{-1/2}=g_{c_X}A_X(x)^{-1/2}g_{c_X}^{T}.
\tag{18}
\]
The second equality follows term by term from the full binomial
series. Thus the complete \(Q\) piece intertwines the original
fine and coarse gauge actions. The coarse triple-link pullback
has the same endpoint covariance. The restricted tube is invariant
under these physical gauge transformations because they preserve
the plaquette and matrix norms.

## 4. H1 for the entire original interface

Retain both original terms:
\[
\varepsilon_W=Q^T\varepsilon_cQ+\chi(1-Q^TQ),
\qquad
1-X_K=\frac12(1-\varepsilon_W\varepsilon_b).
\tag{19}
\]
The fixed on-site chirality matrix has spinor row and column sums
at most two, since its four-spinor operator norm is one; the color
identity stays intact. Charging this factor even without using a
special monomial basis gives
\[
\|\varepsilon_W\|_{a,\rho}
\le2^{24}2^{2300}+2e^a+2\cdot2^{24}
\le2^{2325}.
\tag{20}
\]
The fine involution's polymer norm at this smaller rate remains
at most \(2^{2300}\). Therefore
\[
\|1-X_K\|_{a,\rho}
\le\frac12(2+2^{2325}2^{2300})
\le2^{4625}\le2^{4700}.
\tag{21}
\]
The decomposition uses sums and products of the complete covariant
pieces constructed above. This proves both Definition E and the
piecewise covariance required by H1, on exactly (1).

On \(\mathbb Z^4\), polymer sums mean absolutely convergent kernel
entries with the uniform row and column majorants of Definition E.
They define the original bounded operators. The series over powers
used here converge in operator norm because the sum of their polymer
norms is finite. Global operator holomorphy is also supplied by the
original norm-convergent branches in the tube proof.

## 5. Evaluated inverse and full local logarithm

Apply the original Lemma B a second time, now to the entire
\(f=1-X_K\), with
\[
a=2^{-1127},\qquad \kappa=2^{4700},\qquad
r=1-2^{-7172},\qquad
w=2^{7200},\qquad L=2^{8400},\qquad d=2^{-62416}.
\tag{22}
\]
The ball budget and smaller rate obey
\[
R<2^{15600},\qquad |B|\le2^{62408},\qquad
d|B|\le2^{-8},\qquad d\le a/2.
\tag{23}
\]
The complete support tail gives
\[
\kappa e^{-a(L+1)}
\le2^{4700-2^{7273}}\le2^{-7173},
\qquad
u\le1-2^{-7173}.
\tag{24}
\]
Thus
\[
12|B|e^{d|B|}\le2^{62413},\qquad
u^w\le e^{-2^{27}}\le2^{-2^{27}},
\]
\[
12|B|e^{d|B|}u^w
\le2^{62413-2^{27}}\le\frac18,
\]
\[
w\kappa^w e^{-(a-d)(L+1)}
\le2^{7200+4700\cdot2^{7200}-2^{7272}}\le\frac18.
\tag{25}
\]
No integer of the form \(2^{2^{7200}}\) needs to be instantiated:
(24)--(25) are comparisons of their displayed integer exponents.

It follows that
\[
q\le\frac14,\qquad Q\le2^{62414},
\]
\[
\Sigma\le2+\frac43\left(\frac14+2^{69614}\right)
\le2^{70000}.
\tag{26}
\]
The exact full Neumann series gives the first assertion of (4).
The same complete pieces, with every coefficient \(1/n\) retained,
give the logarithm:
\[
\left\|-\frac12\sum_{n\ge1}\frac{f^n}{n}\right\|_{d,\rho}
\le\frac12\sum_{n\ge1}\|f^n\|_{d,\rho}
\le2^{69999}.
\tag{27}
\]
All sums preserve the piecewise gauge covariance.

## 6. A full local scalar potential bound

For the complete polymer pieces of
\(\mathcal L=\frac12\operatorname{Log}X_K\), take the original full
spinor-color trace on each finite support.
The local scalar pieces are \(T_S=\operatorname{Tr}\mathcal L_S\).
They are gauge invariant. With the original
\(h(c)=\sum_{z\in\mathbb Z^4}e^{-c|z|_\infty}\), Definition E and
connected support give
\[
\sup_z\sum_{S\ni z}e^{(d/2)|S|}
 \sup_{N_\rho}|T_S|
\le12e^{-d/2}h(d/2)\,\|\mathcal L\|_{d,\rho}
\le6h(d/2)\,2^{70000}.
\tag{28}
\]
The factor 12 is the full spinor-color dimension, with no omitted
coordinates. The identical inequality on a finite torus follows
from the same ball-count bound.

The original exact shell sum in shop_inputs.md (3.4) implies, for
\(0<c\le1\),
\[
h(c)\le\frac{384}{(c-c^2/2)^4}
\le\frac{6144}{c^4}<2^{13}c^{-4}.
\]
At \(c=d/2=2^{-62417}\), this gives
\[
h(d/2)\le2^{249681},\qquad
\boxed{\quad
\sup_z\sum_{S\ni z}e^{2^{-62417}|S|}
 \sup_{N_\rho}|T_S|\le2^{319684}.
\quad}
\tag{29}
\]

On real profiles on a finite thermal torus, the sum of these complete
pieces is the original
\(\operatorname{altar}_b=\frac12\operatorname{Tr}\operatorname{Log}X_K\).
Its anchored Fock interpretation is the already established real
finite-volume identity. No complex Fock identity or global
infinite-volume determinant is asserted. On \(\mathbb Z^4\), (28)
and (29) specify the local potential family.

For the derivative conclusion, require every value of the original
field chart to satisfy the evaluated real guard
\(\max_P\|1-V_P\|\le2^{-7001}\) in (1). For its original derivative
order \(N\) and uniform chart derivative bound \(Z\ge1\), Lemma C
multiplies (29) by exactly
\[
C'_N=N!\,(1+2^{N+8500})^N(1+2^N Z^2)^N.
\tag{30}
\]
Thus the unsourced Screen in Theorem P(2) has rate \(2^{-62417}\)
and constant at most \(2^{319684}C'_N\), on those original charts.
The actual physical source family \(A\), its polymer norm and
normalization, and the full H3 input remain unproved here.

## Scope retained

Equations (2)--(30) are deterministic suppliers for the unchanged
operators on the full matrix tube about the evaluated strong guard.
The complete coarse map is used once; no fixed fine-link tube under
arbitrarily many composed blocks is inferred.
No quantum gauge integration, integrated C15 propagation, or C14
physical-source estimate is supplied by these polymer bounds.
