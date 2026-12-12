# Uniform finite-coupling sources on the original flat coarse overlap fiber

Human operator: Li Botao. Author: ChatGPT GPT-6 Astra Pro /root/score_frontier.
The separately assigned reviewer /root/review_rotation independently derived
the complete-resolvent constants and is credited for that mathematical
crosscheck; a further reviewer must check that shared derivation.
Date: 12 December 2026, Asia/Shanghai. Issue #305; task overlap-adjoint-20261205.
Input main: 29b199985cee866680ef5704fddb8b120760a2b7.
Unchanged targets: C14--C18 and B08.5. This packet changes no gate or grade.
The concurrent PR #456 concerns thermal mass response and near-zero counts;
none of its conclusions is restated or needed here.

## 1. Statement, full measure, and exact scope

Use the original first block and increasing-coordinate tree. The fine periods
are divisible by three, each retained spatial period is at least two, and
the retained temporal period is even and at least two. Every prescribed coarse
link is the identity. There are \(V_c\) retained sites, \(81V_c\) fine sites,
\(240V_c\) independent hard links, and \(486V_c\) unoriented plaquettes.
The \(80V_c\) original nonroot frame variables remain integrated.

At fixed frames, use precisely the probability obtained by normalizing

\[
3^{-6V_c}\prod_p W_\beta(U_p)\operatorname{Pf}(CL_m(U)),
\quad L_m=D_m+Q_3^TQ_3,\quad
D_m=m+(1-m)D,\quad
D=\tfrac12(1+\mathrm{chir}\operatorname{sign}H),\quad 0\le m\le1.
\]

The positive orientation, thermal seam, original convolution collar, and
all fine spinor and color components are unchanged. The notation
\(\mathbb E_{\rm hard}\), \(G_m=L_m^{-1}\), complete joint source matrix
\(B\), source quadratic \(A_U\), constant source rows \(F_i\), weights \(h_i\),
and the complete exterior coefficient norm \(\|\cdot\|_h\) is the notation
of the two pinned joint65 input notes. The matrix \(B\) here is the complete
source matrix, not the linear curl used in the earlier geometry proof.

The new result holds at every finite coupling

\[
\boxed{\beta\ge960^2.}
\]

For every original hard link,

\[
\boxed{
\mathbb E_{\rm hard}\|U_e-1\|_{\rm op}^2
\le\frac{7680000}{\beta}.
}\tag{1}
\]

For every pair of fixed complete joint source rows,

\[
\boxed{
\mathbb E_{\rm hard}|F_i[B(U)-B(1)]F_j^T|^2
\le
\frac{15728640000\,156^4(1-m)^2}{\beta}
\|F_i\|^2\|F_j\|^2.
}\tag{2}
\]

Here \(B(1)\) retains the same original temporal spin seam and the same
frames; only the hard gauge links are the identity. In particular (2)
also bounds the variance of \(F_iB(U)F_j^T\). All constants are independent
of the number of coarse cells and fine cutoff.

If the existing complete-source budget is

\[
\sqrt{159}\sum_i h_i\|F_i\|\le\tfrac12,
\tag{3}
\]

then the full, finite nilpotent logarithm obeys

\[
\boxed{
\begin{split}
\|\log\mathbb E_{\rm hard}e^{A_U}-\mathbb E_{\rm hard}A_U\|_h
\le
\min\left\{
\frac{188743680000\,156^4(1-m)^2}{85\beta},
\frac{48\cdot159^2}{85}
\right\}
\left(\sum_i h_i\|F_i\|\right)^4 .
\end{split}
}\tag{4}
\]

No joint spectral-gap hypothesis is used. The bound concerns the original
joint hard integral, including its complete support and the lifted
Pfaffian, at flat coarse data. It does not extend to general coarse
data or identify this conditional normalizer with the final physical
partition function.

## 2. Full nonlinear hard-link coercivity

For any unitary matrices, telescoping their ordered product gives

