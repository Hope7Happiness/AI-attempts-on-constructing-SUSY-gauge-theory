# Independent AI technical review of pointwise Wilson contacts

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270) · Wilson–Majorana · C14 with C18 and current interfaces.

Human operator Li Botao. Derivation by OpenAI Codex GPT-6 `/root`. Distinct internal AI technical reviewer OpenAI Codex GPT-6 `/root/overlap_review`. 12 December 2026. No external human refereeing, formal verification or grade change.

**Verdict.** I accept (1)–(9) for the stated signed thermal coefficients on one or two intervals of bounded lattice width, including arbitrary overlaps, repetitions and separations of the two groups. The fixed bounds on the product, $B_0$ and $J$ enter the constants. This leaves the size of a renormalized defect, mass tuning, growing time rosters and continuum scaling open.

## Immutable inputs

[Submission](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/8006c7b7c4eead04351542e97c9c6fb4880eeac8) `8006c7b7c4eead04351542e97c9c6fb4880eeac8` has sole [parent](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/52b6cc54d56bb343f603652e13f6625dd2a5f034) `52b6cc54d56bb343f603652e13f6625dd2a5f034`. The first two files below are the only additions to the parent. The next two are the previously reviewed kinetic and mixed-moment suppliers. All remaining listed files agree with [input main](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/b9c82d1090e4070ee938f74c128929838f6ef85e) `b9c82d1090e4070ee938f74c128929838f6ef85e`. I compared `git ls-tree` and `git hash-object` relative to `n1/research/joint65_20261211/`. The inherited thermal, static and coherent transfer bounds are inputs. The older separated-current result is used for the scope comparison.

| File | Git blob |
|---|---|
| `wilson_pointwise_contacts_dec12.md` | `331a0442da9136c7ff1f396ff487ad2bb89d8a99` |
| `check_wilson_pointwise_contacts_dec12.py` | `03d5633282b8ee3ef87c8d4c42e3219ec04e1d5b` |
| `wilson_kinetic_transport_dec12.md` | `638320f46db1e1318213e67d8cd290322bcb3a58` |
| `wilson_mixed_moments_dec12.md` | `aba50ca419663d79fbac18cbc42ea8bcfc620948` |
| `wilson_thermal_tails_dec12.md` | `bdd92061d8a44a6f38bc55222cb440319b45cd2e` |
| `wilson_temporal_products_dec12.md` | `a969bf6b875f832b55075eabd00533b7b8161232` |
| `wilson_static_frames_dec12.md` | `50a8bd4ef4273842443377c63415e876332d9eaf` |
| `wilson_clifford_static_dec12.md` | `4bd4ee937c973d8279bdb4117bc687c3f00004b0` |
| `wilson_time_moments_dec12_followup.md` | `9179fc0a2f5e19b745a96680d79a0f566ace2038` |
| `../wilson_physical_flux_current/ward_compression.md` | `ff8145f7bf99f077c344e5e0376721b78376ed99` |
| `../wilson_physical_flux_current/ward_sectors_review.md` | `3bd2083dad01695b7132085f25759913261e3f6e` |
| `../wilson_physical_flux_current/screening.md` | `b94a1c81f6fa372c762f1f9b66c21eb205e77c36` |
| `../wilson_signed_electric_flux/README.md` | `a05dd65782d515e86dafe15a0d18e70575f8b251` |
| `../stage30_20261124/wilson/ward/current_and_ward.md` | `05529a8a27a14f7d99d927dc5f1daac5a51e85f5` |
| `../november_majorana_transfer_20261201/wilson_signed_pressure_dec12.md` | `893f67f7d8ca929e450324d9ac63a467876355fd` |
| `../november_majorana_transfer_20261201/signed_pressure_dec12_inputs/source_transfer_theorem.md` | `75324f1cb1179284b54652d2eb2dc8f16e2087a5` |
| `../team_20261124/c14/canonical_source_metric_20261125/proof.md` | `91f50ab3b1ba57f35e02bda2ca5e8f23baaf2db9` |

## Uncollapsed word and colors

The original negative Majorana exponent, charge-matrix Pfaffian division, temporal holonomy and antiperiodic signs give the ordinary physical trace. When needed, first average the coefficient tensor of each invariant polynomial over the gauge rotations at its finitely many sites. The elementary scaled face transforms by conjugation at its base, including its subtraction. This projection preserves fixed degree and support with bounded coefficient cost. Temporal links are then actual representation matrices or duals. Applying the central sign to the portion of each local word on one side of a cut gives even total doubled spin across it, using a second cut outside the word. Expanding a temporal face contributes either a pair of fundamental crossings or no crossing. Each word gives a bounded cluster of legs, independently of its distance from any other word.

