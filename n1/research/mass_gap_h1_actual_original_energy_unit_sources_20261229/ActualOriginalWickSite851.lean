import XuGap.ActualOriginalWickReflection851
import XuGap.SiteData

/-! Same primary separated point function, evaluated after reflection
of both sites. Its ordinary +i time derivative yields the required
formal -i Wick phase by the chain rule. -/
noncomputable section
open Filter Topology
open scoped ComplexConjugate InnerProductSpace
namespace XuGap
local notation "Jr" => actualOriginalWickReflection.toContinuousLinearEquiv.toContinuousLinearMap

def actualOriginalWickSite : SitePair→L[ℝ]SitePair :=
  (Jr).prodMap (Jr)

theorem actualOriginalWickSite_read (x:SitePair):
    actualOriginalWickSite x=(actualOriginalWickReflection x.1,actualOriginalWickReflection x.2):=rfl

theorem actualOriginalWickSite_axis_left (j:Fin 4):
    actualOriginalWickSite (euclidAxis j,0)=
      (if j=0 then (-1:ℝ) else 1) • (euclidAxis j,0) := by
  by_cases h:j=0 <;> simp [actualOriginalWickSite_read,actualOriginalWickReflection_axis,h]

theorem actualOriginalWickSite_axis_right (j:Fin 4):
    actualOriginalWickSite (0,euclidAxis j)=
      (if j=0 then (-1:ℝ) else 1) • (0,euclidAxis j) := by
  by_cases h:j=0 <;> simp [actualOriginalWickSite_read,actualOriginalWickReflection_axis,h]

theorem actualOriginalWickSite_spatial (x:SitePair) (hx:x.1 0=0) (hy:x.2 0=0):
    actualOriginalWickSite x=x := by
  rw [actualOriginalWickSite_read,actualOriginalWickReflection_spatial _ hx,
    actualOriginalWickReflection_spatial _ hy]

theorem actualOriginalWickSite_separated (ρ:ℝ) (x:SitePair):
    separatedAt ρ (actualOriginalWickSite x) ↔ separatedAt ρ x := by
  rw [actualOriginalWickSite_read]
  unfold separatedAt
  simp only [Prod.norm_def,LinearIsometryEquiv.norm_map,
    actualOriginalWickReflection.injective.eq_iff]
  exact and_congr_right (fun _=>not_congr actualOriginalWickReflection.injective.eq_iff)

variable (f:SitePair→ℂ) (x:SitePair)
  (hf:DifferentiableAt ℝ f (actualOriginalWickSite x))
  (j:Fin 4) (a b:ℂ)

include hf in
theorem actualOriginalWickSite_derivative
    (hL:fderiv ℝ f (actualOriginalWickSite x) (euclidAxis j,0)=
      (if j=0 then Complex.I else 1)*a)
    (hR:fderiv ℝ f (actualOriginalWickSite x) (0,euclidAxis j)=
      (if j=0 then Complex.I else 1)*b) :
    fderiv ℝ (f ∘ actualOriginalWickSite) x (euclidAxis j,0)=wickPhase j*a ∧
    fderiv ℝ (f ∘ actualOriginalWickSite) x (0,euclidAxis j)=wickPhase j*b := by
  have HD := hf.hasFDerivAt.comp x actualOriginalWickSite.hasFDerivAt
  rw [HD.fderiv]
  simp only [ContinuousLinearMap.comp_apply,actualOriginalWickSite_axis_left,actualOriginalWickSite_axis_right,map_smul,hL,hR]
  constructor <;> (rw [Complex.real_smul,← mul_assoc]; by_cases h:j=0 <;> simp [wickPhase,h])

#print axioms XuGap.actualOriginalWickSite
#print axioms XuGap.actualOriginalWickSite_axis_left
#print axioms XuGap.actualOriginalWickSite_axis_right
#print axioms XuGap.actualOriginalWickSite_spatial
#print axioms XuGap.actualOriginalWickSite_separated
#print axioms XuGap.actualOriginalWickSite_derivative
end XuGap
