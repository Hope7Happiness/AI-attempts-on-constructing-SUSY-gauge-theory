import XuGap.NativeOriginalB7MeanTensor947
import XuGap.OrderedCurl
noncomputable section
open Filter Topology
open scoped ComplexConjugate InnerProductSpace
namespace XuGap
variable {V τ : Type} [AddCommGroup V] [Module ℂ V]
    {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    {Λ ι : Type} [Group Λ] [TopologicalSpace Λ] {J : JointSpectrum H}
    {Z : ContinuumSector J Λ ι} {F : PointMultiplet Z.fields.susy V τ}
    {C : MultipletChart Z F}
variable {I : Type} {P₀ : Separated I V}

theorem nativeOriginal_angularWord_same {n : ℕ} {c : Fin n → ℝ → ℂ}
    {f f' : Unit → Fin n → V} {g g' : Unit → I → ℝ → ℂ}
    (hf : f=f') (hg : g=g')
    (r : ∀ a i, Tendsto (fun t => g a i t - ∑ k,c k t • P₀.eval i (f a k)) atTop (𝓝 0))
    (r' : ∀ a i, Tendsto (fun t => g' a i t - ∑ k,c k t • P₀.eval i (f' a k)) atTop (𝓝 0)) :
    (AngularWord.mk n c f g r : AngularWord P₀ Unit) = AngularWord.mk n c f' g' r' := by
  subst f'
  subst g'
  rfl

attribute [local instance] sphere_compact
variable {α : Type} {ρ : SphereLaw} {flows : SphereFlows α}
    {E : Type} [NormedAddCommGroup E] [InnerProductSpace ℂ E] [FiniteDimensional ℂ E]
    [Fintype α] {A : AngleModes ρ flows E}
    {L : I → ℝ → SpherePair V} {O : WilsonTable E V} {s : V}
variable [MeasurableSpace Λ] {B : SpinKinematics Z.action} {R : PointLorentz C B}
variable (Y : SpecialTensor R) (p₀ : ∀ i j, C.HasParity false (F.J i j))
variable {P : PointParity R} {W : PointRotation (F.rightHook.q (spinUnit 1))}
    {K : OrbitalLift A B}
variable (d : OrderedOPE Y A O P₀ L s)
    (h₀ : WilsonAction P W K O) (hs : ∀ g, R.act g s = s)

/-- No new word-match premise: the old mean tensor evaluates the
very same two ordered original insertions from the same table. -/
theorem nativeOriginalMeanExpansion_word (u : WeylPair) (i : Fin 2) :
    (nativeOriginalMeanExpansion Y p₀ d h₀ hs).word (conj u) i = (d.component u i).word := by
  have hf : (fun _ : Unit => fun j : Fin O.n =>
      nativeOriginalMeanTensor (F:=F) (O:=O) (s:=s) j (spinUnit i) (conj u) (conj u)) =
      (d.component u i).word.field := by
    funext a j
    rw [nativeOriginalMeanTensor_apply,nativeOriginalFirstTensor_basis]
    rfl
  have hg : (fun _ : Unit => (d.component (conj (conj u)) i).word.test ()) =
      (d.component u i).word.test := by
    funext a
    cases a
    rw [show conj (conj u) = u from star_star u]
  apply nativeOriginal_angularWord_same hf hg

theorem nativeOriginalMeanExpansion_words (u : WeylPair) :
    (nativeOriginalMeanExpansion Y p₀ d h₀ hs).word (conj u) =
      fun i => (d.component u i).word := by
  funext i
  exact nativeOriginalMeanExpansion_word Y p₀ d h₀ hs u i

#print axioms XuGap.nativeOriginal_angularWord_same
#print axioms XuGap.nativeOriginalMeanExpansion_word
#print axioms XuGap.nativeOriginalMeanExpansion_words
end XuGap
