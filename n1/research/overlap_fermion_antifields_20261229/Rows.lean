import Antifields

/-!
# Passing from finite row identities to the contracting homotopy

The two arrays stand for D and (1-D) C⁻¹. They may be singular. All
algebraic steps use the left exterior derivative, including its sign.
-/
noncomputable section
open scoped InnerProductSpace BigOperators ComplexConjugate
namespace Overlap.Fermion

variable {ι H : Type*} [NormedAddCommGroup H] [InnerProductSpace ℂ H]
  [Fintype ι]

def row (e : ι → Module.End ℂ H) (u : ι → ℂ) : Module.End ℂ H :=
  ∑ j, u j • e j

theorem row_apply (e : ι → Module.End ℂ H) (u : ι → ℂ) (x : H) :
    row e u x = ∑ j, u j • e j x := by
  simp [row,LinearMap.sum_apply]

theorem row_commutes (e : ι → Module.End ℂ H) (T : Module.End ℂ H)
    (u : ι → ℂ) (h : ∀ j x, T (e j x) = e j (T x)) (x : H) :
    T (row e u x) = row e u (T x) := by
  simp only [row_apply,map_sum,map_smul,h]

theorem row_adjoint (e a : ι → Module.End ℂ H)
    (h : ∀ j x y, ⟪a j x,y⟫_ℂ = ⟪x,e j y⟫_ℂ) (u : ι → ℂ) (x y : H) :
    ⟪row a (fun j => conj (u j)) x,y⟫_ℂ = ⟪x,row e u y⟫_ℂ := by
  simp [row_apply,sum_inner,inner_sum,inner_smul_left,inner_smul_right,h]

theorem row_anti (e a : ι → Module.End ℂ H) (K : ι → ι → ℂ)
    (h : ∀ i j x, e i (a j x) + a j (e i x) = K i j • x) (u v : ι → ℂ) (x : H) :
    row e u (row a v x) + row a v (row e u x) =
      (∑ i, ∑ j, u i * v j * K i j) • x := by
  simp only [row_apply,map_sum,map_smul,Finset.smul_sum,Finset.sum_smul]
  rw [Finset.sum_comm (f := fun j i => v j • u i • e i (a j x)),← Finset.sum_add_distrib]
  apply Finset.sum_congr rfl
  intro i _
  rw [← Finset.sum_add_distrib]
  apply Finset.sum_congr rfl
  intro j _
  rw [smul_comm (v j) (u i),← smul_add,← smul_add,h,smul_smul,smul_smul,mul_assoc]

theorem row_zero (e : ι → Module.End ℂ H)
    (h : ∀ i j x, e i (e j x) + e j (e i x) = 0) (u v : ι → ℂ) (x : H) :
    row e u (row e v x) + row e v (row e u x) = 0 := by
  simpa using row_anti e e (fun _ _ => 0) (by simp [h]) u v x

variable [DecidableEq ι]

theorem row_delta (e a : ι → Module.End ℂ H)
    (h : ∀ i j x, e i (a j x) + a j (e i x) = if i = j then x else 0)
    (u v : ι → ℂ) (x : H) :
    row e u (row a v x) + row a v (row e u x) = (∑ i, u i * v i) • x := by
  simpa using row_anti e a (fun i j => if i = j then 1 else 0)
    (by intro i j y; rw [h]; by_cases hij : i = j <;> simp [hij]) u v x

structure Frame (e a b c : ι → Module.End ℂ H) : Prop where
  adjE : ∀ i x y, ⟪a i x,y⟫_ℂ = ⟪x,e i y⟫_ℂ
  adjB : ∀ i x y, ⟪c i x,y⟫_ℂ = ⟪x,b i y⟫_ℂ
  ee : ∀ i j x, e i (e j x) + e j (e i x) = 0
  aa : ∀ i j x, a i (a j x) + a j (a i x) = 0
  ea : ∀ i j x, e i (a j x) + a j (e i x) = if i = j then x else 0
  bc : ∀ i j, i ≠ j → ∀ x, b i (c j x) = c j (b i x)
  derivative : ∀ i x, b i (c i x) = c i (b i x) + x
  bb : ∀ i j x, b i (b j x) = b j (b i x)
  be : ∀ i j x, b i (e j x) = e j (b i x)
  ba : ∀ i j x, b i (a j x) = a j (b i x)
  ce : ∀ i j x, c i (e j x) = e j (c i x)
  ca : ∀ i j x, c i (a j x) = a j (c i x)

/-- Isotropy and unit row norm for the rotated polarization. -/
structure Canonical (D K : ι → ι → ℂ) : Prop where
  trans : ∀ i j, (∑ t, D i t * K j t) + (∑ t, D j t * K i t) = 0
  unit : ∀ i j, (∑ t, D i t * conj (D j t)) + (∑ t, K i t * conj (K j t)) =
    if i = j then 1 else 0

def euler (e a : ι → Module.End ℂ H) (D K : ι → ι → ℂ) (i : ι) : Module.End ℂ H :=
  row e (D i) + row a (K i)

def back (e a : ι → Module.End ℂ H) (D K : ι → ι → ℂ) (i : ι) : Module.End ℂ H :=
  row a (fun j => conj (D i j)) + row e (fun j => conj (K i j))

