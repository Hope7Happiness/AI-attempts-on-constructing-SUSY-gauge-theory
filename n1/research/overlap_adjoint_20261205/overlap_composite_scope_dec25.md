# Scope of D03.2.2, D04.2, D07.2 and D10.2 after the fields of dimension four

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap D03.2.2, D04.2, D07.2, D10.2.
Li Botao, operator. Claude Opus 5.6 (Anthropic), separate scope reviewer, 25 December 2026 UTC.
The reviewer did not write the notes and is of the same model family as their author.
A reading by another model family is still needed. There was no external refereeing and no
formal verification.

Input main **bb3044668f073ab7a7d6a5c0dda5e36255bf351a**. Reviewed texts, by git blob:

* [the step note](overlap_composite_step_dec25.md)
  **bca7f6661525dcecbb6ec2e4a0574c10896fa3a1**,
* [the products note](overlap_composite_products_dec25.md)
  **47c1d184a5c7b66d951351f64591443df7210987**.

Read with them:

* [common trajectory](overlap_antiperiodic_common_dec25.md)
  **7b906167516995dad0b39bbe0d74309ae5ea4eb4**,
* [hierarchy](overlap_antiperiodic_hierarchy_dec25.md)
  **d952bce1348f10fc89a440d6ccea41c82a26e0b8**,
* [volume](overlap_antiperiodic_volume_dec25.md)
  **d0b834d5678f515f8feec873a7cf4d8c76e14f85**,
* [joint list](overlap_antiperiodic_tags_dec25.md)
  **fdafd97543cebdd16c0a437fedc72612c0d62d51**,
* [states](overlap_antiperiodic_states_dec25.md)
  **29703740ecaae04097e2ee4d223ae7b8436f0ae7**,
* [the previous scope](overlap_antiperiodic_scope_dec25.md)
  **ebb0fea10dba4e89ffc277a959e308536900828f**.

The gate texts are those of map 1.11.0, `n1/milestones/ledger.json`, blob
**49c1b7b4a53fee34f25610a498d6141cf4ab53c0**.

## 1. Decision

For spin antiperiodic on all four axes (AP):

| Gate | Decision | What decides it |
|---|---|---|
| D03.2.2 | **PARTIAL** | The family stops at dimension four. The text asks for all composites |
| D04.2 | **PARTIAL** | Same family. Adjoint identities are not stated |
| D10.2 | **PARTIAL** | Same family. The renormalization scale is not joined to these words |
| D07.2 | **PARTIAL** | Same family, and the full hierarchy of D10.2 is not available |

No gate is complete. None is left as "cannot be decided". On the family of dimension at most
four nearly every other clause is met. The exceptions have short repairs, given in §7.

The AP prescription is a proposal for map 1.12.0 and is not on main. The route text of map
1.11.0 fixes a temporal-antiperiodic field. So no record can change now in any case.

Below, $\mathcal F_{\le4}$ is the family of the notes: the identity, six bilinears, 24
currents and the 85 coordinates of $V_4$.

## 2. Does "all derivative and gauge composites" mean more than dimension four?

**Yes.** The list up to dimension four, with total derivatives, is not the full family.

**The text.** D03.2.2 "retains the complete D03.2 scope, including all derivative and gauge
composites of the generating fields". D03.2 "requires the complete generating local-field
family, with its derivatives and gauge composites". The title is "All derivative and gauge
composites on the target trajectory". No clause of D03, D04, D07 or D10 names a dimension.
The map does not define "generating". This does not help, for three reasons.

1. *Composites are more than generators.* The text asks for all composites **of** the
   generating fields. If these are $F$ and $\lambda$, the composites are all invariant local
   polynomials. If they are the currents and bilinears, their products at one point already
   have dimension six and more. Neither reading stops at four.
2. *The first leaves go beyond four.* D03.1 asks for "gauge-singlet products of the
   undifferentiated gluino at one position, through the full available Grassmann degree". That
   is degree twelve, dimension eighteen. D03.2.1 adds "arbitrary fixed ordered covariant
   differences on their slots". These were proved on another sequence, at positive mass.
   D03.2.2 "retains the complete D03.2 scope" on the target trajectory. So it contains the kinds
   of fields that were split off.
