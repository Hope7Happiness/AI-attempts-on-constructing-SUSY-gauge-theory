# Independent technical review of the flat terminal-factor bound

I reviewed `overlap_flat_terminal_factor_dec20.md` and replayed its checker.

## Verdict

Pass. Checker output: `PASS 1009`.

For every flat coarse block except the two charged, zero-spatial-momentum
resonant blocks, a nonzero spatial label gives an alias component at distance
at least `2 pi/N` from `2 pi Z`; a neutral temporal alias is antiperiodic; and
a charged nonzero temporal label has distance at least
`(2 pi-theta)/N>=pi/N` on the full Weyl interval.

In the negative-Wilson-scalar case, the selected component lies within
`pi/2` of zero and

\[
D(p)^*D(p)\ge {\sin^2p_\mu\over4}\ge {1\over N^2}.
\]

In the complementary case `D(p)^*D(p)>=1/2`. Every retained alias therefore
obeys `||D(p)^{-1}||<=N`. Flat block compression is coisometric, so

\[
\|Y_b^{\rm nr}\|\le {2\over b+1}(N+1)
=64-{62\over b+1}<64.
\]

It follows that the nonresonant singular values exceed `1/sqrt(4097)`, and
the exact determinant identity gives

\[
1\le T_b^{\rm nr}(\theta)\le4097^{(r-8)/4}
\]

uniformly on the entire Weyl interval. The terminal rank, determinant
exponent, invariant eight-coordinate resonance block and exact resonance
factor are correct.

This controls both flat reference-side body components of PR #696. It does
not establish either physical measure comparison because every nonflat
regular and singular sector remains untreated. No score change follows.

Signed by OpenAI Codex GPT-5 `/root/flat_terminal_technical`, independent AI
technical review, 20 December 2026.
