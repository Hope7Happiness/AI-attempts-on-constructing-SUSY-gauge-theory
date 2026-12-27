import XuGap.MotionLimit

/-!
# The integrated gradient is one linear function of the dotted spinor

Keep the moving displacement and the scalar field fixed while varying
the dotted charge in a. No linear dependence of the second primitive
or of the retained null direction is asserted.
-/
open MeasureTheory Filter Topology
noncomputable section
namespace XuGap

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H]
  {D : Submodule ℂ H} {S : Superalgebra D} (F : FZ S)

/-- The two dotted charges acting on a fixed displacement of J. -/
def FZ.displacement (d : Fin 2 × Fin 2 → ℂ) : (Fin 2 → ℂ) →ₗ[ℂ] Module.End ℂ D where
  toFun z := ∑ i, d i • F.c₁ • ∑ j, z j • S.dotted j false (F.J i.1 i.2)
  map_add' z w := by simp only [Pi.add_apply, add_smul, Finset.sum_add_distrib, smul_add]
  map_smul' c z := by
    simp only [Pi.smul_apply, smul_eq_mul, mul_smul, RingHom.id_apply, Finset.smul_sum]
    refine Finset.sum_congr rfl (fun i _ => ?_)
    refine Finset.sum_congr rfl (fun j _ => ?_)
    rw [smul_comm c (d i), smul_comm c F.c₁]

theorem FZ.displacement_plus (d : Fin 2 × Fin 2 → ℂ) :
    F.displacement d (Pi.single 0 1) = F.oneForm d := by
  simp [FZ.displacement, FZ.oneForm, FZ.a, Fin.sum_univ_two, Pi.single_apply]

variable {R E Z : Type} [Ring R] [Algebra ℂ R] [NormedAddCommGroup E] [NormedSpace ℂ E]
  [AddCommGroup Z] [Module ℂ Z]

/-- Data before choosing a retained component. The scalar entries
are the centered smears, in their indicated order. -/
structure RayGradient (R E Z : Type) [Ring R] [Algebra ℂ R] [NormedAddCommGroup E]
    [NormedSpace ℂ E] [AddCommGroup Z] [Module ℂ Z] where
  x : ℕ → ℝ → R
  y : ℕ → ℝ → R
  ex : ℕ → ℝ → Z →ₗ[ℂ] R
  ey : ℕ → ℝ → Z →ₗ[ℂ] R
  read : ℕ → R →ₗ[ℂ] E

variable (G : RayGradient R E Z)

def RayGradient.word (j : ℕ) (t : ℝ) : Z →ₗ[ℂ] E :=
  (halfDistance t : ℂ) • (G.read j).comp
    ((LinearMap.mulRight ℂ (G.y j t)).comp (G.ex j t) -
     (LinearMap.mulLeft ℂ (G.x j t)).comp (G.ey j t))

theorem RayGradient.word_apply (j : ℕ) (t : ℝ) (z : Z) :
    G.word j t z = (halfDistance t : ℂ) •
      G.read j (G.ex j t z * G.y j t - G.x j t * G.ey j t z) := rfl

variable {b : ℝ} (hb : 0 ≤ b) (N : Z → ℝ → E)
  (limit : ∀ z, RayLimit b (fun j t => G.word j t z) (N z))

def RayGradient.integrated (hb : 0 ≤ b)
    (limit : ∀ z, RayLimit b (fun j t => G.word j t z) (N z)) : Z →ₗ[ℂ] E where
  toFun z := ∫ t in (0:ℝ)..b, N z t
  map_add' z w := by
    refine tendsto_nhds_unique ((limit (z+w)).integral hb)
      ((((limit z).integral hb).add ((limit w).integral hb)).congr' ?_)
    filter_upwards with j
    rw [← intervalIntegral.integral_add ((limit z).smear hb j) ((limit w).smear hb j)]
    simp only [map_add]
  map_smul' c z := by
    refine tendsto_nhds_unique ((limit (c • z)).integral hb)
      ((((limit z).integral hb).const_smul c).congr' ?_)
    filter_upwards with j
    rw [← intervalIntegral.integral_smul]
    simp only [map_smul]

variable {V Y : Type} [NormedAddCommGroup V] [NormedSpace ℝ V]
  [NormedAddCommGroup Y] [NormedSpace ℂ Y] {p q : E →L[ℂ] Y} {v : ℂ}
  (A : MotionLimit R V v p q b)

/-- One frame comparison on the individual smears, before products. -/
def RayGradient.Realizes (z : Z) : Prop :=
  ∀ j t, let u := halfDistance t
    G.x j t = (((A.A j).x u).center v).s ∧
    G.y j t = (((A.A j).y (-u)).center v).s ∧
    G.ex j t z = ((A.A j).x u).e ∧ G.ey j t z = ((A.A j).y (-u)).e ∧
    G.read j = (A.A j).lift

theorem RayGradient.matches (z : Z) (hz : G.Realizes A z) :
    G.integrated N hb limit z = ∫ t in (0:ℝ)..b, A.N t := by
  refine tendsto_nhds_unique ((limit z).integral hb) ((A.gradient.integral hb).congr' ?_)
  filter_upwards with j
  apply intervalIntegral.integral_congr
  intro t _
  obtain ⟨hx,hy,he,hf,hr⟩ := hz j t
  change (A.A j).N t = G.word j t z
  rw [G.word_apply, hx, hy, he, hf, hr]
  rfl

#print axioms XuGap.FZ.displacement_plus
#print axioms XuGap.RayGradient.word_apply
#print axioms XuGap.RayGradient.matches

end XuGap
