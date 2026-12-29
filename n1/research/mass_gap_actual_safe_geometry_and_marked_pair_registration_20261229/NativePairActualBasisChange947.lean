import XuGap.NativePairSameSpanBasisChange947
import XuGap.NativeGWFieldJEuc947
import XuGap.NativeGWActualPairedExist947
import XuGap.NativePairComplexTrace947
namespace XuGap.NativePairActualBasisChange947
noncomputable section
set_option maxHeartbeats 4000000
set_option synthInstance.maxHeartbeats 2000000
open scoped Matrix BigOperators InnerProductSpace
open XuGap.NativePairSameSpanBasisChange947 XuGap.NativePairSiteGram947
open XuGap.NativePairComplexTrace947
open XuGap.NativeGWActualPairedKernel947 XuGap.NativeGWActualAntiunitary947
open XuGap.NativeGWFieldAntiunitary947 XuGap.NativeActualEucFieldCore947
open XuGap.NativeGWMatrixProjection947 XuGap.NativeReflectedGrid947
open XuGap.ActualNativeQColor XuGap.ActualNativePhysicalSignMatrix
open XuGap.ActualNativeColorReality XuGap.ActualU2QuaternionicBasis

/-- Positive-partner order of the literal siteGram; GoodPairs uses
negative partners, which only changes the signs of two basis vectors. -/
def actualBasisSlots (n:ℕ) [NeZero n] (u v:PiLp 2 (fun _:Grid n=>SC)):
    Fin 4→Euc (FullIndex n):=
  ![fieldHilbertEuc n u,nativeJ (fieldHilbertEuc n u),
    fieldHilbertEuc n v,nativeJ (fieldHilbertEuc n v)]

theorem actualBasisSlots_orthonormal_span (n:ℕ) [NeZero n]
    (F:Matrix (FullIndex n) (FullIndex n) ℂ)
    (u v:PiLp 2 (fun _:Grid n=>SC))
    (hp:GoodPairs (@nativeJ n _) (kernel n F)
      [(fieldHilbertEuc n u,-nativeJ (fieldHilbertEuc n u)),
       (fieldHilbertEuc n v,-nativeJ (fieldHilbertEuc n v))]):
    Orthonormal ℂ (actualBasisSlots n u v) ∧
      Submodule.span ℂ (Set.range (actualBasisSlots n u v))=kernel n F:=by
  letI : InnerProductSpace ℂ (Euc (FullIndex n)) :=
    PiLp.innerProductSpace (fun _ : FullIndex n => ℂ)
  let a:=fieldHilbertEuc n u
  let b:=fieldHilbertEuc n v
  change GoodPairs (@nativeJ n _) (kernel n F)
    [(a,-nativeJ a),(b,-nativeJ b)] at hp
  have ha:=hp.1 (a,-nativeJ a) (by simp)
  have hb:=hp.1 (b,-nativeJ b) (by simp)
  have hab:= (List.pairwise_cons.mp hp.2.1).1 (b,-nativeJ b) (by simp)
  have hAA:⟪a,a⟫_ℂ=1:=ha.2.2.2.1
  have hJAJA:⟪nativeJ a,nativeJ a⟫_ℂ=1:=by
    simpa only [Prod.fst,Prod.snd,inner_neg_left,inner_neg_right,neg_neg] using ha.2.2.2.2.1
  have hAJA:⟪a,nativeJ a⟫_ℂ=0:=by
    simpa only [Prod.fst,Prod.snd,inner_neg_right,neg_eq_zero] using ha.2.2.2.2.2
  have hBB:⟪b,b⟫_ℂ=1:=hb.2.2.2.1
  have hJBJB:⟪nativeJ b,nativeJ b⟫_ℂ=1:=by
    simpa only [Prod.fst,Prod.snd,inner_neg_left,inner_neg_right,neg_neg] using hb.2.2.2.2.1
  have hBJB:⟪b,nativeJ b⟫_ℂ=0:=by
    simpa only [Prod.fst,Prod.snd,inner_neg_right,neg_eq_zero] using hb.2.2.2.2.2
  have hAB:⟪a,b⟫_ℂ=0:=hab.1
  have hAJB:⟪a,nativeJ b⟫_ℂ=0:=by
    simpa only [Prod.fst,Prod.snd,inner_neg_right,neg_eq_zero] using hab.2.1
  have hJAB:⟪nativeJ a,b⟫_ℂ=0:=by
    simpa only [Prod.fst,Prod.snd,inner_neg_left,neg_eq_zero] using hab.2.2.1
  have hJAJB:⟪nativeJ a,nativeJ b⟫_ℂ=0:=by
    simpa only [Prod.fst,Prod.snd,inner_neg_left,inner_neg_right,neg_neg] using hab.2.2.2
  have hJAA:=inner_eq_zero_symm.mp hAJA
  have hJBB:=inner_eq_zero_symm.mp hBJB
  have hBA:=inner_eq_zero_symm.mp hAB
  have hJBA:=inner_eq_zero_symm.mp hAJB
  have hBJA:=inner_eq_zero_symm.mp hJAB
  have hJBJA:=inner_eq_zero_symm.mp hJAJB
  let w:Fin 4→Euc (FullIndex n):=![a,nativeJ a,b,nativeJ b]
  change Orthonormal ℂ w ∧ Submodule.span ℂ (Set.range w)=kernel n F
  refine ⟨?_,?_⟩
  · apply orthonormal_iff_ite.mpr
    intro i j
    fin_cases i <;> fin_cases j <;>
      simp [w,hAA,hJAJA,hAJA,hBB,hJBJB,hBJB,hAB,
        hAJB,hJAB,hJAJB,hJAA,hJBB,hBA,hJBA,hBJA,hJBJA]
  · have haJ:nativeJ a∈kernel n F:=by
      simpa only [neg_neg] using (kernel n F).neg_mem ha.2.1
    have hbJ:nativeJ b∈kernel n F:=by
      simpa only [neg_neg] using (kernel n F).neg_mem hb.2.1
    apply le_antisymm
    · apply Submodule.span_le.mpr
      rintro _ ⟨i,rfl⟩
      fin_cases i
      · exact ha.1
      · exact haJ
      · exact hb.1
      · exact hbJ
    · rw [←hp.2.2]
      apply Submodule.span_le.mpr
      intro z hz
      have hmem(i:Fin 4):w i∈
        Submodule.span ℂ (Set.range w):=
          Submodule.subset_span ⟨i,rfl⟩
      change z∈pairFlat [(a,-nativeJ a),(b,-nativeJ b)] at hz
      simp [pairFlat] at hz
      rcases hz with rfl|rfl|rfl|rfl
      · exact hmem 0
      · exact (Submodule.span ℂ (Set.range w)).neg_mem (hmem 1)
      · exact hmem 2
      · exact (Submodule.span ℂ (Set.range w)).neg_mem (hmem 3)

