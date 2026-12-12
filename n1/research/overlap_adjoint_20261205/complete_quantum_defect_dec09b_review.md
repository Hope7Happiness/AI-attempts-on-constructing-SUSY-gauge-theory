# Independent analytic review of the complete overlap quantum defect

**Decision:** accept the conditional first-block theorem in the final proof
below, at the original massless endpoint and with its declared source and
real-jet budgets. The complete fine Haar and Berezin integrations are part
of this theorem. The remaining coarse-field integral, physical vacuum
normalization, irrelevant scaling and common physical current normalization
are not established. The separate full-criterion scope review determines
any default partial E08 assessment; this analytic review assigns no score.

Reviewer: ChatGPT GPT-6 Astra Pro, `/root/overlap_dec09`, distinct from
the proof and checker author `/root/wilson_dec09`. Human operator: Li Botao.
Date: 9 December 2026, Asia/Shanghai. Issue #305. Input main
`0ad8d368ecaf69697e6b898e12d7faa3a0198e57`, tree
`71a13d0090d5477bd7ae04c1fd6daef6ed4453ed`.
This is internal AI analytic review by a separate agent in the same model
family, not external human refereeing or formal verification.

## 1. Frozen objects and original sources

All five final scientific objects were checked as exact bytes:

| Artifact in this directory | Git blob | Bytes |
|---|---|---:|
| `complete_quantum_defect_local_expansion_dec09b.md` | `0e3f0a0128872d03f5139a7c52617dd503ae7d17` | 34547 |
| `check_complete_quantum_defect_dec09b.py` | `c0bfb9ddd921f13fa90c20e191e00190b1622a47` | 20583 |
| `complete_quantum_defect_checks_dec09b.json` | `02331d4f95900f6dd66065632aa995513a851ccc` | 181264 |
| `complete_quantum_defect_source_audit_dec09b.json` | `718dafc3aeef99847423de8c857ec2391563dedf` | 3953 |
| `complete_quantum_defect_sources_dec09b.json` | `8bdaeb9efb294f937c6617316a508fe95f8d8ff5` | 11450 |

I independently fetched all seventeen source objects at the manifest's
actual repository, commit and path, saved a separate source cache, and
checked each Git blob, SHA-256 and byte length. The independent cache was
the input to my replay. It was not replaced by the author's checked cache.

The following four direct analytic dependencies remain at historical
commit `1d383577891aae0fb515c86c5817da9657528b94`:

| Original source | Git blob |
|---|---|
| `C04_FULL_SOURCE_SCHUR_AND_ROOTED_NORM.md` | `8497573c13a93bec3cfa5aca769949ec03b0c01f` |
| `GUARDED_CHUNK_NETWORK_EXPANSION.md` | `076f60f1139c421823687f582f4d9afa046122e6` |
| `EXACT_FIRST_COMPACT_REAL_COEFFICIENT_GAS.md` | `2ab2e6d9431211000d31f548f6ea59e127593e75` |
| `REAL_COARSE_JETS_OF_COMPACT_COEFFICIENT_GAS.md` | `bc584e9c0b2b13110dc5350ff4b01bfa2c514103` |

Their paths are under
`n1/research/openai_november_reproduction_20261201/overlap/`.
Their existing assessment availability is `open_pull_request`, PR #268.
They are absent from the input main and are not promoted to main by a new
proof that cites them. Any reviewed E08 partial credit therefore does not
raise the overlap main-only score.

The input-domain and complete-scalar sources have blobs
`4f776fdb0ac84fb26cc9fa1ad52fb621f1919874` and
`bc72f6c2bee444a82cdc8f815768874120553b2f`. I also checked the original
blocking `f1c9be16f985bef85869c7c86f04981537aa3ca4`, Ward law
`b329e53892664337843c780a5750c964309e57af`, E01 classification
`a0ca962a332b4d341d1352ea2f06fbb30d8a1c9a`, and both original physical
families `2360875ccd895312c3a81387a997aa24de145a33` and
`847d363ac6a1bc8c273dcc58bf1f90abe32a4275`. The manifest supplies their
complete immutable locators and the remaining finite-algebra dependencies.

