import XuGap.NativeOriginalB7WilsonRegroupIdentity947

noncomputable section
open MeasureTheory Filter Topology Set
open scoped InnerProductSpace ComplexConjugate ENNReal Classical
namespace XuGap
attribute [local instance] sphere_compact
variable {V : Type} [AddCommGroup V] [Module ℂ V]
    {E : Type} [NormedAddCommGroup E] [InnerProductSpace ℂ E]
    {I : Type} (P₀ : Separated I V)
    (fp : FinitePart) (O O' : WilsonTable E V) (s : V)

/-- If later the actual source needs an equivariant projection rather
than exact coordinate regrouping, vanishing physical probe defects
are sufficient to preserve the literal finite part. This does not by
itself preserve either of the physical OPE remainder norms. -/
theorem nativeWilsonCollision_small
    (small : ∀ i, Tendsto (fun t => P₀.eval i (O.value s s (1,0) t) -
      P₀.eval i (O'.value s s (1,0) t)) atTop (𝓝 0)) :
    O.collision fp s = O'.collision fp s := by
  apply P₀.detects
  intro i
  rw [nativeWilsonCollision_read,nativeWilsonCollision_read]
  apply sub_eq_zero.mp
  rw [← map_sub]
  exact fp.limit (small i)

variable {τ H Λ ι : Type}
    [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    [Group Λ] [TopologicalSpace Λ] {J : JointSpectrum H}
    {Z : ContinuumSector J Λ ι} {F : PointMultiplet Z.fields.susy V τ}
    {C : MultipletChart Z F} [MeasurableSpace Λ] {B : SpinKinematics Z.action}
    {R : PointLorentz C B} {l : V}

def nativeWilsonIdentity_small (X : WilsonIdentity R O fp s l)
    (small : ∀ i, Tendsto (fun t => P₀.eval i (O.value s s (1,0) t) -
      P₀.eval i (O'.value s s (1,0) t)) atTop (𝓝 0)) :
    WilsonIdentity R O' fp s l where
  source := X.source
  scalar := X.scalar
  unit := X.unit
  Y := X.Y
  relation := by rw [← nativeWilsonCollision_small P₀ fp O O' s small]; exact X.relation
  nonzero := X.nonzero

#print axioms XuGap.nativeWilsonCollision_small
#print axioms XuGap.nativeWilsonIdentity_small
end XuGap
