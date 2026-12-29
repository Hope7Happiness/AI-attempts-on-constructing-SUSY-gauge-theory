import XuGap.NativePairBand7WeightedRead947
import XuGap.NativePairActualBasisChange947
namespace XuGap.NativePairBand7ActualSampleRead947
noncomputable section
set_option maxHeartbeats 4000000
set_option synthInstance.maxHeartbeats 2000000
open scoped Matrix BigOperators InnerProductSpace
open XuGap.NativePairBand7WeightedRead947 XuGap.NativePairActualBasisChange947
open XuGap.NativePairComplexTrace947
open XuGap.NativePairSiteGram947 XuGap.NativeGWFieldAntiunitary947
open XuGap.NativeGWActualPairedKernel947 XuGap.NativeGWActualAntiunitary947
open XuGap.NativeActualEucFieldCore947 XuGap.NativeGWMatrixProjection947
open XuGap.NativeReflectedGrid947 XuGap.ActualNativeQColor
open XuGap.ActualNativePhysicalSignMatrix XuGap.ActualU2QuaternionicBasis

def actualFieldSlots {n:ℕ} [NeZero n] (u v:Field (Grid n) SC):Fin 4→Field (Grid n) SC:=
  ![u,fieldJ u,v,fieldJ v]

theorem actualFieldSlots_euc {n:ℕ} [NeZero n] (u v:Field (Grid n) SC) (i:Fin 4):
    fieldHilbertEuc n (actualFieldSlots u v i)=actualBasisSlots n u v i:=by
  fin_cases i <;> simp [actualFieldSlots,actualBasisSlots,nativeJ_field]

theorem actualFieldSlots_norm {n:ℕ} [NeZero n]
    (F:Matrix (FullIndex n) (FullIndex n) ℂ)
    (u v:Field (Grid n) SC)
    (hp:GoodPairs (@nativeJ n _) (kernel n F)
      [(fieldHilbertEuc n u,-nativeJ (fieldHilbertEuc n u)),
       (fieldHilbertEuc n v,-nativeJ (fieldHilbertEuc n v))]) (i:Fin 4):
    ‖actualFieldSlots u v i‖=1:=by
  letI : InnerProductSpace ℂ (Euc (FullIndex n)) :=
    PiLp.innerProductSpace (fun _ : FullIndex n => ℂ)
  obtain ⟨horth,_⟩:=actualBasisSlots_orthonormal_span n F u v hp
  have he:⟪actualBasisSlots n u v i,actualBasisSlots n u v i⟫_ℂ=1:=by
    simpa using (orthonormal_iff_ite.mp horth i i)
  have hc:=congrArg Complex.re he
  change RCLike.re ⟪actualBasisSlots n u v i,actualBasisSlots n u v i⟫_ℂ=Complex.re 1 at hc
  rw [←norm_sq_eq_re_inner,Complex.one_re] at hc
  rw [←(fieldHilbertEuc n).norm_map,actualFieldSlots_euc]
  exact (sq_eq_sq₀ (norm_nonneg _) zero_le_one).mp (by simpa using hc)

theorem actual_weighted_entry {n:ℕ} [NeZero n]
    (u v:Field (Grid n) SC) (f:Grid n→ℂ) (i j:Fin 4):
    weightedSiteGram u v f i j=
      ∑ x,f x*⟪actualFieldSlots u v i x,actualFieldSlots u v j x⟫_ℂ:=by
  have hs(k:Fin 4)(x:Grid n):actualFieldSlots u v k x=pairedSlots (u x) (v x) k:=by
    fin_cases k <;> rfl
  simp only [weightedSiteGram,Matrix.sum_apply,Matrix.smul_apply,siteGram,hs,smul_eq_mul]

/-- Literal finite sampled Band7 continuum compression donor. S is
the fixed scaled smooth reference sampled at the actual sites;
the displayed Riemann bound is on its same unscaled sum. The actual
orthonormal paired projection supplies norm one, not an additional cap. -/
theorem actual_band7_sample_read {n:ℕ} [NeZero n]
    (F:Matrix (FullIndex n) (FullIndex n) ℂ)
    (u v:Field (Grid n) SC)
    (hp:GoodPairs (@nativeJ n _) (kernel n F)
      [(fieldHilbertEuc n u,-nativeJ (fieldHilbertEuc n u)),
       (fieldHilbertEuc n v,-nativeJ (fieldHilbertEuc n v))])
    (S:Fin 4→Field (Grid n) SC) (f:Grid n→ℂ)
    (H:Matrix (Fin 4) (Fin 4) ℂ) (B M δs δr:ℝ)
    (hB:0≤B) (hf:∀ x,‖f x‖≤B)
    (hNorm:∀ i,‖S i‖≤M)
    (hSample:∀ i,‖actualFieldSlots u v i-S i‖≤δs)
    (hRiemann:∀ i j,‖(∑ x,f x*⟪S i x,S j x⟫_ℂ)-H i j‖≤δr):
    (∀ i j,‖weightedSiteGram u v f i j-H i j‖≤B*(δs+M*δs)+δr) ∧
    (∀ i j,‖weightedSiteGram u v f i j‖≤B):=by
  have hPos:0≤M:=(norm_nonneg (S 0)).trans (hNorm 0)
  have hUnit(i:Fin 4):‖actualFieldSlots u v i‖=1:=actualFieldSlots_norm F u v hp i
  constructor
  · intro i j
    rw [actual_weighted_entry]
    let A:=∑ x,f x*⟪actualFieldSlots u v i x,actualFieldSlots u v j x⟫_ℂ
    let C:=∑ x,f x*⟪S i x,S j x⟫_ℂ
    change ‖A-H i j‖≤_
    calc
      _≤‖A-C‖+‖C-H i j‖:=by
        have hh:A-H i j=(A-C)+(C-H i j):=by ring
        rw [hh]; exact norm_add_le _ _
      _≤B*(‖actualFieldSlots u v i-S i‖*‖actualFieldSlots u v j‖+
          ‖S i‖*‖actualFieldSlots u v j-S j‖)+δr:=
        add_le_add (siteWeighted_error f _ _ _ _ B hB hf) (hRiemann i j)
      _≤_:=by
        rw [hUnit j,mul_one]
        apply add_le_add_right
        apply mul_le_mul_of_nonneg_left _ hB
        exact add_le_add (hSample i)
          (mul_le_mul (hNorm i) (hSample j) (norm_nonneg _) hPos)
  · intro i j
    rw [actual_weighted_entry,←siteMul_inner]
    calc
      _≤‖actualFieldSlots u v i‖*‖siteMul f (actualFieldSlots u v j)‖:=norm_inner_le_norm _ _
      _≤‖actualFieldSlots u v i‖*(B*‖actualFieldSlots u v j‖):=
        mul_le_mul_of_nonneg_left (siteMul_norm f _ B hB hf) (norm_nonneg _)
      _=B:=by rw [hUnit i,hUnit j,mul_one,one_mul]

end
end XuGap.NativePairBand7ActualSampleRead947
#print axioms XuGap.NativePairBand7ActualSampleRead947.actualFieldSlots_euc
#print axioms XuGap.NativePairBand7ActualSampleRead947.actualFieldSlots_norm
#print axioms XuGap.NativePairBand7ActualSampleRead947.actual_weighted_entry
#print axioms XuGap.NativePairBand7ActualSampleRead947.actual_band7_sample_read
