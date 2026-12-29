# Deterministic local Dirichlet spectral contrast for the exact three-cell concentration event

29 Dec 2026 UTC, /root/600_remaining_value. Source mathematics, no score. This identifies a finite family of actual gauge-invariant deterministic observables detecting the concentration complement from D01-fixed-separated-four-region-visibility-or-three-cell-concentration-600-dec29.md, with uniform order-one contrast to the flat AP reference. It does not infer a rare actual deviation from that reference. Exact original sources D01-three-cell-concentration-original-Startup-rarity-comparison-HOLD-600-dec29.md, #1024 657eb3723f0a26b5d35dfec9d103190856472472 §1, original local Wilson form eabdc56e95619b72c8ac73711bea90fe9a2a365f (2),(3), original AP Regulator/Decay exponential locality 2744ecf76ac37fc8f137dc6aca1c0f59a11a3952 (3), #1041 adaptive local low observation 9844dfd8214c61055aaa6f8588f218762c3e08f3, actual reference first jet d0b1212472c73eda8144808364c71a019558d6dd. Same regulator/collar/one original law. No invented coarse Dirac matching.

## 1. Deterministic finite Dirichlet heat witness

Choose the prior fixed family of translated separated grids, physical cell side ℓ sufficiently small relative period, h=ℓ/a. For every union U of at most three retained cells, choose deterministic support K={distance to U≤h/2} in fine site units, rounding by fixed constants. There are finitely many such choices independent of N. Each connected component of K has diameter O(h) and lifts to finite lattice box (merge adjacent components; ℓ≪period, at most three cubes), |K|≤C h^4. Let P_K be site projection with all spin/color included. Define actual finite positive Dirichlet operator

 H_K=P_K D†D P_K restricted to ran P_K,    0≤H_K≤1.

This is compression of the original full D†D, NOT D_K†D_K with its outside contribution removed. Gauge covariance D(U^g)=G D(U)G† and commutation G,P_K imply all its traces and eigenvalues are gauge invariant. Actual event observables depend only on our fixed K and original microscopic gauge, with no chosen low vector in their definition.

If previous concentration complement occurs for a true normalized low-spinor combination z, mass outside U≤η², and ||Dz||≤aR (R is upper physical singular height of the cluster, including regular and kernel-positive cases), use χ=1 on U buffered h/4 and support K, Lipschitz C/h. Exact original D exponential row bound yields ||Dχz||≤aR+Cη/h+C exp(−ch), same as prior #1024 argument. With ||χz||≥sqrt(1−η²), Rayleigh quotient gives

 h² λmin(H_K) ≤ C (R ℓ+η+h exp(−ch))²/(1−η²).           (L)

This is on the original actual gauge draw, arbitrary low-span vector; no one-sided action assumption or topology. At small physical R and sufficiently small fixed η (prior grid δ+ε), upper can be arbitrarily small.

For a parameter τ>0 define deterministic gauge-spectral observable

  S_K(U)=Tr_{ran P_K} exp(−τ h² H_K(U)).                  (S)

On the actual concentrated history its nonnegative trace ≥exp(−τ h² λmin)≥3/4, once choose η and Rℓ small enough at fixed τ. No unknown eigenvector enters S_K.

## 2. Exact flat AP contrast uniform in lattice cutoff

