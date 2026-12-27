import XuGap.ShortTime
import XuGap.BandColumns
import XuGap.OddBand

/-!
# Xu C.2. Odd momentum boxes after undoing the time average

Only the external left projection is used in passing from the
spacelike anticommutator to the two-sided compression.
-/
noncomputable section
open MeasureTheory Real Filter Topology
open scoped InnerProductSpace SchwartzMap
namespace XuGap

def bandColumnCost (n m : ℕ) (K : ℝ) :=
  ∑ k : Fin n, 2 * (K * ((1+2*(k.val : ℝ))^m * (1+(k.val : ℝ))^2))

variable {H : Type*} [NormedAddCommGroup H] [InnerProductSpace ℂ H]

/-- The unit block estimates of C.1 with strong output resolution. -/
structure UnitColumns (H : Type*) [NormedAddCommGroup H] [InnerProductSpace ℂ H]
    (n m : ℕ) (K : ℝ) where
  nonneg : 0 ≤ K
  column : Spatial → Fin n → H →L[ℂ] H
  block : Spatial → Fin n → ℕ → H →L[ℂ] H
  bound : ∀ x (k : Fin n) (j : ℕ),
    ‖block x k j‖ ≤ K * (1+(j : ℝ)+(k.val : ℝ))^m / (1+|(j : ℝ)-(k.val : ℝ)|)^(m+2)
  exhaust : ∀ x k v, Tendsto (fun r => ∑ j ∈ Finset.range r, block x k j v)
    atTop (𝓝 (column x k v))
  cont : ∀ v, Continuous (fun x => (∑ k, column x k) v)

variable {n m m' : ℕ} {K K' R M N L C : ℝ}

def UnitColumns.read (a : UnitColumns H n m K) (x : Spatial) : H →L[ℂ] H :=
  ∑ k, a.column x k

theorem UnitColumns.norm (a : UnitColumns H n m K) (x : Spatial) :
    ‖a.read x‖ ≤ bandColumnCost n m K :=
  finite_input_band a.nonneg _ _ (a.bound x) (a.exhaust x)

def UnitColumns.odd (a : UnitColumns H n m K) (b : UnitColumns H n m' K')
    (anti : ∀ x y, R < ‖y-x‖ → ∀ v,
      ⟪a.read x v,a.read y v⟫_ℂ + ⟪b.read y v,b.read x v⟫_ℂ = 0) :
    OddBand H R (bandColumnCost n m K) (bandColumnCost n m' K') :=
  ⟨a.read,b.read,a.cont,b.cont,a.norm,b.norm,anti⟩

variable [CompleteSpace H] {b : Fin 3 → ℝ}

theorem OddBand.time_read (a : OddBand H R M N) {D : Spatial → H →L[ℂ] H}
    (hc : Continuous D) (hd : ∀ x, ‖D x‖ ≤ C)
    (P : H →L[ℂ] H) (u v : BandFlow H L) (f : ContDiffBump (0 : ℝ))
    (cov : ∀ x, P * a.A x = ∫ t, f.normed volume t • (u.U t * D x * v.U t))
    {g : Spatial → ℂ} (hg : Integrable g) (w : H) :
    timeAverage f (bandConjugation u v) (∫ x, g x • D x) w =
      P (∫ x, g x • a.A x w) := by
  have hi := spatial_smear_integrable hg hc hd
  have hw := spatial_smear_integrable hg (a.contA w) (M := M * ‖w‖) (fun x =>
    ((a.A x).le_opNorm w).trans (mul_le_mul_of_nonneg_right (a.boundA x) (norm_nonneg _)))
  let T := timeAverage f (bandConjugation u v)
  have he (x : Spatial) : T (D x) = P * a.A x := by
    rw [cov, timeAverage_apply f (bandConjugation_cont u v)]
    rfl
  change T (∫ x, g x • D x) w = _
  rw [← T.integral_comp_comm hi,ContinuousLinearMap.integral_apply (T.integrable_comp hi),
    ← P.integral_comp_comm hw]
  apply integral_congr_ae
  filter_upwards with x
  rw [map_smul, he, ContinuousLinearMap.smul_apply, ContinuousLinearMap.mul_apply, map_smul]

