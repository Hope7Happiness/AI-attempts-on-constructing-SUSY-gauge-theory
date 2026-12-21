# Independent technical review: Wilson holonomy forest estimates

Issue #270, `november-majorana-source-pressure-20261201`.

Input base: `a4065830a63d45ff15c18121d1506483eef66137`.
Technical commit: `c9f43b73b11546e891d957f1c3a731bcd170e004`.
Proof blob: `693a28be94790e88b69c76b8a05f3e9811a6d111`.
Checker blob: `7990409cb11e94396b22278f661e071b7d6e42fe`.
Inherited checker: `check_wilson_forest_density_dec19.py`, blob
`b9834341095053feb99a1504df3b0adc38d49942`.

Operator and proof author: Li Botao, OpenAI Codex GPT-6 `/root`.
Independent reviewer: GPT-5.6 Luna within Codex, `/root/luna_verification`.

## Exact replay

```text
python3 -I -B n1/research/november_majorana_transfer_20261201/check_wilson_holonomy_forest_dec21.py
```

Receipt: `PASS 1072686 exact assertions`.

## Technical audit

The normalization keeps the original signed polynomial, all terminal gauge
products, all mean coordinates, and the selected divisor (Z_1) or (Z_2).
The divisor alternatives are separated correctly: (Z_1) requires the stated
spin estimate for (D=\log(Z_2/Z_1)), while (Z_2) needs no such estimate.
The cell prefactor and the two full Gaussian/coherent polynomials are written
before conditional division, with (L_{\emptyset}=1).

The forest decomposition marks roots, fine sites, branch vertices, and
terminal ends. Splitting at marks gives disjoint arms with identical prefixes
up to each meeting point. The arm count is at most (2(p+4)); each arm has a
straight piece of length at least one fourteenth of its length, and terminal
labels change by at most twice the number of adjoint factors. Keeping internal
intertwiners until the one-nontrivial-incident terms are removed prevents a
componentwise independence assumption. The union of active arms is charged
once, so there is no price per turn.

The edge estimate reserves half the weighted damping. For (l_e>4p), every
remaining arm label satisfies (l'>l_e/2), producing the stated
(e^{-cb l_e/\beta}) suppression; inversion and basis changes contribute
only the recorded polynomial powers. The doubled-spin sum and the remaining
labels bounded by 48 give the empty-cell and occupied-cell powers in (4).

The position count fixes one first site per anchored component. An unanchored
component carrying sites has at least two occurrences, so
(u\le\lfloor p/2\rfloor). The mobile-component count
(b^{4u}(1+T)^{4(p-u)}) correctly overcounts coincidences and preserves the
tree/mark data. For a nonzero terminal list, either the component reaches the
root and has length at least (b), or a site anchors it. This is the precise
one-anchor gain used when the long-range damping pays the loss.

The second-cell argument uses fine gauge covariance before absolute values.
At zero outgoing labels, an isolated single triplet at a terminal root is
forbidden. For a nonzero edge, the two charged costs are distinct because
(n\ge2); if only one incoming representation survives at the target, the
fine gauge rotation forces a site or active root arm there. The final incoming
bond is not a mean bond, so the anchored estimate applies. This yields the
(\beta^8/b^5) contact-removal term and the stated product bounds without
assuming cell independence.

The normalization multiplication gives the three estimates in (3), with the
empty-subset coefficient exactly (Z_1/Z). The later logarithm and physical
mean rescaling are used only when Δ<1 and
(v\beta^4/b\to0). The converse positive-coefficient statement is correctly
restricted to coefficients after explicit contact removal and is not promoted
to a renormalized hierarchy or to the unresolved physical mass window.

The checker validates tree endpoint ordering, shared prefixes, disjoint bonds,
single-tensor arms, longest-piece bounds, lift bounds, terminal ownership,
partitioning, mobile/fixed position counts, cluster powers, root selection,
and normalization arithmetic. It also runs the inherited forest-density
contact, termination, unintegrated, source-sign, and unit-integral tests. It
does not independently prove the analytic forest-density estimates, the
physical spin comparison, Haar/holomorphic convergence, or the lower-bound
claim for positive-degree coefficients.

## Verdict

No finite defect was found in degree powers, whole-arm charging, anchoring,
contact removal, gauge-partner selection, divisor bookkeeping, or saturation
scope. The result remains conditional on the cited path, forest-density,
static, and spin-comparison inputs, with the unresolved mass window and
renormalized composite hierarchy correctly left open.

Signed independently by `/root/luna_verification`, GPT-5.6 Luna within Codex.
