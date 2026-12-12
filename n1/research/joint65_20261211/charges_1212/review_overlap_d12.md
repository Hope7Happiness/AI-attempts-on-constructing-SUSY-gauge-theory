# Scope review of adjoint overlap D12

Li Botao, operator. ChatGPT GPT-6 /root, internal AI reviewer of the
separate work by /root/overlap. Input e0db2ff6877dbcad0645d7fe72ad54e410580f7c,
issue #305. This is a same-family review. It does not certify a human
referee report, formal proof, or nondefault grade.

Reviewed ../response_1212/ files by SHA-256:

- overlap_sector_selection.md, 0ea84951c9b7cf617527fd62da80f61ad46a78b1113f7e9cff35bbc3201d9590
- check_sector_selection.py, 9db174fcd4eddc13caa42250fdb1a7d5c10c7ee768d64b1bbb29475c3f5f86a7

I read the actual massless four-space construction (blob
2360875ccd895312c3a81387a997aa24de145a33), the reflection identity
through (17) in sources20_temporal_forms.md (blob
b556461134bc79ebd40b319440b0d72159e09b34), the scope of the Wilson
comparison, and the November coreSchwarz source. I reran
`python3 -I -B n1/research/joint65_20261211/response_1212/check_sector_selection.py`.
The result was 7,300 exact assertions, broken down into 1,464 reflection,
4,212 scalar-ratio, 243 paired-selector, 225 plane and 1,156 sign checks.
They check the finite algebra, not ergodicity or positivity.

The positive object is the **actual gauge marginal** with all original
Majorana variables integrated, on its existing expanding thermal sequence.
Its countable weak-star history space is standard Borel. The cited
ergodic decomposition therefore has measurable translation-invariant
labels. The displacement estimate on rectangular averages is uniform
in their center, which allows a receding positive-time box. For two
different three-planes the commuting mean projections intersect only
on the four-translation invariants. Separability bounds the exceptional
set for each component, and disintegration gives the separate fixed-plane
statement. Neither conclusion picks the equal-time plane.

The clipped distance selector is continuous before taking empirical means.
The error required is relative to its possibly very small probability.
One can make the error smaller than that price for each fixed selector
before increasing its index. The proof does this twice, for the limit
law and the finite laws. Taking the selection limit before the scalar
normalization would not give (3). The contact calculation uses unit-mass
selected measures and the preexisting undivided equation identity, so
the quadrature error has no inverse selector-probability loss. The sign
factor in regrouping is needed even for two one-pair lists.

For (6), the component-exchange part has maximum possible negative reading
by the measurable antisymmetric sign. Fixed labels use finite maximizing
partitions. The approximation of an invariant indicator in ordinary
square mean may be translated into positive time without increasing its
error. The clipping step preserves the pointwise unit budget, so the error
in the reflected integral is bounded by twice the square-mean norm.
This supplies the lower bound without presupposing positivity in any
individual component. Conversely an arbitrary allowed reading is bounded
by one on the exchanged part and by the corresponding supremum on each
fixed component. This proves the stated decomposition. The later
contraction and projection argument uses a zero defect and is conditional.

## Decision against the unchanged acceptance

1. Select a positive-energy physical vacuum representation and establish
   the chosen cluster/extremality axiom for its local algebra, allowing
   several inequivalent vacua. The unconditional part now selects actual
   ergodic sectors, proves averaged clustering of the bounded histories
   and their balanced contact readings, and identifies the exact extra
   price of reflection exchange. Positive energy is conditional even in
   this restricted sector. Full physical D08 and D11 remain open.
2. Give infrared and boundary conditions for spatial charges and distinguish
   the vacuum from wall and string sectors. The receding selection is an
   explicit infrared boundary prescription on the original periodic-space,
   antiperiodic-time ensemble. The time width can grow arbitrarily slowly.
   This proves neither fixed-time clustering nor charge convergence, and
   does not classify extended sectors.
3. No mass gap, confinement, uniqueness across components or condensate
   value is required or inferred. The unit-line statement assumes the
   missing reflected sign within a selected component.

I accept a **default partial** for adjoint-overlap D12 on the unconditional
sector selection, cluster and boundary results. Weight one, default one
half, increment 1/2 if adopted separately. No other gate is proposed
on this evidence. In particular the reflection decomposition is not a
proof that the defect is zero. The next sign test is to bound its
positive-time witnesses for arbitrary finite histories under the actual
overlap law, then extend the construction to ordinary odd fields.