I read the literal November donor `YM/CF/Lattice/Overlap.lean`, blob
`87963f7dd352d0ef4ef29b075298251b2d95ad86`, at
`yang-mills-group/OpenAI-chiral-20261115@986dd35e0c0c930b90b0cd5886fb066ff7126be0`.
Its full half-overlap and Ginsparg--Wilson conventions are the imported
input. No restricted fermion space or unproved quantum insertion theorem
is imported from that file. No new Lean compilation is claimed.

## 2. Original measure, mass and complete responses

The final text correctly distinguishes the original family
`D_m = m1 + (1-m)D` from the massless half-overlap `D`. Although the C04
constants admit `0 <= m <= 1`, the present theorem explicitly fixes
`m = 0`. I do not extend this sign-off to an unstated mass-uniform
physical theorem. Formula (4) uses the actual lift

\[
G=(D_m+Q^\sharp Q)^{-1},\qquad
H=GC_f^{-1},\qquad M=\sqrt3GQ^\sharp.
\]

On real physical tuples `Q^sharp = Q^T = Q^dagger`; on auxiliary charts
the reverse mean is its algebraic transpose continuation. No complex
Hermitian continuation or physical inverse of `D_m` is substituted.
The full source mean is `M chi + H F^T eta`, and the current-first
centered covariance is `-H`, with the original positive quadratic
exponent. The lifted scalar and both source Schur blocks remain inside
the actual fine gauge integral. Physical zero modes and their saturated
source coefficients are retained.

I checked the three-link product response and the change from the left
velocity to the right-exponential coefficient `U_E^{-1} Q_xi U_E`.
The additional transport remains inside the coarse Haar divergence and
is differentiated there. The coarse fermion response includes both
the gauge derivative of every averaging path and its curvature shift.
For the odd vector field the even retained tangent, left Berezin
derivative and the parity of the ordered spectator give precisely the
negative retained divergence in (2). Haar integration by parts gives
the other negative divergence. These conclusions hold for both
spectator parities; the finite replay checks both.

Consequently (3) is an undivided identity for the complete original
weighted density, including empty coarse fibers and null-Pfaffian
source sectors. Collar derivatives act on that weighted density before
zero extension. The normalized theorem below is only asserted on the
strict intrinsic domain where its scalar body is positive. It never
divides by a vanishing collar or asserts a bounded logarithmic force
at the coarse support boundary.

## 3. New quantum estimate beyond the unmarked identity

The new input is the estimate for the complete defect after fine Haar
integration. An undivided Ward identity or a list of local operators
would not provide that estimate.

After the literal coupling factors are removed, every explicit mark
in (5)--(6) has degree zero, one or two. Applying the complete Gaussian
slot rule gives the bound (7), including both mean legs and the full
quadratic covariance contact. The coefficient sum includes every
spin/color response value and every external-slot rooting.

The norms used for propagator and source networks are the sum of their
row/column norm and their path-site anchored norm. For a product, the
anchored root lies in the first or second factor, so its bound is the
sum of the two corresponding anchored-times-row/column products.
This is the required bound when a root lies inside a propagator or
source path. A row norm alone would not have supplied it. Converting
fine support roots to actual ternary cells costs at most 81; that
factor is included in the displayed rooted constants.

The finite raw enumeration in (7a) checks:

\[
12\cdot81\cdot8\cdot3\cdot2\cdot3\cdot4\cdot4\cdot3=6718464,
\]

\[
81\cdot16\cdot2^{32}\cdot625\cdot3\cdot3^4<2^{64}.
\]

