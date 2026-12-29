import XuGap.ActualLorentzActionFromPoincare
noncomputable section
open MeasureTheory Filter Topology
open scoped InnerProductSpace
namespace XuGap
variable {H L:Type*} [NormedAddCommGroup H] [InnerProductSpace ℂ H]
  [Group L] [TopologicalSpace L] (S:JointSpectrum H)

/-- The raw group data on the very same reconstructed spectral fiber.
The only spectral covariance in this original source is translation
character covariance. The all-symbol implementer is constructed. -/
structure ActualOriginalPoincareFiber where
  W:L→H≃ₗᵢ[ℂ]H
  G:L→FourMomentum→L[ℝ]FourMomentum
  P:L→Momentum≃ₗ[ℝ]Momentum
  strong:∀ x:H,Continuous (fun a=>W a x)
  one:∀ x:H,W 1 x=x
  prod:∀ a b x,W (a*b) x=W a (W b x)
  dual:∀ a x p,translationWave (splitPosition (P a x)) (G a p)=
    translationWave (splitPosition x) p
  covariance:∀ a x v,S.U (splitPosition (P a x)) (W a v)=W a (S.U (splitPosition x) v)
  cone:∀ a p,‖p.2‖≤p.1→‖(G a p).2‖≤(G a p).1
  mass:∀ a p,(G a p).1^2-‖(G a p).2‖^2=p.1^2-‖p.2‖^2
  GOne:∀ p,G 1 p=p
  GMul:∀ a b p,G (a*b) p=G a (G b p)
  rotation:∀ R:Spatial≃ₗᵢ[ℝ]Spatial,R.toLinearEquiv.det=1→
    ∃ a,(G a:FourMomentum→FourMomentum)=spatialTurn R
  boost:∀ n:Spatial,‖n‖=1→∀ u:ℝ,0<u→
    ∃ a,(G a:FourMomentum→FourMomentum)=rapidityMap n u

variable {S} (T:ActualOriginalPoincareFiber (L:=L) S)
def ActualOriginalPoincareFiber.action:LorentzAction S L:=
  actualLorentzAction_of_Poincare S T.W T.G T.P T.strong T.one T.prod T.dual T.covariance
    T.cone T.mass T.GOne T.GMul T.rotation T.boost

theorem ActualOriginalPoincareFiber.sameW (g:L): (T.action.motion g).W=T.W g:=rfl
theorem ActualOriginalPoincareFiber.sameG (g:L): T.action.momentum g=T.G g:=rfl
theorem ActualOriginalPoincareFiber.sameP (g:L): T.action.position g=T.P g:=rfl
#print axioms XuGap.ActualOriginalPoincareFiber.sameW
#print axioms XuGap.ActualOriginalPoincareFiber.sameG
#print axioms XuGap.ActualOriginalPoincareFiber.sameP
end XuGap
