import XuGap.OriginalCanonicalWordEnergy851
import XuGap.PointEvaluation

/-! The finite local-output correction of the canonical coefficients is
an actual polynomial-energy bounded operator on the same original J.
It can be added to the original residual without changing any exterior
word, heat parameter, or chosen sector. -/
noncomputable section
open MeasureTheory Filter Topology Set
open scoped InnerProductSpace ComplexConjugate ENNReal Classical
namespace XuGap
open NativeSchwartz
attribute [local instance] sphere_compact angularHilbert_finite
variable {V τ H Λ ι:Type} [AddCommGroup V] [Module ℂ V]
    [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    [Group Λ] [TopologicalSpace Λ] {J:JointSpectrum H}
    {Z:ContinuumSector J Λ ι} {F:PointMultiplet Z.fields.susy V τ}
    (C:MultipletChart Z F)
    {d q k m:ℕ} (out:Fin k→V) (E:Fin k→H→L[ℂ]H)
    (hE:∀ j,∀ u∈exteriorWords Z,∀ v∈exteriorWords Z,
      C.point (out j) (J.buffered u) (J.buffered v)=
        ⟪weightedBuffer J m u,E j (weightedBuffer J m v)⟫_ℂ)
    (w:V→ₗ[ℂ]SlotSpace q) (a b:V) (ω:UnitSphere₃)

local notation "I" => OriginalCoeffIndex d q k
def originalWordCorrection : (I→ℂ)→ₗ[ℂ](H→L[ℂ]H) where
  toFun c := ∑ j:I,c j • indexedMonomial d j.1 ω • w a j.2.1 • w b j.2.2.1 • E j.2.2.2
  map_add' x y := by simp only [Pi.add_apply,add_smul,Finset.sum_add_distrib]
  map_smul' c x := by simp only [Pi.smul_apply,smul_eq_mul,RingHom.id_apply,smul_smul,Finset.smul_sum,mul_assoc]

include hE in
theorem originalWordCorrection_read (z:I→ℂ) (u v) (hu:u∈exteriorWords Z) (hv:v∈exteriorWords Z):
    C.point (∑ j:I,z j • indexedMonomial d j.1 ω • w a j.2.1 • w b j.2.2.1 • out j.2.2.2)
      (J.buffered u) (J.buffered v) =
    ⟪weightedBuffer J m u, originalWordCorrection (d:=d) E w a b ω z (weightedBuffer J m v)⟫_ℂ := by
  change C.formAt (J.buffered u) (J.buffered v) _ = _
  simp only [originalWordCorrection,LinearMap.coe_mk,AddHom.coe_mk,map_sum,map_smul,
    ContinuousLinearMap.sum_apply,ContinuousLinearMap.smul_apply,inner_sum,inner_smul_right]
  apply Finset.sum_congr rfl
  intro j _
  rw [← hE j.2.2.2 u hu v hv]
  rfl

omit [CompleteSpace H] in
theorem originalWordCorrection_bound (z:I→ℂ):
    ‖originalWordCorrection (d:=d) E w a b ω z‖ ≤
      ‖(originalWordCorrection (d:=d) E w a b ω).toContinuousLinearMap‖*‖z‖ :=
  (originalWordCorrection (d:=d) E w a b ω).toContinuousLinearMap.le_opNorm z

#print axioms XuGap.originalWordCorrection
#print axioms XuGap.originalWordCorrection_read
#print axioms XuGap.originalWordCorrection_bound
end XuGap
