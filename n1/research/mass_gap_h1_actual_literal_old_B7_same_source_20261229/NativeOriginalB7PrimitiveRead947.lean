import XuGap.SurfaceCircles
import XuGap.PrimitiveRead
import XuGap.WeylCircles

noncomputable section
open scoped InnerProductSpace ComplexConjugate
namespace XuGap
variable {V τ : Type} [AddCommGroup V] [Module ℂ V]
    {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    {Λ ι : Type} [Group Λ] [TopologicalSpace Λ] {J : JointSpectrum H}
    {Z : ContinuumSector J Λ ι} {F : PointMultiplet Z.fields.susy V τ}
    {C : MultipletChart Z F}

theorem nativeOriginal_spinPartner_opposite (u : WeylPair) :
    spinPartner (conj u) = oppositeColumn u := by
  ext i
  fin_cases i <;> simp [spinPartner,oppositeColumn]

theorem nativeOriginal_slotB_curlPart (d z : WeylPair) (b : V) (i k : Fin 2) (y : WeylPair) :
    F.slotB d z b i y k = F.curlPart d z b i k y := rfl

/-- The older B7 moving primitive and the ordered-surface velocity are
literally the same four-vector contraction, with the original signs. -/
theorem nativeOriginal_movingPrimitive_velocityB (w : Momentum) (u z : WeylPair) (b : V) :
    F.movingPrimitive w u z b = F.velocityB u z b w := by
  simp only [PointMultiplet.movingPrimitive,PointMultiplet.velocityB,PointMultiplet.columnB,
    directionRead,spinEval,nativeOriginal_slotB_curlPart,Finset.smul_sum,← Finset.sum_add_distrib]
  apply Finset.sum_congr rfl
  intro j _
  unfold pauliRead
  split_ifs <;> module

#print axioms XuGap.nativeOriginal_spinPartner_opposite
#print axioms XuGap.nativeOriginal_slotB_curlPart
#print axioms XuGap.nativeOriginal_movingPrimitive_velocityB
end XuGap
