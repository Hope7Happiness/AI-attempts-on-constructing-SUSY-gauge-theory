import XuGap.NativeOriginalSpectatorSupports947
import Mathlib.Analysis.Distribution.SchwartzSpace
noncomputable section
open Set
open scoped Classical SchwartzMap
namespace XuGap.NativeOriginalSpectatorSupports947

abbrev actualProfileSupport (f : SpaceTest) := tsupport (⇑f : Momentum → ℂ)

theorem profileDerivative_support (f : SpaceTest) (d : Momentum) :
    actualProfileSupport (SchwartzMap.pderivCLM ℂ d f) ⊆ actualProfileSupport f := by
  apply closure_minimal _ isClosed_closure
  intro x hx
  by_contra h
  apply hx
  rw [SchwartzMap.pderivCLM_apply, fderiv_of_not_mem_tsupport ℝ h]
  rfl

theorem admitted_shrink {T : Type} {support : T → Set Momentum} {n : ℕ}
    {f g : Fin n → T} (h : admitted support n f)
    (hs : ∀ j, support (g j) ⊆ support (f j))
    (hc : ∀ j, IsClosed (support (g j))) : admitted support n g := by
  refine ⟨fun j => (h.1 j).of_isClosed_subset (hc j) (hs j), ?_, ?_⟩
  · intro j k hjk
    exact (h.2.1 j k hjk).mono (hs j) (hs k)
  · obtain ⟨ρ,hρ,hr⟩ := h.2.2
    exact ⟨ρ,hρ,fun j z hz => hr j z (hs j hz)⟩

open NativeOriginalSpectatorWord947
variable {V : Type} [AddCommGroup V] [Module ℂ V]
variable {sign : Module.End ℂ V}
/-- Literal derivative of just one original compact spectator profile.
All other labels, parity, ordering, and profiles stay fixed. -/
def actualCompactDerivativeWord
    (w : Word (admitted actualProfileSupport) (sign:=sign)) (j : Fin w.length)
    (d : Momentum) : Word (admitted actualProfileSupport) (sign:=sign) where
  length := w.length
  atoms := fun k => if k=j then
    {w.atoms k with test := SchwartzMap.pderivCLM ℂ d (w.atoms k).test}
    else w.atoms k
  safe := by
    apply admitted_shrink w.safe
    · intro k
      by_cases h : k=j
      · rw [if_pos h]
        exact profileDerivative_support _ _
      · rw [if_neg h]
    · intro k
      exact isClosed_closure

/-- Translation of the central insertions is the opposite translation
of the exterior fields. Integration by parts on the exterior compact
profiles introduces a second minus, hence the positive sum here.
The Wick factor is divided out, not chosen by the reconstruction. -/
def actualCompactMomentumMove
    (j : Fin 4) (w : Word (admitted actualProfileSupport) (sign:=sign)) :
    NativeOriginalFreeSpectator947.ProbeIndex
      (Word (admitted actualProfileSupport) (sign:=sign)) :=
  ∑ k : Fin w.length, Finsupp.single
    (actualCompactDerivativeWord w k (euclidAxis j)) ((wickPhase j)⁻¹)

theorem actualCompactMomentumMove_read {M : Type*}
    [AddCommGroup M] [Module ℂ M]
    (ev : Word (admitted actualProfileSupport) (sign:=sign) → M)
    (j : Fin 4) (w : Word (admitted actualProfileSupport) (sign:=sign)) :
    Finsupp.linearCombination ℂ ev (actualCompactMomentumMove j w) =
    ∑ k : Fin w.length, ((wickPhase j)⁻¹) •
      ev (actualCompactDerivativeWord w k (euclidAxis j)) := by
  rw [actualCompactMomentumMove,map_sum]
  simp

#print axioms XuGap.NativeOriginalSpectatorSupports947.profileDerivative_support
#print axioms XuGap.NativeOriginalSpectatorSupports947.admitted_shrink
#print axioms XuGap.NativeOriginalSpectatorSupports947.actualCompactDerivativeWord
#print axioms XuGap.NativeOriginalSpectatorSupports947.actualCompactMomentumMove
#print axioms XuGap.NativeOriginalSpectatorSupports947.actualCompactMomentumMove_read
end XuGap.NativeOriginalSpectatorSupports947