theorem OddBand.remove (a : OddBand H R M N) {D : Spatial → H →L[ℂ] H}
    (hc : Continuous D) (hd : ∀ x, ‖D x‖ ≤ C)
    (P : H →L[ℂ] H) (hp : ‖P‖ ≤ 1) (u v : BandFlow H L)
    (f : ContDiffBump (0 : ℝ)) (hs : 4*L*f.rOut ≤ 1)
    (cov : ∀ x, P * a.A x = ∫ t, f.normed volume t • (u.U t * D x * v.U t))
    (g : 𝓢(Spatial, ℂ)) (hb : ∀ i, 0 < b i) (p : Spatial) :
    ‖∫ x, boxKernel g b p x • D x‖ ≤ 2 * oddConstant R M N g * √(b 0 * b 1 * b 2) := by
  refine (undo_time_smear f u v hs _).trans ?_
  rw [mul_assoc (2 : ℝ) (oddConstant R M N g)]
  refine mul_le_mul_of_nonneg_left ?_ (by norm_num)
  refine (timeAverage f (bandConjugation u v) (∫ x, boxKernel g b p x • D x)).opNorm_le_bound
    (M := oddConstant R M N g * √(b 0 * b 1 * b 2))
    (mul_nonneg (Real.sqrt_nonneg _) (Real.sqrt_nonneg _)) ?_
  intro w
  rw [a.time_read hc hd P u v f cov (boxKernel_integrable g hb p).1]
  exact (P.le_opNorm _).trans ((mul_le_of_le_one_left (norm_nonneg _) hp).trans
    (a.box g hb p w))

theorem odd_momentum_box (a : UnitColumns H n m K) (astar : UnitColumns H n m' K')
    (anti : ∀ x y, R < ‖y-x‖ → ∀ w,
      ⟪a.read x w,a.read y w⟫_ℂ + ⟪astar.read y w,astar.read x w⟫_ℂ = 0)
    {D : Spatial → H →L[ℂ] H} (hc : Continuous D) (hd : ∀ x, ‖D x‖ ≤ C)
    (P : H →L[ℂ] H) (hp : ‖P‖ ≤ 1) (u v : BandFlow H L)
    (f : ContDiffBump (0 : ℝ)) (hs : 4*L*f.rOut ≤ 1)
    (cov : ∀ x, P * a.read x = ∫ t, f.normed volume t • (u.U t * D x * v.U t))
    (hb : ∀ i, 0 < b i) (p : Spatial) :
    (∀ k : Spatial, (∀ i, |k i - p i| ≤ b i) →
      (∫ x, boxKernel spatialKernel b p x * spatialPhase k x) = 1) ∧
    (∀ k : Spatial, (∃ i, 3 * b i ≤ |k i - p i|) →
      (∫ x, boxKernel spatialKernel b p x * spatialPhase k x) = 0) ∧
    ‖∫ x, boxKernel spatialKernel b p x • D x‖ ≤
      2 * oddConstant R (bandColumnCost n m K) (bandColumnCost n m' K') spatialKernel *
      √(b 0 * b 1 * b 2) := by
  refine ⟨?_,?_,(a.odd astar anti).remove hc hd P hp u v f hs cov spatialKernel hb p⟩
  · intro k hk
    rw [boxKernel_phase hb,boxFrequency_plateau hb hk]
  · rintro k ⟨i,hi⟩
    rw [boxKernel_phase hb,boxFrequency_outside hb hi]

#print axioms XuGap.UnitColumns.norm
#print axioms XuGap.OddBand.time_read
#print axioms XuGap.OddBand.remove
#print axioms XuGap.odd_momentum_box

end XuGap