\[
\|U_1\cdots U_k-1\|_{\rm op}
\le\sum_{j=1}^k\|U_j-1\|_{\rm op}.
\]

Inverse and conjugation leave each chord norm unchanged. Apply this
identity to the exact plaquette word for each free edge in section 2 of
the pinned signed-hard-fiber proof. The path swaps are group-word
identities before linearization: each swap inserts a conjugated original
plaquette or its inverse. At identity coarse data both comparison paths,
apart from the one free edge, contain only fixed identity links.

The same 240 rows have length at most 18, with the same original
plaquette multiplicities. Cauchy--Schwarz for each row and the exact
length-weighted column maximum 192 therefore give, on every gauge field,

\[
\boxed{
\sum_{\text{all hard }e}\|U_e-1\|_{\rm op}^2
\le192\sum_{\text{all }p}\|U_p-1\|_{\rm op}^2
=384\sum_{\text{all }p}\left(1-\tfrac12\operatorname{Tr}U_p\right).
}\tag{5}
\]

The last equality is the exact SU(2) chord identity. This argument uses
neither a small-field approximation nor a selected component. Repetitions
and crossing edges are counted with their full word multiplicities.
The input finite-cell certificate proves the incidence bound at every
allowed periodic size by translation.

## 3. Quantitative original partition bounds

The full first-lift input gives \(\operatorname{Re}L_m\ge1/156\).
Also \(\|D_m\|\le1\) and \(\|Q_3^TQ_3\|=1\), so \(\|L_m\|\le2\).
There are \(972V_c\) fine spinor-color coordinates. Positivity of the
original lifted Pfaffian and the product formula for singular values imply

\[
156^{-486V_c}\le\operatorname{Pf}(CL_m)\le2^{486V_c}.
\tag{6}
\]

The source-free scalar has not been replaced by an absolute physical
Pfaffian. Equation (6) applies to the actual positive lifted density.

For a fundamental SU(2) chord \(r=\|U-1\|_{\rm op}\), normalized Haar
measure has radial density

\[
\frac2\pi r^2\sqrt{1-r^2/4}\,dr,\qquad 0\le r\le2.
\tag{7}
\]

Thus for \(0<r\le1\) its ball volume lies between
\(r^3/(3\pi)\) and \(2r^3/(3\pi)\).
The upper bound remains valid for every radius at most two.

Recall the literal bump \(f\) in the original gauge weight. If
\(\|U-1\|\le1/960\), integrate its convolution over
\(\|V-1\|\le1/960\). Then

\[
f(V)\ge e^{-16/15},\qquad
f(U^{-1}V)\ge e^{-4/3}.
\]

The support of \(f\) is the chord ball of radius \(1/240\), and
\(f\le e^{-1}\). Consequently

\[
\frac{w(U)}{w(1)}
\ge e^{-2/5}
\frac{\operatorname{Haar}(\|V-1\|\le1/960)}
     {\operatorname{Haar}(\|V-1\|\le1/240)}
\ge\frac{e^{-2/5}}{128}.
\tag{8}
\]

Cauchy--Schwarz in the exact convolution also gives \(w(U)\le w(1)\).

For clarity in this section, normalize the original hard partition by
the common scalar \(3^{-6V_c}e^{486\beta V_c}w(1)^{486V_c}\) and denote
the result by \(Z_{\rm hard}(\beta)\). Its integrand is exactly

\[
e^{-\beta\sum_p(1-\operatorname{Tr}U_p/2)}
\prod_p\frac{w(U_p)}{w(1)}\operatorname{Pf}(CL_m).
\]

This scalar division changes no conditional probability. The omitted
scalar remains part of the unnormalized blocked density.

For a lower bound only, integrate over the product of all hard chord
balls of radius \(1/(4\sqrt\beta)\). Each plaquette has at most four
nonfixed links, so its chord is at most \(1/\sqrt\beta\le1/960\).
The Wilson exponent on this set is at most \(243V_c\).
By (7), using \(\pi<4\), each hard ball has volume at least
\(1/(768\beta^{3/2})\). Thus

