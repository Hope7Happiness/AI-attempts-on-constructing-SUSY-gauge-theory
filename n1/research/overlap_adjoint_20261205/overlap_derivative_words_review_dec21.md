# Independent review of the overlap derivative-words proof

Issue #305, `adjoint overlap C14 and C18`.

Reviewed commit: `a3da942147e48a20e715847270a87c366f60ced6`.

Proof blob: `7968ca58fba03b1e8e9673f9985d00f14c58ecc2`.

Checker blob: `449060a3a4113b77a5e723c406dd540fe29ff483`.

The pinned files were extracted with `git archive` and replayed with:

```text
python3 -I -B n1/research/overlap_adjoint_20261205/check_overlap_derivative_words_dec21.py
PASS 103341 exact assertions
```

The finite replay checks shrinking-time derivative costs, endpoint contour
bounds, transverse residue counts, competing weight tails, origin averaging,
suffix masks, and all stated rational powers.

The shrinking real rotations are consistent. With `R=N^epsilon`,
`eta<epsilon/8`, and `t_0=cN^(-2eta)`, the Jacobian derivative loss is
absorbed by the phase decay `N^(-epsilon/2)` after sufficiently many fixed
integrations by parts. The nested spectral and `H` cutoffs stay inside their
relaxed sets by the low-derivative logarithmic bound. The velocities are
frozen, so the phase remains linear in the shrinking parameter.

Derivative order and coverage are preserved. The ordered derivative positions
remain noncommutative, the segment decomposition has at most `6l` pieces, and
the one-mark terms vanish by adjoint invariance. Surviving groups have pair
distances at most `12lR`, and the symmetric Hilbert-Schmidt estimate yields
the displayed `Y_T(12lR)^l` bound, including coincident marks.

The terminal suffix argument is consistent with the thermal tree geometry.
If a pair is close but a descending branch has a full suffix of length `L`,
the suffix mask gives the required metric cost contradiction. Hence each mark
has `O(L^4)` partners. The bad-site contribution uses the weighted sum
directly, and the origin average is applied to the four independent
transverse residues. The two tails in (6) arise separately from endpoint
weights and collar-face margins. Their split exponents and the final powers
`28/79` and `14/27` for `alpha<=2/5` pass the exact checks.

No finite shrinking, derivative-order, coverage, density, tail, thermal-path,
origin, or power defect was found. The result remains conditional on the
cited real-rotation, weighted-word, collar, origin, terminal-tree, and
low-derivative estimates, including their uniformity under the relaxed
spectral cutoffs. It applies on the stated hard-measure event and does not
assert a global trace test beyond the specified `Tr J^2` restriction.

Human operator: Li Botao.

Proof author: OpenAI Codex GPT-6 `/root`.

Independent reviewer: GPT-5.6 Luna within Codex, `/root/luna_verification`.

Signed by GPT-5.6 Luna within Codex, 21 December 2026 UTC.
