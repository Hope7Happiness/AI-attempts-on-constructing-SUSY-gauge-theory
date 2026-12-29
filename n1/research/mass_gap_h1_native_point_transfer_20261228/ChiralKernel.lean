import XuGap.ContinuumSector
import XuGap.ChargeBounds
import Mathlib.Analysis.InnerProductSpace.Projection

/-! The closed left-charge kernel defined by pairing against right-charge images. No spectral gap is assumed. -/
noncomputable section
open MeasureTheory Filter Topology Set
open scoped InnerProductSpace ComplexConjugate ENNReal Classical
namespace XuGap.NativeSchwartz

set_option maxHeartbeats 600000

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H]

variable {D : Submodule ℂ H} (S : Superalgebra D)

def leftKernel : Submodule ℂ H :=
  (Submodule.span ℂ {w : H | ∃ (i : Fin 2) (v : D), w = (S.bar i v : H)})ᗮ

theorem left_mem {x : D} (hx : ∀ i, S.Q i x = 0) : (x:H) ∈ leftKernel S := by
  apply (Submodule.mem_orthogonal _ _).mpr
  intro w hw
  induction hw using Submodule.span_induction with
  | mem w h =>
    obtain ⟨i,v,rfl⟩ := h
    change ⟪S.bar i v,x⟫_ℂ = 0
    rw [S.adj_bar,hx,inner_zero_right]
  | zero => exact inner_zero_left _
  | add _ _ _ _ h k => rw [inner_add_left,h,k,add_zero]
  | smul c _ _ h => rw [inner_smul_left,h,mul_zero]

theorem left_cut {P : ℝ → H →L[ℂ] H} (r : EnergyCut (S.P 0) P)
    {e : ℝ} (he : 0 ≤ e) {z : H} (hz : z ∈ leftKernel S) (i : Fin 2) :
    S.Q i (r.core he z) = 0 := by
  let u := r.core he z
  have hq := (S.preserve r he (r.core_fixed he z) i).1
  have hb := (S.preserve r he hq i).2
  have h : ⟪(S.bar i (S.Q i u) : H),z⟫_ℂ = 0 :=
    (Submodule.mem_orthogonal _ _).mp hz _ (Submodule.subset_span ⟨i,S.Q i u,rfl⟩)
  apply inner_self_eq_zero (𝕜 := ℂ) |>.mp
  rw [← S.adj_bar]
  change ⟪(S.bar i (S.Q i u) : H),P e z⟫_ℂ = _
  rw [← r.hermitian e he,hb]
  exact h

theorem crossed_energy {x y : D} (hx : ∀ i, S.Q i x = 0) (hy : ∀ i, S.bar i y = 0) :
    ⟪S.P 0 x,y⟫_ℂ = 0 := by
  have h : ⟪((4:ℂ) • S.P 0) x,y⟫_ℂ = 0 := by
    rw [← S.trace,LinearMap.sum_apply,sum_inner]
    apply Finset.sum_eq_zero
    intro i _
    rw [LinearMap.add_apply,Module.End.mul_apply,Module.End.mul_apply,hx,map_zero,
      add_zero,S.adj,hy,inner_zero_right]
  simpa [inner_smul_left] using h

#print axioms XuGap.NativeSchwartz.leftKernel
#print axioms XuGap.NativeSchwartz.left_mem
#print axioms XuGap.NativeSchwartz.left_cut
#print axioms XuGap.NativeSchwartz.crossed_energy
end XuGap.NativeSchwartz