\[
Z_{\rm hard}(\beta)\ge
156^{-486V_c}e^{-243V_c}
\left(\frac{e^{-2/5}}{128}\right)^{486V_c}
(768\beta^{3/2})^{-240V_c}.
\tag{9}
\]

This product set supplies a lower bound for the denominator. It is
not the measure being analyzed.

For the full original upper bound at \(\beta/2\), use (5), (6), and
\(w/w(1)\le1\). One Haar factor is bounded by

\[
\begin{split}
\int_{SU(2)}e^{-\beta\|U-1\|^2/768}\,dU
&\le\frac2\pi\int_0^\infty
r^2e^{-\beta r^2/768}\,dr\\
&=\frac{768^{3/2}}{2\sqrt\pi\,\beta^{3/2}}.
\end{split}
\]

Dropping the support only increases this positive integral. Hence

\[
Z_{\rm hard}(\beta/2)\le
2^{486V_c}
\left(\frac{768^{3/2}}{2\sqrt\pi\,\beta^{3/2}}\right)^{240V_c}.
\tag{10}
\]

Every power of \(\beta\) cancels in the ratio of (10) and (9). Specifically,

\[
\begin{split}
\frac1{V_c}\log\frac{Z_{\rm hard}(\beta/2)}{Z_{\rm hard}(\beta)}
\le {}&243+
486\left(\log312+\log128+\frac25\right)\\
&+240\log\left(\frac{768^{5/2}}{2\sqrt\pi}\right)
<10000.
\end{split}
\tag{11}
\]

The strict numerical bound needs no floating arithmetic. Use
\(\log312<6,\ \log128<5,\ \log768<7\), and
\(768^{3/2}/(2\sqrt\pi)<6144<e^9\). The last first inequality
follows from \(\pi>3\) and \(768^3=12\cdot6144^2\).
The resulting rational upper bound is

\[
243+486(6+5+2/5)+240(7+9)=48117/5<10000.
\]

Finite exponential-series lower sums certify each displayed integer
comparison in the checker.

## 4. Energy and every hard link at finite coupling

Differentiation of this original compact integral yields

\[
-\partial_\beta\log Z_{\rm hard}(\beta)
=\mathbb E_{\rm hard}\sum_p(1-\operatorname{Tr}U_p/2).
\]

Its derivative is minus the variance of this complete action, so the
expectation is nonincreasing in coupling. Integrate from \(\beta/2\)
to \(\beta\), and apply (11):

\[
\frac\beta2\,
\mathbb E_{\rm hard}\sum_p(1-\operatorname{Tr}U_p/2)
\le\log\frac{Z_{\rm hard}(\beta/2)}{Z_{\rm hard}(\beta)}
\le10000V_c.
\tag{12}
\]

No differentiability of \(\log w\) at its boundary is used: the coupling
appears solely in the bounded Wilson action and the support is fixed.

The density is invariant under translation by one coarse cell in each
direction. Such translations preserve the tree pattern, identity
coarse products, Haar measure and all plaquettes. A temporal translation
moves the antiperiodic spin seam. Restore its original placement by the
usual site signs, constant on each shifted block, and the corresponding
retained signs. These conjugate \(D_m\) and \(Q_3^TQ_3\) on the full fine
space. Every fine site has twelve spinor-color coordinates, so this
change has determinant one and preserves the original Pfaffian orientation.
There is no new thermal boundary condition.

Every hard-edge type therefore has identical expectation in all
\(V_c\) translated cells. Since every squared chord is nonnegative,
(5) and (12) imply for each individual edge

\[
\mathbb E_{\rm hard}\|U_e-1\|^2
\le \frac1{V_c}\mathbb E_{\rm hard}
     \sum_{\text{all hard }f}\|U_f-1\|^2
\le\frac{384\cdot20000}{\beta}.
\]

This proves (1), uniformly also at \(m=0\).

## 5. Full resolvent comparison without a joint gap

