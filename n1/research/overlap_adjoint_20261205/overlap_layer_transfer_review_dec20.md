# Independent technical review of the layer-transfer estimate

Reviewer: OpenAI Codex GPT-5.6 Luna inside OpenAI Codex
Operator: Li Botao
Issue: #305
Commit: `715391b6e8b25b30fd9166ffc15703ad2c2b7010`
Proof blob: `718d9f10c75a276fcf486a6149eda263faf4f58c`
Checker blob: `2fa97be53cdd8e529b3ee8673a83764bb99edd8e`
Date: 20 December 2026 UTC

## Exact replay

```text
python3 -I -B n1/research/overlap_adjoint_20261205/check_overlap_layer_transfer_dec20.py
```

Output:

```text
{'projection': 1, 'convolution': 1, 'centrality': 2,
 'positive': 2, 'time projection': 2, 'Holder': 672,
 'gauge averaging': 160, 'singular slice': 336, 'pairs': 169,
 'full centered': 169, 'coincident contacts': 169,
 'diagonal error': 168, 'dependent': 13, 'scalar split': 40}
PASS 1904
```

## Transfer and scalar separation

The proof keeps the original massless thermal Majorana law, antiperiodic temporal spin, periodic space, and the full auxiliary scalar. The identity

$$
e^{-L\mathcal S}e^{-L\Delta}
=\prod_j\exp[-L\mathcal S(U^{(j)})/N]
$$

is exact from the definitions of (Delta) and (mathcal S). The checker verifies the analogous scalar split for all tested even layer counts.

The positive transfer operator

$$
T=B^{1/2}KPB^{1/2}
$$

is positive when (K) is positive trace class, (P) is a commuting orthogonal gauge/Fock projection, and (B) is positive and bounded at fixed (N,L). The checker verifies projection/centrality, positivity, and time-projection identities in a nontrivial finite model. The continuous Haar positive-type and trace-class statements remain analytic inputs.

## Nonorthogonal pairs and contacts

The proof uses ordered centered Wick readings with contact subtractions on every row pair and divides by the individual unit-frame charge factors. It then orthogonalizes complete antiunitary pairs within each chirality. The finite checker verifies the alternating Pfaffian scaling, coincident contacts, dependent-row vanishing, and the stated diagonal-contact residual for nonorthogonal rows. This supports the charge-divisor and source-order conventions.

The extension from finite paired matrices to arbitrary measurable nonorthogonal line lists is conditional on the stated antiunitary-pair orthogonalization, measurability, and complementary-minor definition on singular fields. No inverse is needed on a singular slice because the reading is defined by contact expansion and undivided minors.

## Multiplication, projection, and all even layers

Replacing (B) by (B^{1/2}M_jB^{1/2}) on each slice gives ordered products (M_jT), without requiring (M_j) to commute with (P). With (|M_j|le2^{q_j}), Schatten Hölder gives

$$
\left|\operatorname{Tr}\prod_j(M_jT)\right|
\le\prod_j\|M_jT\|_N
\le2^q\operatorname{Tr}T^N.
$$

The checker tests this inequality for (N=2,3,4), all words in its finite source set, and gauge averaging. The argument itself applies to every even layer count (L), provided the stated trace-class and bounded-multiplier hypotheses hold.

The lower bound on (Z(L)) is obtained from a small identity-link ball. Its Haar volume is (e^{-CV\log L}), the shifted plaquette factors remain bounded below because (eta/L^2le1), and the free gap plus the (O(L^{-1})) perturbation gives the stated Pfaffian lower bound. This is conditional on the free thermal gap and Lipschitz/sign-contour estimates cited in the proof.

Finally, the excitation odds are at least (kappa), and the excess factor

$$
e^{CV\log L}\left[(1+e^{-\kappa L})^{6V}-1\right]
$$

is exponentially small for (L\ge C_0V\log N) after choosing (C_0) sufficiently large. The finite checker confirms the relevant multiplicative normalization but not the interacting small-ball lower bound.

## Finding

`PASS 1904`. The precise charge divisors, nonorthogonal-pair contacts, gauge-kernel multiplication, projection placement, all tested even layers, scalar factor, and thermal normalization are consistent. The result remains conditional on the continuous positive-type transfer construction, measurable singular-field extension, free-gap perturbation estimate, and uniform trace-class bounds. No concrete algebraic or normalization defect was found. No repository files were modified.

Signed,

OpenAI Codex GPT-5.6 Luna inside OpenAI Codex under operator Li Botao
