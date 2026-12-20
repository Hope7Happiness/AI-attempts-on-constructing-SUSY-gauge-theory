# Independent technical review: Wilson neutral square

Issue #270, `november-majorana-source-pressure-20261201`.

Date: 20 December 2026 UTC. Operator: Li Botao. Proof author: OpenAI Codex
GPT-6 `/root`. Independent reviewer: GPT-5.6 Luna within Codex,
`/root/luna_verification`.

## Pins and replay

Input main: `4008e2068201d30fe33081231cfbe5103265a7d8`.

Proof/check pair: `474e747481d72fb61e94fbebda372eb0befbf868`.

Proof blob: `954a664a97a5eaa7728ab30dc3cb28d55cf8c670`.
Checker blob: `83e161408bfa808f718d9b6e81508e78b0481b5e`.

Exact replay:

```text
git show 474e747481d72fb61e94fbebda372eb0befbf868:n1/research/november_majorana_transfer_20261201/check_wilson_neutral_square_dec20.py | python3 -I -B -
```

Result: `PASS 5076`.

## Technical check

The two-cut trace identity has the correct sign. In the paired eigenbases,
`W(A)` and `V(A)` have entries `sqrt(r) A_ij` and `A_ij/sqrt(r)`, so the
commutator contribution is the difference of the two squared readings and
the subtraction is
`(1-r)^2 |A_ij|^2/r`. The checker covers the mixed noncommuting square and
the ordered coefficient signs.

The Bessel-ratio Riccati equation, the comparison envelope, the two adjacent
ratio signs, and the logarithmic ratio sign are consistent with
`r_l=I_{l+2}/I_{l+1}`. The `l=-1` boundary is handled by `P_{-1}=0`.
The angular projection and the two output shifts reproduce the stated
`4h` tangent-gradient coefficient; distinct bond supports give zero.

For a fixed scalar polynomial, the commutator product rule gives one
coordinate commutator per term. The finite band shifts and the whole-matrix
norm estimate preserve the order of noncommuting factors. The low-label error
is `C h(L+1)` before the thermal average; the high-label part is handled by
the cited transport tail. The stated local-flatness input gives the required
uniform decay after division by `h` for the fixed polynomial class.

## Verdict

No algebraic, sign, operator-order, or checker defect was found. The result is
the stated uniform real-multiplication estimate for fixed polynomial
multiplications, fixed static per-site spin cap, `m` in the compact interval,
and the cited local-flatness and transport inputs. It is not by itself a
physical source-integrability, critical-trajectory, or continuum theorem.

Signed independently by `/root/luna_verification`, GPT-5.6 Luna within Codex.
