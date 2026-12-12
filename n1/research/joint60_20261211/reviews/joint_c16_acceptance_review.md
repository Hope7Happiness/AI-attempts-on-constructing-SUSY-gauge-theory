# Joint C16 scope decision: two default partial results

Human operator: Li Botao. Reviewer: ChatGPT GPT-6 Astra Pro,
`/root/acceptance_audit`. Date: 11 December 2026, Asia/Shanghai.
Frozen input main: `30547abd7e244914dc7db866fa854e93794b83bb`.
Frozen ledger blob: `ef80d269bb6a09a6fafcb4898940b4f1e5d1bab5`.

**Decision: accept default partial C16 separately for Wilson–Majorana
and adjoint overlap.** Each result earns exactly one point under the
existing map 1.7.0 rule, after the actual publication pins are bound
in a separate assessment. Neither result completes C16. This review
changes no ledger, criterion, dependency, weight, explicit grade or
other milestone.

This is a distinct internal AI scientific scope review, not external
human refereeing, a different-model-family review or formal
verification. The exact source and author/reviewer boundaries below
are part of the decision.

## 1. Exact subjects and separate analytic reviews

The following SHA-256 hashes identify the accepted primary proof
versions. Their repository-relative paths are retained in the
accompanying machine-readable record.

| Primary proof | SHA-256 |
|---|---|
| Wilson complete coupling theorem | `73b11ace529f52a2bae749dbb0d8f932d7a9df730a7b276883f83a516ba18fe7` |
| Wilson terminal inverse | `54d5cf85540df973cfc5cc72ae92e67cc67457dcc4070ef679b6922e488550b2` |
| Overlap terminal inverse | `6e0c394f908fb2aaea646719823fdaa4fd990aec7ed81129341f2cb20837a6f0` |
| Overlap conditional volume inverse | `0bdc5f6163c2c70f24b63433bad44ea4b40ab48b2280d3ea3c446574672c0d65` |

The Wilson coupling theorem is authored by `/root/majorana`.
`/root` authored the later endpoint and inverse sections. The signed
[complete analytic review](wilson_complete_coupling_review.md),
SHA-256 `f02603c53f66ec9e4ec0c690b03fe8f438c58a1ca75692a001c92450da7672dd`,
accepts both at their actual complete first-block scope. It explicitly
states that the formerly missing marked compact interface is now
proved. The reviewer `/root/overlap` contributed to the bounded
rough-coefficient repair and classical geometry; those contributions
have distinct reviews by `/root/majorana` and `/root`, respectively.
Their authorship is not presented as independent review of their own
lemmas. The scalar normalizer also has its separate signed review.

This reviewer did not author the Wilson assembly or terminal inverse.
I read their final arguments, the complete analytic review and the
component reviews, verified the signed primary-file hashes, and
checked the inverse arithmetic independently. The decision below
uses the fully repaired assembly rather than the earlier draft that
left its primitive interface conditional.

The overlap first proof and volume continuation already have the
separate reviews preserved in their own directory. I contributed
the overlap classical geometric bound; its independent review is
by `/root/majorana`. My reviews of the inverse and volume continuation
do not claim independent authorship of that geometric lemma. Their
reviewed bytes remain unchanged from the actually published research
checkpoint `87dd1e64951ade9e650ed35cef191daed997ff0c`.

## 2. What is newly established for Wilson

The exact normalized soft kernel retains the whole 81-path average.
Its coupling-independent classical action is

\[
S_W+4\sum_{\bar e}(a-f),\qquad
S_W=\sum_{p\ {\rm fine}}2(2-\operatorname{Tr}U_p).
\]

The stationary center is the classical limit of the original full
connected stationary construction. All of the `a^(3/2)` prefactor,
normalizer remainder, stationary Haar factor, lifted Pfaffian and
source-orbit polynomial remain. The fiber has the actual 244 free
links, 732 real gauge coordinates and 80 forest Haar variables per
coarse cell.

The full coupling theorem does more than differentiate the scalar
Haar normalizer. Its final compact interface retains the original
labels, cancels a frozen denominator before taking its classical
limit, controls the complete coarse coefficients of every rough
restoration, and replaces the original contour guard by an explicit
three-times continuously differentiable guard with the same support.
All auxiliary principal-domain extensions, including those of rough
and source factors, are differentiated in their common exact
representation. Actual rough kernels are marked as whole original
smooth factors; no square root at a zero path average is
differentiated separately.

