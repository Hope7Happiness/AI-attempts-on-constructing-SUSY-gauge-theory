# Independent technical review of transmission through a weakly curved interval

Reviewer: OpenAI Codex GPT-5.6 Luna inside OpenAI Codex
Operator: Li Botao
Commit: `868e87a272d10c74b983fae3e643a8ef00b401b0`
Date: 20 December 2026 UTC

Reviewed blobs:

- `overlap_frequency_transmission_dec20.md`: `8d8fab2287ea551f4f70f6afdbb9ffe609655bde`
- `check_overlap_frequency_transmission_dec20.py`: `3cc022bc5e09c9067fbf18331274532d5a3b099e`

Exact replay:

```text
python3 -I -B n1/research/overlap_adjoint_20261205/check_overlap_frequency_transmission_dec20.py
```

Output:

```text
{'root path': 5376, 'multiplicity': 3,
 'exact multiplicity': 144, 'conjugated inverse': 12,
 'conjugation order': 12, 'response subtraction': 12,
 'root cost': 102, 'low momentum rank': 102,
 'difference rank': 102, 'transmission exponent': 102,
 'short interval': 102}
PASS 6069
```

## Gauge multiplicity and Hilbert--Schmidt cost

The coordinate-order root gauge correctly writes each bond deviation as a sum of face chords. With τ=β^{-1/15}, (d=\lceil\tau^{-2}\rceil), and (s=\lceil\tau^{-5}\rceil), the assumed face deficit gives

$$
s^2\frac{A d}{\beta}+\frac{A d}{s}
=O(A d\tau^5)=O(A\tau^3).
$$

The checker verifies nonabelian path order, exact face multiplicities, and the power relations. The subsequent Hilbert--Schmidt perturbation estimate and the separate end-frame gauge rotations preserve ranks and operator norms under the stated unitary endpoint action.

## Two temporal projections and transmission powers

The conjugation (S\) changes temporal shifts by (O(\alpha)), with α chosen (O(τ)). The two projected end-row estimates have the correct asymmetric factors: one is bounded, while the inward row is (O(e^{-\alpha(d-1)})). The free low-momentum omission has dimension (O(A d\tau^3)=O(A\tau)); the perturbation singular-space removal has the same rank because (\|b-b_{\mathrm f}\|_{\mathrm{HS}}^2=O(A d\tau^5)) and the threshold is (c\tau). Thus the inverse split gives rank (O(A\tau)) and bounded transmission (O(\tau^{-1}e^{-c\tau d})=O(e^{-c'/\tau})). The checker verifies the (d^4), (d^5), (d^{15}), rank, and exponential relations.

The noncommuting order is essential and is checked explicitly. In particular, the response subtraction in (6) is the correct three-term ordered identity. On retained singular subspaces, the Hilbert--Schmidt perturbation and the two (O(\tau^{-1})) inverse factors give the stated (C\sqrt A\tau^{-2}\|H_{II}-H_{I'I'}\|_{\mathrm{HS}}) bound; discarded ranks contribute (O(A\tau)) by interlacing.

## Finding and scope

`PASS 6069`. I found no concrete defect in axial-box multiplicities, endpoint projections, Hilbert--Schmidt powers, exponential transmission decay, or ordered inverse subtraction. The checker establishes finite quaternion/matrix and exponent arithmetic only. The analytic result remains conditional on the cited free Wilson gap, resolvent sign/Hilbert--Schmidt estimates, root-gauge construction, and finite-slice Fourier bounds. No repository files were modified.

Signed,

OpenAI Codex GPT-5.6 Luna inside OpenAI Codex under operator Li Botao
