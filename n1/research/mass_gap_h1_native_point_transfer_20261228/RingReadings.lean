import D4Bridge.VacuumCharge
import D4Bridge.ScalarProduct
import D4Bridge.PhysicalIdentity
import D4Bridge.MatchedPoints

/-! The scalar coefficient of a local ring reading is measured in the same sector. A vacuum detector need only agree on the terms in the reading. -/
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
variable {I : Type} {P₀ : Separated I V} {A₀ : SiteData I V} {c : FinitePart} {ξ : ℂ}

def ringReading (F : PointMultiplet Z.fields.susy V τ) (P₀ : Separated I V)
    (A₀ : SiteData I V) (c : FinitePart) (s l : V) (ξ : ℂ) : Prop :=
  ∃ y, ∀ i, c.value (siteAverage A₀ s i) - ξ * P₀.eval i l =
      P₀.eval i (F.rightHook.q (spinUnit 1) y)

def vacuumMatch (C : MultipletChart Z F) (A₀ : SiteData I V) (s : V) (i : I) : Prop :=
  ∃ x : Spatial, x ≠ 0 ∧ ∃ j : ℝ → ℕ,
    Tendsto (fun t => siteAverage A₀ s i t -
      movingObservation C x false false s s Z.fields.vacuum Z.fields.vacuum t (j t))
      atTop (𝓝 0)

theorem moving_vacuum (a : ScalarSource C s l) {x : Spatial} (hx : x ≠ 0) (t : ℝ) (j : ℕ) :
    movingObservation C x false false s s Z.fields.vacuum Z.fields.vacuum t j =
      (C.mean s)^2 :=
  scalar_observation a (two_sites (Real.exp_pos _) hx) j

theorem compared_mean (a : ScalarSource C s l) {i : I} (h : vacuumMatch C A₀ s i) :
    Tendsto (siteAverage A₀ s i) atTop (𝓝 ((C.mean s)^2)) := by
  obtain ⟨x,hx,j,hj⟩ := h
  simp only [moving_vacuum a hx] at hj
  have h := hj.add_const ((C.mean s)^2)
  rw [zero_add] at h
  exact h.congr' (Eventually.of_forall fun t => sub_add_cancel _ _)

theorem ring_coefficient (a : ScalarSource C s l) (h : ringReading F P₀ A₀ c s l ξ)
    {i : I} (unit : P₀.eval i l = 1)
    (ward : ∀ y, P₀.eval i (F.rightHook.q (spinUnit 1) y) = 0)
    (hm : vacuumMatch C A₀ s i) : ξ = (C.mean s)^2 := by
  obtain ⟨y,hy⟩ := h
  have z := hy i
  rw [unit,mul_one,ward,c.limit (compared_mean a hm)] at z
  exact (sub_eq_zero.mp z).symm

theorem ring_site (a : ScalarSource C s l) (h : ringReading F P₀ A₀ c s l ξ)
    {i : I} (vac : P₀.eval i = C.mean) (hm : vacuumMatch C A₀ s i) :
    ξ = (C.mean s)^2 ∧ siteRelation F P₀ A₀ c s l (C.mean s) := by
  have z := ring_coefficient a h (i := i) (by rw [vac,a.one_mean])
    (by intro y; rw [vac,vacuum_charge]) hm
  exact ⟨z,by rw [z] at h; exact h⟩

#print axioms XuGap.NativeSchwartz.ringReading
#print axioms XuGap.NativeSchwartz.vacuumMatch
#print axioms XuGap.NativeSchwartz.moving_vacuum
#print axioms XuGap.NativeSchwartz.compared_mean
#print axioms XuGap.NativeSchwartz.ring_coefficient
#print axioms XuGap.NativeSchwartz.ring_site
end XuGap.NativeSchwartz
