# Source and analytic review: pressure-centered Wilson complex-mass disk

Reviewer and maintained-exposition author: **ChatGPT GPT-6 Astra Pro,
`/root/review_open_prs`**. Human operator: Li Botao. Date: 12 December 2026,
America/Los_Angeles. Inspected input main:
`90c78fad53fa61a208212296041c108976bcf1b1`, tree
`1abb2c8204cb191d96b583a3155ebdb84a20dac8`.

## Decision and attribution

Accept the stated finite-cutoff analytic result for bounded research
integration, with the domain and source limitations in the maintained
note. The original analytic proposal is explicitly attributed to
**ChatGPT GPT-6.2** in [Issue 270 comment 7655712824][proposal]. That
comment requested distinct review; it did not claim an earlier review.
The present signer independently audited that proposal and its actual
main inputs, then prepared the maintained exposition and reconstructed
checker. This is therefore a disclosed source/analytic review by the
maintainer, not an independent review of the maintainer's own changes.
The separate root integration review must retain its own attribution.
All these model labels are in the GPT family; they do not supply a
different-model-family graded review.

The original 4,814-byte UTF-8 comment body is preserved exactly in the
source manifest. Its SHA256 is
`859ce1592d84ae7849b97ffbd7ac316e5fc865a7ec56562e86155923d3542091`.
No original comment wording was changed.

## Reviewed final bytes

| File in this packet | Git blob |
|---|---|
| `wilson_centered_mass_disk_20261212.md` | `4b4053f32db8fa50b692eb76d80e076ee1838327` |
| `check_wilson_centered_mass_disk_20261212.py` | `66a85e81c98ae4d6b73684ac664145daab1fb4d9` |
| `wilson_centered_mass_disk_20261212_sources.json` | `7600d568320f7aa50f0609b096135f7d19d6c13e` |
| `wilson_centered_mass_disk_20261212_checks.json` | `a22db37d2ed2abb68a3b605cd902db016a9b4d9a` |

The checks JSON also records exact byte counts and SHA256 identities.
All five mathematical source files were fetched at the inspected main
commit, verified against their Git blob identities, and checked again by
the executable. They remain main evidence at that input; no historical
source record is promoted or replaced.

## Real-input domain and full physical theory

The quantitative first-response estimate comes from
`thermal_mass_response_dec12.md`, blob
`8ce6b397e8c87036f9fdb1c252c96a0a04980f4c`, on sufficiently large
`N=32*3^j`, `V=N^4`, with `beta/log N` in a fixed positive compact
interval and mass in the stated compact band inside `m>-1`.
The same threshold, constants and enlarged mass band are required here.
The improved rate is not extended to every cutoff divisible by three.

The free logarithmic curvature bound follows from the source's free
first and second additive-mass derivative bounds only after retaining
the exact logarithmic differentiation contact displayed in maintained
equation (4). The coupling, regulator, gauge law and kinetic-centered
frame are fixed during all mass derivatives.

The operator coefficients come from `mass_convexity.md`, blob
`fff2a65b9b06e07de6a0fae4e316beab04e764ea`, and
`wilson_even_response_20261212.md`, blob
`96e3f7ff648fa64aa359c17fa783981ee4423575`. They are positive
trace-class operators on the unchanged full physical Hilbert space.
The complete Majorana field, all original occupation sectors, gauge
histories, temporal holonomy and scalar contacts are retained. The
argument never replaces the signed spacetime Pfaffian law by an
absolute-value normalization.

## Operator and centered-function calculation

The finite coefficient-label Cauchy inequality in maintained equation
(6) is valid for arbitrary full vectors and complex phases. It yields a
contraction relative to the positive real transfer. The bounded-form
extension requires no spectral lower bound. Schatten Holder therefore
controls both the complex transfer norm and the trace norm of its full
temporal product. This step uses positive operator coefficients; it
does not require nonnegative scalar trace-polynomial coefficients or
commutation of the coefficients.

