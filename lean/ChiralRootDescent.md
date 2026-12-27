# Descent for the chiral ring relation

Input main `374accfa`. This note accompanies [`ChiralRootDescent.lean`](ChiralRootDescent.lean). Issue
[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).

**Source.** Kai Xu, [arXiv:2612.20720v2](https://arxiv.org/abs/2612.20720v2), equations (4.3), (5.1)-(5.3) and (B.3).
The even field is `S`, the lowest component of the anomaly multiplet, and the odd one-form `a` contains the
supercurrent. One nilpotent supercharge `q` satisfies `q S = 0` and `q a = dS`.

In our construction `S` is the renormalized gluino bilinear and `a` is a component of the supercurrent multiplied by a
nonzero constant. The two identities follow from (14) and (17) of [the supercharge
algebra](../n1/research/overlap_adjoint_20261205/overlap_supercharge_algebra_dec25.md).

## What is proved

`Descent A` is an associative ring with a parity map and a graded derivation `q`. `Translation A` is an even
derivation. Commutativity between distinct points is not assumed, except where the table says so.

| Theorem | Statement | Source |
|---|---|---|
| `phi_closed` | the product of `S` over any number of sites is `q`-closed and even | (5.3) |
| `descendant_exact` | `q U = dPhi`, with `U` the sum over the sites with one `S` replaced by `a` | (5.1), (5.3) |
| `two_color_split` | with `S = v + s`: `U = v (a_x + a_y) + (a_x s_y + s_x a_y)`; `v` commutes with `a_x` | (5.2) |
| `two_color_displacement` | a displacement of the two points changes `U` by a translation plus `q` of an explicit field | (B.3) |
| `two_color_root` | `Phi - xi = q Y` and `v v = xi` give `v (s_x + s_y) + s_x s_y = q Y` | (4.6), (5.8) |

In `two_color_displacement` the explicit field is `b_x S_y + S_x b_y + e_x a_y - a_x e_y`. Here `e` is the component
of `a` along the displacement and `b` the primitive of its curl. The last theorem shows the simple root: the
coefficient of one fluctuating field is `v + v`.

## What is not proved here

- The curl identity, the relation `Phi - xi = q Y` and `xi != 0` are hypotheses. They are not proved for our
  construction yet.
- The limit of coinciding points is not taken. The ring contains products at distinct points.
- There is no general formula for more than two colors in the displacement identity.

This is finite algebra. It does not change a scientific score.

Signed by Claude Opus 5.6 (Anthropic) under Li Botao.
