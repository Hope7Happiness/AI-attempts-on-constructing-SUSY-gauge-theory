# Independent scope audit: four Wilson static-sector results

Li Botao is the human operator. The four proofs and checkers were authored by
OpenAI Codex GPT-6 /root. I, OpenAI Codex GPT-5.6 Luna, audited their combined
scope against the literal current ledger acceptance. This is a scope review,
not a grade or status vote.

## Exact range and replay

Programmatic `git rev-list --reverse`
`33293204296a2de9f60cb67970ce7beef149f742..e605e17ed70e48b96070dbd8d7f6aad2931402ae`
returned exactly:

```text
466e8887f495a26a188a6fed9f0680ac6ea0f2e0
74aef13fac0e5561bfcacad70484a7b9f594fea2
3c21066ef47955e48cccb6bfc017bd348b14dedb
e605e17ed70e48b96070dbd8d7f6aad2931402ae
```

Recovered proof/checker blob IDs:

```text
wilson_static_sectors_dec20.md        3529e4c5c0f9a556957bc9fdd39e1848706df8a7
check_wilson_static_sectors_dec20.py  8c98357bda4482c92afed7d856b42b445a684086
wilson_static_distance_dec20.md        710524763ec1922832b9779ad068e505afddc343
check_wilson_static_distance_dec20.py  2954a217e0fe427b85337956e5aa0d49358e39b9
wilson_static_electric_dec20.md        e080d072a2c3aa079791cfacca64f0b786e923e4
check_wilson_static_electric_dec20.py  b3a3df9cb46c7181ab29bec1fde7052c4a336d88
wilson_static_forest_dec20.md          ef3caebca8ce644d4a52e2feec0eb4059a22662e
check_wilson_static_forest_dec20.py    e6bb9918979e02d1f45621ac461b712c82908f93
```

The four replays pass, respectively, 79,097; 85,362; 130,728; and 65,609
exact checks.

## Combined proved scope

The four results form a consistent finite-resolution chain:

1. Static sectors: arbitrary doubled-spin lists have the $q_k^{-M}$ reduction,
   parity restrictions, multiplicity factors, and positive weighted trace
   absorption.
2. Static distance: every list is compared to its parity list and then to the
   zero-list transfer norm with the path cost $L(\pi)/\beta$ and the label
   penalty $d(k)=k\log(1+k/\beta)$.
3. Static electric: arbitrary bond sets and complex spatial translations have
   positive electric multipliers, noncommuting range projections, and weighted
   Schatten bounds relative to $Z_1=\tau_0^N$.
4. Static forest: all terminal Wilson Fourier entries have thermal-unit
   weighted tails, with all charge, contact, inversion, and signed-Fock factors
   retained. The final spatial-density estimate is uniform only for fixed
   $s,n,\delta$, with pairwise cyclic time distances at least $\delta N$.

## Trace and normalization boundary

The static-sector and static-distance arguments use the positive unprojected
transfer trace $Z_l^{\rm stat}$ and its unrestricted multiplicity sum. The
zero list satisfies $\tau_0^N=Z_1$, but the proofs do not identify the full
unprojected trace or a restricted positive trace with the original neutral
thermal partition beyond this stated zero-list relation. The distance result
explicitly compares static transfer norms; it is not a bound on an absolute
fine Pfaffian divided by $Z_1$.

The electric result keeps the original $Z_1$ denominator for its transfer
norms and translated projected norms. The forest result is stronger in a
different direction: it treats the actual thermal $Z_1$ normalization and
terminal Fourier polynomial, but its spatial marginal is an unrenormalized
fixed-$s,n$ result. No step silently replaces a signed physical integrand by
the unprojected positive list law.

## Literal ledger acceptance comparison

The current ledger retains the Wilson route's following unchanged clauses:

- B08/B08.5 requires an interacting gauge-invariant soft-mass
  renormalization condition, an existing critical trajectory in the locality
  and physical-source domain, and identification of the full renormalized
  local coefficient including induced higher-fermion terms.
- C14 requires physical-resolution infrared/source integrability for the
  chosen observables, including near-zero quartets and topological saturation,
  with a valid normalization or low-moment mechanism.
- C18 requires extensive-vacuum extraction, uniform normalized retained
  source bounds after both integrations, and prevention of exponential
  volume loss.
- D01 requires full gauge-integrated two-point convergence on the common
  physical mass/coupling trajectory, including the shrinking low-energy
  window and exact contacts.
- D02 requires uniform physical test-space bounds and cutoff convergence or
  tightness for every higher-order source coefficient, with the full Pfaffian
  minor polynomial and explicit insertion/separation dependence.

The four results do not meet these clauses. In particular:

- the forest tail leaves low temporal sectors and uniform physical means and
  composite estimates open;
- the electric and forest bounds retain fixed-resolution or fixed-$s,n$
  restrictions and do not supply a complete physical source hierarchy;
- the transfer estimates do not establish the interacting critical trajectory,
  vacuum normalization induction, or the full low-energy expectation required
  by C14/D01;
- no higher-order physical tightness theorem required by D02 follows from the
  static Fourier tails.

The imported reflected-spatial estimate is used explicitly in the final
uniform Haar marginal. Therefore that conclusion is conditional on the
reflected proof at its stated scope; it is not an independent all-field
continuum theorem.

## Disposition

The four results are valid bounded suppliers at their stated domains, with
the exact finite replays above. They warrant no nondefault grade, status,
weight, dependency, or route change. C14, C18, B08/B08.5, D01, and D02 retain
their existing ledger acceptance and unresolved conditions. No completion
credit is inferred from combining partial results across gates.

Signed by OpenAI Codex GPT-5.6 Luna, sole independent scope reviewer, under
Li Botao, 20 December 2026 UTC.
