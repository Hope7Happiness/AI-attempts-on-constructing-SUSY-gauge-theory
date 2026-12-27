import XuGap.EnergyDomain

/-!
# Passing to products on the smooth energy domain

For a fixed output weight the error tends to zero in the operator
seminorm from a fixed higher input weight. This permits composition
before compression, with no intermediate cutoff.
-/
noncomputable section
open MeasureTheory Real Filter Topology
open scoped SchwartzMap FourierTransform ContDiff ENat InnerProductSpace
namespace XuGap
variable {D H : Type*} [AddCommGroup D] [Module ℂ D]
  [NormedAddCommGroup H] [InnerProductSpace ℂ H] {E : EnergyPieces D H}
  {A B : Module.End ℂ D} {F G : ℕ → Module.End ℂ D}

def SmoothBound (E : EnergyPieces D H) (A : Module.End ℂ D) : Prop :=
  ∀ r, ∃ (q : ℕ) (C : ℝ), 0 ≤ C ∧ ∀ u, E.p r (A u) ≤ C * E.p q u

structure SmoothApprox (E : EnergyPieces D H) (F : ℕ → Module.End ℂ D)
    (A : Module.End ℂ D) : Prop where
  limitBound : SmoothBound E A
  error : ∀ r, ∃ (q : ℕ) (d : ℕ → ℝ), (∀ j, 0 ≤ d j) ∧ Tendsto d atTop (𝓝 0) ∧
    ∀ j u, E.p r (F j u - A u) ≤ d j * E.p q u

theorem SmoothBound.mul (a : SmoothBound E A) (b : SmoothBound E B) :
    SmoothBound E (A*B) := by
  intro r
  obtain ⟨s,C,hc,ha⟩ := a r
  obtain ⟨q,M,hm,hb⟩ := b s
  refine ⟨q,C*M,mul_nonneg hc hm,fun u => ?_⟩
  rw [mul_assoc]
  exact (ha _).trans (mul_le_mul_of_nonneg_left (hb u) hc)

theorem SmoothApprox.one (E : EnergyPieces D H) :
    SmoothApprox E (fun _ => 1) 1 := by
  constructor
  · exact fun r => ⟨r,1,zero_le_one,fun u => by simp⟩
  · exact fun _ => ⟨0,fun _ => 0,fun _ => le_rfl,tendsto_const_nhds,by simp⟩

theorem SmoothApprox.uniform (a : SmoothApprox E F A) (r : ℕ) :
    ∃ (q : ℕ) (C : ℝ), 0 ≤ C ∧ ∀ j u, E.p r (F j u) ≤ C * E.p q u := by
  obtain ⟨p,M,hm,ha⟩ := a.limitBound r
  obtain ⟨s,d,hd,ht,h⟩ := a.error r
  obtain ⟨B,hb⟩ := ht.bddAbove_range
  have hv j : d j ≤ B := hb (Set.mem_range_self j)
  have hc := (hd 0).trans (hv 0)
  refine ⟨max s p,B+M,add_nonneg hc hm,fun j u => ?_⟩
  have h1 := map_add_le_add (E.p r) (F j u - A u) (A u)
  rw [sub_add_cancel] at h1
  rw [add_mul]
  exact h1.trans (add_le_add ((h j u).trans
    (mul_le_mul (hv j) (E.mono (le_max_left _ _) u) (apply_nonneg _ _) hc))
    ((ha u).trans (mul_le_mul_of_nonneg_left (E.mono (le_max_right _ _) u) hm)))

theorem SmoothApprox.mul (a : SmoothApprox E F A) (b : SmoothApprox E G B) :
    SmoothApprox E (fun j => F j * G j) (A*B) := by
  refine ⟨a.limitBound.mul b.limitBound,fun r => ?_⟩
  obtain ⟨s,d,hd,ht,h⟩ := a.error r
  obtain ⟨p,M,hm,hb⟩ := b.uniform s
  obtain ⟨t,C,hc,ha⟩ := a.limitBound r
  obtain ⟨q,e,he,hs,hg⟩ := b.error t
  refine ⟨max p q,fun j => d j * M + C * e j,fun j =>
    add_nonneg (mul_nonneg (hd j) hm) (mul_nonneg hc (he j)),?_,?_⟩
  · simpa only [zero_mul,mul_zero,add_zero] using (ht.mul_const M).add (hs.const_mul C)
  intro j u
  have hu : (F j * G j) u - (A * B) u =
      (F j (G j u) - A (G j u)) + A (G j u - B u) := by
    rw [Module.End.mul_apply,Module.End.mul_apply,map_sub,sub_add_sub_cancel]
  rw [hu,add_mul,mul_assoc,mul_assoc C]
  refine (map_add_le_add (E.p r) _ _).trans (add_le_add ((h j _).trans ?_) ((ha _).trans ?_))
  · exact mul_le_mul_of_nonneg_left ((hb j u).trans
      (mul_le_mul_of_nonneg_left (E.mono (le_max_left _ _) u) hm)) (hd j)
  · exact mul_le_mul_of_nonneg_left ((hg j u).trans
      (mul_le_mul_of_nonneg_left (E.mono (le_max_right _ _) u) (he j))) hc

theorem smooth_product {ι : Type*} (l : List ι) (f : ι → ℕ → Module.End ℂ D)
    (g : ι → Module.End ℂ D) (h : ∀ i, SmoothApprox E (f i) (g i)) :
    SmoothApprox E (fun j => (l.map fun i => f i j).prod) (l.map g).prod := by
  induction l with
  | nil => exact SmoothApprox.one E
  | cons i l ih =>
    simp only [List.map_cons,List.prod_cons]
    exact (h i).mul ih

theorem SmoothApprox.external (a : SmoothApprox E F A) {n : ℕ} (x : EnergyInput E n) :
    ∃ d : ℕ → ℝ, (∀ j, 0 ≤ d j) ∧ Tendsto d atTop (𝓝 0) ∧ ∀ j v,
    ‖E.read n (F j (x.includeBand v)) - E.read n (A (x.includeBand v))‖ ≤ d j * ‖v‖ := by
  obtain ⟨q,d,hd,ht,h⟩ := a.error 2
  refine ⟨fun j => 2*(d j*(1+(n:ℝ))^q),fun j =>
    mul_nonneg (by norm_num) (mul_nonneg (hd j) (by positivity)),?_,?_⟩
  · simpa only [zero_mul,mul_zero] using
      (ht.mul_const ((1+(n:ℝ))^q)).const_mul (2:ℝ)
  intro j v
  rw [← map_sub,mul_assoc,mul_assoc]
  exact (E.read_bound n _).trans (mul_le_mul_of_nonneg_left ((h j _).trans
    (mul_le_mul_of_nonneg_left (x.bound q v) (hd j))) (by norm_num))

#print axioms XuGap.SmoothBound.mul
#print axioms XuGap.SmoothApprox.one
#print axioms XuGap.SmoothApprox.uniform
#print axioms XuGap.SmoothApprox.mul
#print axioms XuGap.smooth_product
#print axioms XuGap.SmoothApprox.external

end XuGap
