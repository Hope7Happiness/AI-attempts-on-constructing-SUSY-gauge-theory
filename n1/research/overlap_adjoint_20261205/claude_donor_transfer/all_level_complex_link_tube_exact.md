# An explicit complex-link tube on the evaluated coarse-field guard

Issue #305; task overlap-adjoint-20261205; route adjoint_overlap.
Human operator: Li Botao. Author: ChatGPT GPT-6 Astra Pro,
/root/wilson_research. Independent analytical review is required before
acceptance. No score change is requested. All previously reviewed
companion files remain unchanged.

## Domain and exact inputs

Use the neighborhood construction of shop_inputs.md (3.2): every forward
and backward link matrix varies independently in \(M_3(\mathbb C)\).
The real base here is the evaluated guard
\(\max_P\|1-V_P\|\le2^{-7001}\). The older real base \(D_b^{(i)}\),
which only imposes initial or blocked sign safety, is larger. This note
does not assert the estimate on the tube about that entire larger base.

Original sources are pinned at
0ae32e7b874cee486488de96dfae989af05de275 in
lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory.
Paths below are relative to
n1/research/overlap_adjoint_20261205/claude_donor_transfer/.

| Source | Git blob | Input |
|---|---|---|
| shop_inputs.md | 702c4a357e063353c57ee7f4bc1b8eb57e514b17 | Independent complex links, original tube, Definition E, full symmetrized art, and polarity series |
| centre_anchored_block.md | 598dca75ef51013c556072d94912ce19cb919814 | Complete shortest-path block, triple coarse links, and real Gram bounds |
| blocked_art_centre_block.md | a3712087c7557a6b353ded95e2d135195222bd24 | Lemma 5.2: plain-transpose holomorphic Gram and normalized block |
| adjoint_gap_slack_locality.md | e6c844c9636ae12d749a2652b044ad3333c57c9b | Initial operator on independent profiles and its real gap |
| blocked_art_safe_certified.md | 2426c84c885fe623500586c09fffe455febb58cd | T4: full path perturbation and ice-symmetrized continuation |
| fine_coarse_overlap.md | 1b539a40a85d8d5bb454d374f0840f19e37bf96d | Original H2 and H3; Theorem L(L1) real defect identity; full sourced operators |
| all_level_evaluated_constants_exact.md | 816210cdf16e5e9bb1e5354a81910ccc835db410 | Strip \(2^{-210}\), symbol bound \(2^{204}\), guard \(2^{-7001}\), inverse \(2^{3585}\) |

The generic ice and reflected-adjoint operations are also read directly
from yang-mills-group/OpenAI-chiral-20261115 at
986dd35e0c0c930b90b0cd5886fb066ff7126be0:

| Donor source | Git blob | Exact operation |
|---|---|---|
| YM/CF/Tulip/Lens.lean | 69083f010e29ce3e954bf3bd0a579d8a6cfeaf8a | \((\mathrm{ice}\,x)(\ell,u)=x(\ell,1-u)^*\); profile invariance and norm isometry |
| YM/CF/Tulip/Tag.lean | c26046e436af8f19f1133603ec655b2ceb478573 | \(\mathrm{pale}\,A(x)=A(\mathrm{ice}\,x)^*\); holomorphic reflected-adjoint operation |

The two direct donor inputs are external pinned dependencies. Pass
their checkout or source directory with `--donor-source-dir` as described
in [all_level_complex_link_tube_reproduction.md](all_level_complex_link_tube_reproduction.md).
The checker verifies both exact blobs and all seven companion input
pins; no duplicate donor source is required in this repository.

