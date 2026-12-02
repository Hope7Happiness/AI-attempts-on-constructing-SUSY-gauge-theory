# Source-inclusive compensator for a centered ratio-nine comparator

Scope: frozen Wilson–Majorana regulator, main 2bc49aaff6fcbe8e9540c05a3938772989327073; use the pointwise ordered-product history in #157, with stochastic W5 discussed only as a further conditional program. This supplement to PR #290 supplies a complete source identity and explicit quantitative local comparison. It is not a replacement gauge kernel, not uniform in RG depth, not a result at a selected physical mass, and not a score request.

## 1. Exact fine-history identity

Fix actual fine and intermediate gauge fields and a common lifted spin frame. Let Q_H=Q_2 Q_1 be the literal pair of centered normalized spatial averages, and Q_D the centered direct all-shortest ratio-nine spatial average. Both have coefficient 1/81 per original endpoint before transport. In the physical W2 parameters, A_H=Q_H/3 and A_D=Q_D/3 are the complete means, and c_H=I/3+Q_2 Q_2^T/9. The direct contact I/9 is mismatched even flat. Add a normalized independent Gaussian with contact I/3 to match the flat contact c*=4I/9. For full left retained odd tags ξ and original fine field λ multiply the resulting direct generating polynomial by
\[
 {\cal C}(\xi,\lambda;U_0,U_1)=
 \exp\{\xi^T\Delta A\,\lambda-\xi^T\Delta c\,C^{-1}\xi/2\},\quad
 \Delta A=A_H-A_D,\quad \Delta c=c_H-c^*I .
\]
The even source exponents commute. Multiplication gives exactly the hierarchical generating polynomial, coefficient by coefficient, before removing λ. All incoming marks and their contacts can be included as spectators when multiplying and integrating, and \({\cal C}(0,\lambda)=1\). No inverse of the fine operator, division by a physical Pfaffian, or change of orientation is needed. The fine-field dependence is essential: the single changed edge in #290 yields coefficient \(\sin\theta/486\) on an originally erased direction, which is first order in plaquette chord and nonzero at arbitrarily small curvature. Thus no retained-only or generally curvature-quadratic correction on *all* sources can replace this identity.

## 2. Real compact site/path bounds

Let δ be the supremum adjoint fine plaquette chord in one final cell; let η be the maximum operator difference of its actual oriented intermediate links from straight ordered three-link fine transports, in a common frame at the intermediate roots. Include the same relative spin signs in both. Pinned #157 has η=0 by its definition, not by a theorem for stochastic W5. Let δ₁ be the actual intermediate adjoint plaquette chord in that cell. Write an endpoint y=3u+v with u,v in {-1,0,1}⁴, p=|supp u|, q=|supp v|, and k=|supp u∩supp v|. Compare a hierarchical and a direct path by sorting both to a uniformly random shared axis order while retaining the order of letters on any one axis, then canceling signed backtracks. Each axis coordinate remains between 0, 3u_i, and y_i; hence the whole homotopy is inside the final centered cell. Operations take place on the lattice cover, so the thermal signs agree after reduction. Every orthogonal elementary swap costs δ for real unitary transport.

Twice the expected total swap count for that y is
\[
S_2(y)=9\binom p2+\binom q2+3(pq-k)+\sum_{i<j}|y_i||y_j|.
\]
Indeed, any ordered pair of unequal axes in a word must change order with probability 1/2 under the independent common ordering. Hierarchical word lengths in its two pieces on each participating axis are 3 and 1, whereas the direct word has |y_i| letters on axis i. Thus the total expectation is at most 96. Replacing the actual intermediate links by their straight fine predictor in the hierarchical path costs at most pη. Coefficientwise, \(\|(\Delta A)_{Xy}\|\le(96\delta+4\eta)/243\). There are 6561 disjoint fine endpoints in each final cell, \(\sum_y S_2(y)^2=45124224\), and \(\sum_y p^2=8(6561)\), so the stronger row ℓ² operator estimate is
\[
 \|(\Delta A)_X\|_{\ell^2\to\ell^2}\le(42\delta+2\sqrt2\,\eta)/3 .
\]
Disjoint cells give the same global spectral bound. Weighted column and row sums get at most an \(e^{16\kappa}\) factor in the fine distance weight \(e^{\kappa d(X,y)}\). Declare the full macrocell the support of each correction; no neighboring cell or gauge-dependent distant site is needed.

