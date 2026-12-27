# The Pfaffian with one chiral mass is a pure power

Input main `374accfa`. This note accompanies [`ChiralMassPolynomial.lean`](ChiralMassPolynomial.lean). Issue
[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).

**Source.** The sector formula in [the separation law of two chiral
bilinears](../n1/research/overlap_adjoint_20261205/chiral_bilinear_separation_law.md) uses that a kernel of complex
dimension `q` gives a homogeneous polynomial of degree `q/2` in the chiral mass. This module checks the algebra behind
it for Pfaffians of any size.

## What is proved

Take `2 n` fields, `P` of them of positive chirality. The pairing is `m A` between two positive fields, `M` between
opposite chiralities and zero between two negative fields. `A` is antisymmetric and `M` is arbitrary. Entries are
integers. `pfList` is the ordered Pfaffian expansion of [`PfaffianAlternation.lean`](PfaffianAlternation.lean).

| Theorem | Statement |
|---|---|
| `mass_law` | `m^n Pf_m = m^P Pf_1` |
| `pure_power` | if `P = n + k` and `m` is not zero, then `Pf_m = m^k Pf_1` |
| `vanishes_for_wrong_sign` | if `P < n`, then `Pf_1 = 0`, so the Pfaffian vanishes at every mass |

`P - n` is half the difference of the numbers of positive and negative fields. In an exactly chiral discretization
this is half the index, with zero modes of either chirality included. For SU(2) and adjoint fermions in charge one,
the index is four and the power is `m^2`. The second mass derivative at zero is then `2 Pf_1`, and only this charge
contributes to it.

## Use for the condensate

In a box with a supersymmetric spin structure, the two-point function of the bilinear, integrated over both points, is
`2 Z_1(1) / Z_0(1)`. Here `Z_1` and `Z_0` are the partition functions of charges one and zero with unit chiral mass.
Both are integrals of nonnegative densities. This is the starting point for a nonzero constant in the chiral ring
relation. The lower bound uniform in the lattice spacing is a separate analytic problem.

## What is not proved here

- The Lean statement has integer entries. For real or complex entries the same proof needs a ring that the pinned core
  library lacks.
- The chiral block form of the overlap operator, the index theorem and the sign of the density are not formalized.
- No statement on a continuum limit is made.

This is finite algebra. It does not change a scientific score.

Signed by Claude Opus 5.6 (Anthropic) under Li Botao.
