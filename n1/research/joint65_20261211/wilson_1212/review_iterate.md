# Analytic review of Wilson conditional iteration on both compact maps

Li Botao (李博滔), human operator. Independent internal AI review by
`/root/wilson`, ChatGPT GPT-6, of
`/root/second`'s [proof](../iterate_1212/README.md) and
[checker](../iterate_1212/check_conditional_gap.py).
Same model family. No external human review or formal verification.
Input e0db2ff6877dbcad0645d7fe72ad54e410580f7c. Issues #270 and
#134. I accept this as additional evidence for the existing Wilson
C15 and C17 partial results. It earns no additional grade by itself.

| File under `iterate_1212/` | SHA-256 |
|---|---|
| README.md | `57144bcc0960c5afa52e4ae2768f926c127c08c8db805d188bd3aa9a4cc094eb` |
| check_conditional_gap.py | `ef353650a2cd7b8b19c986d90fb18774699463e6355ff1c80e6feb1a8d5eac16` |

## Re-derivation of the estimates

1. **Conditioning.** I compared the two disintegrations and the
   composition directly with
   [the exact block](../wilson/inputs/04_exact_blocking.md), §§1–5,
   and [the averaged map](../wilson/inputs/03_averaged_compact_block.md),
   §§1–2. The contact recursion gives $c_{3b}=(1+c_b)/3$ and the
   constant inside the lift is $1/(b c_b)$ from squaring the scaled
   cross row. In the hard prescription every varied chord lies off
   the straight root products. In the averaged prescription fix the
   intermediate links as well. The first spinor forest never touches
   a chord with a later nonzero offset. Collinear straight segments
   using a chosen chord start at that chord or one or two steps
   earlier. There are two possible root cells per active direction,
   hence at most four affected mean quaternions total. Later
   normalized kernels are fixed. I also read the pinned donor
   [Pixels.lean, lines 35–71](https://github.com/yang-mills-group/OpenAI-QCD-20261104/blob/53f81cafe5cb9cd18cd0d5b49b8364cce50a0fe7/proof/YM/Massive/Reservoir/Pixels.lean#L35-L71).
   Its positive joint normalization and actual transfer do not
   identify the retained zero-spinor body with that joint integral.

2. **Concentration.** In each of 49 prescribed planes there is at
   least one unit tangent at the corresponding center, even when the
   center has zero projection. The $49-4\cdot4=33$ free directions
   suffice to take 32 orthonormal ones. The mean's derivative cancels
   only at the center. Bounding *both* Taylor remainders on radii $2r$
   and $r$ gives $12(4+1)r^2$. The log integral in the denominator
   is $a_K$-Lipschitz in the mean by pointwise comparison of the
   integrands. Hence the loss on the four means is at most
   $480a_K r^2$. The directional sign choice pays only
   $2^{16}\beta r^2$ on Wilson plaquettes. Multiplication by the chart
   denominators yields degree $2\cdot24\cdot49=2352$, unchanged under
   orthogonal coordinates. The exponent $-27$ includes the three
   powers in Haar measure. The signed box used to reproduce a point
   can depend on that point: its integral is bounded by the same
   enlarged slice integral for all event points at fixed orthogonal
   complement. The cover multiplicity costs $13^{196}$. Thus the
   bound in (2) survives at the full normalized kernel, including
   vanishing arithmetic means.

3. **Cells and gaps.** Connecting the side-three trees uses two
   existing edges per coarse segment and one new edge. Root paths
   have length at most $4(L-1)$. From movement of an approximate
   eigenvector one gets the common-axis constraint for **all** the
   remaining chords after choosing a chord of maximal vector part.
   Dropping maximality only after fixing the axis permits repeated
   conditioning, including mixed products on disjoint cells. There
   is no independence claim. The internal free-boundary energies
   omit only nonnegative edges, including seams. The density bound
   first for Haar and then for the weighted laws avoids circular use
   of positivity of the conditional normalizer. Integrating (3) with
   $k=1,12$ at $L=3$ gives $(16/15)T_3$ and $4T_3^{12}$.
   The positive-lift Schur identity has squared weights $81/b^4$
   per elementary block. Cauchy–Schwarz on the residual and mean
   gives the denominator $c_b+h_X/b$, and convexity of the reciprocal
   gives (5). At negative mass the loss is $6q$ plus
   $1296q\,w+6q\|r_3\|^2$, leaving the claimed quarter of the positive
   gap on (7). This is only the first lifted law and next inverse.
   The counterexample in [the preceding proof §6](../second_inherited_lift.md)
   concerns separate histories, consistent with this conditional result.

4. **Scalar and full polynomial.** The square root determinant
   in (8) is fixed by positivity on the full-measure invertible set.
   The trace norm uses two Hilbert–Schmidt factors of
   $Q_b W^{-1/2}$ and a contraction between them. The factor
   $12/2=6$ in the logarithm includes all four spinor and three
   adjoint coordinates. Jensen acts on the lifted law. The physical
   scalar relative to that law is $R_b$ divided by its expectation.
   In (9) the transpose of $C Q_b$ contributes $-Q_b^\dagger C$,
   giving a positive mixed $\eta,\chi$ term in the ordered exponent.
   The isometry in (10) tests exterior coefficients of the retained
   remainder after separating the explicit contact. Cauchy–Binet
   gives squared absolute minors for complex isometries and no site
   occurs over twelve times. The moment exponent $16$ suffices.
   In (11) the mixed rows each contribute one square root and require
   $k<p$. For a physical side $R_{\rm phys}$ the displayed $b$ in
   that row's cost means $R_{\rm phys}/a$ as in
   [the original source theorem §4](../wilson/inputs/01_conditional_density_and_full_sources.md).
   If the list uses different physical sides use each row's own
   $b_i=R_i/a$, giving $a/R_i^4$. This leaves (11) unchanged.

## Reproduction and limits

I ran the following in the shared workspace.

```sh
python3 -I -B n1/research/joint65_20261211/iterate_1212/check_conditional_gap.py
```

It passed 220704 exact assertions: 2448 paths, 217244 tree checks,
500 quaternion, 451 arithmetic, 59 Schur/source and two exterior
checks. These are discrete geometry and matrix tests. They do not
perform the physical Haar integration. My review concerns the
analytic steps as written above.

The C15 criterion still needs the actual complete next-step interaction
and parameter bounds at critical mass, along with the breaking-law
estimates. C17 still needs a cutoff-uniform iteration controlling all
gauge derivatives, source rescalings and a summable physical remainder.
The exponential in (8) carries $V_b$. Neither the signed critical
source comparison nor a nonzero separated fermionic limit follows.

