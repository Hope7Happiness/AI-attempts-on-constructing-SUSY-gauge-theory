# E16: existing finite identities and the missing joint quantitative estimate

Human operator: Li Botao. Independent audit: ChatGPT GPT-6 Astra Pro,
`/root/gate_review_dec10`. Date: 10 December 2026, Asia/Shanghai.
This is an AI scope audit, not external human refereeing or formal verification.

Input main: `bd345f8212dc5bd2f684d497edde3888f98a10cb`.
Input tree: `bc7262c4e7da74c86ad02a0b0ea01176c9ab685b`.
The assessed scores are Wilson--Majorana 58.58 and adjoint overlap 55.90.
No ledger, status, grade, or score is changed by this audit.

## 1. Unchanged E16 acceptance

The complete acceptance in `n1/milestones/ledger.json` is:

1. Assemble the current, stress tensor, single-insertion and multi-current
   contacts into one local renormalized generating functional or equivalent
   complete compatible hierarchy.
2. Prove compatibility with restriction to fewer sources, conjugation,
   fermionic permutation signs, and all already fixed physical normalization
   conditions.
3. Show that all four real supersymmetries act in this same functional, with
   no spectator-dependent subtraction, change of regulator, discarded sector,
   or reliance on a twisted subsector.

E16 is open on both routes. Its listed dependencies are E11--E15. The workflow
allows a useful result to be partial when a named uniformity, source family,
hypothesis, or limit remains missing. It does not permit the same supplier to
receive repeated partial credit under a new title. This audit applies that
standard equally to positive and negative scope decisions.

## 2. Already proved: an arbitrary finite compatible mark algebra

The strongest relevant existing statement is
[`double_current_legendre_contacts_dec08.md`](../../overlap_adjoint_20261205/double_current_legendre_contacts_dec08.md),
section 5, equations (17)--(20), blob
`b7e0a3ef6ad909ba5007fa9b676501a9a087f98a` at the input commit.

That section already keeps every finite collection of current and composite
marks in the original source polynomial. It constructs one source-coordinate
change over their complete finite mark algebra, differentiates the inverse
source Hessian, and proves graded derivative compatibility at every finite
order, including overlapping and coincident insertion positions. Removing
marks means setting those original marks to zero in the same functional.
It expressly excludes a separate spectator-dependent contact prescription.

Consequently, none of the following is new E16 evidence by itself:

- introducing one generating symbol for the already constructed marks;
- restating restriction, permutation, or ordered-derivative compatibility;
- formally adjoining the separately constructed stress insertion;
- applying another formal derivative without controlling its input amplitudes.

The earlier E13 result leaves current/three-gluino input amplitudes,
renormalized multi-current distributions, local collision counterterms,
common physical normalization, and nested-diagonal limits uncontrolled.

## 3. The one-mark quantum estimate is narrower

[`complete_quantum_defect_local_expansion_dec09b.md`](../../overlap_adjoint_20261205/complete_quantum_defect_local_expansion_dec09b.md),
section 3, blob `0e3f0a0128872d03f5139a7c52617dd503ae7d17`, proves a genuine
conditional first-block bound after all fine Haar and Berezin integrations.
It uses the original complete source/retained-field coefficient norm and
connected-support weights on the inherited strict intrinsic coarse domain.

Its bookkeeping mark is used at its first coefficient. For an even mark the
text explicitly specifies the first real jet. Its product of linear marked
factors therefore does not provide the repeated powers of an even insertion
on one support. Multiple insertion products cannot be bounded by multiplying
separately normalized one-insertion estimates.

The displayed one-mark bound, in that source's notation, is

\[
\left\|
\frac{\rho_b[T e^{\eta^TF\lambda+\sum t_\ell h_\ell}]}
     {\rho_b[e^{\eta^TF\lambda+\sum t_\ell h_\ell}]}
\right\|_{\le k,\rho,s}
\le 32\max(K_{\mathrm{mark},k},1).
\]

All ordinary source degrees in this estimate remain. What is absent is the
mixed coefficient bound for arbitrary finite additional composite marks,
including repeated stress marks and nonlinear iterated contacts.

The source's physical row cost remains explicit: a coefficient with (r)
ordinary physical fermion source rows incurs ((3a)^{-3r/2}). Its corresponding
source radius shrinks with (a^{3/2}). A new coefficient theorem must not
silently replace that by a fixed physical source radius.

## 4. Further prior art that a new proof must distinguish

The original C04 theorem
[`C04_FULL_SOURCE_SCHUR_AND_ROOTED_NORM.md`](../../openai_november_reproduction_20261201/overlap/C04_FULL_SOURCE_SCHUR_AND_ROOTED_NORM.md)
controls the entire conditional quadratic in the retained field and arbitrary
original linear source rows. The real C11 gas
[`EXACT_FIRST_COMPACT_REAL_COEFFICIENT_GAS.md`](../../openai_november_reproduction_20261201/overlap/EXACT_FIRST_COMPACT_REAL_COEFFICIENT_GAS.md)
already retains its full exponential and all source degrees. All four linear
current components can be put in that row family. This does not itself cover
an arbitrary even composite or nonlinear contact source exponential.

