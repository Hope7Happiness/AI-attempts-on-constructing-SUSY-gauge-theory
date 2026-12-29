# Exact measured disjoint mean versus native four-box column on the same actual gauge

30 Dec research author 600. Source-only new comparison, no score. Original Stationary be6db9289afcec35ad04616a858153b785a437dd §1 native smooth column, fixed-collar measured ternary means fba247873120528669e723c867f0396c3062a944 (Q3), original Wilson local form eabdc56e95619b72c8ac73711bea90fe9a2a365f Eq(3). Here compare the one-step canonical direct measured path mean at the same b=L odd ternary scale and on the identical actual fine gauge. Not a claim literal unequal-width measured Q equals the auxiliary S, nor a native multiscale kinetic identity.

## 1. A path-coupled intermediary and exact covariant-gradient estimate

Consider nonwinding centered b-cell offsets B, every coordinate integer in [−(b−1)/2,(b−1)/2], |B|=b^4. Coarse roots R have fine coordinates bR, and the root-plus-B cells partition the actual periodic fine torus; AP seam included as flat spin sign. Numerical p1(z)=b^-4 1_B(z), native p=p1^{*4}. For one fixed coordinate-order direct path P(z) let T(P) parallel-transport endpoint spin-colour to beginning, unitary. Against actual measured mean Q (one fixed direct order), Q_R u=b² E_{z1∼p1} T(P_R(z1))u(R+z1) (root positions hereafter fine). For original normalized native column N=b^{1/2}S, N_R u=b² E_{z1,...,z4} E_{order} T(P_R(z1+...+z4))u(R+z1+...+z4). Every native coordinate order averaged with fixed weights. Both operators are contractions by Schur: adjusted row sum b², column sum b^-2. Q is coisometric. This uses exact periodic cover and no multiple offset identifications within a row (original side sufficiently large relative b); periodic global sums below remain valid even if path wraps because all translations preserve the AP signed norm.

Define C_R u=b² E_{z1,...,z4} T(P_R(z1)P_{R+z1}(z2)P_{R+z1+z2}(z3)P_{R+z1+z2+z3}(z4)) u(R+sum z_i), using same direct measured coordinate order in the first leg, any fixed later orders (or average). Each concatenated path length ≤8b. This is merely a deterministic coupling (not substituted for either physical or native column). It too is a contraction by same absolute weights.

For any field u on the actual gauge, telescope the transported field along legs 2–4, starting at R+z1. Difference of adjacent values under parallel transport is exactly one signed covariant forward or backward difference Δ_d u(x), norm preserved by preceding transports. At fixed offsets z2,z3,z4 and orders, the collection of all later edge anchors is R+z1+v for a sequence of fixed translations v independent of z1. Since z1 uniformly fills one partition cell, b^4 sum_R E_z1 ||Δ_d u(R+z1+v)||²=||Δ_d u||² exactly (same AP). Apply Jensen over all offsets, Cauchy to the ≤6b later steps, then sum over coarse roots. Therefore
  ||(C−Q)u||² ≤ C b² sum_{positive dirs μ}||Δ_μ u||²
              =2 C b² <u,L_cov u>.                     (1)
No root concentration, no gradient norm of a gauge transform, no sup over row endpoints. Uniform z1 modulo b is essential. A naive comparison to the value at the root would instead lose powers of b from path bottlenecks.

## 2. Direct native path versus concatenated path: exact localized holonomy defect

At fixed offsets and native order let U_direct, U_concat be exact unitary transports between same root and endpoint (including AP winding on common lifts). Write
  ω(R,z1,z2,z3,z4,order) = ||U_direct−U_concat|| ≤2.
Define actual nonnegative gauge-invariant scalar Ω_b(x) by
  Ω_b(x)^2 = b^4 sum_R E_{z1,...,z4,order} 1_{R+sum z_i=x mod period} ω².