The original profile and norm are
\[
\mathrm{profile}_V(\ell,1)=\mathrm{Ad}\,V_\ell,\qquad
\mathrm{profile}_V(\ell,0)=\mathrm{Ad}\,V_\ell^{-1},\qquad
\|x\|_\infty=\sup_{\ell,u}\|x(\ell,u)\|.
\]
In this note the source's neighborhood construction is precisely
\[
N_\rho=\left\{x:\ \exists V,\quad
\max_P\|1-V_P\|\le2^{-7001},\quad
\|x-\mathrm{profile}_V\|_\infty<\rho\right\},
\qquad \rho=2^{-8500}.
\tag{1}
\]
Both orientations vary independently. All spinor and adjoint-color
coordinates, all path orderings, and all thermal factors remain.
The estimates hold for every actual finite blocking level
\(b\in\{1,3,9,\ldots\}\), every allowed finite thermal torus, and
\(\mathbb Z^4\).

## Statement

Continue the original full \(X_K\) by its full path-polynomial
continuation, polarity
series, actual triple-link coarse map, and plain-transpose normalized
block of Lemma 5.2. Then it is holomorphic on (1), and
\[
\boxed{\quad
\sup_{x\in N_\rho}\|1-X_K(x)\|\le1-2^{-7172}<1,\qquad
\sup_{x\in N_\rho}\|X_K(x)^{-1}\|\le2^{3586}.
\quad}
\tag{2}
\]
This is the H2 operator inequality on the specified tube (1).
The polymer decomposition required by H1 is not asserted.

For a complete holomorphic original source family \(A(x)\),
\[
\sup_{N_\rho}\|A(x)\|\le2^{-3590}
\quad\Longrightarrow\quad
\sup_{N_\rho}\|\mathrm{coatG}_b(x)\|\le\frac12.
\tag{3}
\]
Here \(\mathrm{coatG}_b\) is exactly Theorem S's original sourced
operator. This supplies a sufficient domain for the operator-norm part
of H3; it does not establish the family's polymer norm, covariance
hypotheses, or physical normalization.

## 1. Full exponential first moment and both path terms

Here \(E_b(z)\) is the original four-spinor Fourier coefficient.
Its free adjoint-color factor is the identity on \(\mathbb C^3\).
The evaluated strip bound was stated for the full spinor-color symbol;
it therefore also bounds the operator norm of this spinor coefficient.
In (6), that free color identity is replaced by the complete
\(3\times3\) adjoint transport \(\Theta_z\), retaining precisely all
12 spinor-color coordinates.

Let \(\eta=2^{-210}\), the already proved strip. Contour displacement
gives the full Fourier coefficient estimate
\[
\|E_b(z)\|\le2^{204}e^{-\eta|z|_1},
\qquad |z|_1=\sum_\mu|z_\mu|.
\]
At the arguments below, \(\sinh t\ge t\) and \(\cosh t\le2\). Therefore
\[
\sum_{n\in\mathbb Z}e^{-\eta|n|/2}
=\coth(\eta/4)\le\frac8\eta=2^{213},\qquad
\sum_{n\in\mathbb Z}|n|e^{-\eta|n|/2}
=\frac1{2\sinh^2(\eta/4)}\le\frac8{\eta^2}=2^{423},
\]
\[
\boxed{\quad
\sum_z|z|_1\|E_b(z)\|e^{\eta|z|_1/2}
\le2^{204}\cdot4\cdot2^{423}(2^{213})^3
=2^{1268}<2^{1280}.
\quad}
\tag{4}
\]
This follows from the complex strip, not merely the polynomial moment.
Every alias and every Fourier coefficient is retained.

