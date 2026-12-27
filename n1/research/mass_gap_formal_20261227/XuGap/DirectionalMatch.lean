import XuGap.PointSelection

/-!
# Matching the ray and Euclidean coefficients

The shared Wilson hypothesis identifies the finite local sums on
a spatial ray. No equality of the two remainders, of their derivatives
or of separated non-spatial Hilbert-space words is used.
-/
open Filter
noncomputable section
namespace XuGap

variable {I A V H : Type*} [AddCommGroup V] [Module ℂ V]
  [NormedAddCommGroup H] [NormedSpace ℂ H] {P : Separated I V}
  (F : FinitePart) (j : V →ₗ[ℂ] H)

def AngularWord.localSum (W : AngularWord P A) (a : A) (t : ℝ) : V :=
  ∑ k, W.c k t • W.field a k

theorem AngularWord.local_value (W : AngularWord P A) (a : A) :
    F.HasValue (fun t => j (W.localSum a t)) (j (W.part F a)) := by
  simp only [AngularWord.localSum, AngularWord.part, map_sum, map_smul]
  exact F.expansion Finset.univ W.c (fun k => j (W.field a k))

theorem FinitePart.sum {ι : Type*} (s : Finset ι) (x : ι → ℝ → H) (v : ι → H)
    (h : ∀ i, F.HasValue (x i) (v i)) :
    F.HasValue (fun t => ∑ i ∈ s, x i t) (∑ i ∈ s, v i) := by
  classical
  induction s using Finset.induction_on with
  | empty => simpa only [Finset.sum_empty] using F.constant (0 : H)
  | @insert i s hi ih =>
    simp only [Finset.sum_insert hi]
    exact (h i).add ih

theorem WilsonWord.directional (U : WilsonWord H) (W : Fin 2 → AngularWord P Unit)
    (u : Fin 2 → ℂ) (G : AngularWord P A) (a : A)
    (h : ∀ᶠ t in atTop, (∑ k, U.c k t • U.O k) =
      j ((∑ i, u i • (W i).localSum () t) + G.localSum a t)) :
    U.localPart F = j (meanComponent F W u + G.part F a) := by
  have hm := F.sum Finset.univ (fun i t => u i • j ((W i).localSum () t))
    (fun i => u i • j ((W i).part F ())) (fun i => ((W i).local_value F j ()).smul (u i))
  rw [map_add, meanComponent, map_sum]
  simp only [map_smul]
  refine (F.expansion Finset.univ U.c U.O).unique ((hm.add (G.local_value F j a)).congr ?_)
  filter_upwards [h] with t ht
  rw [ht, map_add, map_sum]
  simp only [map_smul]

#print axioms XuGap.AngularWord.local_value
#print axioms XuGap.FinitePart.sum
#print axioms XuGap.WilsonWord.directional

end XuGap
