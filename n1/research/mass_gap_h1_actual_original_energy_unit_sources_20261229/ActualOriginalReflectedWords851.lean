import XuGap.ActualOriginalCompactRotation944
import XuGap.ActualOriginalWickSite851

/-! Reflect every original compact exterior profile by the same
Wick coordinate isometry used for the central sites; no change of
the actual field labels, order, or parity. -/
noncomputable section
open Set
open scoped Classical
namespace XuGap.NativeOriginalSpectatorSupports947
open NativeOriginalSpectatorWord947
variable {V:Type} [AddCommGroup V] [Module ℂ V] {sign:Module.End ℂ V}
local notation "ad" => admitted actualProfileSupport

def actualOriginalReflectedWord (g:Word ad (sign:=sign)) : Word ad (sign:=sign) :=
  actualCompactRotatedWord actualOriginalWickReflection (LinearMap.id)
    (fun _=>rfl) g

theorem actualOriginalReflectedWord_length (g:Word ad (sign:=sign)):
    (actualOriginalReflectedWord g).length=g.length:=rfl

theorem actualOriginalReflectedWord_parity (g:Word ad (sign:=sign)) (k:Fin g.length):
    ((actualOriginalReflectedWord g).atoms k).parity=(g.atoms k).parity:=rfl

theorem actualOriginalReflectedWord_label (g:Word ad (sign:=sign)) (k:Fin g.length):
    ((actualOriginalReflectedWord g).atoms k).label=(g.atoms k).label:=rfl

theorem actualOriginalReflectedWord_margin (g:Word ad (sign:=sign)) {ρ:ℝ}
    (hr:∀ k z,z∈actualProfileSupport (g.atoms k).test→ρ≤‖z‖):
    ∀ k z,z∈actualProfileSupport ((actualOriginalReflectedWord g).atoms k).test→ρ≤‖z‖ :=
  actualProfilePullback_margin actualOriginalWickReflection (fun k => (g.atoms k).test) hr

theorem actualOriginalReflectedWord_parityCount (g:Word ad (sign:=sign)):
    parityCount ad (actualOriginalReflectedWord g)=parityCount ad g:=rfl

theorem actualOriginalReflectedWord_prefixCount (g:Word ad (sign:=sign)) (k:Fin g.length):
    prefixCount ad (actualOriginalReflectedWord g) k=prefixCount ad g k:=rfl

theorem actualOriginalReflectedWord_variation
    (q:Module.End ℂ V) (hOdd:∀ v,sign (q v)= -q (sign v))
    (g:Word ad (sign:=sign)) (j:Fin g.length):
    actualOriginalReflectedWord (variationWord ad q hOdd g j)=
      variationWord ad q hOdd (actualOriginalReflectedWord g) j := by
  cases g with
  | mk n a h =>
    unfold actualOriginalReflectedWord actualCompactRotatedWord variationWord
    congr 1
    funext k
    by_cases e:k=j <;> simp [actualOriginalReflectedWord,actualCompactRotatedWord,
      variationWord,variationAtom,e]

#print axioms XuGap.NativeOriginalSpectatorSupports947.actualOriginalReflectedWord_margin
#print axioms XuGap.NativeOriginalSpectatorSupports947.actualOriginalReflectedWord_parityCount
#print axioms XuGap.NativeOriginalSpectatorSupports947.actualOriginalReflectedWord_prefixCount
#print axioms XuGap.NativeOriginalSpectatorSupports947.actualOriginalReflectedWord_variation
end XuGap.NativeOriginalSpectatorSupports947
