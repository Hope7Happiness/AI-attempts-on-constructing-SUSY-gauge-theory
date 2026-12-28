import XuGap.WilsonTable

/-!
# The ordered-pair OPE against separated probes

Both integrals use the whole sphere. No angular derivative of a
Wilson error or uniform estimate in a spectator is imposed.
-/
noncomputable section
open MeasureTheory Filter Topology Set
open scoped InnerProductSpace ComplexConjugate
namespace XuGap

attribute [local instance] sphere_compact

variable {α : Type}
variable {ρ : SphereLaw} {G : SphereFlows α}
    {E : Type} [NormedAddCommGroup E] [InnerProductSpace ℂ E] [FiniteDimensional ℂ E]
variable (A : AngleModes ρ G E)
variable [Fintype α]
variable {V I : Type} [AddCommGroup V] [Module ℂ V] {P₀ : Separated I V}
    {L : I → ℝ → SpherePair V} {s a v w : V}
variable (O : WilsonTable E V)

def WilsonTable.weak (P₀ : Separated I V) (L : I → ℝ → SpherePair V) (v w : V) :=
  ∀ (k : I) (h : AngleTest), Tendsto (fun t =>
    (∫ ω, h ω * L k t v w ω ∂ρ.μ) -
    (∫ ω, h ω * P₀.eval k (O.value v w (1,A.eval ω) t) ∂ρ.μ)) atTop (𝓝 0)

variable {O A}

omit [Fintype α] in
theorem WilsonTable.weak.tested (e : O.weak A P₀ L v w) (k : I) (h : AngleTest) :
    ProbeSeries P₀ k O.c (fun t => ρ.pair h (L k t) v w)
      (fun j => O.op j (A.shape h) v w) := by
  have a := e k h
  simp_rw [← O.observe,A.shape_test,O.observe,WilsonTable.value,map_sum,map_smul] at a
  exact a

omit [Fintype α] in
theorem WilsonTable.weak.sum (e : O.weak A P₀ L v w) (f : O.weak A P₀ L w v)
    (k : I) (h : AngleTest) :
    ProbeSeries P₀ k O.c (fun t => pairSum (ρ.pair h (L k t)) v w)
      (O.both v w (A.shape h)) :=
  (f.tested k h).add (e.tested k h)

theorem WilsonTable.weak.entry (e : O.weak A P₀ L v w) (k : I) (f : E)
    (i : α) (j : Fin 4) :
    ProbeSeries P₀ k (radialSeries O.c) (fun t => A.entry f i j L k t v w)
      (fun r => O.op r (A.shape (G.probe (A.dualTest f i) i j 0)) v w) := by
  have y (t : ℝ) : A.entry f i j L k t v w = radiusC t *
      ρ.pair (G.probe (A.dualTest f i) i j 0) (L k t) v w :=
    SphereFlows.test_radial _ _ _ _ _
  simp_rw [y]
  exact (e.tested k _).radial

#print axioms XuGap.WilsonTable.weak.tested
#print axioms XuGap.WilsonTable.weak.sum
#print axioms XuGap.WilsonTable.weak.entry

end XuGap