3. *Earlier reviews read it so.* [Local products §4](../../milestones/local_products_scope_1_9.md)
   lists as outstanding "the unrestricted generating fields, derivatives, multiple curvature
   factors". [The evidence for 1.11 §A](../../milestones/spectral_sources_evidence_1_11.md) says
   of Wilson results with several curvatures that they "do not supply all renormalized gauge
   composites or all their derivatives".

**What is absent.** At dimension $9/2$ there are 196 independent invariant coordinates before
equations of motion: 96 of $F\cdot\nabla\lambda$, 80 of $(\nabla F)\cdot\lambda$ and 20 of
$\epsilon_{abc}\lambda^a\lambda^b\lambda^c$. The derivatives of the 24 currents span 96. So 100 are
neither in $\mathcal F_{\le4}$ nor derivatives of it. In higher dimension the color singlets
of $\lambda\lambda F$, of $FFF$ and of four gluinos are absent, for example.

**The other side.** The previous scope named only composites of two clovers and derivative
bilinears, in its theorem T2 for D10.2 and D07.2. That described what was then missing. It did
not say that T2 suffices, and it cannot narrow the map. A reader who takes T2 and T3 as
sufficient conditions would be misled. This review does not use them so. E08.2 speaks of
"relevant and marginal" channels, but D03 does not use those words.

**What would settle it by proof.** One theorem:

> *On the trajectory of common §1, for each fixed dimension $\Delta$ and degree $p$: a basis of
> the gauge-invariant local polynomials in $F$, $\lambda$ and covariant derivatives of dimension
> at most $\Delta$ has renormalized fields, with triangular mixing into lower dimension and the
> same parity, normalized by readings at one physical length. Products of at most $p$ of them are
> subtracted by local fields of dimension at most $\sum_{i\in I}\Delta_i-4(|I|-1)$. Theorems 2, 4
> and 5 of the products note hold with these labels, with an explicit seminorm for each
> $\Delta,p$.*

"Every fixed $\Delta$" is enough. A bound uniform in $\Delta$ is not asked. This is **not** a
short addition. The notes use at three places that four is marginal. The growth in (7) of
products is below every power, while a field of dimension $\Delta>4$ grows like
$L^{(\Delta-4)s}$. Lemma 2 of the step note needs the flat ends only to first order, where the
factor $\sqrt L(1+O(|p|^2))$ has no correction. At second order it has one, so new mixing
appears. The Taylor order four and the norm $C^5$ also have to be raised.

**What would settle it by the map.**

* *A split.* Workflow §6 allows a new map version when a criterion materially changes, with the
  reason recorded and the combined weight preserved. D03.2.2 could be split into a leaf
  "all gauge-invariant local fields of dimension at most four, with their derivatives, on the
  target trajectory" and a leaf for every higher fixed dimension. D04.2, D07.2 and D10.2 would
  need the matching split, since they say "full" and "all fields". This would be **legitimate**
  if it is declared for all four routes, reviewed as a change of the criterion, and made
  separately from the award. Versions 1.9 to 1.11 split gates in this way.
* *A definition.* To declare "the generating family is the fields of dimension at most four" and
  to keep the full weight on that leaf would be a **relaxation**. It removes an obligation that
  the text contains. It is not a clarification and cannot be applied silently. It would need
  an argument that no later gate uses a higher field. I did not find one in the map. A draft
  on the supercurrent, `overlap_supercurrent_separated_dec25.md`, not on main, already uses
  fields of dimension $9/2$. I read only its introduction.

## 3. D03.2.2

1. *"Give uniform bounds by explicitly specified smooth-test seminorms so the limiting
   coefficients define distributions in all spacetime arguments."* **MET on
   $\mathcal F_{\le4}$.** Products (16) has a product of $C^5$ norms and a constant that does
   not depend on the period. The paragraph "Distributions" extends it to joint smooth tests
   with a seminorm of order $10p+2$. The Fourier sum needs an order above $9p$, so this
   suffices. The clause speaks of the limiting coefficients. At finite cutoff only Theorem 2 is
   available, with a constant that depends on $d$. The note says so.
