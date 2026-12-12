# A nonzero mixed Wick response at a preassigned bare mass

Take the original Wilson–Majorana SU(2) lattice, β=4log N, 3|N, periodic in space and antiperiodic for the gluino in time. Fix the exact dimensionless mass m₀=2⁻²⁴, independently of every correlation. It lies in the bare cap. Use the complete adjoint plaquette star S_x and the actual local additive mass score with conditional value j_y(U)=(1/2)Re tr_{spin,color}(D_m(U)⁻¹)_{yy}. This sign is that of ∂_m log Pf(CD_m) with one local mass slot. Positive m gives accretivity, a nonzero monic-orientation Pfaffian on every history, and positive partition. Thus E_m denotes the normalized *original* sea, with no sign modification. At distinct supports, Cov_m(S_x,j_y) equals the original signed gauge–Grassmann connected expectation of S_x and that local bilinear by the local Pfaffian derivative. Every connected Gaussian Wick comparator with these pure gauge and pure matter definitions and elementary parity has value zero, independently of both two-point kernels. Color rotation or tree gauge below is only a method of computing this original reading.

For temporal lags p=p_N→∞ with p≤β^(1/1000) on the same spatial line, the mixed response satisfies

    lim_N p⁸β² Cov_{m₀}(S_0,j_{p e₀}) = K(m₀) ≤ −96/(π⁶m₀) < 0.

The same formula for the coefficient holds in the iterated limit N→∞ at fixed p followed by p→∞. This is a separated, interaction-sensitive result in *fine lattice units*. Its test separation shrinks in physical units. A fixed positive bare mass is a lattice-scale gap, and the normalization is a microscopic one. It does not establish the result at the C16 mass, physical smears, or any positive renormalized physical mass. No coincident renormalization prescription for the physical family is inferred.

## Local reduction to the flat Hessian

Write t=4+m and D=tI−H/2 with the complete Wilson hop H and ‖H‖≤8. For each fixed m>0 the local hopping series for j_y has norm ratio 4/t<1, uniformly in the gauge field, all periods, and the original spin seam. At flat, the local first link derivatives vanish: trace color invariance makes each such derivative an invariant linear functional on the adjoint Lie algebra. Write h_{y;ef}^{ab} for the real symmetric Hessian of j_y at identity in fundamental quaternion angle coordinates U=exp(−iσ·θ), with charge and spin traced. The color block is proportional to δ_ab. For k=1,2,3 individual link variations of length one have bounds C_{m,k}exp(−a_m Σ_i dist(y,e_i)), also along the exponential interpolation from the identity to any link configuration. To see this, differentiate the complete operator power Hⁿ (including repetitions of a link). There are at most C_k(1+n)^k insertion locations with uniformly bounded derivative operators there and remaining powers controlled by ‖H‖≤8. The y,y matrix element cannot involve an edge farther than n+1 steps. Thus n≥max_i(dist(y,e_i)−1)≥Σ_i dist(y,e_i)/k−1, and the geometric series absorbs the polynomial. This uses the norm of the complete Wilson hop, not absolute sums of individual spin-path amplitudes. The infinite-lattice flat Hessian has the same estimates. For local edges well within the torus, termwise comparison through the first possible winding length gives exponentially small period errors, uniformly for edges in a box of radius o(N).

For clarity the following gives quantitative control of the gauge fixing used only for this scalar. Frame near y by the coordinate-ordered vertex paths rooted there, using a fixed centered fundamental cell. The framed link e is the loop going out by the tree, traversing e, and returning by the tree. For a link at distance d<N/8, sorting the appended coordinate step across blocks of the other three coordinates writes this loop as an ordered product of at most C(1+d)² conjugates of local plaquettes, with signs. The conjugating words and faces stay within distance C(1+d); polynomial path length suffices (one may use the current word prefix at each adjacent swap). Reverse traversals use inverse plaquettes. This is the same finite word algorithm as in the [pinned open-tree proof](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/5884e998493c44981587568f31c21cfe000da252/n1/research/october_ym_majorana_20261124/wilson/signed_window/pure_su2_pressure_ratio.md). It provides an explicit deterministic linear map L_e from the framed list of face curvature vectors to their signed tree sum, with at most this polynomial multiplicity. In an abelian linear field it gives the exact tree link potential. Choose the same tree and word sorting in both the regulator and the comparator.

