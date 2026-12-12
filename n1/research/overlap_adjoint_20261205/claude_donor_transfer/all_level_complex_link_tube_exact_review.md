# Independent analytic review of the complete complex-link tube

Issue #305; task overlap-adjoint-20261205; regulator route adjoint_overlap.
Human operator: Li Botao. Reviewer: ChatGPT GPT-6 Astra Pro,
`/root/gate_audit`, a separate agent from author `/root/wilson_research`.
This is an attributed AI review, not external human refereeing or formal
verification. Author and reviewer belong to the same model family. No
nondefault grade, score change, or full gate closure is approved here.

## Verdict and exact object reviewed

**Accept the analytic theorem on its expressly stated domain.**
The complete, independent complex-matrix neighborhood of radius
\(2^{-8500}\) about real fields with
\(\max_P\|1-V_P\|\le2^{-7001}\) has

\[
\sup\|1-X_K(x)\|\le1-2^{-7172}<1,
\qquad
\sup\|X_K(x)^{-1}\|\le2^{3586}.
\]

For a complete holomorphic source family satisfying
\(\sup\|A(x)\|\le2^{-3590}\), both specified sourced operator
continuations have norm at most one half. The first is the full
original coatG expression; the complementary one uses the explicitly
chosen donor reflected adjoint \(A(\mathrm{ice}\,x)^*\).

The reviewed proof is `all_level_complex_link_tube_exact.md`:

- Git blob: `39b8b77a3fb4b2320bfddb5720c1f2ca22af16e1`.
- SHA256: `54d092242aa314d99ecd31bb68eb005222b4cd1805defed544bd7f72ce1df8ab`.

The review independently checks the estimates below and their source
interfaces. The reviewer requested the explicit restricted-domain
qualification, correct treatment of the reflected source adjoint, and
finite-volume scope of the Fock statements. The author supplied the
exact donor definitions. The parent reviewer independently requested
the explicit four-spinor coefficient and three-color transport
convention. Those clarifications are present in this pinned version.

## 1. Source and domain audit

The following immutable inputs were read and their Git blobs checked.
The first six are relative to the route's `claude_donor_transfer/`
directory at commit `0ae32e7b874cee486488de96dfae989af05de275`.

| Input | Git blob | Audited use |
|---|---|---|
| shop_inputs.md | 702c4a357e063353c57ee7f4bc1b8eb57e514b17 | Section 3.2 independent profile ports and original larger base; Definition E; both terms of R1 |
| centre_anchored_block.md | 598dca75ef51013c556072d94912ce19cb919814 | All 81 cell sites, all shortest paths, normalization 1/9, actual triple-link map |
| blocked_art_centre_block.md | a3712087c7557a6b353ded95e2d135195222bd24 | Lemma 5.2 plain-transpose holomorphic Gram and complete normalized block |
| adjoint_gap_slack_locality.md | e6c844c9636ae12d749a2652b044ad3333c57c9b | Initial full operator, profile convention, Safe and polarity |
| blocked_art_safe_certified.md | 2426c84c885fe623500586c09fffe455febb58cd | Complete path perturbation and symmetrized continuation |
| fine_coarse_overlap.md | 1b539a40a85d8d5bb454d374f0840f19e37bf96d | Theorem S and H1--H3, with their original source factors |
| all_level_evaluated_constants_exact.md | 816210cdf16e5e9bb1e5354a81910ccc835db410 | Proved real guard, strip and matrix bounds; input/coarse art safety |
| YM/CF/Tulip/Lens.lean | 69083f010e29ce3e954bf3bd0a579d8a6cfeaf8a | Exact ice definition, physical-profile invariance, norm isometry |
| YM/CF/Tulip/Tag.lean | c26046e436af8f19f1133603ec655b2ceb478573 | Exact pale definition and reflected-adjoint analytic operation |

The last two donor files are at
`986dd35e0c0c930b90b0cd5886fb066ff7126be0`.
They were read as source text; no Lean build is claimed.
The evaluated companion was merged in PR #381 at
`00a8ce0ef9cae9e19030079ec051144b40b4723b` and remains unchanged.

The tube permits every entry of each of the two \(3\times3\)
complex link matrices to vary independently. Neither unitarity nor
orthogonality is imposed off the physical slice. The domain is a union
of balls about **all** real fields obeying the specified plaquette
guard, so the proof does not select one flat background or delete a
holonomy sector. The radius is measured in the current level's links.

