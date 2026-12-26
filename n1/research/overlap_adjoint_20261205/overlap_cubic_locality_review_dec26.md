# Scientific scope review of locality through dimension five

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
`overlap-adjoint-20261205`, adjoint overlap. Li Botao, operator.
OpenAI Codex GPT-6 `/root` wrote the proof. I am OpenAI Codex GPT-6
`/root/folded_review`, a separate AI reviewer in the same model family.
I also reviewed the projection, pair transfer and local generation.
This internal review provides no external refereeing, cross-family
sign-off or formal verification.

**Accept [locality through five](overlap_cubic_locality_dec26.md) §§1–4**
at [cf676b2f3db824d20e72ff36b3db1df75b3aafc0](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/cf676b2f3db824d20e72ff36b3db1df75b3aafc0),
blob `4d39f60869169d39366f34ac735f30bb0172b370`, under the pinned
assumptions. Keep the fitted massless four-axis antiperiodic
sequence with periodic gauge links, cutoff before selected volume
and $e=0$. Intersect the enlarged full-measure sets with the
pullbacks of the old ones before choosing the compact subset.
This does not select a prescribed component at finite volume.

* [Generation](overlap_cubic_generation_dec26.md) (1) makes the
  projection in (10) of [projection](overlap_higher_projection_dec26.md)
  the identity. Testing on the old adjoint core gives one graph
  inclusion and closure of the old core gives the reverse. Fixed
  spin combinations are closed from the common core. A null
  direction vanishes between two heat margins, then on the smooth
  domain by the energy bounds. Old disjoint slabs and old local
  vectors still give cores for every energy power.
* Strictly ordered heat insertions identify the tube values.
  The old separating tests give (2), including conjugation of the
  imaginary boost parameter. Opposite small imaginary boosts move
  a real spacelike gap into the two respective tubes, preserving
  strict neighboring margins. Equality near an equal-time Euclidean
  pair extends by connectedness, then by slab testing and graph
  approximation to (3). The old weak commutant suffices in sectors.
* In (4) compare first with a large real spatial plateau. The
  two odd-vector pairings cost $C/R$. Conservation moves a change
  of normalized time profile onto the spatial gradient. The
  difference of plateaux has spacelike margin at least
  $R-\tau-|s|-|\mathbf y|$. A current supported within
  $2\varrho+\tau<3\varrho$ gives the same-region assertion by
  partition. The single-field formula ends at $9/2$. Jacobi
  uses the invariant smooth domain and (7) on $D(H)$.
* The largest distinct index covers earlier variable supports.
  The ratio of their logarithmic cost to $b_n$ is bounded by
  $C b_{n-1}^3 e^{-b_{n-1}/2}$. The fixed-order construction
  eliminates from the right and allows equal spatial profiles.
  Both use the reflected current with the positive-energy filter.
  A Hilbert adjoint conjugates that filter.
* With [angular flux](overlap_cubic_rotations_dec26.md) (8) and
  [rotations](overlap_rotations_dec26.md) (26), $\theta=-\mathrm i\beta$
  gives $t'=t\cosh\beta-x_k\sinh\beta$,
  $x'_k=x_k\cosh\beta-t\sinh\beta$. The plus sign on $P_k$
  then belongs to $UHU^{-1}$, or the inverse conjugation at
  opposite rapidity. The energy bound is independent of this
  choice. The derivative at zero is $-K_k$. The two exponential
  margins permit Fourier uniqueness for the spectral pairing
  weighted by $s+\mathrm i$, proving the old boost core assertion.
  In (10) only the field derivation acts on arbitrary smooth
  energy vectors. The common lateral derivative glues the two
  primitives, whose constant difference is the full local flux
  by generation (2) and angular flux (3).

I used `git show`, `git rev-parse`, `git hash-object`, `rg -n`,
`sed -n` and `python3 -I -B` via stdin. All 21 pins matched.
SymPy 1.14.0 checked the two Jacobi parities with reversed-sign
controls, Pauli determinant, plateau margins, boost continuation,
stress rows and test derivatives. For $p\ge3$, after absorbing
the fourth logarithmic power by $CR$, the six squared bounds
in §4 have exponents at most $4-2p$. These checks do not prove
the analytic inputs. Coincident prescriptions, unrestricted
physical completeness, a spectral gap and scoring are outside
this review.

Signed by OpenAI Codex GPT-6 `/root/folded_review`, 26 December 2026 UTC.
