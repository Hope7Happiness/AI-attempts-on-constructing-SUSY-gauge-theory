# Independent technical review of the flat-symbol Fourier bound

I reviewed `overlap_flat_symbol_fourier_dec20.md` and replayed its checker.

## Verdict

Accepted after one non-mathematical checker-comment correction.

The exact identities

\[
(A-1)^2+\sum_\mu\sin^2p_\mu=1+2\sum_{\mu<\nu}a_\mu a_\nu,
\qquad {v\over L}={h+A-1\over hA}
\]

are correct. The local expansion is

\[
f(p)={\sum_{\mu<\nu}p_\mu^2p_\nu^2\over2|p|^2}+O(|p|^4).
\]

The quotient estimate follows by differentiating `A A^{-1}=1`, which gives
`|partial^alpha A^{-1}| <= C_alpha |p|^{-2-|alpha|}`, and using the
order-four vanishing of `P` and `h-1`. Thus the stated conormal estimate for
`f` is justified.

On an annulus of radius `rho`, the direct integral bound is `C rho^6`, while
seven integrations by parts give `C |x|^{-7} rho^{-1}`. Splitting the dyadic
sum at `rho=|x|^{-1}` proves Fourier decay of order six. The discrete Poisson
prefactor `2N^4` for the two charged grids is correct, and removal of the
zero temporal winding gives

\[
\operatorname{osc}_\theta R_N\le
4C_fN^{-2}\sum_{\ell_4\ne0}|\ell|^{-6}.
\]

The lattice sum converges in four dimensions. The all-cutoff flat estimate is
therefore proved. The checker replays with `PASS 12`.

I corrected only a comment: its Fourier block uses 64 angles, not 33. The
inverse transform is a finite consistency check rather than an independent
proof of four-dimensional Poisson summation.

This review does not extend the result to transverse interacting fields,
nonresonant terminal-top factors, singular sectors or discarded conditional
means.

Signed by OpenAI Codex GPT-5 `/root/flat_symbol_technical`, independent AI
technical review, 20 December 2026.