2. *"Construct the required coincident extensions in one fixed renormalization scheme for the
   generating physical local-field family; demonstrate compatibility with the separated limits."*
   **MET on $\mathcal F_{\le4}$, NOT MET for the full family.** The recursion (5)–(6), the
   scalars (9) and the exponent (11) define all products at once. The scheme is fixed by
   $v_0(I)=0$ for $|I|\ge2$ and the readings of $J_0$ at length $a_0$. Every subtraction is made
   at one site. So on pairwise disjoint supports the product is that of the single fields,
   exactly at each cutoff (§4, item 2), and Theorems 2 and 4 pass this to the limits.
3. *"This does not earn the separate supersymmetry-current contact identities in E."* Respected.
   The products note §7 claims none.
4. *"The complete generating local-field family, with its derivatives and gauge composites,
   physical normalization, coincident extensions, uniform seminorms and consistency with
   separated limits on the actual common trajectory."* **NOT MET**, by §2. On
   $\mathcal F_{\le4}$ the normalization is a renormalization condition at the fixed physical
   length $a_0$. The clause says that D03 gives no current algebra, so a Ward normalization is
   not asked.
5. *"All derivative and gauge composites of the generating fields, their uniform seminorms,
   common physical identification and compatibility with separated limits on the actual
   trajectory."* **NOT MET**, by §2. The common identification holds on $\mathcal F_{\le4}$ in
   this sense: one array serves every product that contains the label (Theorem 1, last
   sentence), and birth at $N$ or at $t(N)$ gives the same limit (Theorem 2).

*The join of the two stages.* The parent says that "both stages must agree on the common
domain". The first leaves contain products of up to twelve gluinos at one position. On the
trajectory only products of two have a renormalized counterpart. So this agreement cannot be
stated yet.

**Missing sentence.** *"For every fixed dimension the renormalized gauge-invariant local fields
and their products exist on this trajectory, with explicit seminorms, coincident extensions in
one scheme and agreement with the separated products."*

## 4. D04.2

1. *"Choose a single regulator sequence/subsequence on which every coefficient in a countable
   dense test family and every fixed source degree converges."* **MET** on
   $\mathcal F_{\le4}$ with the elementary fields, measured links and gauge averages. Products
   Theorem 2 gives $L^1$ convergence for all levels, degrees and vectors.
   [Density §3](overlap_mixed_density_dec25.md) selects over all levels and all periods at once.
   The unbalanced elementary words, named in the present record, are in
   [family §1](overlap_mixed_family_dec25.md), which takes arbitrary products of the rows.
2. *"Extend by the D03 bounds and prove normalization, multilinearity, graded permutation
   relations, adjoints, and compatibility of overlapping source lists."*
   * Extension by the bounds: **MET** on the list, by (16).
   * Normalization: **MET**. The empty coefficient is one by family §2.
   * Multilinearity, graded permutations: **MET**, products §4, item 1, exact at finite cutoff.
   * Overlapping lists: **MET**, by the same item and the last sentence of Theorem 1. Words
     read at several levels are consistent by volume §4.
   * Adjoints: **NOT STATED.** Neither note states a relation between $\omega(\Theta F)$ and
     the conjugate of $\omega(F)$. [States §3](overlap_antiperiodic_states_dec25.md) states it for
     separated words of 30 marks. It is not stated for coinciding points, for the new fields or
     for the elementary data.
3. *"If only subsequential existence is proved, say so explicitly."* **MET.** Uniqueness is
   excluded in products §7.
4. *"The common full renormalized hierarchy, all adjoint and source identities and its
   distributional extensions on the actual target theory. A common functional on these labels
   leaves its other generators open."* **NOT MET**, by §2 and by the adjoints. The last sentence
   of the clause describes the present case.

Clause 4 says "all adjoint and source identities". I read these as the ones listed in clause 2.
The equation of motion of a composite word is not in that list. The products note excludes it,
and a record must exclude it too.