The older Wilson result
[`conditional_composite_sources.md`](../../stage45_october_curved_composites_20261128/conditional_composite_sources.md),
blob `5eabe7c683623fd08993813101db19bdd6d21064`, is more extensive than a
one-mark theorem. At fixed October depth and intrinsic curvature bounded by
the stated multiple of (g), it already controls arbitrary fixed-degree odd
local composite marks and finite lists of commuting square-zero even marks,
with same-support products, the full normalized connected coefficient log,
all original linear sources, and connected support decay. It includes the
original current and complete cubic Ward defect. Its own conditional measure,
terminal domain, and kernel must be retained; it cannot be transferred to
the overlap law by renaming symbols.

The abstract theorem in
[`cliff40_20261126/10/README.md`](../../cliff40_20261126/10/README.md),
blob `102683a9313ebaea1dc631dc61637164103da032`, already proves quantitative
multi-mark connected-tree estimates given a complete source-stable marked
chart and actual marked coefficient prices. Its separate review explicitly
leaves those physical hypotheses open. A new abstract version of that theorem
is not a new physical supplier; verifying its hypotheses on the original
November overlap or Wilson density can be substantive.

## 5. Strongest potentially new finite E16 supplier

A useful new partial result would control, on one fixed original first-block
domain, the mixed connected coefficients of all four original current
components, the full displacement stress, the generator/composite contacts,
and arbitrary finite iterated current contacts. The estimate must include all
fine Haar and Berezin integrations, all original source/retained-field degrees,
same-support products, and full connected supports. Its constants must be
uniform in lattice volume; any remaining powers of spacing and coupling must
be displayed in the original conventions.

Restriction, conjugation, and fermionic permutation compatibility must then
belong to this same quantitatively controlled hierarchy. A finite-order
coefficient hierarchy is sufficient at this scope; an unjustified analytic
exponential of an arbitrary unbounded high-degree bosonic contact is not.
Independent bookkeeping copies can extract repeated even occurrences without
changing the original physical insertion or omitting any coefficient in the
specified finite derivative.

A repeated-stress quadratic deformation alone is a useful E14/E13 supplier.
It does not automatically provide the complete E16 family. A proof including
all finite nonlinear contacts could supply genuinely new quantitative E16
content, even while its continuum limit and physical normalization remain
open. Whether it does so depends on its actual proved hypotheses and scope,
not the desired score.

The stress-shaped current-current contact in E13 and the independently
displacement-normalized full stress of E14 must also remain distinct until
their matching is established. Their exact difference may be retained as a
controlled contact or residual. Merely placing both in one polynomial does
not identify them.

## 6. Mathematical checks required of that supplier

The original Majorana forest interface is
[`majorana_forest_before_compact_integration.md`](../../stage40_connected_20261124/quartic/majorana_forest_before_compact_integration.md).
Its coefficient Gram input is
[`analytic_majorana_gram.md`](../../stage35_followup_20261124/gauge/analytic_majorana_gram.md),
blob `c3164539b470265661eadf373a58d913be1f58ac`.

The positive-replica Gram extension in the latter is valid. It uses the
complete coefficientwise scalar-entry row/support budget, expands the
Pfaffian multilinearly in complete coefficient vectors, and tensors both
halves of each skew Gram vector with unit replica vectors. It therefore keeps
the bound ((2\Lambda)^{n/2}) without a factor depending on replica count.
Pointwise operator norm or pointwise inverse decay alone is not its input.

The following remaining interfaces require an actual proof in the new note:

1. Complete globally guarded coefficient/network budgets for every actual
   covariance, mean, source shift, stress mark, and nonlinear contact.
2. The finite affine-Gaussian factors produced by real coarse derivatives
   must be stripped before applying a global coefficient supremum and then
   paid by genuine Gaussian moment estimates.
3. All fermionic covariance/shift support attachments must be joined with
   original compact supports before the final gauge integration and logarithm.
   Original bad-core charges remain attached to their original positive cuts.
4. Newly attached good coordinates retain their normalized good measure; a
   factor (p^{-1}) or a Gaussian normalization cost cannot be charged to every
   covariance-support site without paying it.
5. A fixed unused Gaussian precision and connected-support reserve must cover
   every finite contact order through explicit order-dependent constants.
   Successively shrinking the physical domain with contact order does not
   produce one common hierarchy on the originally claimed domain.
6. Roots lying inside residual covariance supports require the additional
   endpoint-to-root support sum stated in the original Gram/forest proof.
7. The collar's logarithmic force cannot be freely exponentiated or raised
   to arbitrary powers using smoothness of the collar alone. Repeated Ward
   variations must retain the complete derivative of the original weighted
   collar, or the claim must use the exact one-residual Ward identity with
   the controlled current/stress/contact sources.

No new proof, finite numerical test, status change, or score increment is
claimed in this audit. It supplies the novelty boundary and review criteria
for the proposed physical mixed-mark theorem.
