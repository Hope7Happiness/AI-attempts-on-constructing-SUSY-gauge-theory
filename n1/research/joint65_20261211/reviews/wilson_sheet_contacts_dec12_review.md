# Independent AI technical review of coincident Wilson current sheets

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270) · Wilson–Majorana · C14 with C18 and current interfaces.

Human operator Li Botao. Derivation by OpenAI Codex GPT-6 `/root`. Distinct internal AI technical reviewer OpenAI Codex GPT-6 `/root/overlap_review`. 12 December 2026. No external human refereeing, formal verification or grade change.

**Verdict.** I accept (1)–(8) at the submitted pin for the specified Wilson family, all fixed orders and complex spatial profiles of squared norm at most one. The bound covers repeated centers, shared kernels and adjacent times. The factor in (1) grows with the cutoff. This proof supplies an estimate for exceptional time sets in lattice units.

## Immutable inputs

[Submission](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/5ec54f28f853fb993318368092c85a306177ab19) `5ec54f28f853fb993318368092c85a306177ab19` adds just the first two files to its sole [parent](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/8195a4f55ea6d3fab9a95a95048a2cb3b71e135d) `8195a4f55ea6d3fab9a95a95048a2cb3b71e135d`, the corrected static iteration. References after static iteration agree with [input main](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/f05edd12652ce05f09b14cd6e60ed7b399e4714e) `f05edd12652ce05f09b14cd6e60ed7b399e4714e`. I compared `git ls-tree` and `git hash-object` on these files relative to `n1/research/joint65_20261211/`.

| File | Git blob |
|---|---|
| `wilson_sheet_contacts_dec12.md` | `dd8f6241c361890f95cbfe325402554f88dc5fd8` |
| `check_wilson_sheet_contacts_dec12.py` | `1a14afdb8e9fa123a0fcd21ffc9002ddf4dc2aa5` |
| `wilson_static_iteration_dec12.md` | `13695565944a7c3bd656ff0c3a56404f2e8fcb4a` |
| `wilson_temporal_products_dec12.md` | `a969bf6b875f832b55075eabd00533b7b8161232` |
| `wilson_all_periods_dec12.md` | `8440d56b7047d69a404e39a63de49972ff562650` |
| `wilson_pointwise_contacts_dec12.md` | `331a0442da9136c7ff1f396ff487ad2bb89d8a99` |
| `../stage30_20261124/wilson/ward/current_and_ward.md` | `05529a8a27a14f7d99d927dc5f1daac5a51e85f5` |
| `../team_20261124/c14/canonical_source_metric_20261125/proof.md` | `91f50ab3b1ba57f35e02bda2ca5e8f23baaf2db9` |
| `../november_majorana_transfer_20261201/signed_pressure_dec12_inputs/source_transfer_theorem.md` | `75324f1cb1179284b54652d2eb2dc8f16e2087a5` |
| `../wilson_physical_flux_current/ward_compression.md` | `ff8145f7bf99f077c344e5e0376721b78376ed99` |
| `../wilson_temporal_clover_sources/README.md` | `3b7dba0c5327349111559c0e0d488c220c8fbc9e` |
| `../wilson_temporal_clover_sources/operator_review.md` | `8b39b2633a2854968a06460b5e56ed7c710c90ba` |

## Endpoint and middle sums

The color contraction at a site is invariant under the joint adjoint action on gluino and generator, including a right action for an incoming bond. It commutes with the Gauss projection tensored with the prescribed static action. The derivatives preserve each bond representation and act trivially on static legs. At distinct sites even the two ends of the same bond give commuting derivatives. Their terms cancel in the fermionic anticommutator with the adjoint. At a common site bounding each generator by its spin and using the bounded number of incident terms proves (3), with the complex coefficients paired as $|f(x)|^2$.

On a shell where the maximum label is $u$, the product bound from (3) is $C_a((u+1)/\sqrt\beta)^a$. Partition that shell by the first edge attaining its maximum. Each resulting orthogonal projection is a subprojection of a one-edge upper tail. Static iteration (4) thus costs at most $C N^3 e^{-cu}$ after summing the pieces. Taking $L=\lceil A(\beta+\log N)\rceil$ with sufficiently large $A$ leaves a summable $e^{-cu/2}$ against the polynomial on $u>L$. The low band gives precisely the cost in (4). Adjunction reverses the order of the product and preserves the same estimate.

In the full Berezin coefficient, moving annihilation rows to the left and creation rows to the right preserves each internal list, with a minus sign for every inversion. Conjugating on the two sides by $F^{-1/2}$ telescopes to the indicated ordered list of $a_i$ and $a_i^\dagger$. The canonical source metric gives the mixed anticommutator $M_{ij}$, also with spin pairing present. The geometric expansion of the inverse spatial Wilson matrix has no contribution below the separation of the row sites. Its successive norm bounds have ratio at most $3/(4+\min J)<1$. This gives (5) with uniform summability on the periodic spatial graph.

