import XuGap.NativeOriginalB7ReferencePhysicalRead947
import D4Bridge.FluxSeries
import XuGap.ActualFaithfulScalarAnchors

noncomputable section
open Filter Topology
open scoped ComplexConjugate InnerProductSpace Classical
namespace XuGap.NativeOriginalB7ReferencePhysicalRead947
open NativeSchwartz NativeOriginalB7PhysicalAnnulus947
variable {H ι Λ : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H]
  [CompleteSpace H] [Group Λ] [TopologicalSpace Λ]
  {J : JointSpectrum H} (Z : ContinuumSector J Λ ι)
  (K : ActualOperators8Labels Z.fields) (A : ActualFreeFZAnchors Z.fields)
local notation "Vₐ" => ActualFaithfulFieldSpace Z.fields K A
variable {I : Type} (P₀ : Separated I Vₐ) (A₀ : SiteData I Vₐ)
  (s : ℕ → ℝ)

/-- Each original finite Laurent seed is supplied by Energy(3) with
arbitrarily high finite local truncation. Here c are the actual
coordinate integrals already including s^4 and the Laurent seed power;
the stronger source bound s^(4+k+δ) is weakened to s for s≤1 by
choosing δ>max(0,−3−k). No common finite truncation over infinite seeds
is imposed. Use the actual original annular data, not an abstract W. -/
theorem actualFaithful_family_fit_of_original_seed
    (hs : Tendsto s atTop (𝓝 0))
    (seed : ∀ (k : ℤ) (h : AnnularShape) (v O : Vₐ),
      ∃ (N : ℕ) (label : Fin N → Vₐ) (c : ℕ → Fin N → ℂ),
      ∀ i : I, ∃ B : ℝ, 0 ≤ B ∧ ∀ᶠ n in atTop,
        ‖(s n : ℂ)^k * annularMeasurement A₀ s O h v n i -
          P₀.eval i (∑ j, c n j • label j)‖ ≤ B * s n) :
    ∀ (h : actualFamilySpace s) (v O : Vₐ),
      ∃ (E : Submodule ℂ Vₐ) (_ : FiniteDimensional ℂ E) (Y : ℕ → E),
      ∀ i, Tendsto (fun n => actualFamilyReading A₀ s n h v O i -
        P₀.eval i (Y n)) atTop (𝓝 0) := by
  intro h v O
  let R : (ℕ → AnnularShape) →ₗ[ℂ] (ℕ → I → ℂ) :=
    { toFun := fun g n i => annularMeasurement A₀ s O (g n) v n i
      map_add' := by intros; funext n i; simp
      map_smul' := by intros; funext n i; simp }
  have hseed (k : ℤ) (a : AnnularShape) :
      R (familySeed (fun n => (s n : ℂ)) k a) ∈ fluxSeries P₀ 1 := by
    obtain ⟨N,label,c,hfit⟩ := seed k a v O
    let E := Submodule.span ℂ (Set.range label)
    letI : FiniteDimensional ℂ E :=
      FiniteDimensional.span_of_finite ℂ (Set.finite_range _)
    let Y : ℕ → Vₐ := fun n => ∑ j, c n j • label j
    refine ⟨E,inferInstance,Y,?_,?_⟩
    · intro n
      exact E.sum_mem fun j _ =>
        E.smul_mem _ (Submodule.subset_span (Set.mem_range_self j))
    · intro i
      obtain ⟨B,hB,hineq⟩ := hfit i
      have bd : Tendsto (fun n => B * s n) atTop (𝓝 0) := by
        simpa using hs.const_mul B
      apply squeeze_zero_norm' _ bd
      simpa [R,Y,familySeed,map_smul,Pi.smul_apply,smul_eq_mul] using hineq
  have hall : R h.val ∈ fluxSeries P₀ 1 := by
    have hm : h.val ∈ familySpace (fun n => (s n : ℂ)) := h.property
    induction hm using Submodule.span_induction with
    | mem x hx =>
      rcases hx with ⟨⟨k,a⟩,rfl⟩
      exact hseed k a
    | zero => rw [map_zero]; exact Submodule.zero_mem _
    | add x y hx hy hx' hy' =>
      rw [map_add]; exact Submodule.add_mem _ hx' hy'
    | smul a x hx hx' =>
      rw [map_smul]; exact Submodule.smul_mem _ _ hx'
  obtain ⟨E,fd,Y,hY,hfit⟩ := hall
  refine ⟨E,fd,fun n => ⟨Y n,hY n⟩,?_⟩
  intro i
  simpa [R,actualFamilyReading_apply] using hfit i

end XuGap.NativeOriginalB7ReferencePhysicalRead947
