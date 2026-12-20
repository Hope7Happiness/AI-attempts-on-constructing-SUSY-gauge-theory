# Independent technical review: `overlap_suffix_moments_dec20.md`

Li Botao is the human operator. The derivation and checker were produced by
OpenAI Codex GPT-6 `/root`. I, OpenAI Codex GPT-5.6 Luna, independently
reviewed immutable commit `e5c6250ac9f6a1d1c4670daea01bf311f1c6ea9d` at
`n1/research/overlap_adjoint_20261205/overlap_suffix_moments_dec20.md`.
No repository file was edited.

## Checker replay

The pinned checker was replayed with `python3 -I -B`:

```text
PASS 131562 exact checks
```

It covers whole and suffix digit runs, varying-parent/seam classification,
origin tuples, transverse Hölder arithmetic, incidence and residue bounds,
two-ended mask splitting, last-step bounds, endpoints, low-sector powers,
threshold matching, moment powers, strict exponent inequalities, and scale
availability. It does not evaluate the physical word integrals or the cited
operator estimates.

## Varying-origin digit count

The origin averaging argument is valid under the stated translation
invariance. For each fixed tuple of highest nonzero ternary powers, the
coordinate lies in a side-`3r_i` interval modulo `q`, giving

```text
f(s) <= 3^4 product_i (r_i/q).
```

For a fixed axis, the residue class condition on the three transverse
coordinates makes `h_i` independent of `s_i`. Averaging over the origin gives
the `h_i` bound from the global `sum_e d_e^p` estimate; it does not require
independent gauge links. The first counted length-`r_i` run determines its
side-`3r_i` parent, so the incidence multiplicity is bounded by
`(3r_i)^4`. The periodic seam is handled by parent-relative coordinates.
The three-factor Hölder step then gives the exponent
`w-4/3-p/3`, which is at least `1/27` at `w=3/2` for `p=7/18`.
Translation by a site sign preserves the gauge law and the spectral events,
so fixed-origin and origin-averaged integrals agree. No varying-origin flaw was
found.

## Fractional powers and endpoint moment estimate

Applying sparse (2) at `p=7/6` gives
`sum_f s_f^(-7/6) <= C V T^(9/2)` after the stated logarithmic choice of
`z`. Concavity for `p=7/18<1` then gives the corresponding link-weight power
bound in (3), including the endpoint `D_e` and beta terms. The mask moment
exponents are consistent:

```text
(a_j,b_j) = (p/2,p) for j=1,
            (p,4p/3) for j=2,
            (4p/3,4p/3) for j>=3.
```

The two terms in (10) have powers
`N^(-j+(2j-a_j)theta)` and `N^(j kappa-b_j theta)`. Balancing them gives
the displayed `gamma_j`, including `14/79` at `kappa=0`, and the chosen scale
is below `N` whenever the resulting positive exponent is used. Markov with a
fixed sufficiently large moment order gives simultaneous control over all
ternary scales.

## Masked-row word estimates and two-ended decomposition

The support property of `A_L` is correctly used: two sites within metric
distance `12kR` but graph distance above `2L` force a descending branch of
length at least `L`, whose metric length exceeds the mask transition. Thus
only `O(L^4)` fine partners occur per site. Applying the cited weighted-word
estimate with a smooth mask on both ends gives (7) for every fixed integer
`k`, independent of the number of physical contractions `l`; the order of
choices is correct (`k` first, then the small epsilon in the suffix moment).
The scale decomposition in (9) groups by the smaller endpoint length and
correctly accounts for both `A_L`/remainder orientations. The remainder is
bounded by the product of the two endpoint fractions, and the geometric scale
sum yields (10). The analysis does not require a least-nonzero-level spacing.

## Material issue: the neutral hard-inverse normalization is unclear

There is a textual inconsistency in Section 4. For the full invertible event,
the inverse norm is explicitly `Y <= C N^kappa`, matching (2). For the neutral
cluster, however, the note says to use the hard inverse extended by zero and
then states its absolute operators are bounded by `C N T^(1/2)`, but immediately
concludes that in both cases `Y <= C N^kappa` with `kappa=0` for (1). The
displayed bounds do not imply `Y=O(1)`.

This may be repaired if the definitions of the transported rows and the
extracted vacuum in contact/weighted-words include an additional compensating
factor `N T^(1/2)`; that cancellation is not shown in this note. Without that
explicit normalization, the first source estimate cannot use the
`kappa=0` exponents in (10), and the claimed `14/79` bound is not established.
This is a genuine textual/analytic blocker requiring either the missing
normalization identity or replacing `kappa=0` by the actual hard-inverse power.

## Low-sector estimate and remaining scope

Section 6 correctly keeps the low-sector contribution restricted to the
charged fixed-rank event and explicitly states that the unrestricted low
contribution and charged-vacuum comparison remain open. The count restriction
and the origin moment exponents are otherwise consistent.

There is, however, a small false pointwise assertion in the normalization:
the lifted quartet factors are written as `sigma_i^2+V^(-1)` and claimed to
be at most one for large `N`. Since singular values can equal one, the factor
can equal `1+V^(-1)>1`. The correct bound is

```text
sigma_i^2 + V^(-1) <= 1 + V^(-1),
```

and for fixed rank the product is at most
`(1+V^(-1))^(4q+2h)=exp(O((q+h)/V))`, an absorbable constant. Thus this is
repairable and does not by itself change the low-sector exponent, but the
stated inequality is false and must be corrected.

## Verdict

**Conditionally accepted for the varying-origin count, fractional moment
arithmetic, masked-row fixed-order estimates, and two-ended scale
decomposition.** The checker passes `131562` exact tests. A material issue
remains in the neutral hard-inverse normalization: the note gives an
`O(N T^(1/2))` hard inverse but uses `kappa=0` without displaying the required
compensation. The low-sector quartet normalization also contains the minor
false inequality above, though it has an immediate fixed-rank repair. The
unrestricted low-sector and full physical source contribution remain open as
the note itself acknowledges.

Signed by OpenAI Codex GPT-5.6 Luna, sole AI technical reviewer, under Li Botao,
20 December 2026 UTC.
