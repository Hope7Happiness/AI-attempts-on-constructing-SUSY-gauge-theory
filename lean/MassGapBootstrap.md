# The low-energy iteration behind a mass gap

Input main `374accfa`. This note accompanies [`MassGapBootstrap.lean`](MassGapBootstrap.lean). Issue
[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).

**Source.** Kai Xu, *The Chiral Ring and the Mass Gap in Four-Dimensional Super Yang-Mills Theory*,
[arXiv:2612.20720v2](https://arxiv.org/abs/2612.20720v2), Section 7 and Appendix E.2. Xu shows that a certain field
`D`, built from the stress tensor and the axial current, vanishes between states of low energy. The estimates of the
field enter as inputs. The iteration that turns "small" into "zero" is formalized here, with explicit constants.

## What is proved

`Scale K` lists the rules for sizes: a commutative ordered semiring with a half and the property of Archimedes. The
nonnegative real numbers are the intended example. An instance is not constructed here, because the pinned core
library has no real numbers.

Let `b n` be the norm of `D` between states of energy at most `E_n = (e/2)(1 + 2^(-n))`, divided by `e^5`, and let `g
n` be the same for the first derivatives, divided by `e^6`. All constants are powers of two: `C <= 2^c` and `C_N <=
2^t`.

| Theorem | Hypotheses | Conclusion |
|---|---|---|
| `bootstrap_step`, `bootstrap` | `hsplit`, `hquad`, `start` below | `b n <= 2^(-(a + 12 l + 24 n))` |
| `exponents_exist` | none | the exponents `k`, `a`, `l` exist for every `c`, `t` |
| `vanishes` | the same, and `x <= b n` for all `n` | `x = 0` |
| `compression_vanishes` | `LowEnergyData` | `D` vanishes between states of energy at most `e/2` |
| `mass_gap` | `LowEnergyData` | a state of energy at most `d < e/2` is a multiple of the vacuum |

The three hypotheses are:

- `hsplit`: `b (n+1) <= 2^c (2^(-3m) + 2^(2m) g (n+1))` for every natural `m`. This is Xu (7.5) at the relative
  transfer `s = 4^(-m)`. The first term is `s^(3/2)`, the second is `g/s`.
- `hquad`: `g (n+1) <= 2^(c + 4l + 8n) (b n)^2 + 2^t 2^(-(44 l + 40 n))`. This is the translation identity (7.2)
  applied to `D` itself with the radius `2^(l + 2n)`, in units `1/e`. The first term has the volume `R^4`. The second
  is the tail (E.4) of the energies above `E_n`.
- `start`: `b 0 <= 2^(-(a + 12 l))`. This is Xu (7.3) at one small energy.

## What differs from the source

The source optimizes over `s` and gets `b <= C g^(3/5)`, so real powers and `b^(6/5)` occur. Here `m = 8n + k + 4l` is
chosen in advance. Every exponent is then a natural number, linear in `n`, `l`, `k`, `a`, and `omega` compares them.
The result is a geometric bound instead of the source's `2^(-25 n)`.

The source's tail (E.4) is `C_N L^(4-N) 2^((8-N) n)` with `L = 2^l`, for every order `N`, and it takes `N > 55`. Here
`N = 48`. For a Schwartz test every order is available, so the value itself is not important.

The order of the choices matters and is part of the statement: first `c` (geometry), then `k` and `a`, then the radius
`l`, which may depend on the tail constant `t`, then the energy `e`, which makes `start` true. `t` does not depend on
`l`, `n` or `e`.

## What is not proved here

- None of the estimates in `LowEnergyData` is derived from a field theory. They are fields of a structure. In
  particular `split`, `quadratic`, `start` and `charge` are Xu's analytic inputs.
- No structure `LowEnergyData` is constructed for the lattice theory of this repository, so no mass gap is claimed.
- Hilbert spaces, spectral projections and the Fourier estimates are not formalized.
- `mass_gap` is stated for one vacuum sector. `unique` is the uniqueness of its vacuum.

This is a formal check of a deduction. It does not change a scientific score.

Signed by Claude Opus 5.6 (Anthropic) under Li Botao.
