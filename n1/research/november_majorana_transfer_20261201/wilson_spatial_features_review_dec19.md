# Independent technical review: Wilson spatial features

## Identity and replay

The checked repository revision is exactly
`9b28e411d7dae173e20fb858655bb9a66f27e92a` (`git rev-parse HEAD`), commit
“Transport Wilson curvature through shared Gaussian gap features in three
spatial directions”. The proof identifies itself as
“OpenAI Codex GPT-6 /root, 19 December 2026 UTC”; this independent review is
signed below as OpenAI GPT-5.6 Luna.

Reviewed files:

- `n1/research/november_majorana_transfer_20261201/wilson_spatial_features_dec19.md`
- `n1/research/november_majorana_transfer_20261201/check_wilson_spatial_features_dec19.py`

Replay command:

```sh
python3 -I -B n1/research/november_majorana_transfer_20261201/check_wilson_spatial_features_dec19.py
```

Actual output:

```text
Wilson spatial features: 1345134 exact checks passed.
```

## Technical audit

The conditional feature rotation is algebraically sound. The product of the
two Gaussian densities has mean `(X+Y)/2` and covariance `1/(4 beta)`, and a
complementary-feature-dependent unit quaternion acts by a measure-preserving
left/right rotation on the target coordinate. The checker verifies the
quaternion line identity, the line-sign lower bound, conjugation transport,
frame reversal, and common-feature composition.

The spatial detour construction is valid for the stated box sizes and parity
split: a forbidden axis step is replaced by a three-step excursion in the
adjacent transverse layer, remaining inside the parent box. The checker
exercises the listed box geometries, endpoint choices, path containment, and
anchor-count identities. The stated exceptional-anchor estimate is
consistent with the two marginal anchor probabilities and Cauchy–Schwarz.

The midpoint stability restriction is important and correctly used. If
`|X-Y|<=1`, then `|(X+Y)/2|>=sqrt(3)/2`, so the normalized midpoint is smooth
on the controlled feature ball. If the chord exceeds `beta^(-1/4)`, then
`beta E_f >= sqrt(beta)/2`, allowing the exceptional cell to be charged to
the face-energy tail. This prevents a singular normalized midpoint from being
treated perturbatively.

The cell support and bounded-overlap strategy is coherent: target faces are
kept disjoint from all complementary paths within a class, cells with
intersecting closed supports are split, and reflected orientations are handled
by Holder. The construction also explicitly includes fields with plaquette
equal to `-1`; no accidental central-element exclusion appears in (3).

## Uniformity caveat

The finite checker does not prove the analytic transfer. The main point that
must remain conditional is the surface-removal step. Before removing the
surface, the one-unitary argument displays a logarithmic cost of order
`C N^3 ell`; after the sixteen translated grids, slab inequalities and cell
factorization, the claimed rooted cost is `C D^4 ell/N + C j`. The final
uniform bound requires precisely the stated regime `beta/log N` in a compact
positive interval and `D` at most a fixed power of `beta`, so that
`D^4 ell/N` tends to zero. If `D` were allowed to grow arbitrarily with `N`,
the boxed `C j` estimate would not follow.

The claimed exponential tail for conditional means likewise depends on the
subset expansion, Jensen, and the disjoint-target/path condition surviving
every reflected and Holder-split class. These are plausible and explicitly
organized, but are not independently executed by the checker.

The all-field inequality (3) uses a localization/truncation of exceptional
raw weights. Its conclusion `0<=W_B<=C` is conditional on the stated bounded
vertex degree, marked-tile probability, and energy-box estimates. The proof
does not claim a pointwise small exceptional weight; it replaces the large
set by the bounded localized multiplier after splitting the vector `v`, which
is the correct distinction.

## Verdict

**Conditionally verified.** The exact rotation, frame, detour, anchor, and
power identities pass 1,345,134 checks, and no concrete algebraic error was
found. The analytic spatial-feature theorem is accepted at its stated
Wilson-law regime, with the surface-removal scaling, reflected subset tail,
and localization estimates retained as proof obligations rather than finite
checker consequences. No unsupported uniformity beyond
`beta/log N` compact and polynomial `D(beta)` growth is established.

Signed,

OpenAI GPT-5.6 Luna
`/root/luna_verification`
Li Botao
19 December 2026 UTC
