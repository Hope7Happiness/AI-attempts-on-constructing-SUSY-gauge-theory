# Positive-mass determinant source for true local physical flag: avoid real spectral threshold entirely

29 December. Actual physical block H_U zero-extension Dirichlet compression, literal original normalized B_U finite m retained rows, C=B_U/b, G=H_U+C†C≥H_U≥0 as previous exact local inertia notes. Fixed same actual history and volume, no massless D inverse. Let z=κ/b²>0 deterministic physical positive test mass, R_H=z(H_U+zI)^−1 and R_G=z(G+zI)^−1. This z is ONLY a deterministic analysis resolvent parameter; does not alter original physical bare measure, selected history, D, B or q.

Define actual m×m positive matrix F(z)=I+C(H_U+zI)^−1 C†. All finite eigenvalues ≥1 and ≤1+||C||²/z≤1+1/κ, so well-conditioned independent of cutoff even for arbitrary true H_U zeros. Schur determinant or Sylvester identity gives
 log det F(z)=log det(G+zI)−log det(H_U+zI).
In particular for every integer k≥1,
 Tr R_G^k = Tr R_H^k + (−1)^{k−1} z^k/(k−1)! ∂_z^k log det F(z).       (1)
Proof diagonalize fixed H_U and G for scalar log derivative. Derivatives keep actual column and history fixed (no changing physical mass or z-dependence of B). Alternatively compute them entirely via usual finite row matrix derivatives F^{(j)}(z)=(−1)^j j! C(H_U+zI)^−j−1 C†. Thus all soft detector trace powers reduce exactly to true local base spectral trace plus bounded-size actual positive-mass row resolvent derivatives, without real poles, threshold avoidance, or low eigenbasis. Since G≥H_U, ordered eigenvalues minmax imply Tr R_G^k≤Tr R_H^k for k>0 (not operator power order).

An equivalent positivity: ξ(t)=n_-(H_U−tI)−n_-(G−tI)≥0, ≤m by rank perturbation. Pair ordered eigenvalues h_i≤g_i; logdet F=Σ_i∫_{h_i}^{g_i}(t+z)^−1 dt=∫_0^∞ ξ(t)/(t+z) dt (endpoint conventions immaterial). This is actual spectral shift source, all ranks; logdet derivatives alternate signs. Missing low detector count is precisely n_H(<t)−ξ(t)=n_G(<t).

## Smooth low-flag indicator via polynomial in positive resolvent
Fix 0<c1<c2 and continuous χ:[0,∞)→[0,1], χ=1 on [0,c1], χ=0 on [c2,∞). For x∈[0,1] define g(x)=χ(x^-1−1) for x>0 and g(0)=0. g vanishes on a neighborhood of 0. For any fixed integer k0>2, g(x)/x^{k0} extends continuously by0 at x=0 and is nonnegative. Bernstein approximation of this continuous function yields a nonnegative polynomial p(x) with uniform absolute error ε; thus P(x)=x^{k0}p(x) has |P(x)−g(x)|≤ε x^{k0} and P≥0 on [0,1]. No fine-dimension multiplier in the error:
 |Tr P(R_G)−Tr χ(G/z)|≤ε Tr R_G^{k0}≤ε Tr R_H^{k0}.       (2)
Pointwise 1_[min G≤c1 z] ≤ Tr χ(G/z) ≤ Tr P(R_G)+ε Tr R_H^{k0}. Since P has finite powers≥k0, insert exact (1) in every term. Hence ANY same-history nonnegative physical weight W (including original Λ times selected τ and source factors) satisfies
 [W 1_flag]≤[W (Σ_j p_j Tr R_H^{k0+j} + Σ_j p_j (−1)^{k0+j−1} z^{k0+j}/(k0+j−1)! ∂_z^{k0+j} logdet F(z))]+ε[W Tr R_H^{k0}].
Here p_j are signed ordinary polynomial coefficients (p≥0 only as a function), and the full bracket is nonnegative because equals Tr P(R_G). Keep exact cancellation of trace and finite row derivatives, no absolute-value upper of each signed term. If original actual baseline Tr R_H^{k0} weighted polynomial can be proved, ε may be chosen inverse polynomial without fine-dimensional cost, but polynomial degree may then depend on cutoff and original fixed-degree source estimates do not automatically extend. Fixed ε and fixed degree sufficient for fixed margin with jointly controlled error. For exact flat local detector with uniform gap above c2 z, Tr χ(G/z)=0; positive-mass source can therefore certify actual bad flag if one controls difference from flat signature in same weighted physical law.

This is a genuine alternative positive-mass finite-matrix route to original local physical flag but not physical probability established: requires true local H_U spectral trace and positive row-resolvent derivatives in original selected law, not global smooth thermal reference. It avoids impossible real pole uniformity and does not assume every actual low mode is observed. No score.
## Stronger finite-rank error, no actual high trace moment needed for signature correction
Take χ continuously differentiable instead, constant=1 below c1 and zero above c2. Then g(x)=χ(1/x−1) is C¹ on [0,1] with g(0)=0 and g' zero near both endpoints. Pair ordered eigenvalues h_i≤g_i of H_U,G, and x_i=z/(h_i+z)≥y_i=z/(g_i+z). The difference of soft counts is
 Tr g(R_H)−Tr g(R_G)=Σ_i∫_{y_i}^{x_i}g'(x)dx
 =∫_0^1 g'(x) ξ(z(1/x−1)) dx
with ξ true spectral shift n_H−n_G in [0,m]. Endpoint ties irrelevant. Approximate g' uniformly to ε by ordinary polynomial r(x), and set P(x)=∫_0^x r(t)dt (so constant term0). Then
 |[Tr g(R_H)−Tr g(R_G)]−[Tr P(R_H)−Tr P(R_G)]|≤m ε.
This error is independent even of Tr R_H^k and needs no high moment, exploiting finite **rank of actual observer perturbation**, not finite fine dimension. The second bracket equals solely finite row logdet derivatives by (1), base trace cancels exactly. Hence
 1_[min G≤c1 z] ≤ Tr χ(H_U/z) − [Tr P(R_H)−Tr P(R_G)] + m ε
with actual H only softened low COUNT (≤rank 1_[0,c2 z](H_U)), and all detector correction a literal finite positive-mass row derivative expression. Degree fixed for fixed ε uniformly cutoff and history. Multiplying by an original nonnegative INTEGRABLE history weight incurs m ε[W] instead of unknown inverse trace. If W contains unproved repeated cubic source, first truncate W and do not assert integrability of W. This strengthens positive mass route substantially: high baseline trace removed entirely from approximation error, no artificial spectral threshold, but true local H softened low count and actual positive row-resolvent correction under same weight still open.
