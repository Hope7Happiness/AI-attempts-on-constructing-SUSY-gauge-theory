import XuGap.ActualOriginalReflectedWords851

noncomputable section
open Set
open scoped Classical SchwartzMap
namespace XuGap.NativeOriginalSpectatorSupports947
open NativeOriginalSpectatorWord947
variable {V:Type} [AddCommGroup V] [Module ℂ V] {sign:Module.End ℂ V}
local notation "ad" => admitted actualProfileSupport

theorem actualOriginalProfileReflection_invol (f:SpaceTest):
    actualProfilePullback actualOriginalWickReflection
      (actualProfilePullback actualOriginalWickReflection f)=f := by
  ext x
  change f (actualOriginalWickReflection (actualOriginalWickReflection x))=f x
  rw [actualOriginalWickReflection_invol]

theorem actualOriginalReflectedWord_invol (g:Word ad (sign:=sign)):
    actualOriginalReflectedWord (actualOriginalReflectedWord g)=g := by
  cases g with
  | mk n a h=>
    unfold actualOriginalReflectedWord actualCompactRotatedWord
    congr 1
    funext k
    cases hAtom:a k
    simp [actualOriginalProfileReflection_invol,hAtom]

def actualOriginalReflectedOne (one:Word ad (sign:=sign)→V→ₗ[ℂ]ℂ) :
    Word ad (sign:=sign)→V→ₗ[ℂ]ℂ :=
  fun g=> one (actualOriginalReflectedWord g)

theorem actualOriginalReflectedOne_detects (one:Word ad (sign:=sign)→V→ₗ[ℂ]ℂ)
    (detects:∀ v w,(∀ g,one g v=one g w)→v=w) :
    ∀ v w,(∀ g,actualOriginalReflectedOne one g v=actualOriginalReflectedOne one g w)→v=w := by
  intro v w h
  apply detects
  intro g
  simpa [actualOriginalReflectedOne,actualOriginalReflectedWord_invol] using h (actualOriginalReflectedWord g)

#print axioms XuGap.NativeOriginalSpectatorSupports947.actualOriginalProfileReflection_invol
#print axioms XuGap.NativeOriginalSpectatorSupports947.actualOriginalReflectedWord_invol
#print axioms XuGap.NativeOriginalSpectatorSupports947.actualOriginalReflectedOne_detects
end XuGap.NativeOriginalSpectatorSupports947
