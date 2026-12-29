import XuGap.NativeGWActualPairedExist947
import XuGap.NativeActualEucFieldCore947
import XuGap.NativeGWQuantSampleSpan947
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
namespace XuGap.NativeGWActualProjectedSampleCap947
noncomputable section
set_option maxHeartbeats 4000000
set_option synthInstance.maxHeartbeats 2000000
open scoped Matrix BigOperators InnerProductSpace
open XuGap.NativeGWActualPairedKernel947 XuGap.NativeGWQuantSampleSpan947
open XuGap.NativeGWMatrixProjection947 XuGap.NativeActualEucFieldCore947
open XuGap.NativeReflectedGrid947 XuGap.ActualNativeQColor
open XuGap.ActualNativePhysicalSignMatrix XuGap.ActualNativeOccupiedComparison

/-- Literal fixed-site read of the original Euclidean matrix field,
with no site-volume change. -/
def actualSiteRead (n:ℕ) [NeZero n] (x:Grid n):
    Euc (FullIndex n)→ₗ[ℂ] SC where
  toFun z:=(fieldHilbertEuc n).symm z x
  map_add' z w:=by rw [map_add]; rfl
  map_smul' c z:=by rw [map_smul]; rfl

/-- The unscaled actual read of the projected smooth reference is
bounded by the original smooth sample cap plus its same-F reduced
complement point estimate. No Gram or rank hypothesis is used here. -/
theorem actual_projected_sample_point_bound (n:ℕ) [NeZero n]
    (F:Matrix (FullIndex n) (FullIndex n) ℂ)
    (s:Euc (FullIndex n)) (v:kernel n F)
    (C_s C_r C_d:ℝ) (hd0:0≤C_d)
    (hCompl:s-(v:Euc (FullIndex n))∈(kernel n F)ᗮ)
    (hSmooth:∀ x,‖actualSiteRead n x s‖≤C_s*((n:ℝ)⁻¹)^2)
    (hRes:‖Matrix.toEuclideanLin (occupiedHalfOverlap n F) s‖≤C_r*((n:ℝ)⁻¹)^2)
    (hReduced:∀ u∈(kernel n F)ᗮ,∀ x:Grid n,
      ‖actualSiteRead n x u‖≤C_d*‖Matrix.toEuclideanLin (occupiedHalfOverlap n F) u‖)
    (x:Grid n):
    ‖actualSiteRead n x (v:Euc (FullIndex n))‖≤(C_s+C_d*C_r)*((n:ℝ)⁻¹)^2:=by
  let D:=Matrix.toEuclideanLin (occupiedHalfOverlap n F)
  have hk:D (v:Euc (FullIndex n))=0:=LinearMap.mem_ker.mp v.property
  have hdiff:=hReduced (s-(v:Euc (FullIndex n))) hCompl x
  change ‖actualSiteRead n x (s-(v:Euc (FullIndex n)))‖≤C_d*‖D (s-(v:Euc (FullIndex n)))‖ at hdiff
  have hDsub:D (s-(v:Euc (FullIndex n)))=D s:=by rw [map_sub,hk,sub_zero]
  rw [hDsub] at hdiff
  have heq:actualSiteRead n x (v:Euc (FullIndex n))=
      actualSiteRead n x s-actualSiteRead n x (s-(v:Euc (FullIndex n))) :=by
    rw [map_sub,sub_sub_cancel]
  rw [heq]
  refine (norm_sub_le _ _).trans ?_
  calc
    _≤C_s*((n:ℝ)⁻¹)^2+C_d*(C_r*((n:ℝ)⁻¹)^2):=
      add_le_add (hSmooth x) (hdiff.trans (mul_le_mul_of_nonneg_left hRes hd0))
    _=(C_s+C_d*C_r)*((n:ℝ)⁻¹)^2:=by ring

