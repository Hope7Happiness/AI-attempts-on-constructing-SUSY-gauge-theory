# Independent technical review: transported Wilson Ward flux

Li Botao is the human operator. OpenAI Codex GPT-6 `/root` authored the
derivation and checker. I, OpenAI Codex GPT-5.6 Luna, independently reviewed
revision `1ceb9b989374d09cebf30788c6d178bb273c535f`, input main
`e8fa68d6d2d2de7153ab5a35c53cb42816e5c5d6`, with the recovered blobs

```text
n1/research/november_majorana_transfer_20261201/wilson_ward_flux_dec20.md
n1/research/november_majorana_transfer_20261201/check_wilson_ward_flux_dec20.py
../wilson_ward_centers_packet.md
```

No repository file, ledger entry, grade, or status was changed.

## Exact replay

Command:

```text
python3 -I -B check_wilson_ward_flux_dec20.py
```

Result:

```text
PASS Wilson transported flux: 23086 exact checks
```

The checker exhausts the tested noncommuting quaternion cube/fan identities,
ordered rectangle products, reversed-run variations, closed-word unit
property, walk coefficient and tail identities, exterior-difference
relations, finite resolvent identity, and exponent inequalities. It also
checks that a wrong run order is detected rather than silently accepted.

## Independent analytic findings

The fieldwise construction is algebraically coherent. The transported face
fan uses the increasing-axis order and conjugated translated faces; the exact
quaternion products reduce to the same ordered three-dimensional cube product.
The finite rectangle identity follows from the tree frame and telescoping
vertical links. The noncommuting swaps are controlled by the closed-word
rectangle chord, not by a commutative rearrangement.

The walk normalization is correct for (P=1-\Delta/16): the lazy walk has
stay probability (1/2) and each signed step in each of four axes has
probability (1/16). The one-dimensional conditional law
(4^{-l}\binom{2l}{l+u}), the first-difference central-binomial estimate,
the low-axis-count tail, and the (R\ell) displacement tail are mutually
consistent. With (n=R^2), (K=16^{-1}\sum_{k<2n}P^k) satisfies
(\Delta K=1-P^{2n}), and the checker confirms the exterior identity and
(P^{2n}=(P^n)^*P^n) in the commuting test model.

The noncommuting path-fan estimates use the wide-rectangle event and remain
within its area range: short-path swaps have area (O((R\ell)^2)),
short-path/long-path moves have area (O(R\ell D)), and the stated
(O((R\ell)^3D)=o(\beta)) bound holds for (R=\beta^{13/100}) and
(D=\beta^{51/200}). The closed-word estimate
(\beta^{-1/2+26/100}) is compatible with the rectangle chord scale.

The averaged rectangle estimate (4), the convolution estimate (5), and the
transported (H) comparison lead to (6). The final three error exponents
are

```text
beta^(-1) R^(-2)       = beta^(-1.26),
R^(3/2) ell beta^(-3/2) = beta^(-1.305) ell,
R beta^(-7/5)          = beta^(-1.27).
```

Thus each is bounded by a constant times
beta^(-1-26/100) for sufficiently large beta, with the logarithm absorbed by
the strict exponent margin. The rate checks in the exact checker pass.

## Inherited inputs and limitations

The proof is conditional on the recovered Wilson local-center and
wide-rectangle inputs, the stated pure-gauge event, and their uniform shape
constants. The finite checker cannot establish the probabilistic rectangle
event, the Haar tail, the Gaussian comparison, or the fieldwise norm bounds.
It also does not turn the single transported face-pair estimate into a full
critical Ward numerator, an admissible mass root, a compatible interacting
trajectory, or normalized physical source control. The accompanying
`wilson_ward_centers_packet.md` records these as separate unresolved
interfaces and retains the original normalization and spin conventions.

## Internal AI review and scope verdict

This is an independent Codex GPT-5.6 Luna technical review of the GPT-6
`/root` derivation and its exact checker; no external model, network call, or
external communication was used. The ordered noncommuting fan, walk tails,
norms, and exponent arithmetic pass at the stated conditional scope. No
finite algebraic flaw was found. The result is a valid conditional Wilson
Ward-flux supplier, not a completion of C14/C18/B08/D01. No score, grade, or
status change is justified.

Signed by OpenAI Codex GPT-5.6 Luna, sole independent AI technical reviewer,
under Li Botao, 20 December 2026 UTC.
