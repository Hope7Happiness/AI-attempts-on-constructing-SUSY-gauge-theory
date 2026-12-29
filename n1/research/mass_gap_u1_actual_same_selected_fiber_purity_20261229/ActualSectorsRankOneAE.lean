import XuGap.ActualSectorsInvariantCut
import Mathlib.Analysis.Normed.Module.FiniteDimension
noncomputable section
open MeasureTheory Filter Topology Set
namespace XuGap
variable {H:Type*} [NormedAddCommGroup H] [InnerProductSpace ℂ H]
  (S:JointSpectrum H)

/-- The fiberwise consequence of original Eq(12) on the actual countable
word sections: the true invariant cut maps their dense linear span
into the closed line of the original normalized vacuum. -/
theorem actualSectorsRankOne_of_denseSpan (Ω:H) (w:ℕ→H)
    (hDense:Dense (↑(Submodule.span ℂ (range w)):Set H))
    (hWord:∀ n,S.cut 0 (w n)∈Submodule.span ℂ ({Ω}:Set H)):
    ∀ v:H,S.cut 0 v∈Submodule.span ℂ ({Ω}:Set H):=by
  have hclosed:IsClosed (↑(Submodule.span ℂ ({Ω}:Set H)):Set H):=
    (Submodule.span ℂ ({Ω}:Set H)).closed_of_finiteDimensional
  have hspan:↑(Submodule.span ℂ (range w))⊆
      (S.cut 0) ⁻¹' (↑(Submodule.span ℂ ({Ω}:Set H)):Set H):=by
    intro v hv
    change S.cut 0 v∈Submodule.span ℂ ({Ω}:Set H)
    induction hv using Submodule.span_induction with
    | mem x hx=>obtain ⟨n,rfl⟩:=hx; exact hWord n
    | zero=>simp
    | add a b _ _ ha hb=>rw [map_add]; exact Submodule.add_mem _ ha hb
    | smul c a _ ha=>rw [map_smul]; exact Submodule.smul_mem _ _ ha
  intro v
  exact closure_minimal hspan (hclosed.preimage (S.cut 0).continuous) (hDense v)

variable {I:Type*} [MeasurableSpace I] (μ:Measure I)
  (Hf:I→Type*) [∀ l,NormedAddCommGroup (Hf l)] [∀ l,InnerProductSpace ℂ (Hf l)]
  (Sf:∀ l,JointSpectrum (Hf l))
  (Ωf:∀ l,Hf l) (wf:∀ l,ℕ→Hf l)

/-- The original common Eq12 scalar coefficients are decomposed along
the SAME measure as the actual countable total word sections. Only
countably many exceptional sets are removed, BEFORE arbitrary vectors. -/
theorem actualSectorsRankOneAE (c:ℕ→I→ℂ)
    (hDense:∀ᵐ l ∂μ,Dense (↑(Submodule.span ℂ (range (wf l))):Set (Hf l)))
    (hEq:∀ n,∀ᵐ l ∂μ,(Sf l).cut 0 (wf l n)=c n l•Ωf l):
    ∀ᵐ l ∂μ,∀ v:Hf l,(∀ x:FourMomentum,(Sf l).U x v=v)→
      v∈Submodule.span ℂ ({Ωf l}:Set (Hf l)):=by
  filter_upwards [hDense,ae_all_iff.2 hEq] with l hD hW
  have hR:=actualSectorsRankOne_of_denseSpan (Sf l) (Ωf l) (wf l) hD
    (fun n=>by rw [hW n]; exact Submodule.smul_mem _ _ (Submodule.subset_span (mem_singleton _)))
  intro v hv
  have he:=actualSectorsCut_of_fixed (Sf l) v hv
  simpa only [he] using hR v

#print axioms XuGap.actualSectorsRankOne_of_denseSpan
#print axioms XuGap.actualSectorsRankOneAE
end XuGap
