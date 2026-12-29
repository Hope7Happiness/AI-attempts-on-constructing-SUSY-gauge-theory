import XuGap.WilsonIdentity

noncomputable section
open MeasureTheory Filter Topology Set
open scoped InnerProductSpace ComplexConjugate ENNReal Classical
namespace XuGap
attribute [local instance] sphere_compact

variable {V : Type} [AddCommGroup V] [Module ℂ V]
    {E : Type} [NormedAddCommGroup E] [InnerProductSpace ℂ E]
    {I : Type} (P₀ : Separated I V)
    (fp : FinitePart) (O O' : WilsonTable E V) (s : V)

theorem nativeWilsonCollision_read (i : I) :
    P₀.eval i (O.collision fp s) =
      fp.value (fun t => P₀.eval i (O.value s s (1,0) t)) := by
  have h := (fp.expansion Finset.univ O.c (fun j=>P₀.eval i (O.op j (1,0) s s)))
    (ContinuousLinearMap.id ℂ ℂ)
  simpa only [WilsonTable.collision,WilsonTable.value,map_sum,map_smul,
    ContinuousLinearMap.id_apply] using h.symm

/- The same detecting common coefficient space makes finite part
independent of the coordinate grouping, without assuming convergence
of radial functions or a norm on the algebraic field-label space. -/
include P₀ in
theorem nativeWilsonCollision_same
    (same : ∀ t, O.value s s (1,0) t = O'.value s s (1,0) t) :
    O.collision fp s = O'.collision fp s := by
  apply P₀.detects
  intro i
  rw [nativeWilsonCollision_read,nativeWilsonCollision_read]
  congr 1
  funext t
  rw [same t]

variable {τ H Λ ι : Type}
    [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    [Group Λ] [TopologicalSpace Λ] {J : JointSpectrum H}
    {Z : ContinuumSector J Λ ι} {F : PointMultiplet Z.fields.susy V τ}
    {C : MultipletChart Z F} [MeasurableSpace Λ] {B : SpinKinematics Z.action}
    {R : PointLorentz C B} {l : V}

def nativeWilsonIdentity_same (X : WilsonIdentity R O fp s l)
    (same : ∀ t, O.value s s (1,0) t = O'.value s s (1,0) t) :
    WilsonIdentity R O' fp s l where
  source := X.source
  scalar := X.scalar
  unit := X.unit
  Y := X.Y
  relation := by rw [← nativeWilsonCollision_same P₀ fp O O' s same]; exact X.relation
  nonzero := X.nonzero

#print axioms XuGap.nativeWilsonCollision_read
#print axioms XuGap.nativeWilsonCollision_same
#print axioms XuGap.nativeWilsonIdentity_same
end XuGap
