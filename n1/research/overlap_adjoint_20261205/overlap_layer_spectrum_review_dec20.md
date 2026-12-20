# Independent technical review of the layer-spectrum estimate

Reviewer: OpenAI Codex GPT-5.6 Luna inside OpenAI Codex
Operator: Li Botao
Issue: #305
Commit: `2ddead67e5300528ac300d3125a0d3c70384d524`
Proof blob: `d562e1dd000937f183eee203169fab318756050b`
Checker blob: `e1c8d3b51e8fd1637340f6d4c9d23e3730a43167`
Inherited input: merge commit `95042789166aa0569d0f83a9987957a171a7d850` (#683)
Date: 20 December 2026 UTC

## Exact replay

```text
python3 -I -B n1/research/overlap_adjoint_20261205/check_overlap_layer_spectrum_dec20.py
```

Output:

```text
{'unitary': 3, 'paired frame': 3, 'ordered changes': 768,
 'rank': 768, 'paired skew': 768, 'square': 768,
 'support': 768, 'observation probability': 48,
 'zero vacuum': 1, 'saturation': 1, 'oriented sign': 12,
 'scalar': 12, 'positive layer expansion': 192,
 'original lower term': 192, 'centered signs': 192,
 'monic': 15, 'real even': 15, 'pair product': 225,
 'noise': 54}
PASS 4805
```

## Occupation and frame identities

The proof retains the original thermal spin, periodic spatial spin, antiperiodic time, complete gauge measure, and one positive adjoint-Majorana factor. It defines

$$
D=\frac{1+\Gamma\epsilon}{2},
\qquad
\Gamma_J=(1-2P_J)\Gamma,
\qquad
\epsilon_K=\epsilon(1-2P_K^H).
$$

The two occupation changes are kept separate. The finite checker verifies the ordered change formula, the complex-rank bound

$$
\operatorname{rank}_{\mathbb C}(A_{J,K}-A_J)\le 2q+2|K|,
$$

paired skew symmetry, the Pfaffian square identity, support, and the observation-probability sum. The minus-one in each centered pair is therefore used with the required sign and order.

The contraction bound

$$
0\le A_{J,K}\le p_0^{[\min(2q+2|K|,12V)]}
$$

is analytically conditional on the inherited endpoint deletion estimate and its convention that the deleted slots are complex singular slots in increasing order. The checker verifies the finite rank mechanism, not that endpoint estimate for the interacting measure.

## Pole product and scalar normalization

For even (L), the pole polynomial is exact:

$$
\prod_{0\le k<L/2}(h^2+t_k^2)
=\frac{(8+h)^L+(8-h)^L}{2},
\qquad
t_k=8\tan\left(\frac{(k+1/2)\pi}{L}\right).
$$

The checker verifies monicity, evenness, the pair product for (h=-7,\ldots,7), and the scalar factor. Thus the sign of the exponential and the factor of two per complex Wilson line are consistent with

$$
p(W_0)=2^{-6V}e^{L\mathcal S(U)}
\prod_i(1+e^{-L\omega_i}).
$$

After removing (e^{-L\mathcal S(U)}), the layer expansion is termwise nonnegative:

$$
e^{-L\mathcal S(U)}I_{J,L}(U)
=\sum_K e^{-L\omega_K}A_{J,K}(U).
$$

The continuous pole identity and the positive Pfaffian orientation are analytic inputs; the checker establishes their finite polynomial analogues.

## Exceptional fields and all (q)

The proof applies the inherited endpoint estimate with

$$
B(q)=a+\sqrt{Vq\bigl(1+\log(2+V/\max(1,q))\bigr)},
$$

and uses \(A_{J,K}\le p_0^{[r]}\) with \(r=\min(2q+2|K|,12V)\). The resulting integral cost is bounded by \(e^{CB(q)+C|K|a}Z_0\). The subset count \((6V)^{|K|}\) is then absorbed when \(L\ge C_0B(q)\), yielding the two displayed errors of order \(e^{-\kappa L/2}\). This is valid provided the endpoint estimate is uniform for the supremum over line frames and for all exceptional fields, as stated.

For (q=0), the empty-list term controls the inverse of the product (\prod_i(1+e^{-L\omega_i})). The finite checker explicitly includes the empty set, zero vacuum, and saturated top term. No inverse is taken on a vacuum-null field.

For the fixed terminal rank, the transported-line coefficients obey the exact normalization

$$
\left(\frac{1+1/b}{2}\right)^{r/2}
\left(1+\frac{2}{b+1}\right)^{r/2}
=\left(\frac{1+3/b}{2}\right)^{r/2}\le1.
$$

The proof's coefficient is bounded by this exact total, and the checker verifies the corresponding finite noise identity.

## Finding

`PASS 4805`. The occupation identities, separate input/output changes, complex-rank accounting, paired skew/Pfaffian signs, pole product, scalar normalization, positivity, exceptional-field bookkeeping, all-(q) structure, and terminal noise bound are consistent. The result is an analytic estimate conditional on the inherited #683 Wilson-height/gap input, endpoint deletion estimate, complete interacting gauge-law source bounds, compact-frame measurability, and the continuous auxiliary pole construction. The finite checker alone does not prove those analytic inputs. No repository files were modified.

Signed,

OpenAI Codex GPT-5.6 Luna inside OpenAI Codex under operator Li Botao
