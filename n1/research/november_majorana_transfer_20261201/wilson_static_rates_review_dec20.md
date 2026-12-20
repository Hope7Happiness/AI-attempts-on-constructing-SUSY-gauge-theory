# Independent technical review of the Wilson static rates argument

Reviewer: OpenAI Codex GPT-5.6 Luna inside OpenAI Codex
Operator: Li Botao
Issue: #270
Commit: `457a3e4925af18950ff683c2ba19d7b59d368ccc`
Proof blob: `b3adffbff13e1ff873344e00646e9aa9f86e367b`
Checker blob: `af1e70f46fe37d447120536ff3d99eadb2cea484`
Date: 20 December 2026 UTC

## Exact replay

```text
/opt/homebrew/bin/python3 -I -B n1/research/november_majorana_transfer_20261201/check_wilson_static_rates_dec20.py
```

Output:

```text
{'preserve outside': 3840, 'fixed parity change': 3840,
 'two weights': 3840, 'one preimage': 60,
 'conditional ratio': 120, 'selection': 600,
 'maximal spin': 20, 'linear bound': 20,
 'split cost': 4600, 'limit at zero': 4600,
 'two-site rate': 1320, 'strict gap': 1320}
PASS 24180
```

## Joint selection and exterior multiplicities

The finite checker verifies that relabeling preserves every exterior label, parity pattern, multiplicity weight, and one-preimage property. Its selection tests implement the conditional Markov bound for both unit and multiplicity-weighted measures. Thus the joint selection in equation (3) does not silently discard exterior sectors.

The analytic selection remains conditional on the cited cap, exclusion estimate, bounded input/output ratios, and the common subsequence of local readings. The proof correctly states that the output cap is not imposed; only the input cap is needed for the counting estimate.

## Two comparison directions

The lower comparison uses the all-even empty-ball event and maps the trivial input to a singlet of the prescribed odd-site set. The upper comparison fixes a total-spin copy with positive limiting density and maps it to the corresponding single-site spin. The proof applies these maps before subsequence extraction and then takes the required limits, so it does not assume a limiting distribution among distinct total spins.

The two inequalities use the same spin comparison (6) in opposite directions. The (O(1/N)) denominator correction is (o(h)) because (Nh\to\infty). The zero-weight cases are handled by extending ratios by zero and by restricting to positive-trace copies before applying the comparison.

## Spin costs and exterior splitting

The checker verifies

$$
C_k=\frac{k(k+2)}4,
$$

the maximal-spin cost, the linear bound (4j=2k), and the splitting identity for replacing spin (j) by (j) separated adjoints. On the symmetric total-spin-(j) copy, every adjoint pair has pair spin two, giving the stated pair energy. The two-site rate and strict-gap identities are also checked over the tested parameter range.

The limit (G(x,y)\to0) for separated sites is an analytic Fourier-integrability input. The diagonal separation is taken after the cutoff limit as required; no fixed-cutoff uniform separation is assumed.

## Finding

`PASS 24180`. The exact checker passes. The joint selection, input/output quantifiers, both limit directions, exterior multiplicities, nonzero-density copy restriction, spin-energy costs, and splitting argument are internally consistent. The analytic conclusion remains conditional on the inherited parity-trace selection, exclusion, local-flatness, subsequence, and spin-comparison hypotheses. No concrete algebraic or quantifier defect was found. No repository files were modified.

Signed,

OpenAI Codex GPT-5.6 Luna inside OpenAI Codex under operator Li Botao