For a path of length \(n\), telescope the complete matrix product:
\[
\left\|\prod_{j=1}^n x_j-\prod_{j=1}^n u_j\right\|
\le(1+\rho)^n-1\le n\rho e^{\rho n},
\qquad \|u_j\|=1,\quad\|x_j-u_j\|\le\rho.
\tag{5}
\]
The \(u_j\) are the original real-profile matrices. The path order and
every fixed thermal sign remain. For \(b\ge3\), use the entire
path-polynomial continuation of shop_inputs.md R1:
\[
\mathrm{art}_b(x)=\frac12\sum_z
\left[E_b(z)\otimes\Theta_z(x)
+\big(E_b(z)\otimes\Theta_z(\mathrm{ice}\,x)\big)^*\right].
\tag{6}
\]
The source's ice operation is conjugate-linear and isometric, fixes
real profiles, and makes the second term holomorphic in the independent
entries. Both terms obey (5); their average gives
\[
\|\mathrm{art}_b(x)-\mathrm{art}_b(V)\|
\le2^{1280}\rho,\qquad \rho\le\eta/2.
\tag{7}
\]
These path series converge in operator norm, uniformly on smaller
tubes. Thus (6) is holomorphic in all matrix directions. The same
operator-norm convergence applies on \(\mathbb Z^4\).
For the original initial kernel the eight nearest-neighbor
coefficients have norm one and the on-site coefficient is fixed, so
\[
\|H(x)-H(V)\|\le8\rho\le2^{1280}\rho.
\tag{8}
\]