variable {e a b c : ι → Module.End ℂ H} {D K : ι → ι → ℂ}
  (f : Frame e a b c) (w : Canonical D K)

include f w

theorem Frame.isotropy (i j : ι) (x : H) :
    euler e a D K i (euler e a D K j x) + euler e a D K j (euler e a D K i x) = 0 := by
  have u := row_zero _ f.ee (D i) (D j) x
  have v := row_zero _ f.aa (K i) (K j) x
  have r := row_delta _ _ f.ea (D i) (K j) x
  have s := row_delta _ _ f.ea (D j) (K i) x
  have h := congrArg₂ (· + ·) r s
  dsimp only at h
  rw [← add_smul,w.trans,zero_smul] at h
  simp only [euler,LinearMap.add_apply,map_add]
  -- Combine the two crossed terms before evaluating the transpose identity.
  have d := congrArg₂ (· + ·) (congrArg₂ (· + ·) u v) h
  simp only [add_zero] at d
  rw [← d]
  abel

theorem Frame.mixed (i j : ι) (x : H) :
    euler e a D K i (back e a D K j x) + back e a D K j (euler e a D K i x) =
      if i = j then x else 0 := by
  have u := row_zero _ f.ee (D i) (fun t => conj (K j t)) x
  have v := row_zero _ f.aa (K i) (fun t => conj (D j t)) x
  have r := row_delta _ _ f.ea (D i) (fun t => conj (D j t)) x
  have s := row_delta _ _ f.ea (fun t => conj (K j t)) (K i) x
  have h := congrArg₂ (· + ·) r s
  simp only [mul_comm (conj _) (K i _)] at h
  rw [← add_smul,w.unit,ite_smul,one_smul,zero_smul] at h
  have d := congrArg₂ (· + ·) (congrArg₂ (· + ·) u v) h
  simp only [zero_add] at d
  simp only [euler,back,LinearMap.add_apply,map_add]
  rw [← d]
  abel

theorem Frame.ladder : Ladder (euler e a D K) (back e a D K) b c where
  adjF i x y := by
    have h : ∀ j (x y : H), ⟪e j x,y⟫_ℂ = ⟪x,a j y⟫_ℂ := by
      intro j z t
      rw [← inner_conj_symm,← f.adjE,inner_conj_symm]
    simp only [back,euler,LinearMap.add_apply,inner_add_left,inner_add_right,
      row_adjoint e a f.adjE,row_adjoint a e h]
  adjB := f.adjB
  nil i x := by
    have h := f.isotropy w i i x
    rw [← two_smul ℂ,smul_eq_zero] at h
    exact h.resolve_left (by norm_num)
  swapF i j x := eq_neg_of_add_eq_zero_left (f.isotropy w i j x)
  one i x := by simpa using f.mixed w i i x
  swapG i j hij x := eq_neg_of_add_eq_zero_left (by simpa [hij] using f.mixed w i j x)
  bc := f.bc
  derivative := f.derivative
  bb := f.bb
  bF i j x := by
    simp only [euler,LinearMap.add_apply,map_add,row_commutes _ _ _ (f.be i),
      row_commutes _ _ _ (f.ba i)]
  bG i j x := by
    simp only [back,LinearMap.add_apply,map_add,row_commutes _ _ _ (f.be i),
      row_commutes _ _ _ (f.ba i)]
  cF i j x := by
    simp only [euler,LinearMap.add_apply,map_add,row_commutes _ _ _ (f.ce i),
      row_commutes _ _ _ (f.ca i)]
  cG i j x := by
    simp only [back,LinearMap.add_apply,map_add,row_commutes _ _ _ (f.ce i),
      row_commutes _ _ _ (f.ca i)]

theorem Frame.solve {s : List ι} (hs : s.Nodup) {r : ℕ} {x : H}
    (hx : total (channels c b) s x = ((r+1 : ℕ) : ℂ) • x)
    (dx : total (channels (euler e a D K) b) s x = 0) :
    ∃ y, total (channels (euler e a D K) b) s y = x ∧
      total (channels c b) s y = ((r+2 : ℕ) : ℂ) • y ∧
      ((r+1 : ℕ) : ℝ) * ‖y‖^2 ≤ ‖x‖^2 :=
  (f.ladder w).lift_positive hs hx dx

#print axioms Overlap.Fermion.row
#print axioms Overlap.Fermion.row_apply
#print axioms Overlap.Fermion.row_commutes
#print axioms Overlap.Fermion.row_adjoint
#print axioms Overlap.Fermion.row_anti
#print axioms Overlap.Fermion.row_zero
#print axioms Overlap.Fermion.row_delta
#print axioms Overlap.Fermion.Frame
#print axioms Overlap.Fermion.Canonical
#print axioms Overlap.Fermion.euler
#print axioms Overlap.Fermion.back
#print axioms Overlap.Fermion.Frame.isotropy
#print axioms Overlap.Fermion.Frame.mixed
#print axioms Overlap.Fermion.Frame.ladder
#print axioms Overlap.Fermion.Frame.solve

end Overlap.Fermion
