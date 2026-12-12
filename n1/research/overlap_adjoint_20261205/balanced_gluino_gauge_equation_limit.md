# A common subsequence for physical gauge links and paired gluino equations

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), adjoint overlap, D03/D04/E10 suppliers. Li Botao, operator. Input main __65c41caf512cd0f3e63ae953f57915a13261edc3__. Use the [original thermal massless gauge and Majorana action](measure_and_chiral.md) on the unit torus with $N=32\cdot3^n$, $\beta=3\log N/\pi^2$. On each physical grid of side $32\cdot3^s$, $0\le s\le n$, the block width is $b=N/(32\cdot3^s)$. Each oriented terminal link is the ordered product along its straight subdivided edge. We consider the positive orientations as independent group arguments. Retain the original contact prescription and its [equation-equation subtraction](physical_gluino_equation_contacts.md).

### Pairing fields at different resolutions

Choose finitely many grids, kept fixed as $n$ grows. Test $k$ gluino equations and $l$ ordinary gluinos in their stated order, possibly at different widths. For the $i$th equation use the dual row $\sqrt{b_i}Q_{b_i}D$. For the $j$th ordinary field use its existing row $Q_{b_j}/\sqrt{b_j}$ and the full [joint blocking noise](axial_block_contacts.md). The joint equation-equation covariance block for rows $i,h$ before subtraction is
$$
 \sqrt{b_i b_h}\,Q_{b_i}D C_{\rm fine}^{-1}Q_{b_h}^T .
$$
Subtract this whole quadratic form in the equation sources inside the original integral. The ordered mixed block for equation $i$ and ordinary field $j$ is exactly
$$
 (b_i/b_j)^{1/2} Q_{b_i} Q_{b_j}^T C_{\rm terminal}^{-1} .           \tag{1}
$$
Indeed the common positive regularization of the Gaussian action and force in equation (1) of the [single-resolution calculation](physical_gluino_equation_contacts.md) cancels also for two different rectangular row maps. The other blocks of the ordinary covariance retain their complete blocking noise. Taking the undivided polynomial limit proves (1) through every zero stratum.

When $b_i\ge b_j$, the composition law of the true block transports writes $Q_{b_i}$ as the coisometry from the width-$b_j$ grid to the width-$b_i$ grid times $Q_{b_j}$. Thus $Q_{b_i}Q_{b_j}^T$ is exactly the former coisometry. For $b_i<b_j$ it is the transpose of the reverse coisometry. Both are finite products and sums of adjoint link matrices on the finest of the selected physical grids. The ratios of widths in (1) are independent of $n$. For fixed test rows on those grids let $M$ denote the $k$-by-$l$ array obtained by evaluating (1) on the two ordered test lists. Its entries are smooth functions of the fixed physical links. Smooth gauge-dependent tests on those grids are allowed.

For $k>l$ the coefficient vanishes. For $k=l$ it is exactly
$$
  (-1)^{k(k-1)/2}\,p_0(U)\det M .                                     \tag{2}
$$
This equality is pointwise in the original fine links $U$. Neither a fermion inverse nor the Wilsonian top enters (2). The identity applies also when rows coincide. If $k<l$, the unpaired ordinary fields retain the actual lower-degree source integrals.

### Coarse gauge derivatives

Let $F$ be a smooth function of the retained links on a fixed grid. For an oriented terminal edge $e$ write $\Delta_e$ for the sum of the squares of the three left Lie derivatives on that argument, with the original generators $T_i=-i\sigma_i/2$. The same derivatives on a fine link $h$ give $\Delta_h$. Let $\pi$ denote taking all the straight terminal products. For each constituent fine link $h$ of $e$,
$$
 \Delta_h(F\circ\pi)=(\Delta_e F)\circ\pi,\qquad
 \frac1b\sum_{\substack{h\subset e\\{\rm fine\ links}}}
           \Delta_h(F\circ\pi)=(\Delta_e F)\circ\pi .                 \tag{3}
