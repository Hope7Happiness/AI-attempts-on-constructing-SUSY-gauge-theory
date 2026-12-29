import XuGap.NativeOriginalFullHeatRestore947
import XuGap.ActualFaithfulSurfaceAdapter851

/-! Same actual chart and one fixed canonical ordered coefficient table.
The primary original Energy(4)/(5) buffered word source supplies all
three physical surface remainders without another scalar reader,
hlim, hEnergy on bands, or independently selected pair operators. -/
noncomputable section
open MeasureTheory Filter Topology Set Metric
open scoped InnerProductSpace ComplexConjugate ENNReal Classical
namespace XuGap.NativeSchwartz
set_option maxHeartbeats 700000
variable {V τ : Type} [AddCommGroup V] [Module ℂ V]
  {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
  {Λ ι : Type} [Group Λ] [TopologicalSpace Λ] {J : JointSpectrum H}
  {Z : ContinuumSector J Λ ι} {F : PointMultiplet Z.fields.susy V τ}
  (C : MultipletChart Z F)
  [MeasurableSpace Λ] {B : SpinKinematics Z.action} {R : PointLorentz C B}
  (Y : SpecialTensor R) (s : V)

theorem actual_half_sites_distinct {ω : UnitSphere₃} (hw : ω.val 0 = 0) :
    halfSite ω ≠ -(halfSite ω) := by
  simpa only [one_smul] using two_sites (show 0 < (1:ℝ) by norm_num) (halfSite_ne hw)

theorem surface_of_originalWordEnergy
    {tb : TensorBasis V} {q d m : ℕ}
    (W : TensorWindow tb q) (O : SlotTable (AngularHilbert d) V q)
    (mem : CollisionSpace Y s (LinearMap.range W.restore))
    (hInt : (O.extend W.read).integrable)
    {δ : ℝ} (hδ : 0 < δ) (Bnd : UnitSphere₃ → V → V → ℝ)
    (hWord : ∀ ω : UnitSphere₃, ∀ hw : ω.val 0 = 0, ∀ a b : V,
      a ∈ LinearMap.range W.restore → b ∈ LinearMap.range W.restore →
      ∀ᶠ t in atTop, ∃ D : H →L[ℂ] H,
        ‖D‖ ≤ Bnd ω a b * Real.exp (-δ*t) ∧
        ∀ u ∈ exteriorWords Z, ∀ v ∈ exteriorWords Z,
          Tendsto (fun j => fullLineObservation C
            (actual_half_sites_distinct hw) a b t (J.buffered u) (J.buffered v) j -
            C.point ((O.extend W.read).value a b (1,(cartesianModes d).eval ω) t)
              (J.buffered u) (J.buffered v)) atTop
          (𝓝 ⟪weightedBuffer J m u,D (weightedBuffer J m v)⟫_ℂ)) :
    SurfaceRemainders Y (cartesianModes d) (O.extend W.read) s := by
  apply surface_of_orderedPairs C Y s W O mem hInt hδ Bnd (m := m)
  intro ω hw a b ha hb
  filter_upwards [hWord ω hw a b ha hb] with t ht
  obtain ⟨D,hD,hread⟩ := ht
  exact ⟨D,hD,fun c hc => full_line_fixed_word_restore C
    (actual_half_sites_distinct hw) a b
    ((O.extend W.read).value a b (1,(cartesianModes d).eval ω) t)
    t m D hread c hc⟩

#print axioms XuGap.NativeSchwartz.actual_half_sites_distinct
#print axioms XuGap.NativeSchwartz.surface_of_originalWordEnergy
end XuGap.NativeSchwartz
