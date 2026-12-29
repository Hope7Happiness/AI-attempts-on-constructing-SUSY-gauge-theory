import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.LinearAlgebra.Pi
import Mathlib.Data.Complex.Basic
import Mathlib.Tactic

namespace XuGap.NativeRingNeutralRank947
noncomputable section

/-- Coordinates on the actual free spin-one multiplicity space
in Ring Lemma5(b), in the order U,G,P. The cubic shell of C0 with
g=z₁ z₂² on the highest-weight component has projected values
0,-4 Z111,0. The primitive of Z111 is absent. -/
def gCoefficient : (Fin 3 → ℂ) →ₗ[ℂ] ℂ := LinearMap.proj (1 : Fin 3)

def pureU : Fin 3 → ℂ := Pi.single (0 : Fin 3) 1

theorem gPlane_rank : Module.finrank ℂ (LinearMap.ker gCoefficient) = 2 := by
  have hsurj : Function.Surjective gCoefficient := by
    intro y
    exact ⟨fun _ => y,rfl⟩
  have hr : LinearMap.range gCoefficient = ⊤ := LinearMap.range_eq_top.mpr hsurj
  have hh := LinearMap.finrank_range_add_finrank_ker gCoefficient
  rw [hr,finrank_top,Module.finrank_self,Module.finrank_pi, Fintype.card_fin] at hh
  omega

/-- No mere rank-count of free cohomology: the actual forbidden
cubic shell eliminates G in the entire physical image-limit
multiplicity space, so its rank two forces the PURE U direction. -/
theorem actual_forbidden_cubic_pureU
    (T : Submodule ℂ (Fin 3 → ℂ)) (hT : Module.finrank ℂ T = 2)
    (hForbidden : ∀ t ∈ T, (-4 : ℂ) * t 1 = 0) :
    T = LinearMap.ker gCoefficient ∧ pureU ∈ T := by
  have hle : T ≤ LinearMap.ker gCoefficient := by
    intro t ht
    rw [LinearMap.mem_ker]
    change t 1 = 0
    exact (mul_eq_zero.mp (hForbidden t ht)).resolve_left (by norm_num)
  have he : T = LinearMap.ker gCoefficient :=
    Submodule.eq_of_le_of_finrank_le hle (by rw [gPlane_rank,hT])
  refine ⟨he,?_⟩
  rw [he,LinearMap.mem_ker]
  change pureU 1 = 0
  simp [pureU,Pi.single_eq_of_ne (by decide : (1 : Fin 3) ≠ 0)]

variable {E E0 F Y : Type*} [AddCommGroup E] [Module ℂ E]
  [FiniteDimensional ℂ E] [AddCommGroup E0] [Module ℂ E0]
  [AddCommGroup F] [Module ℂ F]
  [AddCommGroup Y] [Module ℂ Y]

/-- Ring(13) in the original scalar neutral block. The physical
moving q-image and q-kernel have their actual finite ranks in the
common free coordinate space. The cubic shell forces pure U, and
the exact linear shell of X111 with U22 is -6 S². Thus the one
extra free class is actually in the physical q-image limit. -/
theorem actual_neutral_exact_from_shells
    (T : Submodule ℂ (Fin 3 → ℂ)) (hT : Module.finrank ℂ T = 2)
    (hForbidden : ∀ t ∈ T, (-4 : ℂ) * t 1 = 0)
    (L : (Fin 3 → ℂ) →ₗ[ℂ] E0) (S2 : E0)
    (B0 Z0 B_lim Z_lim : Submodule ℂ E0)
    (hLinear : L pureU = (-6 : ℂ) • S2)
    (hHits : ∀ t ∈ T, L t ∈ B_lim)
    (hFree : Z0 = B0 ⊔ ℂ ∙ S2)
    (hB0 : B0 ≤ B_lim) (hBZ : B_lim ≤ Z_lim) (hZ0 : Z_lim ≤ Z0)
    (b : Y →ₗ[ℂ] E) (q : E →ₗ[ℂ] F)
    (hsquare : q.comp b = 0)
    (hBdim : Module.finrank ℂ B_lim = Module.finrank ℂ (LinearMap.range b))
    (hZdim : Module.finrank ℂ Z_lim = Module.finrank ℂ (LinearMap.ker q)) :
    LinearMap.range b = LinearMap.ker q ∧ ∀ x, q x = 0 → ∃ y, b y = x := by
  have hU : pureU ∈ T := (actual_forbidden_cubic_pureU T hT hForbidden).2
  have hS : S2 ∈ B_lim := by
    have h := hHits pureU hU
    rw [hLinear] at h
    have h' := B_lim.smul_mem ((-6 : ℂ)⁻¹) h
    simpa only [smul_smul, inv_mul_cancel₀ (by norm_num : (-6 : ℂ) ≠ 0),one_smul] using h'
  have hspan : (ℂ ∙ S2) ≤ B_lim := (Submodule.span_singleton_le_iff_mem S2 B_lim).mpr hS
  have htop : Z0 ≤ B_lim := by rw [hFree]; exact sup_le hB0 hspan
  have hsame : B_lim = Z_lim := le_antisymm hBZ (hZ0.trans htop)
  have hle : LinearMap.range b ≤ LinearMap.ker q := by
    rintro _ ⟨y,rfl⟩
    rw [LinearMap.mem_ker]
    have e := LinearMap.congr_fun hsquare y
    simpa only [LinearMap.comp_apply,LinearMap.zero_apply] using e
  have heq : LinearMap.range b = LinearMap.ker q :=
    Submodule.eq_of_le_of_finrank_le hle (by rw [←hBdim,←hZdim,hsame])
  refine ⟨heq,fun x hx => ?_⟩
  exact LinearMap.mem_range.mp (heq.symm ▸ LinearMap.mem_ker.mpr hx)

end
end XuGap.NativeRingNeutralRank947
#print axioms XuGap.NativeRingNeutralRank947.gPlane_rank
#print axioms XuGap.NativeRingNeutralRank947.actual_forbidden_cubic_pureU
#print axioms XuGap.NativeRingNeutralRank947.actual_neutral_exact_from_shells

