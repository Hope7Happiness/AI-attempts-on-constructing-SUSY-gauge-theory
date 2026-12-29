import D4Bridge.SquareRetract

/-! Physical collision pairs and their simultaneous translates by the spin group and parity. -/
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

def collisionOrbit (P : PointParity R) (Y : SpecialTensor R) (s v w : V) : Prop :=
  ∃ b x y, requiredPair Y s b x y ∧ ∃ g : Λ,
    (v = R.act g x ∧ w = R.act g y) ∨
    (v = R.act g (P.sign x) ∧ w = R.act g (P.sign y))

def collisionDomain (P : PointParity R) (Y : SpecialTensor R) (s : V) :=
  Submodule.span ℂ {z : V ⊗[ℂ] V | ∃ v w, collisionOrbit P Y s v w ∧ v ⊗ₜ[ℂ] w = z}

theorem in_domain {s v w : V} (h : collisionOrbit P Y s v w) :
    v ⊗ₜ[ℂ] w ∈ collisionDomain P Y s :=
  Submodule.subset_span ⟨v,w,h,rfl⟩

theorem required_domain (P : PointParity R) {s v w : V} {b : Bool} (h : requiredPair Y s b v w) :
    v ⊗ₜ[ℂ] w ∈ collisionDomain P Y s :=
  in_domain ⟨b,v,w,h,1,Or.inl (by simp)⟩

theorem domain_spin (P : PointParity R) (Y : SpecialTensor R) (s : V) :
    spinStable (pairAct R.act) (collisionDomain P Y s) := by
  intro g
  change collisionDomain P Y s ≤ (collisionDomain P Y s).comap (pairAct R.act g)
  apply Submodule.span_le.mpr
  rintro _ ⟨v,w,⟨b,x,y,h,k,e⟩,rfl⟩
  rw [SetLike.mem_coe,Submodule.mem_comap,act_pair]
  apply in_domain
  refine ⟨b,x,y,h,g*k,?_⟩
  rcases e with ⟨rfl,rfl⟩ | ⟨rfl,rfl⟩
  · exact Or.inl (by simp)
  · exact Or.inr (by simp)

theorem domain_parity (P : PointParity R) (Y : SpecialTensor R) (s : V) :
    ∀ z ∈ collisionDomain P Y s, square P.sign z ∈ collisionDomain P Y s := by
  change collisionDomain P Y s ≤ (collisionDomain P Y s).comap (square P.sign)
  apply Submodule.span_le.mpr
  rintro _ ⟨v,w,⟨b,x,y,h,k,e⟩,rfl⟩
  rw [SetLike.mem_coe,Submodule.mem_comap,square_tmul]
  apply in_domain
  refine ⟨b,x,y,h,k,?_⟩
  rcases e with ⟨rfl,rfl⟩ | ⟨rfl,rfl⟩
  · exact Or.inr (by simp only [P.rotate,and_self])
  · exact Or.inl (by simp only [← P.rotate,P.invol,and_self])

#print axioms XuGap.NativeSchwartz.collisionOrbit
#print axioms XuGap.NativeSchwartz.collisionDomain
#print axioms XuGap.NativeSchwartz.in_domain
#print axioms XuGap.NativeSchwartz.required_domain
#print axioms XuGap.NativeSchwartz.domain_spin
#print axioms XuGap.NativeSchwartz.domain_parity
end XuGap.NativeSchwartz
