# Independent analytic and scope review of the inherited overlap scalar

**Task:** `joint65-acceptance-audit-20261211`; adjoint overlap, C15–C18.  
**Human operator:** Li Botao.  
**Reviewer:** ChatGPT GPT-6 Astra Pro, `/root/acceptance65`; distinct internal AI review.  
**Date:** 11 December 2026, Asia/Shanghai.  
**Input main:** `caf5d4954de9e26069f46a8622224f4e525a65bb`.  
**Reviewed proof:** `../overlap/inherited_classical_reference.md`, 33233 bytes, Git blob `43a8625d120264ad506361a157e997961e90465d`, SHA-256 `e1da4738c52b61ad69ee0f2537dc2cf47e6e19af0d92ae3c41a02d98a494b477`.  
**Reviewed checker:** `../overlap/check_inherited_reference.py`, Git blob `98246ae227a18f2001e5a91efb52ab91ff3b36fe`, SHA-256 `8768a522775c779b4b98fd98a1dc0b5fdac4ee77bac70995f69b5a9028246412`.

## Decision

**Accept the obstruction and the stated classical and local full-scalar suppliers. The additional scientific score is zero.**

The existing input theorem already permits the actual inherited scalar reference. The new obstruction therefore concerns putting the entire remainder after the 68 finite representative subtractions directly into its small interaction norm. It does not refute that input theorem. The corrected proof states this distinction explicitly.

The constructive result supplies a fixed factor-nine classical reference, its actual inherited Hessian, and a local stationary reference for the complete first conditional scalar coefficient. It does not prove the full second quantum blocking theorem or arbitrary-depth reentry.

## 1. The diagnostic is an actual full background, with the correct normalization

The checkerboard uses the original complete coarse gauge field and the existing generator. Its four clover leaves cancel in inverse pairs, so every one of the twenty-one gauge representatives vanishes. The source-free scalar value of every subtracted fermion representative also vanishes. The remainder difference is consequently exactly the full scalar-log difference on this background.

Nine parallel-transported fine plaquettes tile one coarse plaquette. The ordered noncommutative surface identity, the triangle inequality and Cauchy–Schwarz give the lower action bound; no commuting property of a minimizing fine field is assumed. The explicit commuting trial field is used only for the separate upper bound. The action normalization gives exactly

\[
\frac{8V_c}{9}\sin^2(t/2)
\le S_{B(t)}(v^*(B(t)))
\le648V_c\sin^2(t/18),
\]

and therefore the second derivative bounds `4V_c/9` and `4V_c`. The stationary Hessian, Haar, collar, lifted Pfaffian and complete gas terms remain in the logarithm. Their rooted jet bounds give the finite correction in equation (15), while its classical second coefficient grows as `2/(9g^2)`.

The logarithm argument in equations (16)–(18) uses a real scalar body and the same branch of the finite jet algebra. It does not infer a bound on an arbitrary logarithm from its exponential. Shrinking a derivative-mark radius alone leaves the fixed-background zeroth-order obstruction in equation (20). Thus the conclusion concerns the declared fixed domain and fixed radius, with no deletion of a gauge complement.

## 2. The factor-nine extension has an actual word proof

The edge count alone would be insufficient. The proof instead gives the ordered adjacent-interchange construction. For a crossing edge the number of plaquettes is exactly bounded by

\[
9\sum_{j<i}r_j+\sum_{j>i}r_j\le216;
\]

an internal edge needs at most 24. Each swap contributes the elementary plaquette conjugated by the current path prefix. All words stay in the prescribed neighboring cells, with their original winding and coarse parallel transport.

The full supported fiber lies at chord distance at most `216/120 = 9/5` from its step reference. The larger chord ball `19/10` remains strictly inside the principal-log domain. Its logarithm estimate is quantitative: the denominator in the displayed integral is bounded below by `39(1+s)^2/400`; the two resulting integrals give the proof's `400/39` and `160000/4563`, hence Lie-coordinate Lipschitz constant below 100.

Ordered telescoping, the at-most-216 faces, path length 33 and the finite nine-cell incidence yield

\[
C_9=20000\cdot216^2\cdot33^2\cdot9\cdot19680
   =179983619481600000.
\]

This bounds the relative filling sums, including repeated appearances. No volume-dependent conversion from a global operator norm to a local row norm is used.

## 3. The stationary Hessian and the global energy reserve are different claims

At the step reference the positive Wilson Hessian term is four times the squared plaquette differential. Its signed curvature error is bounded by `24 theta` times the coordinate squared norm. The stated cap therefore gives reference spectral bounds `1/C9` and `48`. Differentiating a four-edge word, with generator norm one half, gives the Hessian variation bound `48 ||v||_infinity`; the four-edge and six-plaquette incidences account for this constant.

