import XuGap.OriginalEnergyCutLimit851
import XuGap.SliceAlgebra
import XuGap.PairUnit

/-! Coherence of the actual ordered pair for arbitrary (not only
homogeneous) original fields. The four exact parity-labelled compact
approximations provide coherent outer corners, and the previously
checked bilinear pair sum gives their literal physical sum. -/
noncomputable section
open Filter Topology
open scoped InnerProductSpace ComplexConjugate
namespace XuGap
variable {V τ H Λ ι : Type} [AddCommGroup V] [Module ℂ V]
    [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    [Group Λ] [TopologicalSpace Λ] {S : JointSpectrum H}
    {Z : ContinuumSector S Λ ι} {F : PointMultiplet Z.fields.susy V τ}
    (C : MultipletChart Z F)

theorem originalEnergy_chart_pair_coherent (e : GapScale) {x y : Spatial}
    (h : x ≠ y) (a b : V) :
    CoherentSlice S e (C.pair e h a b) := by
  let r := ‖y-x‖/16
  have ht := norm_pos_iff.mpr (sub_ne_zero.mpr (Ne.symm h))
  have hr : 0 < r := by unfold r; positivity
  let w : ContDiffBump (0:ℝ) := ⟨r/2,r,by positivity,by linarith⟩
  have hs : 6*(r+w.rOut) < ‖y-x‖ := by change 6*(r+r) < _; unfold r; linarith
  let D (p : Bool) := Z.pointSlice (C.label p a) e
  let E (q : Bool) := Z.pointSlice (C.label q b) e
  let P (p q : Bool) :=
    pairSlice S e (S.atSite e x (D p)) (S.atSite e y (E q))
  have summable (p q : Bool) :
      PairSummable S e (S.atSite e x (D p)) (S.atSite e y (E q)) :=
    (Z.pointApprox (C.label p a) e hr).summable
      (Z.pointApprox (C.label q b) e hr) hs
  have coherent (p q : Bool) : CoherentSlice S e (P p q) := by
    let R (j : ℕ) := (((Z.pointApprox (C.label p a) e hr).A j).placed e x).product
      (((Z.pointApprox (C.label q b) e hr).A j).placed e y)
    intro c d hc hd
    exact coherent_of_limit R
      ((Z.pointApprox (C.label p a) e hr).pair_limit
        (Z.pointApprox (C.label q b) e hr) hs) hc hd
  have hsum : C.pair e h a b =
      (P false false + P false true) + (P true false + P true true) := by
    change pairSlice S e (C.site e x a) (C.site e y b) = _
    rw [C.site_parts,C.site_parts]
    rw [((summable false false).add_right (summable false true)).1.add_left
      ((summable true false).add_right (summable true true)).1 |>.2]
    rw [((summable false false).add_right (summable false true)).2,
      ((summable true false).add_right (summable true true)).2]
  rw [hsum]
  intro c d hc hd
  have h₁ := coherent false false hc hd
  have h₂ := coherent false true hc hd
  have h₃ := coherent true false hc hd
  have h₄ := coherent true true hc hd
  simp only [compressed,Pi.add_apply,mul_add,add_mul] at *
  rw [h₁,h₂,h₃,h₄]

theorem originalEnergy_line_pair_coherent {x : Spatial} (hx : x ≠ 0)
    (a b : V) (t : ℝ) :
    CoherentSlice S physicalUnit
      (fun c => C.linePair physicalUnit x (-x) a b (Real.exp (-t)) c) := by
  have h := two_sites (Real.exp_pos (-t)) hx
  intro c d hc hd
  exact originalEnergy_chart_pair_coherent C physicalUnit h a b hc hd

#print axioms XuGap.originalEnergy_chart_pair_coherent
#print axioms XuGap.originalEnergy_line_pair_coherent
end XuGap
