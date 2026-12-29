import ScatterPlateau

/-!
# Countably many short plateaux cover every compact short pair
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
open MeasureTheory Filter Topology
open XuGap.ActualFiniteSU2OverlapU01 (SU2 Mat2 fundamental traceReal collar cutoffBump gaugeHaar
  linkMeasure plaquetteWeight)
open XuGap.ActualU1GaugeAdmissionU01 (fund_mul fund_inv fund_unitaryL fund_norm_one fundamental_chord_sq)
open XuGap.NativePTransitions947 (Mat)
open TopologicalSpace
open scoped CompactlySupported
variable {n : ℕ} [NeZero n] {β C : ℝ} {A : Config n}
open XuGap.ActualFiniteSU2OverlapU01 (Link)
variable {M : ℕ} {ρ : ℝ} {U : Config n}
variable {S : MagneticScales} {b : Micro S} {p : PatchChoice}
local instance (S : MagneticScales) : NeZero S.n := ⟨S.hn.ne'⟩
local instance (a : Micro S) : NeZero a.side := ⟨(micro_side a).ne'⟩
local instance (n : ℕ) : IsProbabilityMeasure (linkMeasure n) := by unfold linkMeasure; infer_instance
open XuGap.MagneticMixedDerivatives947 (MagCoord)
variable {f g : MagCoord → ℝ} {K : ℕ}
variable {h : C(UnitBox,ℝ)} {r : ℝ}
variable {Y : Boxes S} {l : ℕ → ℕ}
variable {I : Type*} {w : I → C(UnitBox,ℝ)} {a : ∀ i, 0 ≤ w i}
open scoped ContDiff

def shortCharts := {p : (Fin 4 → ℚ) × ℚ × ℚ //
  (0:ℝ) < p.2.1 ∧ (p.2.1:ℝ) < p.2.2 ∧ (p.2.2:ℝ) < 1/4}

instance : Countable shortCharts := by unfold shortCharts; infer_instance

def shortCenter (p : shortCharts) : MagCoord := fun i => (p.1.1 i:ℝ)
def shortWindow (p : shortCharts) := chartWindow (p.1.2.1:ℝ) (p.1.2.2:ℝ) (shortCenter p)

theorem short_smooth (p : shortCharts) : ContDiff ℝ ∞ (shortWindow p) := plateau_smooth _ _ _
theorem short_periodic (p : shortCharts) : isPeriodic (shortWindow p) := plateau_periodic _ _ _
theorem short_nonnegative (p : shortCharts) : 0 ≤ shortWindow p := window_nonneg _ _ _

def shortWeight (p : shortCharts) : C(UnitBox,ℝ) :=
  ⟨fun z => shortWindow p z.val,(short_smooth p).continuous.comp continuous_subtype_val⟩

theorem reads_short (p : shortCharts) : readsWindow (shortWindow p) (shortWeight p) := fun _ => rfl
theorem short_weight (p : shortCharts) : 0 ≤ shortWeight p := fun z => short_nonnegative p z.val

theorem short_window_box (p : shortCharts) (f g : MagCoord → ℝ) :
    commonBox (shortWindow p * f) (shortWindow p * g) := by
  obtain ⟨x,y,u⟩ := p.2
  have v : (p.val.2.2:ℝ) < 1/2 := by linarith only [u]
  refine ⟨shortCenter p,p.val.2.2,x.trans y,u,?_⟩
  intro w h
  have e : w ∈ tsupport (shortWindow p) :=
    h.elim (fun e => tsupport_mul_subset_left (g:=f) e)
      (fun e => tsupport_mul_subset_left (g:=g) e)
  obtain ⟨k,r⟩ := cell_support (x.trans y) v (window_support x y v e)
  exact ⟨k,r,fun l q => unique_lift v q r⟩

theorem short_covered (h : commonBox f g) :
    ∃ p : shortCharts, ∀ w ∈ tsupport f ∪ tsupport g, shortWindow p w = 1 := by
  obtain ⟨z,r,u,v,k⟩ := h
  obtain ⟨ρ,b,c⟩ := exists_rat_btwn v
  obtain ⟨R,d,e⟩ := exists_rat_btwn c
  choose x a t using fun i => exists_rat_btwn
    (show z i - ((ρ:ℝ)-r) < z i + ((ρ:ℝ)-r) by linarith only [b])
  refine ⟨⟨(x,ρ,R),u.trans b,d,e⟩,?_⟩
  intro w h
  obtain ⟨l,s,_⟩ := k w h
  apply window_full (u.trans b) d (by linarith only [e]) (k:=l)
  intro i
  change |w i - (x i:ℝ) - (l i:ℝ)| ≤ ρ
  obtain ⟨s₁,s₂⟩ := abs_le.mp (s i)
  rw [abs_le]
  constructor <;> linarith only [s₁,s₂,a i,t i]

theorem short_preserve (h : commonBox f g) :
    ∃ p : shortCharts, shortWindow p * f = f ∧ shortWindow p * g = g := by
  obtain ⟨p,e⟩ := short_covered h
  refine ⟨p,?_,?_⟩
  · funext w
    by_cases x : f w = 0
    · simp [x]
    rw [Pi.mul_apply,e w (.inl (subset_tsupport f x)),one_mul]
  funext w
  by_cases x : g w = 0
  · simp [x]
  rw [Pi.mul_apply,e w (.inr (subset_tsupport g x)),one_mul]

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.short_smooth
#print axioms XuGap.MagneticGrid.short_periodic
#print axioms XuGap.MagneticGrid.short_nonnegative
#print axioms XuGap.MagneticGrid.reads_short
#print axioms XuGap.MagneticGrid.short_weight
#print axioms XuGap.MagneticGrid.short_window_box
#print axioms XuGap.MagneticGrid.short_covered
#print axioms XuGap.MagneticGrid.short_preserve
