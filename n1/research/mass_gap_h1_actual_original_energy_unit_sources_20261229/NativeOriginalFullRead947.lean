import XuGap.NativeOriginalFullObservation947

/-! The fixed original compact pair limit is now the literal read supplied
to the radial Energy adapter. Both independent cut and bump limits are
outputs, not another calibrated scalar input. -/
noncomputable section
open MeasureTheory Filter Topology Set Metric
open scoped InnerProductSpace ComplexConjugate ENNReal Classical
namespace XuGap.NativeSchwartz
set_option maxHeartbeats 600000
variable {V τ : Type} [AddCommGroup V] [Module ℂ V]
  {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
  {Λ ι : Type} [Group Λ] [TopologicalSpace Λ] {J : JointSpectrum H}
  {Z : ContinuumSector J Λ ι} {F : PointMultiplet Z.fields.susy V τ}
  (C : MultipletChart Z F) {x y : Spatial}

def fullLineObservation (h : x ≠ y) (a b : V) (t : ℝ)
    (u v : J.resolution.smooth) : ℕ → ℂ :=
  fullCoreObservation C (x:=Real.exp (-t) • x) (y:=Real.exp (-t) • y)
    (fun eq => h ((smul_right_injective _ (ne_of_gt (Real.exp_pos (-t)))) eq))
    a b u v

theorem full_line_matched (h : x ≠ y) (a b : V) (t : ℝ)
    (u v : J.resolution.smooth) :
    matched (fullLineObservation C h a b t u v)
      (fun n : ℕ => ⟪(u:H),C.linePair physicalUnit x y a b
        (Real.exp (-t)) n (v:H)⟫_ℂ) :=
  full_line_observation_match C h a b t u v

def fullLineRead (h : x ≠ y) (a b : V) (t : ℝ)
    (u v : J.resolution.smooth) : ℂ :=
  limUnder atTop (fullLineObservation C h a b t u v)

theorem full_line_read_limits (h : x ≠ y) (a b : V) (t : ℝ)
    (u v : J.resolution.smooth) :
    Tendsto (fullLineObservation C h a b t u v) atTop
      (𝓝 (fullLineRead C h a b t u v)) ∧
    Tendsto (fun n : ℕ => ⟪(u:H),C.linePair physicalUnit x y a b
      (Real.exp (-t)) n (v:H)⟫_ℂ) atTop (𝓝 (fullLineRead C h a b t u v)) := by
  obtain ⟨z,hz,hc⟩ := full_line_matched C h a b t u v
  rw [fullLineRead,hz.limUnder_eq]
  exact ⟨hz,hc⟩

theorem full_line_hlim (h : x ≠ y) (a b : V) (t : ℝ)
    (u v : J.resolution.smooth) :
    Tendsto (fun n : ℕ => ⟪(u:H),C.linePair physicalUnit x y a b
      (Real.exp (-t)) n (v:H)⟫_ℂ) atTop (𝓝 (fullLineRead C h a b t u v)) :=
  (full_line_read_limits C h a b t u v).2

#print axioms XuGap.NativeSchwartz.fullLineObservation
#print axioms XuGap.NativeSchwartz.full_line_matched
#print axioms XuGap.NativeSchwartz.fullLineRead
#print axioms XuGap.NativeSchwartz.full_line_read_limits
#print axioms XuGap.NativeSchwartz.full_line_hlim
end XuGap.NativeSchwartz
