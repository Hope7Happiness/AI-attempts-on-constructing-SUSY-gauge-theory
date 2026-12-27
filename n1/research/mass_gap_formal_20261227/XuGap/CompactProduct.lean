import XuGap.EqualTime
import Mathlib.Analysis.Calculus.BumpFunction.Normed

/-!
# A compactly regularized separated product at every scale

Use the original one-field time smears. The hypothesis on each
regularized field is single-field covariance under smearing together
with the usual separated-field inputs at reduced spacelike margin.
-/
noncomputable section
open MeasureTheory Real Filter Topology
open scoped SchwartzMap FourierTransform ContDiff ENat InnerProductSpace
namespace XuGap

def timeBump (b : ContDiffBump (0:ℝ)) : TimeTest :=
  compactTime (f := fun t => (b.normed volume t : ℂ))
    (Complex.ofRealCLM.contDiff.comp (b.contDiff_normed (n := ⊤)))
    (b.hasCompactSupport_normed.comp_left (g := Complex.ofReal) (by simp))

theorem timeBump_mass (b : ContDiffBump (0:ℝ)) (j : ℕ) :
    (∫ t, timeDilate (timeBump b) (2^j) t) = 1 := by
  rw [timeDilate_mass _ (by positivity)]
  change (∫ t, (b.normed volume t : ℂ)) = 1
  rw [integral_complex_ofReal,b.integral_normed,Complex.ofReal_one]

theorem timeBump_support (b : ContDiffBump (0:ℝ)) (j : ℕ) :
    Function.support ⇑(timeDilate (timeBump b) (2^j)) ⊆
      Metric.closedBall (0:ℝ) (b.rOut / 2^j) := by
  intro t h
  have hn : b.normed volume (2^j*t) ≠ 0 := by
    intro hz
    apply h
    rw [timeDilate_apply _ (by positivity)]
    change (2:ℝ)^j • (b.normed volume (2^j*t) : ℂ) = 0
    simp [hz]
  have hs : (2:ℝ)^j*t ∈ Function.support (b.normed volume) := hn
  rw [b.support_normed_eq,Metric.mem_ball,dist_zero_right,norm_mul,
    Real.norm_of_nonneg (by positivity : 0 ≤ (2:ℝ)^j)] at hs
  rw [Metric.mem_closedBall,dist_zero_right,le_div_iff₀ (by positivity),mul_comm]
  exact hs.le

theorem timeBump_compact (b : ContDiffBump (0:ℝ)) (j : ℕ) :
    HasCompactSupport ⇑(timeDilate (timeBump b) (2^j)) :=
  HasCompactSupport.of_support_subset_isCompact (isCompact_closedBall _ _)
    (timeBump_support b j)

variable {D H P : Type*} [AddCommGroup D] [Module ℂ D]
  [NormedAddCommGroup H] [InnerProductSpace ℂ H]
  {E : P → EnergyPieces D H} {A B F : P → ℝ → Module.End ℂ D}

variable {ι : Type*} {m : ℕ} {C : ℝ} {b : ContDiffBump (0 : ℝ)}
    (S : ∀ w, SeparatedFields ι (E w) m C b) (hc : 0 ≤ C)

include hc in
theorem SeparatedFields.compact_polynomial [CompleteSpace H]
    (l : List ι) (hl : l.Nodup) (c : ι → ContDiffBump (0 : ℝ))
    (R : ∀ w, ℕ → SeparatedFields ι (E w) m C b)
    (h : ∀ w j i, TimeAverageOf ((R w j).field i) ((S w).field i)
      (timeDilate (timeBump (c i)) (2^j))) :
    ∃ (r : ℕ) (M : ℝ), 0 ≤ M ∧ ∀ w (L : ℝ), 0 ≤ L →
      ∀ a : EnergyInput (E w) (⌊L⌋₊+1), ∃ U : H →L[ℂ] H, ∃ V : ℕ → H →L[ℂ] H,
      (S w).AtTimeZero l a U ∧ (∀ j v, V j v = (E w).read (⌊L⌋₊+1)
        ((S w).smoothWord (fun i => timeDilate (timeBump (c i)) (2^j)) l (a.includeBand v))) ∧
      Tendsto V atTop (𝓝 U) ∧ ∀ P : H →L[ℂ] H, ‖P‖ ≤ 1 → ‖P * U‖ ≤ M*(1+L)^r := by
  obtain ⟨r,M,hm,hp⟩ := SeparatedFields.polynomial S hc l hl
  refine ⟨r,M,hm,?_⟩
  intro w L hL a
  obtain ⟨U,hu,hb⟩ := hp w L hL a
  obtain ⟨V,hv,ht⟩ := (S w).compact_limit hc (R w)
    (fun j i => timeDilate (timeBump (c i)) (2^j)) (h w)
    (fun i => dyadic_moment _) l hl a U hu
  exact ⟨U,V,hu,hv,ht,hb⟩

#print axioms XuGap.timeBump_mass
#print axioms XuGap.timeBump_support
#print axioms XuGap.timeBump_compact
#print axioms XuGap.SeparatedFields.compact_polynomial

end XuGap
