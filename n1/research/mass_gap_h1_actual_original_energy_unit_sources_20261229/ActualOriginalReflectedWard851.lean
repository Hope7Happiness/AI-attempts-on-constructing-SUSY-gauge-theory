import XuGap.ActualOriginalReflectedRead851

/-! The primary homogeneous zero Ward evaluates the exact ordered
common word, including the central fields last. Solving the Ward and
reflecting profiles/coordinates yields the formal signed move, without
a separate choice of symmetry action or probe. -/
noncomputable section
open Set Filter Topology
open scoped Classical
namespace XuGap.NativeOriginalSpectatorSupports947
open NativeOriginalSpectatorWord947 NativeOriginalSpectatorRead947
variable {V:Type} [AddCommGroup V] [Module ℂ V] {sign:Module.End ℂ V}
  (hSign:∀ v,sign (sign v)=v)
  (q:Module.End ℂ V) (hOdd:∀ v,sign (q v)= -q (sign v))
local notation "ad" => admitted actualProfileSupport
local notation "G" => Word ad (sign:=sign)
local notation "ρ" => wordRadius ad (radius actualProfileSupport)
variable (one:Word (admitted actualProfileSupport) (sign:=sign)→V→ₗ[ℂ]ℂ)
  (two:Word (admitted actualProfileSupport) (sign:=sign)→SitePair→PairValue V)

include hSign in
theorem actualOriginalReflectedWard_one
    (hom:∀ g (p:Bool) v,sign v=(if p then -v else v)→
      originalOneWardResidual sign ad q hOdd one g v=0)
    (g:G) (v:V):
    actualOriginalReflectedOne one g (q v)=
      ∑ j:Fin g.length,(-(-1:ℂ)^(parityCount ad g+prefixCount ad g j))*
        actualOriginalReflectedOne one (variationWord ad q hOdd g j) v := by
  let h:=actualOriginalReflectedWord g
  have z := originalOneWard_extend sign hSign ad q hOdd one h (hom h) v
  have w := originalSpectatorWard_one ad q hOdd one h v (by
    simpa only [originalOneWardResidual,LinearMap.add_apply,LinearMap.sum_apply,
      LinearMap.smul_apply,LinearMap.comp_apply,smul_eq_mul] using z)
  simpa only [h,actualOriginalReflectedWord_variation,actualOriginalReflectedWord_parityCount,
    actualOriginalReflectedWord_prefixCount,actualOriginalReflectedOne] using w

include hSign in
theorem actualOriginalReflectedWard_two
    (hom:∀ g x,primaryOriginalSeparated g x→∀ (p t:Bool) v w,
      sign v=(if p then -v else v)→sign w=(if t then -w else w)→
      originalTwoWardResidual sign ad q hOdd two g x v w=0)
    (g:G) (x:SitePair) (hx:separatedAt (ρ g) x) (v w:V):
    (∑ j:Fin g.length,(-(-1:ℂ)^(parityCount ad g+prefixCount ad g j))*
        actualOriginalReflectedTwo two (variationWord ad q hOdd g j) x v w)=
      actualOriginalReflectedTwo two g x (q v) w+
        actualOriginalReflectedTwo two g x (sign v) (q w) := by
  let h:=actualOriginalReflectedWord g
  let y:=actualOriginalWickSite x
  have z := originalTwoWard_extend sign hSign ad q hOdd two h y
      (hom h y (actualOriginalReflectedRead_separated g x hx)) v w
  have a := originalSpectatorWard_two ad q hOdd two h y v w (by
    simpa only [originalTwoWardResidual,LinearMap.add_apply,LinearMap.sum_apply,
      LinearMap.smul_apply,LinearMap.comp_apply,LinearMap.flip_apply,smul_eq_mul] using z)
  simpa only [h,y,actualOriginalReflectedWord_variation,actualOriginalReflectedWord_parityCount,
    actualOriginalReflectedWord_prefixCount,actualOriginalReflectedTwo] using a

#print axioms XuGap.NativeOriginalSpectatorSupports947.actualOriginalReflectedWard_one
#print axioms XuGap.NativeOriginalSpectatorSupports947.actualOriginalReflectedWard_two
end XuGap.NativeOriginalSpectatorSupports947
