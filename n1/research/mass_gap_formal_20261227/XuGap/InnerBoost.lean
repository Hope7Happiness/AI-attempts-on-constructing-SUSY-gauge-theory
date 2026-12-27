import XuGap.AngularBoost

/-!
# Deriving the half-unit weight of both inner variations

Use the boost law for the field and the intertwining of each
charge on the external bands. The compressed push need not
preserve products.
-/
noncomputable section
open MeasureTheory Real Filter Topology
open scoped SchwartzMap FourierTransform ContDiff ENat InnerProductSpace
namespace XuGap


variable {Y : Type*} [NormedAddCommGroup Y] [NormedSpace ℂ Y]
  {E j K : ℝ} {A : Momentum → Spatial → Y}

def FiniteWaves.map (w : FiniteWaves Momentum Y) (L : Y →L[ℂ] Y) : FiniteWaves Momentum Y :=
  ⟨w.size,w.freq,fun n i => L (w.coeff n i)⟩

theorem FiniteWaves.eval_map (w : FiniteWaves Momentum Y) (L : Y →L[ℂ] Y) (n : ℕ)
    (φ : Momentum → ℂ) : (w.map L).eval n φ = L (w.eval n φ) := by
  simp only [FiniteWaves.map,FiniteWaves.eval,map_sum,map_smul]

def BoostOrbit.map (w : BoostOrbit E A) (L : Y →L[ℂ] Y) :
    BoostOrbit E (fun x y => L (A x y)) where
  axes := w.axes
  time := w.time
  waves := w.waves.map L
  bound := ‖L‖*w.bound
  bounded n x y := by
    rw [FiniteWaves.eval_map]
    exact (L.le_opNorm _).trans (mul_le_mul_of_nonneg_left (w.bounded n x y) (norm_nonneg _))
  limit x y := by
    simp_rw [FiniteWaves.eval_map]
    exact L.continuous.continuousAt.tendsto.comp (w.limit x y)

variable {H : Type*} [NormedAddCommGroup H] [InnerProductSpace ℂ H]
  {B : Momentum → H →L[ℂ] H} {Q V : H →L[ℂ] H}

structure BoostPush (E j : ℝ) (B : Momentum → H →L[ℂ] H) where
  high : Spatial → H →L[ℂ] H
  push : Momentum → (H →L[ℂ] H) →L[ℂ] (H →L[ℂ] H)
  contract : ∀ x, ‖push x‖ ≤ 1
  mixed : Momentum → Spatial → H →L[ℂ] H
  base : ∀ x, mixed x 0 = B x
  orbit : BoostOrbit E mixed
  cov : ∀ x y, mixed x y = (↑(E^j) : ℂ) • push x (high y)

structure ChargePush (w : BoostPush E j B) (Q V : H →L[ℂ] H) : Prop where
  left : ∀ x y, Q * w.push x (w.high y) = (√E : ℂ) • w.push x (V * w.high y)
  right : ∀ x y, w.push x (w.high y) * Q = (√E : ℂ) • w.push x (w.high y * V)

variable {w : BoostPush E j B}

theorem ChargePush.inner (h : ChargePush w Q V) (he : 0 < E) (x : Momentum) (y : Spatial) :
    bandAct Q false (w.mixed x y) =
      (↑(E^(j+1/2)) : ℂ) • w.push x (bandAct V false (w.high y)) := by
  rw [w.cov,map_smul,Real.rpow_add he,← Real.sqrt_eq_rpow,Complex.ofReal_mul]
  change (↑(E^j) : ℂ) • (descentPhase • (Q * w.push x (w.high y) -
    w.push x (w.high y) * Q)) = _ • w.push x (descentPhase • (V * w.high y - w.high y * V))
  rw [h.left,h.right,← smul_sub,map_smul,map_sub,smul_comm descentPhase,smul_smul]

def ChargePush.odd (h : ChargePush w Q V) (he : 0 < E) (a : OddFrame H K)
    (ha : ∀ y, a.D y = bandAct V false (w.high y)) :
    OddBoost E (j+1/2) K (fun x => bandAct Q false (B x)) where
  frame := a
  push := w.push
  contract := w.contract
  mixed x y := bandAct Q false (w.mixed x y)
  base x := by rw [w.base]
  orbit := w.orbit.map (bandAct Q false)
  cov x y := by rw [boost_weight he,ha,h.inner he]

theorem Superalgebra.even_direction {D : Submodule ℂ H} (S : Superalgebra D)
    {P : ℝ → H →L[ℂ] H} (r : EnergyCut (S.P 0) P) (he : 0 < E) (i : Fin 2)
    {v : Momentum} {L : H →L[ℂ] H} (hl : ∀ x, L x = (bispinor S.P i i (r.core he.le x) : H))
    (hd : ∀ x, HasLineDerivAt ℝ B (translationAction L (B x)) x v)
    {U W : H →L[ℂ] H} (u : ChargePush w (S.cutQ r he.le i) U)
    (t : ChargePush w (S.cutBar r he.le i) W) (a b : OddFrame H K)
    (ha : ∀ y, a.D y = bandAct U false (w.high y))
    (hb : ∀ y, b.D y = bandAct W false (w.high y)) :
    Nonempty (EvenDirection E j K v B) := by
  refine ⟨⟨_,_,L,?_,(S.op_norm r he.le i).1,(S.op_norm r he.le i).2,
    hd,u.odd he a ha,t.odd he b hb⟩⟩
  apply ContinuousLinearMap.ext
  intro x
  rw [S.cut_mixed,ContinuousLinearMap.smul_apply,hl]

#print axioms XuGap.FiniteWaves.eval_map
#print axioms XuGap.ChargePush.inner
#print axioms XuGap.Superalgebra.even_direction

end XuGap
