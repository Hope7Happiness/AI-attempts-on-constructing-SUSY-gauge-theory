import XuGap.PolynomialOrbitLift
import XuGap.CartesianTable
import XuGap.PlaneSpeed
import XuGap.GivensSphere
noncomputable section
open scoped InnerProductSpace ComplexConjugate
namespace XuGap

/-- The actual original angular provider uses all sixteen coordinate
plane speeds. No independent speed-turn or boost action remains. -/
def actualOriginalSpeedTurn944 (S : Momentum ≃ₗᵢ[ℝ] Momentum) :
    SpeedTurn euclideanFlows S :=
  euclideanFlows_axes.turn S

variable {H Λ ι : Type}
    [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    [Group Λ] [TopologicalSpace Λ] [MeasurableSpace Λ] {J : JointSpectrum H}
    {Z : ContinuumSector J Λ ι} (B : SpinKinematics Z.action)

attribute [local instance] sphere_compact angularHilbert_finite

def actualOriginalOrbital944 (d : ℕ) : OrbitalLift (cartesianModes d) B :=
  (cartesianTable d).orbitLift actualOriginalSpeedTurn944 B

theorem actualOriginalOrbital_read944 (d : ℕ) (g : Λ) :
    (actualOriginalOrbital944 B d).T g =
    (cartesianTable d).pull (Z.action.positionEntry g) := rfl

#print axioms XuGap.actualOriginalSpeedTurn944
#print axioms XuGap.actualOriginalOrbital944
#print axioms XuGap.actualOriginalOrbital_read944
end XuGap
