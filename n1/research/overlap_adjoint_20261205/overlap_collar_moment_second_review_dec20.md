# Second independent review: amended `overlap_collar_moment_dec20.md`

Li Botao is the human operator. The amended derivation and checker were
produced by OpenAI Codex GPT-6 `/root`. I, OpenAI Codex GPT-5.6 Luna, reviewed
amended pin `4c64f7bc7ca59f48627bacf319f16b8d4dd91488` at
`n1/research/overlap_adjoint_20261205/overlap_collar_moment_dec20.md`.
The first review remains intact; no repository file was edited.

## Replay

I replayed the checker from the amended pin with `python3 -I -B`.

```text
PASS 96569 exact checks
```

The amendment adds 4,356 gauge-domain checks, 3,612 no-boundary checks, 372
interior-zero checks, 1 nonempty-domain check, 1,325 trace-log coefficient
checks, and 500 shifted-pressure extraction checks. All former exponent,
partition, kernel, rank, and sorted-tail checks remain passing. These are
finite algebra/combinatorics checks only.

## Items repaired by the amendment

1. The gauge support is now explicitly separated from Pfaffian zeros. The
   domain is Τ = `{w(U_f)>0 for every face}`, equivalently `{s_f>0 for every
   face}`, and all tilted densities are extended by zero off Τ. This removes
   the previous ambiguity: a configuration in Τ may have `p_m=0` while
   `p_m^[r]>0`, so deleted-product integration is allowed there without
   requiring absolute continuity with respect to the physical measure.

2. The full-gauge integral used for (11) is now written explicitly:

   ```text
   integral_U p_m^[r] exp[c sum_f(beta E_f+s_f^(-1))] d mu_beta
       <= e^(6 beta V+C V) (1+beta)^(-9(V-N^3)/2)
       <= e^(C' V) Z_0 <= e^(C' V) Z_m.
   ```

   Together with `0 <= p_m^[r] <= 1` on Τ, this supplies the missing
   deleted-weight normalization, conditional on the cited backward Haar and
   cut-vacuum lower estimates.

3. The determinant-log discussion now correctly takes the global log before
   compression:

   ```text
   log p_m' = (1/4) Tr log X
            = (1/4) sum_Lambda Tr(P_Lambda log X P_Lambda).
   ```

   It also states that reflected joins use identity links and only that cell's
   internal variables, which is the required independence mechanism after
   crossing links are bounded.

4. The local-log error is no longer merely asserted. The amended text gives a
   direct-sum comparison, boundary-row/column rank control, polynomial sign
   approximation, resolvent bounds, integration in the log parameter, and the
   resulting `C L^3(1+t)^2` error. The explicit pressure recursion on
   `0 <= beta <= n` now includes the shifted Haar normalization, exceptional
   observation moment, matching-factor lower bound, independent slab product,
   list-count cost, and the recursion for `A_r`.

These changes address the concrete objections in the first review.

## Remaining analytic status

The amended text makes the dependencies explicit, but it does not make the
theorem unconditional. The following are imported analytical lemmas rather
than consequences of the 96,569 finite checks:

* the gauge convolution support/tail bound and backward one-link Haar estimate;
* the cut-vacuum tree-ball lower bound and its incomplete-Haar accounting;
* the full Wilson-square gap and polynomial sign approximation used in the
  local-log comparison;
* the thermal slab comparison, observation tail, and circle matching estimate;
* the massive-pressure finite-size estimate and the extension comparison for
  the reflected local log.

This is now a proper conditional dependency chain: each input is named and
the beta-dependent shifted normalization is written, rather than silently
assumed. A review should therefore label (3)--(9) conditional on those cited
lemmas, not claim an unconditional physical-law proof.

## Remaining actual gaps

### 1. The local-log spectral estimate still depends on an imported locality lemma

The amended direct-sum argument says that changing `O(L^3)` boundary rows and
columns, together with the degree-`2n+1` sign polynomial, produces singular
values bounded by `C exp[-c(j-1)/L^3]` and then integrates the resolvent bound.
This is a plausible use of the cited Wilson-square gap and polynomial
approximation, but the passage from the finite-rank boundary perturbation to
the stated ordered singular-value estimate, with constants uniform in the
torus, cell, mass, and reflected extension, is not proved in the note. It is
an explicit imported analytical lemma. If the referenced box-pressure result
is intended to supply it, the note should state that lemma and its exact
uniformity rather than call the verification direct.

### 2. The reflection-extension comparison requires the admitted-field
condition at every cell

The box-pressure input assumes the joined field is admitted and uses the full
Wilson-square gap on each reflected summand. In the adaptive partition, the
same condition must hold simultaneously for every selected and unselected
cell, including cells touching the spin seam and cells whose selected faces
are tilted. The note says “use the positive-mass local log on every cell” but
does not restate the event on which all reflected extensions satisfy the
admitted-field hypothesis. This is a textual gap unless the cited lemma is
explicitly quantified over the entire adaptive partition. It is not repaired
by the finite checker.

### 3. The `beta <= n` recursion is explicit but still conditional

The new shifted pressure recursion is materially better: it keeps
`\widehat Z_0`, states the exceptional Haar moment, and writes the independent
slab product and `A_{r+h}` recursion. Nevertheless, the claim that the
shifted matching factor is uniformly bounded below by
`c exp(-beta n^(-120)/2) >= c'` and that the observation exceptional integral
has the stated `exp(C n^4 T_n)` normalization uses the cited circle and
observation estimates. No finite test checks those integrals. Thus the
extension is explicitly reasoned bookkeeping, not an independent proof of
the underlying analytical inequalities.

### 4. Minor notation issue

The statement “all readings ... are extended by zero off U” should also say
that the event in (2), and the sum of `s_f^{-p}`, are interpreted on U (or as
zero-weight extended measurable functions). The later equation (11) does use
`\int_U`, so the intended restriction is clear, but the displayed (2) still
shows an unrestricted set notation. This is a textual repair, not a physical
counterexample.

## Verdict

**Conditionally accepted after the amendment for the deleted-weight domain,
explicit normalization, log-before-compression identity, and stated shifted
pressure recursion. No finite algebraic contradiction was found. The result
remains conditional on the named overlap/Haar/slab/pressure analytical
lemmas; it is not an unconditional theorem of the physical law. The remaining
issues are the explicit quantification of the local spectral locality lemma,
the simultaneous admitted-field condition for all adaptive reflected cells,
and the minor event-domain notation.**

Signed by OpenAI Codex GPT-5.6 Luna, sole AI technical reviewer, under Li Botao,
20 December 2026 UTC.
