import Mathlib.Data.Fintype.Powerset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Analysis.Normed.Group.Basic
import Mathlib.Tactic

/-! The final monomial alternatives and weight budget in original
Energy Proposition 1 (10),(12). Each physical cluster has its own
q/θ/ρ, but the coarse suppression lam is common to all groups. The
actual nilpotent merge supplies the alternatives; this lemma pays
the exact count and inverse weight, not the analytic density bound. -/
noncomputable section
open scoped BigOperators
namespace XuGap
set_option maxHeartbeats 1000000

/-- S=univ names ζ, S=∅ names all η, partial S names σ_S
and the η for its complement. lam is charged once per marker. -/
def mixedMarkerWeight944 {k:ℕ} (lam ρ M Q θ η:ℝ) (S:Finset (Fin k)) : ℝ :=
  if S=Finset.univ then lam*ρ^k*M^(θ-η)
  else if S=∅ then lam^k*ρ^k*(Q^θ)^k
  else lam^(1+(k-S.card))*ρ^k*(Q^θ)^(k-S.card)

theorem mixedMarkerWeightLower944 {k:ℕ} (hk:0<k)
    {lam ρ M Q θ η:ℝ} (hl:0<lam) (hl1:lam≤1) (hr:0<ρ)
    (hM:1≤M) (hMQ:M≤Q) (hθ:0≤θ) (hη:0≤η)
    (S:Finset (Fin k)) :
    (lam*ρ)^k*M^(θ-η) ≤ mixedMarkerWeight944 lam ρ M Q θ η S := by
  have hQ:1≤Q:=hM.trans hMQ
  have hph:0<M^(θ-η):=Real.rpow_pos_of_pos (zero_lt_one.trans_le hM) _
  have hqp:1≤Q^θ:=Real.one_le_rpow hQ hθ
  have hMQp:M^(θ-η)≤Q^θ :=
    (Real.rpow_le_rpow_of_exponent_le hM (by linarith)).trans
      (Real.rpow_le_rpow (zero_lt_one.trans_le hM).le hMQ hθ)
  rw [mul_pow]
  unfold mixedMarkerWeight944
  split
  · exact mul_le_mul_of_nonneg_right
      (mul_le_mul_of_nonneg_right (by
        calc
          lam^k≤lam^1:=pow_le_pow_of_le_one hl.le hl1 (by omega)
          _=lam:=pow_one _) (by positivity)) hph.le
  · rename_i hn
    have hcard:S.card<k:=by
      simpa only [Fintype.card_fin] using ((Finset.card_lt_iff_ne_univ S).mpr hn)
    split
    · exact mul_le_mul_of_nonneg_left
        (hMQp.trans (by
          calc
            Q^θ=(Q^θ)^1:=(pow_one _).symm
            _≤(Q^θ)^k:=pow_le_pow_right₀ hqp (by omega))) (by positivity)
    · rename_i hne
      have hpos:0<S.card:=Finset.card_pos.mpr (Finset.nonempty_iff_ne_empty.mpr hne)
      have hlam:lam^k≤lam^(1+(k-S.card)):=
        pow_le_pow_of_le_one hl.le hl1 (by omega)
      have hQp:M^(θ-η)≤(Q^θ)^(k-S.card):=hMQp.trans (by
        calc
          Q^θ=(Q^θ)^1:=(pow_one _).symm
          _≤(Q^θ)^(k-S.card):=pow_le_pow_right₀ hqp (by omega))
      exact mul_le_mul (mul_le_mul_of_nonneg_right hlam (by positivity))
        hQp hph.le (by positivity)

