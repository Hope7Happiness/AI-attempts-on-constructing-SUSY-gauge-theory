import D4Bridge.ChannelSelection

/-! Select actual independent rows in increasing order of tolerance. Every reading uses rows with its own tolerance or a stronger one. -/
noncomputable section
open MeasureTheory Filter Topology Set Metric
open scoped InnerProductSpace
namespace XuGap.NativeSchwartz

set_option maxHeartbeats 600000

open scoped Classical
variable {ι U : Type} [AddCommGroup U] [Module ℂ U]

def prefixRows (f : ι → U) (r : ι → ℕ) (m : ℕ) := f '' {i | r i ≤ m}

omit [AddCommGroup U] [Module ℂ U] in
theorem prefix_mono (f : ι → U) (r : ι → ℕ) : Monotone (prefixRows f r) := by
  intro m m' h
  exact image_mono (fun _ h' => le_trans h' h)

theorem prefix_basis (f : ι → U) (r : ι → ℕ) (m : ℕ) :
    ∃ S : Set U, S ⊆ prefixRows f r m ∧ LinearIndepOn ℂ id S ∧
      ∀ k ≤ m, prefixRows f r k ⊆ Submodule.span ℂ (S ∩ prefixRows f r k) := by
  induction m with
  | zero =>
    obtain ⟨S,hS,_,e,h⟩ := exists_linearIndepOn_id_extension
      (linearIndependent_empty ℂ U) (empty_subset (prefixRows f r 0))
    refine ⟨S,hS,h,fun k hk => ?_⟩
    rw [Nat.eq_zero_of_le_zero hk,inter_eq_self_of_subset_left hS]
    exact e
  | succ m ih =>
    obtain ⟨S,hS,h,e⟩ := ih
    obtain ⟨T,hT,hST,d,k⟩ := exists_linearIndepOn_id_extension h
      (hS.trans (prefix_mono f r m.le_succ))
    refine ⟨T,hT,k,fun n hn => ?_⟩
    rcases hn.eq_or_lt with rfl|hlt
    · rwa [inter_eq_self_of_subset_left hT]
    · exact (e n (Nat.le_of_lt_succ hlt)).trans
        (Submodule.span_mono (inter_subset_inter hST Subset.rfl))

omit [AddCommGroup U] [Module ℂ U] in
theorem prefix_source (f : ι → U) (r : ι → ℕ) {x : U} {m : ℕ} (hx : x ∈ prefixRows f r m) :
    ∃ i, f i = x ∧ ∀ k, x ∈ prefixRows f r k → r i ≤ k := by
  have h : ∃ k, x ∈ prefixRows f r k := ⟨m,hx⟩
  obtain ⟨i,hi,e⟩ := Nat.find_spec h
  exact ⟨i,e,fun _ hu => le_trans hi (Nat.find_min' h hu)⟩

#print axioms XuGap.NativeSchwartz.prefixRows
#print axioms XuGap.NativeSchwartz.prefix_mono
#print axioms XuGap.NativeSchwartz.prefix_basis
#print axioms XuGap.NativeSchwartz.prefix_source
end XuGap.NativeSchwartz
