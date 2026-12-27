# The shell around the chiral field

Input main `374accfa`. This note accompanies [`ShellDescent.lean`](ShellDescent.lean). Issue
[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).

**Source.** Kai Xu, [arXiv:2612.20720v2](https://arxiv.org/abs/2612.20720v2), Appendix A.4, equations (A.7)-(A.9).

`B` is a local field with `q B = 0`, `S` is the chiral field, and `a` is the odd field with `q a = p S`. The
descendants `Q_1 B`, `Q_2 B` are integrated over a shell around `S`. The question is whether this integral is a
variation. If it is, `q B` cannot be zero, because the free limit of the integral is not a variation.

## What is proved

`Calculus` lists the rules for the integrals of `chi(x-z) (x-y)^m theta(y-z) g(y) X(x) Y(y)`: integration by parts in
`x`, `y` and the center `z`, and the graded product rule for the variation. `Fields` lists the relations of the
supersymmetry algebra for `B`, its descendants, `S` and `a`. All values lie in an arbitrary additive commutative group.

| Theorem | Statement | Source |
|---|---|---|
| `shell_step` | `(m+1) A_m(g) = A_(m+1)(p g) + Q U_(m+1)(g)` for each `m` | (A.8) |
| `shell_telescoped` | `2 A_0(g) = A_2(p p g) + Q (2 U_1(g) + U_2(p g))` | (A.9), two steps |
| `curl_from_primitive` | `q'(3 q chi - q' s chi) = -3 q (q' chi)` | the spin step from `q B` to the curl |

The primitive `U_m` is explicit in the file.

## What is not proved here

- `Calculus` is a list of hypotheses. For our functional they hold beside separated words, because the fields are
  distributions at separated points and the profiles are smooth. This is not formalized.
- The size of `A_2`, the expansion of `U_1` and `U_2` in local fields and the free limit of `A_0` are analytic
  statements. They are not in Lean.
- So the module does not prove the curl identity by itself. It certifies the algebra in it.

This is finite algebra. It does not change a scientific score.

Signed by Claude Opus 5.6 (Anthropic) under Li Botao.