/-- Independent choices in all actual clusters multiply, never
introducing a factorial in the total number of external groups. -/
theorem mixedMarkerGlobalValue944
    {ι:Type} [Fintype ι] [DecidableEq ι] (k:ι→ℕ) (hk:∀ c,0<k c)
    (lam:ℝ) (hl:0<lam) (hl1:lam≤1)
    (ρ M Q θ η:ι→ℝ)
    (hr:∀ c,0<ρ c) (hM:∀ c,1≤M c) (hMQ:∀ c,M c≤Q c)
    (hθ:∀ c,0≤θ c) (hη:∀ c,0≤η c)
    (value:(∀ c,Finset (Fin (k c)))→ℂ)
    {D:ℝ} (_hD:0≤D)
    (density:∀ S,‖value S‖*(∏ c,mixedMarkerWeight944 lam (ρ c) (M c) (Q c) (θ c) (η c) (S c))≤D):
    ‖∑ S,value S‖≤D*∏ c,(2:ℝ)^(k c)/((lam*ρ c)^(k c)*(M c)^(θ c-η c)) := by
  let w (c:ι):ℝ:=(lam*ρ c)^(k c)*(M c)^(θ c-η c)
  have wpos (c:ι):0<w c:=by
    dsimp [w]
    exact mul_pos (pow_pos (mul_pos hl (hr c)) _) (Real.rpow_pos_of_pos (zero_lt_one.trans_le (hM c)) _)
  have wp:0<∏ c,w c:=Finset.prod_pos fun c _=>wpos c
  have B (S:∀ c,Finset (Fin (k c))):‖value S‖≤D/(∏ c,w c):=by
    apply (le_div_iff₀ wp).mpr
    refine (mul_le_mul_of_nonneg_left ?_ (norm_nonneg _)).trans (density S)
    apply Finset.prod_le_prod
    · intro c _; exact (wpos c).le
    · intro c _
      exact mixedMarkerWeightLower944 (hk c) hl hl1 (hr c) (hM c) (hMQ c) (hθ c) (hη c) (S c)
  calc
    _ ≤ ∑ S,‖value S‖:=norm_sum_le _ _
    _ ≤ ∑ _S:(∀ c,Finset (Fin (k c))),D/(∏ c,w c):=
      Finset.sum_le_sum fun S _=>B S
    _ = D*∏ c,(2:ℝ)^(k c)/w c:=by
      simp only [Finset.sum_const,Finset.card_univ,nsmul_eq_mul,Fintype.card_pi,
        Fintype.card_finset,Fintype.card_fin,Nat.cast_prod,Nat.cast_pow,Nat.cast_ofNat,
        Finset.prod_div_distrib]
      ring

/-- Literal (12) costs from the common suppressing radius P=M_{0,l0}
and each independent cluster Q=M_{0,q}. An integer upper order d is
enough for the fixed finite roster; it only enlarges ε cost. -/
theorem mixedMarkerCostActual944 {P Q ρ θ η ε C2:ℝ} {k d:ℕ}
    (hP:1≤P) (hPQ:P≤Q) (hr:0<ρ) (_hε:0<ε) (_hC:0<C2)
    (hRes:P≤C2/ε^3)
    (hθ:θ-η≤(d:ℝ)) :
    (2:ℝ)^k/(((P⁻¹^10)*ρ)^k*(Q/P)^(θ-η)) ≤
      (2:ℝ)^k*(C2^(10*k+d))/((ρ^k)*(ε^(3*(10*k+d)))*(Q^(θ-η))) := by
  have hPp:0<P:=zero_lt_one.trans_le hP
  have hQp:0<Q:=hPp.trans_le hPQ
  have hpP:P^(θ-η)≤P^d:=
    (Real.rpow_le_rpow_of_exponent_le hP hθ).trans_eq (Real.rpow_natCast _ _)
  have he : (2:ℝ)^k/(((P⁻¹^10)*ρ)^k*(Q/P)^(θ-η)) =
      (2:ℝ)^k*P^(10*k)*P^(θ-η)/(ρ^k*Q^(θ-η)) := by
    rw [Real.div_rpow hQp.le hPp.le,mul_pow,←pow_mul,inv_pow]
    field_simp [ne_of_gt (Real.rpow_pos_of_pos hPp (θ-η)),
      ne_of_gt (Real.rpow_pos_of_pos hQp (θ-η)),hPp.ne',hr.ne']
    ring
  rw [he]
  calc
    _ ≤ (2:ℝ)^k*P^(10*k)*P^d/(ρ^k*Q^(θ-η)) :=
      div_le_div_of_nonneg_right (mul_le_mul_of_nonneg_left hpP (by positivity)) (by positivity)
    _ = (2:ℝ)^k*P^(10*k+d)/(ρ^k*Q^(θ-η)) := by rw [pow_add,mul_assoc]
    _ ≤ (2:ℝ)^k*(C2/ε^3)^(10*k+d)/(ρ^k*Q^(θ-η)) :=
      div_le_div_of_nonneg_right (mul_le_mul_of_nonneg_left
        (pow_le_pow_left₀ hPp.le hRes _) (by positivity)) (by positivity)
    _ = _ := by rw [div_pow,←pow_mul]; ring

#print axioms XuGap.mixedMarkerCostActual944
#print axioms XuGap.mixedMarkerWeightLower944
#print axioms XuGap.mixedMarkerGlobalValue944
end XuGap
