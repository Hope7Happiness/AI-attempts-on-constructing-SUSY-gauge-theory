import XuGap.NativeOriginalB7PhysicalRead948

noncomputable section
open MeasureTheory Filter Topology Set
open scoped InnerProductSpace ComplexConjugate Classical SchwartzMap FourierTransform
namespace XuGap.NativeSchwartz
open NativeOriginalB7PhysicalAnnulus947
set_option maxHeartbeats 1200000
set_option synthInstance.maxHeartbeats 250000
variable {I V : Type} [AddCommGroup V] [Module ℂ V]
  (A₀ : SiteData I V) (s : ℕ → ℝ) (P₀ : Separated I V)

/-- Fit each actual fixed profile at each Laurent order. This is weaker
than fitting arbitrary n-dependent tests: finite sums preserve finite
ranges using the sum of the original finite-dimensional ranges. -/
theorem nativePhysicalRead_familyFit
    (fit : ∀ k : ℤ, ∀ (h : AnnularShape) (v y : V),
      ∃ (E : Submodule ℂ V) (_ : FiniteDimensional ℂ E) (Y : ℕ → E),
        ∀ i, Tendsto (fun n => nativePhysicalRead A₀ s n
          (familyCutoffJet (fun n => (s n : ℂ)) k h) v y i - P₀.eval i (Y n)) atTop (𝓝 0))
    (h : PhysicalShapeFamily s) (v y : V) :
    ∃ (E : Submodule ℂ V) (_ : FiniteDimensional ℂ E) (Y : ℕ → E),
        ∀ i, Tendsto (fun n => nativePhysicalRead A₀ s n h v y i - P₀.eval i (Y n)) atTop (𝓝 0) := by
  obtain ⟨x,hx⟩ := h
  induction hx using Submodule.span_induction with
  | mem x hx =>
      obtain ⟨⟨k,h⟩,rfl⟩ := hx
      exact fit k h v y
  | zero =>
      refine ⟨⊥, inferInstance,fun _ => 0, fun i => ?_⟩
      change Tendsto (fun n => nativePhysicalRead A₀ s n (0 : PhysicalShapeFamily s) v y i - P₀.eval i 0) atTop (𝓝 0)
      simpa only [map_zero,LinearMap.zero_apply,Pi.zero_apply,
        Submodule.coe_zero,sub_zero] using tendsto_const_nhds (x:=0)
  | add x z hx hz hx' hz' =>
      obtain ⟨E,hE,Y,e⟩ := hx'
      obtain ⟨G,hG,T,t⟩ := hz'
      letI := hE
      letI := hG
      refine ⟨E ⊔ G,inferInstance,
        fun n => ⟨(Y n:V)+(T n:V),Submodule.add_mem _
          (Submodule.mem_sup_left (Y n).property) (Submodule.mem_sup_right (T n).property)⟩,
        fun i => ?_⟩
      have q := (e i).add (t i)
      rw [add_zero] at q
      refine q.congr' (Eventually.of_forall fun n => ?_)
      change _ = nativePhysicalRead A₀ s n
        ((⟨x,hx⟩ : PhysicalShapeFamily s) + ⟨z,hz⟩) v y i -
          P₀.eval i ((Y n:V)+(T n:V))
      simp only [map_add,LinearMap.add_apply,Pi.add_apply]
      abel
  | smul c x hx hx' =>
      obtain ⟨E,hE,Y,e⟩ := hx'
      refine ⟨E,hE,fun n=>c • Y n,fun i => ?_⟩
      have a := (e i).const_smul c
      simp only [smul_zero] at a
      refine a.congr' (Eventually.of_forall fun n => ?_)
      change _ = nativePhysicalRead A₀ s n
        (c • (⟨x,hx⟩ : PhysicalShapeFamily s)) v y i - P₀.eval i (c • (Y n:V))
      simp only [map_smul,LinearMap.smul_apply,Pi.smul_apply,
        Submodule.coe_smul,smul_sub]
      
#print axioms XuGap.NativeSchwartz.nativePhysicalRead_familyFit
end XuGap.NativeSchwartz
