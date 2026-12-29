# Stopped multiscale local shifted Schur detector of concentration, with exact flat high-gap contrast

29 Dec 2026 UTC, /root/600_remaining_value. Original actual analysis geometry, no score or new gauge law. Continues D01-deterministic-local-Dirichlet-heat-polynomial-concentration-witness-600-dec29.md and original #1041 exact ternary/high Schur sources 5d3b96f09f3b88cc7c9252ca8e8a74625da115ed, 07ebb8835ded82f0d26218f8f06bc552dd51d29b, independent actual fixed-collar first high gap fba247873120528669e723c867f0396c3062a944, adaptive local observation 9844dfd8214c61055aaa6f8588f218762c3e08f3, original flat first jet d0b1212472c73eda8144808364c71a019558d6dd. Original local Wilson form eabdc56e95619b72c8ac73711bea90fe9a2a365f (3). This is a **stopped deterministic detector**, not an assumption global spectral/source gap across interacting history. It gives bounded-size coarse matrix spectral tests unless a separately explicit locality cap is lost. The new exact inertia mechanism avoids requiring each low eigenvector to have a lower coarse-frame overlap or multiplying lift norms. No claim these analysis Schur matrices are the original native smooth B_s centered coarse operators.

## 1. Input shifted local pencil on actual fine gauge

Take any fixed union of at most three prior physical cells and smooth cutoff as in heat witness. Choose h=3^J up to fixed ratio to physical ℓ/a, pad buffered support K to union of full nested ternary h-cells, finitely many, volume O(h⁴) and nonwinding components diameter O(h) (ℓ sufficiently small). Padding retains actual localized test vector w. Let H_K=P_K D†D P_K, actual compression with exterior action retained. As proved in heat witness, on concentration h² Rayleigh(w)≤ε for arbitrarily small fixed ε by η,Rℓ small. Flat AP H_flat,K≥L_flat,K/14 and Dirichlet Poincare L_flat,K≥c h^-2. Choose fixed λ=ε_0/h² with ε_0<c/28 and concentration ε<ε_0/2. Then actual A_0=H_K−λ I has negative direction; flat A_0^flat≥L_flat,K/28>0. This is a local shifted positive-energy pencil (Hermitian, possibly indefinite); no inverse of original D or p0 division. Every true kernel/saturation remains allowed in this deterministic diagnostic.

## 2. Coarse sequence by exact shifted Schur, local tests only when certified

At level j coarse site set K_j is union of complete 3-cells; final K_J has bounded number of sites. Define Q_j actual gauge-covariant **analysis** coisometric block means on each 3^4 cell, transport each fine/root coordinate to parent root via fixed canonical ordered gauge paths (for deeper levels use the literal chosen nested root paths in the original gauge; spin lifts retained). These are deterministic real spin-blind unitary path sums, Q_j Q_j†=I. They are not asserted equal to overlapping actual smooth native columns B_j. Gauge covariance at parent roots is preserved. At flat gauge in common lift Q_{j} are literal arithmetic means and their composition is coisometric mean Q_b with b=3^j and factor b^-2 per site.

Let W_j=ker Q_j, P_j=I−Q_j†Q_j. A_j Hermitian matrix (spin/color blocks). To decide whether to eliminate W_j, first examine its coarse second kernel moment

 M_j = sup_x Σ_y (1+dist_j(x,y))² ||A_j(x,y)||.

Fix a constant M0 (independent of fine cutoff) and positive threshold γ. If M_j>M0, record **locality-cap failure** and stop. No presumption this failure is rare or a bounded-size local test. It is explicit separate analytic obstacle, not silently assumed away.

Otherwise use partition Σ_α χ_α²=1 of parent 3-cell roots at fixed large radius R0 in coarse bonds, χ constant within each parent cell, gradients ≤C/R0 in parent root metric, bounded overlap, supports bounded number of cells. Extend as scalar multiplication on K_j. Because χ constant on each block, χ W_j⊂W_j. Standard discrete matrix IMS:

 |⟨u,A_j u⟩−Σ⟨χ_α u,A_j χ_α u⟩| ≤ C M0 R0^-2 ||u||².

Indeed factor in kernel is 1−Σχ_α(x)χ_α(y)=1/2 Σ(χ_α(x)−χ_α(y))², ≤C min(1,dist_j(x,y)²/R0²), with coarse within-cell distance zero where χ equal; apply Schur row/column bound since A_j Hermitian. Choose fixed R0 before cutoff so error≤γ. For each patch of χ define fixed-dimensional local high subspace W_j∩{supported in its complete parent blocks}; test minimum eigenvalue of compressed A_j there (empty subspace passes). If any <2γ, record that **local high-test failure** and stop. Each eigenvalue test on bounded coarse sites is gauge invariant, can express as PSD principal-minor sign tests of bounded-degree matrices after subtracting threshold. Observable count per patch fixed, no fine h² power. If all local pass, IMS on W_j gives P_j A_j P_j|W_j≥γ. This is a certified local-subspace gap in current K_j only, no global assumption.

On pass, define C_j=P_j A_j P_j|W_j, G_j=P_j C_j^-1 P_j (extended zero), and

 A_{j+1}=9 (Q_j A_j Q_j†−Q_j A_j G_j A_j Q_j†).         (S)

