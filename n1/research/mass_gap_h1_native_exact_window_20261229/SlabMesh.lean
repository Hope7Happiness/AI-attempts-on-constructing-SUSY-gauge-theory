import D4Bridge.RapidRows
import XuGap.ActualCoordinateProjection

/-!
Both signs use the full future spectrum on the actual two-unit
windows. Only the mesh tags are clamped. The projection still uses
its half-open interval and the first window still includes zero.
-/
noncomputable section
open MeasureTheory Filter Topology Set Metric
open scoped SchwartzMap InnerProductSpace FourierTransform
namespace XuGap.NativeSchwartz

set_option maxHeartbeats 600000

open ActualUltraPreHilbert
variable {H : Type*} [NormedAddCommGroup H] [InnerProductSpace ℂ H]

/-- Norm approximation at every displacement by finite contractions
whose frequencies meet the indicated restriction. -/
def WindowSeries (K : Momentum → Prop) (L : Momentum → H →L[ℂ] H) : Prop :=
  ∃ U : ℕ → Momentum → H →L[ℂ] H,
    (∀ x, Tendsto (fun n => U n x) atTop (𝓝 (L x))) ∧
    (∀ n x, ‖U n x‖ ≤ 1) ∧
    ∀ n, ∃ (m : ℕ) (p : Fin m → Momentum) (P : Fin m → H →L[ℂ] H),
      (∀ i, K (p i)) ∧ ∀ x, U n x = ∑ i, offsetPhase (p i) x • P i

private def liftTag (a : ℝ) (p : FourMomentum) : FourMomentum := (max a p.1, p.2)

private theorem lift_distance (p t : FourMomentum) {a : ℝ} (ha : a ≤ p.1) :
    dist p (liftTag a t) ≤ dist p t := by
  change max (dist p.1 (max a t.1)) (dist p.2 t.2) ≤ max (dist p.1 t.1) (dist p.2 t.2)
  apply max_le_max _ le_rfl
  rcases le_total a t.1 with h|h
  · rw [max_eq_right h]
  rw [max_eq_left h,Real.dist_eq,Real.dist_eq,abs_of_nonneg (sub_nonneg.mpr ha),
    abs_of_nonneg (sub_nonneg.mpr (h.trans ha))]
  exact sub_le_sub_left h _

variable (S : JointSpectrum H)

/-- Slab approximation in operator norm. On the lower endpoint the
projection difference vanishes, even if there is an atom there. -/
private theorem high_cost (a b : ℝ) (hab : a ≤ b) (q : SimpleFunc FourMomentum FourMomentum)
    (δ : ℝ) (hδ : 0 ≤ δ)
    (hq : ∀ p : FourMomentum, ‖p.2‖ ≤ p.1 → a < p.1 → p.1 ≤ b → dist p (q p) ≤ δ)
    (x : Momentum) :
    ‖S.slab a b * S.stepWave q b x -
      S.slab a b * (S.U (splitPosition x) * S.cut b)‖ ≤ 4*‖x‖*δ := by
  have hs := (energySymbol_bounded b).diff (energySymbol_bounded a)
  have ht := (translationWave_bounded (splitPosition x)).product (energySymbol_bounded b)
  unfold JointSpectrum.slab JointSpectrum.stepWave JointSpectrum.U JointSpectrum.cut
  rw [← S.sub (energySymbol_bounded b) (energySymbol_bounded a),
      ← S.mul (translationWave_bounded _) (energySymbol_bounded _),
      ← S.mul hs (step_bounded q b x), ← S.mul hs ht,
      ← S.sub (hs.product (step_bounded q b x)) (hs.product ht)]
  apply S.future_cost ((hs.product (step_bounded q b x)).diff (hs.product ht)) (by positivity)
  intro p hp
  by_cases ha : p.1 ≤ a
  · simp only [stepSymbol,energySymbol,if_pos ha,if_pos (ha.trans hab),sub_self,
      zero_mul,norm_zero]
    positivity
  by_cases hb : p.1 ≤ b
  · simp only [stepSymbol,energySymbol,if_pos hb,if_neg ha,sub_zero,mul_one,one_mul]
    rw [norm_sub_rev]
    exact (wave_error _ _ _).trans
      (mul_le_mul_of_nonneg_left (hq p hp (lt_of_not_ge ha) hb) (by positivity))
  · simp only [stepSymbol,energySymbol,if_neg ha,if_neg hb,sub_self,zero_mul,norm_zero]
    positivity

