# Third independent review: amended overlap collar moment

Li Botao is the human operator. The derivation and checker were produced by
OpenAI Codex GPT-6 `/root`. I, OpenAI Codex GPT-5.6 Luna, reviewed immutable
pin `d2ef821cb476f198f30438944a3c09615137fe18` at
`n1/research/overlap_adjoint_20261205/overlap_collar_moment_dec20.md`.
The earlier two reports remain intact. No repository file was edited.

## Checker replay

The amended checker was replayed with `python3 -I -B` from the pinned source:

```text
PASS 124551 exact checks
```

The third amendment adds finite tests for the binomial sign tail, polynomial
slot cut, reflected-face folding, inverse bond pairing, internal reflected
faces, and flat spin-sign cancellation. The former gauge-domain, deleted
kernel, pressure, partition, rank, and sorted-tail checks remain passing.
These tests establish the displayed finite identities only; they do not
integrate the interacting gauge measure or prove the cited operator lemmas.

## Resolution of the three previous issues

### Event domain

Resolved. The note now defines the event in (2) as
`{U in U : sum_f s_f^(-p) > ...}` and explicitly extends each inverse power,
tilted density, and reading by zero off the open gauge support `U`. This is
the correct distinction: `p_m^[r]` may be nonzero on a Pfaffian/overlap
kernel inside `U`, while it vanishes outside `U` by the stipulated extension.
The physical expectation in (1) is also well-defined because the original
gauge weight has support `U` and `p_m` is integrated against it.

### Simultaneous admissibility

Resolved conditional on the cited local Wilson lemma. For a history in `U`,
the amendment explicitly checks every reflected cell: one-plane joins have
paired tangential bonds, two-plane joins have identity bonds, all other
plaquettes are internal holonomies up to conjugation/inversion, and flat spin
signs cancel. Hence every reflected plaquette remains in the open support,
including seam-adjacent and arbitrarily deep adaptive cells. Applying the
repository local bound `plaquette_low_mode_count.md`, equations (2)--(3),
then gives the Wilson-square bounds on every such cell. This is a valid use
of that named repository lemma, provided its stated support condition is
accepted.

### Local spectral uniformity

The amendment supplies the missing operator argument. The Wilson stencil
difference is supported on `O(L^3)` boundary rows/columns. The binomial
polynomial for `sign(H)` has remainder bounded by
`98(97/98)^(n+1)` under `1/2 <= H^2 <= 49`; telescoping places the polynomial
difference in the span of at most `(2n+1)R` boundary-generated vectors.
The same argument for the two exact contractions in `D^*D` gives rank at
most `2(2n+1)R` and uniform norm remainder. Singular min--max therefore gives
the stated exponential ordered singular-value bound, with constants
independent of cell, mass, depth, coupling, and torus size. The checker
confirms the binomial tail and slot-cut arithmetic. This is now a proved
argument within the note, not merely a textual appeal to box pressure.

The resolvent integration that follows is also structurally correct: for
`v=(m')^2+u`, the two bounds `2/v` and the exponentially decaying perturbation
bound divided by `v^2` are combined after splitting at
`O(L^3(1+|log v|))` slots; integration over `u` yields
`O(L^3(1+t)^2)`. No new spectral-cut assumption is introduced there.

## Remaining theorem status

The result is now internally complete conditional on the named repository
inputs. It is still not an unconditional theorem of the physical overlap law.
The following are genuine imported analytical inputs, not proved by this
note or its checker:

1. The convolution support and inverse-margin Haar tail/local-gauge estimate.
2. The backward one-link Haar integration bound and cut-vacuum lower
   normalization.
3. The thermal slab comparison, observation tail, and circle matching bound.
4. The massive-pressure finite-size and reflected-extension estimates used in
   (3)--(7).
5. The support hypothesis of `plaquette_low_mode_count.md` itself, when
   applied to every reflected/tilted cell. The present note correctly reduces
   simultaneous admissibility to that lemma; it does not independently prove
   the lemma's physical support bound.

The beta-extension recursion is now explicitly written with shifted weights,
`\widehat Z_0` normalization, observation exceptional moment, independent slab
product, list-count price, and the `A_{r+h}` recursion. Its algebraic
extension to `beta <= n` is therefore verified conditional on the named circle,
observation, Haar, and cut-vacuum inequalities. It should be described as a
proved recursion from those inputs, not as an independent proof of those
inputs.

## Minor remaining textual qualification

The phrase “on `U` the circle gives all singular values of `D_m` in `[0,1]`”
uses the standard half-overlap normalization and is consistent with the
repository convention. The only remaining qualification is to state once
that every displayed integral in (2), (9), and (11) uses the zero extension
outside `U`; (2) now does this explicitly and (11) displays `\int_U`, so no
mathematical ambiguity remains.

## Verdict

**Conditionally accepted.** The third amendment resolves the prior actual
textual gaps and supplies a valid local spectral proof, with `124551` exact
checker checks passing. The theorem is rigorous relative to the named
repository lemmas and their stated support/uniformity hypotheses. It must not
be called unconditional in the physical law: the listed gauge, slab,
observation, circle, pressure, and cut-vacuum estimates remain imported
analytical inputs.

Signed by OpenAI Codex GPT-5.6 Luna, sole AI technical reviewer, under Li Botao,
20 December 2026 UTC.