Exact block congruence factorization, C_j positive, gives inertia(A_j)=inertia(C_j)+inertia(A_{j+1}); positive factor 9 changes none. Therefore negative direction survives each successful elimination, no need to recover or track actual mode. If all tests pass through J, final bounded-dimension A_J has negative direction. This is a deterministic disjunction for true concentration: locality-cap failure at some level, bounded-size local high-test failure, or negative eigenvalue in terminal bounded-size coarse pencil. It does not assert all tests are bounded-range functions of original microscopic U, since A_j itself is exact recursively generated analysis operator.

If input has exponentially weighted row/column locality and C_j≥γ, fixed-step weighted inverse yields exponential locality of G_j and output, with constants depending on input moments and γ. This is original #1041 one-step mechanism; constants need not persist uniformly through J. Stopping on M_j makes this missing multiscale estimate explicit. No hidden product of lift norms or positive lower frame at every step.

## 3. Exact flat AP uniform high-gap contrast by collapsed means (no growing C^J)

Flat case initial A_0^flat≥L_flat,K/28. Under nested flat mean Q_b=Q_{j−1}…Q_0 for b=3^j, exact associative minimization (positive block) gives

 ⟨g,A_j^flat g⟩=b² inf_{Q_b u=g}⟨u,A_0^flat u⟩.

This is direct total Schur, no product of constants. Extend u by zero outside K on lifted lattice; flat AP signs trivialize on nonwinding components and the same lower bound applies with Dirichlet boundaries. Let g=Q_bu where g_R=b^-2 Σ_{x∈B_R}u(x), blocks B_R of b^4 sites. For adjacent coarse blocks j and j+e,

 |g_{R+e}−g_R|² ≤ Σ_{x∈B_R}|u(x+b e)−u(x)|²
                 ≤ b Σ_{x∈B_R} Σ_{k=0}^{b−1} |∇_e u(x+k e)|².

First Jensen uses exactly b^-4 factor times b^4 sites; second telescopes and Cauchy. Sum over all coarse edges including boundary to zero exterior; any original fine edge counted at most b times for fixed axis, hence

 ⟨g,L_coarse g⟩ ≤ C b² ⟨u,L_flat,K u⟩.

The factor half in the definitions of L fixed, constants independent b and K. Thus A_j^flat≥c_1 L_coarse for every j. On W_j (mean zero on each 3-cell), internal Neumann path Laplacian spectral gap 1 (or the corresponding half constant) gives ⟨g,L_coarse g⟩≥c_2||g||². Consequently all flat local high tests have uniform min≥c_1 c_2, independent J; choose 4γ<c_1c_2 and they always pass. Flat final A_J strictly positive by original positive Schur. Therefore any actual bounded-size low high-test failure or negative terminal direction is a quantitative contrast to exact flat. This proves high-gap contrast, NOT a uniform locality cap for these flat local Schur matrices; the proof of A_j≥c_1 L gives lower form, not row moment upper. Actual or flat M_j cap failure remains separately unresolved by this argument. Nor does comparison to flat imply actual ensemble rarity.

## 4. Precise relation and missing bridge to original centered coarse RG

Original #1041 fixed collar ternary high gap establishes coercivity of the actual fine normal D on global measured h3 mean-zero, and exact positive/centered Schur K_Q, D_c identities on ordinary full torus. Our initial local shifted high test is related, but uses padded Dirichlet H_K and local means; no claim native B_j equality. At later j the actual stored shifted Schur differs from zero-shift H_j and from centered D_j†D_j. On any pass sequence up to b, cumulative eliminated block on ker Q_b is positive at the chosen λ by nested inertia. Hence positive there at all t∈[0,λ]. Direct shifted Schur for H_K−t I is well-defined on same complement, even if full matrix singular. Writing its lift L_b(t)=Q_b†−P(H_{00}−t I)^−1P H_K Q_b†, exact differentiation gives

   d/dt S_b(t)=−L_b(t)† L_b(t),
   S_b(λ)−S_b(0)=−∫_0^λ L_b(t)† L_b(t) dt.

Proof use derivative inverse = (H00−t)^−2, so dS=−I−Q_b H_KP (H00−t)^−2 P H_K Q_b†, exactly minus lift Gram (orthogonal components). Associativity says stopped A_j=b² S_b(λ). Thus comparing actual shifted detector to zero-shift stationary/coarse graph requires actual bound on cumulative lift Gram (or proving shifted pencil close directly), not merely h3 positivity. If L_b large, tiny λ in fine units need not be tiny in coarse normalized matrix. No such uniform lift/coarse comparison follows from inertia itself. Original #1041 positive covariance comparison is first-step on full same D and named high gap, not arbitrary local shifted pencils through J. Original flat first-jet Gaussian estimate controls reference linear graph, not actual nonlinear same-history and shifted local source law. Therefore no evidence existing fixed-degree source Local moments directly apply to these actual recursively generated coarse matrices, despite bounded size of local tests.

The useful exact reformulation is a deterministic *hierarchy of finite coarse spectral tests* rather than one fine polynomial degree h²: local high-test failures or terminal negative appear unless uniform locality cap itself fails. Actual analytic program is to bound mean/locality of true coarse operators under original physical source and identify this shifted pencil (or actual compatible replacement), paying rare failure at each scale. No assumption that global source gap already exists, no proof of actual integrated rarity, no score.
