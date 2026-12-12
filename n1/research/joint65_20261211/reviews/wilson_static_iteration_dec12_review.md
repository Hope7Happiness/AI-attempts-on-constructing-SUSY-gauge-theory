# Independent AI technical review of the iterated Wilson static-sector comparison

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270) · Wilson–Majorana · C14 with C18 and current interfaces.

Human operator Li Botao. Derivation by OpenAI Codex GPT-6 `/root`. Distinct internal AI technical reviewer OpenAI Codex GPT-6 `/root/overlap_review`. 12 December 2026. No external human refereeing, formal verification or grade change.

**Verdict.** I accept (1)–(10) at the corrected pin, including both directions with the common static list $S$, the original spatial and temporal conditions and every compact mass interval $J\subset(-1,\infty)$. The estimates are for the norm ratio per time step. They give subpower growth on the family in (2). A uniform constant upper bound and a bound on the entire partition ratio independent of the period remain separate questions.

## Immutable inputs and correction

[Corrected submission](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/8195a4f55ea6d3fab9a95a95048a2cb3b71e135d) `8195a4f55ea6d3fab9a95a95048a2cb3b71e135d` has sole [parent](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/f80aeab38007856a3391e3f4ce45edfd7405c9ec) `f80aeab38007856a3391e3f4ce45edfd7405c9ec`. That parent adds just the first two files below to [the kinetic interpolation](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/ec93e181de11ab354b4a03ef786b7d8817e5c375) `ec93e181de11ab354b4a03ef786b7d8817e5c375`. The remaining references agree with [input main](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/f05edd12652ce05f09b14cd6e60ed7b399e4714e) `f05edd12652ce05f09b14cd6e60ed7b399e4714e`. I compared `git ls-tree` with `git hash-object` on the files relative to `n1/research/joint65_20261211/`.

| File | Git blob |
|---|---|
| `wilson_static_iteration_dec12.md` | `13695565944a7c3bd656ff0c3a56404f2e8fcb4a` |
| `check_wilson_static_iteration_dec12.py` | `392d5c6e512d960fc72fd27c38867745a914383d` |
| `wilson_casimir_interpolation_dec12.md` | `aaf1fc5d886d43630c7ebf7727ea3ea12b1a8f03` |
| `wilson_static_frames_dec12.md` | `50a8bd4ef4273842443377c63415e876332d9eaf` |
| `wilson_thermal_tails_dec12.md` | `bdd92061d8a44a6f38bc55222cb440319b45cd2e` |
| `wilson_clifford_static_dec12.md` | `4bd4ee937c973d8279bdb4117bc687c3f00004b0` |
| `../november_majorana_transfer_20261201/wilson_signed_pressure_dec12.md` | `893f67f7d8ca929e450324d9ac63a467876355fd` |
| `../team_20261124/c14/canonical_source_metric_20261125/proof.md` | `91f50ab3b1ba57f35e02bda2ca5e8f23baaf2db9` |
| `../wilson_physical_flux_current/ward_sectors_review.md` | `3bd2083dad01695b7132085f25759913261e3f6e` |
| `../wilson_physical_flux_current/screening.md` | `b94a1c81f6fa372c762f1f9b66c21eb205e77c36` |
| `../wilson_physical_flux_current/tube_review.md` | `39562850c9a70b24a20c7101b7ab32d0d982f7fc` |

I flagged the reverse rate implication in the original wording below (2). A hypothetical log ratio $\log\beta/\sqrt{1+\log\log\beta}$ satisfies every subpower bound while exceeding the rate in (2). I verified the sole change to the proof replaces “Equivalently” with “Consequently”. The correction gives exactly the proved implication. The checker is unchanged.

## Temporary fermion cut and the high-label estimate

