import XuGap.InteriorCharge

/-!
# Applying the full superalgebra to the strict inner estimates
-/
noncomputable section
open MeasureTheory Real Filter Topology
open scoped SchwartzMap FourierTransform ContDiff ENat InnerProductSpace
namespace XuGap

variable {H : Type*} [NormedAddCommGroup H] [InnerProductSpace ℂ H]

variable {D : Submodule ℂ H} {F P : ℝ → H →L[ℂ] H} (S : Superalgebra D)
  (r : EnergyCut (S.P 0) F)

def Superalgebra.bandQ (i : Fin 2) (E : ℝ) : H →L[ℂ] H :=
  if h : 0 ≤ E then S.cutQ r h i else 0

def Superalgebra.bandBar (i : Fin 2) (E : ℝ) : H →L[ℂ] H :=
  if h : 0 ≤ E then S.cutBar r h i else 0

variable [CompleteSpace H] {j : ℝ} {v : Momentum} {A : ℝ → Momentum → H →L[ℂ] H}

theorem Superalgebra.timelike (a : JointInterior S r P) (i : Fin 2)
    (Ω : D) (hΩ : S.P 0 Ω = 0)
    (L : ℝ → H →L[ℂ] H)
    (hL : ∀ E (he : 0 < E) x, L E x = (bispinor S.P i i (r.core he.le x) : H))
    (hp : ∀ E, 0 < E → E ≤ 1 → ∀ x,
      HasLineDerivAt ℝ (A E) (translationAction (L E) (A E x)) x v)
    (hq : TimelikeOdd P Ω (j+1/2) (fun E x => bandAct (S.bandQ r i E) false (A E x)))
    (hb : TimelikeOdd P Ω (j+1/2) (fun E x => bandAct (S.bandBar r i E) false (A E x))) :
    Nonempty (TimelikeEven P Ω j v A) := by
  refine ⟨⟨S.bandQ r i,S.bandBar r i,L,?_,?_,?_,?_,hp,hq,hb⟩⟩
  · intro E he
    rw [bandQ,bandBar,dif_pos he.le,dif_pos he.le]
    apply ContinuousLinearMap.ext
    intro x
    rw [S.cut_mixed,ContinuousLinearMap.smul_apply,hL E he]
  · intro E he
    rw [bandQ,bandBar,dif_pos he.le,dif_pos he.le]
    exact S.op_norm r he.le i
  · intro E he
    rw [bandQ,bandBar,dif_pos he.le,dif_pos he.le]
    exact S.vacuum_cut he Ω hΩ i
  · intro E he
    rw [bandQ,bandBar,dif_pos he.le,dif_pos he.le]
    exact a.commute he i

#print axioms XuGap.Superalgebra.timelike

end XuGap
