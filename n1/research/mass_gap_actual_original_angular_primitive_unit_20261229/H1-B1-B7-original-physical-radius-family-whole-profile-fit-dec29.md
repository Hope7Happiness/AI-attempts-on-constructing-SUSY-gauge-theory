# Original all-O physical whole-profile Laurent fit for native B7 ReferenceShell
2026-12-29, separate source donor only, exact source previous annular
fit independently accepted SHA f30c98b33be788948bd46947e179c17eeca95744349b31b8bcc87a94b0d19af0.
Same selected normalized original chart and physical probe catalogue,
Euclidean slab donor SHA641f8141… independently accepted. No generic
shell quotient or finite Ward proof repeated. No score claim.

## Exact destination from 947 (2026-12-29)
NativeOriginalB7PhysicalAnnulus947.lean strict source:
familySeed r k h := fun n => r_n^k • h; familySpace = complex linear
span over integer k×AnnularShape. Actual family h is a fixed element
of this span, hence a finite linear combination of such seeds.
NativeOriginalB7ReferencePhysicalRead947.draft.lean:
actualFamilyReading A₀ s n h v O i =
  annularMeasurement A₀ s O (h.val n) v n i.
NativeOriginalB7MeasuredReferenceShell947.draft.lean
nativeOriginalMeasuredReferenceShell takes:
  fit : ∀ h v O, ∃ (E : Submodule ℂ V) (_ : FiniteDimensional ℂ E)
      (Y : ℕ → E), ∀ i,
      Tendsto (fun n => actualFamilyReading A₀ s n h v O i -
                        P₀.eval i (Y n)) atTop (𝓝 0).
This fit has ordinary finite local approximation for arbitrary central O,
not only q-closed O or partnerFlux. It already incorporates r⁴ from
annularMeasurement; do not multiply by r⁴ twice. Shape coefficients use
the same physical normed annulus 1≤‖x‖≤2, embedding (r x,0), and genuine
ordinary R⁴ volume. All labels/probes/sources same original V/P₀/A₀.

## Primary exact inputs
Original Energy f372b94642123f4cdaf66743b9c0386515359e29 Thm1(2),(3)
full Euclidean slab estimate for separated clusters; original Expansion
d30933e9051322c756825cefb24e514532ac7276 Thm1(2),(26), original
probe-independent finite local field plus common scalar identity.
Operators 5fdc4007b02847b5bae766d53876d553a19fee4e Lemma2(b),(25),(26)
original analytic separated fields; Sectors
6796a9758621aeedf3eb7ae0f3dc992f681d19de §4 Sharp times extends
Operators Thm1 and Lemma2 on actual selected full-measure set.
Previous accepted slab source proves actual all-angle compact shape
scalar error via countable strict-time Euclidean decomposable
buffer words and scalar analytic continuity at equal time. The
argument applies to all shapes (x,0), x in the closed annulus:
fixed exterior gap t_i, r<t_i/8 and r≤t_i^6 meet slab constraints.
No extrapolation of spatial weighted cut norms to Euclidean time.
Same original exterior probes, fixed sector λ inside common admitted
full-measure set, finite coefficients in faithful normalized chart.

## Exact finite Laurent family source construction
Fix arbitrary actual central O and inserted v, and actual h∈familySpace.
By span membership choose finite coefficients c_j∈ℂ, powers k_j∈ℤ
and actual compact smooth AnnularShape tests h_j, j=1,…,N, with
  h.val(n) = Σ_j c_j r_n^{k_j} h_j.
The r_n = s(n)>0 and tend to zero. These are Laurent integer powers
on positive real radii cast to ℂ (no branch ambiguity); the c_j's
are constants, not varying arbitrarily with n. Empty span expression
gives Y≡0. For a nonempty finite family write k_min=min_j k_j.
For inhomogeneous v,O split into finitely many homogeneous pairs.
Choose a single finite output truncation varpi high enough for all
these pairs so δ=min(varpi+1−sum weights−ε′)>max(0,−4−k_min).
This is allowed by original all-order Expansion/Energy. A separate
proof for each h,v,O may choose different finite truncations, exactly
as the quantified fit allows. No uniform finite E over all integer
powers in the entire infinite familySpace is needed.

Let E be the span of true original uncentered identity and original
finite output label roster up to varpi, transported to the faithful
same normalized quotient. Let
  a_r(x)=ω(A_r(x))1 + D_r(x)
be actual finite local coefficient field at the origin for cluster
A_r(x)=v(rx) O(0), same probe-independent original canonical D_r.
Do not use selected-fiber recentering or independent fitted fields.
For r sufficiently small, x in the closed annulus, and each fixed
original probe i we have (by accepted full Euclidean slab donor)
  |A₀.obs_i((r x,0);v,O)−P₀.eval_i(a_r(x))| ≤ C_i r^δ
uniform in x. Here exterior heat buffer and starting r may depend
on i; actual a_r defined independently of i from common original
cluster. Continuous in x for each r>0 by original canonical coefficient
equation with fixed finite detecting matrix and separated analytic
kernel, so finite coordinate integration valid. For each h_j define
  b_j(r)=∫ h_j(x) a_r(x) dx ∈ E.
Set for every n in the common small-radius coefficient domain
  Y_n = r_n^4 Σ_j c_j r_n^{k_j} b_j(r_n) ∈ E;
zero outside that domain (finite prefix as scale→0).
Y_n is the subtype member of the same finite submodule E;
does not depend on spectator i. Linear integration of fields in
E means finite coefficient integrals, no Bochner convergence of
unbounded operators. Each linear P₀.eval_i commutes with integration
in this fixed finite span.

For i fixed, siteFits eventually holds; original annular read:
  actualFamilyReading = r_n^4 ∫ h.val(n)(x) A₀.obs_i((r_nx,0);v,O) dx.
By finite linearity and the individual bounds,
  |actualFamilyReading−P₀.eval_i(Y_n)|
  ≤ C_i Σ_j |c_j| ‖h_j‖₁ r_n^(4+k_j+δ) →0.
Every exponent positive by choice of δ; finite sum ensures limit,
even for negative integer powers. No uniform bound across i,
no bound or convergence on Y_n itself. This gives literal fit at
nativeOriginalMeasuredReferenceShell, all actual central O. If a
different recipient uses UNWEIGHTED whole-profile read (no r⁴),
replace Y_n by Σ_j c_j r_n^{k_j} b_j and choose δ>max(0,−k_min);
exact same proof. In the reference shell r⁴ is present and must
be retained once. Cannot apply a naive bounded-radius multiplier
theorem to negative powers of a previously low-order residual.

## Formal registration direction and exact limitations
Given actual original finite coefficient family slab source as
typed witness, choose finite Laurent span expansion for each h;
build one finite E and Y sequence by finite summation, then apply
nativeOriginalMeasuredReferenceShell exact fit field. This is
source math not a Lean proof of the physical family quotient.
947 owns finite Laurent seed family module and reference shell;
no duplicate shell algebra or Ward. The original normalized
physical stress and finite all-O rotation Ward remain distinct
inputs, likewise physical primitive all-cut source, X.nonzero,
strict condensate and independent C2 exponents. No B1 or B7
score change from this note.