At the flat AP original gauge D_flat, local form (3) with W=0 gives H_flat≥L_flat/14 and same on K. Each lifted component Dirichlet free covariant scalar Laplacian after flat seam trivialization has gap≥c/h² by discrete Sobolev and Hölder over support volume O(h^4), as in prior note. Thus λmin(H_flat,K)≥c'/h². Eigenvalue min-max and heat trace comparison imply

 Tr exp(−τ h² H_flat,K)
 ≤ e^(−c' τ/2) Tr exp(−(τ h²/28) L_flat,K)
 ≤ C e^(−c' τ/2) τ^-2.

For second bound, killed nearest-neighbor heat kernel is dominated by infinite-lattice scalar free heat kernel: positive path expansion of e^(−vL) on K has only paths staying in K; flat AP seams removed on each nonwinding lifted component, or bound their signs in absolute value. Standard lattice diagonal ≤C v^-2 (same original heat bound proof eabdc… §2; v≥1 here), multiply by fixed spin/color12 and |K|≤C h⁴. This uniform bound holds even union of 3 cells. Choose fixed τ large enough that RHS≤1/4. Then choose η, and Rℓ as in (L), so actual S_K≥3/4. The actual concentrated gauge therefore differs from flat reference by ≥1/2 on at least one observable in this **fixed finite family**. This is stronger than a mere kinetic/absolute curvature floor: it detects exact localized physical low mode by spectral contrast without requiring both Weyl partner support or source visibility. It is not a claim actual interacting expectation equals flat or that perturbative reference concentration bounds actual S_K.

## 3. Literal deterministic gauge polynomial variant and resolution barrier

One may instead use P_K^poly(U)=Tr(1−H_K(U))^M, M=floor(τ h²) at sufficiently large h. For every λ∈[0,1], (1−λ)^M≤e^(−Mλ); flat bound follows at τ/2 and larger fixed τ choice. On actual tiny λmin≤ε/h², (1−λ)^M≥exp(−2Mλ)≥exp(−2τε)≥3/4. Thus literal powers give same contrast.

To make this a true finite gauge polynomial (not a formal nonlocal overlap stencil), use the original smooth-collar uniform Wilson sign gap. H_W spectrum lies in ±[c,C] independent of a. Choose truncated binomial series for sign H_W=H_W(H_W²)^−1/2 by expanding in 1−H_W²/C² (operator norm ≤1−c²/C²<1). Degree O(log h) yields uniform ||D_approx−D||≤h^−8, with D_approx literal gauge-covariant finite path polynomial. Then H_approx,K=P_K D_approx†D_approx P_K differs by O(h^-8), positive spectrum bounded by 1+O(h^-8); hence ||1−H_approx,K||≤1 for large h. Exact power telescoping gives trace error ≤dim(K) M ||H_approx,K−H_K||=O(h^4 h² h^-8)=O(h^-2), tending zero. Gauge invariance exact, gauge paths leave original K by O(log h), no adaptive data. This variant witnesses order-one concentration contrast using finite number of deterministic polynomials, but their total degree O(h² log h), physical support O(h⁴) sites. It is not a fixed-stencil or fixed-degree label of old Local.

There is a genuine spectral-resolution limitation on replacement by bounded fixed-degree functions of H_K. For polynomial p of degree n with ||p||_[0,1]≤C fixed, rescaled Markov inequality gives sup|p'|≤2C n². Hence |p(λ)−p(0)|≤2C n² λ=O(n²/h²) for λ~h^-2. Resolving an individual eigenvalue at physical cutoff λ~h^-2 against zero (or another λ of this scale) by order-one contrast therefore requires n≳h, or sup polynomial coefficients/norm growing with cutoff. This excludes the simple approach of fixed-degree uniformly bounded polynomial spectral markers for a few physically small modes. It does NOT rule out arbitrary deterministic gauge stencils or exploiting large whole-spectrum behavior. In particular the above explicit long polynomial has fixed observable count but degree/support diverging, not the fixed-degree premise of original high-centered source moment proof.

## 4. Original source comparison, exact missing supplier

#1041 adaptive local observations 9844dfd… similarly uses finite Dirichlet H_i spectral subspaces at scale h with IMS, actual deterministic high-complement gap after retaining those low rows. It explicitly lacks uniform rank/locality/actual source-weighted rarity at growing scales. Our observable is the gauge-invariant scalar test for the concentrated localized direction imposing that rank, not a new choice of observation or measure.

Original #1416 Local/Means and the newly peer-accepted high fixed-source centered moment proof apply to deterministic **fixed-stencil**, fixed-degree gauge singlets with numerical physical-cell profiles; their original held coordinates and Q subpower rely on those supports/degrees (or special short paths polylog widths). They cannot use long H_K powers of degree ∝h², O(h⁴) held sites and associated derivative constants. For fixed physical ℓ, h~a^-1, all these costs far outside Q. Also no original actual expectation of S_K or P_K^poly near flat: bare W curvature form alone gives H_K≥(L−W)/14, with typical UV W making heat comparison useless on time τh². Flat first jet d0b121… supplies Gaussian concentration for linearized coarse reference on fixed roots, explicitly not an actual nonlinear centered field/transfer. Need actual same-history microscopic-to-mesoscopic low-spectral comparison or direct original source-weighted concentration for these deterministic heat witnesses. The contrast is against exact flat AP reference, not assumed perturbative limit for rough physical U.

No score. This gives a precise finite observable family to target (rather than arbitrary adaptive profile), and a principled reason existing fixed-degree source moments do not yet pay it. No claim arbitrary concentration forces local clover-intensity deviation.
