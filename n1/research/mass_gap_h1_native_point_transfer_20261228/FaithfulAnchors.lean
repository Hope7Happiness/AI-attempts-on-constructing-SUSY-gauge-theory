import D4Bridge.FaithfulSamples
import XuGap.ActualFaithfulScalarLabelAnchors
import XuGap.PointFirst
import XuGap.IdentitySmear
import XuGap.ChartTrajectory

/-! The scalar and unit are taken in the same quotient of the original label space. Their normalization is fixed before choosing angular tests. -/
noncomputable section
open MeasureTheory Filter Topology Set
open scoped InnerProductSpace ComplexConjugate ENNReal Classical
namespace XuGap.NativeSchwartz

set_option maxHeartbeats 600000

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    {Λ ι : Type} [Group Λ] [TopologicalSpace Λ] {J : JointSpectrum H}

variable (Z : ContinuumSector J Λ ι) (K : ActualOperators8Labels Z.fields)
    (A : ActualFreeFZAnchors Z.fields) (L : ActualFreeLabelClosure Z.fields)
local notation "CT" => actualFaithfulChart Z K A L
local notation "FT" => actualFaithfulPointMultiplet Z.fields K A
local notation "VT" => ActualFaithfulFieldSpace Z.fields K A

variable (D : ActualFreeScalarAnchors Z A)

theorem faithful_scalar : PointScalar (FT) (actualFaithfulScalar Z K A D) :=
  ⟨actualFaithfulScalar_odd Z K A D,actualFaithfulScalar_real Z K A D⟩

theorem faithful_one : ScalarIdentity (FT) (actualFaithfulOne Z K A D) :=
  ⟨actualFaithfulOne_odd Z K A D,fun t => ⟨_,actualFaithfulOne_real Z K A D t⟩⟩

theorem faithful_mass : (CT).normalizedUnit (actualFaithfulOne Z K A D) :=
  actualFaithfulOne_compact Z K A L D

theorem faithful_vacuum (i : ι) :
    (CT).mean (actualFaithfulLabel Z K A i) =
      (Z.fields.form i).read 0 Z.fields.vacuum Z.fields.vacuum :=
  faithful_sample Z K A L i _ _

#print axioms XuGap.NativeSchwartz.faithful_scalar
#print axioms XuGap.NativeSchwartz.faithful_one
#print axioms XuGap.NativeSchwartz.faithful_mass
#print axioms XuGap.NativeSchwartz.faithful_vacuum
end XuGap.NativeSchwartz