For every x the same expression without ω² is exactly 1 by uniform distribution of p modulo b, so 0≤Ω_b≤2. Jensen over paths and offsets for each row, then sum, gives the exact form
  ||(N−C)u||² ≤ Σ_x Ω_b(x)^2 ||u(x)||².                  (2)
This is a concrete actual local gauge observable, not a free comparison constant. It measures the loop made by direct versus concatenated paths; no assumption about measured Q being the smoothed native row. Every loop remains in a fixed Cb neighborhood of endpoint. To bound ω by elementary chords, sort all signed steps of the concatenated path into the chosen direct axis order by adjacent commutations of distinct axes, then cancel opposite steps within each axis. There are ≤C b² elementary swaps; each changes transport by exactly one oriented plaquette chord, and cancellations cost zero. All vertices lie within Cb of endpoint since total length ≤8b. AP seam is a flat scalar and same lifted displacement. Hence
  Ω_b(x) ≤ min(2, C b² max_{plaquettes p within Cb of x}||1−Ad U_p||).
No assumption all elementary chords small is needed for exact (2), and locality is explicit. Gauge invariance follows from common endpoints: transport difference conjugated by unitary factors at root and endpoint, norm fixed.

## 3. Exact same-history physical spectral estimate

Combine (1),(2) with the original local form L_cov≤14 D†D+W (eabdc… Eq(3); W actual 30× local adjoint chord function, not Wilson mass). For every actual u,
  ||(N−Q)u|| ≤ C b (14||D u||²+||W^{1/2}u||²)^{1/2}+||Ω_b u||. (3)
For the actual low projector E_t=1_[0,t²](D†D), this is the genuine deterministic low-subspace comparison
  ||(N−Q) E_t|| ≤ C b (14 t²+||W^{1/2} E_t||²)^{1/2}
                       +||Ω_b E_t||.                    (4)
No assumptions on p0, normality beyond original D form, or inverse heights. More useful for same-history marked source: for any actual finite matrix A whose columns lie in E_t,
  ||(N−Q) A||_HS² ≤ C b²(14||D A||_HS²+||W^{1/2}A||_HS²)
                                  +2||Ω_b A||_HS².      (5)
This is a columnwise exact positive inequality, hence multiply original positive p0 or source norm and integrate without changing measure; no source factorization. Taking A=E_t, or E_t times a truncated pseudoinverse/charge-compatible marked coefficient, gives an exact source-weighted comparison of actual measured and native rows with identifiable positive weighted W and loop terms. A fixed high cutoff ensures no pseudoinverse singularity; exact kernel/saturated history still requires original undivided cofactor, not division by p0.

For a regular actual region where W≤C δ and all relevant loops have Ω_b≤C b²δ, (4) gives C(b t+b√δ+b²δ). This holds for original measured direct mean on same gauge (global bound if all relevant supports; localized version requires actual u supported with full relevant buffer and exterior D action retained). At flat W=Ω_b=0 it gives C b t, with no volume factor. For physical b∼a^-1 and microscopic near-zero t∼a r, first term O(r), but actual W contribution and loop potential can dominate; original microscopic tiny chord at polylog b does not imply physical b²δ≪1. Actual source-weighted estimates for W and Ω_b on the same inverse-weighted low subspace remain necessary. Moreover original multi-step native S reads generated coarse gauge, not the same microscopic b-path used here, so replacing cumulative measured Q_b by a product of native S requires a genuine same-history comparison at each step with actual kinetic energy controls. This theorem only compares literal direct measured one-step and native four-box rows on an identical gauge.

The previously proved fresh-noise concentration compares native N(U) with N(predictor) and is independent of D; combining it with (3) is legitimate only after using the same actual gauge in (3), and does not remove the W/loop suppliers. Thus exact missing estimate is now explicit: source-weighted low projected covariant-gradient/W and loop multiplication norms, rather than generic native row smallness. No unrestricted low tail or grade.