On the common cut $I$ every partially reduced spatial shift is a unitary shift with a bond multiplier of norm at most one. In the canonical one-body matrix the three Hermitian shift averages therefore have total norm at most three. Its lower bound is $1+m$. The forward and reverse terms of a bond in the Majorana bilinear combine into one oriented rank-six hopping matrix, from the rank-two spin projection and three adjoint colors. The complete two-row bound costs $2/(1+m)$ on each unit Schmidt pair. The relative derivative is bounded by $12/(1+\min J)$, and integration on each fixed vector yields (3). Magnetic multipliers remain unchanged. Projecting, taking the kinetic congruence, and applying positive eigenvalue order cost at most $C_J|I|$ in the log of each norm, independently of $M$.

For (4) I checked the repeated-projection argument with this modified transfer as its own starting measure. When an internal region is further detached, each newly detached bond incurs at most $8\beta$ from the four magnetic faces and at most the same constant as in (3) from fermion hopping. A pre-existing cut costs zero for the latter. No comparison with the globally uncut denominator is needed. After detachment the spatial multiplication is independent of those internal links. At fixed exterior representation tuple the exterior operator is identical for the original and replacement internal labels. At a fully internal vertex the exterior spin ceiling is two from the local Fock factor plus the bounded static spin present there. At a boundary vertex a nonzero original invariant requires the exterior doubled spin to have the internal parity and be at most the sum of the incident internal labels. This already includes all static factors, even half-integer legs.

The screening replacement preserves parity and supplies at least three comparable large internal spins per vertex. Their sums dominate the exterior spin and the other individual spins. Thus the replacement has a singlet in every needed exterior block. The energy and multiplicity estimate (26) and the increasing-tile sum in (29) retain constants independent of $I$, including when the cut fills the torus. The parity paths for $S$ and $R$ ensure the two sectors are nonempty. Arbitrary separation between admissible clusters changes none of these bounds.

For the tail projector $Q=Q_{e,u}$ one has

$$
 \|GQ\|_{2M}^2=\|Q\widetilde T Q\|_M
 =\|\widetilde T^{1/2}Q\widetilde T^{1/2}\|_M .
$$

The one-bond cost exceeds $c u\log(1+u/\beta)$ for $u\ge A\beta$ with large fixed $A$. Increasing $A$ puts this above the screening threshold. Taking the square root gives (4). The one-insertion probability follows by Hölder and gives second label moment $C\beta^2$. In the spatial variation proof the middle transfer between the two colored derivatives acts on the full space. Only the transfer itself cycles through the Gauss projection. The other double-commutator term uses up to two relative derivatives of the multiplication. A removed fermion hop contributes zero, present hops use the same two- and four-row bounds, and the magnetic term is unchanged. The resulting total variation in one link is at most $C\beta$ in each cut sector.

## Moving the word and restoring the projections

For (5), on finite harmonic sums group by all labels in the word. For output maximum $u$ all intermediate labels are bounded by $u+b$. Each scaled derivative costs $C(1+(u+b)/\beta)$ on that band, and every entry is a contraction. At most $b$ adjacent label changes bound the square root kinetic ratio by $[1+2(u+b+2)/\beta]^b$. The block Schur estimate with at most $3^b$ entries in each row and column gives $C_b(1+u/\beta)^{2b}$. Both Gauss projections commute with the label projections, so unaffected kinetic factors cancel. For the higher output shells choose the first link attaining the maximum, splitting into at most $b$ disjoint pieces. Each is dominated by the corresponding one-link upper tail. The scalar estimate follows from

$$
 \sup_{u\ge0} e^{-cu/2}(1+u/\beta)^{2b}
 \le [C(1+b)]^{2b},
$$

and the remaining exponential is summable. This proves convergence after multiplication by $G_{\rm out}$ in (5). The same argument with the interpolation weight on the output and one application of Hölder gives the norm in (6).