Let θ_e be a shortest fundamental logarithm of the framed link. For an arbitrary product of unit quaternions W_l=q_l I−iσ·v_l the difference between its shortest angle-vector and Σ_l v_l is bounded by C(Σ_l‖1−W_l‖)². When that sum is small this follows by multiplying the factors with a quadratic telescoping remainder and Taylor-expanding the quaternion logarithm. When its sum is at least a fixed constant, the bounded shortest angle and Σ|v_l|≤Σ‖1−W_l‖ give the same estimate after enlarging C. Inverses and conjugations retain this statement. Thus V_P=√β v_P, with each indicated transport to y, gives for every fixed finite L^s norm under the real positive sea

    ‖√β θ_e‖_s + ‖L_e(V)‖_s ≤ C_s (1+d)^C,
    ‖√β θ_e − L_e(V)‖_s ≤ C_s β^(−1/2)(1+d)^C.

Here the one-face exponential moments from the angular-window proof give all moments of √β‖1−U_P‖ uniformly in position, orientation and N. For a deep edge use only |θ_e|≤π; its Hessian or third-derivative coefficient is exponentially small in N. A global spanning frame agreeing on the local coordinate tree exists by extending that rooted tree. Gauge invariance lets us Taylor-expand j in these variables without changing its value.

Taylor's theorem along the simultaneous edge rotations, the zero flat first derivative, and the exponentially summable all-background third-derivative bound yield in L²

    β[j_y(U)−j_y(I)] = (1/2) Σ_{e,f,a,b} h_{y;ef}^{ab} L_e(V)^a L_f(V)^b + error.

Restrict the displayed sum to dist(y,e),dist(y,f)≤R. Its error is at most C_m[β^(−1/2)+e^(−a'_m R)+poly(N,β)e^(−a'_m N)] after shrinking a'_m>0. Indeed the third-order term is bounded using Hölder with three moments of √βθ at each tuple. Replacing each quadratic factor by L_e(V) costs the second estimate above, and summing all polynomial distance factors costs a constant. Omitted far edges are estimated before replacing their logarithms. Signs from non-Abelian transports occur inside L_e but are orthogonal rotations; no factorization approximation is used. The finite Hessian can be replaced by the infinite flat Hessian on this patch with exponentially small error. These bounds also imply a uniform L² bound on β(j_y−j_y(I)) for fixed m. Both X_x=Σ_{P∋x}|V_P|² and its centered form have uniformly bounded moments, so the same errors apply after taking a covariance.

## Passage to the periodic Maxwell contraction