**Missing sentences.** That of §3, and: *"For every word $F$ of the list, also at coinciding
points and across the plane, $\omega_\infty(\Theta_qF)=\overline{\omega_\infty(F)}$."*

## 5. D10.2

1. *"At fixed renormalization scale, obtain the full Euclidean four-space source hierarchy ...
   with a declared common sequence for all compactly supported physical tests and fixed source
   degrees."*
   * The sequence: **MET** on the list. Theorem 4 has one subsequence of periods, after the
     cutoff limit.
   * The scale: **NOT JOINED.** Products §7 lists this clause as not given. The means exist.
     Common (1) fixes $\beta_0=x_*$ at length $a_0$, and
     [local Ward (10)](overlap_antiperiodic_ward_dec25.md) gives the third condition for $x_*$ in a
     set of full measure. Neither note says that its functional is taken there.
   * The **full** hierarchy: **NOT MET**, by §2.
2. *"Control the prescribed boundary conditions and all relevant topological/source sectors.
   State the lattice, mass and volume limit order exactly, and prove every interchange actually
   used."* **MET** for the AP target. Bare mass zero at every cutoff, $N\to\infty$, then
   $d\to\infty$ on selected equal sides. No interchange is used. All index sectors are summed
   in the undivided integral. Nontrivial center flux is not part of the declared functional, by
   common §4.
3. *"Prove volume-uniform distributional estimates sufficient to extend the common limit from
   the dense test family."* **MET** on the list by Theorem 3 and (16). The proof has no circle.
   Positivity at fixed $d$ uses Theorem 2 at total degree $pM^4$. The arrays do not depend on the
   degree at which they are used.
4. *"All fields and sectors of the target theory, fixed renormalization scale, ... volume
   estimates and justified order of limits at the full original scope."* **NOT MET**, by
   item 1.

**Missing sentences.** That of §3, and: *"$L$ is chosen large enough for the composite notes at
the outset, $x_*$ lies in the full-measure set of common §1, and the functional of Theorem 4 is
taken along the sequences chosen there."*

## 6. D07.2

1. *"On the full Euclidean four-space hierarchy obtained in D10, pass the proved exact or
   asymptotic reflection-positivity estimate through the declared cutoff/mass/physical-volume
   limits for every finite linear combination of positive-time physical source words. Use one
   common limiting hierarchy throughout."* **NOT MET**, since that hierarchy is not available. On
   the list it is proved: products Theorem 5 for the three kinds of labels, and Theorem 3 of
   [the joint list](overlap_antiperiodic_tags_dec25.md) for the elementary data. Both are on one
   functional, at planes $x_4\in(\mathbb Z+\frac12)a_0$ and at a positive margin. The bare mass
   is zero at every cutoff, so there is no separate mass limit.
2. *"Retain odd-spinor reflection signs, contacts, and zero-mode-saturated coefficients."*
   **MET** on the list. The signs are (17) and [current (1)](overlap_gram_current_dec25.md), with
   the conversion (3) of [plane](overlap_gram_plane_dec25.md) for both parities. No subtraction
   joins the two halves, by §4, item 4. Contacts inside a half are kept. The polynomial is
   undivided, and [saturation §1](overlap_mixed_saturation_dec25.md) resolves every word. The new
   stencils are words in the same slots.
3. *"Full continuum reflection positivity with all required physical operators, mass and volume
   limits and zero-mode-saturated coefficients in the common theory."* **NOT MET**, by §2.

The present record also asks for "the mixed spatial-frame and six-plane tests and unrestricted
massless saturated reflection on one hierarchy". These are in the joint list, on the time axis.
The sixteen local columns of [moments §2](overlap_spectrum_moments_dec25.md) are the clover and
polar columns of six planes, the three spatial frame columns and the first face.

**Missing sentence.** *"The reflected matrix is positive semidefinite for all words in the
renormalized fields of every fixed dimension, on the hierarchy of D10.2."* It follows by the
proof of Theorem 5 once the theorem of §2 is available with covariant readings.

## 7. Which gaps are short