The same strong and weak Gaussian precision pays coincident marked
moments and every rare factor that shares their coordinates. The
finite primitive derivative budgets therefore precede the integrated
logarithm. The chosen unmarked budget is at most
`11 epsilon_P/32`, and the complete two-mark budget is at most
`35 epsilon_P/64`. The established Wilson compact, Majorana and
Gaussian suppliers consequently give, in the original fine-rooted
complete norm,

\[
\begin{aligned}
\|\partial_g^2\log(\mathrm{complete\ gas})\|
 &\le\sigma/r_g^2,\\
\|\partial_g\log(\mathrm{complete\ gas})\|
 &\le\sigma|g|/r_g^2,\\
\|\log(\mathrm{complete\ gas})(g)-
       \log(\mathrm{complete\ gas})(0)\|
 &\le\sigma g^2/(2r_g^2).
\end{aligned}
\]

The endpoint, evenness and continuous derivatives follow from that
same marked family. An undifferentiated upper bound is not used as
a differentiable physical integrand.

In the original coordinate `T=-i sigma_3/2`, the exact classical
response is bounded by

\[
\frac{729}{3277}\le
\left.\partial_t^2[S_W+4\sum_{\bar e}(a-f)]
 (U_*|_{g=0};\bar U(t))\right|_0\le1.
\]

The lower bound uses the complete 81-translated plaquette row:

\[
\frac{9(1^2+2^2+3^2+2^2+1^2)^2}{81^2}
=\frac{361}{729},\qquad
\frac1{361/729+4}=\frac{729}{3277}.
\]

The full fine-to-coarse conversion is essential. Its factor 81,
both endpoint roots and the Taylor factorial give
`81*2*2!=324`. Thus the response error and derivative error are
bounded by

\[
\frac{162\sigma g^2}{\rho^2r_g^2},\qquad
\frac{324\sigma|g|}{\rho^2r_g^2}.
\]

For

\[
g_0^4\le\frac{9\rho^2r_g^2}{13108\sigma},
\]

the exact complete response has slope at most
`-729/(3277g^3)`. A fixed target above the full endpoint bound plus
`3/(2g_0^2)` has exactly one admitted input coupling in each box.
The inverse interval is

\[
\frac{729}{6554[\text{prescribed response}-\text{endpoint}]}
\le g^2\le
\frac{3}{2[\text{prescribed response}-\text{endpoint}]}.
\]

The two error coefficients are exactly

\[
162\frac32=243,\qquad
162\frac94=\frac{729}{2}.
\]

Consequently the error in the inverse coupling is bounded by
`243 sigma/[rho^2 r_g^2 (prescribed response minus endpoint)]`,
and the error in the bare squared coupling is bounded by
`729 sigma/[2 rho^2 r_g^2 (prescribed response minus endpoint)^3]`.
The endpoint is the complete determinant/Haar/soft-prefactor/Pfaffian
response, not an omitted normalization constant.

## 3. Literal C16 clauses and the exact partial boundary

The original weight is two and the original dependencies are C09,
C13 and C15. None changes.

| Original acceptance clause | Wilson result | Overlap result | What remains |
|---|---|---|---|
| Solve the relevant/marginal recursion with an explicit renormalization condition at a fixed physical scale. | One unique actual conditional response inverse after one factor-three step, with fixed terminal physical spacing and a volume-uniform threshold. | One such inverse and a common conditional infinite-volume inverse at the same terminal spacing. | The coupled relevant and marginal recursion through arbitrarily many ultraviolet steps. |
| Prove bounds for its nonperturbative remainder and show the coupling remains in the domain required by the one-step theorem. | A complete twice-differentiable compact-gas remainder, including rough fields and the full source polynomial; the inverse is inside the original admitted interval. | The complete previously established coupling remainder and its explicit inverse-domain control. | Bounds and actual output admission at every later step. |
| Relate each tuned bare parameter to the fixed physical data; an arbitrarily chosen logarithmic coupling path alone is insufficient. | The bare gauge coupling is selected by the prescribed complete conditional terminal response. Bare mass remains zero and is not claimed critical. | The bare gauge coupling is selected by its prescribed complete conditional terminal response, including the proved conditional volume limit. | Physical integration of retained coarse fields and the simultaneous remaining mass, wavefunction and marginal normalization conditions. |

