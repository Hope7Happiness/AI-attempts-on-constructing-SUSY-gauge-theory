import XuGap.WickField

/-! The two opposite phases of a physical axial rotation on paired tensor slots. -/
noncomputable section
open MeasureTheory Filter Topology Set Metric
open scoped SchwartzMap InnerProductSpace FourierTransform
namespace XuGap.NativeSchwartz

set_option maxHeartbeats 600000

open scoped InnerProductSpace ComplexConjugate ENNReal Classical


variable {V τ : Type} [AddCommGroup V] [Module ℂ V]
    {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    {Λ ι : Type} [Group Λ] [TopologicalSpace Λ] {J : JointSpectrum H}
    {Z : ContinuumSector J Λ ι} {F : PointMultiplet Z.fields.susy V τ}
    {C : MultipletChart Z F}
    [MeasurableSpace Λ] {B : SpinKinematics Z.action} {B₀ : TensorBasis V} {R : PointLorentz C B}
    {P : PointParity R} {Y : SpecialTensor R}
open scoped TensorProduct
variable {W : Submodule ℂ (V ⊗[ℂ] V)} {p : Module.End ℂ (V ⊗[ℂ] V)}

variable {m n : ℕ}

def spinPhase (t : ℝ) := longSpin (Complex.exp (Complex.I * t / 4))⁻¹

theorem phase_dotted (t : ℝ) : dottedMap (spinPhase t) = spinPhase (-t) := by
  have h : conj (4:ℂ) = 4 := map_ofNat _ _
  ext z i
  fin_cases i <;> simp [h,spinPhase,dottedMap,longSpin,← Complex.exp_conj,neg_div]

theorem phase_power (t : ℝ) (u : WeylPair) (i : Fin (m+1)) :
    spinPower m (spinPhase t u) i =
      Complex.exp (Complex.I*t/2*spinLevel m i) * spinPower m u i := by
  have h : i.val ≤ m := by omega
  have e : Complex.exp (Complex.I*t/4)^(m-i.val) *
      ((Complex.exp (Complex.I*t/4))⁻¹)^i.val =
      Complex.exp (Complex.I*t/2*spinLevel m i) := by
    rw [← Complex.exp_neg,← Complex.exp_nat_mul,← Complex.exp_nat_mul,← Complex.exp_add,
      Nat.cast_sub h,spinLevel]
    congr 1
    ring
  rw [← e]
  simp only [spinPower,spinPhase,longSpin,LinearMap.coe_mk,AddHom.coe_mk,
    Matrix.cons_val_zero,Matrix.cons_val_one,inv_inv,mul_pow]
  ring

def phaseSlots (m n : ℕ) (t : ℝ) : Module.End ℂ (BiSpin m n) where
  toFun v i := Complex.exp (Complex.I*t/2*(spinLevel m i.1-spinLevel n i.2)) * v i
  map_add' x y := by ext i; simp [mul_add]
  map_smul' a x := by ext i; simp; ring

theorem phase_pair (t : ℝ) (u d : WeylPair) :
    phaseSlots m n t (spinPairPower m n u d) =
    spinPairPower m n (spinPhase t u) (dottedMap (spinPhase t) d) := by
  ext i
  simp only [phase_dotted,phaseSlots,LinearMap.coe_mk,AddHom.coe_mk,
    spinPairPower,phase_power,Complex.ofReal_neg]
  rw [mul_sub,sub_eq_add_neg,Complex.exp_add]
  ring_nf

theorem phase_unit (t : ℝ) (i : Fin (m+1) × Fin (n+1)) :
    phaseSlots m n t (Pi.basisFun ℂ _ i) =
      Complex.exp (Complex.I*t/2*(spinLevel m i.1-spinLevel n i.2)) • Pi.basisFun ℂ _ i := by
  ext j
  by_cases h : j = i
  · subst j
    simp [phaseSlots]
  simp [phaseSlots,Pi.basisFun_apply,Pi.single_apply,h,Ne.symm h]

#print axioms XuGap.NativeSchwartz.spinPhase
#print axioms XuGap.NativeSchwartz.phase_dotted
#print axioms XuGap.NativeSchwartz.phase_power
#print axioms XuGap.NativeSchwartz.phaseSlots
#print axioms XuGap.NativeSchwartz.phase_pair
#print axioms XuGap.NativeSchwartz.phase_unit
end XuGap.NativeSchwartz
