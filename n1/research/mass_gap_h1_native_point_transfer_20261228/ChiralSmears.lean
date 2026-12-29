import D4Bridge.ChiralPairing
import XuGap.PlacedCore
import XuGap.PointCenter

/-! Factorization for ordered products of chiral operators on the common smooth domain. -/
noncomputable section
open MeasureTheory Filter Topology Set
open scoped InnerProductSpace ComplexConjugate ENNReal Classical
namespace XuGap.NativeSchwartz

set_option maxHeartbeats 600000

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    {Λ ι : Type} [Group Λ] [TopologicalSpace Λ] {J : JointSpectrum H}
    {Z : ContinuumSector J Λ ι}

variable {A B : CoreField J.resolution.smooth}

def rightClosed (Z : ContinuumSector J Λ ι) (A : CoreField J.resolution.smooth) : Prop :=
  ∀ i x, Z.fields.susy.bar i (A.act x) = A.act (Z.fields.susy.bar i x)

theorem rightClosed.placed (h : rightClosed Z A) (e : GapScale) (x : Spatial) :
    rightClosed Z (A.placed e x) := by
  let a := (e:ℝ)⁻¹ • spaceVector x
  intro i v
  change Z.fields.susy.bar i (J.translate a (A.act (J.translate (-a) v))) =
    J.translate a (A.act (J.translate (-a) (Z.fields.susy.bar i v)))
  rw [Z.chargeAdj,h,Z.chargeAdj]

theorem rightClosed.back (h : rightClosed Z A) (i : Fin 2) :
    Z.fields.susy.Q i (A.back Z.fields.vacuum) = 0 := by
  have hf (u v : J.resolution.smooth) : ⟪A.back u,v⟫_ℂ = ⟪u,A.act v⟫_ℂ := A.reverse.formal u v
  apply ext_inner_right ℂ
  intro y
  rw [Z.fields.susy.adj,hf,← h,← Z.fields.susy.adj,(Z.vacuum_susy i).1,
    inner_zero_left,inner_zero_left]

theorem rightClosed.factor (a : rightClosed Z A) (b : rightClosed Z B) :
    ⟪Z.fields.vacuum,A.act (B.act Z.fields.vacuum)⟫_ℂ =
      ⟪Z.fields.vacuum,A.act Z.fields.vacuum⟫_ℂ *
      ⟪Z.fields.vacuum,B.act Z.fields.vacuum⟫_ℂ := by
  have hf (v : J.resolution.smooth) :
      ⟪A.back Z.fields.vacuum,v⟫_ℂ = ⟪Z.fields.vacuum,A.act v⟫_ℂ :=
    A.reverse.formal _ _
  rw [← hf,← hf]
  exact chiral_pairing a.back (by intro i; rw [b,(Z.vacuum_susy i).2,map_zero])

theorem placed_mean (Z : ContinuumSector J Λ ι) (e : GapScale) (x : Spatial)
    (A : CoreField J.resolution.smooth) :
    ⟪Z.fields.vacuum,(A.placed e x).act Z.fields.vacuum⟫_ℂ =
      ⟪Z.fields.vacuum,A.act Z.fields.vacuum⟫_ℂ := by
  let a := (e:ℝ)⁻¹ • spaceVector x
  change ⟪(Z.fields.vacuum:H),J.move a (A.act (J.translate (-a) Z.fields.vacuum))⟫_ℂ = _
  rw [Z.core_vacuum,← neg_neg a,← J.move_inner,Z.move_vac]
  rfl

#print axioms XuGap.NativeSchwartz.rightClosed
#print axioms XuGap.NativeSchwartz.rightClosed.placed
#print axioms XuGap.NativeSchwartz.rightClosed.back
#print axioms XuGap.NativeSchwartz.rightClosed.factor
#print axioms XuGap.NativeSchwartz.placed_mean
end XuGap.NativeSchwartz
