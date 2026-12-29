import XuGap.ActualFarGridSymbol
import XuGap.ContinuumDomain
import XuGap.MomentumMesh
noncomputable section
open Set Metric Finset
open scoped InnerProductSpace
namespace XuGap

theorem actualFarComponent_add (a:Fin 4) (p q:FourMomentum):
    component a (p+q)=component a p+component a q:=by
  simp only [component,Prod.fst_add,Prod.snd_add,mul_add,inner_add_right]
  ring

theorem actualFarComponent_smul (a:Fin 4) (r:ℝ) (p:FourMomentum):
    component a (r•p)=r*component a p:=by
  simp only [component,Prod.smul_fst,Prod.smul_snd,smul_eq_mul,inner_smul_right,mul_add]
  ring

theorem actualFarComponent_axis (a b:Fin 4):
    component a (coordinateAxis b)=if a=b then 1 else 0:=by
  cases a using Fin.cases <;> cases b using Fin.cases <;>
    simp [component_zero,component_succ,coordinateAxis,EuclideanSpace.single_apply,eq_comm]

theorem actualFarComponent_sum (s:Finset (Fin 4)) (u:Fin 4→FourMomentum) (a:Fin 4):
    component a (∑ j∈s,u j)=∑ j∈s,component a (u j):=by
  induction s using Finset.induction_on with
  | empty=>simp [component]
  | insert x s hx ih=>rw [sum_insert hx,sum_insert hx,actualFarComponent_add,ih]

theorem actualFarPoint_component (n:ℕ) (j:Fin 4→Fin (actualFarN n)) (a:Fin 4):
    component a (actualFarPoint n j)=
      (if a=1 then 3*((n:ℝ)+1) else 0)+((j a:ℕ):ℝ)/((n:ℝ)+1):=by
  rw [actualFarPoint,actualFarComponent_add,actualFarShift,actualFarComponent_smul,
    actualFarComponent_axis,actualFarComponent_sum]
  simp only [actualFarComponent_smul,actualFarComponent_axis]
  rw [show (∑ b:Fin 4,((j b:ℕ):ℝ)/((n:ℝ)+1)*(if a=b then 1 else 0))=
    ((j a:ℕ):ℝ)/((n:ℝ)+1) by
      rw [Finset.sum_eq_single a]
      · simp
      · intro b hb hba
        simp [Ne.symm hba]
      · simp]
  split <;> simp

theorem actualFarJointVector_component (p:FourMomentum) (a:Fin 4):
    jointVector p a=component a p:=by
  cases a using Fin.cases with
  | zero=>rw [component_zero]; rfl
  | succ a=>rw [component_succ]; rfl

theorem actualFarGrid_time (n:ℕ) (j:Fin 4→Fin (actualFarN n)):
    0≤jointVector (actualFarPoint n j) 0 ∧ jointVector (actualFarPoint n j) 0≤(n:ℝ)+1:=by
  rw [actualFarJointVector_component,actualFarPoint_component]
  simp only [Fin.zero_ne_one,if_false,zero_add]
  refine ⟨by positivity,?_⟩
  apply (div_le_iff₀ (by positivity : (0:ℝ)<(n:ℝ)+1)).2
  have hj:((j 0:ℕ):ℝ)<(actualFarN n:ℝ):=by exact_mod_cast (j 0).isLt
  have he:((actualFarN n:ℕ):ℝ)=((n:ℝ)+1)^2:=by simp [actualFarN]
  rw [he] at hj
  nlinarith

theorem actualFarGrid_space (n:ℕ) (j:Fin 4→Fin (actualFarN n)):
    3*((n:ℝ)+1)≤jointVector (actualFarPoint n j) 1:=by
  rw [actualFarJointVector_component,actualFarPoint_component]
  simp only [if_pos rfl,if_true]
  have hnon : 0≤((j 1:ℕ):ℝ)/((n:ℝ)+1):=by positivity
  linarith

theorem actualFarGrid_apart (n:ℕ) (j:Fin 4→Fin (actualFarN n)) (r:ℝ)
    (hR:2*r<(n:ℝ)+1):
    apart (closedBall (0:Momentum) r) (closedBall (jointVector (actualFarPoint n j)) r):=by
  let x:=jointVector (actualFarPoint n j)
  have ht:=actualFarGrid_time n j
  have hs:=actualFarGrid_space n j
  intro u hu v hv
  have hu' : ‖u‖≤r:=by simpa [mem_closedBall,dist_zero_right] using hu
  have hv' : ‖v-x‖≤r:=by simpa [mem_closedBall,dist_eq_norm,x] using hv
  have hcoordU(a:Fin 4):|u a|≤r:=(PiLp.norm_apply_le u a).trans hu'
  have hcoordV(a:Fin 4):|v a-x a|≤r:=(PiLp.norm_apply_le (v-x) a).trans hv'
  have hu0:=abs_le.mp (hcoordU 0)
  have hu1:=abs_le.mp (hcoordU 1)
  have hv0:=abs_le.mp (hcoordV 0)
  have hv1:=abs_le.mp (hcoordV 1)
  have htime:|u 0-v 0|≤(n:ℝ)+1+2*r:=by
    apply abs_le.mpr
    constructor <;> linarith [ht.1,ht.2,hu0.1,hu0.2,hv0.1,hv0.2]
  have hspace:3*((n:ℝ)+1)-2*r≤|u 1-v 1|:=by
    rw [abs_sub_comm]
    exact (show 3*((n:ℝ)+1)-2*r≤v 1-u 1 by linarith [hs,hu1.2,hv1.1]).trans (le_abs_self _)
  have hd : (n:ℝ)+1+2*r<3*((n:ℝ)+1)-2*r:=by linarith
  have hlt : abs (u 0-v 0) < abs (u 1-v 1) := htime.trans_lt (hd.trans_le hspace)
  have hsq: (u 0-v 0)^2<(u 1-v 1)^2:=by
    rw [←sq_abs (u 0-v 0),←sq_abs (u 1-v 1)]
    exact pow_lt_pow_left₀ hlt (abs_nonneg _) (by norm_num)
  rw [PiLp.norm_sq_eq_of_L2,Fin.sum_univ_four]
  simp only [PiLp.sub_apply,Real.norm_eq_abs,sq_abs]
  nlinarith [sq_nonneg (u 2-v 2),sq_nonneg (u 3-v 3)]

#print axioms XuGap.actualFarPoint_component
#print axioms XuGap.actualFarJointVector_component
#print axioms XuGap.actualFarGrid_time
#print axioms XuGap.actualFarGrid_space
#print axioms XuGap.actualFarGrid_apart
end XuGap
