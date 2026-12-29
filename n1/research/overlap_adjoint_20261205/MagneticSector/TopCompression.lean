import TopPair

/-!
# Exact lower bounds from the single reduced determinant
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
theorem re_of_positive {x : ℂ} (a : 0 ≤ x.re) (b : x.im = 0) : x.re = ‖x‖ := by
  have h : (x.re:ℂ) = x := Complex.ext rfl ((Complex.ofReal_im x.re).trans b.symm)
  simpa only [Complex.norm_real,Real.norm_eq_abs,abs_of_nonneg a] using congrArg norm h

theorem vacuum_compression (e : d.C₀ = 0) (a : Roster (physicalPlus n) k)
    (b : Roster (occupied d.H) r) (z : VacuumFloor d) (o : Ordered Z) :
    ‖Z.D.det‖ ≤ (⟪a.ket,b.ket⟫_ℂ).re := by
  have h := vacuum_sign a b
  rw [re_of_positive h.1 h.2.2]
  have y := top_empty_bound o e a b (flat_ordered z o).1
  rw [flat_empty z o] at y
  exact y

theorem pair_compression (e : d.C₀ = 0) (a : Roster (physicalPlus n) k)
    (b : Roster (occupied d.H) r) (o : Ordered Z)
    (size : finrank ℂ (occupied d.F) + 4 = 6*n^4)
    (h : Function.Injective (plusRead (physicalPlus n) (occupied d.F)))
    (p : measuredPair (missing d.F) physicalJ K)
    (l : ℝ) :
    l^2*(‖Z.D.det‖*(1/32)) ≤
      (barePair a.ket b.ket (gridProbe n 0 K) (gridProbe n Real.pi K) l).re := by
  have y := bare_positive a b (f:=gridProbe n 0 K) (g:=gridProbe n Real.pi K)
    (fun _ => (profile_unit _).1) (fun _ => (profile_unit _).1) l
  rw [re_of_positive y.1 y.2]
  obtain ⟨u,hu,v,hv,nu,nv,_,_,t,eq,lb,_⟩ := p
  rw [reading_size d Z] at size
  refine le_trans ?_ (top_marked_bound o e a b size hu hv nu nv _ _ l)
  obtain ⟨T⟩ := slope_exists h
  rw [top_creation o T e hu hv,eq,norm_mul,norm_pow,norm_mul,Complex.norm_real,Real.norm_eq_abs,
    sq_abs,Complex.norm_real,Real.norm_eq_abs,abs_of_nonneg (by linarith only [lb] : 0 ≤ t)]
  exact mul_le_mul_of_nonneg_left
    (mul_le_mul le_rfl lb (by norm_num) (norm_nonneg _)) (sq_nonneg _)

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.re_of_positive
#print axioms XuGap.MagneticGrid.vacuum_compression
#print axioms XuGap.MagneticGrid.pair_compression
