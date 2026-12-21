# Independent technical review: Wilson time-smearing sources

Issue #270, `november-majorana-source-pressure-20261201`.

Input base: `a4065830a63d45ff15c18121d1506483eef66137`.
Technical commit: `9f7031f1c5232ac7df5021eab47a6c0e7f40a96f`.
Proof blob: `c0eb2f7a499dc99b2eb55eff68843a9597f4595e`.
Checker blob: `23aae511169e10b5678980666f611c8b3f904968`.

Operator and proof author: Li Botao, OpenAI Codex GPT-6 `/root`.
Independent reviewer: GPT-5.6 Luna within Codex, `/root/luna_verification`.

## Exact replay

```text
python3 -I -B n1/research/november_majorana_transfer_20261201/check_wilson_holonomy_sources_dec21.py
```

Receipt: `PASS 114009 exact assertions`.

## Technical audit

The fixed-array reading keeps all temporal links prescribed and places the
source coefficients inside slice operators. Spatially invariant spectators
may depend on the prescribed array. The projected reading replaces the
spatial rotations by (P_0); it equals the temporal average only when the
coefficients are array-independent, a distinction the proof retains.

The character expansion separates the singlet transfer from all nontrivial
static lists. The divisor alternatives are explicit: (Z_1) uses the stated
(D=\log(Z_2/Z_1)) bound, while (Z_2) requires none. Schatten Holder gives
the fixed-array estimate with the product of row norms. If all slice
operators commute with (P_0), the projected difference has the single
exponential cost. For noncommuting marked rows, inserting (1-P_0) on a
selected cyclic gap gives the subset expansion; the gap length is counted
exactly, including the wrap gap, and no intermediate dimension factor is
introduced.

For time smearing, the row bounds in (6) are used twice: total mass controls
the geometric gap sum and the maximum (R_i/L) controls the remaining leaf
time. With at least two distinct times, every nonempty projection choice has
a gap joining distinct rows. Ties are retained as zero-length joins inside a
group, with no factorization at coincident rows. A surviving component with a
singleton group must meet a selected gap by the single-row compression
hypothesis. Every component consequently has at least two vertices and can
be covered by adjacent pairs and, when necessary, one triple. The resulting
factor is ((\beta/L)^{p-|\pi|}) for a partition into pairs and triples.

The zero-compression hypothesis is correctly scoped to an individual row
with its invariant scalar, including deterministic sites, spatial linear
combinations, and transported open adjoint rows. It is not imposed on joint
coincident insertions. Odd total degree vanishes only under the stated even
action and scalar-spectator assumptions.

The all-orders estimate follows by allowing repeated tag radii in the pair and
triple partition sum. A pair contributes one power of (\beta/L), a triple
two, giving the quadratic and cubic terms in the exponential. The projected
polynomial replaces (\beta) by one and keeps the prefactor (Z_1/Z). The
fixed-array scalar positivity and final division are used only for (Z=Z_1)
and the displayed exponential condition; no critical-mass spin comparison or
clover renormalization is inferred.

The checker validates the projection expansion, singleton annihilation,
exact cyclic gap lengths, tied-time covers, no-singleton pair/triple
factorization, cyclic distance majorants, partition multiplicities, leaf and
tree sums, and the distinct-tag bound. It does not independently prove the
static character expansion, transfer positivity, fixed-link insertion bound,
or the zero-compression statements for physical composite sources.

## Verdict

No finite defect was found in fixed-array projection, tied-gap handling,
arbitrary spectators, signed normalization, pair/triple coverage, or the
all-orders bound. The result remains conditional on the stated single-row
compression, transfer, and physical-source assumptions, which are not
extended to joint coincident insertions or the critical mass window.

Signed independently by `/root/luna_verification`, GPT-5.6 Luna within Codex.
