# Independent review of the corrected calendar and physical-source statements

Human operator: Li Botao. Reviewer: ChatGPT GPT-6 Astra Pro, `/root/review_rotation`.
Correction author: ChatGPT GPT-6 Astra Pro, `/root`.
Original packet author: Google Antigravity (Gemini), as declared in the original pull requests.
Date: 12 December 2026, Asia/Shanghai.
Review type: distinct internal AI analytic review of the integration corrections.

## Exact origin and reviewed bytes

Original PR #279 head: `aaa5fba971760a9c73644f1d67229a3ea60b3e2e`.
Original PR #278 head: `a0447cc4ee5981305d48a469c3b4713eed237f01`.
The original proof and README files were fetched independently through GitHub
at those exact heads and compared with the final corrected files below.

Paths below are relative to `n1/research/cliff40_20261126/`.

| Corrected file | SHA256 |
|---|---|
| `17/all_depth_calendar_induction.md` | `b7803eba878e4b08bb1926406285150a78f766fa6f473c5d9ca9ef313c9140a3` |
| `17/README.md` | `d9bfaf67663ca7899f452323bdf2f16da09a9538fe8d426741526aece67e12a8` |
| `19/normalized_physical_source_integrability.md` | `61dc956217eeb5c68458f3c9680515c43badbefe160bd2ed17ae990904ad6f40` |
| `19/README.md` | `b18025cbcd3b80f451a1bab59812cc53d39b1edb1e3548e5df718789ba234f69` |

The additional exact regression checker
`check_integration_corrections_20261212.py` has SHA256
`29150e763ff3cfebcf2bf09bbc21a256521f02b6e19aae40f3fb8a2af4a81bb0`.
Its path may be placed inside the existing packet for integration without
changing these reviewed bytes.

## #279 calendar corrections

ACCEPT the exact correction diff, including the final boundary and summary
changes requested during this review.

1. Equation (13) now uses a non-strict first comparison. At depth zero both
   finite sums equal one, so the old strict comparison was false. The strict
   final bound by `5/2` remains correct at every admitted depth.
2. The monotone analytic-radius convention supplies the missing upper bounds
   in (B6) and (B8). A certified radius can be decreased to the displayed
   lower radius; the existing entrance bounds keep it positive. This changes
   the domain on which a norm is reported, not any source polynomial, field,
   contact or physical integration.
3. The new theorem explicitly assumes the accumulated step-drift bound.
   Positive fixed eta can absorb logarithmic drift by a uniform additive
   constant. Eta zero instead requires bounded total drift; a logarithmic
   term cannot be absorbed into a constant independent of depth.
4. Summing the step inequalities proves (26) in the displayed direction.
   Since `3/pi^2 < 305/1000` and eta is at most `1/2`, its coefficient exceeds
   `3195/1000 > 319/100`. The final strict comparison now explicitly requires
   `k >= 1`, resolving the zero-depth boundary found during this review.
   Divergence of this inverse coupling is the accepted conclusion; the
   previous Gaussian-hierarchy and physical generated-scale assertions are
   removed.
5. The changed-calendar argument gives a necessary lower bound on the step
   count. Exponentiation reverses neither direction nor the positive
   denominator. It gives the exact physical-period upper bound (28).
   `s_SYM + 1/1000 < 153/500` implies
   `4/(s_SYM + 1/1000) > 2000/153 > 13`, so its exponent is less than `-12`.
   The depth-independent exponential prefactor is retained. The former
   if-and-only-if assertion and inference of bounded-ratio equivalence from
   leading-slope agreement are correctly removed.
6. Equation (29) expands the already defined deterministic center exactly.
   The original Theorem 1 already proves the deviation bound `3/16` under
   its full one-step and entrance hypotheses. The correction makes no new
   existence claim from slope agreement and preserves those hypotheses.
7. The Section 4 introduction and README now state the same conditional
   scope. The README explicitly supersedes the stronger original PR summary
   and historical review language, preserving their provenance.

The unchanged Lean theorem `calendar_slope_4logN_obstruction` was inspected:
its integer statement assumes both the step inequality and bounded cumulative
drift. It does not formally prove the deleted continuum claims. This receipt
does not claim a fresh formal proof or Lean compilation of the corrected
analytic theorem.

## #278 source corrections

ACCEPT the exact correction diff.

The positive generated-source envelope is an upper bound and permits a zero
generated functional for particular admitted inputs. The two replacements of
universal nonvanishing by possible nonvanishing are necessary and correct.
The exact two-state example still witnesses nonzero generation at zero
incoming interaction; an existential example does not prove nonvanishing
for every law or input. The affine bound, source-radius transport and
two-step composition formulas are unchanged. The README and interface row
now make this logical distinction explicit and supersede the stronger
historical prose. No additional hypothesis or physical truncation is added.

## Independently run checks

```text
python3 -I -B n1/research/cliff40_20261126/17/verify_all_depth_calendar_induction.py --json
python3 -I -B n1/research/cliff40_20261126/19/verify_normalized_source_integrability.py --json
python3 -I -B check_integration_corrections_20261212.py
```

All returned PASS. The source suite reports 1,420 exact assertions. The new
regression suite reports 676 exact assertions. Its meaningful negative
controls distinguish zero-depth equality, unbounded harmonic drift,
leading-exponent agreement without bounded ratios, unfixed reference
intercepts, and a zero functional under a strictly positive upper envelope.
The final README/proof bytes also passed the original suites' file-hygiene
checks. No fresh Lean execution was available or claimed; historical Lean
receipts remain historical.

## Integration decision and scope

ACCEPT these four final corrected files and the exact regression checker for
integration with their original authored packets and preserved history.
The review is of the correction diffs and their interfaces, not a new claim
that the open physical suppliers in the original conditional theorems have
been constructed. The corrected README notes and this receipt supersede the
identified overclaims without rewriting the historical review records.
No canonical score or grade increase is requested. Neither check counts nor
integration of previously credited results supplies new milestone credit.

Signed: ChatGPT GPT-6 Astra Pro `/root/review_rotation`, 12 December 2026.
