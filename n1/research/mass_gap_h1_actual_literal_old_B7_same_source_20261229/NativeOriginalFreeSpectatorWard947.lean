import XuGap.NativeOriginalFreeSpectator947
noncomputable section
open Filter Topology
namespace XuGap.NativeOriginalFreeSpectator947

variable {V G : Type} [AddCommGroup V] [Module ℂ V]
variable (r : G → ℝ) (hr : ∀ g, 0 < r g)
variable (one : G → V →ₗ[ℂ] ℂ) (two : G → SitePair → PairValue V)
    (hDet : ∀ v w, (∀ g,one g v=one g w) → v=w)
    (hSmooth : ∀ g x, separatedAt (r g) x → ∀ v w,
      DifferentiableAt ℝ (fun y => two g y v w) x)
variable (q sign : Module.End ℂ V)
/- The original graded variation of a spectator generator,
including −(−1)^|W| and the one physical normalized charge phase.
The finite original label roster and its supports are unchanged. -/
variable (moveSeed : G → ProbeIndex G)

def freeProbeMove : ProbeIndex G →ₗ[ℂ] ProbeIndex G :=
  Finsupp.linearCombination ℂ moveSeed

theorem freeProbeMove_lin {H : Type*} [AddCommGroup H] [Module ℂ H]
    (f : G → H) (i : ProbeIndex G) :
    Finsupp.linearCombination ℂ f (freeProbeMove moveSeed i) =
      i.sum (fun g c => c • Finsupp.linearCombination ℂ f (moveSeed g)) := by
  unfold freeProbeMove
  rw [show (Finsupp.linearCombination ℂ moveSeed) i = i.sum (fun g c => c • moveSeed g) from Finsupp.linearCombination_apply _ _]
  unfold Finsupp.sum
  simp only [map_sum,map_smul]

/-- Pure spectator source Ward extends through the finite free
spectator roster without choosing a different cutoff or a new fit.
The one- and two-site identities below are exactly the original
spectator-FIRST qWard on individual generators. -/
def freeProbeSiteWard
    (hOne : ∀ g v, one g (q v)=Finsupp.linearCombination ℂ one (moveSeed g) v)
    (hTwo : ∀ g x, separatedAt (r g) x → ∀ v w,
      Finsupp.linearCombination ℂ (fun k => two k x) (moveSeed g) v w =
        two g x (q v) w+two g x (sign v) (q w)) :
    SiteWard (freeProbeEval one hDet) (freeProbeSiteData r hr two hSmooth) q sign where
  move := freeProbeMove moveSeed
  one i v := by
    change Finsupp.linearCombination ℂ one i (q v) =
      Finsupp.linearCombination ℂ one (freeProbeMove moveSeed i) v
    rw [freeProbeMove_lin]
    simp only [Finsupp.linearCombination_apply,Finsupp.sum,LinearMap.sum_apply,
      LinearMap.smul_apply]
    apply Finset.sum_congr rfl
    intro g hg
    rw [hOne g v]
    simp [Finsupp.linearCombination_apply,Finsupp.sum]
  two i x hi hm v w := by
    change freeProbePair r two (freeProbeMove moveSeed i) x v w =
      freeProbePair r two i x (q v) w + freeProbePair r two i x (sign v) (q w)
    simp only [freeProbePair_valid r two _ x hm,freeProbePair_valid r two _ x hi,freeProbeMove_lin]
    simp only [Finsupp.linearCombination_apply,Finsupp.sum,LinearMap.sum_apply,
      LinearMap.smul_apply,smul_add,← Finset.sum_add_distrib]
    apply Finset.sum_congr rfl
    intro g hg
    have e := hTwo g x ⟨lt_of_lt_of_le hi.1 (probeRadius_le r i g hg),hi.2⟩ v w
    simp only [Finsupp.linearCombination_apply,Finsupp.sum,LinearMap.sum_apply,
      LinearMap.smul_apply,smul_eq_mul] at e
    simp only [smul_eq_mul]
    rw [e]
    ring

#print axioms XuGap.NativeOriginalFreeSpectator947.freeProbeMove_lin
#print axioms XuGap.NativeOriginalFreeSpectator947.freeProbeSiteWard
end XuGap.NativeOriginalFreeSpectator947