Both data are explicitly conditional Wilsonian background responses.
They belong to the complete original pushforwards and can be selected
by the oriented retained top insertion. Their link derivatives are
unchanged by the original global physical normalization. They are not
identified with a gauge marginal or an already constructed physical
continuum running coupling. The complete output polynomial remains
available after calibration.

This is a substantive first inverse with controlled nonperturbative
error on each route, so the unchanged default partial category
applies. It is not the full running-parameter trajectory. In
particular, Wilson has not yet proved that its box-dependent
calibrated couplings share a volume limit. Both routes still lack
the remaining physical coarse integration, simultaneous tuning and
arbitrarily deep output-to-input induction.

## 4. Provenance, availability and verification boundary

Each route keeps its own measure, kernels, source signs, coordinate
counts and norm-to-response factors. The Wilson hard/soft geometry
has not been replaced by overlap geometry, and no reflection or
continuum theorem transfers between routes.

The immutable Wilson source manifest identifies its actual input-main
suppliers. The direct overlap source manifest retains its original
commit pins, including these two still-historical open-PR inputs:

| Commit | Direct overlap input | Availability to retain |
|---|---|---|
| `1d383577891aae0fb515c86c5817da9657528b94` | `REAL_COARSE_JETS_OF_COMPACT_COEFFICIENT_GAS.md` | Open pull request 268 |
| `1d383577891aae0fb515c86c5817da9657528b94` | `C04_FULL_SOURCE_SCHUR_AND_ROOTED_NORM.md` | Open pull request 268 |

Their full paths and blobs are in the actual overlap source manifest.
Merging the new calibration note does not relabel either old source
or make the new overlap award main-only. The separate application
must retain these direct inputs in its closure evidence and bind
the genuinely observed research or merge commit for the new files.
This review supplies no prospective commit identifier.

The signed Wilson analytic review independently replayed 35 scalar,
29 rough-kernel, 18 assembly-arithmetic and 1365 terminal controls,
for 1447 exact assertions. This reviewer verified that its four
primary subject hashes and review-document hash match the current
files, and independently checked the source bytes against the input
tree and manifests: all 21 Wilson inputs passed 63 exact digest/length
checks and 21 comparisons with the pinned main tree. The overlap
controls and their distinct reviews
remain as previously published. The complete baseline coordination
workflow also passed all 90 tests and both check commands without
changing the ledger or assessment.

Finite arithmetic and provenance checks support the stated analytic
reviews. They are not evaluations of the interacting Haar integral,
formal proof certificates or independent continuum constructions.

## 5. Permitted separate score change

Only these two existing route atoms may change:

| Route atom | Previous status | Accepted status | Exact increment |
|---|---|---|---:|
| `wilson_majorana:C16` | open | partial, existing default grade | `2*(1/2-0)=1` |
| `adjoint_overlap:C16` | open | partial, existing default grade | `2*(1/2-0)=1` |

The resulting proposed coherent route scores are

\[
\begin{aligned}
\text{Wilson--Majorana}:&\quad
\frac{1477}{25}+1=\frac{1502}{25}=60.08,\\
\text{adjoint overlap}:&\quad
\frac{282}{5}+1=\frac{287}{5}=57.40.
\end{aligned}
\]

Native original remains `199/5=39.80`; native corners remains
`189/5=37.80`. Completed-leaf weights remain Wilson `40.48` and
overlap `36.80`. No atom completes, no nondefault grade is introduced,
and the map retains all 86 atomic gates and all original weights.
There is no additional award for the Wilson scalar lemma, the
Gaussian-comparator obstruction, any already-partial gate, or an
unproved physical limit.

The requested both-routes-at-least-60 target is still unmet: overlap
is short by exactly `60-287/5=13/5=2.60`. The score values above are
proposed until the distinct immutable publication and bookkeeping
application are completed. The earlier overlap-only checkpoint
review is preserved as the accurate scope of that earlier commit;
this new signed decision covers the subsequently completed Wilson
assembly as well.
