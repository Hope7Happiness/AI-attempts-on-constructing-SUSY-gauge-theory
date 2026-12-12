# Independent review of the complete hard-link source gradient

Date: 12 December 2026, Asia/Shanghai. Human operator: Li Botao.
Reviewer: ChatGPT GPT-6 Astra Pro, separately assigned agent
`/root/review_open_prs`. Author: `/root`. This is an internal AI
mathematical and executable review, not external human refereeing,
different-model-family review, or formal verification.

## Decision and reviewed bytes

**Accepted at the stated bounded scope.** Equations (1)--(4) prove the
pointwise sum over every free-link derivative on the original complete
collar, with no cutoff or volume factor. Equations (5)--(8) are valid
conditional consequences of a separate gap for the actual joint hard-link
law. This review does not establish that gap or award a scientific point.

The live Issue #305 was read; it remains open and assigned to
`lbotao399-stack`. The scientific input is
`bd90f3b276f005664e51824c187ce37bf34cb9d9`. I read the complete draft and
checker and independently executed the checker. Before the draft was
written, I checked the author's proposed incidence and resolvent constants
and supplied the conditional source-logarithm arithmetic and scope
comments. The author wrote the proof and checker; this receipt records
that review interaction explicitly.

| Reviewed artifact | SHA-256 |
|---|---|
| `overlap_complete_hard_gradient_20261212.md` | `5f74dee53709c1f4ca60f80b9b7a1c943a8acbc05af962270836df58a30757bb` |
| `check_overlap_complete_hard_gradient_20261212.py` | `1b4d07a4fb9ffe9c83b5d33b15ed74673b025774bc0399a428ebcbda70311f20` |

The following source blobs were independently read from the exact input
revision and compared with the local bytes:

| Source in `n1/research/overlap_adjoint_20261205/` | Git blob |
|---|---|
| `original_collar_one_link_connected.md` | `8b2132f418a0b53295e7be366fee384d103eea1a` |
| `charge_fiber_connected_sources.md` | `f5a4cf0392eca196e9766f798e3dcbb265ecbb0c` |
| `all_source_first_lift_envelope.md` | `00c51c9ee871d9667cdcf42cfedfa35d1a6a4d99` |
| `all_source_first_lift_envelope_check.py` | `544ed6d9f78a37e6d56772f15bcbb805ded9e26a` |

## Analytic verification

Every fine site is an endpoint of eight geometric links, each with three
unit-three-sphere tangent directions. The complete squared endpoint sum
is therefore at most 24 times the original squared vector norm. This
statement counts full twelve-coordinate site blocks; it introduces no
change to the fermionic fields or their integration.

At one common gauge field, the right resolvent vector is the same for
every mark. For each sign of the spectral parameter, its marked list has
norm at most

\[
\frac{4\sqrt{24}\,156^2}{1/2+t^2}\|f\|\|g\|.
\]

The sign derivative has prefactor \((1-m)/(2\pi)\), and both signs are
retained. Since the integral of \((1/2+t^2)^{-1}\) on the positive
half-line is \(\pi/\sqrt2\), the final list norm is at most
\(4\sqrt{12}(1-m)156^2\|f\|\|g\|\). Its square is exactly the
claimed \(192(1-m)^2 156^4\). Absolute integrability justifies the
finite-list integral triangle inequality. A complex transpose row uses
the same Euclidean norm bound; neither reality nor normality of the
lifted inverse is needed.

I checked the full four-block source congruence, using charge symmetry
and the original coarse/fine charge intertwining. The map
\((\sqrt3 C Q_3^T,1)\) has norm two, so the squared bilinear bound
acquires the factor sixteen, giving \(3072(1-m)^2 156^4\).
The retained, mixed and fine-source contact blocks all occur with their
original relative signs. The mass factor is retained throughout
\(0\le m\le1\); at \(m=1\), the matrices are independent of the hard
gauge variables and the connected conditional term vanishes.

For a joint gap, the scalar Poincare inequality extends to complex
coefficients by applying it to real and imaginary parts. Summing the
weighted square roots of the coefficient variances before squaring
gives \(3072/4=768\), not a source-count factor. The centered exterior
norm is at most \(1/4\) under the stated total budget. I verified

\[
\frac6{11}\left(\frac14\right)^2=\frac3{88},\qquad
\frac1{1-3/88}=\frac{88}{85},\qquad
768\frac6{11}\frac{88}{85}=\frac{36864}{85}.
\]

Even exterior elements commute, so the centered exponential and the
complete finite logarithm give the displayed bound at every source
degree. The independent second term of the minimum supplies the
logarithm bound even when no useful joint-gap estimate is available.

## Actual executable replay

Executed from the repository root:

```sh
python3 -I -B n1/research/joint65_20261211/check_overlap_complete_hard_gradient_20261212.py
```

Observed: **PASS, 6,656 exact assertions**. These include the complete
24-coordinate hopping marks for all three color tangents and both seam
signs, endpoint incidences, 432 differentiated source entries, 432 skew
entries, all 4,096 coefficients of the twelve-tag centered logarithm,
nonzero source degrees above four, the saturated coefficient, ten
negative controls, five immutable source-blob checks and the exact rational
constants. The final checker adds five input-blob assertions to the initially reviewed
checker; I read that amendment and independently replayed the final bytes.
The original exterior-algebra input blob agrees with the immutable pin above.

The finite fixtures check their stated algebra. They are not an
integration of the physical Haar law, a formal proof of the uniform
analytic argument, or evidence of a joint spectral gap.

## Unchanged physical and acceptance boundary

The local frames and coarse field are fixed when the hard derivatives
are taken. Their later integrations remain in the original law. Fixed
microscopic source rows transformed by these held frames are covered;
arbitrary gauge-dependent rows need both additional product-rule terms.
The positive lifted scalar is used only to normalize the stated joint
conditional probability. The original physical vacuum normalization,
possibly vanishing background vacuum Pfaffians, and all saturated
source coefficients are not replaced by that conditional scalar.

The covariance of conditional means under frame and coarse-fiber
integration remains unpaid. The source budget is a total budget and
does not assert a fixed radius per site at arbitrary volume. A joint
finite-coupling gap, calibrated physical scaling, complete normalized
remaining integration, next-input admission and arbitrary-depth
iteration remain open. C14--C18 and B08.5 keep their existing grades.
