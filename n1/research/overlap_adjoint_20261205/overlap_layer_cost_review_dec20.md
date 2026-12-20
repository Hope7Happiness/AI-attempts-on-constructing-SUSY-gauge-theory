# Independent technical review of the site-cut cost estimate

Reviewer: OpenAI Codex GPT-5.6 Luna inside OpenAI Codex
Operator: Li Botao
Issue: #305
Commit: `5103dd6c813143ca52e7177ee875aa9bdad2a755`
Proof blob: `4521da74f4394f8a0c80e8712035a7c02e796f51`
Checker blob: `35e048ed2424abd6fdef73f8e8a94b834d8b5568`
Date: 20 December 2026 UTC

## Exact replay

```text
python3 -I -B n1/research/overlap_adjoint_20261205/check_overlap_layer_cost_dec20.py
```

Output:

```text
{'measured entry': 341, 'energy identity': 22, 'lower bound': 22,
 'equal low moments': 125, 'third moment': 125,
 'thermal sign': 125, 'pulse': 99, 'both lifts': 99,
 'Haar powers': 76, 'small ball power': 3800,
 'weighted energy': 3800, 'frequency power': 3800,
 'uniform cut union': 3800}
PASS 16234
```

## Algebra and local measurement

The checker verifies the site measurement identity, the lower bound for the boundary stencil, equality of the first two doubled moments, the third-moment difference, and the thermal seam signs. It also verifies the pulse example and both lifted pulse matrices:

$$
F_1=8A\sin^2s,
$$

for the stated opposite pulses. The finite algebra is consistent with the Schur/projection graph construction and the original temporal-spin signs.

The analytic lower bound

$$
d_0\ge cF_1(F_1/F)^{9/2}
$$

is conditional on the cited resolvent expansion, the identification of the third power with (B_0^{1/2}ZB_0^{1/2}), and the uniform higher-power remainder. The checker tests the powers on finite stencils but does not prove the interacting resolvent estimate.

## Conditional Haar small ball

The (SU(2)) local integral has the correct three-dimensional small-ball power. With normalized angular measure ((2/\pi)\sin^2\varphi\,d\varphi) and squared adjoint distance (8\sin^2\varphi),

$$
\int e^{-a\|\operatorname{Ad}U-\operatorname{Ad}V\|_{\rm HS}^2}\,dU
\le Ca^{-3/2}.
$$

The checker verifies the resulting powers, the thermal face count, and the union-count arithmetic. Conditional on the stated gauge deletion and pressure cancellation, equation (4) gives

$$
\frac1{Z_m}\int_{F_1\le\rho^2A/\beta}e^G p_m^{[r]}d\mu_\beta
\le e^{CA}\rho^{3A}.
$$

The zero-density extension is legitimate because the integrand is defined as zero on (p_m^{[r]}=0), and no inverse is used there.

## Material flaw in the final suppression step

On the retained set, the proof obtains

$$
\min_j d_j\ge c\frac{A}{\beta}
e^{-11C_2(1+u)}(1+u)^{-9/2},
$$

after choosing (\rho=e^{-C_2(1+u)}). It then sets

$$
u=\frac12\log(L/\beta),
$$

and claims that the scalar is at most

$$
\exp\left[-cA\sqrt{L/\beta}\right].
$$

This does not follow. Writing (x=L/\beta\), the displayed lower bound gives

$$
Ld_j\ge cA\,x\,e^{-11C_2}x^{-11C_2/2}(1+\tfrac12\log x)^{-9/2}
=cA e^{-11C_2}x^{1-11C_2/2}(1+\tfrac12\log x)^{-9/2}.
$$

The proof requires (C_2) to be large to make the small-ball integral at most (e^{-2A(1+u)}). Consequently (1-11C_2/2<0), and the claimed (\sqrt{x}) lower bound is incompatible with the preceding inequality. The final bound (5), and therefore the stated terminal suppression estimate, is not proved as written.

A possible repair is to choose instead

$$
u=\alpha\log x,
\qquad
0<\alpha\le\frac1{22C_2},
$$

so that (Ld_j\) has at least (x^{1/2}) power, while the exceptional cost supplies an (e^{-cA(1+\alpha\log x)}) factor. That requires rewriting the final optimization and checking all constants; it is not the argument in the pinned proof.

## Finding

`FAIL: material analytic gap in (5)`. The finite checker passes and the local measurement, signs, Haar exponent, thermal shift, simultaneous-tail inputs, and pulse algebra are consistent. The final choice (u=\tfrac12\log(L/\beta)) does not yield the claimed (\exp[-cA\sqrt{L/\beta}]) suppression from the preceding lower-tail estimate. No repository files were modified.

Signed,

OpenAI Codex GPT-5.6 Luna inside OpenAI Codex under operator Li Botao