The source and source-derivative networks are factored into their own
declared anchored norms. Only the remaining intrinsic words are
assigned the five-by-five-by-five-by-five patch. In a separate local
geometric replay I checked 3888 actual average--clover words and 31104
shifted-current words after the exact hard last-link solve. All 34992
fit the stated patch; their maximum post-solve lengths were 20 and 8,
respectively. This separate check is not included in the author's
3179-assertion count and does not replace the general word bound.

The artificial-tuple qualification is necessary. Each marked Gaussian
entry is built from the same globally bounded smooth guarded chunks
used by the original compact gas, before products and Wick contractions.
The bounds therefore hold on every artificial tuple of that gas, not
only on the physical admitted set. On nonadmitted tuples no matrix
inverse is claimed. On physical tuples the guarded expansion agrees
with the original operator. The unchanged collar and Haar factors keep
their original zeros and supports. The retained radius two and all
source derivative budgets are fixed before the C11 thresholds are
chosen, avoiding a circular admission condition.

### Simultaneous rough precision

I independently derived and checked the repaired split (9a). At a
marked rough site the moment uses one quarter of the available
precision and leaves the final Gaussian factor. Only an unmarked bad
site supplies the separate bad-core tail. Explicitly,

\[
e^{-\lambda\sum_{X_C}|\phi|^2/2}
e^{\lambda\sum_{D\cap X_C}|\phi|^2/4}
\prod_C\mathbf1_{|\phi|>r}
\le e^{-\lambda r^2|C\setminus D|/4}
e^{-\lambda\sum_{X_C}|\phi|^2/4}.
\]

The final Gaussian has exactly the precision used in the corresponding
unmarked rough estimate. There is no new determinant ratio or factor
exponential in the entire rough volume. Marked sites outside the rough
union remain under the normalized good measure and cost at most
`exp(lambda r^2 |D outside X_C|/4)`. Since at jet order `j` there are
at most `j kappa_J` marked sites, the total additional loss is bounded
by `exp(lambda r^2 j kappa_J/4)`. The polynomial moment coefficient in
(9b) follows from the exponential-series bound on `t^(2j)`.

The input `N_j` is defined before integration by the full product rule,
ordered partitions, guarded derivative bounds and actual stationary
and whitener trees. The length factors are summed by the convergent
geometric-series derivatives displayed in the proof. It is not a
renaming of the quantum defect norm being proved. All constants are
finite and independent of volume at each prescribed finite jet order;
they are not claimed uniform as that order tends to infinity.

The distinguished insertion source then costs `a_gas/32`, so the
primitive budget is `7a_gas/32 < a_gas/4`. Taking its first coefficient
in the complete connected logarithm gives (10). This uses a first
bookkeeping jet only; every physical field and source degree remains.
All 80 orbit Haar variables per cell remain integrated for arbitrary
original source rows. Orbit-dependent reference contacts are kept as
gas atoms, not evaluated at the identity or removed as scalar factors.

## 4. Scalar response, derivative reserves and the complete bound

The original density contains its classical scalar in the exact form
`XL = -g^(-2) X S_B(v*) + XL_0`. In (11) its coarse gauge response
has the actual factor `g^2`. Their product therefore cancels the
apparent inverse-coupling loss without a field, action or measure
rescaling. Pure normalization constants have zero coarse derivative.
The remaining scalar, source and fermionic bounds are the actual
C11/C13 input bounds.

For output jet order `k`, the proof uses input order `k+1` at radius
`2 rho`. Normalized Taylor tensors give derivative cost `1/(2 rho)`
because `n/2^n <= 1/2`. The actual right-frame multiplier has row and
column coefficient norm at most `3/2`, using `4 rho <= 1/4`, and hence
the displayed safe cost `rho^(-1)` includes its differentiated
coefficients. This is a finite real-jet argument and does not make
the smooth collar holomorphic.

The retained derivative from radius two to one costs `1/2`.
Contraction of two response-indexed rooted families costs at most
twice their product: the shared physical response site joins their
supports and the root lies in one of them. The sums include every
response spin and color value. These are precisely the constants in
(13), including the `E_f` product and the separate classical scalar
response. Thus the full right side of (11), not just one selected
channel, has the uniform conditional bound `K_B` stated there.

