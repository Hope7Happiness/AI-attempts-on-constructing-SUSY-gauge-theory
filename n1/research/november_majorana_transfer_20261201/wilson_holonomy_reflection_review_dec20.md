# Independent technical review: Wilson holonomy reflection

Issue #270, `november-majorana-source-pressure-20261201`.

Date: 20 December 2026 UTC. Input base:
`2723903ba33b75e43ae681bba77096e6dc7b3405`.

Technical commit: `26ef2d364215a65cc6d75472b714515bb294f336`.

Proof blob: `c495b304e6ca1cfbb85d00cd29ba7741c63edf5e`.
Checker blob: `117708bda78e3553ccf4a8e6bc300c539ab6bc17`.

Operator and proof author: Li Botao, OpenAI Codex GPT-6 `/root`.
Independent reviewer: GPT-5.6 Luna within Codex, `/root/luna_verification`.

## Exact replay

```text
python3 -I -B n1/research/november_majorana_transfer_20261201/check_wilson_holonomy_reflection_dec20.py
```

Result: `PASS 286493 exact assertions`.

## Technical audit

The rotated transfer uses one chosen antiperiodic spatial direction and keeps
the original temporal spin and charge divisor. Reversing a temporal-holonomy
winding preserves its real SU(2) character. The trace formula retains the
fermion-parity operator for periodic transfer sign and identity for the
antiperiodic sign; both commute with the slice factors. The multiplicity
formula supplies the stated nonnegative trace without replacing the signed
integrand by an absolute value.

The reflection inequality handles both parities. For even side `N=2q` the
opposite gap gives two half powers; for odd `N=2q+1` the fixed opposite slice
is accounted for by `alpha=1` and the factor `d_fix`. The Hilbert--Schmidt
norms are the reflected traces, and Cauchy--Schwarz gives the dimension factor
without taking a square root of a character. The parity-projection difference
uses the odd subspace and the dimension bound, including the vanishing case.

The unrestricted-list maximum includes sites created by reflection. Its
potential has the correct bond-label increments, while the two counting terms
control counted sites and the local spin comparison controls labels at most
11. The contradiction first eliminates labels at least 12, then all counted
labels one. The gap sum includes the odd fixed slice exactly once; the even
case has no fixed slice. The resulting maximum is the empty list, and the
positive-label exponent gives the uniform linear suppression in `|l|`.

The final sum over all labels factors into the product of geometric doubled-
spin series over `N^3` sites. The condition `log N=o(Nh)` makes the product
minus one at most `exp(-cNh)` for sufficiently large side. The final
holonomy-fixing error is explicitly retained, together with the warning that
the physical `Z_1` relative normalization still costs `Z_2/Z_1`.

The proof depends on the cited coherent gluing, static-sector comparison,
spin comparison, potential, and parity-transfer suppliers. The checker
validates both cut parities, maximum bookkeeping, signed slice products,
parity projection, and dimension factors; it does not independently reprove
those analytic suppliers.

## Verdict

No defect was found in the transfer trace, parity handling, odd-side fixed
slice, unrestricted-list maximum, rate and denominator factors, or full-label
sum. The result is a conditional suppression theorem under its cited static,
gluing, and comparison inputs. It does not by itself remove the `Z_2/Z_1`
normalization cost or close the full Wilson physical source hierarchy.

Signed independently by `/root/luna_verification`, GPT-5.6 Luna within Codex.
