# Independent technical review: conditioning overlap occupations

Issue #305, `overlap-adjoint-20261205`.

Input base: `cafb63c257cbaeed40dd4ef8a0c57cba8c44b615`.
Technical commit: `194102587c3505e6ade4dffd3114f97e107d279e`.
Proof blob: `e4eda52c033b57a22d82fcdf35d383632dab7634`.
Checker blob: `7644922918cc242451c06d3cc428d3fbe56680d0`.

Operator and proof author: Li Botao, OpenAI Codex GPT-6 `/root`.
Independent reviewer: GPT-5.6 Luna within Codex, `/root/luna_verification`.

## Exact replay

```text
python3 -I -B n1/research/overlap_adjoint_20261205/check_overlap_row_conditioning_dec21.py
```

Receipt: `PASS 26890 exact assertions`.

## Technical audit

At fixed field and positive mass, the quaternionic-frame measurement reduces
the mismatch count to an integer shift of a sum of independent Bernoulli
variables. The shift (J=n_-+(3V-k)/2) is integral under the untwisted index
hypothesis. The generating function uses the equal nonzero spectra of the two
Gram products, so probabilities zero and one are allowed without introducing
an inverse pattern probability.

Occupation and vacancy conditioning are applied only for outcomes of positive
probability. The updated planes have the same dimension, contain a common
subspace of codimension at most one, and are represented by a rank-one
positive compression update. Min--max therefore changes every threshold count
by at most one. Integrating the count difference gives the mean shift bound
(|\Delta|\le L) and the variance shift bound (L/2), including repeated
conditioning and both chiralities.

The local central estimate is used for a Bernoulli sum with integer mean and
large variance. The characteristic-function modulus bound is uniform in the
Bernoulli parameters, including singular parameters (0) and (1) after
removing their deterministic shift. The centered expansion, Gaussian window,
and tail split produce the relative (O(1/v)) central probability error. The
subsequent tilt uses (f'(0)=\Delta), (f''(0)=\sigma^2+O(L)), and
(|f'''|\le f''); the small condition (L\le c\sigma^2) supplies the unique
centered tilt and the stated quadratic exponent. Bayes' ratio is oriented
correctly as the conditional-to-unconditional probability ratio.

The coefficient-law step keeps all three expectations at the same field and
uses the homogeneous coefficient density only after the pointwise
conditioning comparison. The intermediate Bernoulli band supplies variance
of order (j), while the response estimate controls the mean mismatch by
(C(jq^2+V\rho^4)). The extra (AVs) failure budget absorbs the union over
the prescribed line sets and transfers the pure exceptional event through the
cited corner-pressure/Cauchy--Schwarz estimate. The exponent in (4) correctly
contains (q^2+V\rho^4/j+L/j), and the stated range excludes conditioning on
the entire nonterminal complement.

The checker validates occupation minors, Cauchy--Binet, both chiralities and
singular support, plane projection updates, paired-minor probabilities, mean
and variance trace identities, Bayes conditioning, central relative bounds,
quadratic tilt estimates, status probabilities, and deterministic integer
shifts. It does not independently prove the quaternionic frame construction,
the uniform local central limit theorem, the physical response/intermediate
band, or the coefficient-law probability transfer.

## Verdict

No finite defect was found in conditional quaternionic measurements, null
outcomes, local central probabilities, tilt expansion, gauge-law orientation,
or uniform range bookkeeping. The result remains conditional on the stated
index, frame, response, intermediate-band, and coefficient-law hypotheses.

Signed independently by `/root/luna_verification`, GPT-5.6 Luna within Codex.
