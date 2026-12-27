import XuGap.RelativeMotion
import XuGap.CurlPrimitive

/-!
# The two independent directions on each smear

Displacement d is contracted into the first slot of b. The direction
n of the retained current is contracted into the second slot.
-/
noncomputable section
namespace XuGap

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H]
  {D : Submodule ℂ H} {S : Superalgebra D} (F : FZ S)

/-- Translation generator contracted with a bispinor. -/
def Superalgebra.along (S : Superalgebra D) (n : Fin 2 × Fin 2 → ℂ) : Module.End ℂ D :=
  ∑ i, n i • bispinor S.P i.1 i.2

theorem Superalgebra.translation_along (S : Superalgebra D) (n : Fin 2 × Fin 2 → ℂ)
    (A : Module.End ℂ D) :
    translationAction (S.along n) A = ∑ i, n i • S.deriv i.1 i.2 A := by
  simp only [Superalgebra.along, Superalgebra.deriv, translationAction, LinearMap.smul_apply,
    gradedAction_even, Finset.sum_mul, Finset.mul_sum, ← Finset.sum_sub_distrib,
    Finset.smul_sum, smul_mul_assoc, mul_smul_comm, ← smul_sub]
  refine Finset.sum_congr rfl (fun i _ => ?_)
  module

def FZ.oneForm (n : Fin 2 × Fin 2 → ℂ) : Module.End ℂ D :=
  ∑ i, n i • F.a i.1 i.2

def FZ.twoForm (B : Module.End ℂ D) (d n : Fin 2 × Fin 2 → ℂ) : Module.End ℂ D :=
  ∑ j, ∑ i, d j • n i • F.b B j.1 j.2 i.1 i.2

theorem FZ.first_along (n : Fin 2 × Fin 2 → ℂ) :
    S.dotted 1 true (F.oneForm n) = translationAction (S.along n) F.scalar := by
  simp only [FZ.oneForm, map_sum, map_smul, F.first_descent, S.translation_along]

theorem FZ.second_along (B : Module.End ℂ D) (hB : F.curl = S.dotted 1 false B)
    (d n : Fin 2 × Fin 2 → ℂ) :
    translationAction (S.along d) (F.oneForm n) =
    translationAction (S.along n) (F.oneForm d) + S.dotted 1 false (F.twoForm B d n) := by
  simp only [FZ.oneForm, FZ.twoForm, S.translation_along, map_sum, map_smul,
    Finset.smul_sum, ← F.second_descent B hB, smul_sub, Finset.sum_sub_distrib]
  rw [Finset.sum_comm (s := Finset.univ) (t := Finset.univ)
    (f := fun i j => n i • d j • S.deriv i.1 i.2 (F.a j.1 j.2))]
  simp_rw [show ∀ (i j : Fin 2 × Fin 2), n i • d j • S.deriv i.1 i.2 (F.a j.1 j.2) =
    d j • n i • S.deriv i.1 i.2 (F.a j.1 j.2) from fun _ _ => smul_comm _ _ _]
  abel

def FZ.site (B : Module.End ℂ D) (hB : F.curl = S.dotted 1 false B)
    (d n : Fin 2 × Fin 2 → ℂ) :
    SeparatedSite (S.bar 1) (S.along n) (S.along d) where
  s := F.scalar
  a := F.oneForm n
  e := F.oneForm d
  b := F.twoForm B d n
  qs := F.dotted_scalar 1
  qa := F.first_along n
  qe := F.first_along d
  curl := F.second_along B hB d n

theorem FZ.pair_motion (G : FZ S) (B C : Module.End ℂ D)
    (hB : F.curl = S.dotted 1 false B) (hC : G.curl = S.dotted 1 false C)
    (d n : Fin 2 × Fin 2 → ℂ) (v : ℂ) :
    let x := F.site B hB d n
    let y := G.site C hC d n
    S.dotted 1 true (x.U y) = translationAction (S.along n) (F.scalar * G.scalar) ∧
      x.U y = v • (F.oneForm n + G.oneForm n) + x.W y v ∧
      x.relative y v = translationAction (S.along n) (x.N y v) + S.dotted 1 false (x.M y v) :=
  ⟨SeparatedSite.first _ _, SeparatedSite.split _ _ v, SeparatedSite.motion _ _ v⟩

#print axioms XuGap.Superalgebra.translation_along
#print axioms XuGap.FZ.first_along
#print axioms XuGap.FZ.second_along
#print axioms XuGap.FZ.pair_motion

end XuGap
