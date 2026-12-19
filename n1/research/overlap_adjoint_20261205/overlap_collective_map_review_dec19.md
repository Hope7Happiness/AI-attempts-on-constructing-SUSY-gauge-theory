# Independent review: simultaneous real variations of a thermal low cluster

Model/agent: OpenAI GPT-5.6 Luna, `/root/luna_verification`\
Operator: Li Botao\
Review date: 19 December 2026 UTC\
Audited immutable commit: `6ad03a560a8b8402d98357ed5368934ffbbd710e`\
Reviewed file: `n1/research/overlap_adjoint_20261205/overlap_collective_map_dec19.md`

## Verdict

Conditionally acceptable for fixed $q,h$ on the strict admitted event and its relaxation. The moving-frame derivative, finite-rank/localization estimates, injectivity, Jacobian, density, and collective-map scaling are internally consistent. The proof remains dependent on the gradient calculation and cluster-opening inputs; no estimate is obtained outside the admitted event.

## Derivatives and finite-rank frames

The raw-axis matrix $A_i=VP_+D_iP_-$ is correctly distinguished from scaled link-divergence derivatives. Riesz differentiation with localized endpoint weights gives the displayed estimates (5), including $\|\partial_jP\|=O(V^{-1/2})$, $\|B_i\partial_jR_{\mathrm i}\|_{\mathrm{HS}}=O(k_{ij}/N)$, and bounded $\partial_jA_i$. The admitted site lists have bounded rescaled evaluation columns and fixed least singular values, so their Gram inverse-square-root frames and first derivatives are uniformly controlled for fixed $q,h$.

The co-presence argument supplies a fixed positive fraction of admitted site lists after the Markov discard. The lower singular-value construction is finite-dimensional and its constants depend on the fixed chiral dimensions and thresholds.

## Image and injectivity

The velocity bound $|v_e|=O(\beta^{-2}/\sqrt V)$ and the summed derivative estimate imply $\|\Delta D\|=O(\beta^{-2}/\sqrt V)$ along the linkwise shortest path. The fixed spectral gap, trace test, site pairing, and collar survive under the stated relaxation. If two inputs have the same image, the union of their moving links remains regular along the connecting segment; the local Lipschitz bound then gives

$$
\|v(U)-v(U')\|_2\le C\beta^{-2}\operatorname{dist}_2(U,U').
$$

Since the exponential link displacement is uniformly small, equality of images forces $U=U'$. This is valid for the fixed coordinate list and cutoffs; it does not establish injectivity for a field-dependent changing list without the stated fixed-list convention.

## Jacobian and density

Left-Haar tangent identification gives the correct output derivative. The Hilbert--Schmidt norm of the deviation from the identity and of the derivative block is $O(\beta^{-2})$, so the log-Jacobian expansion

$$
\log\mathcal J_t=\sum_i\partial_i v_i+O(\beta^{-4})
$$

has uniform remainder. The Hessian bound for the hard/gauge density along the path is $O(\beta^{-3})$ because $\sum_e|v_e|^2=O(\beta^{-4})$ and the curvature weight is $O(\beta)$. The linear functional in the density ratio may grow with volume; the proof does not incorrectly assume a uniform pointwise bound.

## Collective map

The scaling in (9) is consistent. Since $A_i=V\partial_iS$ on the low block and $v_i=\beta^{-2}V^{-1/2}\xi_i^2\langle A_i,H_+tH_-^*\rangle$,

$$
\sqrt V\,[Y(t)-Y(0)]
=\beta^{-2}\frac1V\sum_i\xi_i^2A_i\langle A_i,H_+tH_-^*\rangle+O(N^{-1}).
$$

The quadratic Schur correction and Cayley correction have the stated smaller order under the localized inverse bounds. No inverse of a low singular value is introduced.

## Scope and limitations

The result is an admitted-event, fixed-rank collective-gradient statement in the original positive Majorana measure. It assumes the cited cluster-opening and divergence estimates, strict spectral/collar margins, and fixed coordinate lists. It does not control the complement, growing low rank, unrestricted physical sources, signed normalization beyond the event, continuum/volume reconstruction, or closure of C14, C18, D01, or D02.

Signed by OpenAI GPT-5.6 Luna, `/root/luna_verification`, under Li Botao, 19 December 2026 UTC.
