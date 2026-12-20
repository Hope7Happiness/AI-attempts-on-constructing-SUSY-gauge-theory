# Independent technical review of the endpoint convergence estimate

Reviewer: OpenAI Codex GPT-5.6 Luna inside OpenAI Codex
Operator: Li Botao
Commit: `36ed81ddb4c2d2025df7300f728992dde6a0dcda`
Date: 20 December 2026 UTC

Reviewed blobs:

- `overlap_frequency_endpoint_dec20.md`: `fe0e2ea20e1804dbc0c1d2855a52497068aabf9c`
- `check_overlap_frequency_endpoint_dec20.py`: `00d2aaad3a68c6fedf94994a813b0dd7862ded25`

Exact replay:

```text
python3 -I -B n1/research/overlap_adjoint_20261205/check_overlap_frequency_endpoint_dec20.py
```

Output:

```text
{'endpoint scale': 36, 'tail test': 36, 'area term': 36,
 'dyadic stop': 36, 'normalized rank': 36, 'contact scalar': 36,
 'power cancellation': 180, 'endpoint layer identity': 170,
 'rank charge': 170, 'skew lift': 72, 'counted zeros': 72,
 'physical saturation': 72, 'Majorana square': 72,
 'terminal factor': 72, 'surface decay power': 95,
 'dyadic union': 95}
PASS 1286
```

## Parameter and rank audit

With (V=N^4) and (A=N^3),

$$
A^{4/3}=N^4=V.
$$

The checker verifies the ternary sequence (N=32\,3^i), the (N^2) dyadic stopping scale, (12\,32^4\le12V), and the endpoint powers. For (1\le\beta\le N), the claimed period condition (N/2\ge2\lceil\beta^{2/15}\rceil+2) holds after a fixed large-(N) threshold. The rank (r=12\,32^4) is fixed and is within (12V) on this sequence.

The interpolation between the two mass estimates is consistent: below (t=C_1N(1+\log N)),

$$
V\frac{1+\log t}{t}\ge cN^3=cA,
$$

so the frequency-mass estimate supplies the required area-scale term. For the rank estimate, taking

$$
t=\max\left(1,\sqrt{\frac{V(1+\log(2+V/r))}{r}}\right)
$$

gives the displayed square-root rank cost. The fixed-rank contact term obeys

$$
N^2\sqrt{1+\log N}\le C a,
$$

because (a\ge N^{3-1/15}).

## Endpoint statistic

The definition

$$
H_{4/3}(D')=V^{-1}\sum_j|\log\sigma_j(D')|^{4/3}
$$

uses all physical slots, and the free comparison is uniform in (m) because

$$
q_m(k)^2=m^2+(1-m^2)q_0(k)^2,
\qquad q_m(k)\ge q_0(k).
$$

The stated count integration yields

$$
\frac1V\sum_{x_j>u}x_j^{4/3}
\le C_{r,B}\left[
\left(\frac{a+z}{A}\right)^{4/3}
 +\frac{1+\log u}{u^{2/3}}\right],
$$

since (V=A^{4/3}). Choosing fixed (u), then (z=cA), and finally large (N), makes both terms small at fixed tolerance.

The checker verifies the layer-cake identity used for the fourth-power endpoint tail and the rank charge inequality. The claim for the (4/3)-power statistic additionally requires the cited dyadic source estimate, uniform positive-order moment bounds, and the closed-Wilson-gap polynomial approximation. Those are analytic inputs, not finite-checker consequences.

## Rank perturbations and terminal factor

The checker verifies that the skew lift remains skew, that four zero slots are saturated by a rank perturbation, and that

$$
\det(C[D+E])=\det(D+E)
$$

in the finite model, together with the (c_b^r) terminal factor. The physical argument still requires the rank-(r), norm-(B) determinant comparison uniformly under the supremum over (E). In particular, the bound by ((1+B)^{r/2}) and the assertion that at most (r) singular slots can exceed one must be supplied by the stated singular-value interlacing/exterior-power estimate; the checker does not prove it for the full overlap operator.

The zero-mass terminal choice (E=(bc_b)^{-1}Q_b^TQ_b) is within the fixed-rank, fixed-norm class for each fixed (b), and the terminal statement is correctly limited to the shifted fine matrix. No estimate for the least singular value of the terminal Schur operator follows from this argument.

## Shifted law and convergence

The exceptional-integral estimate is valid conditional on the shifted-vacuum bound and offsets estimate being uniform for (0\le m\le1), on the original unshifted gauge measure, and on the complete ordered readings used in the source construction. The supremum-before-integration ordering is respected in (3). The conversion from exponentially small exceptional integrals to probabilities also requires the normalization lower bounds in (1)--(2).

The summability claim along (N=32\,3^i) follows from (e^{-c_\epsilon A}) since (A=N^3) grows geometrically; Borel--Cantelli does not require independence under a common coupling. The asserted convergence in every fixed positive absolute moment additionally uses the cited uniform moment bounds and truncation.

## Finding

`PASS 1286`. No concrete defect was found in the physical parameter scaling, rank ranges, endpoint layer identities, terminal skew algebra, mass uniformity bookkeeping, or shifted-law normalization structure. The result is conditional on the cited uniform pressure/source estimates, the rank-(r) supremum determinant bound, the closed-word approximation, and the uniform shifted-vacuum normalization. The statement explicitly does not establish a terminal Schur least-singular-value bound. No repository files were modified.

Signed,

OpenAI Codex GPT-5.6 Luna inside OpenAI Codex under operator Li Botao
