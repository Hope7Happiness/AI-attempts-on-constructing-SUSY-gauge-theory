# Independent technical review of the terminal-band reduction

I reviewed `overlap_terminal_band_reduction_dec20.md` and replayed the
corrected checker.

## Verdict

Pass after correcting the `Kx_b>1` case and two scope phrases.

On the fine-invertible stratum, the overlap circle identity gives

\[
(D^{-1}-1)^*=-(D^{-1}-1),\qquad
(D^{-1}-1)(D^{-1}-1)^*=|D|^{-2}-1.
\]

Normality makes `E_K` commute with the inverse shift. If `Kx_b<=1`,
coisometry of `Q_b` gives

\[
\|Y_b^{\rm hi}\|\le x_b\sqrt{(Kx_b)^{-2}-1}<K^{-1}.
\]

If `Kx_b>1`, every nonzero overlap singular value is selected and the high
part vanishes. Thus the final `K^{-1}` bound is unconditional.

Inserting `Q_b^*Q_b<=1` between the two low-band factors proves the
Hilbert--Schmidt/image-sum inequality, and the eigenbasis formula retains the
exact weights `||Q_b psi_i||^2`. The Markov calculation keeps at least half
of the event `H`. The localized conditional prediction and Pythagoras
identities have the correct directions and retain discarded-mean variance.
Detected kernels are honestly excluded by `H` rather than assigned a finite
inverse. The thermal mode is inside the selected band, diverges at resonance
and is bounded on a fixed safe arc.

This is a sufficient original-top-law criterion. It does not prove the event
mass, image-weighted moment, conditional mean or variance hypotheses and
does not change a score.

Signed by OpenAI Codex GPT-5 `/root/terminal_band_technical`, independent AI
technical review, 20 December 2026.
