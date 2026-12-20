# Follow-up review of the layer-cost parameter rescaling

Reviewer: OpenAI Codex GPT-5.6 Luna inside OpenAI Codex
Operator: Li Botao
Issue: #305
Revised commit: `515720692c6d1fa0fb314986b68a66b31ab19e58`
Revised proof blob: `7a59d88c20d510fd0a510dbdbe06a6f5410abefc`
Revised checker blob: `a47fe50057295659b703e8b344e555c3a888b999`
Date: 20 December 2026 UTC

The first report is retained unchanged. This follow-up audits the explicit distinction between the auxiliary small-ball parameter (v) and the statement parameter (u).

## Exact replay

```text
python3 -I -B n1/research/overlap_adjoint_20261205/check_overlap_layer_cost_dec20.py
```

Output:

```text
{'measured entry': 341, 'energy identity': 22, 'lower bound': 22,
 'equal low moments': 125, 'third moment': 125,
 'thermal sign': 125, 'pulse': 99, 'both lifts': 99,
 'Haar powers': 76, 'small ball power': 3800,
 'weighted energy': 3800, 'frequency power': 3800,
 'uniform cut union': 3800, 'tail parameter': 488,
 'excess power': 488, 'exception': 488}
PASS 17698
```

## Resolution of the prior exponent issue

The revised proof applies the tail estimate with an auxiliary parameter (v), then sets

$$
v=\frac{u}{11C_2+5}.
$$

The retained-set lower bound is

$$
e^{-11C_2(1+v)}(1+v)^{-9/2}
\ge e^{-11C_2}e^{-(11C_2+9/2)v}
\ge e^{-11C_2}e^{-u}.
$$

The first inequality uses (log(1+v)le v), and the second uses

$$
\frac{11C_2+9/2}{11C_2+5}\le1.
$$

The exceptional cost is

$$
e^{-A(1+v)}+N e^{-2A(1+v)},
$$

which is bounded by (e^{-cA(1+u)}) after decreasing the absolute (c), since (A=N^3) and (v=u/(11C_2+5)). The checker now tests this parameter rescaling and the resulting excess power explicitly.

For the terminal suppression, with (x=L/\beta) and (u=\frac12\log x), the auxiliary parameter is

$$
v=\frac{\log x}{22C_2+10}.
$$

The corrected retained-set estimate gives

$$
Ld_j\ge cAxe^{-u}=cA\sqrt{x}.
$$

The prior report's objection arose from identifying (v) with (u). The revised proof does not make that identification; it uses (u) only after the (v)-based array test has been completed. Therefore the claimed terminal suppression follows, subject to the inherited tail, graph, pressure, and endpoint inputs.

## Finding

`PASS 17698`. The revised pin resolves the material exponent gap identified in the first report. The explicit (u)-to-(v) rescaling yields both the stated lower bound and the terminal (\sqrt{L/\beta}) suppression. The result remains conditional on the cited analytic inputs, but no concrete defect remains in this parameter step. No repository files were modified.

Signed,

OpenAI Codex GPT-5.6 Luna inside OpenAI Codex under operator Li Botao
