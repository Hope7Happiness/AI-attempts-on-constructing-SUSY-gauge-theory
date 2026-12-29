import XuGap.PointParity

noncomputable section
open scoped ComplexConjugate InnerProductSpace
namespace XuGap.NativeOriginalSpectatorRead947

variable {V τ : Type} [AddCommGroup V] [Module ℂ V]
    {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    {Λ ι : Type} [Group Λ] [TopologicalSpace Λ] {J : JointSpectrum H}
    {Z : ContinuumSector J Λ ι} {F : PointMultiplet Z.fields.susy V τ}
    {C : MultipletChart Z F}
    [MeasurableSpace Λ] {B : SpinKinematics Z.action} {R : PointLorentz C B}
    (P : PointParity R)

/-- Literal original undotted odd parity, from the same faithful
point test detector and the actual F.hQ. -/
theorem undotted_odd (j : Fin 2) (v : V) :
    P.sign (F.Q j v) = -F.Q j (P.sign v) := by
  apply F.detects
  intro i p
  cases p <;> simp [P.test,F.hQ]

#print axioms XuGap.NativeOriginalSpectatorRead947.undotted_odd
end XuGap.NativeOriginalSpectatorRead947
