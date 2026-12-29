import XuGap.NativeOriginalB7TensorRay947
noncomputable section
open scoped ComplexConjugate InnerProductSpace
namespace XuGap
variable {V τ : Type} [AddCommGroup V] [Module ℂ V]
    {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    {Λ ι : Type} [Group Λ] [TopologicalSpace Λ] {J : JointSpectrum H}
    {Z : ContinuumSector J Λ ι} {F : PointMultiplet Z.fields.susy V τ}
    {C : MultipletChart Z F}
variable [MeasurableSpace Λ] {B : SpinKinematics Z.action}
    {R : PointLorentz C B} (Y : SpecialTensor R)
    (p₀ : ∀ i j, C.HasParity false (F.J i j))
variable {E₁ E₂ I : Type}
    [NormedAddCommGroup E₁] [InnerProductSpace ℂ E₁] [FiniteDimensional ℂ E₁]
    [NormedAddCommGroup E₂] [InnerProductSpace ℂ E₂] [FiniteDimensional ℂ E₂]
    {Δ : AngularExpansion UnitSphere₃ E₁ E₂} {P₀ : Separated I V}
    {S : DottedSpin V WeylPair} {K : UnitGradient Δ S P₀ (H →L[ℂ] H)}
    {L : FinitePart} {one : V} {v : ℂ}
variable (a : CommonCollision (nativeOriginalOldSpinMultiplet Y p₀) K L one v)
variable (p : (nativeOriginalOldSpinMultiplet Y p₀).tensorFields)
variable (P : PointParity R) (h : R.Weights)
variable (faithful : Function.Injective B.matrix)
    (hCent : R.act B.central = P.sign)
variable {w : Momentum} {s : V}

/-- Per-ray actual source data, all relative to one preselected
common collision and one gradient. The old shell is explicitly
measured, not inferred from a newer line conclusion. -/
structure NativeOriginalB7RaySource (u : WeylPair) (hu : spinRay u 0 = 1)
    (E W I' : Type) [AddCommGroup E] [Module ℂ E] [AddCommGroup W] [Module ℂ W] where
  T : RotationTests E
  φ : E →ₗ[ℂ] V →ₗ[ℂ] W
  shell : RotationShell ((nativeOriginalOldSpinMultiplet Y p₀).rotationFields hu) T φ I'
  cartan : (nativeOriginalOldSpinMultiplet Y p₀).cartan shell
  mean : MeanWard F u a.Φ
  same : a.U.word (conj u) = mean.U
  motion : AngularMotion Δ K.N (conj u) (F.nullD u) (F.rightHook.q (oppositeColumn u))
  stabilizer : AngularStabilizer motion ((B.rest hu).pointBoost P h) K.w
  shared : C.sharedRay mean.U motion.U (Δ.ev K.w) ((1/2:ℝ) • spatialPart w) s u
  M : WilsonWord (H →L[ℂ] H)
  m : ℕ
  radial : WilsonAlong J m M (Y.logPrimitive u ((1/2:ℝ) • spatialPart w) s)

include faithful hCent in
omit [FiniteDimensional ℂ E₁] in
/-- This is the literal originally graded a.rays target, not a
numbering replacement. The same K is fixed for all normalized u. -/
theorem nativeOriginalB7Rays
    (source : ∀ u, ∀ hu : spinRay u 0 = 1, ⟪w,spinRay u⟫_ℝ = 0 →
      ∃ (E W I' : Type) (_ : AddCommGroup E) (_ : Module ℂ E)
        (_ : AddCommGroup W) (_ : Module ℂ W),
      Nonempty (NativeOriginalB7RaySource (w:=w) (s:=s) Y p₀ a P h u hu E W I')) :
    a.rays p w s := by
  intro u hu orth
  obtain ⟨E,W,I',_,_,_,_,⟨z⟩⟩ := source u hu orth
  refine ⟨E,W,I',inferInstance,inferInstance,inferInstance,inferInstance,⟨?_⟩⟩
  exact nativeOriginalB7TensorRay Y p₀ hu a p (B.rest hu) P h faithful hCent z.motion
    z.shell z.cartan z.mean z.same z.stabilizer z.shared z.M z.m z.radial

#print axioms XuGap.nativeOriginalB7Rays
end XuGap
