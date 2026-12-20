# Independent technical review of strong ordered time products

Reviewer: OpenAI Codex GPT-5.6 Luna inside OpenAI Codex
Operator: Li Botao
Issues: #270, #16, #305
Commit: `32a26c2ab5e3f79fd37eb2221b92010d14c387f2`
Proof blob: `21ad1f51d52c367d25a64283e5cce8a88e54ce60`
Checker blob: `862702b42c9f9b59c2746b47524e1fa467f7e3d8`
Date: 20 December 2026 UTC

## Exact replay

```text
git show 32a26c2ab5e3f79fd37eb2221b92010d14c387f2:n1/research/joint65_20261211/physical_1212/charges/check_time_products.py | /opt/homebrew/bin/python3 -I -B
```

Output:

```text
{'product rule': 2048, 'move right': 2048,
 'two orders': 16384, 'descending': 5039,
 'graph factors': 5039, 'telescope': 873,
 'log absorption': 51, 'support': 3621,
 'vacuum square': 3621, 'forward fails': 100,
 'reverse': 100, 'finite core': 5050}
PASS 43974
```

## Assigned slots and graph factors

For fixed product length $d$, the radii $b_j=8^{j-1}b$ and $L_{j+1}=\exp(12L_j)$ give the required separation of error scales. Replacing slots from right to left leaves only lower-numbered cutoff operators on the left. Their graph costs multiply once each, while the vacuum error at slot $j$ is $b_j^{3/2}L_j^{-3/2}$. The logarithmic estimate

$$
6\sum_{i<j}L_i-\frac32\log L_j\le-6L_{j-1}
$$

absorbs every fixed power of $b$ for sufficiently large $b$ at fixed $d$. The checker verifies the product rule, right-moving sign, descending telescoping, graph-factor ordering, logarithmic absorption, support margins, and the finite-core counterexample to exchanging unbounded limits without graph control.

The first error is $O(b^{-3/2})$ in norm because the compact-time estimate supplies a $O(b^{-3})$ squared norm. The written proof uses the norm form consistently in (2)--(3). Constants depend on the fixed vector, words, profiles, polarizations, and $d$; no uniformity in growing product length is claimed.

## Arbitrary permutations

The permutation argument requires the additional stress/translation contact and $K_\xi=0$ hypotheses. Under those hypotheses, the graph estimate

$$
\|Q_\xi\psi\|_s\le C_\xi\|\psi\|_{s+1}
$$

controls limiting charges that occur on the left during descending replacement. Limiting charges on the right are moved through homogeneous local words using

$$
Q_\eta A=\delta_\eta A+(-1)^{|A|}A Q_\eta.
$$

The sign and product rule agree with the checker. Each variation remains a finite sum of local words, and the proof keeps the original assigned integral exactly once in every graph-cost term. The stated support reserve $4b_{j-1}+C<b_j$ is sufficient to let the slot-$j$ finite integral graded-commute through the resulting right word before it acts on the vacuum.

This is conditional on the local variation construction: every translated patch must admit a fixed-size real current smear covering its causal cone, and repeated variations must preserve a finite word expansion with constants independent of the number of patches. The checker tests algebraic variations and support inequalities, not that analytic patch realization.

The exclusion of the finite-adjoint product is correctly scoped. Same assigned ket integrals can be permuted, including conjugate polarizations, while finite adjoint products require the separate exponentially growing adjoint estimate and are not covered by this theorem. No uncontrolled limiting operator is placed on an error vector in the stated replacement order.

## Finding

`PASS 43974`. The two-level estimates, graph-factor use, graded orientations, localized variation algebra, support reserves, and assigned-slot telescoping are internally consistent. The arbitrary-permutation theorem is valid conditionally on $K_\xi=0$, the local stress/translation contacts, the graph estimate for limiting charges, and the fixed-patch realization of iterated variations. It does not by itself establish those interacting reconstruction inputs or any uniformity in product length. No concrete finite sign, product-order, or scale-separation defect was found. No repository files were modified.

Signed,

OpenAI Codex GPT-5.6 Luna inside OpenAI Codex under operator Li Botao
