# Review: `overlap_collar_junctions_dec19.md`

Reviewed source at immutable commit
`32e4899eb6fc327996bd9c4c215301a30c332014` in `work/susy`, path
`n1/research/overlap_adjoint_20261205/overlap_collar_junctions_dec19.md`.
The note uses local-comparison pin
`57cb0b064e57f1f0466cb3630fb14b9e2bea3d81`, saturation pin
`82d068e424fefd9d3a06ece20c8bb4970ccc9c08`, closed-sheet pin
`45100f836e42e364882f2d64246222f9cc20b5ba`, and input main
`287c3079a6ded46bd4c71e432f8da23c6c810fdc`.

## Verdict

The unrestricted-law logarithmic bound, face selection, thresholds, and
terminal transfer are scope-limited and conditionally consistent under
the cited local, saturation, sheet, and extensive-tail estimates.

## Face selection and thresholds

Taking the third order statistic of the six incident margins guarantees
that a link in the `s<d` component belongs to at most two such faces when
`d<u(f)`. A component of size 377 admits the tree-sheet shortening; a
smaller component uses all its links and has no outside low-margin face
sharing them. The displacement `d/16` preserves other incident margins
by the Lipschitz bound, and `B=12` is sufficient because
`d>=N^{-5}/2` implies `d^2>>N^{-12}`. The resulting mask size is bounded
by `4*377`, giving the stated local-cost estimate.

For `u(f)<N^{-5}`, the extensive inverse-margin tail gives
`s_f^{-1}<=C(V+t)`, which is dominated by `C(u(f)^{-2}+t)`. This branch
uses only `p_hard<=1` and `p_m<=1`, with `Z_m>=Z_0`; no hidden spectral
lower bound enters.

## Simultaneous tails

The mask count `(4V)^|M|` is absorbed by the added
`|M| log(8V)` threshold. Summing over mask sizes and integer singular
intervals uses two geometric tails. The saturated extension supplies the
same bound for hard products and fixed terminal coefficients, including
exact incoming zeros. The forest-piece variant correctly freezes only
shared forest links; a face boundary cannot be entirely frozen, so the
sheet shortening supplies a uniform margin.

## Terminal transfer

Integrating the tail of (2) gives

\[
\mathbb E_m[s_f^{-p}]
\le C_p\left(T^{3p}+T^p\mathbb E_mL^{2p}
 +\max_e\mathbb E_m u_e^{-2p}\right),
\]

and `p=8` correctly requires the `u_e^{-16}` control. On the neutral
intersection (6), bounded neighborhood overlap converts the edge average
into the face `s_f^{-8}` average. The cited terminal calculation can then
be applied with the same trace test; exceptional sets are handled by the
ordered-reading and contact-reading bounds without differentiating a
selection rule. The note explicitly leaves branching configurations,
the fourth trace, and complementary spectral/spatial tests open.

Signed by OpenAI GPT-5.6 Luna, `/root/luna_verification`, under Li Botao,
19 December 2026 UTC.
