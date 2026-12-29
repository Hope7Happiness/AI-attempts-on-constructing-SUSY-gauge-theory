import XuGap.ActualOriginalReflectedDetector851
import XuGap.ActualOriginalSpectatorParityExtend851

noncomputable section
open Set Filter Topology
open scoped Classical
namespace XuGap.NativeOriginalSpectatorSupports947
open NativeOriginalSpectatorWord947 NativeOriginalSpectatorRead947
variable {V:Type} [AddCommGroup V] [Module ℂ V] {sign:Module.End ℂ V}
local notation "ad" => admitted actualProfileSupport
local notation "G" => Word ad (sign:=sign)
local notation "ρ" => wordRadius ad (radius actualProfileSupport)

def primaryOriginalSeparated (g:G) (x:SitePair) : Prop :=
  x.1 ≠ x.2 ∧ ∀ k:Fin g.length,
      x.1 ∉ actualProfileSupport (g.atoms k).test ∧ x.2 ∉ actualProfileSupport (g.atoms k).test

theorem actualOriginalReflectedRead_separated (g:G) (x:SitePair)
    (hx:separatedAt (ρ g) x) :
    primaryOriginalSeparated (actualOriginalReflectedWord g) (actualOriginalWickSite x) := by
  have hv := physical_separated actualProfileSupport g.safe x hx
  refine ⟨?_,fun k=>⟨?_,?_⟩⟩
  · rw [actualOriginalWickSite_read]
    exact fun h=>hv.1 (actualOriginalWickReflection.injective h)
  all_goals
    intro h
    change actualOriginalWickReflection _ ∈ actualProfileSupport
      (actualProfilePullback actualOriginalWickReflection (g.atoms k).test) at h
    rw [actualProfilePullback_support] at h
    change actualOriginalWickReflection (actualOriginalWickReflection _) ∈ actualProfileSupport (g.atoms k).test at h
    rw [actualOriginalWickReflection_invol] at h
  · exact (hv.2 k).1 h
  · exact (hv.2 k).2 h

def actualOriginalReflectedTwo (two:G→SitePair→PairValue V):G→SitePair→PairValue V :=
  fun g x=>two (actualOriginalReflectedWord g) (actualOriginalWickSite x)

variable (two:Word (admitted actualProfileSupport) (sign:=sign)→SitePair→PairValue V)
theorem actualOriginalReflectedTwo_smooth
    (smooth:∀ g x,primaryOriginalSeparated g x→∀ a b,
      DifferentiableAt ℝ (fun y=>two g y a b) x) :
    ∀ g x,separatedAt (ρ g) x→∀ a b,
      DifferentiableAt ℝ (fun y=>actualOriginalReflectedTwo two g y a b) x := by
  intro g x hx a b
  exact (smooth _ _ (actualOriginalReflectedRead_separated g x hx) a b).comp x
    actualOriginalWickSite.differentiableAt

variable (der:Fin 4→Module.End ℂ V)
theorem actualOriginalReflectedTwo_position
    (smooth:∀ g x,primaryOriginalSeparated g x→∀ a b,
      DifferentiableAt ℝ (fun y=>two g y a b) x)
    (position:∀ g x,primaryOriginalSeparated g x→∀ a b j,
      fderiv ℝ (fun y=>two g y a b) x (euclidAxis j,0)=
        (if j=0 then Complex.I else 1)*two g x (der j a) b ∧
      fderiv ℝ (fun y=>two g y a b) x (0,euclidAxis j)=
        (if j=0 then Complex.I else 1)*two g x a (der j b)) :
    ∀ g x,separatedAt (ρ g) x→∀ a b j,
      fderiv ℝ (fun y=>actualOriginalReflectedTwo two g y a b) x (euclidAxis j,0)=
        wickPhase j*actualOriginalReflectedTwo two g x (der j a) b ∧
      fderiv ℝ (fun y=>actualOriginalReflectedTwo two g y a b) x (0,euclidAxis j)=
        wickPhase j*actualOriginalReflectedTwo two g x a (der j b) := by
  intro g x hx a b j
  let h := actualOriginalReflectedRead_separated g x hx
  obtain ⟨l,r⟩:=position _ _ h a b j
  exact actualOriginalWickSite_derivative _ x (smooth _ _ h a b) j _ _ l r

#print axioms XuGap.NativeOriginalSpectatorSupports947.actualOriginalReflectedRead_separated
#print axioms XuGap.NativeOriginalSpectatorSupports947.actualOriginalReflectedTwo_smooth
#print axioms XuGap.NativeOriginalSpectatorSupports947.actualOriginalReflectedTwo_position
end XuGap.NativeOriginalSpectatorSupports947