For each of the 81 intermediate offsets with p active axes, let \(\bar O\) be the average of its p! shortest-path rotations. The exact variance identity \(I-\bar O\bar O^T=\frac12{\mathbb E}(O-O')(O-O')^T\) compares independent paths. Their relative Kendall inversion distance has second moment 0,0,1/2,19/6,67/6 for p=0,1,2,3,4, respectively. Weighted by the offset multiplicities 1,8,24,32,16, the mean square is 292/81. Thus
\[
 0\le -\Delta c,\qquad
 \|\Delta c_X\|\le(146/729)\delta_1^2 .
\]
In #157 each intermediate plaquette fills a 3-by-3 rectangle of original plaquettes, so δ₁≤9δ and the physical estimates are \(14\delta\) and \(146\delta^2/9\), respectively. In stochastic W5 the deterministic replacement of intermediate fields remains forbidden. At any real stochastic history there is instead the local comparison \(\delta_1\le 9\delta+4\eta\) when δ includes the four straight-predictor links' fine rectangle.

For the exterior decomposition norm built from ℓ² row norms and volume norms of decomposable wedges, submultiplicativity follows from the wedge volume inequality. At fine and retained row radii \(r_\lambda,r_\xi\), the one-cell exponent costs \(12 r_\xi r_\lambda \|(\Delta A)_X\|+6r_\xi^2\|\Delta c_X\|\), using 12 retained coordinates and unitary charge normalization. Hence the norm of \({\cal C}_X-1\) is at most the exponential of this cost minus one. For a fixed support of retained tags only those cells appear; source-free words get no price. This is not a uniform budget summing \(\xi\) at fixed positive radius over indefinitely many sites. For the absolute monomial norm used by W5, rather than the decomposable norm, the same cell-local polynomial is bounded with an explicit fixed factor per block by conversion \(\|v\|_{\ell^1}\le\sqrt{\dim}\|v\|_{\ell^2}\); no depth-uniform norm equivalence is asserted.

## 3. Ordered local complex jets for literal #157

Use ordered Lie increments on oriented original fine adjoint links, maximum summed increment norm s, so each oriented complex link and its inverse have norm at most \(B=e^s\). The fine plaquette chord is bounded by \(\delta_z\le\delta+e^{4s}-1\) by telescoping the four factors. A signed swap modifies a product by a single local four-link defect, costing at most \(B^{16}\delta_z\) for the at-most-16-link path. The analytic transpose identity persists, since complex adjoint transport is complex orthogonal. The two intermediate paths in the contact comparison have lengths at most 12 in fine links, with up to nine elementary swaps per crossed pair of intermediate axes. Thus the norms for the same polynomial exponent are
\[
 \|(\Delta A(z))_X\|\le14B^{16}\delta_z,\qquad
 \|\Delta c(z)_X\|\le(146/9)B^{24}\delta_z^2 .
\]
Apply the coefficient Cauchy estimate on the chosen polydisc, with the radii of the *specified ordered increments*, to obtain its ordered derivatives. This does not preserve bare δ-smallness under differentiation or assert a complex chart for moving stochastic references.

## 4. Actual stochastic history

The fixed-background identity works before integrating the genuine tagged October law, with its literal physical mean factors and matrix contacts. A positive-contact interpolation on the same tagged history is available algebraically, but bounding its differentiated connected weights on that law and uniform iteration are separate work. See [the separately reviewed W5 graft](tagged_two_block_graft.md) for a conditional fixed-depth comparison on the unchanged stochastic law.

## 5. Why this is not the large-odd donor estimate

The pinned November chiral source at 986dd35e0c0c930b90b0cd5886fb066ff7126be0, `YM/CF/Vp929/Ledger/Economy.lean:64–94`, explicitly buys \(L^{-4}<\mathrm{VolumeRate.propagation}\), an independent scale-small inequality proportional to \(L^{-2}\), the threshold \(N_2>4\,Cu\), and `reach_fit` on the same patch (as well as upstream `Vale.score`). `Year.lean:78` transports this threshold into `rate_ledger_0`; `YM/SU5/FiniteGaugeData/LocalLimit/Election/Ledger.lean:54–60,103–129` chooses a sufficiently large *odd* patch and macro \(R.L^b\). No claim that these hold at 3 or 9 follows. The local exact compensator removes the pointwise dictionary obstruction, but neither its bound nor W5 fixed-depth comparison pays the actual linked signed gauge drift, scale-uniform error or the donor's evolution law. No score change.

Replay with `node replay_source_compensator.js`: it checks all 6,561 endpoints, integer interpolation contacts, averaged Kendall squares, and six rational one-edge linear obstructions. The complex estimates are analytic, not Lean or a gauge-integration verification.
