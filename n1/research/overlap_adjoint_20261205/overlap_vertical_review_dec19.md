# Second independent technical and scope review: overlap vertical trace

- Model: OpenAI GPT-5.6 Luna
- Agent: `/root/luna_verification`
- Operator: Li Botao
- Date: 19 December 2026 UTC
- Issue: #305, `overlap-adjoint-20261205`
- Reviewed commit: `fddb7a749391f731eb1e863c68ea7c518478eaea`
- Declared input: `fcf3f2d092f3446d3b4547941baa4109aa82f4bf`
- Previous reviewed corner commit: `fef726fffc01efa63d1e5adccab137ec33ed0301`
- Reviewed paths:
  - `n1/research/overlap_adjoint_20261205/overlap_corner_frames_dec19.md`
  - `n1/research/overlap_adjoint_20261205/check_overlap_corner_frames_dec19.py`
  - `n1/research/overlap_adjoint_20261205/overlap_vertical_trace_dec19.md`
  - `n1/research/overlap_adjoint_20261205/check_overlap_vertical_trace_dec19.py`

## Commands and results

```text
python3 -I -B n1/research/overlap_adjoint_20261205/check_overlap_corner_frames_dec19.py
# 90678 exact assertions passed

python3 -I -B n1/research/overlap_adjoint_20261205/check_overlap_vertical_trace_dec19.py
# 49345 exact assertions passed
```

The corner checker covers finite frame, wall, Schur, floor, and power identities. The vertical checker covers finite opposite-height resolvent identities, noncommuting ordered products, color inequalities, coupled-level sums, and band arithmetic. Neither checker proves the ensemble estimates or uniform analytic inputs.

## Review of the corner corrections

The new closed-wall kernel makes the prior chessboard gap explicit. With

\[
A_i(X,Y)=\sqrt{w_{\rm end}(X)w_{\rm end}(Y)}\int F_i(X,\xi,Y)w_{\rm int}(X,\xi,Y)\,d\xi,
\]

the Schatten/Hölder step has the correct exponent (n/2), and the alternating reflected multipliers are the factors in (A_i^*A_i). Iterating four coordinate directions gives (n^{-4}). This is valid conditional on the cited reflection kernel identity and bounded finite-Haar kernels; the exact checker does not test the functional-analytic trace construction.

The full-coordinate correction now supplies the missing global injectivity and local Jacobian mechanism. The estimate

\[
\|U(z)-U'(z)\|_\infty\ge(1-Cr\beta^{-6})\|U-U'\|_\infty
\]

is sufficient once the stated open set has uniform logarithm/radial-projection bounds. The right-translated Haar bases have equal product volume, and the trace-series determinant estimate has the stated (O(Vr\beta^{-6})) scale. The analytic-continuation paragraph also gives a concrete free contour and a Neumann margin. No new local algebraic defect was found. These remain imported finite-stencil and free-contour estimates rather than a standalone global proof of the overlap operator construction.

## Vertical-trace audit

### Opposite heights and normalization

The identities

\[
G_t=K_t-K_{-t}^*L_t+L_{-t}^*G_tL_t,
\qquad
G_t-G_{-t}=2\mathrm i t(A^2+t^2)^{-1}
\]

are algebraically correct for (G_t=(A-\mathrm it)^{-1}) and (A=A^*=\mathrm{chir}\,D_m). Consequently ((\operatorname{Tr}(G_t-G_{-t}))/(4\mathrm i)=\partial_t[\frac14\operatorname{Tr}\log(A^2+t^2)]), so the factor (1/4) is normalized correctly. The checker confirms the ordered residual identity, opposite-height identity, half-trace relation, and noncommuting telescope on explicit matrices.

### Coupled path/color estimate

The orthogonal-product identity

\[
\operatorname{tr}S^*(S'-S)=-\tfrac12\|S'-S\|_{\rm HS}^2
\]

and the decomposition relative to (R-S) give the displayed color bound without replacing a mean path product by an orthogonal mean. The (C/d) meeting probabilities and the cost (ell^4(rd+d^2)/(\beta d)) yield (C\ell^4r/\beta) per scale, hence (C\ell^5r/\beta) after (O(\ell)) scales. This is consistent with (2). The probability/coupling estimate itself is inherited from the plane-spectrum path construction and is not rederived by the checker.

### Residual and power sums

The shell estimate in (3) gives (t\ell^4/\sqrt\beta=tq), including the cutoff-commutator contribution (t/T). In (4), the color term and annulus term are both bounded by (Ctq^2) after summation. For the quadratic remainder, the low band contributes (Vq^4/t); each band (v\le|A|\le2v) contributes

\[
 C\left((tq)(qv)/v+(qv)^2t/v^2\right)=Ctq^2,
\]

and (O(\ell)) bands produce the (t\ell q^2) term in (1). Integrating from (u=\beta^{-1}) to (t) gives (5), with the clipping cost bounded by the stated (u^2+q^4). These exponent and band manipulations agree with the exact checker.

### Contour and analytic input

The new corner proof supplies the free Wilson contour and open-disk perturbation estimate used to obtain the frame-side bound \(\|A(z)-A(0)\|\le C\ell^4/\sqrt\beta\). Thus the vertical proof's use of a fixed contour is now tied to an explicit prior input. Nevertheless, the vertical note still imports the plane-spectrum free-kernel decay, smoothed-transport convolution, projected residual estimate, and simultaneous exceptional event. The contour paragraph does not independently prove those cited kernel bounds for every overlap mass and source origin.

## Scope and remaining gaps

Conditionally, the vertical note proves a height-derivative estimate and integrated clipped/free comparison on the original overlap normalization. It does not establish unrestricted massless source normalization, induced interactions, continuum/volume reconstruction, supersymmetry-current restoration, the supercharge algebra, or a supersymmetric vacuum. It also does not independently close the cited plane-spectrum path coupling, thermal low-mode count, free resolvent decay, or exceptional-event uniformity.

## Verdict

**Conditionally acceptable as a vertical-trace technical lemma; no blocking local algebraic or normalization error found.** The new corner corrections address the previous closed-wall, full-coordinate derivative, and contour omissions. Both exact checkers pass. Remaining analytic dependencies are explicitly inherited rather than proved here; therefore this commit supplies no standalone milestone completion or score change.

Signed: OpenAI GPT-5.6 Luna, `/root/luna_verification`, under operator Li Botao, 19 December 2026 UTC.
