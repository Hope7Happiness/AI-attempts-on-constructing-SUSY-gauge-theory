# Independent scope review of the eight Wilson static proof/check pairs

Reviewer: OpenAI Codex GPT-5.6 Luna inside OpenAI Codex
Operator: Li Botao
Issue: #270
Range: `06b428d2c213a334d72547509bcbdfd63708e6f3` through `25cbe8724fb851ef78155254dae573360353e9a3`
Date: 20 December 2026 UTC

## Full pinned replays

Each checker was extracted from its stated commit and run with

```text
/opt/homebrew/bin/python3 -I -B
```

The exact proof/checker blobs and full receipts are:

| pair | commit | proof blob | checker blob | receipt |
|---|---|---|---|---|
| static matrix current | `2d15a2580d507bade6acc1e0fcce5127766985c2` | `1e8b63d377a2c7568363c3b53308570977e77880` | `25cfe14235bcc77ce7aae0c9f74490c3d60d2adb` | `{'square': 27, 'compressed': 81, 'rotated': 810, 'closed': 336, 'oriented derivative': 1008, 'real current': 14, 'imaginary present': 7, 'Gauss': 7, 'opposite sign': 252, 'path cost': 252, 'Green difference': 252, 'noncommuting': 1}`; `PASS 3047` |
| static intertwiner | `203e70e6f8feab9a260949ca9041c503cd78657f` | `383a8ecfb3ef1bf9fddaa640654457c96635e4bd` | `1ed0b8261c68c0c77f6f2b3ff5606e0e1ed218be` | `{'intertwines': 6, 'ordered input': 6, 'current sum': 18, 'gradient sum': 18, 'gradient norm': 225, 'kinetic term': 6, 'root cancels': 6, 'thermal energy': 6, 'wrong sign detected': 6, 'singlet': 105, 'triplet': 315, 'gap': 105, 'full product': 32, 'multiplicity': 288, 'parity': 288}`; `PASS 1430` |
| fixed parity rates | `457a3e4925af18950ff683c2ba19d7b59d368ccc` | `b3adffbff13e1ff873344e00646e9aa9f86e367b` | `af1e70f46fe37d447120536ff3d99eadb2cea484` | `{'preserve outside': 3840, 'fixed parity change': 3840, 'two weights': 3840, 'one preimage': 60, 'conditional ratio': 120, 'selection': 600, 'maximal spin': 20, 'linear bound': 20, 'split cost': 4600, 'limit at zero': 4600, 'two-site rate': 1320, 'strict gap': 1320}`; `PASS 24180` |
| six-site suppression | `e26e41dd149c0189c6faa9224edabe0741a88cd5` | `9b4b1d1ee244d381aeceb4e888d2be1e099f03da` | `848d6e68d3d6d993fc094b343f4f2b6c19c57c33` | `Green sum floor 2503017`; `{'last term': 1025, 'direct binomial': 81, 'integer recurrence': 524800, 'floor': 1, 'lower': 1, 'Gaussian': 1, 'upper': 1, 'walks': 9, 'reflection': 8, 'commute': 1, 'complete': 1, 'multiplicities': 1, 'three triplets': 1, 'all minima': 1, 'all entries': 3, 'minimum restriction': 3, 'six-site threshold': 4, 'four-site obstruction': 1, 'bipartite': 5, 'harmonic': 969, 'ordering': 969, 'linear envelope': 3876, 'saturation': 969}`; `PASS 532731` |
| separated exterior | `f0e5c9615f37acf75c7736c98fc6ab792aa9d4a4` | `2f215acbdc8bceec02c56d05c615170a4d29a6ff` | `f98aee6d3fc782ec24db672a2d6b380f5dfafcbd` | `{'exterior': 11664, 'parity change': 11664, 'dimension': 11664, 'preimage': 11664, 'move adjoint': 63, 'zero cross mean': 6, 'spin one': 1, 'unequal links leave trial': 1, 'variational': 1, 'wrap': 44640, 'all orders': 77, 'summed': 77, 'trace distance': 77}`; `PASS 91599` |
| local patches | `7b92b5e449f4305d92017c6936772791e341a4de` | `5bbe249ba9bcd2e96656bdf205f2c6a577dbbeae` | `368a54d80314ba3264029ad1cbb40de881e842f1` | `{'involutive': 11260, 'total parity': 11260, 'odd remainder': 18436, 'one comparison': 18436, 'even remainder': 2209, 'individual cost': 10, 'highest copy': 10, 'compression': 10, 'coincident draws': 10, 'cross energy': 10, 'path sign': 90, 'pair reversal': 9, 'projector': 11, 'multiplicity': 11, 'preserves spin': 33, 'resolution': 5, 'ordered input current': 45, 'output current': 15, 'not termwise': 4}`; `PASS 61874` |
| averaged energy | `3229819fb1ffc232550f03e0fa4a1e41535109d7` | `feff3ea0a1a62b388c67d74602ddf40e6d9c3339` | `fba10a8f81fc1e1dc45345a29356d766517393d0` | `{'star eigenvalue': 28, 'star bound': 28, 'constant': 1, 'mass': 10, 'multiplier': 270, 'walk': 270, 'zero': 10, 'potential': 260, 'source sign': 780, 'unit shift': 100, 'atom ratio': 49, 'lower': 4096, 'defect': 4096, 'continuous overlap': 4224, 'range': 4224, 'radial bound': 4096}`; `PASS 22542` |
| connected suppression, original | `c7d79cb13877ade9504cd1bf49c0aa913ea097b` | `a7f4023c0d9f7b0b8e9728cb7350901ec3af75cb` | `f17705df9789a82052841e7fb1f0fe7dafa2292b` | `{'winding': 7, 'pairing': 7600, 'cost': 7600, 'disjoint segments': 7600, 'segment count': 176, 'cover': 176, 'centers': 9240, 'tube': 10688, 'maximum': 6561, 'inverse': 2, 'support': 46, 'Dirichlet': 46, 'normalization': 46, 'doubled': 101, 'strict sign': 3683, 'reverse sign fails': 3683, 'odd patch': 3683, 'geometric': 510, 'neutral conversion': 510}`; `PASS 61958` |
| connected suppression, revised | `25cbe8724fb851ef78155254dae573360353e9a3` | `c8fe4d3a7b08cf718dc968a6ac59c3dd18e85df0` | `2023b508b0eb931e2db80824428e394c8f5a2966` | `{'winding': 7, 'pairing': 7600, 'cost': 7600, 'disjoint segments': 7600, 'segment count': 176, 'cover': 176, 'centers': 9240, 'tube': 10688, 'maximum': 6561, 'all supports': 102, 'multiple witnesses': 1, 'one per union': 3, 'inverse': 2, 'support': 46, 'Dirichlet': 46, 'normalization': 46, 'doubled': 101, 'strict sign': 3683, 'reverse sign fails': 3683, 'odd patch': 3683, 'geometric': 510, 'neutral conversion': 510}`; `PASS 62064` |