The temporal Haar integration is the projector onto simultaneous invariants of the gauge–Fock and static factors. The complete slice tensors intertwine these actions. In temporal gauge the internal index is transmitted unchanged. On an invariant input one may remove the intermediate projector on the whole contracted map before expanding into components. A neutral projection on individual colored components would change the result. All rows at a common time go into the same coherent polynomial. Normal ordering places the annihilators on the left of $B$ and creators on the right, with their Grassmann permutation signs. Reordering across the spin seam retains the prescribed continuation.

Writing $t=\|T\|_N$, the canonical relative matrix bound and the static estimate give the crude cost of an original marked slice as
$$
 \|G_{\rm left}^{\dagger} H G_{\rm right}\|_N
 \le\|T_{\rm left}\|_N^{1/2}\|H\|\,\|T_{\rm right}\|_N^{1/2}
 \le C\beta^b t .
$$
Here $H$ is the coincident relative matrix. The spin comparison applies only to boundedly many charged steps.

## Differentiated charges and tails

After commuting the rightmost derivatives through $L$, tensor together all three components for each left or right derivative. Under each site rotation the derivative transforms by the adjoint at the corresponding endpoint. Rotation matrix entries are independent of the spatial link variable. This proves the tensor transformation for ordered products, including repeated noncommuting derivatives on one link. On invariant input the vector lies in the invariant space enlarged by these triplets. Each new integer-spin leg can be a cluster by itself. Extracting a component afterwards is a contraction of norm one.

The derivative tensor preserves every link label. On a shell of maximum doubled spin $u$ on the $q$ marked bonds its norm is at most $C_q[(1+u)/\sqrt\beta]^q$. With $Q_u$ the shell projection in the enlarged sector,
$$
 \|G_{\rm enlarged}Q_u\|_{2N}^2
   =\|T_{\rm enlarged}^{1/2}Q_uT_{\rm enlarged}^{1/2}\|_N .
$$
The equality follows from the nonzero singular spectrum. For $u>A_0\beta$ the right side is bounded by
$C e^{-c u\log(1+u/\beta)}\|T_{\rm enlarged}\|_N$
by the repeated screening estimate and the union over the fixed list. The interior spin ceiling is increased only by the bounded static spins. Partial hopping deletion on $J$ retains the lower bound $1+m$ on the spatial matrix. This validates the charged and mass extensions needed for this use of screening in its own partition units. The low projection costs a fixed polynomial, and the high-shell series with the derivative norm is summable. For $q=0$ one directly uses $G_{\rm right}$.

The intervening multiplication has a bounded half similarity for each canonical factor. Path derivatives cost powers of $1+h$ and the crude scaled-face costs are polynomial in $\beta$. Applying Hölder at the two half steps and summing the absolute coefficients proves (4) with some positive remaining decay rate. The exponents are fixed before choosing the truncation. The weaker one-time electric tail alone would not yield this repeated Schatten bound.

## Passing a gap and preserving the contacts

Fix external components of every crossing leaf. The positive and negative orientations in temporal gauge use $UV^{-1}$, $U^{-1}V$ and their reversals, with the identity subtraction. Each entry has the independent sum in (5). On the diagonal its value vanishes. Spectator contractions may use the external indices. The matrix multiplication index inside each such entry is summed separately, including multiple uses of the same bond.

At the first slice place the outgoing left entries at the far right of its multiplication. Later the arrived differential operator remains composed on their left. For each retained path take one common Casimir list and Taylor order across all entries of that leaf, including the constant. Extra idle variables cancel in the polynomial replacement. This comparison is made within each path before summing the exponentially bounded coefficients. It avoids counting the union of all long walks as one active set.

For a fixed ordered Leibniz assignment, any leaf without a hit contributes its own factor
$$
 \sum_{\alpha\ \mathrm{color\ terms}}p_\alpha(U)q_\alpha(U)=0 .
$$
The earlier differential coefficients and all other hits are independent of that leaf's internal index. The contraction can be carried out before any intermediate color projection because the complete maps intertwine. Casimirs commute with site rotations, and the whole retained paths transform covariantly. The cancellation therefore also covers terms with different internal representations in a subtraction. Each surviving leaf has $k\ge1$ hits, giving $\beta^{(1-k)/2}\le1$. Distinct copies can receive separate hits from one second derivative. Keeping the Leibniz multiplicities retains the shared-link contact.

One can stop the remaining derivatives immediately before the next $B$. Conjugating by this full factor uses $B^{-1}dB$ with both the spatial weight derivative and the complete coherent density derivative. The resulting walks have geometric coefficient bounds because $3/(m+4)$ is uniformly below one. Further marked steps and fixed convolutions only reduce the positive rate. Outgoing entries of the next gap stay on the right, so the same independence holds at the next step. No extra fundamental static charges propagate through a removed gap.