Let \(v\) be any deterministic complete fine vector. The full Wilson
kernel difference \(H(U)-H(1)\) has at most eight incoming hopping terms
at a site. Each spin hopping factor has norm at most one. The exact
adjoint chord satisfies \(\|\operatorname{Ad}(U)-1\|\le2\|U-1\|\).
Cauchy--Schwarz over those eight terms, followed by (1), proves

\[
\mathbb E_{\rm hard}\|[H(U)-H(1)]v\|^2
\le256\,\frac{7680000}{\beta}\|v\|^2.
\tag{13}
\]

Both complete endpoints, all spinor indices and the original seam occur
in this estimate. It is an estimate for a complete vector; no field
subspace is substituted.

The two endpoint operators satisfy \(H^2\ge1/2\). The exact resolvent
identity keeps its order:

\[
(H(U)\pm it)^{-1}-(H(1)\pm it)^{-1}
=-(H(U)\pm it)^{-1}[H(U)-H(1)](H(1)\pm it)^{-1}.
\]

The vector on the right of \(H(U)-H(1)\) is deterministic. Thus (13)
applies without taking a separate supremum over each random vector.
The left resolvent has the pointwise norm
\((1/2+t^2)^{-1/2}\). Minkowski in the joint probability/vector
\(L^2\) norm, the original full sign integral, and

\[
\int_0^\infty\frac{dt}{1/2+t^2}=\frac\pi{\sqrt2}
\]

give

\[
\boxed{
\mathbb E_{\rm hard}\|[D_m(U)-D_m(1)]v\|^2
\le128(1-m)^2\frac{7680000}{\beta}\|v\|^2.
}\tag{14}
\]

The constant is the square of \(16/\sqrt2\), times the link-moment
constant. The integral follows directly by \(t=u/\sqrt2\).

Since \(Q_3\) is independent of the hard links,

\[
G_m(U)-G_m(1)
=-G_m(U)[D_m(U)-D_m(1)]G_m(1).
\]

The pointwise norm bound \(156\) applies to both complete inverses,
without a normality assumption. Equation (14) gives

\[
\mathbb E_{\rm hard}|f^T[G_m(U)-G_m(1)]g|^2
\le128\,156^4(1-m)^2\frac{7680000}{\beta}
\|f\|^2\|g\|^2.
\tag{15}
\]

This uses only endpoint resolvents; no interpolation through an inadmissible
gauge field is made.

The exact finite-difference version of the complete source congruence is

\[
B(U)-B(1)
=(\sqrt3\,CQ_3^T,1)^T[G_m(U)-G_m(1)]C^{-1}
(\sqrt3\,CQ_3^T,1).
\tag{16}
\]

The rectangular map has norm two, and \(C^{-1}\) is unitary. Its two
row norms contribute a factor sixteen after squaring. Equation (15)
therefore proves (2), with the displayed exact coefficient
\(16\cdot128\cdot7680000=15728640000\).

## 6. All source degrees and the original frames

Variance minimizes the squared distance from a constant; use \(B(1)\)
as that constant in (2). The scalar \(L^2\) triangle inequality and
the unordered-pair sum then give

\[
\mathbb E_{\rm hard}\|A_U-\mathbb E_{\rm hard}A_U\|_h^2
\le
\frac{3932160000\,156^4(1-m)^2}{\beta}
\left(\sum_i h_i\|F_i\|\right)^4.
\tag{17}
\]

Also \(\|A_U\|_h\le1/8\) under (3), and its centered version has norm
at most \(1/4\). The exact complete even exterior exponential satisfies

\[
e^x-1-x\le\frac6{11}x^2\quad(0\le x\le1/4).
\]

The independent bound
\(\mathbb E\|A_U-\mathbb EA_U\|_h^2
\le159^2(\sum_i h_i\|F_i\|)^4\)
makes the exponential remainder at most \(3/88\).
The logarithm costs at most \(88/85\). Their product is \(48/85\).
Applying this to (17) proves (4), with every exterior degree retained.

