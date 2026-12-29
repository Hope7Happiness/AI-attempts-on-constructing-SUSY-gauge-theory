# Actual raw-innovation frozen linear jets: conditional joint sub-Gaussian root tails and rare-roster control

30 Dec working ledger, research author 600. Addendum to D01-original-raw-independent-innovation-linear-graph-jet-annealed-transfer-600-dec30.md 11602B, independently accepted. Exact original raw normalized product law 265c7140270a61cba0e0b2a38e40562fea48cd65 and append to same earlier history e2478a7f62a69a6f949020f901f73ab198a0e28b; original exact Curvature c538a7143c6f641ae5ad171ee5424b01d4a746b8 §4 derivative rooted support; Ends 3c27ff60b3809220492baf75556549295d15ff1b (7),(8). Strengthens single-root first moment to joint rare large row events, without treating different output graph jets as independent. This concerns only the fixed-earlier native frozen linear fresh-noise term on earlier regular predictor base; no score or physical high-gap claim.

## 1. Actual SU(2) log innovations are sub-Gaussian in every direction

Condition on earlier actual history F before appended raw bond noises Y_b. Independent product exact. Set B=βκ≥1, Z_b=log Y_b∈R³ using fixed original Lie metric (define arbitrary at −I, Haar-null), raw radial law as prior. Centered distribution by conjugation (isotropic n), and tail P(|Z_b|>r|F)≤C exp(−c B r²) for all r≥0. By integrating tail,
 E|Z|^{2m}≤C (cB)^-m m! for m≥1.
