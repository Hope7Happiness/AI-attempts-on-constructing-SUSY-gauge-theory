import D4Bridge.CoreObservation
import XuGap.ReferencePower
import XuGap.StrongMoments
import XuGap.LineWords

/-! The full local term has a common smooth matrix value. A moving pair uses the same physical dilation at the two sites. -/
noncomputable section
open MeasureTheory Filter Topology Set Metric
open scoped InnerProductSpace
namespace XuGap.NativeSchwartz

set_option maxHeartbeats 600000

open scoped ComplexConjugate ENNReal Classical
variable {V τ : Type} [AddCommGroup V] [Module ℂ V]
    {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    {Λ ι : Type} [Group Λ] [TopologicalSpace Λ] {J : JointSpectrum H}
    {Z : ContinuumSector J Λ ι} {F : PointMultiplet Z.fields.susy V τ}
    {C : MultipletChart Z F}


variable {s a b d : V} {p q : Bool} {x y : Spatial}

theorem matched_local (C : MultipletChart Z F) (s : V) (u v : J.resolution.smooth) :
    matched (fun _ => C.point s u v) (fun n => ⟪(u:H),C.full s n (v:H)⟫_ℂ) := by
  have lim : Tendsto (fun n : ℕ => C.point s ((J.input n).includeBand u)
      ((J.input n).includeBand v)) atTop (𝓝 (C.point s u v)) :=
    (J.form_limit tendsto_natCast_atTop_atTop (Z.fields.form (C.label false s)) 0 u v).add
      (J.form_limit tendsto_natCast_atTop_atTop (Z.fields.form (C.label true s)) 0 u v)
  refine ⟨_,tendsto_const_nhds,lim.congr' ?_⟩
  filter_upwards [eventually_gt_atTop 0] with n hn
  exact (C.full_entry s (by exact_mod_cast hn : 0 < (n:ℝ)) u v).symm

def movingObservation (C : MultipletChart Z F) (x : Spatial) (p q : Bool) (s a : V)
    (u v : J.resolution.smooth) (t : ℝ) :=
  coreObservation C (Real.exp (-t) • x) (Real.exp (-t) • (-x)) p q s a u v

theorem moving_match (C : MultipletChart Z F) (hs : SingleParity F p s)
    (ha : SingleParity F q a) (hx : x ≠ 0) (u v : J.resolution.smooth) (t : ℝ) :
    matched (movingObservation C x p q s a u v t)
      (fun n => ⟪(u:H),C.linePair physicalUnit x (-x) s a (Real.exp (-t)) n (v:H)⟫_ℂ) :=
  observation_match C hs ha (two_sites (Real.exp_pos _) hx) u v

theorem matched_scale {f g : ℕ → ℂ} (c : ℂ) (h : matched f g) :
    matched (fun i => c * f i) (fun i => c * g i) := by
  obtain ⟨x,e,d⟩ := h
  exact ⟨c*x,tendsto_const_nhds.mul e,tendsto_const_nhds.mul d⟩

#print axioms XuGap.NativeSchwartz.matched_local
#print axioms XuGap.NativeSchwartz.movingObservation
#print axioms XuGap.NativeSchwartz.moving_match
#print axioms XuGap.NativeSchwartz.matched_scale
end XuGap.NativeSchwartz