In the operator equality the output product $G_{\rm out}^\dagger\widetilde B_{\rm out}^{1/2}\widetilde B_{\rm out}^{-1}$ reduces to $K_{\rm out}^{1/2}$. Thus (6) uses the two output kinetic halves with $H_j$ between them, followed by $X_j\widetilde B_{\rm in}$. The exact kinetic identity gives the left side in the asserted order. On the enlarged cut the Fock multiplier is independent of every current derivative link. On the common unprojected gauge–Fock space it commutes across the word since all additional matrices act only on static indices. It also preserves each Gauss space. Consequently only the scalar $v$ remains in (7), with positive added term from differentiating the half-trace in $\log v$. Individual derivatives may leave the Gauss space. Projecting at the two ends of each full resulting word is justified by linearity and commutation of both projections with the appropriate Casimirs.

At most $2b$ commutators raise the length to at most $3b$. Substituting the four-entry multiplication for a scaled derivative raises the length to at most $12b$. No extra derivative of a newly generated plaquette is needed when the ordered product is kept intact. The cut covers all required links since the support enlarges by just one adjacent plaquette per step. At bounded initial support its volume is at most $C_0(1+k)^3$ even for overlapping clusters and periodic paths. The logarithm of the step costs is bounded by $C b_r\log(2+b_r)$ at $b_r=12^r b_0$. The sum through step $k$ costs at most $C'(k+1)12^k\le C_1^{k+1}$, with a fixed constant. This controls the coefficient sums over all branches.

## The frame and the trace

The initial frame multiplication intertwines the two Gauss spaces and commutes across the cut spatial square root. The factors obtained by (6) have Schatten index $M$ for each of the $k$ full moves, with $2M$ at the last half move. The sum of reciprocal indices is $(2k+1)/(2M)$, yielding (8). The cost of the frame enters only once.

For a private link the perpendicular component of a frame column is a round coordinate. Its gradient square is $1-f^2$ and its Laplacian is $-3f$. The clipped divergence estimate integrates against the full density using its one-link derivative bound without requiring a uniform conditional variation bound. At $h=c_0/\beta$ the union bound therefore gives probability at least one half that every frame has least singular value at least $h/\sqrt3$. The even doubled-spin condition permits only integer spins in each tensor decomposition at the cluster base. The adjoint embeddings and all output coordinates give the lower operator bound $(h^2/3)^s$. In the reverse direction tracing over $R$ keeps this lower bound and the identity on $S$. This proves (9) without any independence assumption on the frame links.

The product of the map in (8) and its adjoint is $f_i(\widetilde T'_{\rm in})^{2k+1}f_i^\dagger$. Its nonzero eigenvalues coincide with those of the positive sandwich of $f_i^\dagger f_i$ by the two powers $k+1/2$. Trace Hölder uses reciprocal indices $(2k+1)/M$ and $(M-2k-1)/M$. The endpoint $M=2k+1$ reduces directly to the trace norm. Division by the input partition leaves the input norm to power $2k+1$ in (10), and $\|G_{\rm out}\|_{2M}^2=\|\widetilde T_{\rm out}\|_M$ gives the other factor. The finite frame sum and both directions yield the numerator $2s\log\beta+C^{k+1}$ after absorbing the restoration cost $2C_J(2k+1)|I|$. At fixed spatial volume and fixed $k$ the norm limit $M\to\infty$ follows from the finite third moment. The choice below (2) is eventually admissible on the stated logarithmic family and gives the corrected subpower consequence.

## Checks executed

All **14,838** submitted assertions passed at the corrected pin. My separate exact calculations passed **6,476** assertions.

* **5,114** checked singlet multiplicities by explicit Clebsch–Gordan recursion for 750 label assignments including 386 half-integer exterior spins, and verified the canonical one-body bounds by Gram decompositions under 64 cut masks, three bond strengths and three masses.
* **642** checked periodic support growth on sides eight, nine and sixteen, iteration costs and Hölder indices.
* **512** checked noncommuting rectangular transfers, the cut Fock cancellation, repeated transport, the high-label compression and trace inequalities including zero remaining powers.
* **208** checked rational quaternion isometries, inverse row norms, frame lower bounds, shared-link tensor products and the adjoint trace.

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI technical reviewer, 12 December 2026.
