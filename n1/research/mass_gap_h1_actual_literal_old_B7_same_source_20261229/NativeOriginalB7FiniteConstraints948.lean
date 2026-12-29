import XuGap.NativeOriginalB7ConstraintProjection948

noncomputable section
open Set
namespace XuGap
variable {E : Type} [NormedAddCommGroup E] [NormedSpace ℂ E]
  [FiniteDimensional ℂ E]

/-- From an arbitrary roster of original scalar consistency rows,
select finitely many actual rows (not linear combinations) with
identical simultaneous kernel. The actual error of these rows still
has to be measured on the original provider. -/
theorem nativeFiniteConstraints {I : Type} (f : I → E →ₗ[ℂ] ℂ) :
    ∃ (m : ℕ) (sel : Fin m → I), ∀ z,
      (∀ j, f (sel j) z=0) ↔ (∀ i, f i z=0) := by
  classical
  obtain ⟨s,hs,hspan,_⟩ := Submodule.exists_fun_fin_finrank_span_eq ℂ (Set.range f)
  choose sel hsel using hs
  refine ⟨_,sel,fun z => ⟨?_,fun h j => h (sel j)⟩⟩
  intro h i
  have hi : f i ∈ Submodule.span ℂ (Set.range s) := by
    rw [hspan]
    exact Submodule.subset_span ⟨i,rfl⟩
  have hAll : ∀ x ∈ Submodule.span ℂ (Set.range s), x z=0 := by
    intro x hx
    induction hx using Submodule.span_induction with
    | mem x hx =>
        obtain ⟨j,rfl⟩ := hx
        rw [← hsel]
        exact h j
    | zero => simp
    | add x y hx hy hx' hy' => simp [hx',hy']
    | smul c x hx hx' => simp [hx']
  exact hAll _ hi

#print axioms XuGap.nativeFiniteConstraints
end XuGap
