import D4Bridge.PairPlane
import D4Bridge.SpinPhase
import D4Bridge.RowComparisons

/-! Every turn in the Euclidean row tests commutes with a Lorentz and parity equivariant projection on pairs. -/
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

theorem axial_phase (D : TensorLaw P B₀) {g : Λ} {t : ℝ}
    (hg : B.matrix g = spinPhase t) (k : B₀.L.copy) (v : B₀.space k) :
    R.act g (B₀.inject k v) = B₀.inject k (phaseSlots _ _ t v) := by
  suffices (R.act g).comp (B₀.inject k) = (B₀.inject k).comp (phaseSlots _ _ t) from
    LinearMap.congr_fun this v
  apply spinPair_ext
  intro u d
  simp only [LinearMap.comp_apply,D.turn,hg,phase_pair]

theorem left_factorization (D : TensorLaw P B₀) (t : ℝ) :
    ∃ g, B₀.angle B₀.leftLevel t =
      (R.act g).comp (B₀.angle B₀.planeLevel (-(t:ℂ)/2)) := by
  obtain ⟨g,hg⟩ := B.full (spinPhase t) (longSpin_unit (inv_ne_zero (Complex.exp_ne_zero _)))
  refine ⟨g,B₀.basis.ext ?_⟩
  rintro ⟨k,i⟩
  rw [LinearMap.comp_apply,B₀.angle_basis,B₀.angle_basis,map_smul,← B₀.inject_unit,
    axial_phase D hg,phase_unit,map_smul,smul_smul,← Complex.exp_add]
  congr 2
  simp only [TensorBasis.leftLevel,TensorBasis.planeLevel,pairWeight,spinLevel,
    Complex.ofReal_add,Complex.ofReal_sub,Complex.ofReal_div,Complex.ofReal_natCast,
    Complex.ofReal_ofNat]
  ring

theorem turn_intertwines (D : TensorLaw P B₀) (h : ∀ g, intertwines p (R.act g))
    (hs : intertwines p P.sign) {g} (hg : allowedTurn P B₀ g) : intertwines p g.2 := by
  rcases hg with rfl | ⟨u,r,a,ha,t,rfl⟩ | ⟨t,rfl⟩
  · exact hs
  · exact intertwines_comp (h _) (intertwines_comp (plane_intertwines D h _) (h _))
  · obtain ⟨a,e⟩ := left_factorization D t
    change intertwines p (B₀.angle B₀.leftLevel t)
    rw [e]
    exact intertwines_comp (h _) (plane_intertwines D h _)

#print axioms XuGap.NativeSchwartz.axial_phase
#print axioms XuGap.NativeSchwartz.left_factorization
#print axioms XuGap.NativeSchwartz.turn_intertwines
end XuGap.NativeSchwartz
