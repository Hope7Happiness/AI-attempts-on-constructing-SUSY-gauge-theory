import Mathlib.Topology.Algebra.Module.FiniteDimension
import Mathlib.Analysis.Complex.Basic
import Mathlib.Analysis.Normed.Module.FiniteDimension
import Mathlib.Topology.Algebra.InfiniteSum.Basic

namespace XuGap.NativeWardScalar947
noncomputable section
open Filter Topology
open scoped BigOperators

variable {G E F Y α : Type*} [Fintype G]
  [NormedAddCommGroup E] [NormedSpace ℂ E] [FiniteDimensional ℂ E]
  [NormedAddCommGroup F] [NormedSpace ℂ F]
  [AddCommGroup Y] [Module ℂ Y]
  {l : Filter α} [NeBot l]

/-- Original Nonvanishing(8)–(10) uses finitely many actual rotation
and charge matrices in the SAME A quotient. The average has image
in the true neutral scalar space. A/P use the same A number; no
rotation of the periodic measure itself is assumed. -/
theorem actual_rotated_scalar_equal
    (act : G → E →ₗ[ℂ] E) (weight : G → ℂ) (hWeight : ∑ g, weight g = 1)
    (neutral : Submodule ℂ E) (b : Y →ₗ[ℂ] E) (q : E →ₗ[ℂ] F)
    (m : E →ₗ[ℂ] ℂ) (ξ ξP : ℂ)
    (d : α → E) (u : G → α → E)
    (hNeutral : ∀ x, (∑ g, weight g • act g x) ∈ neutral)
    (hExact : ∀ x ∈ neutral, q x = 0 → ∃ y, b y = x)
    (hPWard : ∀ y, m (b y) = 0)
    (hRotate : ∀ g, Tendsto (fun r => u g r - act g (d r)) l (𝓝 0))
    (hClosed : ∀ g, Tendsto (fun r => q (act g (d r))) l (𝓝 0))
    (hPeriodic : ∀ g, Tendsto (fun r => ξP - ξ - m (u g r)) l (𝓝 0)) :
    ξP = ξ := by
  let A : E →ₗ[ℂ] E := ∑ g, weight g • act g
  have hA (x : E) : A x = ∑ g, weight g • act g x := by
    simp [A,LinearMap.sum_apply]
  have hm (g : G) : Tendsto (fun r => m (act g (d r))) l (𝓝 (ξP - ξ)) := by
    have h1 : Tendsto (fun r => m (u g r) - m (act g (d r))) l (𝓝 0) := by
      simpa only [map_sub,map_zero,Function.comp_def] using
        (m.continuous_of_finiteDimensional.tendsto (0:E)).comp (hRotate g)
    have h2 : Tendsto (fun r => m (u g r)) l (𝓝 (ξP-ξ)) := by
      simpa only [sub_sub_cancel,sub_zero] using
        (tendsto_const_nhds (x := ξP-ξ)).sub (hPeriodic g)
    simpa only [sub_sub_cancel,sub_zero] using h2.sub h1
  have hqA : Tendsto (fun r => q (A (d r))) l (𝓝 0) := by
    simp only [hA,map_sum,map_smul]
    have h := tendsto_finset_sum Finset.univ (fun g _ => (hClosed g).const_smul (weight g))
    simpa using h
  have hmA : Tendsto (fun r => m (A (d r))) l (𝓝 (ξP-ξ)) := by
    simp only [hA,map_sum,map_smul]
    have h := tendsto_finset_sum Finset.univ (fun g _ => (hm g).const_smul (weight g))
    simpa only [smul_eq_mul,←Finset.sum_mul,hWeight,one_mul] using h
  let T : E →ₗ[ℂ] F × ℂ := (q.prod m).comp A
  have hT : Tendsto (fun r => T (d r)) l (𝓝 (0,ξP-ξ)) :=
    hqA.prodMk_nhds hmA
  haveI := LinearMap.finiteDimensional_range T
  have hp : (0,ξP-ξ) ∈ LinearMap.range T :=
    (LinearMap.range T).closed_of_finiteDimensional.mem_of_tendsto hT
      (Eventually.of_forall fun r => ⟨d r,rfl⟩)
  obtain ⟨x,hx⟩ := LinearMap.mem_range.mp hp
  have hxq : q (A x) = 0 := congrArg Prod.fst hx
  have hxm : m (A x) = ξP-ξ := congrArg Prod.snd hx
  obtain ⟨y,hy⟩ := hExact (A x) (by rw [hA]; exact hNeutral x) hxq
  rw [←hy,hPWard] at hxm
  exact sub_eq_zero.mp hxm.symm

variable {P : Type*} {pFilter : Filter P} [NeBot pFilter]

/-- The fixed physical roster ratios are real and have a strictly
positive aggregate lower from the original same compensated history.
Their complex outer limiting value uses the literal original ξP,
not a hypothesis that the A scalar is already real. -/
theorem actual_roster_complex_lower
    (reading : P → ℝ) (W b C : ℝ) (hW : 0 ≤ W) (hb : 0 < b) (hC : 0 < C)
    (ξ ξP : ℂ) (hSame : ξP = ξ)
    (hLower : ∀ᶠ p in pFilter, b / C ≤ reading p)
    (hLim : Tendsto (fun p => (reading p : ℂ)) pFilter (𝓝 (ξP * (W : ℂ)))) :
    0 < W ∧ b / (C*W) ≤ ξ.re ∧ 0 < ξ.re ∧ ξ.im = 0 := by
  have hr : Tendsto reading pFilter (𝓝 (ξP.re * W)) := by
    have h := (Complex.continuous_re.tendsto _).comp hLim
    simpa only [Function.comp_def,Complex.mul_re,Complex.ofReal_re,Complex.ofReal_im,mul_zero,sub_zero] using h
  have hi : Tendsto (fun _ : P => (0 : ℝ)) pFilter (𝓝 (ξP.im * W)) := by
    have h := (Complex.continuous_im.tendsto _).comp hLim
    simpa only [Function.comp_def,Complex.mul_im,Complex.ofReal_re,Complex.ofReal_im,mul_zero,zero_add] using h
  have hzero : ξP.im * W = 0 := tendsto_nhds_unique hi tendsto_const_nhds
  have hfloor : b/C ≤ ξP.re * W := ge_of_tendsto hr hLower
  have hWp : 0 < W := by
    by_contra! h
    have eq : W = 0 := le_antisymm h hW
    rw [eq,mul_zero] at hfloor
    exact (not_le_of_gt (div_pos hb hC)) hfloor
  have hlo : b/(C*W) ≤ ξP.re := by
    apply (div_le_iff₀ (mul_pos hC hWp)).2
    calc
      b ≤ (ξP.re*W)*C := (div_le_iff₀ hC).1 hfloor
      _ = ξP.re*(C*W) := by ring
  have him : ξP.im = 0 := (mul_eq_zero.mp hzero).resolve_right hWp.ne'
  rw [←hSame]
  exact ⟨hWp,hlo,(div_pos hb (mul_pos hC hWp)).trans_le hlo,him⟩

end
end XuGap.NativeWardScalar947
#print axioms XuGap.NativeWardScalar947.actual_rotated_scalar_equal
#print axioms XuGap.NativeWardScalar947.actual_roster_complex_lower

