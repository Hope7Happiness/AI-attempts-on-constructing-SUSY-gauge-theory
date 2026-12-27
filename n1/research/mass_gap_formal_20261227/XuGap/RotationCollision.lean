import XuGap.RotationHomotopy

/-!
# Shrinking a rotation shell beside a closed point field

I indexes finite linear combinations of separated spectator probes.
The signed charge moved to the spectators is included in move.
Only the undifferentiated Wilson remainder is assumed small. The
subspace of the truncation is fixed before varying n or the probes.
-/
open Filter Topology
noncomputable section
namespace XuGap

variable {V T W I : Type*} [AddCommGroup V] [Module ℂ V]
  [AddCommGroup T] [Module ℂ T] [AddCommGroup W] [Module ℂ W]

/-- Input Ward identities and short-distance data for one rotation.
W is the space of admissible shell families. In probe n the family
is sampled at the nth radius and paired with the central field. -/
structure RotationShell (R : RotationFields V) (F : RotationTests T)
    (φ : T →ₗ[ℂ] V →ₗ[ℂ] W) (I : Type*) where
  qShell : Module.End ℂ W
  sign : Module.End ℂ W
  rotation : Module.End ℂ V
  c : ℂ
  hc : c ≠ 0
  hq : ∀ h v, φ h (R.q v) = qShell (φ h v)
  hp : ∀ i h v, φ h (R.p i v) = -φ (F.p i h) v
  hd : ∀ i h v, φ h (R.d i v) = -φ (F.d i h) v
  eval : V →ₗ[ℂ] I → ℂ
  separates : Function.Injective eval
  probe : ℕ → W →ₗ[ℂ] V →ₗ[ℂ] I → ℂ
  move : I → I
  pointWard : ∀ Y i, eval (R.q Y) i = eval Y (move i)
  shellWard : ∀ A O i, ∀ᶠ n in atTop,
    probe n (qShell A) O i + probe n (sign A) (R.q O) i = probe n A O (move i)
  rotationWard : ∀ O i, ∀ᶠ n in atTop,
    probe n (R.flux F φ) O i = eval (c • rotation O) i
  wilson : ∀ A O, ∃ (E : Submodule ℂ V) (_ : FiniteDimensional ℂ E) (Y : ℕ → E),
    ∀ i, Tendsto (fun n => probe n A O i - eval (Y n) i) atTop (𝓝 0)

variable {R : RotationFields V} {F : RotationTests T} {φ : T →ₗ[ℂ] V →ₗ[ℂ] W}
  (S : RotationShell R F φ I)

/-- A pointwise limit in all the probes stays in the image of the
fixed truncation. The space of all point fields need not have a norm. -/
theorem RotationShell.closed_image (E : Submodule ℂ V) [FiniteDimensional ℂ E]
    (Y : ℕ → E) (v : V)
    (h : ∀ i, Tendsto (fun n => S.eval (R.q (Y n)) i) atTop (𝓝 (S.eval v i))) :
    ∃ y : E, R.q y = v := by
  let L := (S.eval.comp R.q).comp E.subtype
  have hL : Tendsto (fun n => L (Y n)) atTop (𝓝 (S.eval v)) :=
    tendsto_pi_nhds.mpr h
  haveI := LinearMap.finiteDimensional_range L
  have hv : S.eval v ∈ LinearMap.range L :=
    (LinearMap.range L).closed_of_finiteDimensional.mem_of_tendsto hL
      (Eventually.of_forall fun n => ⟨Y n, rfl⟩)
  obtain ⟨y, hy⟩ := LinearMap.mem_range.mp hv
  exact ⟨y, S.separates hy⟩

theorem RotationShell.varied_remainder (A : W) (O : V) (ho : R.q O = 0) :
    ∃ (E : Submodule ℂ V) (_ : FiniteDimensional ℂ E) (Y : ℕ → E),
      ∀ i, Tendsto (fun n => S.probe n (S.qShell A) O i - S.eval (R.q (Y n)) i)
        atTop (𝓝 0) := by
  obtain ⟨E, he, Y, h⟩ := S.wilson A O
  refine ⟨E, he, Y, fun i => (h (S.move i)).congr' ?_⟩
  filter_upwards [S.shellWard A O i] with n hn
  simp only [ho, map_zero, Pi.zero_apply, add_zero] at hn
  rw [hn, S.pointWard]

/-- Rotation acts trivially in the cohomology of point fields. -/
theorem RotationShell.point_rotation (O : V) (ho : R.q O = 0) :
    ∃ y, R.q y = S.rotation O := by
  obtain ⟨A, hA⟩ := R.flux_primitive F φ S.qShell S.hq S.hp S.hd
  obtain ⟨E, hE, Y, h⟩ := S.varied_remainder A O ho
  have lim (i : I) : Tendsto (fun n => S.eval (R.q (Y n)) i) atTop
      (𝓝 (S.eval (S.c • S.rotation O) i)) := by
    have hw : Tendsto (fun n => S.probe n (S.qShell A) O i) atTop
        (𝓝 (S.eval (S.c • S.rotation O) i)) := by
      rw [hA]
      exact tendsto_const_nhds.congr' ((S.rotationWard O i).mono fun _ h => h.symm)
    simpa only [sub_sub_cancel, sub_zero] using hw.sub (h i)
  obtain ⟨y, hy⟩ := S.closed_image E Y _ lim
  exact ⟨S.c⁻¹ • (y : V), by rw [map_smul, hy, inv_smul_smul₀ S.hc]⟩

theorem RotationShell.weight_exact (O : V) (ho : R.q O = 0) (t : ℂ) (ht : t ≠ 0)
    (hw : S.rotation O = t • O) :
    ∃ y, R.q y = O := by
  obtain ⟨y, hy⟩ := S.point_rotation O ho
  exact ⟨t⁻¹ • y, by rw [map_smul, hy, hw, inv_smul_smul₀ ht]⟩

/-- At the collision Φ₀ − ξ 1 = qY and qU₀ = ∂Φ₀.
Both α+ entries have nonzero left Cartan weight. -/
theorem RotationShell.collision (Φ one Y : V) (ξ : ℂ) (U : Fin 2 → V)
    (hu : ∀ i, R.q (U i) = R.p i Φ)
    (hΦ : Φ - ξ • one = R.q Y) (h1 : ∀ i, R.p i one = 0)
    (t : Fin 2 → ℂ) (ht : ∀ i, t i ≠ 0)
    (hw : ∀ i, S.rotation (U i - R.p i Y) = t i • (U i - R.p i Y)) :
    ∃ Z : Fin 2 → V, ∀ i, U i = R.p i Y + R.q (Z i) := by
  have hc (i : Fin 2) : R.q (U i - R.p i Y) = 0 := by
    rw [map_sub, hu, R.qp, ← hΦ, map_sub, map_smul, h1, smul_zero, sub_zero, sub_self]
  choose Z hZ using fun i => S.weight_exact _ (hc i) _ (ht i) (hw i)
  exact ⟨Z, fun i => by rw [hZ, add_sub_cancel]⟩

#print axioms XuGap.RotationShell.closed_image
#print axioms XuGap.RotationShell.varied_remainder
#print axioms XuGap.RotationShell.point_rotation
#print axioms XuGap.RotationShell.weight_exact
#print axioms XuGap.RotationShell.collision

end XuGap
