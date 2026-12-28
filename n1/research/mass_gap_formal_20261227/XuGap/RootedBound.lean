import XuGap.ScalarBound

/-!
# The rooted estimate with the same linear primitive across samples

The argument z is used only after forming the linear map. In particular
its value does not enter the integral that defines that map. The last
bound describes the cost of a derivative on the test and an odd action.
-/
noncomputable section
open MeasureTheory Real Filter Topology
open scoped SchwartzMap FourierTransform ContDiff ENat InnerProductSpace
namespace XuGap

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H]

variable {P : ℝ → H →L[ℂ] H} {Ω : H}
    {S : ℝ} {A B : ℝ → ℝ → H →L[ℂ] H}

variable [CompleteSpace H] {χ : CompactTransfer} {v : Momentum}
    {R : ℝ} {w : ℂ} {Q : ℝ → H →L[ℂ] H}
    {M : ℝ → ℝ → ℝ → H →L[ℂ] H}
    {W Y Z : ℝ → ℝ → H →L[ℂ] H}
    {O V : Type} [Ring O] [Algebra ℂ O] [NormedAddCommGroup V] [NormedSpace ℝ V]

variable {T : Type} [AddCommGroup T] [Module ℂ T]
    {a : ℝ → Momentum → H →L[ℂ] H}

def integratedPrimitive (K : ℝ → ℝ → T →ₗ[ℂ] (H →L[ℂ] H))
    (N : ℝ → ℝ → T → ℝ → H →L[ℂ] H) (E s : ℝ) (z : T) :=
  K E s z + ∫ t in (0:ℝ)..log E⁻¹, N E s z t

variable (g : ℝ → ℝ → RayGradient O (H →L[ℂ] H) T)
    (K : ℝ → ℝ → T →ₗ[ℂ] (H →L[ℂ] H))
    (N : ℝ → ℝ → T → ℝ → H →L[ℂ] H)
    (hN : ∀ E, 0 < E → E ≤ 1 → ∀ s, 0 < s → s ≤ S → ∀ z,
      RayLimit (log E⁻¹) (fun j t => (g E s).word j t z) (N E s z))

omit [CompleteSpace H] in
include g hN in
theorem integratedPrimitive_linear {E s : ℝ} (he : 0 < E) (hu : E ≤ 1)
    (hs : 0 < s) (ht : s ≤ S) :
    ∃ G : T →ₗ[ℂ] (H →L[ℂ] H), ∀ z, integratedPrimitive K N E s z = G z :=
  ⟨K E s + (g E s).integrated (N E s) (log_radius he hu) (hN E he hu s hs ht),
    fun _ => rfl⟩

variable (d : ScaledPairFrame O V P Ω S χ v w Q M W)
    (u : UnitTerms P Ω S χ v Z Y) (p : TransferPatch χ v R)

include g hN u p in
theorem ScaledPairFrame.rooted (r : Momentum) (z : T)
    (hp : ∀ E, 0 < E → ‖P E‖ ≤ 1)
    (hq : ∀ E : ℝ, 0 < E → E ≤ 1 →
      ‖Q E‖ ≤ 2*√E ∧ Q E Ω = 0 ∧ Commute (P E) (Q E))
    (ha : ∀ E, 0 < E → E ≤ 1 → RegularBand (a E))
    (hz : ∀ E he hu s hs ht, (g E s).Realizes (d.motion E he hu s hs ht) z)
    (hU : ∀ E he hu s hs ht, (d.motion E he hu s hs ht).U =
      d.p E (K E s z) + bandAct (Q E) false (Z E s) + Y E s)
    (hx : ∀ E he hu s hs ht, (d.motion E he hu s hs ht).plus =
      shellRead χ.test (s*E) (fun x => a E (x + (1/2:ℝ) • r)))
    (hy : ∀ E he hu s hs ht, (d.motion E he hu s hs ht).minus =
      shellRead χ.test (s*E) (fun x => a E (x + -((1/2:ℝ) • r)))) :
    ShellEstimate P Ω S (7/2) (1/2)
      (fun E s => shellRead (χ.root w ((s*E) • r)).test (s*E) (a E) -
        d.p E (integratedPrimitive K N E s z)) := by
  apply (displacement_estimate d u p hp hq).congr
  intro E he hu s hs ht
  rw [d.key he hu hs ht r (ha E he hu) (g E s) (N E s) (hN E he hu s hs ht)
    z (hz E he hu s hs ht) (K E s) (hU E he hu s hs ht) (hx E he hu s hs ht)
    (hy E he hu s hs ht)]
  exact (add_sub_cancel_left _ _).symm

omit [CompleteSpace H] in
theorem ShellEstimate.after_derivative (h : ShellEstimate P Ω S (7/2) (1/2) A)
    (Q : ℝ → H →L[ℂ] H)
    (hq : ∀ E : ℝ, 0 < E → E ≤ 1 →
      ‖Q E‖ ≤ 2*√E ∧ Q E Ω = 0 ∧ Commute (P E) (Q E)) :
    ShellEstimate P Ω S 5 (3/2)
      (fun E s => bandAct (Q E) true (((↑(s*E) : ℂ)*Complex.I) • A E s)) := by
  have b := h.derivative.variation Q true hq
  rw [show (7:ℝ)/2+1+1/2 = 5 by norm_num,show (1:ℝ)/2+1 = 3/2 by norm_num] at b
  exact b

#print axioms XuGap.integratedPrimitive_linear
#print axioms XuGap.ScaledPairFrame.rooted
#print axioms XuGap.ShellEstimate.after_derivative

end XuGap
