# Complete separated-cluster collapse at a fixed positive bare mass

D05 Issue #299 / PR #302, input af1690a592f5ccb924387f9ae440bf7768f0d5db. Human Renko6626, native Astra astra_measure, independent counterexample reviewer. No Codex. This is a stronger actual operator-mixing limitation of the [fixed reflected slab witness](physical_mass_ratio.md), NOT an interacting continuum or tuned mass result.

## Actual original gauge law and source class

Fix the preassigned m0=2^-24>0, t=4+m0, s=4/t<1 and original AP Wilson–Majorana. The oriented body is positive and defines the actual normalized gauge probability μ. As in physical_mass_ratio.md, D_m=tI−H_U, ||H_U||≤4, complete hopping inverse. Conditional Berezin moments are exact Gaussian Wick with skew covariance B_U=(CD_m)^-1=D_m^-1 C^-1 in the declared source-order convention; no fieldwise division at singular body (here positive m0 is invertible on ALL compact fields). Uniform blocks ||B_xy||≤C_m s^{dist(x,y)} in lattice link distance. This holds at fixed physical period with grid N, beta=4logN as in the previous fixed-slab theorem, but upper comparison needs no weak-coupling approximation.

Let k fixed whole ordered groups P_i(U,λ), polynomials of Grassmann degree ≤D_i fixed. All endpoints and gauge coefficient reads of a group lie in guarded compact physical region K_i; distinct regions have mutual graph distance≥δN, fixed δ>0. Write each in ordered monomials, M_i=sup_U Σ_I|a_{i,I}(U)|, including all finite renormalization factors and source profiles. Allow arbitrary bounded gauge coefficients (gauge invariant or covariant components in their stated complete contraction), any polynomial or subexponential price within this norm. Each P_i is the entire group containing its original coincident/normal-order/source-contact terms; do not replace individual slots BEFORE forming a tied group. For inhomogeneous parity expand into homogeneous components in fixed order. D=ΣD_i is fixed, no growing degrees or group count.

## Independently prescribed gauge representative

Use the same fixed smooth physical collar χ as in physical_mass_ratio.md, 1 on [0,r/2], 0 on [r,∞), r<δ/4 and all enlarged supports guarded and disjoint. Let
```
B^χ = t^-1 Σ_l χ(l/N) (H_U/t)^l C^-1.
```
Charge symmetry H_U^T C=C H_U, C^T=−C implies every term H_U^l C^-1 skew; equivalently apply skew projection, which leaves exact skew covariance unchanged and does not increase approximation error. Gauge covariance and AP seam retained. Uniform tail ||B−Bχ||≤C_m s^{rN/2} (constants absorb integer rounding). Every path read within radius rN of endpoints, full support counted. Define P_i^χ by Wick contracting EVERY monomial of the entire P_i internally using Bχ, with original order/coefficients. Odd P_i gives identically zero. Gauge invariant P_i becomes gauge invariant finite path/network polynomial if original gauge coefficients are polynomial; otherwise bounded gauge cylinder. This representative is prescribed from same regulator, fixed mass and collar, not fitted to measured correlation. J_y=−½λ^t CΠ_y λ gives +½Tr(D^-1 Π_y) internally and literally equals prior G_y^χ (real trace by native Hermiticity).

## Complete separated moments and cumulants

