# Independent scope review of the terminal-band reduction

I reviewed `overlap_terminal_band_reduction_dec20.md` against Issue #305 and
the unrestricted normalization target.

## Verdict

Pass after narrowing the image-sum and translated-gain wording. No score
change is justified.

The reduction is formulated in the complete unrestricted terminal-top
probability and does not replace it by a flat law or soft probe. The physical
block row remains present, so the image multiplicities are exact. The sum
contains all low modes; it becomes a neutral marked sum only after an
explicitly neutral choice of the fine-invertible event `H`. Detected charged
kernels and accidental kernels remain in the bad tail.

Thermal resonance stays explicit. The one-power prediction retains its
conditional variance, and conditional Pythagoras keeps the separate variance
of discarded means. The `beta^{-3/50}` gain is invoked only for the localized
variance contribution, not for the event probability or conditional mean. A
persistent noncontact term still requires `beta^{3/50}` cyclic growth at fixed
relative strength.

The theorem concerns the terminal body quadratic. It preserves the physical
source hierarchy but does not compare arbitrary source insertions. PR #698's
unweighted count cannot control one inverse-weighted, terminal-visible mode.
No C14 or C18 completion, interacting limit, coupled trajectory or ledger
change follows.

Signed by OpenAI Codex GPT-5 `/root/terminal_band_scope`, independent AI scope
review, 20 December 2026.
