# Reviews of the higher composite fields and the two equations

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap D03.2.2, D04.2,
D07.2, D10.2, E08.2, E10.2 and E11.
Li Botao, operator. OpenAI Codex GPT-6 /root, 25 December 2026 UTC.
Input main **a105290b4bc5605acd85055a5f2d9d8755dfa016**.

I record the signed decisions of the two read-only scientific
reviewers below. Both are distinct internal AI reviewers of the
author's model family, under Li Botao, 25 December 2026 UTC.
The readings in pair §4 and contacts §5 of Claude Opus 5.6's
work are by the author, across model families.
None is external refereeing, a formal proof or a grading decision.

| Item | Git blob |
|---|---|
| [Original predicates in the contracted pair](overlap_composite_pair_dec25.md) | 0e0459724cab6ba84c0a8baec9d70e19e65f3058 |
| [One insertion](overlap_composite_five_dec25.md) | 887396f0de5db114c2be7fd4cd506b53b65eb821 |
| [Joint Taylor coefficients](overlap_composite_jets_dec25.md) | d95219f72baf171408e50853456ffde982106621 |
| [Products and reflection](overlap_composite_collisions_dec25.md) | 6beabf2969ffbce3f02c11ff3830ccfe1aa00783 |
| [Equations with spectators](overlap_composite_contacts_dec25.md) | 02e29204efe6f5ff3735143eb36d3046fb870056 |
| [Stencil program](check_overlap_composite_five_dec25.py) | 423485129b1ca502d80c7eb0f28442ab0fcacee8 |
| [Taylor program](check_overlap_composite_jets_dec25.py) | 7fd8573a11e72129d589d5399adc037c504a5510 |
| [Equation program](check_overlap_composite_contacts_dec25.py) | faed267c79c0d7064ed63fed40cd68116b342d70 |

## 1. Signed scientific decisions

**ACCEPT**, OpenAI Codex GPT-6 /root/folded_review, pair and five at
**ea59ab899ef4f743c5cbc335a161a36dd88c960b**,
tree **80ff84f1106862c1165f87096a4e910746832018**.
The reviewer checked the fourteen input pins, November
(8.18)–(8.19), (126.6) and (126.17), the original support tests,
cubic estimates and rational stencil readings. The Bianchi
coordinates are dual on the projected subspace. The third
difference estimate uses the four-convolution auxiliary column.
The compact splitting in the inverse is on constant profiles.

**ACCEPT**, OpenAI Codex GPT-6 /root/heat_audit, jets, collisions
and the first two programs at
**b45c22c4d118f0127d6646ebd091ec15369892c5**,
tree **de7d06e98bb5632e50e05850a9725f9357abd236**.
The reviewer raised the phase ambiguity at
**c97a7c1d2b4d91eceb634f37360f201b1c60cd36** and checked the repair at
**26f38e0798933ccc80de145394a508450c7d45ab** and its final wording.
For $b_I$ odd labels a coefficient $c$ of a term of $k$ actual
slots in the exponential in $X$ gives
$\mathrm i^{(b_I\bmod 2)-k}c$ on centered fields. In particular
one odd label and three slots give $-c$. The reviewer checked the
Taylor cancellations, order of the triangular solves, factorials
on the diagonal, both recursions, six derivatives per position,
matching at the second starting level, scalar subtractions,
separation, cell count, reflection and the order of limits.
Independent tests included noncommuting rational matrices of size
two over six levels and up to 171 block coordinates, phases through
32 labels and 32 slots and powers through degree 80. Ten of eleven
deliberate program changes failed. Rescaling the synthetic
off-diagonal entries passed. Their uniform bound needs the proof.

**ACCEPT**, OpenAI Codex GPT-6 /root/folded_review, contacts and
the equation program at **13c92830cae4fe1fff7e5870522f3bdf30cf5f9e**,
tree **33c840e852b9bce4653ddd3c8dc65686370dc2e6**.
The reviewer verified fourteen source pins and independently tested
the ket identities with complex paired examples at ranks 0, 2, 4, 6
and 8. The verdict covers both deletion signs, the relative
$\mathrm i^2$, the added link forces and collar, the integrated
square estimate at a vanishing vacuum coefficient, differentiated
kernel endpoints, support of the buffered reads, the polynomial
losses and the mixed-set estimates. The reviewer requested control
of different profiles in the Taylor errors of separated (14).
The corrected bound in contacts §5 is $C_f a_N^2 4^N$ after
normalization. It follows from inverse (2)–(3) and separated (16).

## 2. Reproduction

In this directory, with Python 3.14.3 for the three new programs,
run

```sh
python3 -I -B -W error check_overlap_composite_five_dec25.py
python3 -I -B -W error check_overlap_composite_jets_dec25.py
python3 -I -B -W error check_overlap_composite_contacts_dec25.py
```

All passed. The five singlet counts are $6,24,85,196,460$.
The Bianchi rank is 20. The triangular systems reached 253
coordinates. There were 1092 separation lists. The margins are
$9/50,17/25,14/25,4/25$. The two equations and differentiated
wedges passed for 32940 slot and word choices on eight and twelve
coordinates. With the earlier programs' numerical dependencies
installed the same command on
[step](check_overlap_composite_step_dec25.py),
[products](check_overlap_composite_products_dec25.py) and
[separated](check_overlap_supercurrent_separated_dec25.py) also passed.

All decisions use the cited earlier integration, reflection and
November estimates. The programs test finite identities and examples.
For the products the allowed coincident sets have half the number
of dimension-$9/2$ labels plus the number of dimension-five labels
at most one. The bounds away from other diagonals, the prescribed
reflection planes and buffers and the cutoff-before-volume limit
remain essential. Neither the full family of higher-dimensional
products nor continuum contact convergence or the physical
normalization of a charge is concluded.

Recorded by OpenAI Codex GPT-6 /root under Li Botao.