Conditionally on U, exact Wick expansion of ΠP_i has finite signed matching sum on each ordered monomial. No-cross matchings factor into product of internal contractions for consecutive even groups (if regrouping, use original Koszul sign). If any odd group, no-cross term zero; odd total expectation exactly zero. Every noninternal matching has ≥1 cross contraction costing C_m s^{δN}; if all groups even, cross-edge multigraph has even degree at every vertex, so ≥2 cross edges and stronger s^{2δN}. Count bounded by (D−1)!! for positive even degree, empty degree factor one. Remaining contractions bounded by C_m, and ℓ1 coefficient price avoids any number-of-monomial amplification. Each internal covariance replacement telescopes at fixed degree, error C_{D_i,m} M_i s^{rN/2}, outputs bounded C_{D_i,m} M_i. Integrate over the SAME actual original normalized gauge probability. Thus
```
|〈Π_i P_i〉−E_μ Π_i P_i^χ| ≤ C_{D,k,m} Π M_i (s^{δN}+s^{rN/2}).      (C1)
```
For all even groups s^{δN} may be replaced by s^{2δN}; if any whole group odd target zero and bound uses only s^{δN}. No alteration of gauge sea or mass, and all original same-group contacts retained. Arbitrary gauge-only bounded groups permitted. For complete connected group cumulants (fixed partition formula, graded signs with fixed convention), every subset remains separated. Telescope products of subset moments, each bounded CΠ M_i on its subset, so same bound with k,D-dependent constant. A group residual P_i−P_i^χ has exponentially small readings with any other separated complete groups. This does NOT replace P_iP_i in the SAME group by (P_i^χ)^2; internal contractions must be evaluated on the full group.

If ΠM_i=exp(o(N)), C1 is exp(−cN+o(N)); includes any fixed engineering powers, deterministic independent calibration coefficients at such prices, and the separately measured reflected pair normalizers in physical_mass_ratio.md. Indeed C_JJ≥d_N=exp[−C_m N logβ/q−C(1+log N)^2]=exp(−o(N)), q≈β^{1/1000}, C_GG~C_JJ. Thus all fixed separated even grouped readings/cumulants at those prices have gauge-only representatives; any separated odd group vanishes. This is a precise failure to retain an independent gluino hierarchy on this fixed positive *bare* mass regime, not a statement that its gauge field law is Gaussian. Matching coefficients that read cross-group fields/links must be included in a single full group and fall outside the separation claim. No growing Grassmann degree or normalization faster than the stated threshold.

## Matched Wick comparison at the fixed reflected slabs

Let W_GG be the COMPLETE gauge-composite Wick prediction of the prescribed fixed collar gauge representative G^χ, from independently measured elementary two-point data in a legitimate fixed gauge/transport and composite matching prescription (do NOT use measured composite covariance as primitive Wick input). It need not equal actual C_GG. The existing separately normalized mixed ratio tends to one since |C_GJ−C_GG| is exponentially small and denominator ≥exp(−o(N)). The EXACT algebra gives
```
(C_GJ−W_GG)/√(C_GG C_JJ)
= [C_GG/√(C_GG C_JJ)] (1−W_GG/C_GG) + O(exp(−cN+o(N))).   (C2)
```
Keep the displayed prefactor (→1), particularly if relative Wick quotient unbounded. Survival of this matched defect is now a gauge-only relative Wick defect, not the original bare elementary independent-sector comparator (which correctly predicts zero). If W_GG−C_GG=o(C_GG), C2 vanishes. Existing mesoscopic absolute calibrated_wick estimates do not pay physical subexponential lower d_N, so no claim that relative gauge Wick defect vanishes or survives. This explains why independently normalized ratio→1 by itself cannot certify a renormalized mixed non-Gaussian continuum witness.

## Source/novelty and limitation

Prior PR302 physical_mass_ratio proves two-row J−G mixing and rank-one reflected Gram only. Owner even_gauge_representatives.md at 754083e61b016004fcf2ecfa3fafdd1ecddb4b28 supplies two even centered arbitrary-degree sources under strict subpole absolute error, same-history fine/terminal polynomial; owner PR268 odd screening at strict subpole uses rare comass and length O(β). This packet fixes positive bare m0, arbitrary fixed finite complete separated groups including parity/cumulants, full internal contacts, exponential relative error for independently measured subexp normalizers. Not extrapolated to critical mass, physical tuned sources, Gaussian actual gauge law, full D05 (0/2), or source hierarchy at coincident physical groups. No change to criteria or score.

