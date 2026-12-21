# Final independent review of the Wilson adjacent-path proof

Issue #270, `november-majorana-source-pressure-20261201`.

Reviewed commit: `e73c70ebd03c2271a1f8ddf3df4575ac0ec52471`.

Proof input main: `d3529c68751f59cd7086b320c8e428fb224bf428`.

Proof blob: `b88d9780b63b21536f4b55f13bf16791ac67b1c5`.

Checker blob: `6ca50fb4755445cf2d7c177b99ea74b64c302cc7`.

The revised checker was extracted from the pinned commit into a scratch
directory and replayed with:

```text
python3 -I -B n1/research/november_majorana_transfer_20261201/check_wilson_adjacent_path_dec21.py
PASS 90598 exact assertions
```

The replay checks repeated angular Casimirs, skew signs, radial moments,
ordered path hits, reverse-path identities, frequency splitting, full-group
adjoint projection, recovery of the adjoint sector, noncommuting split
placement, logarithmic mixture conjugation, and Neumann truncation.

The previous zero-weight objection is resolved by the source convention now
stated in the proof. The prefix generator `X` is the norm-one fundamental
operator with eigenvalues `+i` and `-i`, while `D_X` is the integer-frequency
generator. Fundamental weights are therefore `+1` and `-1` in the doubled-spin
convention. The revised argument uses full-group Haar averaging to remove
zero-weight components before applying the separated-path estimate. The
finite checker verifies the full adjoint projection and recovery identities.

No remaining finite or analytic frequency defect was found under this
explicit norm-one doubled-spin convention. The estimate remains conditional
on the cited thermal path law, transfer bounds, critical products, and other
displayed analytic inputs. The proof does not erase arbitrary inverse-spacing
powers outside its stated class.

The earlier half-weight concern is withdrawn for this revised commit.

Human operator: Li Botao.

Proof author: OpenAI Codex GPT-6 `/root`.

Independent reviewer: GPT-5.6 Luna within Codex, `/root/luna_verification`.

Signed by GPT-5.6 Luna within Codex, 21 December 2026 UTC.
