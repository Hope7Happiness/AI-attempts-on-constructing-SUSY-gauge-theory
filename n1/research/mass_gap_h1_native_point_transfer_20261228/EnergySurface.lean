import D4Bridge.WordEnergy

/-! The three families of comparisons use the physical words and the same signed, unprojected spacetime measurements. -/
noncomputable section
open MeasureTheory Filter Topology Set Metric
open scoped InnerProductSpace
namespace XuGap.NativeSchwartz

set_option maxHeartbeats 600000

open scoped ComplexConjugate ENNReal Classical
variable {V τ : Type} [AddCommGroup V] [Module ℂ V]
    {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    {Λ ι : Type} [Group Λ] [TopologicalSpace Λ] {J : JointSpectrum H}
    {Z : ContinuumSector J Λ ι} {F : PointMultiplet Z.fields.susy V τ}
    {C : MultipletChart Z F}


variable {α : Type} {G : SphereFlows α} {ρ : SphereLaw}
    {E : Type} [NormedAddCommGroup E] [InnerProductSpace ℂ E]
    {A : AngleModes ρ G E}
    [MeasurableSpace Λ] {B : SpinKinematics Z.action} {R : PointLorentz C B}
    {Y : SpecialTensor R} {s : V}
    {O O' : WilsonTable E V}
variable {l : V}
theorem energy_surface (T : CapLift Z.action) (src : ScalarSource C s l) (P : PointParity R) :
    surfaceProbes (wordEnergy C) Y A O s ↔ SurfaceRemainders Y A O s := by
  have grad (ω : UnitSphere₃) (hw : ω.val 0 = 0) (i : Fin 2) :=
    let e := F.oneForm_odd (spaceVector (halfSite ω)) (spinUnit i)
    fun K : ℝ → V => word_energy_iff (K := K) (C := C)
      (C.annular_N src.scalar.1 e (halfSite_ne hw))
      (measured_N_match C src.scalar.1 e (halfSite_ne hw))
  have cur (ω : UnitSphere₃) (hw : ω.val 0 = 0) (u : WeylPair) :=
    fun K : ℝ → V => word_energy_iff (K := K) (C := C)
      (C.annular_current (halfSite_ne hw) src.scalar.1 u)
      (measured_current_match C src.scalar.1 (F.current_odd u) (halfSite_ne hw))
  have prim (ω : UnitSphere₃) (hw : ω.val 0 = 0) (u : WeylPair) (hu : spinRay u 0 = 1)
      (hp : ⟪ω.val,spinRay u⟫_ℝ = 0) :=
    let a := Y.motion T src P.axial (B.rest hu) (halfSite_normal hw hp)
    fun K : ℝ → V => word_energy_iff (K := K) (C := C) (C.annular_M a (halfSite_ne hw))
      (measured_M_match C a.scalar a.current a.velocity a.primitive (halfSite_ne hw))
  constructor
  · rintro ⟨hi,hg,hc,hr⟩
    exact ⟨hi,fun ω hw i => (grad ω hw i _).mp (hg ω hw i),
      fun ω hw u hu hp => (cur ω hw u _).mp (hc ω hw u hu hp),
      fun ω hw u hu hp => (prim ω hw u hu hp _).mp (hr ω hw u hu hp)⟩
  · intro b
    exact ⟨b.local_c,fun ω hw i => (grad ω hw i _).mpr (b.gradient ω hw i),
      fun ω hw u hu hp => (cur ω hw u _).mpr (b.current ω hw u hu hp),
      fun ω hw u hu hp => (prim ω hw u hu hp _).mpr (b.curl ω hw u hu hp)⟩

#print axioms XuGap.NativeSchwartz.energy_surface
end XuGap.NativeSchwartz