Continue the actual coarse links by their triple products. The forward
coarse matrix uses the three forward matrices in source order; the
backward coarse matrix uses the three backward matrices in reverse
order. Thus both independent coarse matrices differ from their real
profiles by at most
\[
(1+\rho)^3-1=3\rho+3\rho^2+\rho^3\le7\rho<8\rho.
\tag{9}
\]
Since \(8\rho<\eta/2\), the complete coarse input satisfies
\[
\|\mathrm{art}_{3b}(x')-\mathrm{art}_{3b}(V')\|
\le2^{1283}\rho.
\tag{10}
\]
The real coarse gap follows from the evaluated theorem using the actual
inequality \(e'\le9e\). The field \(V'\) need not satisfy the same strong
guard as \(V\): only its art safety is used here, supplied by the
evaluated proof's coarse estimate \(\rho_{3b}(9e)\le1/2\).
The theorem is not applied afresh to \(V'\) as an input field.

## 2. Original polarity branches and their full differences

For either real fine or coarse sign input, the evaluated guard gives
a self-adjoint matrix with square at least \(1/2\) and norm at most 16.
The initial kernel obeys the same assertions. Its original slack
therefore has norm at most \(1-1/512\).

For this calculation let \(A_0\) denote that real sign input and
\(A=A_0+\Delta\) its entire complex continuation. If
\(\|\Delta\|\le2^{-10}\), then
\[
\left\|\left(1-\frac{A^2}{256}\right)
-\left(1-\frac{A_0^2}{256}\right)\right\|
\le\frac{32\|\Delta\|+\|\Delta\|^2}{256}\le\|\Delta\|,
\]
\[
\left\|1-\frac{A^2}{256}\right\|\le1-2^{-10}.
\tag{11}
\]
The unchanged source polarity series is
\[
\frac A{16}\sum_{n=0}^\infty
c_n\left(1-\frac{A^2}{256}\right)^n,\qquad
c_n=\frac{\binom{2n}{n}}{4^n},\qquad 0\le c_n\le1.
\tag{12}
\]
Equation (11) gives one globally defined, holomorphic, norm-convergent
branch on the tube. At a real profile it is the original sign; the
power-series identity gives its square equal to one.

Use the full noncommutative telescoping identity for each power in
(12). Since
\[
\sum_{n\ge0}(1-2^{-10})^n=2^{10},\qquad
\sum_{n\ge1}n(1-2^{-10})^{n-1}=2^{20},
\]
the full polarity difference is at most
\[
\left(\frac{2^{10}}{16}+2^{20}\right)\|\Delta\|
<2^{21}\|\Delta\|.
\tag{13}
\]
The second term uses \(\|A_0\|/16\le1\). No commutation between \(A\)
and \(A_0\) is assumed.

Equations (7)--(10) are below \(2^{-10}\) on (1). Therefore
\[
\|\varepsilon_b(x)-\varepsilon_b(V)\|\le2^{1301}\rho,\qquad
\|\varepsilon_c(x')-\varepsilon_c(V')\|\le2^{1304}\rho.
\tag{14}
\]
Each continued involution has norm at most two, by its comparison with
the real unitary value.

## 3. The complete original normalized block

Use centre_anchored_block.md D2 and the exact extension in
blocked_art_centre_block.md Lemma 5.2. Each center path has length at
most four; all shortest orderings retain their normalized average:
\[
\|\bar T_y(x)-\bar T_y(V)\|
\le(1+\rho)^4-1\le15\rho.
\]
The unnormalized block has coefficient \(1/9\) on every one of the 81
sites of a cell. Different cell rows have disjoint support.
Cauchy--Schwarz on a complete cell row gives
\[
\|Q'(x)-Q'(V)\|\le15\rho,\qquad
\|Q'(V)\|\le1,\qquad
\|Q'(x)\|\le1+15\rho\le2.
\tag{15}
\]

The source's original holomorphic Gram is
\[
A_X(x)=\frac1{81}\sum_{y\in\Lambda_X}
\bar T_y(x)\bar T_y(x)^T .
\tag{16}
\]
It uses plain transpose, not conjugate adjoint, off the real slice.
Transpose preserves the operator norm, so
\[
\|A_X(x)-A_X(V)\|
\le30\rho+225\rho^2\le45\rho.
\tag{17}
\]
This includes the full spin and color factors.

At a real profile,
\(\gamma(e)\le A_X(V)\le1\), \(1-\gamma(e)\le3e\), and
\(e\le2^{-7000}\). Hence
\[
\|1-A_X(x)\|\le3\cdot2^{-7000}+45\rho<\frac12.
\]
The original principal inverse square root is consequently
\[
A_X(x)^{-1/2}=\sum_{n\ge0}c_n(1-A_X(x))^n,\qquad
\|A_X(x)^{-1/2}\|\le2.
\tag{18}
\]
The same complete telescoping identity, with
\(\sum_{n\ge1}n(1/2)^{n-1}=4\), proves
\[
\|A_X(x)^{-1/2}-A_X(V)^{-1/2}\|
\le4\|A_X(x)-A_X(V)\|\le180\rho.
\]
Thus the original normalized \(Q=Q''\) obeys
\[
\|Q(x)-Q(V)\|
\le2\cdot15\rho+180\rho
=210\rho<2^8\rho.
\tag{19}
\]
The same estimate holds for its transpose. Since \(\|Q(V)\|=1\),
\[
\|Q(x)\|\le1+2^8\rho,\qquad (1+2^8\rho)^2\le2.
\tag{20}
\]
The Gram (16) is symmetric. Its inverse-square-root series is symmetric
and commutes with it, preserving the full exact identity
\[
Q(x)Q(x)^T=1.
\tag{21}
\]
This branch is defined directly on the entire tube, without a
background-dependent branch choice.

## 4. Full interface and explicit strict margin

Continue precisely the original operator:
\[
\varepsilon_W(x)=Q(x)^T\varepsilon_c(x')Q(x)
+\chi(1-Q(x)^TQ(x)),\qquad
X_K(x)=\frac12(1+\varepsilon_W(x)\varepsilon_b(x)).
\tag{22}
\]
It is holomorphic by (6), (12), (18), and the actual triple-link map.
At every real profile it equals the original operator.

First change the coarse involution in the first term of (22), keeping
both complex \(Q\)'s. By (20) its cost is at most twice the coarse
error. Next change the two \(Q\)'s at the real coarse involution, whose
norm is one; the cost is at most \(3\|Q(x)-Q(V)\|\).
The complete second term of (22) has that same latter bound. Thus
\[
\|\varepsilon_W(x)-\varepsilon_W(V)\|
\le2\cdot2^{1304}\rho+6\cdot2^8\rho
\le2^{1306}\rho.
\tag{23}
\]
Both original terms are retained; the factor two on the coarse error
is charged explicitly.

Use \(\|\varepsilon_b(x)\|\le2\) and
\(\|\varepsilon_W(V)\|=1\) in the full product:
\[
\|X_K(x)-X_K(V)\|
\le2^{1306}\rho+\tfrac12\,2^{1301}\rho
\le2^{1307}\rho=2^{-7193}.
\tag{24}
\]
Theorem L(L1) identifies
\(\|1-X_K(V)\|=\delta_b(V)\). The evaluated real bound therefore gives
\[
\|1-X_K(V)\|\le\sqrt{1-2^{-7170}}\le1-2^{-7171}.
\]
The final inequality follows by squaring its nonnegative right side.
Therefore
\[
\boxed{\quad
\|1-X_K(x)\|\le1-2^{-7171}+2^{-7193}
\le1-2^{-7172}<1.
\quad}
\tag{25}
\]
This is uniform on every independent matrix direction in (1).

The real inverse has norm at most \(2^{3585}\). Equation (24) gives
\[
\|X_K(V)^{-1}(X_K(x)-X_K(V))\|
\le2^{-3608}<\frac12,
\]
and the full matrix Neumann identity yields
\[
\|X_K(x)^{-1}\|
\le\frac{2^{3585}}{1-2^{-3608}}\le2^{3586}.
\tag{26}
\]
The series in \(1-X_K(x)\), convergent by (25), shows that all these
local comparisons are the same global holomorphic inverse.

## 5. Source operator norm portion

The source's original \(P_f(x)=(1+\varepsilon_b(x))/2\) and
\(1-P_f(x)\) both have norm at most two. They occur only in the
original sourced operators; no physical source coordinate is removed.
For the full holomorphic source family,
\[
\begin{aligned}
\|\mathrm{coatG}_b(x)\|
&=\|P_f(x)X_K(x)^{-1}(1-P_f(x))A(x)P_f(x)\|\\
&\le2^3\,2^{3586}\|A(x)\|
=2^{3589}\|A(x)\|.
\end{aligned}
\tag{27}
\]
Thus (3) holds with the exact upper bound one half.

The tube is invariant under the original ice operation.
For the complementary source choose exactly the donor's defined
holomorphic reflected adjoint \(\mathrm{pale}\,A(x)=A(\mathrm{ice}\,x)^*\),
as fixed in Tag.lean. This agrees with the original adjoint source on
real profiles; \(A(x)^*\) itself is not treated as holomorphic.
The full complementary expression, retaining its original minus sign,
satisfies
\[
\|-(1-P_f(x))X_K(x)^{-1}P_f(x)
A(\mathrm{ice}\,x)^*(1-P_f(x))\|
\le2^{3589}\|A(\mathrm{ice}\,x)\|.
\tag{28}
\]
The same supremum condition bounds both sourced operators by one half;
the original identity cloth factor and both full determinant factors
remain. The original Fock and determinant identities are recovered
on real profiles on finite thermal tori. The complex and
infinite-volume statements here concern operator holomorphy and norms;
they assert neither a global infinite-volume determinant nor a new
complex Fock identity.

The source bound is an explicit sufficient domain for the complete
family; it is not established for the interacting physical source
hierarchy here. The polymer norm \(\|A\|_{a_A,\rho}\), its covariance
requirements, and the polymer decomposition of \(1-X_K\) remain
separate questions.

## Scope

Equation (25) is the H2 operator inequality on the full matrix tube
about the evaluated guard (1), uniformly in blocking level and volume.
It is not H2 on the older larger real base \(D_b^{(i)}\).
Equations (27)--(28) supply only the stated operator-norm portion of H3.
No H1 polymer estimate or source-integrated induction is asserted.

The radius is measured in the current level's link variables. The
actual coarse map amplifies it by (9) in this one step. No fixed
fine-link radius through arbitrarily many composed blocks is inferred.