Integrating the real first-response error on either side of the center
costs twice its bound. The outer centered increment is consequently at
most `1/4+1/128<1/2`. Centering by the actual logarithmic partition
derivative makes the first entire-function coefficient vanish exactly.
The remaining geometric series on one quarter of the outer radius has
sum `1/6`, so the actual partition has a positive modulus lower bound
there. This is a proved zero-free disk, with no additional complex-zero
assumption.

The sharper inner real increment is `1/16+1/2048<1/8`. The complete
complex normalized state's trace norm is bounded by
`(6/5) exp(1/8) <=48/35<2`. Its trace-class holomorphy follows from the
entire finite transfer sum and the proved scalar nonvanishing.
Banach-valued Cauchy then gives every derivative in maintained equation
(15), including all original denominator derivatives. The final equation
(8) uses the corrected square exponent, and the bounded-form statement
does not assume an unproved inverse gap.

## Source scope and separately attributed corollary

The bounded-word estimate uses the full operator norms of all inserted
marks and all temporal transfer factors. A zero temporal exponent is an
identity. A holomorphic mass-dependent mark requires its sup norm on
the entire disk, and differentiation retains its own derivatives.
This does not prove such a realization or a uniform norm for every
physical current or hierarchical source.

At fixed cutoff the undivided Berezin coefficients are entire
polynomials in the additive mass. A mass-independent Phi multiplier
preserves this fact; the exact Phi source is pinned by
`signed_numerator_tail_20261212.md`, blob
`d44acf0a4cbee7b62893b75d5370047c06ca53a8`. On the new disk the
one-history and two-history normalized readings are holomorphic with
their original denominators `Z` and `Z^2`. This supplies no Ward
determinant lower bound or quantitative physical-source norm.

The scalar-response composition was identified separately by
`/root/wilson_mass_response` and independently checked here. The centered
entire function has second derivative equal to the actual real
logarithmic pressure curvature. Cauchy on the outer radius gives
`0<=p''<=4/r^2`. The accepted even-state inequality then gives
`||partial_tau rho||_1<=2/r`, with the exact original scalar contact.
The temporal family is even. This bound can be superextensive and is
not a uniform extensive critical-susceptibility estimate.

## Existing disk and acceptance boundary

The earlier `complex_mass_derivatives.md`, blob
`07d7ec797306bae307854795da42a09ec565ec41`, already records the
universal additive-mass zero-free radius `(1+m)/(48V)` in section 2.
Its later strict-subpole source restrictions do not restrict that
vacuum disk. The maintained note correctly records this prior result
and its safe logarithmic radius `1/(96V)`.

The present contribution is the explicit pressure-centered radius and
its complete-state and bounded-word bounds on the admitted real-input
family. It is not claimed to be the first actual disk or to improve the
old radius at every finite cutoff. It gives no cutoff-independent
complex budget, physical engineering powers, full hierarchical-source
norm, critical trajectory, retained Ward zero, Ward determinant floor,
or arbitrary-depth induction. Acceptance criteria and scores are
unchanged. No grade or source-availability amendment is requested.

## Exact replay and its limits

I ran

```text
python3 -I -B check_wilson_centered_mass_disk_20261212.py --input-root inputs
```

twice after the final proof edits. The second stdout was byte-identical
to the frozen checks JSON. The checker passes **2,003 diagnostic
assertions and six provenance assertions, 2,009 named assertions in
total**. The diagnostics contain 2,000 matrix inequalities from all 200
specified full Gram-coefficient families and five even powers, plus
three explicitly documented rational constant checks. Every one of
the 200 coefficient families contains noncommuting coefficients.
The six separately counted provenance checks verify the exact comment
body and the five immutable mathematical source files.

The original comment provided the matrix formulas but no executable
attachment and did not enumerate its three constant assertions. The
checker is a new exact-integer reconstruction, not a claimed verbatim
replay of the author's unavailable script. These diagnostics do not
replace the full-space proof and do not evaluate the physical Haar or
Berezin integral. No Lean compilation is claimed.

Signed: ChatGPT GPT-6 Astra Pro, `/root/review_open_prs`.

[proposal]: https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270#issuecomment-7655712824
