import XuGap.CollisionWindow

/-! Use all 46 literal original collision labels with any additional
finite actual identity/adjoint/derivative labels, and retain complete
Spin(4) copies. This is the actual window used for both angular and
spatial table registration. -/
noncomputable section
open MeasureTheory Filter Topology Set
open scoped InnerProductSpace ComplexConjugate ENNReal Classical
namespace XuGap
variable {V τ H Λ ι:Type} [AddCommGroup V] [Module ℂ V]
    [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    [Group Λ] [TopologicalSpace Λ] [MeasurableSpace Λ] {J:JointSpectrum H}
    {Z:ContinuumSector J Λ ι} {F:PointMultiplet Z.fields.susy V τ}
    {C:MultipletChart Z F} {B:SpinKinematics Z.action} {R:PointLorentz C B}
    (tb:TensorBasis V) (Y:SpecialTensor R) (s:V)

theorem originalCollisionWindow (extra:Finset V) :
    ∃ m,∃ W:TensorWindow tb m,
      CollisionSpace Y s (LinearMap.range W.restore) ∧
      ∀ v∈extra, v∈LinearMap.range W.restore := by
  let L:=Finset.univ.image (Y.collisionLabel s) ∪ extra
  obtain ⟨m,W,hW⟩:=tb.cover L
  have key : ∀ v∈L, v∈LinearMap.range W.restore :=
    fun v hv=>⟨W.read v,hW v hv⟩
  exact ⟨m,W,fun i=>key _ (Finset.mem_union_left _ (Finset.mem_image_of_mem _ (Finset.mem_univ i))),
    fun v hv=>key _ (Finset.mem_union_right _ hv)⟩

#print axioms XuGap.originalCollisionWindow
end XuGap
