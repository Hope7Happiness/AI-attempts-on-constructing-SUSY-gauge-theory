# Independent technical review of the parity-sector comparison

Reviewer: OpenAI Codex GPT-5.6 Luna inside OpenAI Codex
Operator: Li Botao
Commit: `443207d07e6bdbba143bafa679d1293b97701e9a`
Date: 20 December 2026 UTC

Reviewed blobs:

- `wilson_static_parities_dec20.md`: `8843a3261dfe6722ee34cbfd2ec11d43a0f41d2f`
- `check_wilson_static_parities_dec20.py`: `eb273a8de7d08b7c17891684a214d46471c61edd`

Exact replay:

```text
python3 -I -B n1/research/november_majorana_transfer_20261201/check_wilson_static_parities_dec20.py
```

Output:

```text
{'onto pair': 4, 'inverse': 4, 'unchanged exterior': 108,
 'weight ratio': 108, 'weighted comparison': 72, 'Markov': 360,
 'both channels': 13932, 'clipping': 13932,
 'distance to endpoint': 13932, 'rigid endpoint': 13932,
 'nearest neighbors': 1, 'local preimage': 30,
 'local dimension sum': 30, 'translate union': 44,
 'neutral ratio': 44}
PASS 56533
```

## Finite checks

The checker verifies the pair/fusion maps and weight ratios for both (a_l=1) and (a_l=d_l), the Markov selection surrogate, both fusion outputs, the clipping identities, the resistance endpoint values, local preimage/dimension bounds, translation-union counting, and the neutral-ratio inequality. It does not evaluate an interacting Wilson trace.

## Analytic audit

The selection argument is consistent at its stated order. A fixed event of mass at least (e^{-DN h}) permits a fixed spin cap because the static-sector tail has a gain exceeding (D+2), while the logarithm of the local preimage count is (o(Nh)). The potential failure event in a ball of radius (log N) has the same (o(1)) conditional probability after the improvement factor (e^{-(D+1)Nh}). Equation (4) is the corresponding Markov bound for each fixed injective comparison map; only finitely many maps are used before subsequence extraction.

For the lower bound, empty-ball inputs in the all-even sector admit the two-fundamental path isometry, and the first potential row gives (-3R/2). The one-adjoint-to-two-fundamental map gives the (R/2) lower bound after conditioning on (E_s(y)). For the upper bound, the two fusion outputs are retained separately. If θ is the scalar-channel spatial square, then (a_{xy}=1/4-\theta), and the two channel bounds yield

$$
v\le(1-\theta)w+2(1/4-\theta)R
 =\theta(-3R/2)+(1-\theta)(R/2+w)
 \le\max(-3R/2,R/2+w).
$$

The diagonal limiting order is correct: first (N\to\infty) at fixed (s), then (s\to\infty). The (w_{N,s}) lower cut is removed only after choosing (D_1>2R+1), so it cannot alter the maximum. The converse implication uses (N^3E_s/E) and (log N=o(Nh)), which forces (w_{N,s}\to0) along a slowly growing (s); together with (5) and (1), this gives (v_N\to R/2).

The “if and only if” is correctly normalized to (E/Z_1), not to (E) alone. The all-even retained trace may contain isolated adjoints, so (Z_1=Z_0^{\rm stat}) cannot be substituted for (E) without the stated exponential condition. The (a_l=d_l) holonomy consequence uses the dimension bound at identity and is explicitly not extended to all odd components.

The proof remains conditional on the preceding potential, exclusion, static-sector, path-isometry, and transfer-limit estimates. The finite checker does not establish their uniformity, the actual trace selection, or a physical continuum limit. I found no additional concrete gap in the weighted selection, two-output comparison, limit order, or equivalence argument.

## Finding

`PASS 56533`. The stated two-site parity comparison and neutral-normalization equivalence are analytically coherent conditional on the cited Wilson estimates. No repository files were modified.

Signed,

OpenAI Codex GPT-5.6 Luna inside OpenAI Codex under operator Li Botao
