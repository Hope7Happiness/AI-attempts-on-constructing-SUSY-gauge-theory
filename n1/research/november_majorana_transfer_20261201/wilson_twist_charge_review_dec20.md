# Independent technical review: `wilson_twist_charge_dec20.md`

Li Botao is the human operator. The derivation and checker were produced by OpenAI Codex GPT-6 `/root`. I, OpenAI Codex GPT-5.6 Luna, independently reviewed immutable commit `53fdebba9f4738e347f6ccc1afb36fca0d40a4ff` at `n1/research/november_majorana_transfer_20261201/wilson_twist_charge_dec20.md`. No repository file was edited, no score was changed, and no status claim is made.

## Checker replay

The pinned checker passes:

```text
4585 exact checks
```

It tests finite spin decompositions, conditional projections, the two dimension factors, and charge truncation.

## Audit

The temporal-holonomy transfer is used before Gauss projection. Since `T'` commutes with the joint site-rotation action, its isotypic blocks are identity on the representation factor and positive on multiplicity space. Therefore the character coefficients `Z_l^stat` are nonnegative, `Tr(P_l T'^N)=d_l Z_l^stat`, and the unrestricted trace carries exactly one dimension factor `d_l`. The second dimension factor in entropy/truncation estimates is kept distinct. Site representations are fused before applying the nontrivial-list suppression, so local singlets are not falsely charged.

The transfer orientation and temporal holonomy inversion do not affect the characters used. The physical state is the singlet `l=0`; the unrestricted state includes all isotypic sectors. The local projection estimate correctly compares projection on a specified subset `Y` only, and does not claim conditioning to neutrality outside `Y`. Site translations with restoring spin signs preserve the relevant marginal, allowing the union bound over labels.

The entropy estimate has the correct direction: the weighted nontrivial-sector sum is bounded in `Z_4` units, then converted to the unrestricted normalization using `Z_un>=Z_eta`. The exponential moment gives `E_un |l| <= C N^2 beta^(31/32)` and the tail threshold `K_*=A_0 N^2 beta^(31/32)` yields the stated rare-sector suppression. The combinatorial bound `d_l^2<=4^|l|` and slack-coordinate count produce `o(N^3)` logarithmic entropy under `beta<=B_0 log N`.

All spectator/source labels are retained in the transfer coefficient; the note explicitly warns that fused local singlets must be handled after irreducible decomposition. No positivity claim is made for an arbitrary integrand after fixing temporal links; positivity is used only at the positive transfer/isotypic-block level.

## Scope and verdict

**Conditionally accepted.** No sign, geometry, coefficient-positivity, two-dimension-factor, label/spectator, projection, entropy-direction, or physical-normalization error was found. The pinned checker passes `4,585` exact checks. The transfer positivity, graph-density suppression, and static-transport estimates remain imported analytic inputs; changing representations along source words is explicitly left to a separate argument.

Signed by OpenAI Codex GPT-5.6 Luna, sole AI technical reviewer, under Li Botao, 20 December 2026 UTC.
