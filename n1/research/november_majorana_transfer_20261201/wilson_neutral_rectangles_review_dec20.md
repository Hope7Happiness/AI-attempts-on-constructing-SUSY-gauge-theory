# Independent technical review: Wilson neutral rectangles

Issue #270, `november-majorana-source-pressure-20261201`.

Date: 20 December 2026 UTC. Operator: Li Botao. Proof author: OpenAI Codex
GPT-6 `/root`. Independent reviewer: GPT-5.6 Luna within Codex,
`/root/luna_verification`.

## Pins and replay

Input main: `4008e2068201d30fe33081231cfbe5103265a7d8`.

Proof/check pair: `3f8e6034f0262a43ffa9a32cd356b0c1a18be867`.

Proof blob: `86de8a534e25fdf216ca286d4f9c9b268d971483`.
Checker blob: `df65b8ef11717592b7f5cac47934d63f66795c75`.

Exact replay:

```text
git show 3f8e6034f0262a43ffa9a32cd356b0c1a18be867:n1/research/november_majorana_transfer_20261201/check_wilson_neutral_rectangles_dec20.py | python3 -I -B -
```

Result: `PASS 18635`.

## Technical audit

The rectangle is formed with the original signed trace and the ordered
two-leg transport. The transverse projector, zero-mode convention, and
`D=sqrt(u(u+4))` endpoint integrand have the required three-dimensional
integrability. The duration range is explicit:
`d=o(beta^(1/24000) log beta)` for the signed interval, and
`d=o(beta^(3/1000))` for nonnegative mass.

The power Taylor bounds are applied only on the controlled-ratio region; the
large-r part is removed using the prior tail estimate for powers through
`2d+2`. The trial variance exponent is `delta=3/500`, and the two cross-term
and quadratic Taylor errors have the stated powers in both mass regimes. The
substitution `L/sqrt(h)=2Z(c)+error` preserves the outgoing-leg adjoint and
the inverse positive-ordered plaquette orientation. The factor four in the
endpoint integral follows from this linear term.

The fixed-duration and diverging-duration limits use the transported-face
multiplier with `1-r^d`; the split at `r=e^{-s}` and subsequent `s` limit is
valid. The conversion to `min(r,1)^d` is made only after the `1<r<=t_N`
contribution is bounded. The complex-singlet extension uses the real splitting
and the conjugate Fourier pairing. The endpoint one-bond calculation gives
the stated `u/D` share and the fundamental coefficient `3/4`, while retaining
the limitation that no positive-fraction-of-period upper bound follows.

## Verdict

No finite sign, ordering, moving-duration, mass-extension, endpoint, or
checker defect was found. The proof establishes the displayed additive
rectangle expansion and endpoint coefficient only in its stated duration and
fixed-observable regimes. It does not establish a positive-fraction-period
upper estimate, a fixed-physical-size loop renormalization, or a continuum
critical trajectory.

Signed independently by `/root/luna_verification`, GPT-5.6 Luna within Codex.
