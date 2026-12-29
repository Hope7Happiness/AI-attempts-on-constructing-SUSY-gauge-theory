import D4Bridge.PhysicalPair
import D4Bridge.EnergySignals
import D4Bridge.EnergySurface

/-! Compare a single ordered pair to the same Wilson table before any signed sums. Both slots use the original spectrum and the same physical short test. -/
noncomputable section
open MeasureTheory Filter Topology Set
open scoped InnerProductSpace ComplexConjugate ENNReal Classical
namespace XuGap.NativeSchwartz

set_option maxHeartbeats 600000

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    {Λ ι : Type} [Group Λ] [TopologicalSpace Λ] {J : JointSpectrum H}
    {Z : ContinuumSector J Λ ι}
variable {V τ : Type} [AddCommGroup V] [Module ℂ V]
    {F : PointMultiplet Z.fields.susy V τ} {C : MultipletChart Z F} {s l : V}

variable {α : Type} {G : SphereFlows α} {ρ : SphereLaw}
    {E : Type} [NormedAddCommGroup E] [InnerProductSpace ℂ E]
    {A : AngleModes ρ G E} {O : WilsonTable E V}
    {ω : UnitSphere₃} {a w : V} {p q : Bool}

def orderedSignal (C : MultipletChart Z F) (A : AngleModes ρ G E)
    (O : WilsonTable E V) (ω : UnitSphere₃) (b : Bool) :
    V →ₗ[ℂ] V →ₗ[ℂ] (H → H → ℝ → ℕ → ℂ) :=
  let L := fun u v t j => (SiteData.rate b t) •
    (linearSpacetimePair C (Real.exp (-t) • halfSite ω) (Real.exp (-t) • (-halfSite ω))
      (J.buffered u) (J.buffered v) j -
      pairForecast C O (1,A.eval ω) (J.buffered u) (J.buffered v) t)
  LinearMap.mk₂ ℂ (fun a w u v t j => L u v t j a w)
    (by intro a a' w; funext u v t j; simp only [map_add,LinearMap.add_apply,Pi.add_apply])
    (by intro c a w; funext u v t j; simp only [map_smul,LinearMap.smul_apply,Pi.smul_apply])
    (by intro a w w'; funext u v t j; simp only [map_add,LinearMap.add_apply,Pi.add_apply])
    (by intro c a w; funext u v t j; simp only [map_smul,LinearMap.smul_apply,Pi.smul_apply])

theorem ordered_entry (C : MultipletChart Z F) (A : AngleModes ρ G E) (O : WilsonTable E V)
    (ω : UnitSphere₃) (b : Bool) (hs : SingleParity F p s) (ha : SingleParity F q a)
    (u v : H) (t : ℝ) (j : ℕ) :
    orderedSignal C A O ω b s a u v t j = SiteData.rate b t *
      (movingObservation C (halfSite ω) p q s a (J.buffered u) (J.buffered v) t j -
        C.point (O.value s a (1,A.eval ω) t) (J.buffered u) (J.buffered v)) := by
  simp only [orderedSignal,LinearMap.mk₂_apply,LinearMap.smul_apply,
    LinearMap.sub_apply,linear_spacetime_pair C hs ha,smul_eq_mul]
  rfl

#print axioms XuGap.NativeSchwartz.orderedSignal
#print axioms XuGap.NativeSchwartz.ordered_entry
end XuGap.NativeSchwartz
