# Scientific reading of the spin prescription proposed for map 1.12.0

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap A01–F10.
Li Botao, operator. OpenAI Codex GPT-6 /root, 25 December 2026 UTC.
Input **bb3044668f073ab7a7d6a5c0dda5e36255bf351a**.

I reviewed Claude Opus 5.6's
[proposal](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/b329954702f8c62bbd6e1d1aefb28d214a4cf109/n1/milestones/overlap_spin_1_12.md)
(blob **9e1dfdac39a5b1a1a4a06d1c171c24ad33790848**) and
[scope review](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/b329954702f8c62bbd6e1d1aefb28d214a4cf109/n1/milestones/overlap_spin_scope_1_12.md)
(blob **04e5d08ab37ba1bb99aa5b69a1552d022c63584e**)
at the cited head of [PR 845](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/pull/845).
The comparison is against [the ledger](../../milestones/ledger.json)
at **ae488a8fc812ecec4a2e87af6e2953581db3f38d**, blob
**49c1b7b4a53fee34f25610a498d6141cf4ab53c0**.
This is an internal AI review from a different model family.
I contributed earlier proofs including the finite-cutoff
radius argument. For that work use the distinct readers in
[the earlier reviews](overlap_ap_reviews_dec25.md) and
[the other family's reading](overlap_ap_reading_dec25.md).
No external refereeing, formal verification or ledger change.

**Decision.** Accept the corrected criterion, including R1–R12,
for a versioned change of finite-volume prescription. I find
no loss of old default grades with the evidence and qualifications
below. Separately, on the new prescription I accept the B09
argument at [common §§1–6](overlap_antiperiodic_common_dec25.md),
blob **7b906167516995dad0b39bbe0d74309ae5ea4eb4**, for the
scope in §5 below. The earlier blob beginning with 33464e87 is superseded.
The two additional decisions for C14.2 and C18 have their own
[review](overlap_ap_scope_dec25.md). These decisions require the
same character throughout. None changes a grade for a theory
with periodic space.

## 1. Questions 1 and 2, A01 and scope of the revision

Section 2 fixes the gauge and matter integrals, boundaries,
orientation, normalization, all sectors and the order of limits.
The finite proofs of [regulator §§1–4](overlap_spin_regulator_dec25.md)
also hold on the even rectangular domain. At a fixed physical
side remove the cutoff first, then let the equal sides grow.
Choosing one axis as time, this removes inverse-temperature
and space cutoffs together. The ordinary trace statement
specifies **spin gluing**, including the three other antiperiodic
directions. It supplies neither a positive finite-cutoff
Hamiltonian nor a trace-class identification of the limiting
functional with a reconstructed operator. Time-periodic
parity gluing is a different prescription. No supertrace enters
the normalization. No equality of two infinite-volume limits
is required or inferred.

The 21 named leaves include A07 (periodic supertrace) and
B08.3.6 (grouped with its siblings). Nineteen of them contain
a literal thermal, seam or spin-boundary reference. The three
distinctions in A01, A07 and B09 remain explicit. I count 34
old route-specific lines with temporal-antiperiodic in C14,
D and E including D03.2. Change these only in the overlap
route, retain all shared clauses, and make the corresponding
workflow, route and record changes of §§3–4. No identification
of a Wilson clause with a new proof on that route is licensed.

The restriction to even extents on all axes and replacement of
the physical mass reading must appear in the revised hypotheses.
The trivial center is for the vacuum and trajectory. Retain
external center tests. At a fixed cutoff include every admitted
sector. From the rank argument one has
$\nu\in4\mathbb Z$ in this vacuum, with
$|\nu|\le 6V$ since $\nu=-\operatorname{Tr}(\operatorname{sign}H)/2$.
Thus "every multiple of four" in common §4 can only refer to
the allowed congruence class. Surjectivity onto that infinite
set at one cutoff would be false.

## 2. Question 3, the kinetic readings and B08.1

In [hierarchy (1)](overlap_antiperiodic_hierarchy_dec25.md),
blob **d952bce1348f10fc89a440d6ccea41c82a26e0b8**, let
$e=(1,1,1,1)$, $q_f=\pi/n_0$ and $n_s(i)=3^i n_0L^s$.
Then $q_f n_s(i)=3^i L^s\pi$ is an odd multiple of $\pi$.
The terminal physical momentum is $\pi e$.
The higher levels use the **same lattice** momentum.
On the short lift of [the wave](overlap_occupied_wave_dec24.md)
the derivative in direction $e$ is the sum of the four
kinetic derivatives. Projection uses only $T_0$. Its coefficient
in the singlet trace is
$$
 \frac23\,3
 \sum_{\substack{0\le\mu\le3\\\mathrm{kinetic\ directions}}}
      \operatorname{Tr}(T_0^\dagger T_\mu)
 =2\,(1/2)=1 .
$$
Taylor's integral remainder increases by at most
$|e|^2=4$ in the Hessian bound. Thus keep the larger fixed
constant before choosing $n_0$. There is no norm-of-momentum
division in this reading. The gauge row still uses $2\pi e_0$.
For the separate charged scalar test average over **all sixteen**
sign choices. They are the odd harmonics above, paired with
their negatives. Axis reflections permute this set. This is
the precise change required by [transfer §5](overlap_antiperiodic_transfer_dec25.md),
blob **1a67011c9425be742cd5cff4acbcb73e3a67962d**.

Fix once a rational $\rho_0>0$ sufficiently small for
[Ward §3](overlap_antiperiodic_ward_dec25.md),
blob **6ef50c5fd45efc5c925354a156d48a4df93dede7**.
Use its bound $\rho_0\le1/4$ and exactly
$$
 \varphi(y)=\max(0,\rho_0^2/16-|y-\rho_0e_4|^2).
$$
Use $f(y)=\varphi(y/\ell)$ at calibration side $\ell$,
$f=\varphi$ at fixed physical distance on the fitted family,
and also $\varphi(y/3^i)$ for the second distance in B08.5.
The closest axis site is within $a/2$ of the center, strictly
inside the ball at $a\le\rho/16$. Its normalized sample
weights are rational on the stated grids. They sum to one.
The [separate axis calculation](overlap_spin_axis_dec25.md)
and §5 of regulator for a single site give supplementary tests
at $1/3,d/3$. They are **not used** to substitute for this
choice. All B08 and fitted claims below use the specified ball.

With the common lift and probe, keep the four centered
differences in (1), both fit rows in (2), the cubic term
and full defect of (3). In the lift the separation is
at least $3\rho/4$, greater than six steps. The central
difference has absolute coefficient sum one per axis.
Paired spin signs give periodic gauge tangents. The
cofactor argument at nonzero index and the equal-chirality
contact at the other links give
$$
 c_1=s_2=\tau_2=0,\quad
 P(\beta,0)=0,\quad
 \delta(\beta,0)=-c_2\tau_1 .
$$
Use the quotient only for $Z\ne0$, $\delta\ne0$.
Apply [the exact responses](ward_mass_response.md) term
by term to this finite weighted sum. This differentiates
the density, every insertion, transport and pair contact
as well as the physical normalization. Blocking identities
are differentiated with their compensators. Any chain
rule uses its own differentiability domain. The mass test
is $\mathfrak m/a\to0$ at fixed side. No equality with
the slice prescription away from the selected root is used.
## 3. Question 3, absolute calibration and the three coupling choices

I checked [the replacement calibration](overlap_antiperiodic_calibration_dec25.md),
blob **fb547c74a060865e58a897a101757a0a025c9aff**, against
[energy](ward_mass_equal_action.md),
[the original cubature](ward_mass_calibrated_domains.md)
and [the four traces](overlap_ap_ward_dec25.md). Use its
unit-sum convention for all six readings. Restoring the
common unnormalized weight multiplies each determinant and
numerator by its square. It leaves the quotient unchanged.

**B08.2.1 and B08.2.2.1.** At each even $N\ge16/\rho_0$
decide the two nonzero tests of R4 by real algebraic arithmetic.
On the finite mesh the sines, cosines, phases and positive
square roots in the two symbols are algebraic. The gauge
constant-mode term is rational. All denominators on the
specified nonzero modes are nonzero. Hence zero can be decided
also at the finitely many cutoffs before the uniform onset.
Ward (9) admits every sufficiently large even cutoff.
No estimate of that onset is needed for the enumeration.

At bare mass zero, complementary skew blocks are products of
singular values bounded by one. The two variation bounds are
$$
 4(6/60)^2=1/25,\qquad
 4\cdot4(3/60)(6/60)=2/25 .
$$
They include the four trace terms and, in the second bound,
four differenced currents. The energy bound is
$6N^4/(2\cdot120^2)=N^4/4800$.
For $\beta_N=4\log N/K$, $1\le K\le2$, this gives the common
Lipschitz constant $N^5/1200$ in $K$, also for the shifted
vacuum. Dovetail rational points and cubature precisions in
the preceding interval, so a rational point that is a root
never blocks the search. The vacuum is strictly positive
and the two entire transforms are nontrivial by admission.
Thus a triple certificate appears at a finite stage.
Keeping the smaller of the three interval radii in calibration
§3 loses at most $\eta_N/2$ of the certified margin. Nested
lengths tend effectively to zero. This gives one $K_0$,
conditional only on the fixed admissible rational choice.
Since $\widehat Z(0)\le1$,
$$
 |\delta_N(0)|=|\widehat c_2(0)\widehat\tau_1(0)|/
                     \widehat Z(0)^2\ \ge\eta_N^2 .
$$
For $|m|\le1/4$ the Cauchy derivative bound is $4M_N$
on each undivided quantity bounded by $M_N$ on the half disk.
On the radius of calibration (4) the losses are at most
$\eta_N^2/2$. The logarithmic derivative of the normalized
determinant therefore costs at most
$8M_N/\eta_N^2+16M_N/\eta_N$. Every polynomial coefficient
has the same physical vacuum in its denominator, with separate
integrations in products.

**B08.2.2.2, B08.3.1–6 and B08.4.** The actual evaluation
point $m=0$ lies in every such disk for the one $K_0$.
There the numerator vanishes as a function of **coupling
at mass zero**. Reading "identically zero" in calibration
§4 as an identity on a mass disk would conflict with Ward (9).
All finite inverse costs multiply zero for the exact root,
so $\mathfrak m_N(0)/a=0$ at every admitted cutoff at these
same couplings. This proves the original B08.3 alternative
in each of its six leaves and keeps the B08.4 family inside
its calibrated domains. No electric and magnetic pencil
bound, bracket or spatial zero-mode example is asserted here.

**B08.5 and C16.** On the fixed-output trajectory apply the
same test at both distances, choosing $n_0$ above both
thresholds. Compose the two entire transforms and
$\partial_m(Z^2P)|_{m=0}$ with the nonconstant analytic
bare coupling in [trajectory (5)–(6)](overlap_occupied_trajectory_dec24.md).
Exclude their isolated zeros at every specified period and depth,
in addition to the exceptional sets for the vacuum. This
keeps a full-measure set of targets $x_*$. For simultaneous
absolute scales at these targets apply the sublevel construction
at the end of [axis](overlap_spin_axis_dec25.md) to the two
**ball** readings with normalized weights. Enumerate the pairs
of regulator and reading by $r\ge1$. For integer $h\ge1$ the
first dyadic threshold $2^{-q}$, $q\ge2$, below which the
minimum of the three shifted moduli for vacuum, $c_2,\tau_1$
has relative measure at most $2^{-r-h}$ exists by continuity
of measure from above. Include equality in that sublevel set.
The total excluded fraction is at most $2^{-h}$. The union
over $h$ of the good sets has full measure and gives all
absolute scales at once with one such $h$. These are
existence bounds, with no asserted computable onset. The same
Cauchy calculation applies at fixed fitted bare coupling.
When refitting, use the analytic path and its smaller disks
in [charged calibration §§1–2](overlap_charged_calibration_dec25.md).
The exact-root alternative is thus available at the actual
output coupling too, without importing the $K_0$ estimate.

For the intermediate displaced logarithmic family apply
[addendum §3](overlap_antiperiodic_addendum_dec25.md),
blob **6a573baea6b44e6036946a36f318087d713633dd**.
Start sufficiently far out in **spacing** for the fixed
physical test, and impose the relative-distance test as
well. The positive slope in $\xi$ excludes only countably
many values over the countable set of pairs. This is one
$\xi$ for all required enclosing cubes. Eighteen completed
records used that family in the old assessment. Once D02.1
uses the unmodified alternative, it takes H7–H11 in place of
H5. A proof about one of the three families is not a
calibration of the other two.
## 4. Questions 4 and 5, retention at the old grades

I used all four rows of the proposal's table. The two
counts 22 and 36 are a division by how the original proof
changes. Even among the first 22, record the new domain.
For the twelve replacements use §§2–3 here. The five
complete parents B08, B08.2, B08.2.2, B08.3 and D02 then
follow by conjunction. My count of complete and partial
**leaves before new decisions** is as follows.

| Group | Complete | Partial | Reading at the changed steps |
|---|---:|---:|---|
| A | 9 | 0 | [Finite law §§1–2](overlap_spin_regulator_dec25.md) |
| B | 20 | 1 | [Finite law §§3–5](overlap_spin_regulator_dec25.md), §§1–3 here, new common prescription for B09 |
| C | 17 | 2 | [Blocking §§1–4](overlap_spin_blocking_dec25.md), [integration §§1–7](overlap_spin_gaussian_dec25.md), [repair §§1–4](overlap_spin_repair_dec25.md) |
| D | 10 | 10 | [Limits §§1–5](overlap_spin_limits_dec25.md) |
| E | 14 | 10 | [Current calculations §§1–6](overlap_spin_currents_dec25.md) |
| F | 0 | 10 | [Charge domains §6](overlap_spin_currents_dec25.md) |

In particular I checked the following changes in addition
to B08.5 above.

* **C14.1.** For the gauge estimate the positive window
  $a/\sqrt{1+\log\beta}\le m\le a$ lies above
  $a\beta^{-1/10}$ eventually. On the logarithmic trajectory
  it also lies above $e^{-B\beta}$ for $B>\pi^2/3$.
  The direct comparison of blocking §3 costs
  $C_B(\beta^2/N+e^{-B\beta})$ per site on this window.
  This supplies the folded pressure inputs while retaining
  the signed transport in the means and the deterministic
  supremum after expectation.
* **C17.** Keep the same kinetic readings, local Ward
  condition of §2, measured rows and contractions. The
  complex Gaussian and flag estimates needed from the
  modified November integration are stated in the integration
  note, with the original real Wilson inputs named there.
  Repair §§1–2 proves H11 with the same instruction field
  at overlapping reads. The error sum in blocking §4 uses
  strictly increasing comparison depths. The onsets still
  depend on the period and the fixed data.
* **D02.1 and D02.2.** Use the unmodified alternative of
  [expanding words §§1–2](overlap_mixed_expanding_dec25.md).
  The signed source determinant at equal counts $k$ has
  factor $(-1)^{k(k-1)/2}$, with another $(-1)^k$ for
  field order. On disjoint paired balls in one chirality
  it is a product of signed positive norms. For unequal
  counts at width one the error is bounded at degree $b$
  by $C_1b^b a^{2\varepsilon}$ in variation. At positive
  width use the shared births. Two separated odd groups
  have no cross entry in the comparison, including their
  birth supports. Limits §3 retains all higher rows, the
  undivided saturated coefficients, the transported tests,
  the fixed path grids and common refinement. Use the same
  pressure down to zero as for D05.
* **D05.** Limits §3 uses the [four-sign pressure](overlap_spin_pressure_dec25.md),
  the rank-preserving flat holonomy interpolation and
  the original fixed scale on the **unit** torus. The
  surplus eight excludes the specified matched Wick
  contractions. The positive lower bound has the factor
  $(c_K/3)^{12V}$ at one chosen scale. Do not transfer this
  margin to a growing volume or to a comparison allowing
  different same-chirality covariances at each draw.
* **D10.1.** Use [limits §§1–2 and 5](overlap_spin_limits_dec25.md)
  with the open tile at fixed physical size. The boundary
  cost at positive mass is $Cn^3\beta^3$ for tile side
  $n$, independent of the number of tiles. The signed
  cuts lie outside the lifted short tests. The unmodified
  linear restriction has the three limit orders with the
  original mass floor. The separate massless restrictions
  are not an absolute four-row saturation bound.
* **E13.1.** A positive resolvent majorant alone would not
  establish the residue. Retain [massless boxes (4)](overlap_massless_boxes_dec23.md)
  with [addendum §1](overlap_antiperiodic_addendum_dec25.md)
  as specified in R8. The common open tile proof is
  in limits §1. Independently, pressure §§2 and 5 give the sharp
  rectangle moments, with density cost
  $C(1+\log\beta)^{33}\beta^{-3/2}$. This permits retaining
  $24 I_m\mathcal P_{\mu\nu}C^{-1}$ and the power $a^{3j'}$
  for $2j'$ raw slots in [currents §3](overlap_spin_currents_dec25.md).
  At zero only the joint Hermitian two-point conclusion
  after applying $C$ is used. The common extension and
  signed midpoint subtractions at every fixed degree use
  $m\ge\beta^{-1/4}$.

Keep the limits of confidence in the earlier reviews.
For instance E01 requires the full stabilizer of the period
tuple, E04 the recomputed witness, and B02 the local pulse
at sufficiently large side for the negative statement.
All 33 partial leaves have an advancing result on this
prescription. For B09 replace the old citation to a
spatially periodic slice by the common family. No prior
partial conclusion by itself proves the new positive form.
## 5. Separate review of B09 after the prescription change

I agree with [the scope decision §4](overlap_antiperiodic_scope_radius_dec25.md),
blob **29eff311bd7aa6ae7b83166b5f5edfff3afb6f54**, using
the corrected common note and the following scope.

**Clause 1, simultaneous hypotheses.** The only direct users
in the ledger are B10 and D01. They need the same original
functional, complete finite contacts, the common trajectory
and the actual estimates in its claimed test class. The
positive-mass chart of B05 and small-coupling tests of B02
alone would not prove this.

1. Choose the large reference data once, then $x_*$ in the
   intersection in §3. At $(d,N)$ with $d=3^i$ use
   $\beta_N-2\kappa$ of common (1), the two actual kinetic
   conditions of §2 and $m=0$. Extract periods and depths
   for the vacuum, density and continuation, then take the
   further subsequence of periods for [joint words §§1–5](overlap_antiperiodic_tags_dec25.md),
   blob **fdafd97543cebdd16c0a437fedc72612c0d62d51**.
   Further selection leaves every exact equality and each
   summable estimate intact. Keep the countable family of
   shrinking widths fixed before making the ratio selection.
2. For locality, the Wilson gap and signed hops persist.
   In the integrated arrays retain the regular bounds through
   six derivatives and exceptional terms in value with the
   $e^{2n}$ cover weight. On the weak chart the projected
   logarithm has the stated tail
   $C_B L^{4s}\exp(-c\Delta L^{19s/20})$ for reaching
   physical distance $\Delta$. This uses the real Wilson
   hypotheses of [the integration proof](overlap_spin_gaussian_dec25.md)
   and the occupied estimates of blocking §4.
3. For the sources use [radius (1)](overlap_ap_radius_dec25.md),
   [the monomial count](overlap_spin_repair_dec25.md)
   and [continuation (2)](overlap_ap_continuation_dec25.md).
   These include the physical rescalings and all label
   degrees at one radius on the specified compact list,
   with the fixed elementary budgets, widths, measured
   histories, equation contacts and joint noise. The bound
   is uniform in surrounding period after its onset.
   The joint-word limit uses each fixed degree. No arbitrary
   sequence of changing gauge tests is inferred from it.
4. For positivity, at fixed side and with $A_j$ of
   [division (2)–(4)](overlap_gram_division_dec25.md),
   the normalized error on a fixed centered list is bounded
   by $C_k 2^{-(N-j)} e^{C A_j}$ times its input norms.
   At the joint birth $j=\lfloor(\log_L\log x_N)/8\rfloor$
   one has $A_j/(N-j)\to0$. Indeed $V_j\le
   V_0(\log x_N)^{1/2}$, $x_j\le x+C_L(1+j)$ and $x_N$
   grows at most linearly in $N$. The additional fixed row
   powers of $a_j^{-1}$ have logarithm $O_k(1+j)$, and
   the comparison of microscopic with masked insertions
   has a decaying birth error. The comparison has its **own**
   real multiplier and kinetic data. The physical side is
   at zero bare mass. This gives asymptotic positivity on
   buffered, gauge-invariant half-space words in the two
   parities at the link planes of common (P). Include the
   entire supports in the positive margin and the specified
   $B a_l$ buffers for level $l$. For the elementary fields,
   raw rows and measured tower use joint words (5) on the
   **time axis**. The extension to these data uses the
   limiting contact map. The conclusion for the centered
   auxiliary list holds on all four axes. No positive
   Hamiltonian is posited.
5. On actual centered microscopic slots all invertible
   contractions pair opposite chiralities. On a zero
   stratum saturate the kernel first. Thus the surviving
   microscopic excess is fixed up to sign by the index.
   On **renormalized labels** charge is preserved only
   modulo four. A nominal excess four is insufficient
   to conclude support on nonzero index after mixing.
   The exact remnant, the vanishing of the two local
   same-type coordinates and the local mass zero hold
   together. The finite-regulator inequality $\delta(0)\ne0$
   is required only before taking limits.
6. The response bound of common (2) is on the local scalar.
   The charged test error after averaging over the sixteen
   modes is at most $C(2\pi/n_0+e^{-A m_L})$, so the
   normalized real derivative at zero lies in $[3/4,5/4]$.
   The analytic bound per root of
   [ball §4](overlap_charged_ball_dec25.md) controls the
   difference from that derivative by
   $(32M_f/r)(2|u|/r)^2$ on $|u|\le r/8$.
   Shrink the disk once to make this at most $1/4$.
   Integrating on a segment gives real part of the divided
   difference at least $1/2$ and modulus at most $3/2$.
   In [refit (2)–(4)](overlap_charged_refit_dec25.md) the
   triangular kinetic derivative has second diagonal of
   modulus at least $13/16$. The change of parameters is
   even and quadratic at zero, leaving the derivative
   unchanged. The same smaller-disk argument applies.
   The local Ward conversion is by the analytic unit of
   charged calibration (5) on a possibly shrinking disk.
   In particular no uniform inverse Ward determinant
   has been deduced or used. The other fitted coefficient
   $-s_1/\tau_1$ also has no such bound.

**Clause 2, boundary and limit.** Use §1 above and common §4.
The nested limits exist for the precise joint list by
joint words (4) with the shared contact measure. A single
joint diagonal is available with the restrictions on data
and the delays there. Infinite space at fixed spacing and
time extent belongs to B07 only. Thermal spin with periodic
space and the periodic parity trace are both distinguished.
No center sum is taken.

**Clause 3, native comparison.** This route is adjoint overlap.
The native-specific obligation is inapplicable. The comparison
actually used satisfies the rescaled error estimate of item 4
at the massless endpoint.

**Recommendation.** On adoption, retain H1–H11 and X1–X9
of the proposal's scope review wherever applicable, with the
proof of H11 above. Record the correction on charge attribution
and the boundary meaning of trace. Under the same inherited
integration inputs as C16 and C17, B09 meets its three clauses.
This does not prove the opposite-chirality low-energy limit
of D01, full composite hierarchy, physical charge algebra,
vacuum or a gap. Distinguish the retention pass from the three
new decisions and verify their ledger implementation separately.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
