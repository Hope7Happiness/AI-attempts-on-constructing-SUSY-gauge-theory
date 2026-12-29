import TopParticle

/-!
# Comparison with the original signed two-mass reading
-/
noncomputable section
namespace XuGap.MagneticGrid
open scoped InnerProductSpace BigOperators ComplexConjugate
set_option maxHeartbeats 1350000
set_option synthInstance.maxHeartbeats 180000
set_option maxRecDepth 5000

open Finset Submodule Module
open XuGap.MagneticFock947
open XuGap.ActualFiniteSU2OverlapU01 (Site Slot Op Config)
variable {n m k r K : ℕ} {P : Submodule ℂ (Fields n)}
variable {u v w t : Fields n} {f g : Site n → ℝ}

variable [NeZero n] {U : Config n} {B D β : ℝ} {s : Selection}
variable {d : Band U B} {T : BandSlope d}
open Matrix
variable {Z : Reading d m} {c : ℝ}

omit [NeZero n] in
theorem pair_scalars (x y : State n) (a b : ℂ) (f g : Site n → ℝ) (c : ℝ) :
    barePair (a • x) (b • y) f g c = conj a * b * barePair x y f g c := by
  simp only [barePair,double_mass,plusPair,map_smul,inner_smul_left,inner_smul_right]
  rw [←mul_assoc,mul_comm (_ * _) ((c:ℂ)^2),mul_assoc]
  congr 1
  rw [Finset.mul_sum]
  apply sum_congr rfl
  intro i _
  rw [Finset.mul_sum]
  apply sum_congr rfl
  intro j _
  ring

theorem bare_marked (Z : Reading d m) (p : saturated d (filled (graphColumns Z)))
    (f g : Site n → ℝ) (c : ℝ) (u v w t : Fields n) :
    (c:ℂ)^2*markedPair Z f g u v w t =
    barePair (filled ([u,v,w,t]++columns Z.R)) (filled (graphColumns Z)) f g c := by
  simp only [barePair,markedPair,markedEntry,saturated_four p]

theorem top_marked_bound (o : Ordered Z) (e : d.C₀ = 0)
    (a : Roster (physicalPlus n) k) (b : Roster (occupied d.H) r)
    (l : m + 4 = 6*n^4)
    (hu : u ∈ missing d.F) (hv : v ∈ missing d.F) (nu : ‖u‖ = 1) (nv : ‖v‖ = 1)
    (f g : Site n → ℝ) (c : ℝ) :
    ‖(c:ℂ)^2*markedPair Z f g u (gridJ physicalJ u) v (gridJ physicalJ v)‖ ≤
    ‖barePair a.ket b.ket f g c‖ := by
  obtain ⟨z,hz,p⟩ := bare_columns o e b
  obtain ⟨y,hy,q⟩ := bare_end o a (fourColumns u v)
    (by simp [fourColumns,pair_plus _ hu.2,pair_plus _ hv.2]; exact ⟨hu.2,hv.2⟩)
    (by simp [fourColumns,nu,nv,fieldJ_norm])
    (by simpa [fourColumns,add_comm] using l)
  have h : saturated d (filled (graphColumns Z)) := by
    intro v hv
    rw [p,map_smul,roster_full b hv,smul_zero]
  unfold fourColumns at q
  rw [bare_marked Z h,q,p,pair_scalars,norm_mul,norm_mul,Complex.norm_conj]
  exact mul_le_of_le_one_left (norm_nonneg _) (mul_le_one₀ hy (norm_nonneg _) hz)

theorem top_empty_bound (o : Ordered Z) (e : d.C₀ = 0)
    (a : Roster (physicalPlus n) k) (b : Roster (occupied d.H) r)
    (l : m = 6*n^4) : ‖markedEntry Z [] []‖ ≤ ‖⟪a.ket,b.ket⟫_ℂ‖ := by
  obtain ⟨z,hz,p⟩ := bare_columns o e b
  obtain ⟨y,hy,q⟩ := bare_end o a [] (by simp) (by simp) (by simp [l])
  rw [markedEntry,p,q,letters,LinearMap.id_apply]
  exact end_norm _ _ hy hz

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.pair_scalars
#print axioms XuGap.MagneticGrid.bare_marked
#print axioms XuGap.MagneticGrid.top_marked_bound
#print axioms XuGap.MagneticGrid.top_empty_bound
