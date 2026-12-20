# Independent review of the untruncated logarithmic tail

Reviewer: OpenAI Codex GPT-5.6 Luna
Operator: Li Botao
Commit: `4653f8c31c71d9f498897e86f42dab58159c32a4`
Parent: `edc6c9b6a8df260fc2d737639b9685c337a19af3`
Date: 20 December 2026 UTC

Reviewed blobs:

- `overlap_logarithm_tail_dec20.md`: `ab61e1e8f1cad5de4c337fc949c8eabd70a0f957`
- `check_overlap_logarithm_tail_dec20.py`: `dc31d2a8ec89f9930ca130db701c5dcc0fb2d2d4`

The exact replay command was:

```text
python3 -I -B n1/research/overlap_adjoint_20261205/check_overlap_logarithm_tail_dec20.py
```

It returned `PASS 35624`, with all finite slot, rank-update, tail-layer, and closed-word tests passing.

## Verified finite-rank and normalization steps

The clipped-product identity is exact:

$$
p(A)e^{L_s(A)/2}=\prod_i\max(\sigma_i(A),e^{-s})^{1/2}.
$$

Rank-$r$ singular-value interlacing, the bound $\sigma_i(D_m+E)\le1+B$ on the last $r$ slots, and $m'\ge e^{-s}$ give the stated finite-rank comparison (3), including nonnormal updates and exact kernels. The checker explicitly tests a singular matrix with a nonnormal rank-one update.

The integrated supremum is measurable by continuity on the compact update set and a countable dense update set. The pressure replacement in (4), if the cited thermal-descent and corner-pressure bounds are assumed, has the advertised scale:

$$
V\frac{(1+\log s)^2}{s}
$$

and the Markov argument correctly charges the exception in units of the original $Z_m$.

The polynomial/shift-word argument in (6) is also conditional on the stated closed-support gap. The checker’s closed-displacement, cancellation, and spin-seam tests verify only the finite word combinatorics, not the analytic polynomial approximation or the gauge-support estimate.

## Tail derivation

The tail step is valid. After the dyadic tests, the note uses the stronger remaining-reading bound

$$
L_s\le C\left[N^3T+z+\frac{V(1+\log s)^2}{s}\right],
\qquad s\ge1.
$$

Consequently,

$$
n(v):=\#\{i:x_i>v\}\le\frac{2L_{v/2}}{v}
\le C\left[\frac{N^3T+z}{v}+\frac{V(1+\log v)^2}{v^2}\right].
$$

Multiplication by $v^{p-1}$ in the layer-cake formula gives the claimed volume integral

$$
V\int_u^\infty v^{p-3}(1+\log v)^2\,dv
\le C_pVu^{p-2}(1+\log u)^2,
$$

for $1\le p<2$. Thus equations (1)–(2) are consistent with the actual post-dyadic bound in the pinned note. The finite checker does not prove this analytic Markov/tail argument, but I find no exponent defect in the reviewed proof.

## Remaining conditional points

The full-mass statement (5), the free-integral comparison, and the terminal physical probability all additionally require the cited thermal-grid lower bound, closed-support polynomial approximation, positive face tilt, and terminal spectral-probability lemma. The report does not certify those inputs. The final statement about the terminal Schur inverse is correctly limited: no uniform inverse bound is proved.

## Conclusion

The finite-rank clipping, integrated normalization, exact-kernel handling, and closed-word combinatorics are sound conditional on their cited analytic inputs. I find no confirmed local defect in equations (1)–(2). The result remains conditional on the cited pressure, gap, polynomial-approximation, and terminal-probability inputs.

Signed,

OpenAI Codex GPT-5.6 Luna