At fixed p,R the joint rooted Maxwell law of the finitely many locally transported faces and the single-star squares, with the single-face exponential moments, suffices for this passage; one can take N→∞ then R→∞ and obtain the stated iterated result. For the simultaneous growing window use R=ceil(c_m logβ) so that e^(−a'_m R)≤β^(−1) and these errors remain o(p⁻⁸). The following details explain why this growing probe does not assume a rate in the fixed-test theorem.

Write Q_R=(1/2)Σh L_e L_f for the quadratic expression just obtained. Its expansion is a sum of scalar dots of pairs of transported face vectors, with total absolute coefficient bounded by C_m: sum |h| times the two polynomial tree-area counts. The identical statement holds when each of the two path prescriptions is retained separately. Clip each argument vector radially to length √B, B=B₀ logβ. Clip X_x by replacing each of its 24 vectors in the same way. The one-face exponential bound, Hölder, and the polynomial moments give product and mean truncation errors O_m(β^(−2)) upon choosing a fixed sufficiently large B₀. One may bound errors separately term by term using the absolute coefficient sum, so no independence or rare-event estimate across a growing box is needed. The periodic Gaussian comparators have the same uniform single-face exponential tail.

Apply the mesoscopic pure-source log moment and sea entropy proof to X_x Q_R and the two one-point readings. In its upper boxes the star and all R-neighborhood faces/paths of the probe fit together except for a fraction O_m((p+R+1)/b) of translates; b=ceil(β^(1/48)). The clipped scalar test is bounded by C_m B² and has Euclidean Lipschitz constant C_m B^(3/2) after transports are replaced by identity in the box gauge. For the Lipschitz bound, change any list of face arguments, use the radial clipping contraction and the bounded absolute sum of all coefficient-pair terms. Even if one treats all O(R⁴) faces as independent slots per translated test, each face occurs in at most C(1+R)^4 translated lists. The log concentration term is therefore at most C_m t_src² B³(1+R)^4 per site, and the open-box-to-periodic Gaussian coupling costs at most C_m B^(3/2)(1+R)²/√b. Repeated occurrences of individual faces in different tree sums are absorbed in the absolute coefficient bound before using this overlap estimate.

On a retained upper box every link lies within R_b=Cb⁴√(logβ/β) of identity. In each dot the (common) tree root rotation cancels; each remaining adjoint transporter differs from identity by O_m(poly(R)R_b) by telescoping its word. Dropping the transports in the product costs C_m B² poly(R) R_b per test. Replacing each clipped face vector by the clipped linear box curl costs C_m B^(3/2)√β R_b². Both are o(β^(−1/96)) up to powers of logβ for this b. The original probe is gauge invariant, and only the Gaussian comparison drops these transports on the retained box. The same errors on the ignored translates are bounded by their count times C_m B². The denominator is the pure partition in the pure comparison and the true positive-mass partition after the entropy step; the original absolute and oriented seas coincide at m>0.

Optimizing |t_src| as in the mesoscopic proof with the extra factor (1+R)² in its denominator gives a uniform product and mean error

    O_m((1+logβ)^C [β^(−1/96)+(p+1)β^(−1/48)]).

Here C is fixed and finite; samples consist of fixed-order polynomials with fixed Hölder exponents and the tree word lengths grow only polynomially in R. The entropy cost per site is ≤C(β^(−1/5)+N⁻¹) from the full-cap theorem and fits the same budget. The quadratic-tail error already estimated is smaller. Thus after multiplying by p⁸ all errors vanish uniformly for p≤β^(1/1000). In the comparator each tree map is now the deterministic linear face signed sum. Its coefficient tail past R is O_m(e^(−a''_m R)); the constant c_m can be enlarged to cover every tail used here. This establishes the finite-periodic Gaussian contraction for the growing-p physical mixed readout. [Original angular-window face moments](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/072ca694f1453f0c7ffad646e29ef974d94dbd35/n1/research/openai_november_reproduction_20261201/majorana_elimination/separated_center_ward_covariance.md) [Full-cap entropy (5)](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/754083e61b016004fcf2ecfa3fafdd1ecddb4b28/n1/research/openai_november_reproduction_20261201/majorana_elimination/endpoint_pfaffian_pressure.md)

## Long-lag coefficient

In the last Gaussian calculation, elementary colors are independent. For an oriented plane π and adjoint color a let A^{π,a}_e equal the linear tree potential of the constant unit fundamental angle curvature in this plane/color, zero in all other planes/colors. This is the finite signed sum defining L_e, so it grows at most polynomially with distance to y. No nonperiodic field is inserted in any finite signed partition. Let

    H_{π,a}(m) = Σ_{e,f,b,c} h_{y;ef}^{bc} (A^{π,a}_e)^b (A^{π,a}_f)^c.

Absolute convergence follows from the derivative bounds above. In the Gaussian contraction, Cov(X_x,Q_R) equals the sum of h_{ef} times the product of the two cross-covariances; the two Wick contractions cancel the factor 1/2. By the signed star spectral calculation, for every fixed e, p⁴ times the covariance of a star face of plane π,color a with L_e is ±A_e^{π,a}/π², including the sign of any face orientation used in L_e. The electric sign is minus and the magnetic sign plus. For a finite-periodic dominating bound, when e is within c p of y all its tree faces are at time distance ≥p/2−O(1) from the insertion and their cross-covariances are O(p⁻⁴) by the same Fourier shell bound (spatial phases have modulus one). Otherwise p⁴≤C(1+dist(y,e))⁴ and projection entries have magnitude ≤1. After summing tree faces this is a polynomial distance bound, summable against the Hessian of j. Dominated convergence and the four faces in each plane at x give

    K(m) = −(16/π⁴) Σ_{π,a} H_{π,a}(m).

Here −4 is from βS_x=constant−4X_x, with an additional 4 from the anchor count. Electric/magnetic signs square. Cubic symmetry and global color rotations make the 18 H values identical on the infinite lattice. The time AP boundary has disappeared from the flat Hessian by winding suppression. Tree changes add exact gradients to the abelian external potential and do not change this quadratically gauge-invariant directional Hessian.

## An independently computed constant-flux Hessian

For one plane 12 and one color, use a *periodic weak abelian probe* on direction-2 links alone, with fundamental angle u cos(kx₁+α) in generator −iσ₃. Take nonzero commensurate k→0 and average the phase α uniformly; auxiliary increasing periodic boxes through multiples of the wavelength compute the infinite-volume flat Hessian. This is a perturbation about flat *only for calibrating the coefficient*. It leaves the sea in the preceding proof unchanged. The corresponding charge shifts on adjoint colors are ℓ=0,+2,−2. Translation averaging in the auxiliary volume produces the same local score Hessian as the phase average. Indeed translation shifts α, and the antiperiodic seam is movable by site signs. At fixed m, norm convergence of the massive hop series and its first several derivatives justifies termwise infinite-volume limits for these periodic probes, as well as phase averaging and mass differentiation. Alternatively these limits are ordinary Riemann sums of smooth propagators with gap m.

In a local tree gauge about the probe site the linearized link potential is the signed sum of the plane-12 fluxes cos(k(x₁+1)+α)−cos(kx₁+α). After division by k, each tends to −sin α times the constant unit-curvature tree potential, and its norm is bounded by the polynomial filling count. This follows before any limit by abelian commutation; no growing link is turned on at fixed finite volume. Hence phase-averaging the score Hessian and dividing by k² gives H_{12,3}(m)/2 by dominated convergence against the local Hessian. This fixes both the sign convention and the cosine amplitude normalization.

Write the infinite-volume symbol and vertices

    D=m+Σ_μ(1−cos p_μ)+iΣ_μ γ_μ sin p_μ,  S=D⁻¹,
    V₂=∂₂D=sin p₂+iγ₂ cos p₂,   W₂=∂₂²D.

All momentum integrals below are over the Euclidean Brillouin zone with measure d⁴p/(2π)⁴. At flat, the phase-averaged second derivative of log Pf per volume equals

    (1/4) Σ_ℓ ℓ² Re ∫ tr [ S W₂ − S V₂ ((S(p+k e₁)+S(p−k e₁))/2) V₂ ].

To see the normalization, Majorana log Pf is half log det, each linear cos vertex has two amplitudes ℓ/2 and the diagonal phase-averaged quadratic vertex is ℓ² W₂/2. The first derivatives connect p to p±k e₁; direction 2 is transverse so V₂ does not change between the two momenta. The overall local score is the global mass derivative of this *volume-averaged* log Pf expression, since summing all local majorana mass slots differentiates the uniform mass. The k=0 expression in brackets integrates to zero as a p₂ derivative of tr(S V₂). At any fixed m>0 Taylor expansion around k=0 is justified by the gap, including one m derivative. The order-k² log Pf coefficient is −J(m), since Σ_ℓℓ²=8, where

    J(m) = Re ∫ tr[S V₂ (∂₁² S) V₂]
         = −Re ∫ tr[(∂₁ S) V₂ (∂₁ S) V₂].

The last equality uses periodic integration by parts and ∂₁V₂=0. This proves the exact lattice equality H_{12,3}(m)=−2 J′(m). It involves the low spatial momentum of the external gauge probe; a derivative of the momentum-integrated pressure coefficient alone would not identify it.

## Explicit sign at m₀

We compare *only the derivative of this free lattice coefficient* with the continuum-symbol integral, not the signed measure with an unbounded continuum effective action. Write r=|p|, D_c=m+iγ·p, S_c=D_c⁻¹, V_i^c=iγ_i, and d=m²+r². At the level of the J integrand one has exactly

    −tr[(∂₁ S_c)iγ₂(∂₁ S_c)iγ₂] = 4[d⁻²−8p₁²p₂² d⁻⁴].

Indeed ∂₁S_c=a I+iΣ b_jγ_j with a=−2mp₁/d², b_j=−δ_{j1}/d+2p₁p_j/d². The negative trace equals 4(a²+|b|²−2b₂²); a²+|b|²=d⁻². Only the m derivative is integrated over R⁴; the undifferentiated continuum J would need a UV prescription. Differentiating and setting p=m u gives an absolutely integrable radial integral. The sphere mean of u₁²u₂² is |u|⁴/24, and the radial measure is r³dr/(8π²). Consequently

    m ∫_{R⁴} ∂_m{4[d⁻²−8p₁²p₂² d⁻⁴]} d⁴p/(2π)⁴
     = (1/(2π²)) [−4·(1/4)+(64/24)·(1/8)] = −1/(3π²).

The two radial integrals are ∫₀∞ r³(1+r²)⁻³dr=1/4 and ∫₀∞ r⁷(1+r²)⁻⁵dr=1/8, from v=r²/(1+r²). The sphere moment follows by rotational invariance and (Σ n_i²)²=1.

Here are elementary absolute constants to certify a mass *chosen in advance*. For 0<m≤1 and Brillouin r=|p|, the exact free squared singular value is m²+2(1+m)W+2Σ_{i<j}(1−cos p_i)(1−cos p_j) with W=Σ(1−cos p_i)≥2r²/π². Thus ‖S‖,‖S_c‖≤3/(m+r), and all V_i,V_i^c have norm one. For r≤1, ‖D−D_c‖≤r²/2+r³/6≤r² and ‖V_i−V_i^c‖≤2r. The exact resolvent identity gives ‖S−S_c‖≤9r²/(m+r)²≤[3/(m+r)]·3r. Since ∂₁S=−SV₁S and ∂_m S=−S², the J′ integrand is the sum of four traces, each a word with five S and four V factors. Each trace has spin dimension four. Telescoping all factors gives

    |J′_latt(p)−J′_cont(p)| ≤ 16·3⁵·(5·3+4·2) r/(m+r)⁵
                              < 90000 r/(m+r)⁵  (r≤1).

Elsewhere the absolute value of each individual integrand is ≤16·3⁵/(m+r)⁵. Extend the lattice integrand by zero outside the Brillouin zone. The Euclidean unit ball is inside it, so these inequalities suffice for the whole error. On the unit ball integrate r⁴/(m+r)⁵≤1/(m+r); outside it integrate r³/(m+r)⁵≤r⁻². This yields the explicit, regulator-free inequality

    |m J′(m)+1/(3π²)| ≤ m [90000 log((1+m)/m)+8000]/(8π²).

For m₀=2⁻²⁴, log((1+m₀)/m₀)=log(2²⁴+1)<25 and m₀(90000·25+8000)<4/3. We get J′(m₀)≤−1/(6π²m₀), H_{12,3}(m₀)≥1/(3π²m₀), and summing the 18 generators gives the asserted K(m₀)≤−96/(π⁶m₀). The same error bound shows lim_{m↓0}mK(m)=−192/π⁶. Neither this small-m free calibration nor its source-independent choice of m₀ interchanges the order of the interacting cutoff and mass limits.

The phase average in the long-wave computation is applied to the second variation. For a commensurate probe with twice its momentum different from zero modulo $2\pi$, only frequencies zero and twice the probe momentum occur, so the spatial average at this order equals the phase average. All 18 entries use the positive elementary-face convention; reversing a face reverses its linear covariance and leaves the final squared factor unchanged.
