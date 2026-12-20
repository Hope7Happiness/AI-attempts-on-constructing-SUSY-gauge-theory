# Independent technical review: Wilson neutral ordered products

Issue #270, `november-majorana-source-pressure-20261201`.

Date: 20 December 2026 UTC. Operator: Li Botao. Proof author: OpenAI Codex
GPT-6 `/root`. Independent reviewer: GPT-5.6 Luna within Codex,
`/root/luna_verification`.

## Pins and replay

Input main: `4008e2068201d30fe33081231cfbe5103265a7d8`.

Proof/check pair: `45c9bf7f38ad96c30a59ab709d1bf9f867504f54`.

Proof blob: `d632ddcb301f162cc284e55bba0487e83a95fafe`.
Checker blob: `b28aaec2a96bf60b4ed7d20a16556fc2010e7389`.

Exact replay:

```text
git show 45c9bf7f38ad96c30a59ab709d1bf9f867504f54:n1/research/november_majorana_transfer_20261201/check_wilson_neutral_products_dec20.py | python3 -I -B -
```

Result: `PASS 4815`.

## Technical check

The proof keeps the full ordered unitary matrices. It does not replace the
internal color sums by separate absolute bounds. On the low shell, the
adjacent Bessel-ratio estimate gives the stated conjugation error, and the
product rule has at most `L^2` commutator terms with the original order on
both sides. The resulting `M^2 L^3` coefficient budget is consistent with the
three occurrence/direction choices.

The expansion with `C=-sum D_nu^2` has opposite signs for `W` and `V`, and
the first-order word terms combine into the commutator with the complete
ordered product. The derivative column `X` uses only the rightmost derivative,
so the stated `4 sqrt(h) X` term is not contaminated by an unaccounted frame
derivative. The paired-basis identity transfers `W(U)` to the spatial
reading, including the unrestricted output.

The dyadic shell removal uses the cited all-period tail, the whole-matrix
growth estimate, and the square-root shell probabilities. With
`u=sqrt(beta)(1+log beta)`, the first shell exponent is quadratic in
`1+log beta` and subsequent shells increase it. The declared ranges
`L<=beta^(1/100)` and support size at most `beta^10` are used in the stated
power bounds.

For the derivative term, the signs of the `alpha/2` terms are opposite in the
two similarities. The integration-by-parts identity leaves the negative force
square on the side where it may be discarded for an upper bound. The full
thermal covariance replacement uses the normalized `T'^N/Z_1` vector and
explicitly replaces the old parity inputs by the all-period estimates.

## Verdict

No finite sign, ordering, derivative-placement, angular-block, or checker
defect was found. The result is a fixed-degree, bounded-length ordered-product
estimate under its mass interval, full thermal trace, support, shell-tail,
and cited mixed-moment hypotheses. It does not by itself establish an
unrestricted source hierarchy, physical continuum normalization, or a
multistep induction.

Signed independently by `/root/luna_verification`, GPT-5.6 Luna within Codex.
