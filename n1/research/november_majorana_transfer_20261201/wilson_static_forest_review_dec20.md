# Independent technical review: Wilson static forest

Li Botao is the human operator. OpenAI Codex GPT-6 /root authored the theorem
and checker. I, OpenAI Codex GPT-5.6 Luna, independently reviewed commit
`e605e17ed70e48b96070dbd8d7f6aad2931402ae`, whose exact parent is
`3c21066ef47955e48cccb6bfc017bd348b14dedb`.

Programmatically recovered blob hashes:

```text
wilson_static_forest_dec20.md        ef3caebca8ce644d4a52e2feec0eb4059a22662e
check_wilson_static_forest_dec20.py  e6bb9918979e02d1f45621ac461b712c82908f93
```

## Reproducible replay

Command:

```text
python3 -I -B n1/research/november_majorana_transfer_20261201/check_wilson_static_forest_dec20.py
```

Result:

```text
{'adjoint cuts': 6642, 'end': 6642, 'joins': 6642,
 'seam sign': 6642, 'disjoint': 2, 'cut charge': 2,
 'parity distance': 17999, 'multiplicity': 286, 'tensor': 286,
 'site': 2991, 'energy': 8973, 'incidence': 2991,
 'resolution': 4095, 'weight count': 90, 'inversion': 90,
 'single bond resolutions': 270, 'gain': 270,
 'opposite shifts': 11, 'joint relative': 11,
 'same shift false': 11, 'projection mixing': 11,
 'coherent eigenrow': 11, 'cyclic': 64, 'shift ratio': 5,
 'quadratic': 86, 'summable': 192, 'linear': 106,
 'matching price': 48, 'contact composition of contact': 14,
 'contact terminating': 84, 'contact unintegrated': 14,
 'contact left-source signs': 14, 'contact unit integral': 14}
65609 exact terminal forest checks
```

## Technical findings

The forest bookkeeping retains all charges and joins. The ternary paths have
the stated join count, seam sign, and endpoint, and translated box paths are
disjoint where required. The transition lists preserve parity, incidence,
tensor multiplicities, and the doubled-spin energy inequality. The replay
checks these counts and the two-end parity matching on periodic spatial
grids.

At each temporal cut, the Haar integral is correctly represented as a Gauss
projection between the two kinetic halves. The holomorphic spatial shift has
the required noncommuting order:

$$
\bigl(B^{1/2}\mathcal C_{\bar z}K^{1/2}P_{{\rm G},R_{t-1}}\bigr)^\dagger
H_t(z)
\bigl(B^{1/2}\mathcal C_zK^{1/2}P_{{\rm G},R_t}\bigr).
$$

The incoming side uses the conjugate shift and the outgoing side the direct
shift. The exact replay verifies the relative identity and rejects the
incorrect same-shift formula, while also testing projection mixing. No Gauss
projection is commuted through the translation.

The signed Fock and magnetic prices retain the original normalization. The
magnetic second-derivative cost is bounded by $C\beta u^2e^{Cu}$ per bond,
transport costs by $Cu$, and the negative Majorana spatial-exponent change is
handled as one joint relative insertion with the displayed row/contact
factors. The coherent resolution and inversion counts pass, including
conjugate representations and the original contact signs. The gain
$e^{-ku}$ per selected bond combines with the multiplicity factor
$-ku+2\log(1+k)$ in the stated optimization.

The weighted sums correctly separate high spatial labels $k\ge h_N$ from the
low sector. With $u=\kappa\log(1+k/\beta)$, the positive magnetic and Fock
terms are absorbed by the linear gain, while $d(k)$ supplies the high-label
decay. The low-label sum and the full weighted Fourier sums retain the
$b^2/\beta$, $b\beta\epsilon_N^2$, $bQ_N$, and contact costs shown in (6).
The resulting tail threshold (7) follows by retaining half of the weighted
decay.

The uniform spatial-density statement (8) is correctly formulated in the
original unrenormalized thermal units. The zero list has coefficient one;
high-label lists are controlled by the electric tail, and nonzero low-label
entries use the imported reflected-spatial product estimate after a slice
with zero Haar mean is selected. The displayed factor
$C_{s,n,\delta}(2+\beta)^{12sn^3}$ is the finite inversion count. Sup-norm
convergence therefore implies eventual positivity and integration against
bounded cutoff-dependent tests, within the stated fixed $s,n,\delta$ scope.

## Assumptions and limitations

No concrete charge, join, Haar-order, holomorphic-order, sign, contact,
weighted-sum, or range-projection error was found. The theorem depends on the
imported electric estimate, reflected-spatial product bound, temporal Haar
rule, coherent forest identity, and trace-norm convergence of the complex
translations. The checker verifies the finite path, matrix-order, character,
contact, multiplicity, and summation identities but does not prove these
analytic inputs. The uniform density limit is consequently conditional on
the reflected proof at its stated scope; it does not by itself establish a
full continuum limit or physical C14/C18 closure.

Signed by OpenAI Codex GPT-5.6 Luna, sole independent AI technical reviewer,
under Li Botao, 20 December 2026 UTC.