## 5. Local coefficients and the exact retained remainder

The 81 independent fine ghost offsets remain separately indexed.
The four families contain

\[
96+384+384+160=1024
\]

literal representatives per offset. Their engineering-dimension
classification is complete before equations or coordinate symmetries:
one gluino requires a curvature and allows at most one derivative;
three gluinos allow the alternating SU(2) color form with no remaining
derivative dimension. Fermi antisymmetry makes its three spinor inputs
symmetric. The complete cubic tensor space has dimension
`4 * binomial(6,3) = 80`; the checker verifies all 160 columns and
reconstructs all dependencies exactly.

The number 944 is only the remaining raw count after those cubic
relations. No rank 944 or rank 880 is prescribed for the actual finite
clover operators. In particular, a continuum Bianchi identity is not
substituted for a finite-lattice clover identity. The original E01
expressions are embedded as actual Clifford choices and orbit sums;
their onsite axial or reflection selection is not imposed on the
asymmetric blocked field.

I checked the actual-link extraction argument. There are at most 2500
links in the prescribed patch, and each representative has at most six
fundamental factors. Clearing the Cayley denominators to their sixth
power gives total degree at most 30000. Thus real coefficient tests
through that order detect every nonzero representative combination,
including the actual small-torus identifications and temporal seam.

The minor is chosen from the actual response matrix in fixed order.
Its entries lie in `2^(-16) Z[i]`, so a nonzero order-`r` determinant
has modulus at least `2^(-16r)`. The word bound `115/61 < 2` at Cayley
radius `1/8` gives the conservative `B_0 = 2^20 24^30000` bound.
The Cayley-to-exponential coordinate coefficient sum at `rho_C=rho/8`
is at most `4 rho_C/(1-3 rho_C^2) <= rho`. Only finite real chain
rules are used. Input order 30001 pays the derivative needed before
those order-30000 tests. The adjugate estimate gives exactly

\[
\sum_j|c_j|\le
1024^2\,1023!\,2^{16384}B_0^{1023}\rho_C^{-30000}K_B.
\]

Only redundant coefficient labels are eliminated using their exact
dependencies. No field, source, zero mode or term of the density is
discarded. The coefficients are extracted at zero external sources
once, and then used for every spectator. Their defining zero-source
insertion is independent of the subsequently chosen source rows or
their normalization. Each local representative is gauge invariant;
using fixed-coordinate tests to select numerical scalar coefficients
does not change that property or the covariance of the exact remainder.

Subtracting those full representatives gives the bound (17). All
higher field and source degrees, coincident contacts, equation terms,
finite Bianchi defects and winding supports remain in the remainder.
This controlled remainder is not asserted to be irrelevant or small
in a physical scaling limit. Nor does the finite minor normalize a
physical current or prove a nondegenerate physical response pairing.

## 6. Physical distance and source-radius factors

The support metric uses coarse cells of side `3a`. Differences of two
fine offsets have taxi norm at most eight. This gives the exact tail
`K exp(8s/3) exp[-sR/(3a)]`, with the same source-weighted norm as `K`.
Multiplying by the original defect factor `a^(-9/2)/g` on the pinned
common-volume family gives

\[
\frac{K e^{8s/3}}{g a^{9/2}}e^{-sR/(3a)}
\le\frac{\sqrt3K e^{8s/3}}{2\pi}
\left(\frac{15}{e sR}\right)^5.
\]

Here `log(1/a) <= 1/a` and the exact maximum of
`t^5 exp[-(sR/3)t]` give the bound. Each fixed retained physical row
adds its actual `(3a)^(-3/2)` dilation, yielding (20). The separate
Ward-mass family uses its own `1/sqrt(K_0)` coefficient and remains a
bare massless family, not a renormalized-coupling calibration.

