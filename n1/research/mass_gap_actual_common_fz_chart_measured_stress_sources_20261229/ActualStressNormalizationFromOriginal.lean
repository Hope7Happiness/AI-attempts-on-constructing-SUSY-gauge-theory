import XuGap.ActualFixedOriginalStressProfile
noncomputable section
open Filter Topology MeasureTheory Set
open scoped ContDiff ENat InnerProductSpace
namespace XuGap
variable {V τ H ι L:Type} [AddCommGroup V] [Module ℂ V]
  [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
  [Group L] [TopologicalSpace L] {S:JointSpectrum H}
  {Z:ContinuumSector S L ι} {F:PointMultiplet Z.fields.susy V τ}
  (C:MultipletChart Z F) (U:SpinStress V) (T:HookIdx→ι)
/-- Original Application(5) in its literal fixed-margin scope, expressed
in the native lower momentum convention. This is a source interface,
not the weak limiting conclusion of StressNormalization. -/
def ActualOriginalStressWard : Prop:=
  ∀ a (g:SpaceTest),HasCompactSupport (⇑g:Momentum→ℂ)→
    ∃ ρ:ℝ,0≤ρ ∧ ∀ r:ℝ,0<r→2*ρ+1<2*r→
      ∀ η:ℝ→ℝ,ContDiff ℝ ∞ η→(∀ t,1 < |t|→η t=0)→(∫ t,η t)=1→
      ∀ φ:Spatial→ℝ,ContDiff ℝ ∞ φ→
      (∀ y,‖y‖≤2*r→φ y=1)→(∀ y,3*r≤‖y‖→φ y=0)→
      ∀ f:HookFn,(∀ x,f.val x=φ (spatialPart x)*η (timePart x))→
      ∀ j,Commute (Z.fields.hookOperator (T j) f-Z.fields.raisedP j) (Z.fields.smear a g).act
theorem actualOriginalFixedStressWard
    (h:ActualOriginalStressWard (Z:=Z) T)
    (a:ι) (g:SpaceTest) (hg:HasCompactSupport (⇑g:Momentum→ℂ)):
    ∀ᶠ n:ℕ in atTop,∀ j,Commute (Z.fields.hookOperator (T j) (fixedProfile n)-Z.fields.raisedP j)
        (Z.fields.smear a g).act:=by
  obtain ⟨ρ,hρ,hWard⟩:=h a g hg
  filter_upwards [tendsto_natCast_atTop_atTop.eventually (eventually_gt_atTop (ρ+1))] with n hn
  have hr:0<(n:ℝ):=by linarith
  exact hWard n hr (by linarith) actualFixedStressEta actualFixedStressEta_smooth
    actualFixedStressEta_support actualFixedStressEta_mass
    (actualFixedStressWall n) (actualFixedStressWall_smooth n)
    (actualFixedStressWall_one hr) (actualFixedStressWall_zero hr) (fixedProfile n) (actualFixedStressProfile_read n)
theorem actualTranslationLimit_fromOriginalStress
    (hMatch:∀ j,C.represents (T j) (upperStress U j 0))
    (hWard:ActualOriginalStressWard (Z:=Z) T):C.translationLimit U:=by
  intro a g hg j d hd x y
  refine tendsto_const_nhds.congr' ?_
  filter_upwards [actualOriginalFixedStressWard T hWard a g hg,
    eventually_ge_atTop (1:ℕ)] with n h hn
  have hnr:1≤(n:ℝ):=by exact_mod_cast hn
  have e:probeWord (Z.fields.smear a g).act
      (Z.fields.hookOperator (T j) (fixedProfile n))=
      probeWord (Z.fields.smear a g).act (Z.fields.raisedP j):=by
    have he:=(h j).eq
    rw [sub_mul,mul_sub,←sub_eq_zero,sub_sub_sub_comm,sub_eq_zero] at he
    simp only [probeWord_apply,he]
  have he:C.measuredStress U a g j n=probeWord (Z.fields.smear a g).act (Z.fields.raisedP j):=by
    rw [MultipletChart.measuredStress,MultipletChart.stressTwo,←C.match_onHooks (hMatch j) (fixedProfile_compact hnr),e]
  rw [he]
/-- The physical stress normalization follows from the literal original
Ward/source reads and the actual common conserved tensor. -/
theorem actualStressNormalization_fromOriginal
    (hEven:∀ x y,SingleParity F false (U x y)) (hDiv:F.stressConserved U)
    (hMatch:∀ j,C.represents (T j) (upperStress U j 0))
    (hWard:ActualOriginalStressWard (Z:=Z) T):StressNormalization C U:=
  ⟨hEven,hDiv,actualTranslationLimit_fromOriginalStress C U T hMatch hWard⟩
#print axioms XuGap.actualOriginalFixedStressWard
#print axioms XuGap.actualTranslationLimit_fromOriginalStress
#print axioms XuGap.actualStressNormalization_fromOriginal
end XuGap
