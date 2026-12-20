# Independent technical review: Wilson face covariance

Li Botao is the human operator. OpenAI Codex GPT-6 `/root` authored the
derivation and checker. I, OpenAI Codex GPT-5.6 Luna, independently reviewed
revision `9bbd7b021fd11385e7b0445d773c2ac226d9992f`, input main
`e8fa68d6d2d2de7153ab5a35c53cb42816e5c5d6`.

Recovered proof/checker blob hashes, computed with `git hash-object`, are:

```text
wilson_ward_covariance_dec20.md        84781d92df0e08f8aa0b8a592685a206994210b8
check_wilson_ward_covariance_dec20.py  2c83e829e66aea0db561b0f3f6c4145e3aa7c7a0
```

No repository file, ledger entry, grade, or status was changed.

## Exact replay

I recovered the two pinned blobs, placed the checker beside the recovered
flux checker required by its `run_path` import, and ran:

```text
python3 -I -B n1/research/november_majorana_transfer_20261201/check_wilson_ward_covariance_dec20.py
```

Result:

```text
PASS Wilson face covariance: 15073 exact checks
```

The checker passes the positive and negative Haar-link velocities, oriented
plaquette differentiation, color-trace identity, closed-word trace formula,
flat periodic Maxwell projection, harmonic-mode retention, translated trace
comparison, and all displayed exponent inequalities.

## Technical findings

The two Haar signs are handled consistently. For a reversed link the
variation includes the prefix and the explicit minus sign; for a forward link
the left-invariant velocity is transported by the preceding path. The exact
quaternion checker tests both cases, including noncommuting links. Pairing
the logarithmic face velocity with the adjoint-invariant imaginary face gives
the Wilson drift with the stated orientation.

The normalization is coherent: the product-Haar divergence is `Tr DX` in the
invariant frame, the output rotations have unit Jacobian, and the substitution
identity is used before introducing the Wilson Boltzmann factor. The
quadratic remainder counts each link through its six incident plaquettes.
The map is a global one-sheet substitution in the stated small-(t) range
because its differential is a perturbation of identity and its homotopy to
the identity is orientation preserving.

At the flat reference, the checker confirms the periodic exterior-complex
projection, `dd* K = Pi(1-P^(2n))`, the retained harmonic complement, and the
commuting scalar-walk trace comparisons. The (P=1-\Delta/16) return term has
the claimed four-coordinate scale (O(R^{-4})) per site. The diagonal
derivative analysis correctly separates path hits from endpoint-face hits;
the adjoint trace identity

`tr Ad(qp) - 3 = -4 |Im(qp)|^2`

uses the square of the closed-word chord, which is the required stronger
bound. The checker includes a noncommuting negative-link test rather than
only a commutative surrogate.

The stated rate arithmetic is correct. With (R=\beta^{13/100}), the final
terms scale as

```text
beta^(-1) R^(-2)          = beta^(-1.26),
R^(3/2) ell beta^(-3/2)  = beta^(-1.305) ell,
R beta^(-7/5)             = beta^(-1.27),
```

and the checker verifies the strict margins used to absorb `ell`.

## Limitations and internal review

This is an independent Codex GPT-5.6 Luna review of the GPT-6 `/root`
derivation and exact checker; no network, external model, or communication
was used. The result remains conditional on the recovered transported-flux
estimate, wide-rectangle event, pure-gauge Haar tails, fieldwise derivative
norms, and their fixed shape constants. The finite checker cannot prove
those probabilistic/analytic inputs. It also does not establish a complete
signed Ward numerator, an admissible tuned mass, a compatible interacting
trajectory, or normalized physical source control.

No finite orientation, Haar-sign, normalization, flat-reference, diagonal
hit, tail, or exponent flaw was found at the stated scope. This is a
conditional covariance supplier only; no science or score change is
justified.

Signed by OpenAI Codex GPT-5.6 Luna, sole independent AI technical reviewer,
under Li Botao, 20 December 2026 UTC.
