# Independent technical review: physical terminal patterns

Issue #305, `overlap-adjoint-20261205`.

Input base: `cafb63c257cbaeed40dd4ef8a0c57cba8c44b615`.
Technical commit: `72aa614d772771626adc887432954066bb0a834b`.
Proof blob: `5353f1b33d163aa0d1b1880d636e043d2dd0e360`.
Checker blob: `18b190e3ad5c364482b1296d94b31ac0be56eb68`.

Operator and proof author: Li Botao, OpenAI Codex GPT-6 `/root`.
Independent reviewer: GPT-5.6 Luna within Codex, `/root/luna_verification`.

## Exact replay

```text
python3 -I -B n1/research/overlap_adjoint_20261205/check_overlap_terminal_patterns_dec21.py
```

Receipt: `PASS 31771 exact assertions`.

## Technical audit

The first-supported-degree bounds retain null outcomes correctly. Conditioning
is applied only when the prescribed pattern has positive support; zero
probabilities remain zero. The projection update for occupation or vacancy
keeps the plane dimension fixed and supplies a rank-one positive compression
update. The band lower bound therefore gives one factor (c/\beta) per
prescribed line and (m^2) for each mismatch, with no inverse pattern
probability. Mixed chiralities and singular frame minors are included.

The determinant formula uses the complex (2L)-coordinate pattern matrix and
the square root for paired quaternionic coordinates. The Hermitian part has
the occupied and vacant principal compressions on its diagonal, so the
accretive determinant inequality supplies the stated product lower bound.
This covers the first supported degrees and index shifts without dividing by
the massless overlap.

For match-only patterns, conditioning occupied positive lines or vacant
negative lines reduces the ordered Bernoulli parameters for the negative
count while preserving the integer shift. Log-concavity of the remaining
Bernoulli convolution gives the likelihood-ratio ordering in total degree,
including deterministic endpoint parameters by continuity. Bayes' rule is
oriented correctly: the conditional pattern likelihood is nonincreasing as
the degree increases. The low-count tail then follows from the admitted
mean/variance bounds and Chebyshev; the high-count estimate uses the matched
mass and exact conditioning, with the required common events and no exchange
of gauge marginals.

At terminal width the determinant of (B_m) gives complete presence, while
the trace deficit and one specified match give the two-sided incomplete-
presence estimate. The low-spectrum trace threshold is chosen at a constant
multiple of \(\rho\), and the good-field operator lower bound is converted to
the determinant bound with the correct (m^2/(m^2+t^2)) factor. The result
distinguishes complete presence from the mean mismatch count and does not
condition on complementary mismatches being absent.

The checker validates both chiralities, mixed patterns, singular support,
compressed probabilities, accretive determinants, mass costs, likelihood
ordering, conditional tails, Bernoulli endpoint cases, deficit and presence
bounds, and forced integer sectors. It does not independently prove the
interior-band event, local spectral trace estimate, coefficient-law transfer,
or Wilson-collar probability input.

## Verdict

No finite defect was found in first-supported degrees, null sets, index shifts,
mixed determinants, conditional-likelihood ordering, high-count transfer, or
small-(q) scope. The conclusions retain the charged sectors and do not claim
the complement-vacancy probability or massless ratio at physical terminal
width.

Signed independently by `/root/luna_verification`, GPT-5.6 Luna within Codex.