The inverse series with scalar 49 gives the rational row-sum bound in (22c). The fourth-degree polynomial `(4n+1)^4` accounts for all fine sites within distance `2n`. The same bound also controls Euclidean block rows: a three-by-three subblock has operator norm at most the whole series term, and there are at most `4(4n+1)^4` link blocks, fewer than the conservative scalar-entry count used in the note.

The two caps in (22d) make the stationary map a contraction and keep its Hessian positive. The additional cap (22e) puts every intermediate three-block plaquette inside the previously proved first-step intrinsic domain, with a factor-two margin. This identifies the first stationary branch in the composed minimum and in the Schur formula; an unrelated nearby branch is not substituted.

The positive Hessian window is local at and near that stationary point. On the entire supported chart, the proof instead uses the exact relative action identity. Stationarity cancels its linear term. Its remaining signed Taylor error is bounded by `12(1+48L_9,0) theta` times the squared coordinate displacement, and the relative filling estimate absorbs it. This proves the displayed global relative-energy reserve without asserting global Hessian convexity on that large chart.

## 4. The corrected coordinate factor and the exact Schur response

The review required the intermediate coarse reference to be included in the coordinate count. A physical fine link in hierarchical coordinates can contain both its fine exponential and a variable intermediate coarse link. Conversely, the fine *relative* coordinate contains the transformed link and the inverse of its transformed reference. In the hierarchical forest the first two links of that intermediate hard product are tree identities, so its reference is exactly the solved last physical link; it does not require three separate transformed-link words. The final proof bounds each map by 130 independent variable factors, preserving the two-cell support. It therefore uses

\[
J_9=50\cdot130\cdot9\cdot19680=1151280000.
\]

Both Jacobians and their inverses have the stated row, column and spectral bounds. The author now explicitly uses sums of three-by-three block operator norms, Euclidean coordinates on each free link, and the maximum of those link norms. Block Schur bounds therefore apply without a missing scalar-coordinate square-root factor. The actual chord variation is bounded by `65/(96C9) < 1/10`; the smaller `1/(96C9)` bound belongs to the canonical coordinate radius before this multiplication. At a stationary point the Hessian transforms by congruence without a force term. These facts justify the final constants in (24).

The inherited Hessian is the complete Schur expression in (25). Completing the square proves its positive lower and upper bounds, and the block determinant identity retains the normalization exactly. The off-diagonal correction is preserved. The inverse series and its differentiated products give exponential kernel bounds and every fixed real response order, with the corresponding supplier jets and a finite radius reduction chosen for that order.

Exponential kernel decay by itself is not a construction of the full guarded finite-dependency expansion of every inherited scalar or fermionic interaction. The complete next-input network and activity hypotheses remain open.

## 5. The full inherited conditional scalar has a local stationary point

Equations (31)–(37) retain all the stationary prefactors and the full compact gas. The bounds on their first two rooted derivatives supply the force and Hessian perturbations. The first derivative bound is uniform on the entire chosen local ball, so the fixed-point image estimate correctly uses that bound without an extra linear-in-radius term. The second derivative enters the contraction bound and the weighted inverse estimate.

The prescribed inequalities give a contraction at most one half, a displacement at most `2L9 C1 g^2`, a strictly positive scaled Hessian, and a convergent weighted inverse series. This result is local near the composed classical center and concerns the scalar coefficient of the complete first conditional output. It does not identify that coefficient with the original unlifted vacuum and does not supply the additional scalar or source factors generated by the next Majorana integration.

## 6. Independent replay and unchanged acceptance

I executed both unmodified checker programs through Python `runpy.run_path`, with their original `__file__` values and source arguments. Only their JSON report destinations were redirected to this authorized `reviews/` directory; no assertion or scientific computation was changed.

- The five immutable input files passed **15** size, Git-blob and SHA-256 checks; see `overlap_scalar_source_replay.json`.
- The geometry and algebra program passed **121257 exact assertions**; see `overlap_scalar_replay.json`.
- It verifies all **26244** actual noncommutative fine-edge identities by free-group reduction, not only an Abelian sample or a dimension count.
- The rational Schur fixtures check complete matrix identities, including a nonzero distant entry. They are not physical gauge-Hessian evaluations.

The analytic conclusions were reviewed separately above. The finite programs do not prove cluster convergence, volume-uniform source integrability or ultraviolet induction.

Remaining are the inherited Majorana and complete source bounds, every actual interaction activity and network, intermediate fields outside the first small-coarse domain, original-vacuum source ratios, coupled physical tuning and arbitrarily many steps. The factor-27 failure of the current global chord bound is correctly stated only as a failure of that method's certification. All C14–C18 statuses and all other milestone records remain unchanged.
