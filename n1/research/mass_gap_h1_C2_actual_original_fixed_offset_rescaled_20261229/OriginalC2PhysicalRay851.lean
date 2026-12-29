import XuGap.PhysicalCircle
import XuGap.LowWords
import XuGap.ActualRadial

/-! The fixed primitive and reciprocal-radius family attached to the same
actual physical ray delivered by the original B2 common collision.
No new independent field, frame, cutoff, expansion, or growth hypothesis. -/
noncomputable section
open MeasureTheory Filter Topology Set
open scoped ComplexConjugate InnerProductSpace
namespace XuGap
set_option maxHeartbeats 1200000
variable {V τ H Λ ι:Type} [AddCommGroup V] [Module ℂ V]
    [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    [Group Λ] [TopologicalSpace Λ] {J:JointSpectrum H}
    {Z:ContinuumSector J Λ ι} {F:PointMultiplet Z.fields.susy V τ}
    {C:MultipletChart Z F} {v:ℂ} {w:Momentum}
    (d:PhysicalCircle C v w) (T:CapLift Z.action)
    {u:WeylPair} (hu:spinRay u 0=1) (hw:⟪w,spinRay u⟫_ℝ=0)
include T hu hw in
/-- One actual normalized ray supplies its fixed weight-two primitive,
uniform separated rH family for M and W, and both scaled odd variations.
The existential K is before every radius and every later transfer test. -/
theorem originalC2PhysicalRay:
    ∃ (z:WeylPair) (b:V)
      (_M:MovingSite F d.x u z d.f (F.rayCurrent u) (F.oneForm (spaceVector d.x) (conj u)) b)
      (_L:LineFrame C d.x u d.f (F.rayCurrent u) (F.oneForm (spaceVector d.x) (conj u)) b)
      (h:PhysicalMatch C d.x d.s u z d.K),
      spinRay (conj z) 0=1 ∧
      UniformSlice Z (1+‖d.x‖) false
        (C.scaledM d.x d.f (F.rayCurrent u) (F.oneForm (spaceVector d.x) (conj u)) b) ∧
      UniformSlice Z (1+‖d.x‖) true
        (fun e=>magnify (9/2) (C.lineW d.x d.f (F.rayCurrent u) (e:ℝ)⁻¹) e) ∧
      (∃ K,∀ e:GapScale,Nonempty (EvenShellFamily (fun E=>J.interior (E*e))
         (Z.fields.vacuum:H) 2 K (spinRay u)
         (sliceTranslate J e (C.scaledM d.x d.f (F.rayCurrent u)
           (F.oneForm (spaceVector d.x) (conj u)) b e)))) ∧
      ∀ (χ:CompactTransfer) (R S:ℝ) (_:TransferPatch χ (spinRay u) R),
        ShellEstimate J.interior (Z.fields.vacuum:H) S 3 (1/2) (Z.shell.read χ.test h.B) ∧
        RadialShell J.interior (Z.fields.vacuum:H) S (C.outerM χ d.x d.f u b) ∧
        ShellEstimate J.interior (Z.fields.vacuum:H) S (7/2) (3/2) (C.outerW χ d.x d.f u) := by
  obtain ⟨z,b,hz,M,⟨L⟩,⟨h⟩⟩:=d.data u hu hw
  have hM:=L.even d.nonzero
  refine ⟨z,b,M,L,h,hz,?_,?_,hM.family T hu,?_⟩
  · exact MultipletChart.uniformM d.nonzero L.lab.scalar L.lab.current L.lab.velocity L.lab.primitive
  · exact MultipletChart.uniformW d.nonzero L.lab.scalar L.lab.current
  · intro χ R S p
    exact ⟨h.even.shell T p,MultipletChart.radialM M d.nonzero T L.frame.lab p hM,
      MultipletChart.endpointW d.nonzero L.lab.scalar L.lab.current p⟩

#print axioms XuGap.originalC2PhysicalRay
end XuGap
