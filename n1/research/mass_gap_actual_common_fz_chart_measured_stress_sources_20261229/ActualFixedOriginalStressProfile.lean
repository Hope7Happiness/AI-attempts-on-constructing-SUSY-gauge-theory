import XuGap.TranslationLimit
noncomputable section
open Filter Topology MeasureTheory Set
open scoped ContDiff ENat InnerProductSpace
namespace XuGap
/-- Exact fixed time average and radial wall in the official stress source. -/
def actualFixedStressEta : ℝ→ℝ:=deriv (hookStep 1)
def actualFixedStressWall (r:ℝ) : Spatial→ℝ:=fun y=>hookWall (r⁻¹ • y)
theorem actualFixedStressEta_smooth : ContDiff ℝ ∞ actualFixedStressEta:=
  (contDiff_infty_iff_deriv.mp (hookStep_smooth 1)).2
theorem actualFixedStressEta_support (t:ℝ) (ht:1 < |t|):actualFixedStressEta t=0:=by
  unfold actualFixedStressEta
  rw [(hookStep_const zero_lt_one ht).deriv_eq,deriv_const']
theorem actualFixedStressEta_mass : (∫ t,actualFixedStressEta t)=1:=
  hookStep_mass zero_lt_one
theorem actualFixedStressWall_smooth (r:ℝ):ContDiff ℝ ∞ (actualFixedStressWall r):=
  (hookWall.contDiff (n:=⊤)).comp (contDiff_const.smul contDiff_id)
theorem actualFixedStressWall_one {r:ℝ} (hr:0<r) (y:Spatial) (hy:‖y‖≤2*r):
    actualFixedStressWall r y=1:=by
  apply hookWall.one_of_mem_closedBall
  rw [Metric.mem_closedBall,dist_zero_right,norm_smul,Real.norm_of_nonneg (by positivity),
    inv_mul_le_iff₀ hr]
  change _≤r*2
  rwa [mul_comm r]
theorem actualFixedStressWall_zero {r:ℝ} (hr:0<r) (y:Spatial) (hy:3*r≤‖y‖):
    actualFixedStressWall r y=0:=by
  apply hookWall.zero_of_le_dist
  rw [dist_zero_right,norm_smul,Real.norm_of_nonneg (by positivity),le_inv_mul_iff₀ hr]
  change r*3≤_
  rwa [mul_comm r]
theorem actualFixedStressProfile_read (r:ℝ) (x:Momentum):
    (fixedProfile r).val x=actualFixedStressWall r (spatialPart x)*actualFixedStressEta (timePart x):=by
  change (hookChi r).val x*(hookD 0 (hookTheta 1)).val x=_
  rw [hookChi_apply,hookD_theta,if_pos rfl]
  rfl

#print axioms XuGap.actualFixedStressEta_smooth
#print axioms XuGap.actualFixedStressEta_support
#print axioms XuGap.actualFixedStressEta_mass
#print axioms XuGap.actualFixedStressWall_smooth
#print axioms XuGap.actualFixedStressWall_one
#print axioms XuGap.actualFixedStressWall_zero
#print axioms XuGap.actualFixedStressProfile_read
end XuGap
