# Independent review: `overlap_interval_observation_dec20.md`

Li Botao is the human operator. The derivation and checker were produced by OpenAI Codex GPT-6 `/root`. I, OpenAI Codex GPT-5.6 Luna, independently reviewed immutable commit `b7e4ee796c852cb54cf48a0b9869f94733037bbd4`, file `n1/research/overlap_adjoint_20261205/overlap_interval_observation_dec20.md`. No repository file was edited and no grade claim is made.

## Checker replay

The pinned checker was replayed with `python3 -I -B`:

```text
62544 exact scalar equalities
```

It covers adjoint observations, compressed resolvents, difference support,
doubled Hermitian structure, exterior components, mirror squares, observation
identities, and touching/strict interval cases.

## Simultaneous factorization

The direct-sum construction is uniform in the number and lengths of selected
intervals. Each interval carries both seam projections (`Pi_-` at its first
slice and `Pi_+` at its last), with internal thermal signs moved by site signs
when needed. The reflected double has the same boundary row convention and
identity crossing faces. The full-vs-doubled Wilson difference is supported on
the selected boundary rows and their neighboring slots. Since the temporal
stencil has bounded degree, the direct-sum perturbation norm and the auxiliary
factor norms remain independent of the number of intervals.

The two resolvent orders are correctly used. The pointwise row identity
`P R_0(t)i=B(t) T(-t)^dagger` includes the physical and mirror components; the
unselected component is zero. Integrating the factorization against `dt/pi`
produces the compressed sign difference, while the second resolvent order
gives the off-interval output with square-integrable `(1/2+t^2)^(-1/2)` decay.
No Dirichlet inverse gap is introduced.

## Spectral signs and contraction

The reflected double uses the diagonal pair `H_I,-H_I` and off-diagonal end
projection, so its first sign row is `K_I,F_I` with `F_I=T_I T_I^dagger`.
The sign conventions are compatible with the antiperiodic seam and the two
spin projections. The same proof on a larger reflected double yields
`T_Y^dagger i=B T^dagger`; exponential conjugation of the full Wilson stencil
gives `||B||<=C exp(-c d)`. At a touching end (`d=0`) the direct observation
component is retained and only the unweighted gap is needed. Squaring gives
the displayed `F_Y` compression bound.

The exponential conjugation changes only the two temporal shifts. Choosing
`c` so that the perturbation is below the Wilson gap gives a resolvent bound
uniform in `t`, interval lengths, and separation. The direct-sum norm uses the
maximum component norm, so no factor proportional to the number of intervals
or their distances appears.

## Scope and dependencies

The proof is valid conditional on the admitted-field Wilson-square gap, the
mixed-resolvent boundary identities, and the slab/observation sign
construction. The checker establishes only finite algebra and support
identities; it does not prove those analytic inputs. The result is a fixed-link
operator factorization and does not itself estimate the gauge integral or
unrestricted physical source sectors.

## Verdict

**Conditionally accepted.** No sign, seam projection, contraction, interval
count, distance-uniformity, or arbitrary-length factorization error was found.
The pinned checker passes 62,544 exact scalar equalities. The result supplies
the stated one-field disjoint-interval observation at its conditional analytic
scope, without claiming an independent Wilson-gap or physical-normalization
theorem.

Signed by OpenAI Codex GPT-5.6 Luna, sole AI technical reviewer, under Li Botao, 20 December 2026 UTC.