There is also a full-frame comparison that retains the entire non-Gaussian
frame reference. Let \(A_1\) denote precisely \(A_U\) with all hard links
equal to the identity and with its original frame-dependent rows and
retained/fine mixed terms still present. Original Haar frame integration
is denoted by \(\mathbb E_{\rm frames}\), as in the input. Unitary frame
rotations preserve each row norm. Therefore the coefficientwise version
of (2), its unordered-pair sum, and the same source budget give

\[
\begin{split}
&\left\|
\log\mathbb E_{\rm frames}\mathbb E_{\rm hard}e^{A_U}
-\log\mathbb E_{\rm frames}e^{A_1}
\right\|_h\\
&\quad\le
\frac{64\,156^2(1-m)}3
\sqrt{\frac{15360000}{\beta}}
\left(\sum_i h_i\|F_i\|\right)^2.
\end{split}
\tag{18}
\]

To check the constants, (2) bounds
\(\mathbb E\|A_U-A_1\|_h\) by
\(16\,156^2(1-m)\sqrt{15360000/\beta}(\sum h_i\|F_i\|)^2\).
The exponential difference costs at most \(e^{1/8}\le8/7\).
Both normalized complete polynomials are within \(1/7\) of one,
so the integral identity for their logarithm difference costs
at most \(7/6\). Their product is \(4/3\), proving (18).

The reference in (18) is the exact Haar integral of the full exponential,
not the exponential of a frame average. In particular its admitted
\(m=1\) four-tag logarithm coefficient remains \(-1/78732\), as already
proved in the input. At that mass both sides of the source comparisons
vanish exactly. The subsequent complete retained Berezin integral
still cancels that intermediate quartic and returns the original
physical Gaussian. The current result makes no assertion that the
frame covariance or a coarse-fiber mean covariance vanishes.

## 7. Acceptance boundary and reproduction

The result improves the earlier fixed-cutoff Gaussian limit to explicit
finite-coupling, cutoff-independent bounds for the complete normalized
source polynomial on the original flat coarse fiber. It retains the full
hard support, every frame, the unsquared lifted Pfaffian, all source
grades, and both original thermal boundary prescriptions.

The estimates do not supply general curved coarse data, physical-scale
source budgets, final physical normalization, the critically calibrated
coarse-family law, complex coarse derivatives, the next generated
interaction/complement norm, or arbitrary-depth induction. These are
still genuine C14--C18 and B08.5 obligations. No score is requested.

The accompanying checker uses rational arithmetic for the exact
noncommutative word fixtures, all incidence and exponent constants,
positive exponential lower sums, complete source congruences and
full exterior logarithm comparisons. These finite checks do not
perform a physical Haar integral or prove a nonlinear spectral gap.
The analytic proof is sections 2--6. A distinct internal analytic
review is required before integration.

### Immutable source bindings

All inputs were read at 29b199985cee866680ef5704fddb8b120760a2b7.

| Path | Git blob | Role |
|---|---|---|
| n1/research/joint65_20261211/overlap_joint_covariance_20261212.md | 9395e38e7662ff95e32a73750b8304f9d5062dad | Complete hard geometry, exact frames and original density |
| n1/research/joint65_20261211/overlap_complete_hard_gradient_20261212.md | dc97797d315e2936c6e9ee506bd6b7c22782af1a | Complete source congruence, norm and exterior norm argument |
| n1/research/overlap_adjoint_20261205/original_collar_one_link_connected.md | 8b2132f418a0b53295e7be366fee384d103eea1a | Full-collar lift and retained source matrix |
| n1/research/overlap_adjoint_20261205/gauge_weight.md | b48862a87ad76d1e70707bb647f582671a73238f | Literal convolution bump and gauge weight |
| n1/research/overlap_adjoint_20261205/uv20_exact_blocking.md | f1c9be16f985bef85869c7c86f04981537aa3ca4 | Original tree, solved edges, exact frame coordinates |

