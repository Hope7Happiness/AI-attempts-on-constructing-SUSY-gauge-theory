import XuGap.OriginalE2ActualStress851
import XuGap.ChargeTail
import XuGap.SectorConclusion
import XuGap.WardAdjoint

/-! Full-dimensional fixed hook-charge test on the original E1 labels.
The same local operator occurs in the compact Ward, physical sample,
lower/upper compression and high-transfer tail, at every fixed radius. -/
noncomputable section
open MeasureTheory Filter Topology Set
open scoped ComplexConjugate InnerProductSpace ContDiff ENat
namespace XuGap
set_option maxHeartbeats 1600000
set_option synthInstance.maxHeartbeats 250000
variable {H ι L:Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H]
    [CompleteSpace H] [Group L] [TopologicalSpace L] {J:JointSpectrum H}
    (Z:ContinuumSector J L ι) (i:TripleIndex→ι)

/-- The physical normalization is lower P_j, after the actual lower
test hookAxis is inserted. No change of the coordinate field labels. -/
theorem originalE2LowerWard (h:Z.fields.stressInputs i) (a:ι) (g:SpaceTest)
    (hg:HasCompactSupport (⇑g:Momentum→ℂ)):
    ∀ᶠ r:ℝ in atTop,∀ j:HookIdx,
      Commute (Z.fields.localCharge i j r-Z.fields.susy.P j) (Z.fields.smear a g).act := by
  obtain ⟨Q,B,W,c,hQ,hWeak,hLaw⟩:=h a g hg
  filter_upwards [hWeak.eventual hQ hLaw] with r hᵣ
  intro j
  apply probeWord_commute
  have e:=hᵣ (hookAxis j)
  have he:probeWord (Z.fields.smear a g).act (Z.fields.localCharge i j r)=
      ∑ k,hookAxis j k • probeWord (Z.fields.smear a g).act (Z.fields.raisedP k) := by
    simpa only [ContinuumFields.localCharge,hookCharge,map_sum,LinearMap.comp_apply] using e
  rw [he]
  rw [Finset.sum_eq_single j]
  · rw [hookAxis,if_pos rfl,←map_smul]
    congr 1
    by_cases hj:j=0
    · simp [hookSign,ContinuumFields.raisedP,hj]
    · simp [hookSign,ContinuumFields.raisedP,hj]
  · intro k _ hkj
    rw [hookAxis,if_neg hkj,zero_smul]
  · simp

/-- The literal same fixed real compact four-dimensional profile and
measure, read against the original physical tensor fields.
The low and high operator cuts are exactly the same local charge. -/
theorem originalE2PhysicalCharge (j:HookIdx) {a b d r h M:ℝ}
    (hd:0≤d) (ha:d≤a) (hb:a≤b) (hr:0<r) (hg:h≤a-d)
    (hm:∀ p,‖Z.tensorFamily i p b‖≤M):
    (∀ u v:J.resolution.smooth,
      ⟪(u:H),(Z.fields.localCharge i j r v:H)⟫_ℂ=
        ∑ p,∫ x,hookProfile (hookAxis j) p (r⁻¹ • x)*(Z.fields.form (i p)).read x u v) ∧
    (∀ v:H,Z.boundedCharge i j b d r v=J.cut b
      (Z.fields.localCharge i j r ((J.input d).includeBand v))) ∧
    ‖Z.boundedCharge i j b d r‖≤r^4*chargeCost j 0*M ∧
    ChargeBlock (chargeCost j) r M h (Z.highCharge i j a b d r) ∧
    (∀ v:H,Z.highCharge i j a b d r v=J.slab a b
      (Z.fields.localCharge i j r ((J.input d).includeBand v))) := by
  exact ⟨Z.fields.charge_sample i j hr,Z.boundedCharge_apply i j hd (ha.trans hb) hr,
    Z.boundedCharge_bound i j b d r hm,Z.high_charge_block i j hd ha hb hg hm,
    Z.highCharge_apply i j hd ha hb hr⟩

