import XuGap.NativeOriginalB7PhysicalFit948

noncomputable section
open MeasureTheory Filter Topology Set Metric
open scoped InnerProductSpace ComplexConjugate Classical SchwartzMap FourierTransform
namespace XuGap.NativeSchwartz
open NativeOriginalB7PhysicalAnnulus947
set_option maxHeartbeats 1300000
set_option synthInstance.maxHeartbeats 250000
variable {I V : Type} [AddCommGroup V] [Module ℂ V]
  (A₀ : SiteData I V) (s : ℕ → ℝ) (P₀ : Separated I V)
  (k : ℤ) (h : AnnularShape) (v y : V)
  {N : ℕ} (out : Fin N → V) (c : ℕ → Momentum → Fin N → ℂ)

/-- One fixed actual finite coefficient roster at each off-centre
annular geometry, before varying spectator and radial index. -/
def nativeSeedCoefficient (n : ℕ) (j : Fin N) : ℂ :=
  ((s n : ℂ)^4 * (s n : ℂ)^k) * ∫ x, h.val.val x * c n x j

def nativeSeedValue (n : ℕ) : V :=
  ∑ j, nativeSeedCoefficient s k h c n j • out j

theorem nativeSeedValue_mem (n : ℕ) :
    nativeSeedValue s k h out c n ∈ Submodule.span ℂ (Set.range out) := by
  exact Submodule.sum_mem _ (fun j _=>Submodule.smul_mem _ _ (Submodule.subset_span (mem_range_self j)))

theorem nativeSeedValue_read
    (intC : ∀ n j, Integrable (fun x => h.val.val x * c n x j))
    (n : ℕ) (i : I) :
    P₀.eval i (nativeSeedValue s k h out c n) =
      ((s n : ℂ)^4 * (s n : ℂ)^k) *
        ∫ x, h.val.val x * ∑ j, c n x j * P₀.eval i (out j) := by
  simp only [nativeSeedValue,nativeSeedCoefficient,map_sum,map_smul,smul_eq_mul,
    mul_assoc]
  simp_rw [← Finset.mul_sum]
  congr 1
  simp_rw [Finset.mul_sum]
  rw [integral_finset_sum]
  · rw [Finset.mul_sum]
    apply Finset.sum_congr rfl
    intro j _
    congr 1
    rw [← integral_mul_const]
    simp_rw [mul_assoc]
  · intro j _
    simpa only [mul_assoc] using (intC n j).mul_const (P₀.eval i (out j))

theorem nativeSeedRead
    (n : ℕ) (i : I) (a : siteFits A₀ i (s n)) :
    nativePhysicalRead A₀ s n (familyCutoffJet (fun l => (s l : ℂ)) k h) v y i =
      ((s n : ℂ)^4 * (s n : ℂ)^k) *
        ∫ x, h.val.val x * siteResponse A₀ i (s n) v y x := by
  simp only [nativePhysicalRead_apply,annular_read,familyCutoffJet,familySeed,
    map_smul,LinearMap.smul_apply,Pi.smul_apply,smul_eq_mul,annular_read,shape_read a]
  ring

#print axioms XuGap.NativeSchwartz.nativeSeedValue_mem
#print axioms XuGap.NativeSchwartz.nativeSeedValue_read
#print axioms XuGap.NativeSchwartz.nativeSeedRead
end XuGap.NativeSchwartz
