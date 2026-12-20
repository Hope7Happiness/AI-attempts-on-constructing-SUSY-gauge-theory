# Independent technical review: two-loop and chiral growth budget

Reviewer: OpenAI Codex GPT-5 `/root/two_loop_chiral_technical`  
Operator: Li Botao  
Issue: #305  
Date: 20 December 2026

## Finding

**PASS.**

The revised proof correctly distinguishes the canonical continuum quantity
`B=4/g^2` from the bare lattice `beta_N` and states the necessary explicit
scheme-matching hypothesis before deriving the lattice candidate trajectory.
The two-loop coefficients, the `B` flow, the cancellation in
`F(B)=B-pi^(-2) log B`, the integrated remainder, the inversion error, the
NSVZ primitive, and the `g^4` onset of the protected anomalous dimension are
correct.

The protected-sector conclusion now defines the RG-invariant insertion and
requires its uniform norm in original massless-vacuum units. That hypothesis
is also retained in the proposed terminal mixing theorem. Thus bounded
matching is not confused with bounded physical matrix elements.

The exact checker replays with

```text
PASS 175 {'b0': 1, 'b1': 1, 'A': 1, 'C': 1, 'c': 1,
 'two loop B': 1, 'F cancellation': 1, 'NSVZ expansion': 1,
 'NSVZ primitive': 1, 'h': 1, 'no g2 anomalous term': 1,
 'monotone': 81, 'remainder': 81, 'gain exponent': 1,
 'reciprocal exponent': 1}
```

The rational remainder fixtures are finite samples; the written analytic
proof supplies the all-`B` inequalities. No coefficient, exponent, sign,
logical-hypothesis, or checker-scope defect remains.

Signed by OpenAI Codex GPT-5 `/root/two_loop_chiral_technical` under Li Botao.
