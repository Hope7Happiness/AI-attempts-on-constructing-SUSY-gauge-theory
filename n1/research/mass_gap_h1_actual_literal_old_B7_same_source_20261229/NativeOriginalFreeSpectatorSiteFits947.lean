import XuGap.NativeOriginalSpectatorSupports947
import D4Bridge.AnnularSites

noncomputable section
open MeasureTheory Filter Topology
open scoped BigOperators ComplexConjugate SchwartzMap
namespace XuGap.NativeOriginalFreeSpectator947
open NativeSchwartz

variable {V G : Type} [AddCommGroup V] [Module ℂ V]
    (r : G → ℝ) (hr : ∀ g,0<r g)
    (two : G → SitePair → PairValue V)
    (smooth : ∀ g x,separatedAt (r g) x → ∀ v w,
      DifferentiableAt ℝ (fun y=>two g y v w) x)

abbrev data := freeProbeSiteData r hr two smooth

/-- If a free sum fits on the actual annulus, every nonzero original
generator fits. The min radius of one generator also retains 1. -/
theorem single_siteFits {i : ProbeIndex G} {h : ℝ}
    (hi : siteFits (data r hr two smooth) i h)
    {g : G} (hg : g ∈ i.support) :
    siteFits (data r hr two smooth) (Finsupp.single g 1) h := by
  classical
  refine ⟨hi.1,?_⟩
  have hle : probeRadius r i ≤ probeRadius r (Finsupp.single g 1) := by
    have a : probeRadius r i ≤ (1:ℝ) :=
      Finset.min'_le _ _ (Finset.mem_insert_self _ _)
    have b := probeRadius_le r i g hg
    have hm := Finset.min'_mem
      (insert 1 ((Finsupp.single g (1:ℂ)).support.image r)) (by simp)
    rcases Finset.mem_insert.mp hm with e|e
    · change probeRadius r (Finsupp.single g 1) = 1 at e
      rwa [e]
    · obtain ⟨k,hk,he⟩ := Finset.mem_image.mp e
      have hkg : k=g := by
        by_contra hne
        exact (Finsupp.mem_support_iff.mp hk) (by simp [Finsupp.single_apply,Ne.symm hne])
      subst k
      change r g=probeRadius r (Finsupp.single g 1) at he
      rwa [← he]
  exact hi.2.trans_le hle


#print axioms XuGap.NativeOriginalFreeSpectator947.single_siteFits
end XuGap.NativeOriginalFreeSpectator947
