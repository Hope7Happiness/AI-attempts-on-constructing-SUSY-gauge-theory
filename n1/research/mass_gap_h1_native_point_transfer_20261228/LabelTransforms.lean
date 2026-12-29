import D4Bridge.LabelSums
import D4Bridge.AxialGeneration

/-! Three transformations of finitely supported label sums detect the current and the primitive in the actual quotient. Both test vectors remain arbitrary. -/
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

variable [MeasurableSpace Λ] (B : SpinKinematics Z.action)

def labelAxial (g : Λ) : Prop :=
  ∀ (i j : Fin 2) (a b : J.resolution.smooth),
    let h := labelValue Z (Z.action.transform g a) (Z.action.transform g b)
    let u := B.row g (spinUnit i,spinUnit j)
    labelValue Z a b (A.J i j) =
      spinColumn (fun r => spinColumn (fun t => h (A.J r t))) u.1 u.2

def labelPrimitive (g : Λ) (t : ℂ) : Prop :=
  ∀ (a b : J.resolution.smooth),
    labelValue Z a b A.Bstar =
      (conj t)^4 * labelValue Z (Z.action.transform g a) (Z.action.transform g b) A.Bstar

def labelTransforms : Prop :=
  ∃ d u w : Λ, B.matrix d = torusSpin spinFrequency ∧ B.matrix u = upperSpin 1 ∧
    B.matrix w (spinUnit 0) = spinUnit 1 ∧
    (labelAxial Z A B d ∧ labelPrimitive Z A d spinFrequency) ∧
    (labelAxial Z A B u ∧ labelPrimitive Z A u 1) ∧ labelAxial Z A B w

theorem faithful_axial (g : Λ) :
    axialTable (CT) B g ↔ labelAxial Z A B g := by
  have hx (i j : Fin 2) (a b : J.resolution.smooth) :
      (CT).formAt a b ((FT).J i j) = labelValue Z a b (A.J i j) :=
    faithful_row Z K A L (A.J i j) a b
  unfold axialTable MultipletChart.contravariant labelAxial
  change (∀ i j a b, (CT).formAt a b ((FT).J i j) =
    (CT).formAt (Z.action.transform g a) (Z.action.transform g b)
      ((FT).axialState (B.row g (spinUnit i,spinUnit j)))) ↔ _
  simp only [PointMultiplet.axialState_map,PointMultiplet.axialForm,hx]

theorem faithful_line (g : Λ) (t : ℂ) :
    lineTable (CT) B g t ↔ labelAxial Z A B g ∧ labelPrimitive Z A g t := by
  have hx (a b : J.resolution.smooth) : (CT).point (FT).Bstar a b =
      labelValue Z a b A.Bstar := faithful_row Z K A L A.Bstar a b
  simp only [lineTable,faithful_axial,MultipletChart.contravariant,
    MultipletChart.point_scale,hx,labelPrimitive]

theorem faithful_transforms : threeTransforms (CT) B ↔ labelTransforms Z A B := by
  simp only [threeTransforms,faithful_line,faithful_axial,labelTransforms]

#print axioms XuGap.NativeSchwartz.labelAxial
#print axioms XuGap.NativeSchwartz.labelPrimitive
#print axioms XuGap.NativeSchwartz.labelTransforms
#print axioms XuGap.NativeSchwartz.faithful_axial
#print axioms XuGap.NativeSchwartz.faithful_line
#print axioms XuGap.NativeSchwartz.faithful_transforms
end XuGap.NativeSchwartz