/-- Closed frequency constraints on the scale-free tags of one window.
Using the closed lower face for the tags loses no support implication. -/
def WindowCone (j : ℕ) (u : Momentum) : Prop :=
  (j:ℝ) ≤ actualTimeProjection u ∧ actualTimeProjection u ≤ (j:ℝ) + 2 ∧
    ‖actualSpaceProjection u‖ ≤ actualTimeProjection u

private theorem scaled_cone {E : ℝ} (hE : 0 < E) (j : ℕ) (p : FourMomentum)
    (hl : E * j ≤ p.1) (hu : p.1 ≤ E * ((j+2:ℕ):ℝ)) (hc : ‖p.2‖ ≤ p.1) :
    WindowCone j (E⁻¹ • jointVector p) := by
  have ht : actualTimeProjection (jointVector p) = p.1 := (future_position p).1
  have hs : ‖actualSpaceProjection (jointVector p)‖ = ‖p.2‖ := (future_position p).2
  unfold WindowCone
  rw [map_smul,map_smul,smul_eq_mul,norm_smul,ht,hs,Real.norm_of_nonneg (by positivity)]
  refine ⟨(le_inv_mul_iff₀ hE).mpr hl,?_,mul_le_mul_of_nonneg_left hc (by positivity)⟩
  exact (inv_mul_le_iff₀ hE).mpr (by simpa using hu)

private theorem zero_cut_neg : S.cut (-1) = 0 := by
  apply norm_le_zero_iff.mp
  apply S.future_cost (energySymbol_bounded _) le_rfl
  intro p hp
  have h : ¬ p.1 ≤ -1 := by linarith [norm_nonneg p.2]
  simp [energySymbol,h]

theorem outgoing_series (E : ℝ) (hE : 0 < E) (j : ℕ) :
    WindowSeries (WindowCone j)
      (fun x => screen S E j * wave S (E*((j+2:ℕ):ℝ)) E⁻¹ x) := by
  classical
  let a := E * (j:ℝ)
  let b := E * ((j+2:ℕ):ℝ)
  let c := if j = 0 then (-1:ℝ) else a
  have hab : a ≤ b :=
    mul_le_mul_of_nonneg_left (Nat.cast_le.mpr (Nat.le_add_right _ _)) hE.le
  have hca : c ≤ a := by
    unfold c
    split
    · exact le_trans (by norm_num : (-1:ℝ) ≤ 0) (by unfold a; positivity)
    · exact le_rfl
  let K : Set FourMomentum := {p | ‖p.2‖ ≤ p.1 ∧ p.1 ≤ b}
  have hK : IsCompact K := by
    have hc : IsClosed K := (isClosed_le continuous_snd.norm continuous_fst).inter
      (isClosed_le continuous_fst continuous_const)
    exact (isCompact_closedBall (0:FourMomentum) b).of_isClosed_subset hc
      fun _ h => mesh_ball h.1 h.2
  have h0 : (0:FourMomentum) ∈ K :=
    ⟨(norm_zero : ‖(0:Spatial)‖ = 0).le,show (0:ℝ) ≤ b by unfold b; positivity⟩
  choose q hq ha using fun n : ℕ => finite_mesh hK h0
    (by positivity : 0 < 1/((n:ℝ)+1))
  let g := fun n => (q n).map (liftTag a)
  have ht (n) (p : FourMomentum) : a ≤ (g n p).1 ∧ (g n p).1 ≤ b ∧
      ‖(g n p).2‖ ≤ (g n p).1 :=
    ⟨le_max_left _ _,max_le hab (hq n p).2,(hq n p).1.trans (le_max_right _ _)⟩
  have hs : screen S E j = S.slab c b := by
    unfold screen JointSpectrum.slab c
    split
    · rw [zero_cut_neg]
    · rfl
  rw [hs]
  refine ⟨fun n x => S.slab c b * S.stepWave (g n) b (E⁻¹ • x),?_,?_,?_⟩
  · intro x
    rw [tendsto_iff_norm_sub_tendsto_zero]
    refine squeeze_zero (fun n => norm_nonneg _) (fun n =>
      high_cost S c b (hca.trans hab) (g n) _ (by positivity : 0 ≤ 1/((n:ℝ)+1))
        ?_ (E⁻¹ • x)) ?_
    · intro p hp hpc hpb
      have hpa : a ≤ p.1 := by
        by_cases h : j = 0
        · simpa [a,h] using (norm_nonneg _).trans hp
        · simpa [c,h] using hpc.le
      exact (lift_distance p (q n p) hpa).trans (ha n p ⟨hp,hpb⟩).le
    · simpa using tendsto_one_div_add_atTop_nhds_zero_nat.const_mul (4*‖E⁻¹ • x‖)
  · intro n x
    exact (norm_mul_le _ _).trans
      (mul_le_one₀ (S.slab_norm _ _) (norm_nonneg _) (S.step_contract _ _ _))
  · intro n
    let t := (Fintype.equivFin (g n).range).symm
    refine ⟨_,fun i => E⁻¹ • jointVector (t i),
      fun i => S.slab c b * S.read (cellSymbol (g n) b (t i)),?_,?_⟩
    · intro i
      obtain ⟨p,hp⟩ := SimpleFunc.mem_range.mp (t i).property
      simp only
      rw [← hp]
      exact scaled_cone hE j _ (ht n p).1 (ht n p).2.1 (ht n p).2.2
    · intro x
      simp only
      rw [S.step_expand,Finset.mul_sum]
      simp_rw [mul_smul_comm,← scaled_phase]
      exact (Equiv.sum_comp t (fun i : (g n).range =>
        offsetPhase (E⁻¹ • jointVector i) x •
          (S.slab c b * S.read (cellSymbol (g n) b i)))).symm

