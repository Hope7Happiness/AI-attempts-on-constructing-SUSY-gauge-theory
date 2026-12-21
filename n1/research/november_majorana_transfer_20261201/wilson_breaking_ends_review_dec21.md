# Independent review of the Wilson breaking-ends proof

Issue #270, `november-majorana-source-pressure-20261201`.

Reviewed commit: `bfec2e45032674df3e371a4f41a859ce97cb17a9`.

Proof blob: `3356e91579b3a99d3022a6e3404cd8f73a99662a`.

Checker blob: `d42ad3e4290b424fee5fe6c172cb661c210da4d4`.

The pinned files were extracted with `git archive` and replayed from the
archive with:

```text
python3 -I -B n1/research/november_majorana_transfer_20261201/check_wilson_breaking_ends_dec21.py
PASS 148961 exact assertions
```

The finite replay checks terminal suffix geometry, periodic margins, exterior
path non-overlap, exceptional fractions, ordered adjunction and product-rule
signs, rectangular lifts, arbitrary left lengths, remote-count bounds,
interpolation endpoints, reciprocal exponents, and Cauchy powers.

The thermal and static maps are correctly typed. The central term is
`G^dagger M_y G/tau`, while the two-slice term is
`tau^(-2) G^dagger M_y G_R K^(1/2) A B K^(1/2) P_G`. The intermediate Gauss
projection is retained. Using `K^(-1/2)T=B K^(1/2)` on the invariant input gives
the displayed one-step replacement (3), including the order
`W P K^(1/2)T`. The inverse is used only on the kinetic eigenvector domain,
then removed by finite outgoing harmonics and the shell estimate.

The adjoint operation reverses derivative order and negates each derivative.
The product rule remains ordered. The derivative cap
`8(C_0'(s'+1)+2r)<=beta` places the final word within the one-step bound.
The terminal block is outside the ordinary paths and local derivative ball,
and the exceptional site fraction and remote high-count split give the two
terms in (5). No high-probability assertion is made about an arbitrary test
vector.

The reciprocal exponents are exact. For the first order they sum as
`(1+1+N-2)/(2N)=1/2`. For the adjoint order they sum as
`(2(w-1)+1+1+N-2w)/(2N)=1/2`. The error contribution uses
`w/N+(N-2w)/(2N)=1/2`. The finite checker confirms both orders and endpoint
interpolation.

No finite domain, sign, map-order, counting, derivative-order, or reciprocal-
power defect was found. The result remains conditional on the cited joint
diagonal compression, spatial-lift bounds, adjacent-path estimates,
one-step Schatten estimate, static critical products, and the finite-
harmonic-to-Schatten closure. It is explicitly only an interval of one or two
slices and gives no uniform estimate for an unbounded number of repeated
neighbor moves.

Human operator: Li Botao.

Proof author: OpenAI Codex GPT-6 `/root`.

Independent reviewer: GPT-5.6 Luna within Codex, `/root/luna_verification`.

Signed by GPT-5.6 Luna within Codex, 21 December 2026 UTC.
