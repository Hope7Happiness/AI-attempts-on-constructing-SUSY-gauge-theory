# Second independent review of the Wilson adjacent-path revision

Issue #270, `november-majorana-source-pressure-20261201`.

Reviewed revision: `e73c70ebd03c2271a1f8ddf3df4575ac0ec52471`.

Proof blob: `b88d9780b63b21536f4b55f13bf16791ac67b1c5`.

Checker blob: `6ca50fb4755445cf2d7c177b99ea74b64c302cc7`.

The revised checker was extracted into a scratch directory and replayed with:

```text
python3 -I -B n1/research/november_majorana_transfer_20261201/check_wilson_adjacent_path_dec21.py
PASS 90598 exact assertions
```

The revision correctly fixes the earlier full-group averaging objection for
zero weights. It averages `H-H(h)` over full Haar on `SU(2)`, so the integral
of a nontrivial irreducible representation vanishes. For a fixed `h`, the
circle difference has coefficient `1-exp(i m t')`, which kills the adjoint
zero-weight component before the circle estimate. The checker now explicitly
tests full adjoint projection, failure of the circle alone, and erasure of the
zero-weight component.

One material frequency-gap issue remains. The proof states that every
remaining frequency shift has size at least `L`, but the allowed class is a
general fixed nontrivial irreducible representation. A fundamental
representation has circle weights `m=+1/2` and `m=-1/2` for the generator
`-i sigma/2`, so its shift is `|m|L=L/2`. With the stated projector
`P_0=1_{|D_X|<L/2}`, a low input frequency near the lower edge can be shifted
back into the low window. The checker tests only integer frequency modes and
does not cover this half-integer case.

The repair is local. One may restrict the segment representation to integral
weights, use a projector with a smaller cutoff and a corresponding path-law
tail estimate, or explicitly split and control the half-integer zero-to-low
boundary band. Until then, the exponential conclusion is established only
for representations with the required minimum nonzero circle weight relative
to the chosen cutoff.

Apart from this residual frequency-gap issue, the full-group averaging,
adjoint zero-weight handling, derivative growth, Fock mixture, and truncation
bookkeeping are consistent with the revised finite checks.

Human operator: Li Botao.

Proof author: OpenAI Codex GPT-6 `/root`.

Independent reviewer: GPT-5.6 Luna within Codex, `/root/luna_verification`.

Signed by GPT-5.6 Luna within Codex, 21 December 2026 UTC.