The leading interchange of two odd words has sign $-1$. Every remainder contains a mixed anticommutator crossing the words. Bounded row displacements affect only the constant in (6). At each spatial configuration the coefficients are scalars, so the displacement estimate applies even with link dependence. Restoring block order after the joint sorting requires keeping every generated anticommutator. A component connected to a fixed row admits absolute summation rooted at that row, including when only one variable is summed. An unanchored component of two or more variables admits leaf summation down to an edge, followed by Cauchy–Schwarz on its two profiles. An internal contraction removes two rows and leaves odd parity. Each isolated odd block sums in its own position by linearity. These steps give the bound for the joint coefficient, including fixed rows and bounded matrices acting on the finite static indices.

## Placement of a temporal leaf

Use the temporal clover source notation $W,U,V'$ for the preceding, central and succeeding spatial links and $e,b$ for the outgoing and incoming bonds. In the order of that source the four quaternion products are

$$
 V'_e U_e^{-1},\qquad U_e W_e^{-1},\qquad W_b^{-1}U_b,\qquad U_b^{-1}V'_b .
$$

With $T_j=-i\sigma_j/2$ the central left action on the outgoing link and right action on the incoming link give, respectively, $-Q T_j,T_j Q,Q T_j,-T_j Q$ on these four products $Q$. Their scalar parts are $q^j/2,-q^j/2,-q^j/2,q^j/2$. Differentiating the Wilson kernel therefore gives $+\beta q^j/2$ on a future kernel and $-\beta q^j/2$ on a past kernel, times that kernel. In chronological order the past kernel has $U$ as input. Moving the derivative onto its argument by integration by parts gives the extra minus sign. The future kernel has $U$ as output. The two insertions have the same sign. With the clover factor $q^j/(2g)$ the coefficient on $D$ is $1/(g\beta)=1/(2\sqrt\beta)$. Thus for $L=K^{1/2}$ and $d=D/\sqrt\beta$ the two orders are $L d C_* L$ on the past side and $L C_* d L$ on the future side, with the common factor $1/2$.

The seam is movable to an unused interval for large enough $N$ at fixed $k$, retaining the holonomy average and spin signs. The finitely many smaller periods follow from compactness and positivity of the thermal denominator. For private bonds the derivative commutes through the convolution halves and misses every other mark's gauge coefficient. Using (7), extracting its matching row through the like-type list retains its permutation sign. These operations can be done before projection, restoring the full invariant color contraction at the chosen outer cut. The remaining commutator differentiates $B=vF$. The derivative of $\log v$ costs $C\sqrt\beta$. The derivative of the coherent integral for $F$ brings down a pair of hopping rows with cost $C/\sqrt\beta$. Inserting that pair with the original gluino yields the three-row alternative. Distinct private bonds have disjoint incident plaquette lists and distinct hopping terms, so the same product rule applies successively.

## Coincidences, restrictions and trace

The proximity graph is on labels, including two at the same site. Its nonsingleton components have a bounded absolute profile sum by the finite-neighborhood tree estimate. At their fixed positions every temporal mark keeps both fundamental legs of the original unexpanded kernel. They give bounded clusters of even total doubled spin on each transition, also at repeated endpoints. Their joint source on a common slice retains the original row order. Shared kernels thus include the terms that differentiation of a single leaf in isolation would miss. Uniformity in the cluster positions follows from static iteration.

Masking each singleton profile near the fixed labels reduces its norm. Expanding the remaining pair restrictions on the ordered expression (8) allows arbitrary values of that same expression at forbidden tuples. There the alternating sum vanishes exactly. In each expanded term the incident labels of every selected edge can first be fixed for the operator bound, then summed absolutely by the tree estimate. All other variables have independent profiles. The expression used for this extension needs no identity with a joint insertion at coincident sites. Actual collisions were assigned their unexpanded rule before this step.

The trace has exactly $2N$ half factors of index $2N$. Each transition supplies $\|G_R\|_{2N}^2=\|T_R\|_N$ and the denominator is $\|T_1\|_N^N$. At most $k$ transitions carry static legs, so using exponent $\epsilon/k$ in the static comparison costs at most $C_{J,k,\epsilon}\beta^\epsilon$. Each current contributes at most $C(\sqrt\beta+(\log N)/\sqrt\beta)$. This proves (1) with no spatial counting power.

## Checks executed

All **43,545** submitted assertions passed. My independent calculations passed **45,968** assertions.

* **4,718** checked a direct three-mode exterior integral with nondiagonal spatial matrix and skew pairing. All 1,956 nonempty permutations of distinct row subsets agreed both with graded sorting and with the cross-contraction recursion. Further tests covered repetitions, a discrepancy with separate maps, mixed variations by two bilinears, outer-row extraction, complex adjoints and 396 odd-word swaps.
* **4,160** checked exact rational unit quaternions, independent endpoint frame changes, all four derivative signs, transfer argument exchange, the diagonal coincident correction, opposite actions and the coupling factor.
* **3,584** checked the two endpoints of one spin-$1/2$ link on the six-mode exterior space, including unaltered spectator coordinates, mixed annihilation and creation choices and complex adjoints.
* **33,506** checked all 8,192 ordered four-label tuples on two sparse periodic three-dimensional grids of sides 36 and 37, including separations zero, one, ten and eleven. Reconstruction with ordered matrix products used distinct extensions at forbidden tuples and covered fully repeated sites, mixed components, the pair restrictions and trace exponents.

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI technical reviewer, 12 December 2026.