private theorem wave_comm_screen (b r E : ℝ) (j : ℕ) (x : Momentum) :
    wave S b r x * screen S E j = screen S E j * wave S b r x := by
  have aux (l : ℝ) : wave S b r x * S.cut l = S.cut l * wave S b r x := by
    apply Commute.mul_left (S.U_cut _ _)
    change S.cut b * S.cut l = S.cut l * S.cut b
    rw [JointSpectrum.cut,JointSpectrum.cut,← S.mul (energySymbol_bounded _)
      (energySymbol_bounded _),← S.mul (energySymbol_bounded _) (energySymbol_bounded _)]
    congr 1
    funext p
    exact mul_comm _ _
  rw [screen,mul_sub,sub_mul,aux]
  split
  · rw [zero_mul,mul_zero]
  · rw [aux]

/-- The incoming wave uses the negative frequency and the right screen.
This includes the zero-energy contribution when k is zero. -/
theorem incoming_series (E : ℝ) (hE : 0 < E) (k : ℕ) :
    WindowSeries (fun u => WindowCone k (-u))
      (fun x => wave S (E*((k+2:ℕ):ℝ)) (-E⁻¹) x * screen S E k) := by
  obtain ⟨U,lim,hU,hp⟩ := outgoing_series S E hE k
  refine ⟨fun n x => U n (-x),?_,fun n x => hU n (-x),?_⟩
  · intro x
    simp only
    rw [wave_comm_screen]
    simpa only [wave,neg_smul,smul_neg] using lim (-x)
  · intro n
    obtain ⟨m,p,P,hq,he⟩ := hp n
    refine ⟨m,fun i => -p i,P,fun i => by simpa using hq i,?_⟩
    intro x
    simpa only [offsetPhase,inner_neg_left,inner_neg_right] using he (-x)

#print axioms XuGap.NativeSchwartz.WindowSeries
#print axioms XuGap.NativeSchwartz.WindowCone
#print axioms XuGap.NativeSchwartz.outgoing_series
#print axioms XuGap.NativeSchwartz.incoming_series
end XuGap.NativeSchwartz