The original shop_inputs domain \(D_b^{(i)}\) imposes only sign
safety and is larger. Restricting that real base is essential to the
present theorem. The established inequality is therefore the H2
operator inequality on the new stated tube, not H2 on the whole
older tube.

## 2. Full Fourier and path estimate

The input strip is \(|\operatorname{Im}p_\mu|\le2^{-210}\), with
complete spinor-color Hilbert--Schmidt bound \(2^{204}\). It bounds
the original four-spinor coefficient in operator norm. Its free
three-color identity is replaced by the original transporter; a
second color tensor is not introduced. Each site still has exactly
twelve coordinates.

Contour displacement gives

\[
\|E_b(z)\|\le2^{204}e^{-2^{-210}|z|_1}.
\]

Displacement to the closed strip follows by first shifting inside the
strip and then taking the limit using its uniform bound and boundary
continuity. The elementary one-dimensional sums in the proof imply

\[
\sum_z |z|_1\|E_b(z)\|e^{2^{-211}|z|_1}
\le 2^{204}\,4\,2^{423}(2^{213})^3
=2^{1268}<2^{1280}.
\]

This exponential moment is derived from the analytic strip. A
polynomial second moment alone would not establish it.
Every Fourier coefficient remains in this sum. The complete path
product telescoping estimate is valid for noncommuting matrices and
arbitrarily long paths. Both terms of the source R1 expression are
kept. Their average charges neither an extra factor of two nor a
missing adjoint contribution.

The operator path sums converge normally on the stated neighborhood,
including on \(\mathbb Z^4\): their degree-dependent bound is summable
strictly inside the original strip. Consequently they define
holomorphic operator-valued functions of the full bounded link
profile, as well as holomorphic functions of every finite collection
of matrix entries. Thermal signs have unit norm and do not alter
these estimates. Complete periodization retains the same bound on
every allowed finite thermal torus.

The actual three-link coarse map has perturbation
\((1+\rho)^3-1<8\rho\). Its backward product has the reverse order.
Thus the full fine and coarse art differences are bounded by
\(2^{1280}\rho\) and \(2^{1283}\rho\).
At \(b=1\), the written bound \(8\rho\) is valid; the stronger source
bound \(4\rho\) is unnecessary.