/-- The exact E1 point exponent supplies common dyadic growth for all
64 real labels before choosing any radius or initial/final energy. -/
theorem originalE2DyadicGrowth
    (hsmall:∀ p,∃ C:ℝ,0≤C∧∀ b:ℝ,0<b→b≤1/8→‖Z.tensorFamily i p b‖≤C*b^5):
    ∃ K m,DyadicGrowth (Z.tensorFamily i) K m := by
  apply sector_growth (fun p=>Z.fields.form (i p))
  intro p
  obtain ⟨C,hC,h⟩:=hsmall p
  exact ⟨1/8,C,by norm_num,h⟩

/-- The actual charge's entire high-energy output beyond b, with a
common bound from the E1 growth and the fixed compact profile. -/
theorem originalE2ChargeTail
    (hsmall:∀ p,∃ C:ℝ,0≤C∧∀ b:ℝ,0<b→b≤1/8→‖Z.tensorFamily i p b‖≤C*b^5):
    ∃ (K:ℝ) (m:ℕ),0≤K∧
      ∀ (j:HookIdx) (e b d r:ℝ),0≤d→d<b→b≤e→e≤1→1≤r→∀ v:H,
        ‖(Z.fields.localCharge i j r ((J.input d).includeBand v):H)-Z.boundedCharge i j b d r v‖≤
          2*(chargeCost j (m+5)*(K*e^5)/(b-d)^(m+5)/r)*‖v‖ := by
  obtain ⟨K,m,h⟩:=originalE2DyadicGrowth Z i hsmall
  exact ⟨K,m,h.1,fun j e b d r hd hdb hbe he hr v=>Z.tail_size i j h hd hdb hbe he hr v⟩

#print axioms XuGap.originalE2LowerWard
#print axioms XuGap.originalE2PhysicalCharge
#print axioms XuGap.originalE2DyadicGrowth
#print axioms XuGap.originalE2ChargeTail
end XuGap

namespace XuGap.NativeSchwartz
variable {V τ H Λ ι:Type} [AddCommGroup V] [Module ℂ V]
 [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
 [Group Λ] [TopologicalSpace Λ] {J:JointSpectrum H}
 {Z:ContinuumSector J Λ ι} {F:PointMultiplet Z.fields.susy V τ}
 {C:MultipletChart Z F} {i:TripleIndex→ι}
 (Q:NativeE1SourcePacket C i) (norm:ActualNormalizedChart C 2 Q.dagger)
 [MeasurableSpace Λ] [IsTopologicalGroup Λ] [BorelSpace Λ]
 [LocallyCompactSpace Λ] [SecondCountableTopology Λ]
 {B:SpinKinematics Z.action} {R:PointLorentz C B}
 (P:PointParity R) (T:CapLift Z.action) {v:ℂ} (hv:v≠0)
 (a:PhysicalCircles C v)
include Q norm P T hv a in
/-- The common physical root circle and E1 packet supply the actual
hook Ward, real charges and common point-growth budget. Every test
is the original fixed compact profile, handled in the preceding
same-family physical operator and tail theorems. -/
theorem originalE2FromPhysicalCircles:
    Z.fields.stressInputs i ∧
    Z.fields.compactLaw (Z.fields.tensors i) ∧
    (∀ j:HookIdx,∀ r:ℝ,0<r→SymmetricOnCore (Z.fields.localCharge i j r)) ∧
    ∃ K m,DyadicGrowth (Z.tensorFamily i) K m := by
  refine ⟨originalE2StressInputs Q norm P,originalE2CompactWard Q norm P,
    fun j r hr=>originalE2RealCharge Q j hr,?_⟩
  apply originalE2DyadicGrowth Z i
  intro p
  obtain ⟨K,hK,hp,_,_⟩:=NativeE1SourcePacket.component C i B R.current T norm.real hv Q a p
  exact ⟨K,hK,hp⟩
#print axioms XuGap.NativeSchwartz.originalE2FromPhysicalCircles
end XuGap.NativeSchwartz
