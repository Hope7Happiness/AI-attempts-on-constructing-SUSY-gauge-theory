# Independent AI review of the complete compact inverse and source atoms

**24 November 2026. Human operator: Li Botao. Reviewer: ChatGPT,
GPT-6 Astra Pro, hierarchical-source/extraction agent.**
The author is the separately tasked compact agent. This is an AI scope
review, not external human refereeing or formal verification.

## Reviewed claims

- [`global_compact_inverse_logarithm.md`](../compact/global_compact_inverse_logarithm.md).
- [`global_compact_sources_and_surgery.md`](../compact/global_compact_sources_and_surgery.md).

**Verdict: the stated bare lifted Wilson compact-atom and same-exterior
claims pass this independent review.** The conclusion is before compact
gauge integration and on the stated signed bare-mass interval. Neither
file establishes post-gauge connected correlations or a later-scale
all-compact reference gap.

## Checks affecting the proof

1. The simultaneous complex perturbation uses the complete Wilson and
   forest paths. At `rho=1/(4096M)`, `sqrt(3)rho<1/(1024M)`, so the
   previously proved perturbation bound gives `Re L>=1/(2M)` and
   `||L||<10`. The hopping estimate counts each paired spin term with
   operator norm one, rather than summing two norms that already act on
   orthogonal spin eigenspaces.
2. With `lambda=2H^2/c`, the actual squared contraction upper bound is
   `1-3c^2/(4H^2)`, which is below the declared `q^2=1-c^2/(4H^2)`.
   This estimate holds in every simultaneous compact-centered complex
   polydisc. Keeping each full power intact before localizing it preserves
   the required operator cancellation.
3. The number of individually bounded endpoint blocks is
   `(32n+1)^4`. This fourth power correctly pays for taking separate
   compact suprema. A common-center Hilbert row estimate with a second
   power would not prove the displayed stronger norm.
4. The fixed boxes through `N` contain every actual background link of
   the polynomial, not only its endpoint range. The larger column box
   has at most `(64N+3)^4` sites and at most twelve link-component
   coordinates per site. Hence `(1-s/rho)^(-D_N)<2` under the stated
   radius, and the support weight is at most `4/3`.
5. The exact geometric sums give `row(S^N)<=1/12`,
   `row(G)<=(12/11)(8/3)B_16`, and the rooted factor
   `sum_(k>=0)(k+1)12^(-k)=(12/11)^2`. All long chains and quotient
   windings remain in the convergent inverse. No truncated physical
   operator is substituted for `L`.
6. The grouped logarithm counts every positive power exactly once.
   Its singleton constant costs `12e^a|log lambda|`, including the
   support weight. The trace costs twelve complete internal dimensions.
   The accretive interpolation from the identity fixes the absolute
   logarithm and the full oriented Pfaffian, not just its derivative.
   Taking real scalar atoms preserves their total and their compact
   coefficient bounds.
7. A changed link can affect only atoms whose declared support contains
   its tail. Two changes can affect an alternating difference only when
   a connected support contains both tails. The factors `2|I|` and
   `4 min(|I|,|J|) exp[-a(dist+1)]` therefore follow from the actual
   rooted norm without exterior-volume factors.
8. In the source file, the complete cell average has block row, column
   and rooted bound `9e^(81a)`. The product rule supplies the two extra
   `row(G)` terms in `root(QGQ^dagger)`. The factors 144 and 72
   conservatively convert each full twelve-by-twelve block to its
   canonical exterior coefficients. The source endpoint orbit matrices
   add `e^(3s)` or `e^(6s)` and are still integrated over their actual
   eighty independent Haar variables per cell.
9. The complete source ratio is an invertible exterior exponential with
   positive fine scalar body. Its existence does not require an inverse
   of the retained Dirac matrix. Every contact and saturation coefficient
   survives, including on its zero modes. The same-exterior ratio bound
   retains its exterior-dependent reference factor under any subsequent
   expectation.

## Exact scope boundary

These deterministic statements provide complete local coefficient
functions of the compact background and their changes. Their fine
Pfaffian is not the full physical source-free gauge weight after retained
integration. A marginal excursion bound can be multiplied by the
same-exterior source envelope, but the result is not yet a connected
polymer representation or a gauge-cumulant estimate.

The files correctly state these limitations. They can supply actual
compact covariance atoms to the complete non-Gaussian fine-fermion
theorem in this extraction packet. They cannot by themselves award
C07, C12, C13, C14 or C15.

This review used direct inspection of the proofs and their cited
finite-polynomial and fine-gap inputs. No new numerical experiment was
needed or claimed; all reviewed bounds are analytic and include every
compatible finite torus.