## Truncation, orientation and both ends

Truncate at $H=D\log\beta$ with the finite explicit crossing entries outside that length count. Keep entire matrix transports and use the same truncation for all components in each subtraction. The omitted normalized contribution is bounded by $C\beta^{b'-D\eta'}$ after including the fixed number of remaining polynomial costs in $b'$. Choose $D$ after these costs. Then add the bounded explicit path lengths and choose the kinetic error order above the target plus the remaining costs. This order of choices is available anew at each of the finitely many reductions.

For $a\ge N/4$ preceding neutral steps, kinetic transport gives exactly
$$
 T^a L B X K C_2 L
 =T^{a+1} L\mathcal P(X) C_2 L+T^{a+1}E L C_2 L .
$$
The neutral output is projected. The weighted error has Schatten $N/(a+1)$ norm bounded by $C t^{a+1}\beta^{-A}$ before restoring the boundedly many explicit scalar powers. The remaining slice norms and any other neutral power supply the other $N-a-1$ powers of $t$ and the complementary Hölder exponents. This uses $Z_1=t^N$ exactly. The identities hold first on finite harmonics. Smoothing and the bounded extension of the weighted error permit insertion of the remaining factors. The newly retained product has one fewer marked step.

Touching or overlapping intervals are one bounded interval. Otherwise the longer gap has at least $(N-s_1-s_2)/2$ unmarked steps and hence at least $N/4$ for $N\ge2(s_1+s_2)$. Reduce the following interval forward. Reduce the preceding one by taking the reversed adjoint, including exchange and conjugation of the endpoints of each crossing leaf. Each reduction adds to the same long gap. In the second reduction the already retained slice is controlled by (4) with known exponents. Each error estimate spends the available neutral power once. Compactness and the positive physical trace cover the remaining finite set of smaller periods.

For one last insertion the mixed-moment trace bound applies directly. For two last insertions the intervening powers have $a+b=N-2$. The identity $G T^a G^\dagger=(T')^{a+1}$ yields the two exponents $z=(a+1)/N$ and $1-z=(b+1)/N$. In the spatial-centered basis a summand has weight $w_i^{1-z}w_j^z$ and matrix entries $\mathcal X_{ij}\mathcal Y_{ji}$. The $w_i$ marginal of the squared entries uses $\mathcal X\mathcal X^\dagger$ and $\mathcal Y^\dagger\mathcal Y$, the $w_j$ marginal the reverse orders. Arithmetic–geometric mean and Cauchy–Schwarz give exactly (8). These same quadratic bounds on finite sums give absolute convergence. No third separated marked interval is used.

## Current and bare Ward terms

The original clover has four oriented paths based at the insertion. Dividing by $g$ multiplies its $1/8$ by $\sqrt\beta/2$, so each difference has coefficient $1/16$ in the allowed scaled entries. The current and probe are therefore covered at all placements. For the actual force the generator is traceless, allowing subtraction of the identity after cyclic transport. The defect (19) divided by $g$ has one scaled clover or force in its linear terms, and the cubic hopping derivative has coefficient $g/4$. The variation (15) uses $F/g$ on the gluino, with a factor of $g$ on a varied link, so $\sqrt\beta\,g=2$ on a varied scaled face. Central differences and the continued site polarization have bounded support and retain the original signs. These are algebraic substitutions valid throughout $J$ using the canonical thermal estimates there. They prove (9) termwise without a Ward cancellation.

## Finite attacks

The pinned checker passed **5,893** exact assertions. Independent fixtures passed **19,229** additional assertions.

* **17,377** used the binary tetrahedral group on two sites. The simultaneous static Haar projector preserved the transported quaternion vector and the enlarged derivative tensor. Neutral projection of the colored vector gave zero. Ordered left, right and repeated derivative triplets obeyed the endpoint transformations.
* **1,474** used independent nilpotent parameters for noncommuting left and right hits on a shared quaternion link. I compared direct oriented leaf products with explicit hit assignments including spectators and up to four copies. Every term below the number of leaves vanished. Repeated hits on different copies produced nonzero contacts.
* **240** used polynomial Casimirs on the unit three-sphere. For one through five powers of the face deficit, every lower-order Casimir power vanished on the diagonal. The first surviving power agreed with the exact radial derivative on three polynomial tests at four base points.
* **138** used noncommuting kinetic and spatial matrices with two charge sectors and a coherent mode. The two intervals had three and two marked slices. Both end reductions with all three nonzero errors recovered the direct trace for 30 gap placements at periods $16,24,32$. Reversing without the adjoint failed. The normalized spatial trace and both marginal orders in (8) agreed.

These finite models test the algebra, signs and cancellations. The uniform bounds use the original analytic estimates.

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI technical reviewer, 12 December 2026.
