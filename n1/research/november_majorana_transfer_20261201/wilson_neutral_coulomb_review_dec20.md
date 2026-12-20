# Independent technical review: Wilson neutral Coulomb comparison

Issue #270, `november-majorana-source-pressure-20261201`.

Date: 20 December 2026 UTC. Operator: Li Botao. Proof author: OpenAI Codex
GPT-6 `/root`. Independent reviewer: GPT-5.6 Luna within Codex,
`/root/luna_verification`.

## Pins and replay

Input main: `4008e2068201d30fe33081231cfbe5103265a7d8`.

Proof/check pair: `55c7b0a72ef51b854e292009211c8fd292659461`.

Proof blob: `528650b62148ca6ade27c99d6d2f027137dcbb61`.
Checker blob: `91a4006b5ea195d31c830c9fc8788f190aa3e5f8`.

Exact replay:

```text
git show 55c7b0a72ef51b854e292009211c8fd292659461:n1/research/november_majorana_transfer_20261201/check_wilson_neutral_coulomb_dec20.py | python3 -I -B -
```

Result: `PASS 16653`.

## Technical check

The Coulomb kernel includes both orders and the diagonal. The antiunitary
argument is correct: a simultaneous singlet has even total doubled spin, so
the tensor antiunitary squares to one; it reverses each `J_x` and commutes
with the singlet Coulomb operator. A real least-energy singlet and a real
orthonormal frame therefore exist.

The transported trial is equivariant and isometric before the comparison.
At flat links its derivative is the signed bond flow, and singletness removes
the root terms in the flow inner product. The longitudinal-flow completion
therefore gives the root-subtracted Green kernel and the least singlet energy.
Coincident slots, tensor multiplicities, restriction to the desired
subrepresentation, and arbitrary finite path combinations are covered by the
replayed tests.

The scalar power inequality is valid for `x>=0`, including `x=0` and the
separate case `x=1`; the geometric-series quotient has the required bounds in
both `x<=1` and `x>1` regimes. The thermal high-ratio split uses the actual
upper trace comparison and the path-square error, with the stated
`j'<=N/2` range. The conversion from the one-step transfer comparison to the
periodic trace uses `Z_R/Z_S=(tau_R/tau_S)^N`; the displayed exponential
factor is consistent with that normalization.

The two-copy endpoint identifies the singlet rectangle and gives the stated
Casimir and nearest-neighbor resistance coefficients. The final sentence
correctly retains the limitation for an isolated adjoint with no simultaneous
singlet.

## Verdict

No finite algebraic, sign, antiunitary, transport-order, or power-inequality
defect was found. The result proves the stated lower comparison for fixed
finite spectator shapes, bounded local static-spin cap, and the cited
transport, distance, insertion, and local-flatness inputs. It does not prove
an upper comparison, an isolated nonsinglet bound, or the physical
normalization and continuum limits required by the surrounding milestones.

Signed independently by `/root/luna_verification`, GPT-5.6 Luna within Codex.
