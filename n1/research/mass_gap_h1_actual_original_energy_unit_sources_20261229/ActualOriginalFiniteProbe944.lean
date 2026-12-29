import XuGap.FiniteProbes
import XuGap.NativeOriginalFreeSpectator947
noncomputable section
open Filter Topology
open scoped Classical
namespace XuGap.NativeOriginalFreeSpectator947
variable {V G : Type} [NormedAddCommGroup V] [NormedSpace ℂ V]
  [FiniteDimensional ℂ V]
  (r : G → ℝ) (hr : ∀ g, 0 < r g)
  (one : G → V →ₗ[ℂ] ℂ)
  (hDet : ∀ v w, (∀ g, one g v = one g w) → v = w)

include hr hDet in
/-- Pick unmodified actual word generators, rather than fitted linear
combinations. The positive collision radius and reconstruction depend
only on the finite truncation, not on the two central labels or r. -/
theorem originalFiniteGeneratorReading :
    ∃ s : Finset G, ∃ ρ : ℝ, 0 < ρ ∧ (∀ g ∈ s, ρ ≤ r g) ∧
      ∃ L : (s → ℂ) →ₗ[ℂ] V,
        ∀ v : V, L (fun g => one g.val v) = v := by
  let P : Separated G V := ⟨one, fun h => hDet _ _ h⟩
  obtain ⟨s, hs⟩ := P.finite_probes
  let A : V →ₗ[ℂ] s → ℂ := LinearMap.pi fun g : s => one g.val
  have hi : Function.Injective A := hs
  obtain ⟨L, hL⟩ := A.exists_leftInverse_of_injective (LinearMap.ker_eq_bot.mpr hi)
  let ρ := (insert 1 (s.image r)).min' (by simp)
  have hw : ρ ∈ insert 1 (s.image r) := Finset.min'_mem _ _
  have hp : 0 < ρ := by
    rcases Finset.mem_insert.mp hw with h|h
    · rw [h]; norm_num
    · obtain ⟨g, _, hg⟩ := Finset.mem_image.mp h
      rw [← hg]
      exact hr g
  refine ⟨s, ρ, hp, ?_, L, ?_⟩
  · intro g hg
    exact Finset.min'_le _ _ (Finset.mem_insert_of_mem (Finset.mem_image.mpr ⟨g,hg,rfl⟩))
  · intro v
    exact LinearMap.congr_fun hL v

include hr hDet in
/-- Enlarge once by every actual finite move (the four normalized
charge moves and four translations). All detector words and all moved
word supports use one legal positive geometric radius. The inverse
still uses only the unchanged original detector readings. -/
theorem originalFiniteMovedReading {M : Type} [Fintype M]
    (move : M → G → ProbeIndex G) :
    ∃ s t : Finset G, ∃ ρ : ℝ, 0 < ρ ∧ s ⊆ t ∧
      (∀ g ∈ t, ρ ≤ r g) ∧
      (∀ m g, g ∈ s → (move m g).support ⊆ t) ∧
      ∃ L : (s → ℂ) →ₗ[ℂ] V,
        ∀ v : V, L (fun g => one g.val v) = v := by
  classical
  obtain ⟨s, _, _, _, L, hL⟩ := originalFiniteGeneratorReading r hr one hDet
  let t := s ∪ (Finset.univ.biUnion fun m : M => s.biUnion fun g => (move m g).support)
  let ρ := (insert 1 (t.image r)).min' (by simp)
  have hw : ρ ∈ insert 1 (t.image r) := Finset.min'_mem _ _
  have hp : 0 < ρ := by
    rcases Finset.mem_insert.mp hw with h|h
    · rw [h]; norm_num
    · obtain ⟨g, _, hg⟩ := Finset.mem_image.mp h
      rw [← hg]; exact hr g
  refine ⟨s, t, ρ, hp, ?_, ?_, ?_, L, hL⟩
  · exact Finset.subset_union_left
  · intro g hg
    exact Finset.min'_le _ _ (Finset.mem_insert_of_mem (Finset.mem_image.mpr ⟨g,hg,rfl⟩))
  · intro m g hg k hk
    apply Finset.mem_union_right
    exact Finset.mem_biUnion.mpr ⟨m,Finset.mem_univ _,Finset.mem_biUnion.mpr ⟨g,hg,hk⟩⟩

#print axioms XuGap.NativeOriginalFreeSpectator947.originalFiniteGeneratorReading
#print axioms XuGap.NativeOriginalFreeSpectator947.originalFiniteMovedReading
end XuGap.NativeOriginalFreeSpectator947
