import D4Bridge.OrbitChannels

/-! Exponential errors extend linearly from simultaneous physical orbits to their span and then to the projected window. -/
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
variable {m d : ℕ} {A : TensorWindow B₀ m}
attribute [local instance] sphere_compact
attribute [local instance] angularHilbert_finite
attribute [local instance] poleAngles_compact
variable {I : Type} {P₀ : Separated I V} {A₀ : SiteData I V}
    {O : WilsonTable (AngularHilbert d) V} {s : V}

def jointComparison (O : WilsonTable (AngularHilbert d) V) (P₀ : Separated I V)
    (g : (Momentum ≃ₗᵢ[ℝ] Momentum) × Module.End ℂ V) (ω : UnitSphere₃) (k : I) :
    V ⊗[ℂ] V →ₗ[ℂ] (ℝ → ℂ) :=
  LinearMap.pi fun t => (P₀.eval k).comp
    (g.2.comp (jointSum O (sphereInput d ω) t) -
      (jointSum O (sphereInput d (sphereTurn g.1 ω)) t).comp (square g.2))

theorem joint_defect (h : channelTests P B₀ Y s P₀ O) {g} (hg : allowedTurn P B₀ g)
    (ω : UnitSphere₃) (k : I) {v : V ⊗[ℂ] V} (hv : v ∈ collisionDomain P Y s) :
    exponentialTail (jointComparison O P₀ g ω k v) := by
  have l : collisionDomain P Y s ≤ exponentialSpace.comap (jointComparison O P₀ g ω k) := by
    apply Submodule.span_le.mpr
    rintro _ ⟨x,y,hxy,rfl⟩
    have a := channel_all h (⟨g,hg⟩,ω,⟨(x,y),hxy⟩,k)
    change exponentialTail (jointComparison O P₀ g ω k (x ⊗ₜ[ℂ] y))
    convert a using 1
    funext t
    simp only [jointComparison,LinearMap.pi_apply,LinearMap.comp_apply,LinearMap.sub_apply,
      map_sub,square_tmul,joint_tmul,comparedSeries]
  exact l hv

theorem projected_row (O : WilsonTable (AngularHilbert d) V) (A : TensorWindow B₀ m)
    (p : Module.End ℂ (V ⊗[ℂ] V)) (t : ℝ) (ω : UnitSphere₃) (x y : SlotSpace m) :
    rowAt ω x y (slotSum (projectedSlots O A p) t) =
      jointSum O (sphereInput d ω) t (p (A.restore x ⊗ₜ[ℂ] A.restore y)) := by
  rw [slotSum,map_sum,jointSum,LinearMap.sum_apply]
  apply Finset.sum_congr rfl
  intro j _
  rw [map_smul,LinearMap.smul_apply,← projected_eval]
  apply congrArg (fun v => O.c j t • v)
  change (∑ a, indexedMonomial d a ω • angularColumns ((projectedSlots O A p).op j) a)
    x y = _
  have e := angularPolynomial_read (angularColumns ((projectedSlots O A p).op j)) ω
  rw [angular_columns] at e
  exact congrArg (fun a : SlotPairing m V => a x y) e.symm

theorem projected_defects (D : TensorLaw P B₀) (A : TensorWindow B₀ m)
    (hp : fixesRange (collisionDomain P Y s) p)
    (he : ∀ g, allowedTurn P B₀ g → intertwines p g.2)
    (h : channelTests P B₀ Y s P₀ O) :
    slotDefects P A P₀ (projectedSlots O A p) := by
  rintro ⟨⟨g,hg⟩,ω,i,k,a⟩ _
  have l := joint_defect h hg ω a (hp.1 (A.restore (slotUnit i) ⊗ₜ[ℂ] A.restore (slotUnit k)))
  have k₀ := he g hg
  unfold intertwines at k₀
  convert l using 1
  funext t
  simp only [rowComparison,LinearMap.comp_apply,LinearMap.sub_apply,projected_row,
    rotate_window D A hg,jointComparison,LinearMap.pi_apply,k₀,square_tmul]

#print axioms XuGap.NativeSchwartz.jointComparison
#print axioms XuGap.NativeSchwartz.joint_defect
#print axioms XuGap.NativeSchwartz.projected_row
#print axioms XuGap.NativeSchwartz.projected_defects
end XuGap.NativeSchwartz