/-- Same-F original sharp cap from the four actual projected smooth
reference samples and actual reduced E-perp row estimate. The reference
sample point cap, actual half-overlap residual, actual projection
relation, projected Gram and reduced point evaluation are precisely
the named Band(3),(6)-(8) source estimates; no arbitrary kernel point
cap or smoothly fitted perturbed frame is assumed. A fixed factor 16
from the checked quantitative Gram donor is absorbed before the margin
and profile roster are chosen. -/
theorem actual_kernel_cap_from_projected_samples (n:ℕ) [NeZero n]
    (F:Matrix (FullIndex n) (FullIndex n) ℂ)
    (hrank:Module.finrank ℂ (kernel n F)=4)
    (s:Fin 4→Euc (FullIndex n)) (v:Fin 4→kernel n F)
    (C_s C_r C_d ε:ℝ) (hs0:0≤C_s) (hr0:0≤C_r) (hd0:0≤C_d)
    (hε:0≤ε) (hε1:ε≤1) (hsmall:(4:ℝ)*ε≤1/2)
    (hGram:∀ p q,‖(if p=q then (1:ℂ) else 0)-⟪v p,v q⟫_ℂ‖≤ε)
    (hCompl:∀ p,s p-(v p:Euc (FullIndex n))∈(kernel n F)ᗮ)
    (hSmooth:∀ p x,‖actualSiteRead n x (s p)‖≤C_s*((n:ℝ)⁻¹)^2)
    (hRes:∀ p,‖Matrix.toEuclideanLin (occupiedHalfOverlap n F) (s p)‖≤C_r*((n:ℝ)⁻¹)^2)
    (hReduced:∀ u∈(kernel n F)ᗮ,∀ x:Grid n,
      ‖actualSiteRead n x u‖≤C_d*‖Matrix.toEuclideanLin (occupiedHalfOverlap n F) u‖):
    ∀ z∈kernel n F,‖z‖=1→∀ x:Grid n,
      ‖(fieldHilbertEuc n).symm z x‖≤(16*(C_s+C_d*C_r))*((n:ℝ)⁻¹)^2:=by
  letI : InnerProductSpace ℂ (Euc (FullIndex n)) := PiLp.innerProductSpace (fun _ : FullIndex n => ℂ)
  letI : InnerProductSpace ℂ (kernel n F) := Submodule.innerProductSpace (kernel n F)
  letI : InnerProductSpace ℂ XuGap.MagneticSpin947.Spin := PiLp.innerProductSpace (fun _ : Fin 4 => ℂ)
  letI : InnerProductSpace ℂ SC := PiLp.innerProductSpace (fun _ : Fin 3 => XuGap.MagneticSpin947.Spin)
  let a:=(C_s+C_d*C_r)*((n:ℝ)⁻¹)^2
  have ha:0≤a:=by dsimp [a]; positivity
  have hv (p:Fin 4) (x:Grid n):‖actualSiteRead n x (v p:Euc (FullIndex n))‖≤a:=
    actual_projected_sample_point_bound n F (s p) (v p) C_s C_r C_d hd0
      (hCompl p) (hSmooth p) (hRes p) hReduced x
  intro z hz hnorm x
  obtain ⟨L,hL,hBound⟩:=quantitativeGram_chiral_span (kernel n F) v
    (actualSiteRead n x) ε a hε hε1 ha (by simpa using hsmall) hGram (fun p=>hv p x)
  have hdim:Module.finrank ℂ L=Module.finrank ℂ (kernel n F):=by
    rw [hrank]
    simpa using hL
  have htop:L=⊤:=Submodule.eq_top_of_finrank_eq hdim
  let zK:kernel n F:=⟨z,hz⟩
  have hzK:zK∈L:=by rw [htop];exact Submodule.mem_top
  have h:=hBound zK hzK
  change ‖actualSiteRead n x z‖≤(4*(Fintype.card (Fin 4):ℝ)*a)*‖zK‖ at h
  have hzN:‖zK‖=1:=hnorm
  rw [hzN,mul_one] at h
  change ‖(fieldHilbertEuc n).symm z x‖≤_
  refine h.trans_eq ?_
  simp only [Fintype.card_fin,Nat.cast_ofNat]
  dsimp [a]
  ring
end
end XuGap.NativeGWActualProjectedSampleCap947
#print axioms XuGap.NativeGWActualProjectedSampleCap947.actual_projected_sample_point_bound
#print axioms XuGap.NativeGWActualProjectedSampleCap947.actual_kernel_cap_from_projected_samples
