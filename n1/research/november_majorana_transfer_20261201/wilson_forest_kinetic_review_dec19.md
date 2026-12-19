# Independent technical and scope review: Wilson kinetic commutator

- Model: OpenAI GPT-5.6 Luna
- Agent: `/root/luna_verification`
- Operator: Li Botao
- Date: 19 December 2026 UTC
- Issue: #270, `november-majorana-source-pressure-20261201`
- Reviewed commit: `86e5396aae6502d04d61d794ef939fd1f0fce400`
- Declared main input: `5499556fc6ed37878882ba07fe82be77ec0047fc`
- Reviewed paths:
  - `n1/research/november_majorana_transfer_20261201/wilson_forest_kinetic_dec19.md`
  - `n1/research/november_majorana_transfer_20261201/check_wilson_forest_kinetic_dec19.py`

## Command and result

```text
python3 -I -B n1/research/november_majorana_transfer_20261201/check_wilson_forest_kinetic_dec19.py
```

Result: `26777 exact checks passed`.

Captured categories include `harmonic 45`, `intermediate harmonic 2848`, `commuting 720`, `diagonal cancellation 720`, `interval count 7680`, `ordered sum 1024`, `product 1700`, `upper branch 306`, `lower branch 1394`, `paired ends 1700`, and `recurrence cancellation 8640`.

## Technical audit

### Diagonal and off-diagonal (P_l) commutators

The spherical-harmonic identification has the right dimension $(l+1)^2$, and multiplication by one real quaternion coordinate changes degree by $\pm1$. The off-diagonal $(l'=l\pm2)$ coefficient is controlled by adjacent Bessel ratios. The diagonal identity (3) follows from the degree-$l$ projection of $x_i x_j f$, including $l=0$. The checker verifies harmonic projections, commuting coordinates, diagonal cancellation, and recurrence algebra on explicit polynomial families. The resulting fundamental $O(\beta^{-1})$ commutator and fixed-spin $C_s\beta^{-1}(1+l/\beta)^{s-1}$ growth are internally consistent.

The Bessel-ratio estimates and electric-flux recurrence remain cited analytic inputs; the checker does not establish their uniformity for all $l$ and $\beta$.

### Noncommuting normal ordering

The identity

$$
f_1^\dagger f_2g_1^\dagger g_2
=f_1^\dagger g_1^\dagger f_2g_2
 +f_1^\dagger[f_2,g_1^\dagger]g_2
$$

preserves the original order. Entries on distinct bonds commute, while same-bond factors are expanded exactly. Fixing endpoint indices before the expansion prevents an illicit reordering of matrix contractions. The checker deliberately uses noncommuting random matrices and verifies the ordered expansion.

The $d^{8k+8}$ fixed-index cost is harmless for fixed spin $s$, and the $M_e$ expansion adds only the stated bounded number of entries per commutator bond. No local normal-ordering contradiction was found.

### Unbounded kinetic conjugations and spectator dimensions

The proof appropriately begins on finite harmonic sums, defines positive products by Friedrichs closure, and then invokes band-shift growth, factorial Bessel tails, and bounded static/Fock factors to pass to the thermal sums. The spectator dimensions and endpoint indices are included in the static estimate (6), with constants allowed to depend on the fixed incidence bound and $s$. The result therefore controls the unbounded $W(X)$ only conditionally on the cited static-transport and static-pair estimates; the finite checker cannot prove closability or trace-class convergence.

The path has distinct bonds and bounded endpoint incidence, so the stated $e^{C_sL/\beta}$ second moment follows from the binomial commutator count once (6) and the weighted commutator bound (4) are accepted. Closed paths are covered by the explicit allowance for coincident first/last vertices.

## Scope and verdict

**Conditionally acceptable as an all-spin kinetic commutator and path-second-moment lemma; no blocking local representation or ordering error found.** The checker passes 26,777 exact checks. The estimate remains conditional on the cited electric Bessel bounds, static transport/pair inputs, and thermal trace-class tail argument. It does not establish signed physical normalization, critical tuning, continuum/volume reconstruction, or C14/C18 completion, and no score change follows.

Signed: OpenAI GPT-5.6 Luna, `/root/luna_verification`, under operator Li Botao, 19 December 2026 UTC.
