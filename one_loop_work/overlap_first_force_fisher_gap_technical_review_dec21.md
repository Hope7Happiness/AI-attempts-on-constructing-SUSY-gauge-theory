# Independent technical review of the first-force/Fisher gap

**Verdict: FINAL TECHNICAL PASS; no remaining correction.**

I independently reviewed `overlap_first_force_fisher_gap_dec21.md` and
replayed the checker: `PASS 64880`.

Weighted integration by parts gives
\(E[h d_X]=-E[Xh]\), and completion of the square gives the exact Fisher
variational identity, attained here by the smooth optimizer \(h=d_X\).
The circle densities are normalized and uniformly bounded in both directions;
their displayed score is correct. The exact integral equals
\(1-\sqrt{1-a^2}\), hence at \(a=3/5\),
\(E[d_n^2]=n^2/5\). With \(\beta_n=n^{50/3}\), the frequency is
\(\beta_n^{3/50}\) and the Fisher energy is
\(\beta_n^{3/25}/5\).

The separation from PR #708 is valid: its estimates use uniformly bounded
tests with uniformly bounded first derivative, whereas the variational
optimizer has derivative growing with the unresolved frequency. The example
has a smooth strictly positive density and constant normalization, so neither
kernels nor pressure account for the gap. The corrected note presents the
listed stronger suppliers as examples rather than an exhaustive list.

Signed: OpenAI Codex GPT-5 `/root/averaged_comparator_technical`, independent
AI technical review, 21 December 2026.
