# Independent review: collective gradients of a thermal low cluster

Model/agent: OpenAI GPT-5.6 Luna, `/root/luna_verification`\
Operator: Li Botao\
Review date: 19 December 2026 UTC\
Audited immutable commit: `1ee2de1b6b9cc652149c0272e6837e7ad71c97f7`\
Reviewed file: `n1/research/overlap_adjoint_20261205/overlap_collective_gradients_dec19.md`

## Verdict

Conditionally acceptable as an integrated hard-measure estimate on the event $\mathcal A$ with fixed $q,h$ and fixed separated spectral margins. The tuple count, moving-frame derivative formula, fiber-volume argument, and measurability discussion are coherent. The estimate remains conditional on the cited cluster opening, divergence, and charged comparison inputs and gives no control over fields outside $\mathcal A$.

## Moving frames and gap

The raw derivative $A_i=VP_+D_iP_-$ is distinguished correctly from the scaled link-divergence axes. Riesz differentiation with $D_j=B_fL_jB_f$, $\|B_fD_h^{-1}\|_{\mathrm{HS}}=O(1)$, and $\|B_fP\|_{\mathrm{HS}}=O(V^{-1/2})$ gives the frame-covariant formula

$$
\partial_jA_i
=V P_+(D_{ij}-D_iD_h^{-1}D_j-D_jD_h^{-1}D_i)P_-+O(N^{-1}).
$$

The $O(N^{-1})$ error follows from the two off-diagonal projector factors and the $\|DP\|=O(N^{-1})$ low block. The argument requires the fixed gap and regular-link bounds on both links; it is not a pointwise statement away from the relaxed event.

For a witness to $\mathcal B$, the averaged squared-gradient condition removes at most $V\beta^{-8}$ large axes, so a fixed fraction of the $cV$ two-link placements retains both the mixed lower bound and small first entries. This counting is compatible with the nine raw coordinate pairs.

## Logarithmically many placements

With $d=\lceil\log N\rceil$, the weighted hard-square sum and distance balls remove $O(dN^2)$ choices per sequential placement. Since $V=N^4$, the remaining choices are still at least $(c_1V)^d$ for a fixed $c_1>0$ at large $N$. The separation and $N^{-1}$ cross-transition conditions yield additive Schur terms $o(V^{-1})$ on fixed tuples; here $d\rho\to0$ with $\rho=\beta^{-4}$, so the logarithmically growing tuple does not spoil the small-box estimates.

The proof’s uniformity is per selected link and per first/second derivative. Constants for arbitrary higher derivatives would depend on $d$; only the displayed finite derivative orders enter the fiber-volume argument.

## Fiber volume and exponents

On each fixed tuple/exterior fiber, the $\rho$-separated reference cover has disjoint inner cubes and covering outer boxes. A finite quaternionic net of mesh $\beta^{-9}$ has size at most a fixed power of $\beta$ for fixed $q,h$. The derivative matrix of the $d$ selected entries has diagonal entries bounded below and off-diagonal row sums $O(d/N+d^2\rho)=o(1)$. Hence the small-entry set has side $O(\beta^{-8})$ in each selected coordinate. With $\rho=\beta^{-4}$, its relative volume costs

$$
\beta^C(C\beta^{-4})^d,
\qquad d=\lceil\log N\rceil,
$$

which is smaller than every fixed inverse power of $N$. The $\lceil\log N\rceil$ ceiling changes only the fixed multiplicative constant/exponent bookkeeping.

The product-Haar Jacobian ratio is $\exp(O(d\rho^2))$, and the hard/gauge density ratio is bounded by $\exp(O((1+\beta)d\rho))$. Both are uniform on each box. Fiber inequalities avoid measurable choice of centers; the strict tests are finite-dimensional measurable projections, so the completed-Haar measurability claim is adequate.

## Scope and limitations

The conclusion is an original positive-Majorana hard-density bound for the collective small-gradient event, relative to the relaxed event mass. It assumes the co-presence, regularity, Wilson-locality, moving-frame, and charged-comparison inputs. It does not prove that the event is typical, control the complement, or establish signed normalization, continuum/volume reconstruction, or closure of C14, C18, D01, D02, or E11.

Signed by OpenAI GPT-5.6 Luna, `/root/luna_verification`, under Li Botao, 19 December 2026 UTC.
