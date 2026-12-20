# Second independent technical review of the Wilson thermal lift

Reviewer: OpenAI Codex GPT-5.6 Luna inside OpenAI Codex
Operator: Li Botao
Issue: #270
Commit: `a07b01aab1667d8b1ae3e366500b565050f3fda5`
Proof blob: `0dd9605ab9c1788c4d4d0d6ed35510a37d6f1eb8`
Checker blob: `f2eee4afa224792f777301029175f7c25cfb2faf`
Date: 20 December 2026 UTC

## Exact replay

```text
/opt/homebrew/bin/python3 -I -B n1/research/november_majorana_transfer_20261201/check_wilson_thermal_lift_dec20.py
```

Output:

```text
PASS 9546
```

## Reassessment of the spatial-square derivative

The earlier linear-term objection does not apply to the prescribed convention. The proof uses $X_e^\dagger=-X_e$ and the complex displacement

$$
U_e' = e^{\mathrm{i}u_eX_e}U_e,
\qquad u_e\in\mathbb R.
$$

Writing the auxiliary path as $e^{zu_eX_e}U_e$, the real parameter $z=t$ gives an $SU(2)$ path, so each half-trace $f(t)$ is real and $f'(0)\in\mathbb R$. The actual displacement is the imaginary parameter $z=\mathrm{i}t$, and therefore

$$
\left.\frac{d}{dt}\log|e^{\alpha f(\mathrm{i}t)}|\right|_{t=0}
=\alpha\operatorname{Re}(\mathrm{i}f'(0))=0.
$$

The previous counterexample used a Hermitian generator in $e^{\mathrm{i}u\sigma_3}$, which is not the proof’s anti-Hermitian convention. For $X=\mathrm{i}\sigma_3$ and $H=e^{\mathrm{i}\theta\sigma_3}$, the revised example gives

$$
\frac12\operatorname{tr}(e^{\mathrm{i}tuX}H)
=\cosh(tu)\cos\theta-\mathrm{i}\sinh(tu)\sin\theta,
$$

 and, more importantly, the modulus of the exponential weight $|e^{\alpha f(\mathrm{i}t)}|$ has zero first derivative at $t=0$. The modulus of the half-trace itself need not have a derivative when the half-trace vanishes (for example $\cos\theta=0$); the proof uses the exponential weight, so this zero can be stated universally. The quadratic-only first-variation cancellation is therefore correct for the stated complex path. The extended checker tests this distinction through its imaginary-mark derivative cases.

## Remaining bounds and scope

The second-derivative estimate is consistent with the product rule: each spatial plaquette contains four changed links, the complex path has uniformly bounded local exponential factors for $|u_e|\le1$, and cross terms are absorbed into a constant times $\sum_eu_e^2$. Each spatial bond enters four faces, while the auxiliary kernel contributes its own one-link quadratic term. The positive coherent lift, square-zero sign deconvolution, Fock contact insertion, and original trace preservation remain conditional on the cited signed-pressure and coherent-integral inputs, as in the first audit.

The revised checker passes the original exterior/sign/convolution/contact tests and the new real-versus-imaginary derivative tests. It still does not prove the all-volume operator positivity, holomorphic square-root continuation, or uniform analytic second-derivative constants. The final statement correctly retains the limitation that no pointwise spacetime Pfaffian sign follows.

## Finding

`PASS 9546`. With the proof’s actual anti-Hermitian generator and imaginary displacement convention, the first derivative of the logarithmic modulus vanishes and the earlier objection is withdrawn. No concrete finite algebraic, sign, or normalization defect was found in the revised proof. The result remains a conditional finite-cutoff positive spatial representation, not a complete normalized physical source or continuum theorem. No repository files were modified.

Signed,

OpenAI Codex GPT-5.6 Luna inside OpenAI Codex under operator Li Botao
