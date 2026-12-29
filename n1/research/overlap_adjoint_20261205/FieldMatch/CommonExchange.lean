import CommonBoundary

/-!
# Graded exchange at the two original unprojected spatial sites
-/
noncomputable section
open MeasureTheory Filter Topology Set
open scoped InnerProductSpace ComplexConjugate
namespace XuGap
namespace EnergyUnits

set_option maxHeartbeats 1900000
set_option synthInstance.maxHeartbeats 200000
set_option maxRecDepth 5400

open Compose UniformGradient
open Continuum (PointFamily Motion Generators Sector Charges hookTests)

variable {V τ : Type} [AddCommGroup V] [Module ℂ V]
    {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    {L ι : Type} [Group L] [TopologicalSpace L] {J : JointSpectrum H}
    {Z₀ : ContinuumSector J L ι} {F : PointMultiplet Z₀.fields.susy V τ}
    {C : MultipletChart Z₀ F} {Ω : H} {one : V}
    {p : Bool} {X Y : ℝ → ℝ → Op H} {a : ℝ}

open Continuum (Point Ops)
variable {s : Sector J.resolution.smooth} {m : Motion s} {g : Generators m}
    {Λ : Type*} {P : PointFamily m Λ} {q : Charges g P.grade}
    {w : Momentum} {z : Z} {v : ℂ} {ℓ : Fin 4 → Λ}
    {x : ℕ → ℝ → physicalSite q z w}

variable {φ : V} {z₀ : Z}
    [MeasurableSpace L] {B₀ : SpinKinematics Z₀.action}
    {R₀ : SpinSlots 1 5 →ₗ[ℂ] V} {encode : Hook.S → τ}
    {M₀ : SpinMultiplet C B₀ R₀}

open Continuum (space)

theorem common_word_swap (loc : P.Local g q.positive hookTests)
    (hw : ‖w‖ = 1) (h₀ : w 0 = 0) (a b : Λ) (t : ℝ) :
    ∀ᶠ j in atTop, orderedWord g q.positive P a b w (Real.exp (-t)) j =
      gradePhase (P.parity a) (P.parity b) • orderedWord g q.positive P b a (-w) (Real.exp (-t)) j := by
  let x := sitePosition w (Real.exp (-t)) false
  let y := sitePosition w (Real.exp (-t)) true
  have hsep : |x 0-y 0| < ‖space x-space y‖ := by
    simpa only [x,y,sitePosition,Bool.false_eq_true,if_false,if_true,map_neg,
      edgePlace_equator h₀] using edge_separated hw h₀ t
  let r := (‖space x-space y‖ - |x 0-y 0|)/16
  have hr : 0 < r := by unfold r; linarith
  have e : 8*r + |x 0-y 0| < ‖space x-space y‖ := by unfold r; linarith
  have h := graded_sites (a := a) (b := b) g q.positive loc hr
    (u := fun _ : ℕ => x) (u' := fun _ : ℕ => y)
    (Eventually.of_forall fun _ => e) (tendsto_id (x := atTop))
  filter_upwards [h] with j hj
  have z := hj 0 (by rw [abs_zero]; positivity)
  simpa only [edgeSite,zero_smul,add_zero,heat_site_translate,id_eq,x,y,
    orderedWord,sitePosition,Bool.false_eq_true,if_false,if_true,smul_neg,neg_neg] using z

theorem common_swap (D : GradedLabels M₀ P q encode)
    (loc : (resolved P).Local g q.positive hookTests)
    (hw : ‖w‖ = 1) (h₀ : w 0 = 0) (p p' : Bool) (u v : V) (t K : ℝ) (hk : 0 < K) :
    clusterOrdered D p p' u v w t K =
      gradePhase p p' • clusterOrdered D p' p v u (-w) t K := by
  have hn : (-w) 0 = 0 := by simp [h₀]
  have hu : ‖-w‖ = 1 := by rw [norm_neg,hw]
  have h := common_word_swap (P := resolved P) (q := q) loc hw h₀
    (D.label p u) (D.label p' v) t
  refine tendsto_nhds_unique (cluster_ordered_limit D loc h₀ hw p p' u v t K hk)
    (((cluster_ordered_limit D loc hn hu p' p v u t K hk).const_smul
      (gradePhase p p')).congr' ?_)
  filter_upwards [h] with j hj
  rw [show (resolved P).parity (D.label p u) = p from D.parity p u,
      show (resolved P).parity (D.label p' v) = p' from D.parity p' v] at hj
  rw [hj,map_smul]

#print axioms XuGap.EnergyUnits.common_word_swap
#print axioms XuGap.EnergyUnits.common_swap

end EnergyUnits
end XuGap
