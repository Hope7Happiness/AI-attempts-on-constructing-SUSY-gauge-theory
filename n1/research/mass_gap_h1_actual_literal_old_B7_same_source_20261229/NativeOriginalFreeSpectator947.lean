import XuGap.SeparatedTests
import Mathlib.LinearAlgebra.Finsupp.LinearCombination
noncomputable section
open Filter Topology
open scoped Classical ComplexConjugate InnerProductSpace
namespace XuGap.NativeOriginalFreeSpectator947

variable {V G : Type} [AddCommGroup V] [Module ℂ V]
variable (r : G → ℝ) (hr : ∀ g, 0 < r g)

abbrev ProbeIndex (G : Type) := G →₀ ℂ

/-- Use the finite actual spectator support. This is independent of
the field labels inserted at the two central sites. -/
def probeRadius (i : ProbeIndex G) : ℝ :=
  (insert 1 (i.support.image r)).min' (by simp)

include hr in
theorem probeRadius_pos (i : ProbeIndex G) : 0 < probeRadius r i := by
  classical
  have h := Finset.min'_mem (insert 1 (i.support.image r)) (by simp)
  rcases Finset.mem_insert.mp h with h|h
  · change probeRadius r i = 1 at h
    rw [h]
    norm_num
  · obtain ⟨g,_,e⟩ := Finset.mem_image.mp h
    change r g=probeRadius r i at e
    rw [← e]
    exact hr g

theorem probeRadius_le (i : ProbeIndex G) (g : G) (hg : g ∈ i.support) :
    probeRadius r i ≤ r g := by
  classical
  apply Finset.min'_le
  exact Finset.mem_insert_of_mem (Finset.mem_image.mpr ⟨g,hg,rfl⟩)

variable (one : G → V →ₗ[ℂ] ℂ)
    (two : G → SitePair → PairValue V)
    (hDet : ∀ v w, (∀ g,one g v = one g w) → v=w)
    (hSmooth : ∀ g x, separatedAt (r g) x → ∀ v w,
      DifferentiableAt ℝ (fun y => two g y v w) x)

def freeProbeEval : Separated (ProbeIndex G) V where
  eval i := Finsupp.linearCombination ℂ one i
  detects := by
    intro v w e
    apply hDet
    intro g
    simpa using e (Finsupp.single g 1)

def freeProbePair (i : ProbeIndex G) (x : SitePair) : PairValue V :=
  if separatedAt (probeRadius r i) x
  then Finsupp.linearCombination ℂ (fun g => two g x) i else 0

theorem freeProbePair_valid (i : ProbeIndex G) (x : SitePair)
    (hx : separatedAt (probeRadius r i) x) :
    freeProbePair r two i x = Finsupp.linearCombination ℂ (fun g => two g x) i := by
  rw [freeProbePair,if_pos hx]

theorem freeProbe_valid_open (ρ : ℝ) :
    IsOpen {x : SitePair | separatedAt ρ x} := by
  exact (isOpen_lt continuous_norm continuous_const).inter
    ((isClosed_eq continuous_fst continuous_snd).isOpen_compl)

include hSmooth in
theorem freeProbePair_smooth (i : ProbeIndex G) (x : SitePair)
    (hx : separatedAt (probeRadius r i) x) (v w : V) :
    DifferentiableAt ℝ (fun y => freeProbePair r two i y v w) x := by
  classical
  have e : (fun y => freeProbePair r two i y v w) =ᶠ[𝓝 x]
      fun y => ∑ g ∈ i.support,i g * two g y v w := by
    filter_upwards [(freeProbe_valid_open (probeRadius r i)).mem_nhds hx] with y hy
    rw [freeProbePair_valid r two i y hy]
    simp [Finsupp.linearCombination_apply,Finsupp.sum,smul_eq_mul]
  have z : DifferentiableAt ℝ (fun y => ∑ g ∈ i.support,i g * two g y v w) x := by
    apply DifferentiableAt.sum
    intro g hg
    apply DifferentiableAt.const_mul
    exact hSmooth g x ⟨lt_of_lt_of_le hx.1 (probeRadius_le r i g hg),hx.2⟩ v w
  exact z.congr_of_eventuallyEq e

def freeProbeSiteData : SiteData (ProbeIndex G) V where
  radius := probeRadius r
  pos := probeRadius_pos r hr
  obs := freeProbePair r two
  smooth := freeProbePair_smooth r two hSmooth

/-- Mixing never imposes the same radius on different spectators.
At a common valid site it is simply the free linear combination. -/
def freeProbeSiteSum : SiteSum (freeProbeEval one hDet)
    (freeProbeSiteData r hr two hSmooth) where
  mix a b i k := a • i+b • k
  one a b i k v := by
    simp [freeProbeEval,map_add,map_smul]
  two a b i k x hi hk hm v w := by
    change freeProbePair r two (a • i+b • k) x v w =
      a • freeProbePair r two i x v w + b • freeProbePair r two k x v w
    rw [freeProbePair_valid r two _ x hm,freeProbePair_valid r two i x hi,
      freeProbePair_valid r two k x hk]
    simp [map_add,map_smul]

#print axioms XuGap.NativeOriginalFreeSpectator947.probeRadius_pos
#print axioms XuGap.NativeOriginalFreeSpectator947.probeRadius_le
#print axioms XuGap.NativeOriginalFreeSpectator947.freeProbeEval
#print axioms XuGap.NativeOriginalFreeSpectator947.freeProbePair_smooth
#print axioms XuGap.NativeOriginalFreeSpectator947.freeProbeSiteData
#print axioms XuGap.NativeOriginalFreeSpectator947.freeProbeSiteSum
end XuGap.NativeOriginalFreeSpectator947