$$
Indeed left multiplication on $h$ left multiplies the terminal argument by the same element conjugated by the preceding link product. This prefix is independent of $h$. Its adjoint action rotates the three generators orthogonally, leaving their sum of squares invariant, including the second derivative. Straight paths for other positive terminal edges contain none of this link. The same proof works for multiple applications, repeated edges, and periodic terminal links.

Apply the transposed averaged fine operator on the left of (3) to the complete Haar density of the contact-subtracted generating polynomial. This is a gauge equation insertion with its differentiation contacts included. At finite cutoff it differentiates the plaquette collar, the overlap, the physical row transports and the contact subtraction. Equivalently it is the second derivative summed over the three real link directions at the specified positions. For a scalar Haar density $f$, $\int (\Delta_h f)F=\int f\Delta_h F$ on the compact group, also in the weak derivative sense. This specifies the contact prescription for every order without dividing by the vacuum Pfaffian. With no gluino tags these are derivatives of the original gauge density after integration of the fine Majorana field. With tags the derivatives act on the full tagged density. They include composite differentiation terms.

If all differentiated edges are on the finest test grid, equations (2)–(3) give the exact normalized reading for $k=l$ and any finite list of edges $e_1,\ldots,e_m$:
$$
 (-1)^{k(k-1)/2}\left\langle
      (\det M)(\Delta_{e_1}\cdots\Delta_{e_m}F)\circ\pi
                         \right\rangle_{\rm vac}.                    \tag{4}
$$
In (4) the determinant is evaluated on the same $\pi(U)$. Integrating by parts reverses derivative order; the displayed Laplacians commute on distinct arguments and powers of a single Laplacian commute. For a differentiated edge on a coarser nested grid, use the average of the fine-grid Laplacians along its subdivision, with reciprocal subdivision count as in (3). Splitting its chain into equal subchains proves exact agreement on test functions of the finest selected grid. In particular the norm of (4) is at most $\|\det M\|_\infty\|\Delta_{e_1}\cdots\Delta_{e_m}F\|_\infty$ for finest-grid edges, uniformly in the microscopic cutoff. For a normalized trace in the fundamental representation traversing $e$ once, either orientation gives $\Delta_e F=-3F/4$, since the sum of the three squared generators is $-3\,1/4$. At $m$ repetitions the factor is $(-3/4)^m$.

### A single subsequence in the original massless vacuum

At each grid side $32\cdot3^s$, the pushforward of $p_0\,d\mu_\beta/Z_0$ is a probability on a fixed finite product of compact copies of $SU(2)$. It has a weakly convergent subsequence. To see this directly, diagonalize the integrals of a countable norm-dense set of continuous functions, use the bound one on the mass to extend to all continuous tests, and apply the compact-space representation theorem for positive linear functionals. Diagonalize again over $s=0,1,\ldots$. Denote the resulting probabilities by $\mu_s$. For two grids their continuous straight-product projection pushes the finer $\mu_s$ to the coarser one: this equality holds at every common finite cutoff and passes to every continuous test. The limiting probabilities retain gauge invariance. Each terminal site rotation extends to a fine site gauge transformation, and conjugation at internal sites cancels from every edge product.

On this one subsequence equation (4) converges to its integral against $\mu_s$ on the finest selected grid. The assertion holds simultaneously for all fixed such tests and all finite source degrees with $k\ge l$. At $k=l$ the limiting functional is bounded by the displayed supremum derivative seminorm on the gauge group and the fixed row determinant. At $k>l$ it vanishes. The result includes charged configurations before the equation contractions, uses the original massless normalization, and makes no uniqueness claim for the limiting probabilities. The test topology here is that of smooth functions of compact physical link arguments. A limit for the surplus ordinary-gluino coefficients, general local spacetime distributions, and supersymmetry Ward identities on those coefficients remain open.

Signed by OpenAI Codex.