def actualBasisSiteRead (n:ℕ) [NeZero n] (x:Grid n):
    Euc (FullIndex n)→ₗ[ℂ] SC where
  toFun z:=(fieldHilbertEuc n).symm z x
  map_add' z w:=by rw [map_add]; rfl
  map_smul' c z:=by rw [map_smul]; rfl

theorem actualBasis_readGram_eq (n:ℕ) [NeZero n]
    (u v:PiLp 2 (fun _:Grid n=>SC)) (x:Grid n):
    readGram (actualBasisSiteRead n x) (actualBasisSlots n u v)=siteGram (u x) (v x):=by
  have h(i:Fin 4):actualBasisSiteRead n x (actualBasisSlots n u v i)=pairedSlots (u x) (v x) i:=by
    fin_cases i <;> simp [actualBasisSiteRead,actualBasisSlots,pairedSlots,nativeJ_field,fieldJ]
  ext i j
  change ⟪actualBasisSiteRead n x (actualBasisSlots n u v i),
    actualBasisSiteRead n x (actualBasisSlots n u v j)⟫_ℂ=_
  rw [h i,h j]
  rfl

/-- Same actual paired kernel, hence one simultaneous unitary change
for EVERY profile; no separate reference frame chosen per profile.
This discharges the exact finite hChange in the original Band7
continuum-to-grid binder using literal GoodPairs common span. -/
theorem actual_goodPairs_weighted_change (n:ℕ) [NeZero n]
    (F:Matrix (FullIndex n) (FullIndex n) ℂ)
    (u0 v0 u v:PiLp 2 (fun _:Grid n=>SC))
    (h0:GoodPairs (@nativeJ n _) (kernel n F)
      [(fieldHilbertEuc n u0,-nativeJ (fieldHilbertEuc n u0)),
       (fieldHilbertEuc n v0,-nativeJ (fieldHilbertEuc n v0))])
    (hp:GoodPairs (@nativeJ n _) (kernel n F)
      [(fieldHilbertEuc n u,-nativeJ (fieldHilbertEuc n u)),
       (fieldHilbertEuc n v,-nativeJ (fieldHilbertEuc n v))]):
    ∃ W:Matrix (Fin 4) (Fin 4) ℂ,W*Wᴴ=1 ∧
      ∀ f:Grid n→ℂ,weightedSiteGram u v f=Wᴴ*weightedSiteGram u0 v0 f*W:=by
  letI : InnerProductSpace ℂ (Euc (FullIndex n)) :=
    PiLp.innerProductSpace (fun _ : FullIndex n => ℂ)
  letI : InnerProductSpace ℂ XuGap.MagneticSpin947.Spin :=
    PiLp.innerProductSpace (fun _ : Fin 4 => ℂ)
  letI : InnerProductSpace ℂ SC :=
    PiLp.innerProductSpace (fun _ : Fin 3 => XuGap.MagneticSpin947.Spin)
  obtain ⟨he0,hs0⟩:=actualBasisSlots_orthonormal_span n F u0 v0 h0
  obtain ⟨he,hs⟩:=actualBasisSlots_orthonormal_span n F u v hp
  obtain ⟨W,hW,hExp⟩:=finite_same_span_basis_change _ _ he0 he (hs0.trans hs.symm)
  refine ⟨W,hW,?_⟩
  intro f
  have hsite (x:Grid n):siteGram (u x) (v x)=Wᴴ*siteGram (u0 x) (v0 x)*W:=by
    rw [←actualBasis_readGram_eq n u v x,←actualBasis_readGram_eq n u0 v0 x]
    exact readGram_conj (actualBasisSiteRead n x) _ _ W hExp
  unfold weightedSiteGram
  rw [Matrix.mul_sum,Finset.sum_mul]
  apply Finset.sum_congr rfl
  intro x _
  rw [hsite,Matrix.mul_smul,Matrix.smul_mul]

end
end XuGap.NativePairActualBasisChange947
#print axioms XuGap.NativePairActualBasisChange947.actualBasisSlots_orthonormal_span
#print axioms XuGap.NativePairActualBasisChange947.actualBasis_readGram_eq
#print axioms XuGap.NativePairActualBasisChange947.actual_goodPairs_weighted_change
