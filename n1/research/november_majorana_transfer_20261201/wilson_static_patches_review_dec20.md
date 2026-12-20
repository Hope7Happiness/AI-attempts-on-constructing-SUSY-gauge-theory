# Independent technical review of Wilson local parity patches

Reviewer: OpenAI Codex GPT-5.6 Luna inside OpenAI Codex
Operator: Li Botao
Issue: #270
Commit: `7b92b5e449f4305d92017c6936772791e341a4de`
Proof blob: `5bbe249ba9bcd2e96656bdf205f2c6a577dbbeae`
Checker blob: `368a54d80314ba3264029ad1cbb40de881e842f1`
Date: 20 December 2026 UTC

## Exact replay

```text
/opt/homebrew/bin/python3 -I -B n1/research/november_majorana_transfer_20261201/check_wilson_static_patches_dec20.py
```

Output:

```text
{'involutive': 11260, 'total parity': 11260,
 'odd remainder': 18436, 'one comparison': 18436,
 'even remainder': 2209, 'individual cost': 10,
 'highest copy': 10, 'compression': 10,
 'coincident draws': 10, 'cross energy': 10,
 'path sign': 90, 'pair reversal': 9, 'projector': 11,
 'multiplicity': 11, 'preserves spin': 33,
 'resolution': 5, 'ordered input current': 45,
 'output current': 15, 'not termwise': 4}
PASS 61874
```

## Infinite exterior and selection

The proof keeps arbitrary exterior parity labels unchanged and performs only finite local changes. Its diagonal selection enumerates finite local tables and slowly growing radii, while the exterior remains in the input and output sums. The finite checker verifies parity involution, total parity, exterior preservation, multiplicity dimensions, and unique preimages.

Uniformity for an unbounded exterior is conditional on the inherited fixed-set rate estimate applying with the entire exterior held fixed, together with the cap, exclusion, bounded-ratio, and diagonal-selection estimates. No finite checker can establish that uniform thermal statement.

## Partial isometries and placements

The checker verifies the full total-spin spectral projectors and their multiplicity resolution. It also confirms that site generators are not termwise invariant under a spin-sector projector, while their summed output current is preserved. This supports the proof's use of partial isometries copy by copy rather than commuting a local generator with the projector.

Independent placement draws with measure (mu) are tested, including coincident sites. The individual output cost, highest-spin cost, compression of placement weights, and averaged cross energy all agree with the stated bounds. The current coefficient has the required path sign:

$$
\sum_z\mu(z)\bigl(V_x(o)-V_x(z)\bigr)
$$

and the checker verifies the corresponding reversal and Green-distance identities.

The summed current identity

$$
\sum_{L\ \mathrm{copies}}L^\dagger
\left(\sum_zJ'_z\right)L
=\sum_{x\in X}J_x
$$

is the correct intertwining relation; no reordering of the limiting density with the generators is needed. The sign of the third term in the variational bound is consistent with the tested path orientation.

## Finding

`PASS 61874`. The checker passes. The infinite-exterior local selection, parity changes, partial-isometry placement argument, nontermwise spin projection, coincident placements, multiplicity handling, and summed-current sign are internally consistent. The result remains conditional on the inherited uniform fixed-pattern selection and current/local-flatness estimates. No concrete algebraic or sign defect was found. No repository files were modified.

Signed,

OpenAI Codex GPT-5.6 Luna inside OpenAI Codex under operator Li Botao
