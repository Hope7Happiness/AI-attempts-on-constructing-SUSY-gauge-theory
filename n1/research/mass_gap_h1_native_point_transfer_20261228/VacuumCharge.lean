import D4Bridge.ScalarSmears
import XuGap.HookPair
import XuGap.HookDirections

/-! Vacuum expectation annihilates every dotted variation in the original chart, even for a field of mixed parity. -/
noncomputable section
open MeasureTheory Filter Topology Set
open scoped InnerProductSpace ComplexConjugate ENNReal Classical
namespace XuGap.NativeSchwartz

set_option maxHeartbeats 600000

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    {Λ ι : Type} [Group Λ] [TopologicalSpace Λ] {J : JointSpectrum H}
    {Z : ContinuumSector J Λ ι}
variable {V τ : Type} [AddCommGroup V] [Module ℂ V]
    {F : PointMultiplet Z.fields.susy V τ} {C : MultipletChart Z F} {s l : V}

theorem dotted_mean (C : MultipletChart Z F) (i : Fin 2) (y : V) : C.mean (F.bar i y) = 0 := by
  let u := Z.fields.vacuum
  have hw (t : τ) (p : Bool) : ⟪u,F.smear t p (F.bar i y) u⟫_ℂ = 0 := by
    rw [F.hbar,Superalgebra.dotted,rotatedAction,LinearMap.smul_apply,LinearMap.smul_apply,inner_smul_right]
    have h₁ : Z.fields.susy.Q i u = 0 := (Z.vacuum_susy i).1
    have h₂ : Z.fields.susy.bar i u = 0 := (Z.vacuum_susy i).2
    cases p <;> simp only [Bool.not_true,Bool.not_false,gradedAction_even,gradedAction_odd,
      LinearMap.add_apply,LinearMap.sub_apply,Module.End.mul_apply,inner_add_right,
      inner_sub_right,← Z.fields.susy.adj,h₁,h₂,map_zero,inner_zero_left,inner_zero_right,
      add_zero,sub_zero,mul_zero]
  have hp (p : Bool) : (Z.fields.form (C.label p (F.bar i y))).read 0 u u = 0 := by
    apply (C.part_value u u p (F.bar i y)).eq OriginValue.empty
    intro f _
    simp only [MultipletChart.readTest,LinearMap.add_apply,LinearMap.smul_apply,
      inner_add_right,inner_smul_right,hw,mul_zero,add_zero]
  exact (congrArg₂ (· + ·) (hp false) (hp true)).trans (zero_add _)

theorem vacuum_charge (C : MultipletChart Z F) (z : WeylPair) (y : V) :
    C.mean (F.rightHook.q z y) = 0 := by
  simp only [HookFrame.q,spinEval,PointMultiplet.rightHook,LinearMap.add_apply,
    LinearMap.smul_apply,map_add,map_smul,dotted_mean,smul_zero,add_zero]

#print axioms XuGap.NativeSchwartz.dotted_mean
#print axioms XuGap.NativeSchwartz.vacuum_charge
end XuGap.NativeSchwartz