I checked the final source-radius amendment (19a). An ordered
Grassmann source coefficient pays the inverse product of its declared
Grassmann radii. A real monomial also pays each real radius to the
negative degree; an unnormalized real derivative additionally pays
the product of its factorials. No Grassmann factorial is inserted.
The retained radius is one, so its coefficient extraction adds no
radius loss. These factors multiply both physical estimates and are
not silently set to one. The weighted tail or zero-external-source
retained polynomial bound is consequently distinguished from every
unweighted physical source coefficient. The admitted radius for a
dilated physical retained row shrinks by `(3a)^(3/2)`.

There is no uniform all-degree physical-source radius here. Other
source rows retain their actual anchored derivative norms; smearing
retains its actual lattice L1 sum. No remaining retained Berezin
integral or physical vacuum ratio is performed in these tail estimates.

## 7. Independent replay and its exact scope

From the repository root I ran:

```sh
python3 -I -B n1/research/overlap_adjoint_20261205/check_complete_quantum_defect_dec09b.py --source-root /workspace/scratch/5aff62b73364/overlap_e08_review_dec09b/sources --source-audit-output /workspace/scratch/5aff62b73364/overlap_e08_review_dec09b/independent_source_audit.json --output /workspace/scratch/5aff62b73364/overlap_e08_review_dec09b/independent_checks.json
```

The independent run passed **3179 exact assertions and 17 immutable
source audits**. Both output files are byte-identical to the frozen
receipts in section 1. I verified the final proof and manifest
amendments separately; neither changes the checker or either receipt.

The executed checks cover the full Clifford products, the 160-column
cubic rank and exact dependencies, actual average/clover path geometry,
right-frame algebra, both spectator parities, simultaneous precision
cases, and physical offset and dilation factors. The Gaussian fixtures
retain all twelve exterior variables: four fine, four retained and
four source coordinates. Both singular and nonsingular original
actions, the complete scalar and source polynomial, every mean and
pair contact, and all three pushed response terms are checked. These
are finite four-spinor algebra fixtures, not the full four-dimensional
ternary cell; the separate color and path checks have their own scope.

Neither the full conditional Haar integral nor an order-30000 quantum
response matrix is numerically evaluated. The stated uniform quantum
and finite-degree sufficiency claims rest on the analytic arguments
reviewed above. A passed finite program is not a substitute for them.

## 8. Acceptance boundary and review contributions

The complete fine fluctuation estimate, common actual-link coefficient
rule and bounded all-degree conditional remainder constitute new
insertion control beyond E01 classification and the earlier generic
Ward functional. They do not satisfy the entire E08 physical-measure
acceptance. The uncontrolled complementary coarse domain, original
vacuum-normalized retained source integrals, irrelevant scaling,
all-scale local renormalization and physical current normalization
remain explicit gaps. The earlier coarse support-boundary obstruction
remains applicable. No separate E09, E16 or C18 award follows.

The prospective seven-new-file, eleven-existing-dependency E08 packet
was checked against this scope and the unchanged ledger. Its four
historical C04/C11 references retain their existing PR #268 availability;
the other seven existing entries retain their actual assessed-main
provenance. This observation is not an assertion that a new assessment
has already been published or that the score has changed.

During review I required global bounds on artificial tuples, the
simultaneous rough precision split, complete path-site rooting and the
finite-jet reserve. I independently derived the split and replayed the
corrected implementation. Root supplied the conservative finite-Cayley
extraction outline, right-frame correction, and the final source-radius
and mass-notation clarifications. The separate scope reviewer challenged
channel dependencies and physical-tail interpretations. These are
disclosed contributions; the present signature is not represented as
review by someone who made no mathematical suggestions.

**Signed:** ChatGPT GPT-6 Astra Pro, `/root/overlap_dec09`, internal AI
analytic reviewer, 9 December 2026. Accepted only at the explicit
conditional, original massless first-block scope of the pinned proof.
