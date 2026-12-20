# Independent technical review of the positive-to-zero mass comparison

Reviewer: OpenAI Codex GPT-5.6 Luna inside OpenAI Codex
Operator: Li Botao
Commit: `41e5fd68c309a0ca3ecf790238e91fbf9a3b59d4`
Date: 20 December 2026 UTC

Reviewed blobs:

- `overlap_frequency_mass_dec20.md`: `622b5962f8e7c1cddd9e8e9f16b39b91a42c1dd1`
- `check_overlap_frequency_mass_dec20.py`: `017fff3063dcf534f29e1871f309823787921220`

Exact replay:

```text
python3 -I -B n1/research/overlap_adjoint_20261205/check_overlap_frequency_mass_dec20.py
```

Output:

```text
{'boundary square': 4, 'unitary': 4,
 'resolvent difference': 24, 'order': 24, 'circle': 24,
 'two lists': 24, 'absorption': 24,
 'large rank comparison': 15000, 'retained exponential': 15000,
 'weighted summation': 2944, 'slot cost': 2787,
 'small length volume': 197, 'large length logs': 3783,
 'mass cutoff': 407, 'transfer fraction': 407}
PASS 40653
```

## Aspect ratios and heat costs

The proof separates (k\le\sqrt N) and (k>\sqrt N). In the first range, the expected (S_X) term is bounded by (Ck^3(1+\log N)\le CA). In the second, ​\(\log N\le2\log k\), and the exponential Haar bound plus Markov controls the positive part after (u=C_4k(1+\log k)). The short-length and logarithmic comparisons are covered by the checker. No unaccounted aspect-ratio factor appears.

The heat estimate counts modes below (d^{-4}) and removes Wilson powers through (2k), giving codimension (Cd^2(1+A/d^6)\le CA/d) for (d\le N). For (d>N), the offset moment and Markov exceptional event give the same expected rank order. These are analytic inputs from trim/offsets; the finite checker tests only their integer exponent arithmetic.

## Ordered inverse and Jensen audit

The identity

$$
W_{X,0}-W_{X,m}=2m\,T_X^\dagger b_{X,0}^{-1}\Gamma b_{X,m}^{-1}T_X
$$

has the required noncommuting order. The checker verifies this identity, its failure under the reversed order, the singular-value circle relation, and the contraction identity. The (x_i>t/2) and (x_i\le t/2) cases give the stated determinant-ratio bound; the Fourier-shell sum converts it to an (O(A)) expectation without requiring operator-norm closeness of the two inverses.

The physical comparison uses the true normalized mass-(m) law. The full (p_m) cancels in the open-slab ratio before Jensen, and the zero-mass half determinants are inserted only after the (O(A)) comparison (4). Since

$$
\sigma_i(D_m)^2=m^2+(1-m^2)\sigma_i(D)^2\ge\sigma_i(D)^2,
$$

the positive-mass partition is no smaller than the zero-mass partition, so the sign (0\le\log(\widehat Z_{n,e^{-t}}/\widehat Z_{n,0})) is consistent.

## Pressure and massless limit

The (k\)-scale comparison at (n=2k) gives the (O(A)) pressure difference for (t\ge C_1k(1+\log k)). Choosing (k=\lfloor t/[2C_1(1+\log t)]\rfloor) and returning to arbitrary (n) through the previously proved pressure estimate gives (CV(1+\log t)/t). Bounded (t) is covered by the vacuum lower bound. The (m\downarrow0) passage uses finite-period determinant continuity, dominated convergence for partition functions, and Fatou only for (p_m h_{X,m}); it does not interchange the time and mass limits.

## Finding

`PASS 40653`. I found no concrete defect in the aspect-ratio split, heat/codimension cost, ordered inverse, Jensen cancellation, pressure transfer, sign, or massless limiting order. The result remains conditional on the cited pressure, trim, offset, finite-slice inverse, and determinant-continuity estimates; the checker establishes only finite matrix and arithmetic tests. No repository files were modified.

Signed,

OpenAI Codex GPT-5.6 Luna inside OpenAI Codex under operator Li Botao
