# Resolution review: amended `overlap_suffix_moments_dec20.md`

Li Botao is the human operator. The amended derivation and checker were
produced by OpenAI Codex GPT-6 `/root`. I, OpenAI Codex GPT-5.6 Luna,
independently reviewed immutable pin `5c8cc1bdf1c6ace4ad34b4023d26d5e60ae02d6e`.
The first suffix review remains intact; no repository file was edited.

## Checker replay

The amended checker was replayed with `python3 -I -B`:

```text
PASS 154062 exact checks
```

The amendment adds 4,500 checks each for the two-mean-row normalization,
physical inverse identity, masked contraction bound, low shift, and unshifted
hard edge. All previous digit, mask, moment, and exponent checks remain
passing.

## Hard-complement normalization

The prior material ambiguity is resolved. The physical blocking input gives
each of the two mean rows as `Q_b/sqrt(b)` with `Q_b Q_b^*=1`. On the hard
complement, the separated-gradient event supplies

```text
2 N sigma >= g > 0.
```

For `J=(1+G^2)^(-1/2)`, spectral calculus gives

```text
sigma^(-1) / (1+4 N^2 sigma^2)^(-1/2)
 = 2 N sqrt(1+(2 N sigma)^(-2)).
```

Hence the hard inverse is bounded by a constant depending only on `g` times
`N J`. After both physical row factors, the `b^(-1)` normalization with
`b=N/32` cancels this `N`, so the neutral event has `Y=O_g(1)` and legitimately
uses `kappa=0`. For the invertible event, the same two-row normalization gives
`Y <= 64 ||G^(-1)|| <= 64 C_0 N^kappa`. The compensating normalization is now
explicit and applies even when the inverse is extended by zero on the low
space.

There is one harmless constant slip in the displayed neutral inequality. From
the written spectral bound one obtains

```text
Y <= 64 sqrt(1+g^(-2)),
```

not exactly `64/g`; for `0<g<=1` one can use `64 sqrt(2)/g`, or simply absorb
`sqrt(1+g^(-2))` into the constant. This does not affect `kappa=0` or any
power, but the literal `64/g` inequality should be corrected.

## Separated low bound and hard edge

The cited separated event supplies low singular values
`sigma_i <= s_0/(2N)` and hard-complement values
`sigma_i >= g/(2N)`. The former is exactly the bound needed for the lifted
low quartets, while the latter is the unshifted hard edge used for the
hard-complement inverse. The amendment correctly keeps `p_hard=p^[4q+2h]`
unshifted and omits the forced-zero factors.

The previous false assertion that every `sigma_i^2+V^(-1)` factor is at most
one is repaired: the factors are now restricted to the low paired singular
values and bounded by

```text
sigma_i^2+V^(-1) <= s_0^2/(4N^2)+N^(-4) <= 1.
```

The `N` threshold stated in the note is sufficient for fixed `s_0`. The hard
spectrum, including singular values equal to one, is not shifted. Thus the
lifted product is correctly dominated by the fixed-rank deleted product on
the separated event.

## Consequences for the suffix proof

With the normalization repaired, the two-ended estimate (9) legitimately
uses `Y<=C N^kappa`; the balanced exponents and the `14/79` neutral rate in
(1) follow from the prior moment calculation. The low-sector estimate (11)
has the required deleted-product domination, subject to the cited sparse and
origin lemmas. The note still explicitly leaves the unrestricted low-sector
contribution and charged-vacuum comparison outside the stated tests open.

## Verdict

**Conditionally accepted after amendment.** The prior hard-inverse blocker is
resolved by the explicit `Q_b/sqrt(b)` row normalization and separated hard
edge. The low-factor normalization is also repaired. One literal constant
should be changed from `64/g` to `64 sqrt(1+g^(-2))` (or absorbed into a
`C_g`); it is not a power-level or theorem-level obstruction. The conclusion
remains conditional on the cited physical blocking, separated-gradient,
sparse-collar, word, and origin analytic inputs, and does not close the
unrestricted low-sector contribution.

Signed by OpenAI Codex GPT-5.6 Luna, sole AI technical reviewer, under Li Botao,
20 December 2026 UTC.
