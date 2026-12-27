import XuGap.TimeRegularization
import XuGap.SmoothApproximation

/-!
# Removing either time average on the common smooth domain

The factor kept fixed supplies all Schwartz seminorms. Only the first
absolute moment of the other test enters the error.
-/
noncomputable section
open MeasureTheory Real Filter Topology
open scoped SchwartzMap FourierTransform ContDiff ENat InnerProductSpace
namespace XuGap
variable {D H : Type*} [AddCommGroup D] [Module ℂ D]
  [NormedAddCommGroup H] [InnerProductSpace ℂ H] {E : EnergyPieces D H}
variable {m : ℕ} {C : ℝ} {T S : TimeField E m C}

variable [CompleteSpace H]

theorem TimeField.smear_bound (T : TimeField E m C) (f : TimeTest) :
    SmoothBound E (T.smear f) := by
  intro r
  exact ⟨r+m+2,_,mul_nonneg (unitCost_nonneg r m T.nonneg)
    (apply_nonneg (blockTest volume (1:ℝ) (r+m+2)) f),T.energy r f⟩

omit [CompleteSpace H] in
theorem TimeField.resolve_sub (T S : TimeField E m C) (f g : TimeTest) (u : D) (j : ℕ) :
    Tendsto (fun n => ∑ k ∈ Finset.range n,
      (timeBlock S g j k - timeBlock T f j k) (E.piece k u))
      atTop (𝓝 (E.piece j (S.smear g u - T.smear f u))) := by
  simp only [timeBlock,ContinuousLinearMap.sub_apply,Finset.sum_sub_distrib,map_sub]
  exact (S.resolve g u j).sub (T.resolve f u j)

theorem TimeField.approx_of_blocks (T : TimeField E m C) (U : ℕ → TimeField E m C)
    (f : TimeTest) (g : ℕ → TimeTest) (d : ℕ → ℝ) (hd : ∀ a, 0 ≤ d a)
    (ht : Tendsto d atTop (𝓝 0))
    (hb : ∀ a j k N,
      ‖timeBlock (U a) (g a) j k - timeBlock T f j k‖ ≤
        momentConstant N C * (1+(j:ℝ)+k)^(m+1) / (1+|(j:ℝ)-k|)^N *
        (blockTest volume (1:ℝ) N f * d a)) :
    SmoothApprox E (fun a => (U a).smear (g a)) (T.smear f) := by
  refine ⟨T.smear_bound f,fun r => ?_⟩
  let q := r+(m+1)+2
  let B := blockTest volume (1:ℝ) q f
  have hn : 0 ≤ B := apply_nonneg _ _
  have hm := momentConstant_nonneg q T.nonneg
  let M := 2*(2^(r+(m+1))*momentConstant q C*B)
  have hc : 0 ≤ M := by unfold M; positivity
  refine ⟨q,fun a => M*d a,fun a => mul_nonneg hc (hd a),?_,?_⟩
  · simpa only [mul_zero] using ht.const_mul M
  intro a u
  refine (unit_energy_sum (E := E) (r := r) (m := m+1) hm (mul_nonneg hn (hd a))
    (fun j k => timeBlock (U a) (g a) j k - timeBlock T f j k) u _
    (fun j k => hb a j k q) (T.resolve_sub (U a) f (g a) u)).trans_eq ?_
  unfold M q
  ring

theorem TimeAverageOf.inner_limit {f : TimeTest} (a : TimeAverageOf S T f)
    (g : ℕ → TimeTest) (hm : ∀ j, (∫ t, g j t) = 1)
    (ht : Tendsto (fun j => timeMoment (g j)) atTop (𝓝 0)) :
    SmoothApprox E (fun j => S.smear (g j)) (T.smear f) :=
  T.approx_of_blocks (fun _ => S) f g _ (fun j => timeMoment_nonneg (g j)) ht
    (fun i j k N => a.inner_bound _ (hm i) j k N)

theorem time_outer_limit (T : TimeField E m C) (U : ℕ → TimeField E m C)
    (f : ℕ → TimeTest) (a : ∀ j, TimeAverageOf (U j) T (f j))
    (ht : Tendsto (fun j => timeMoment (f j)) atTop (𝓝 0)) (g : TimeTest) :
    SmoothApprox E (fun j => (U j).smear g) (T.smear g) :=
  T.approx_of_blocks U g (fun _ => g) _ (fun j => timeMoment_nonneg (f j)) ht
    (fun i j k N => (a i).outer_bound g j k N)

#print axioms XuGap.TimeField.smear_bound
#print axioms XuGap.TimeField.resolve_sub
#print axioms XuGap.TimeField.approx_of_blocks
#print axioms XuGap.TimeAverageOf.inner_limit
#print axioms XuGap.time_outer_limit

end XuGap
