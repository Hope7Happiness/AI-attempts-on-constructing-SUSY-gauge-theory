import Mathlib.Analysis.SpecialFunctions.Exp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.NormNum

noncomputable section
namespace NativeWardMargin

def Lstar (G d j : ℝ) : ℝ := G^2-d*j+G*|d-j|

theorem B_ge_Lstar (G d j H : ℝ) (hG:0≤G) (hH:|d-j|≤H-G) :
    Lstar G d j≤G*H-d*j := by
  unfold Lstar
  have hh:=mul_le_mul_of_nonneg_left hH hG
  nlinarith only [hh]

theorem Lstar_ge_gamma (G d j : ℝ) (_hG:0≤G) (hj:|j|≤G) :
    G^2-j^2≤Lstar G d j := by
  unfold Lstar
  have h0:=abs_le.mp hj
  by_cases h:0≤d-j
  · rw [abs_of_nonneg h]
    have hh:=mul_nonneg (sub_nonneg.mpr h0.2) h
    nlinarith only [hh]
  · have h':d-j≤0:=le_of_not_ge h
    rw [abs_of_nonpos h']
    have hh:=mul_nonpos_of_nonneg_of_nonpos (by linarith only [h0.1] :0≤G+j) h'
    nlinarith only [hh]

theorem Lstar_nonnegative (G d j : ℝ) (hG:0≤G) (hj:|j|≤G) :
    0≤Lstar G d j := by
  have h0:=abs_le.mp hj
  have hh:=mul_nonneg (sub_nonneg.mpr h0.2) (by linarith only [h0.1] :0≤G+j)
  have hsq:0≤G^2-j^2 := by nlinarith only [hh]
  exact hsq.trans (Lstar_ge_gamma G d j hG hj)

theorem Lstar_positive (G d j : ℝ) (hG:0<G) (hj:|j|<G) :
    0<Lstar G d j := by
  have h0:=abs_lt.mp hj
  have hh:=mul_pos (sub_pos.mpr h0.2) (by linarith only [h0.1] :0<G+j)
  have hsq:0<G^2-j^2 := by nlinarith only [hh]
  exact hsq.trans_le (Lstar_ge_gamma G d j hG.le hj.le)

theorem Lstar_ge_old (G d j : ℝ) (hG:0≤G) (hj:|j|≤G) :
    G^2-d^2≤Lstar G d j := by
  by_cases hd:|d|≤G
  · have h0:=abs_le.mp hd
    unfold Lstar
    by_cases h:0≤d-j
    · rw [abs_of_nonneg h]
      have hh:=mul_nonneg (by linarith only [h0.1] :0≤d+G) h
      nlinarith only [hh]
    · have h':d-j≤0:=le_of_not_ge h
      rw [abs_of_nonpos h']
      have hh:=mul_nonneg (sub_nonneg.mpr h0.2) (neg_nonneg.mpr h')
      nlinarith only [hh]
  · have hlt : G < |d| := lt_of_not_ge hd
    have hsq:=pow_le_pow_left₀ hG hlt.le 2
    rw [sq_abs] at hsq
    have hneg:G^2-d^2≤0:=sub_nonpos.mpr hsq
    exact hneg.trans (Lstar_nonnegative G d j hG hj)

theorem exact_first_moment_optimum (G d j : ℝ) (_hG:0<G) (hj:|j|<G) :
    ∃ kp km : ℝ, 1≤kp ∧ 1≤km ∧
      kp*((G+j)/2)-km*((G-j)/2)=d ∧
      kp*((G+j)/2)+km*((G-j)/2)=G+|d-j| := by
  have ha:0<(G+j)/2:=by linarith only [(abs_lt.mp hj).1]
  have hb:0<(G-j)/2:=by linarith only [(abs_lt.mp hj).2]
  by_cases h:0≤d-j
  · refine ⟨1+(d-j)/((G+j)/2),1,?_,le_rfl,?_,?_⟩
    · exact le_add_of_nonneg_right (div_nonneg h ha.le)
    · have he : (d-j)/((G+j)/2)*((G+j)/2)=d-j := div_mul_cancel₀ _ ha.ne'
      calc
        (1+(d-j)/((G+j)/2))*((G+j)/2)-1*((G-j)/2)
          = (G+j)/2+(d-j)/((G+j)/2)*((G+j)/2)-(G-j)/2 := by ring
        _ = d := by rw [he]; ring
    · have he : (d-j)/((G+j)/2)*((G+j)/2)=d-j := div_mul_cancel₀ _ ha.ne'
      rw [abs_of_nonneg h]
      calc
        (1+(d-j)/((G+j)/2))*((G+j)/2)+1*((G-j)/2)
          = (G+j)/2+(d-j)/((G+j)/2)*((G+j)/2)+(G-j)/2 := by ring
        _ = G+(d-j) := by rw [he]; ring
  · have h':0≤j-d:=by linarith only [le_of_not_ge h]
    refine ⟨1,1+(j-d)/((G-j)/2),le_rfl,?_,?_,?_⟩
    · exact le_add_of_nonneg_right (div_nonneg h' hb.le)
    · have he : (j-d)/((G-j)/2)*((G-j)/2)=j-d := div_mul_cancel₀ _ hb.ne'
      calc
        1*((G+j)/2)-(1+(j-d)/((G-j)/2))*((G-j)/2)
          = (G+j)/2-(G-j)/2-(j-d)/((G-j)/2)*((G-j)/2) := by ring
        _ = d := by rw [he]; ring
    · have he : (j-d)/((G-j)/2)*((G-j)/2)=j-d := div_mul_cancel₀ _ hb.ne'
      rw [abs_of_nonpos (le_of_not_ge h)]
      calc
        1*((G+j)/2)+(1+(j-d)/((G-j)/2))*((G-j)/2)
          = (G+j)/2+(G-j)/2+(j-d)/((G-j)/2)*((G-j)/2) := by ring
        _ = G+ -(d-j) := by rw [he]; ring

theorem projected_residual_norm_identity (G ur rr : ℝ) (hG:G≠0) :
    rr-2*(ur/G)*ur+(ur/G)^2*G=rr-ur^2/G := by
  field_simp [hG]; ring

theorem projected_pairing (G ur wr wu : ℝ) (hwu:wu=0) :
    wr-(ur/G)*wu=wr := by simp [hwu]

theorem variance_upper (G Q d c t : ℝ) (hG:0≤G) (hQ:Q≤G+2*c/t) :
    G*(G*Q-d^2)≤G*(G^2+2*c*G/t-d^2) := by
  calc
    G*(G*Q-d^2)≤G*(G*(G+2*c/t)-d^2) :=
      mul_le_mul_of_nonneg_left (sub_le_sub_right (mul_le_mul_of_nonneg_left hQ hG) _) hG
    _=G*(G^2+2*c*G/t-d^2) := by ring

theorem strict_squared_margin (L B U R2 err x : ℝ) (hL:0<L) (hB:L≤B)
    (he:err^2≤U*R2) (hstrict:U*R2<L^2) (hx:x=B+err) : 0<x := by
  by_contra hn
  have hxn:x≤0:=le_of_not_gt hn
  have herr:err≤-L:=by linarith only [hxn,hB,hx]
  have hlow:L≤-err:=by linarith
  have hsq:=pow_le_pow_left₀ hL.le hlow 2
  have hs : L^2≤err^2 := by simpa only [neg_sq] using hsq
  linarith only [hs,he,hstrict]

theorem quantitative_margin (L B err x θ : ℝ) (hB:L≤B)
    (he:-(1-θ)*L≤err) (hx:x=B+err) : θ*L≤x := by
  nlinarith only [hB,he,hx]

theorem rootwise_relative_row (G b v ρ : ℝ) (hG:0<G) (hρ:0≤ρ)
    (hv:v^2≤G*b) (hb:b≤ρ^2*G) :
    (1-ρ)*G≤G-v := by
  have hsq:v^2≤(ρ*G)^2 := by
    calc
      v^2≤G*b := hv
      _≤G*(ρ^2*G) := mul_le_mul_of_nonneg_left hb hG.le
      _=(ρ*G)^2 := by ring
  have hbound:v≤ρ*G := by
    by_contra hn
    have ht:ρ*G<v:=lt_of_not_ge hn
    have h0:0≤ρ*G:=by positivity
    have hh:=pow_lt_pow_left₀ ht h0 (by decide : 2≠0)
    linarith only [hh,hsq]
  nlinarith only [hbound]

#print axioms B_ge_Lstar
#print axioms Lstar_ge_gamma
#print axioms Lstar_nonnegative
#print axioms Lstar_positive
#print axioms Lstar_ge_old
#print axioms exact_first_moment_optimum
#print axioms projected_residual_norm_identity
#print axioms projected_pairing
#print axioms variance_upper
#print axioms strict_squared_margin
#print axioms quantitative_margin
#print axioms rootwise_relative_row
end NativeWardMargin