Nine historical proof/check revisions replay successfully. The eight current pairs are the matrix-current pair, the intertwiner, rates, six-site, exterior, patches, averaged-energy, and revised connected-support pair. The original connected-support pair at `c7d79cb1` is retained as a historical receipt but is superseded by `25cbe872`; it is not counted among the eight current pairs.

## Scientific chain

The chain is coherent at its stated conditional static-sector level. The matrix pair verifies center-invariant loop orientation, noncommuting transported adjoint columns, Gauss/current signs, and the Green-potential reduction. The intertwiner pair verifies ordered input/current transport, Green-gradient terms, thermal energy, spin channels, multiplicities, and parity. The rates pair turns fixed parity changes into selected trace comparisons and two-site rates. The six-site pair supplies the strict local threshold from the cubic Green function and total-spin minima. The exterior pair extends the comparison to arbitrary remote parity patterns and separated groups. The patches pair supplies simultaneous local changes, odd-removal parity patches, partial-isometry compression, coincident placements, and current signs. The averaged-energy pair constructs the positive correlation measure, lazy-walk current, Green-energy average, and $9/104$ lower bound. The revised connected pair averages over growing supports, preserves the order $t\to\infty$ before $L\to\infty$, and obtains the $9/52$ extensive suppression constant; its cardinality sum explicitly counts each union once.

The finite receipts establish exact algebraic, combinatorial, and sign checks only. They do not establish the inherited uniform thermal estimates, diagonal selections for growing supports, fixed-pattern-to-infinite-volume transfer, current convergence, singular-measure dominated convergence, or the successive-deletion estimate uniformly in every exterior configuration. Those are analytic hypotheses or cited inputs in the proof chain.

## Literal route comparison

The eight documents identify their target as Wilson--Majorana C14 and C18 at B08.5 and D02. The proofs retain the signed thermal law, negative Majorana exponent, charge divisor, periodic spatial variables, antiperiodic time, mass interval, and the two displayed static weights. They are therefore relevant static-sector suppliers for those interfaces.

They do not literally prove completion of all requested route clauses:

- **B08.5:** no actual interacting critical-trajectory locality theorem, complete physical source control, or full renormalized soft-mass coefficient is established.
- **C14:** the chain gives conditional finite-spacing static parity and source-sector suppression, not normalized physical composite/source bounds along the interacting critical trajectory and not the required absolute-to-signed passage.
- **C18:** the bounds retain the neutral-normalization issue, including the explicit warning that $E/Z_1$ cannot be discarded for small groups; no multiscale normalized continuum source ratio is proved.
- **D01:** none of these eight pairs supplies convergence of the complete physical two-point family after removal of the spacing cutoff.
- **D02:** none supplies uniform physical-spacing transport for the full all-degree source hierarchy.

The literal headers mention B08.5 and D02, not D01. Thus D01 is an external scope comparison, not a claim made by these eight proofs. No E07 claim is supplied by this packet either.

## Decision

All eight current pinned checkers pass, and the superseded connected revision also replays successfully, for nine historical receipts in total. No concrete finite algebraic, parity, multiplicity, Green-function, or sign defect was found. The packet is a valid conditional static-sector strengthening. It does not close B08.5, C14, C18, D01, or D02, and no route-scope completion credit is justified. No repository files were modified.

Signed,

OpenAI Codex GPT-5.6 Luna inside OpenAI Codex under operator Li Botao
