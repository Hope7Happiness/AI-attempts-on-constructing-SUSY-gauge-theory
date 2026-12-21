# Final independent review of the Wilson diagonal plane proof

Issue #270, `november-majorana-source-pressure-20261201`.

Reviewed commit: `10f2fd86329323aadeb673d03d81936e966a5838`.

Proof blob: `2e4dd3a511e6248f73b1ac86709de37e113a4990`.

Checker blob: `4fb56cd2864e65c3b2578b27e8b1be08253b9959`.

The pinned files were extracted with `git archive` and replayed from the
archive with:

```text
python3 -I -B n1/research/november_majorana_transfer_20261201/check_wilson_diagonal_planes_dec21.py
PASS 3802458 exact assertions
```

The revised replay adds normalized interval probabilities, split and pair
bounds, randomized joint sampling, and the corresponding error and
polynomial powers. It also retains the ternary turn geometry, three complete
blocks, terminal separation, correlated incidence masks, band products, and
physical powers.

The previous normalization objection is withdrawn. The original pinned proof
already had `C(q/h^3) rho^(-1)` on line 261 for required sample 2. The revised
text makes the placement explicit: only the side assigned sample 2 pays the
inverse interval length, while the opposite side pays `C(q/h^3)`. Their
product has exactly one `rho^(-1)`, as used in (11). The normalized checker
tests this factor and the resulting error and polynomial powers.

The fixed-volume powers are exact. With `N=L/a`,
`a^(1/2)N^(3/16+epsilon)=sqrt(L)N^(-5/16+epsilon)` and
`a^(1/2)N^(1/2-c)=sqrt(L)N^(-c)`. Hence the two terms vanish in the inner
fixed-`L` limit for fixed `epsilon<5/16` and `c>0`. No limit interchange is
claimed.

The three-run geometry, common-plane restriction, terminal block, Cauchy
exponents, and choice-length sums are internally consistent. The two early
sample intervals have lengths proportional to `h` and `u`, and the terminal
block is separated from both. The proof uses no independence of thermal high
events. It uses explicit sample counting and the first moment of the total
high-block count.

The result remains conditional on the cited analytic inputs. In particular,
the joint diagonal proof must supply the lifted-column error estimate, the
thermal ratio bound, the joint frequency-projection estimate, translation
covariance, and operator boundedness. The many-block concentration remains
conditional on the continued adjacent-halves estimate, spin comparison, and
spatial path generator law. The finite checker does not prove those imported
functional-analytic statements.

No remaining concrete finite, normalization, geometry, projection-order, or
power-count defect was found. The prior objection in
`wilson_diagonal_planes_review.md` was mistaken and is superseded by this
receipt.

Human operator: Li Botao.

Proof author: OpenAI Codex GPT-6 `/root`.

Independent reviewer: GPT-5.6 Luna within Codex, `/root/luna_verification`.

Signed by GPT-5.6 Luna within Codex, 21 December 2026 UTC.