Any fixed u∈R³, ⟨u,Z⟩ has symmetric law, so E exp(t⟨u,Z⟩)=1+Σ_{m≥1} t^{2m} E⟨u,Z⟩^{2m}/(2m)! (positive even series, bounded compact log). Since m!/(2m)!≤1/m!,
 ≤1+C (exp(C' t²||u||²/B)−1)≤exp(C'' t²||u||²/B)
(enlarge C≥1; (e^x)^C≥1+C(e^x−1) for x≥0). Thus for arbitrary finite deterministic-earlier coefficient vectors u_b, exact product yields
 E exp(Σ_b ⟨u_b,Z_b⟩) ≤ exp(C σ² Σ_b ||u_b||²),  σ²=1/B up to fixed constants.            (1)
No Gaussian approximation and no conditioning on regular output event. Earlier magnetic or raw physical weights M(F) remain outside conditional product.

## 2. Original frozen linear graph coefficient Gram overlap

In notation of previous exact note, let M(X,Y)=(E_p^0)† G_lin(Z) E_h^0(X,Y), at next ratio L, where earlier regular predictor base and coefficient bounds are fixed by F. All fine path lifts for E^0 depend only earlier predictor, no fresh noise. The previous actual derivative/Ends calculation gives coefficient matrices A_{b,α}(X,Y) with
 ||A_{b,α}(X,Y)||≤C C0 L^-3 exp(−c [d(b,LX)+d(b,LY)]/L).
Constants C0,c may depend prior fixed ratio and earlier regular source bound but not N, volume. For any signed real or imaginary matrix component at pair (X_i,Y_i), define normalized real variable X_i^* = ± e^{2η d_i} component(M(X_i,Y_i)), d_i=dist_coarse(X_i,Y_i), choose η>0 small relative c and fine/coarse metric constants. It is Σ_b ⟨a_{i,b}, Z_b⟩ with real vectors satisfying
 ||a_{i,b}||≤C C0 L^-3 exp(−c' d(b,LX_i)/L).
This follows triangle d_i≤C[d(b,LX_i)+d(b,LY_i)]/L plus fixed offset: the e^{2η d_i} factor uses only part of original exponential and leaves localization at X_i. Same anchor bound for reverse row/column orientation using Y_i instead.

For k prescribed pairwise distinct coarse roots X_i (no need additional separation), sum overlap
 Σ_b ||a_{i,b}|| ||a_{j,b}|| ≤ C C0² L^-2 exp(−c'' dist_coarse(X_i,X_j)),
by reserving half exponential for triangle distance and summing O(L⁴) fine bonds. The matrix of overlap has uniformly bounded row/column sums after C0² L^-2 factor, because Xi distinct on four-dimensional coarse lattice; periodic counts also dominated by infinite metric shells. Thus for any real t_i,
 Σ_b ||Σ_i t_i a_{i,b}||² ≤ C C0² L^-2 Σ_i t_i².
Apply (1) conditionally:
 E exp(Σ_i t_i X_i^*) ≤ exp(C C0² σ² L^-2 Σ_i t_i²).         (2)
So even though different graph variables share many raw noise coordinates, their localized coefficient Gram supplies an exact joint sub-Gaussian estimate; no independence of output rows is assumed.

## 3. Weighted row norm event, no hidden output-volume union

Define actual frozen linear row norm R_X=Σ_Y e^{η_0 dist(X,Y)}||M(X,Y)|| with η_0<η; reverse version same. Since Σ_Y exp(−(η−η_0)d(X,Y))≤C_r independent volume, R_X>C_r u implies some Y with ||M(X,Y)||>u exp(−η d). Finite spin/color dimension gives at least one signed real/imag component above c u exp(−η d). Multiplying by e^{2ηd} produces X_i^*>c u exp(η d_i). For fixed choices of Y_i, component and sign, let v_i=c u exp(η d_i). Apply (2) with t_i=v_i/(2C C0²σ²/L²)≥0 and Markov:
 P(∀i X_i^*>v_i | F)≤exp(−c A Σ_i exp(2η d_i)),
 A=u² L²/(C0² σ²).
Every forbidden event at the k prescribed roots has at least one such witness selection. Sum over all Y_i, sign and components independently. Coarse shell multiplicity polynomial; for A≥1,
 Σ_Y exp(−c A exp(2η dist(X,Y))) ≤ C exp(−c' A)
using half exponent to bound by exp(−c A/2) times summable exp(−c exp(2ηd)/2). No V factor. Therefore
 P(∀i R_{X_i}>C_r u | F) ≤ [C exp(−c' u² L²/(C0²σ²))]^k .   (3)
For event at a root either forward or reverse row norm exceeds threshold, union 2^k and use anchor-specific bound as above. This statement is uniform k,N, actual coarse volume and root choices, conditional on earlier regular predictor base and given fixed-earlier rooted derivative norm C0. It concerns row norms of M=E_p^0† G_lin E_h^0, not expectation supremum.

## 4. Rare linear-jet rosters from the actual conditional law

Choose actual scale parameter S=S_{x_s} in original trajectory, threshold u=A0 C0 σ S/L. For sufficiently large fixed A0 (or sufficiently large S), (3) gives per distinct root joint factor e^{-c S²}. Conditional expected number of such bad linear-jet roots is correspondingly small; stronger falling-factorial and cluster arguments are direct, now on level s coarse lattice. For example at coarse volume V_s and ho=exp(−cS²/4) with ho V_s≫1, any q distinct bad roots cost e^{-cS²q}; event total bad count≥ho V_s gives bound (2/ho)^q e^{-cS²q} provided q≤ho V_s/2. Choose q proportional log V_s/S² (or max1) to reach arbitrary powers V_s^-K when in original growing-volume regime. Similarly any connected cluster of k roots has ≤V_s C^k possibilities, joint cost e^-cS² k; k≥A log V_s/S² yields V_s^-K. At finite small V_s or ho V_s small simply first-moment union is valid; no uniform physical-cutoff a_N-rapid claim at fixed terminal s. These are conditional events for the frozen **linear** graph term only.

Any earlier nonnegative multiplier M(F), particularly original |W_I(U_N)| or p0 and earlier regular-base event, can multiply these bounds before integration under same exact original normalization. Do not condition on actual later regularity to reconstruct mgf (2); may intersect event after unconditioned estimate. Actual adaptive end remainder, inherited graph and nonlinear fresh graph remainder not paid by (3). At actual regular compatible whole-path domain prior note provides deterministic adaptive correction; no source statement all history satisfies that. Actual pointwise J0/J1 of full graph, coarse native high/extension and physical-scale Schur equivalence remain open. No grade.