| Gap | Gate | Repair |
|---|---|---|
| Fields above dimension four | all | Not short. The theorem of §2, or a declared map split |
| Adjoint identity | D04.2 | Short, below |
| Scale and choice of $L$ | D10.2 | One sentence, §5. No new estimate |
| One cutoff sequence for all periods | D04.2, D10.2 | One sentence, §8 item 3 |
| Joint smooth tests in the half space | D07.2 | One sentence, below |
| Relation of 24 fields to $\partial(\lambda\lambda)$ | D03.2.2 | Lemma or exclusion, §8 item 1 |

*The adjoint identity.* I checked this argument. It is not in the notes. Let $F$ be a word in
the three kinds of labels and centered auxiliary slots, with compact support. Choose a plane
$q'\in(\mathbb Z+\frac12)a_0$ below the support, with the margins of Theorem 5. The form on
$\{1,F\}$ is positive semidefinite, hence Hermitian. This gives
$\omega_\infty(\Theta_{q'}F)=\overline{\omega_\infty(F)}$ for even $F$. For odd $F$ both sides are
zero. For any other plane $q$ use $\Theta_q=T_{2(q-q')}\Theta_{q'}$ and the invariance under
$a_0\mathbb Z^4$ in Theorem 5. No separation is used. With elementary fields or measured links
Theorem 3 of the joint list gives the first part, for planes below the support. For the other
planes the invariance of that functional under $a_0\mathbb Z^4$ must be stated first. I did not
find it stated.

*Joint tests.* Theorem 5 is stated for product profiles. For a smooth function of all positions
with compact support in the half, multiply its Fourier series by a product of cutoffs supported
in the half. Each term is then a product profile in the half, and (16) sums the series. So
positivity extends to these tests.

These short additions would not complete any of the four gates on the present text.

## 8. Errors in the notes

**No mathematical error was found.** The following are points of wording or scope.

1. *Step §1.* The 24 combinations $K_{\alpha\beta\mu}-K_{\beta\alpha\mu}$ are called derivatives
   "to leading order". At the bare level the statement is exact. With
   $S_\mu(o)=X_\alpha(o)\cdot\operatorname{Ad}U_{o,o+\mu}X_\beta(o+\mu)
   -X_\beta(o)\cdot\operatorname{Ad}U_{o,o+\mu}X_\alpha(o+\mu)$ one has
   $h^2(K_{\alpha\beta\mu}-K_{\beta\alpha\mu})(o)=\frac12\big(S_\mu(o)-S_\mu(o-\mu)\big)$. What is
   **not** proved is that the renormalized field on these 24 vectors equals the derivative of
   the renormalized bilinear in the limit. The two use different matrices, $M^{(4)}$ and
   $M^{(3)}$. So the list contains these 24 fields twice, and their relation is open.
2. *Products §7, third exclusion.* It lists center flux next to the missing clause on the scale.
   Under common §4 other flux sectors are not part of the declared functional. The text should say
   so, or a reader will count an open requirement that the AP criterion does not have.
3. *Products Theorem 2.* "On one subsequence of cutoffs" is said after "Fix the period". One
   subsequence for all selected periods is needed in Theorem 4. It is available, because
   [density §3](overlap_mixed_density_dec25.md) selects over all periods.
4. *Products §7, first bullets.* They are headed by the gate names. They describe partial results
   for $\mathcal F_{\le4}$. They must not be copied as closure statements.
5. Both notes name an older input main. The blobs they pin agree with the present tree.

## 9. Text for a record of a dimension-four leaf

No gate is complete, so no list is ready for a closing record. The following is prepared for
the case that a map version splits off the leaf of §2 and the repairs of §7 are written and
read. It must not be used on the present text.

**hypothesis_checks**

* One SU(2) gauge field on periodic links, one adjoint Majorana field, the literal half overlap,
  the original smooth collar, the positive Berezin exponent, the complete source polynomial.
* Majorana field antiperiodic on all four axes, even extents, trivial center background.
* Bare mass zero at every cutoff. No separate mass limit.
* Equal sides $d=3^i$, $a_s=1/(n_0L^s)$, $n_0\ge n_*$. The fitted couplings of common (1), one
  $x_*$ in its set of full measure. $L$ is chosen first, large enough for the step note,
  Theorems 1–2, and the products note, Theorems 1–2.
* The three conditions: inverse coupling at $2\pi e_0$, wave at $\pm\pi(1,1,1,1)$ by hierarchy (1),
  local Ward reading at a fixed distance $\rho_0\le1/4$ by Ward (10).
* Cutoff limit first at each fixed period, then the period, on one subsequence of each. Onsets
  depend on the period, the degree, the box and the level.
* Fields: the identity, six bilinears, 24 currents, 21 products of two clovers and 64 bilinears
  with one covariant difference. Total derivatives by the profile.
* Fixed degree $p$. Profiles in $C^5$ with compact support, joint tests with a seminorm of order
  $10p+2$. Constants depend on $p$, the box, the margin and the observing level.
* One scheme: readings at the fixed length $a_0$, subtractions (5), (6), (9), (11) of products.
* Auxiliary words with the buffer of volume §1. Elementary fields, measured links and gauge
  averages as in joint list §1.
* Covariance of the tree records, the rooted prescription and the instruction law of repair §1
  under signed permutations.
* The packets of 24 and 25 December and their November inputs, with the modified lemmas that
  hierarchy §5 says are not written out in full.

**excluded_claims**

* Fields of dimension above four that are not derivatives of the listed ones.
* A bound uniform in the degree or a radius of convergence, a bound uniform as the level
  $s\to\infty$, a bound uniform in $d$ at finite cutoff, or explicit onsets.
* Uniqueness of the limit, clustering, nontriviality, a gap, continuous rotations, or continuous
  translations of words with overlapping supports.
* A Ward normalization, a conserved current, a stress tensor, a transformation law, an equation
  of motion for products, a contact of an equation row with a field of dimension four.
* Identification of the new fields with products of the elementary fields, or of the
  antisymmetric derivative bilinears with $\partial(\lambda\lambda)$, unless the lemma of §7 is
  added.
* The power of the logarithm in the rescaling of a field of dimension four.
* Positivity at finite cutoff. Positivity with elementary or measured data on a spatial axis.
  Oblique planes, and planes outside $(\mathbb Z+\frac12)a_0$ for words with overlapping supports.
* An index-resolved limit of the renormalized fields. Nontrivial center flux.
* Spin periodic on some axis, and any comparison of the limits of two characters.
* The full D03.2.2, D04.2, D07.2 and D10.2, and any grade for them.

Exclusion X8 in the scope review of the 1.12.0 proposal (blob
**04e5d08ab37ba1bb99aa5b69a1552d022c63584e**, not on main) says "no complete composite hierarchy
of D03, D04, D07 and D10". It stays true.

## 10. What was checked

*By hand.* The step note, Lemmas 1–4, Theorems 1–2 and the corollary, given linear, inverse,
tests, insertions §2, ends and powers. The products note, Theorems 1–5 and Lemma 1, given
connected, collision, scalar, birth, matching, density and current. In particular the exponents
$24/5$ and $22/5$, the induction with $\kappa_k=(2k-1)\delta$, the exponent $-2/5$ of (10), the
radii (14), the count (13), and the order of proof of Theorems 4 and 5.

*By computer.* Both recorded checkers passed with warnings as errors. They test finite statements
only. The 12 blobs pinned in the products note and the eight in the step note match the tree. The
pinned texts of the header are the same on main bb304466. A script of mine recounts $6$, $24$,
$21+64$ and the 24 derivatives, and the numbers at dimension $9/2$ in §2. Another tests the
identity of §8, item 1, for random links. They are not in the repository.

*Read in part.* Plane, halves, buffer, saturation, family, moments, contacts, the comparison note
of the gram packet, the occupied notes on bands and on inherited contraction, and local.

*Not read.* The November sources. The notes on widths, forest, target, small boxes, sewing,
transport, paths, and the temporal forms. The upstream estimates of the packets were not
proved again. The claim that they hold for AP rests on the hierarchy and transfer notes and on
their earlier reviews.

Signed by a separate scope reviewer, Claude Opus 5.6 (Anthropic), under
Li Botao, 25 December 2026 UTC.
