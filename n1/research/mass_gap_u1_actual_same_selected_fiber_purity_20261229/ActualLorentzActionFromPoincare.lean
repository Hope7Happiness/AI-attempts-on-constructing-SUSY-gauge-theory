import XuGap.ActualSpectralReadMotion
import XuGap.LorentzDomain
noncomputable section
open MeasureTheory Filter Topology
open scoped InnerProductSpace
namespace XuGap

/-- Every actual continuous linear momentum transformation has a
finite energy Lipschitz constant on the forward cone. -/
theorem actualLinearMomentum_energyBound (g:FourMomentum→L[ℝ]FourMomentum):
    EnergyLipschitz g ‖g‖:=by
  intro p hp
  have hp0:0≤p.1:=(norm_nonneg p.2).trans hp
  have hn:‖p‖=p.1:=by
    rw [Prod.norm_def,Real.norm_of_nonneg hp0,max_eq_left hp]
  calc
    (g p).1≤|(g p).1|:=le_abs_self _
    _=‖(g p).1‖:=(Real.norm_eq_abs _).symm
    _≤‖g p‖:=norm_fst_le _
    _≤‖g‖*‖p‖:=g.le_opNorm _
    _=‖g‖*p.1:=by rw [hn]

variable {H L:Type*} [NormedAddCommGroup H] [InnerProductSpace ℂ H]
  [Group L] [TopologicalSpace L] (S:JointSpectrum H)
  (W:L→H≃ₗᵢ[ℂ]H)
  (G:L→FourMomentum→L[ℝ]FourMomentum)
  (P:L→Momentum≃ₗ[ℝ]Momentum)

/-- Register the original raw physical Lorentz representation from
the same Poincare semidirect-product covariance, with spectral
implementation and energy bounds derived (not separately postulated).
The physical group geometry itself is the original source. -/
def actualLorentzAction_of_Poincare
    (hStrong:∀ x:H,Continuous (fun a=>W a x))
    (hOne:∀ x:H,W 1 x=x)
    (hMul:∀ a b x,W (a*b) x=W a (W b x))
    (hDual:∀ a x p,translationWave (splitPosition (P a x)) (G a p)=
      translationWave (splitPosition x) p)
    (hCov:∀ a x v,S.U (splitPosition (P a x)) (W a v)=W a (S.U (splitPosition x) v))
    (hCone:∀ a p,‖p.2‖≤p.1→‖(G a p).2‖≤(G a p).1)
    (hMass:∀ a p,(G a p).1^2-‖(G a p).2‖^2=p.1^2-‖p.2‖^2)
    (hGOne:∀ p,G 1 p=p)
    (hGMul:∀ a b p,G (a*b) p=G a (G b p))
    (hRot:∀ R:Spatial≃ₗᵢ[ℝ]Spatial,R.toLinearEquiv.det=1→
      ∃ a,(G a:FourMomentum→FourMomentum)=spatialTurn R)
    (hBoost:∀ n:Spatial,‖n‖=1→∀ u:ℝ,0<u→
      ∃ a,(G a:FourMomentum→FourMomentum)=rapidityMap n u):LorentzAction S L where
  momentum a:=G a
  position:=P
  motion a:=actualSpectralMotion_of_Poincare S (G a) (G a).continuous (W a) (P a)
    (hDual a) (hCov a)
  continuous:=hStrong
  one:=hOne
  product:=hMul
  dual:=hDual
  cone:=hCone
  mass:=hMass
  unitMomentum:=hGOne
  productMomentum:=hGMul
  rotation:=hRot
  boost:=hBoost
  bounded a:=⟨‖G a‖,norm_nonneg _,actualLinearMomentum_energyBound (G a)⟩

#print axioms XuGap.actualLinearMomentum_energyBound
#print axioms XuGap.actualLorentzAction_of_Poincare
end XuGap
