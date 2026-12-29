import D4Bridge.SpinTables
import D4Bridge.ChartNames

/-! Test diagonal orbits on the original labels. The two parity components of a chart vector may have unrelated finite spin tables. -/
noncomputable section
open MeasureTheory Filter Topology Set
open scoped InnerProductSpace ComplexConjugate ENNReal Classical
namespace XuGap.NativeSchwartz

set_option maxHeartbeats 600000

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    {Λ ι : Type} [Group Λ] [TopologicalSpace Λ] {J : JointSpectrum H}
    {Z : ContinuumSector J Λ ι}
variable {V τ : Type} [AddCommGroup V] [Module ℂ V]
    {F : PointMultiplet Z.fields.susy V τ} {C : MultipletChart Z F} {s l : V}

variable [MeasurableSpace Λ] {B : SpinKinematics Z.action}

def labelDiagonals (Z : ContinuumSector J Λ ι) (B : SpinKinematics Z.action) : Prop :=
  ∀ (i : ι) (a : J.resolution.smooth), ∃ (n : ℕ) (w : Fin n → List SpinEntry)
    (c : Fin n → ℂ), ∀ g,
    (Z.fields.form i).read 0 (Z.action.transform g⁻¹ a) (Z.action.transform g⁻¹ a) =
      ∑ k, spinMonomial (B.matrix g) (w k) * c k

theorem diagonal_labels (cover : pointLabels C) : diagonalOrbits C B ↔ labelDiagonals Z B := by
  constructor
  · intro h i a
    obtain ⟨v,hv⟩ := cover i
    obtain ⟨n,w,c,hc⟩ := h v a
    exact ⟨n,w,c,fun g => (hv _ _).symm.trans (hc g)⟩
  intro h v a
  obtain ⟨n,w,c,hc⟩ := h (C.label false v) a
  obtain ⟨m,u,d,hd⟩ := h (C.label true v) a
  refine ⟨n+m,Fin.append w u,Fin.append c d,fun g => ?_⟩
  simp only [MultipletChart.point,hc,hd,Fin.sum_univ_add,Fin.append_left,Fin.append_right]

#print axioms XuGap.NativeSchwartz.labelDiagonals
#print axioms XuGap.NativeSchwartz.diagonal_labels
end XuGap.NativeSchwartz
