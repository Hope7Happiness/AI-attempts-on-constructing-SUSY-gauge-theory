import D4Bridge.WordEnergy

/-! Insert both parity components of the given chart. Compact tests identify the linear insertion with the original labels on homogeneous fields. -/
noncomputable section
open MeasureTheory Filter Topology Set
open scoped InnerProductSpace ComplexConjugate ENNReal Classical
namespace XuGap.NativeSchwartz

set_option maxHeartbeats 600000

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    {Λ ι : Type} [Group Λ] [TopologicalSpace Λ] {J : JointSpectrum H}
    {Z : ContinuumSector J Λ ι}
variable {V τ : Type} [AddCommGroup V] [Module ℂ V]
    {F : PointMultiplet Z.fields.susy V τ} {C : MultipletChart Z F} {s l : V}

variable {a w : V} {p q : Bool} {x y : Spatial}

def siteInsertion (C : MultipletChart Z F) (x : Spatial) (f : SpaceTest) :
    V →ₗ[ℂ] Module.End ℂ J.resolution.smooth :=
  let T := J.shiftSymmetry ((physicalUnit:ℝ)⁻¹ • spaceVector x)
  T.V.conj.toLinearMap.comp (C.readTest false f + C.readTest true f)

theorem site_insertion (C : MultipletChart Z F) (x : Spatial)
    (b : ContDiffBump (0:Momentum)) (hs : SingleParity F p s) :
    siteInsertion C x (spacetimeBump b) s =
      ((Z.fields.smear (C.label p s) (spacetimeBump b)).placed physicalUnit x).act := by
  let f := spacetimeBump b
  have hc : C.readTest p f s = (Z.fields.smear (C.label p s) f).act :=
    C.sample f (spacetimeBump_compact b) p s
  have hz : C.readTest (!p) f s = 0 := by
    rw [MultipletChart.readTest,LinearMap.add_apply,LinearMap.smul_apply,
      hs,hs,smul_zero,add_zero]
  have eq : (C.readTest false f + C.readTest true f) s = (Z.fields.smear (C.label p s) f).act := by
    rw [LinearMap.add_apply,← hc]
    cases p <;> simp only [Bool.not_true,Bool.not_false] at hz
    · rw [hz,add_zero]
    rw [hz,zero_add]
  unfold siteInsertion
  rw [LinearMap.comp_apply]
  unfold f at eq
  rw [eq]
  rfl

def insertedProduct (C : MultipletChart Z F) (x y : Spatial) (f : SpaceTest)
    (u v : J.resolution.smooth) : V →ₗ[ℂ] V →ₗ[ℂ] ℂ :=
  LinearMap.mk₂ ℂ (fun a w => ⟪(u : H),(siteInsertion C x f a (siteInsertion C y f w v) : H)⟫_ℂ)
    (by intro a b w; simp only [map_add,LinearMap.add_apply,Submodule.coe_add,inner_add_right])
    (by intro c a w; simp only [map_smul,LinearMap.smul_apply,Submodule.coe_smul,
          inner_smul_right,smul_eq_mul])
    (by intro a b w; simp only [map_add,LinearMap.add_apply,Submodule.coe_add,inner_add_right])
    (by intro c a w; simp only [map_smul,LinearMap.smul_apply,Submodule.coe_smul,
          inner_smul_right,smul_eq_mul])

#print axioms XuGap.NativeSchwartz.siteInsertion
#print axioms XuGap.NativeSchwartz.site_insertion
#print axioms XuGap.NativeSchwartz.insertedProduct
end XuGap.NativeSchwartz
