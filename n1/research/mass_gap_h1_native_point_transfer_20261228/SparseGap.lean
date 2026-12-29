import D4Bridge.PhysicalRows
import D4Bridge.SpacetimeGap

/-! Sparse comparisons of scalar readings replace supplied radial functions. The prescribed-limit variant uses only the shapes for the mean space. -/
noncomputable section
open MeasureTheory Filter Topology Set Metric
open scoped InnerProductSpace
namespace XuGap.NativeSchwartz

set_option maxHeartbeats 600000

open scoped InnerProductSpace ComplexConjugate ENNReal Classical


variable {V τ : Type} [AddCommGroup V] [Module ℂ V]
    {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    {Λ ι : Type} [Group Λ] [TopologicalSpace Λ] {J : JointSpectrum H}
    {Z : ContinuumSector J Λ ι} {F : PointMultiplet Z.fields.susy V τ}
    {C : MultipletChart Z F}
    [MeasurableSpace Λ] {B : SpinKinematics Z.action}
variable {d : ℕ}
attribute [local instance] sphere_compact
attribute [local instance] angularHilbert_finite
attribute [local instance] poleAngles_compact
variable {I : Type} {P₀ : Separated I V} {A₀ : SiteData I V}
    {n : ℕ} {D : LocalShapes V d n} {s : V}
variable {l : V} {c : FinitePart}
variable [IsTopologicalGroup Λ] [BorelSpace Λ] [LocallyCompactSpace Λ] [SecondCountableTopology Λ]

omit [MeasurableSpace Λ] [IsTopologicalGroup Λ] [BorelSpace Λ]
    [LocallyCompactSpace Λ] [SecondCountableTopology Λ] in
theorem same_tests (D : LocalShapes V d n) (f : Fin n → ℝ → ℂ) (v : ℂ) :
    testedSpace F P₀ A₀ (shapeTable D 0) s l v = testedSpace F P₀ A₀ (shapeTable D f) s l v := by
  have eq : (meanList (shapeTable D 0) s l : Option (Fin n) → V) =
      meanList (shapeTable D f) s l := by
    funext i
    cases i <;> rfl
  have hs : meanSpan (shapeTable D 0) s l = meanSpan (shapeTable D f) s l :=
    congrArg (fun g : Option (Fin n) → V => Submodule.span ℂ (Set.range g)) eq
  have identical {U W : Submodule ℂ V} [FiniteDimensional ℂ U] [FiniteDimensional ℂ W]
      (e : U = W) : sensors U P₀.eval = sensors W P₀.eval := by
    subst W
    rfl
  have sel : meanSensors P₀ (shapeTable D 0) s l = meanSensors P₀ (shapeTable D f) s l := by
    letI := mean_finite (shapeTable D 0) s l
    letI := mean_finite (shapeTable D f) s l
    exact identical hs
  let read (U : Submodule ℂ V) (K : Finset I) :=
    obstructionSpace
      ((U ⊓ LinearMap.range (F.rightHook.q (spinUnit 1))).map (panel P₀ K))
      (fun t i => siteAverage A₀ s i.1 t - v^2 * P₀.eval i.1 l)
  exact congrArg₂ read hs sel

theorem gap_from_sparse_tests {κ : ℝ}
    (det : slotDetection C) (cover : pointLabels C) (h : orbitReadings C B)
    (k : C.realTests) (hk : κ ≠ 0) (charge : weakNormalization C κ)
    (T₀ : SeparatedTests (orbitFrame det cover h).2.1 P₀ A₀)
    {scale : ℕ → ℝ} (pos : ∀ n, 0 < scale n) (hs : Tendsto scale atTop (𝓝 0))
    (fit : partnerFit F P₀ A₀ scale) (stress : physicalAnnularLaw F κ (orbitBasis det cover h) P₀ A₀ scale)
    (sc : PointScalar F s) (unit : ScalarIdentity F l) (hn : C.normalizedUnit l)
    (ne : C.mean s ≠ 0) (rel : siteRelation F P₀ A₀ c s l (C.mean s))
    (tests : sparseReadings (physicalRows D (orbitFrame det cover h).2.1
      (orbitBasis det cover h) (orbitFrame det cover h).2.2.1 s P₀ A₀)) :
    ∃ e : ℝ, 0 < e ∧ Z.fields.susy.P 0 Z.fields.vacuum = 0 ∧
      (∀ i, Z.fields.susy.Q i Z.fields.vacuum = 0 ∧ Z.fields.susy.bar i Z.fields.vacuum = 0) ∧
      J.HP e = 0 ∧
      (∀ v : H, J.cut e v = ⟪(Z.fields.vacuum : H),v⟫_ℂ • (Z.fields.vacuum : H)) ∧
      LinearMap.range (J.cut e).toLinearMap =
        Submodule.span ℂ ({(Z.fields.vacuum : H)} : Set H) ∧
      ∀ p ∈ jointSupport J.μ, p = 0 ∨ (0 ≤ p.1 ∧ e^2 ≤ p.1^2 - ‖p.2‖^2) := by
  obtain ⟨T⟩ := cap_exists B
  let a := orbitFrame det cover h
  have src := source_reading a.2.1 a.2.2.1 det sc unit hn
  obtain ⟨f,cov,err,surf⟩ := (physical_criterion T src).mp tests
  exact gap_from_spacetime_tests (O := shapeTable D f) det cover h k hk charge T₀ pos hs
    fit stress cov sc unit hn ne rel err surf

theorem gap_from_sparse_limits {κ : ℝ}
    (det : slotDetection C) (cover : pointLabels C) (h : orbitReadings C B)
    (k : C.realTests) (hk : κ ≠ 0) (charge : weakNormalization C κ)
    (T₀ : SeparatedTests (orbitFrame det cover h).2.1 P₀ A₀)
    {scale : ℕ → ℝ} (pos : ∀ n, 0 < scale n) (hs : Tendsto scale atTop (𝓝 0))
    (fit : partnerFit F P₀ A₀ scale) (stress : physicalAnnularLaw F κ (orbitBasis det cover h) P₀ A₀ scale)
    (sc : PointScalar F s) (unit : ScalarIdentity F l) (hn : C.normalizedUnit l)
    (ne : C.mean s ≠ 0)
    {U : Submodule ℂ (ℝ → ℂ)} (rel : consistent (testedSpace F P₀ A₀ (shapeTable D 0) s l (C.mean s)) U c)
    (tests : sparseReadings (physicalRows D (orbitFrame det cover h).2.1
      (orbitBasis det cover h) (orbitFrame det cover h).2.2.1 s P₀ A₀)) :
    ∃ e : ℝ, 0 < e ∧ Z.fields.susy.P 0 Z.fields.vacuum = 0 ∧
      (∀ i, Z.fields.susy.Q i Z.fields.vacuum = 0 ∧ Z.fields.susy.bar i Z.fields.vacuum = 0) ∧
      J.HP e = 0 ∧
      (∀ v : H, J.cut e v = ⟪(Z.fields.vacuum : H),v⟫_ℂ • (Z.fields.vacuum : H)) ∧
      LinearMap.range (J.cut e).toLinearMap =
        Submodule.span ℂ ({(Z.fields.vacuum : H)} : Set H) ∧
      ∀ p ∈ jointSupport J.μ, p = 0 ∨ (0 ≤ p.1 ∧ e^2 ≤ p.1^2 - ‖p.2‖^2) := by
  obtain ⟨T⟩ := cap_exists B
  let a := orbitFrame det cover h
  have src := source_reading a.2.1 a.2.2.1 det sc unit hn
  obtain ⟨f,cov,err,surf⟩ := (physical_criterion T src).mp tests
  rw [same_tests D f] at rel
  exact gap_from_spacetime_limits (D := U) (c := c) (O := shapeTable D f) det cover h k hk charge T₀ pos hs
    fit stress cov sc unit hn ne rel err surf

#print axioms XuGap.NativeSchwartz.same_tests
#print axioms XuGap.NativeSchwartz.gap_from_sparse_tests
#print axioms XuGap.NativeSchwartz.gap_from_sparse_limits
end XuGap.NativeSchwartz