The next real coarse field need not satisfy the same strong guard as
the input. The proof correctly uses only its art safety, already
supplied by the evaluated coarse bound with \(e'\le9e\).
It does not apply the real interface theorem afresh to that output.

## 3. Polarity and normalization branches

Both real sign inputs have norm at most 16 and square at least one
half. For a perturbation of norm at most \(2^{-10}\), the original
slack changes by at most that norm and remains bounded by
\(1-2^{-10}\). The full binomial series therefore has a single
holomorphic branch on the entire tube. Its difference estimate is

\[
\frac{2^{10}}{16}+2^{20}<2^{21}.
\]

The noncommutative telescoping formula for each power is sufficient;
the two sign inputs need not commute. The scalar power-series identity,
applied to the same operator, proves that each continued polarity
squares to the identity. Self-adjointness is used on the real base,
not incorrectly asserted in the complex tube.

For the normalized block, the original Lemma 5.2 uses
\(A_X=81^{-1}\sum_y\bar T_y\bar T_y^T\), with ordinary transpose.
All shortest paths have length at most four. The complete cell row
and its exact normalization give

\[
\|\Delta Q'\|\le15\rho,
\qquad
\|\Delta A_X\|\le30\rho+225\rho^2\le45\rho.
\]

The real bound \(1-\gamma(e)\le3e\) implies
\(\|1-A_X(x)\|<1/2\). The full principal inverse-half series has
norm at most two and difference multiplier at most four. Hence

\[
\|Q(x)-Q(V)\|\le2\cdot15\rho+4\cdot45\rho
=210\rho<2^8\rho,
\qquad \|Q(x)\|^2\le2.
\]

Transpose preserves the operator norm. It also preserves the Gram
and its inverse-half series, so the identity
\(Q(x)Q(x)^T=1\) holds exactly on this branch. The proof does not
substitute a conjugate adjoint in that holomorphic normalization.
The source's spin-triviality and exact coisometry also give
\(\varepsilon_W(x)^2=1\) by direct multiplication: cross terms with
\(1-Q(x)^TQ(x)\) vanish and the remaining two terms add to the full
identity. No coordinate is discarded in that algebraic identity.

## 4. Interface and source margins

Both original terms of the lifted involution are charged. Using
\(\|Q(x)\|^2\le2\), the bounds are

\[
\|\Delta\varepsilon_W\|
\le2\cdot2^{1304}\rho+6\cdot2^8\rho
\le2^{1306}\rho,
\]
\[
\|\Delta X_K\|
\le2^{1306}\rho+\tfrac12 2^{1301}\rho
\le2^{1307}\rho=2^{-7193}.
\]

The real theorem and this perturbation yield, without a floating-point
comparison,

\[
\|1-X_K(x)\|
\le\sqrt{1-2^{-7170}}+2^{-7193}
\le1-2^{-7171}+2^{-7193}
\le1-2^{-7172}.
\]

The real inverse multiplied by the perturbation has norm at most
\(2^{-3608}<1/2\), giving inverse bound \(2^{3586}\). The directly
convergent series in \(1-X_K(x)\) shows that the inverse does not
depend on which real profile was used for comparison.

Each of the three original \(P_f\) or \(1-P_f\) factors in the
sourced expression has norm at most two. The whole source factor is
therefore bounded by

\[
2^3\,2^{3586}\|A(x)\|=2^{3589}\|A(x)\|.
\]

Lens.lean defines
\((\mathrm{ice}\,x)(\ell,u)=x(\ell,1-u)^*\).
It is a conjugate-linear isometry fixing every physical profile, so
the present restricted tube is also ice invariant. Tag.lean defines
\(\mathrm{pale}\,A(x)=A(\mathrm{ice}\,x)^*\).
This is holomorphic when \(A\) is holomorphic, has the same supremum
norm, and agrees with the original real adjoint. The complementary
source retains its original minus sign and the same three-factor
bound. The proof correctly avoids calling \(A(x)^*\) holomorphic.

## 5. Exact checks actually run

The author checker was read and independently rerun:

```sh
python -I -B check_all_level_complex_link_tube_exact.py
```

It passes **54 exact rational and source-pin assertions**. Its receipt
is `all_level_complex_link_tube_exact_checks.json`.

An independently written checker was also run:

```sh
python -I -B check_all_level_complex_link_tube_review.py
```

For a separate donor checkout, pass `--donor-source-dir PATH`, where
`PATH` is its root or contains the exact `Lens.lean` and `Tag.lean`
listed above.
The default is the sibling `complex_link_tube_inputs/` directory;
the files are verified against the same immutable Git blobs in either
case. Receipt input labels use repository-relative or donor source
paths, not a machine-specific scratch location.

It passes **280 exact assertions**, using Gaussian-rational matrix
entries and formal power series through order five. The complete
cell fixture has 81 sites, 633 shortest ordered paths, and 216 used
oriented link ports. It retains the original four-spinor identity
factor and all three adjoint-color coordinates in each 12 by 12 path
matrix. The full normalized row is 12 by 972. Its product with its
transpose is accumulated over every one of the 81 blocks.

The independent checks cover noncommuting telescoping, reverse order
of backward coarse products, compatibility of the coarse map with
ice, plain-transpose Gram symmetry, the principal inverse-half
coefficients, and the complete normalized-row identity. A generic
complex fixture distinguishes transpose from adjoint and detects a
wrong backward ordering. The final receipt pins the reviewed proof
and unchanged evaluated input:
`all_level_complex_link_tube_review_receipt.json`.

These checks verify finite identities and exact inequalities. They do
not establish analytic uniformity by sampling. That assertion rests
on the complete analytic estimates reviewed above.

## Scope retained after acceptance

The result is uniform in current blocking level and volume. It does
not provide a fixed radius in the original finest links after an
arbitrary number of composed blocks. It does not establish H1's
connected-support expansion, the source family's polymer norm or
covariance, or the actual interacting physical source hierarchy's
admission to the displayed source ball.

The original Fock and determinant identities are recovered at real
profiles on finite thermal tori. The complex and infinite-volume
claims here concern operator holomorphy and norms; no global
infinite-volume determinant or new complex Fock identity is asserted.
The larger old-domain H2 and the full source-integrated induction
remain open. No scientific score is changed by this acceptance.
