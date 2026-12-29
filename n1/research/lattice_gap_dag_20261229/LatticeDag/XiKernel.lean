import LatticeDag.FieldNodes
import LatticeDag.XiTransfer

/-!
# A functional with a smooth kernel obeys the local rules

`K k x V` are correlation functions at pairwise different Euclidean points, for labels of a theory `T`. `Clauses` lists what
`FieldNodes` gives for the limit of A. From it this file proves the clauses `rules`, `rotate` and `separating` of
`LatticeGap.Xi.EuclideanVacuum` for every functional `ω` with the kernel `K` (`Rep`). There is no lattice and no leaf here.
-/

noncomputable section

open scoped Topology SchwartzMap
open MeasureTheory Filter Complex Matrix GoT GoT.Theory LatticeGap LatticeGap.Xi Function

namespace LatticeDag.Xi

/-- Correlation functions at points, for labels in `L`. -/
abbrev Ker (L : Type) [AddCommGroup L] [Module ℂ L] := ∀ k : ℕ, (Fin k → E4) → MultilinearMap ℂ (fun _ : Fin k => L) ℂ

variable {T : Theory}

/-- The properties of the correlation functions at different points. -/
structure Clauses (T : Theory) (K : Ker T.L) : Prop where
  empty : ∀ x V, K 0 x V = 1
  smooth : ∀ k V, ContDiffOn ℝ (⊤ : ℕ∞) (fun x => K k x V) {x | Injective x}
  even : ∀ k (i j : Fin k), i.val + 1 = j.val → ∀ V x, Injective x → T.par (V i) = V i →
    K k (x ∘ Equiv.swap i j) (V ∘ Equiv.swap i j) = K k x V
  odd : ∀ k (i j : Fin k), i.val + 1 = j.val → ∀ V x, Injective x → T.par (V i) = -V i →
    T.par (V j) = -V j → K k (x ∘ Equiv.swap i j) (V ∘ Equiv.swap i j) = -K k x V
  trans : ∀ k (y : E4) x V, Injective x → K k (fun j => x j + y) V = K k x V
  rot : ∀ k (A B : SL2), A.1 ∈ unitary M2 → B.1 ∈ unitary M2 → ∀ x x' : Fin k → E4, Injective x →
    (∀ j, euc (x' j) = A.1 * euc (x j) * B.1ᵀ) → ∀ V, K k x' (fun j => T.rot (A, B) (V j)) = K k x V
  der : ∀ k (j : Fin k) V x μ, Injective x →
    HasDerivAt (fun t : ℝ => K k (update x j (x j + t • EuclideanSpace.single μ (1 : ℝ))) V)
      (K k x (update V j (T.der μ (V j)))) 0
  sep : ∀ V, V ≠ 0 → ∃ k, ∃ (i : Fin k) (V' : Fin k → T.L) (x : Fin k → E4), Injective x ∧ K k x (update V' i V) ≠ 0

/-- Compact disjoint supports, for a tuple. -/
def Sp {k : ℕ} (f : Fin k → Test) : Prop :=
  (∀ j, HasCompactSupport (f j)) ∧ ∀ i j, i ≠ j → Disjoint (tsupport (f i)) (tsupport (f j))

/-- `ω` has the kernel `K` on separated words. -/
def Rep (K : Ker T.L) (ω : Word T.L → ℂ) : Prop :=
  ∀ k (w : Fin k → T.L × Test), Sp (fun j => (w j).2) →
    ω (List.ofFn w) = ∫ x : Fin k → E4, K k x (fun j => (w j).1) * ∏ j, (w j).2 (x j)

/-! ## Lists and tuples -/

theorem split1 {α : Type*} (l₁ l₂ : List α) (p₀ : α) : ∃ (k : ℕ) (j : Fin k) (w : Fin k → α),
    ∀ p, l₁ ++ p :: l₂ = List.ofFn (update w j p) := by
  induction l₁ with
  | nil =>
    refine ⟨l₂.length + 1, 0, Fin.cons p₀ l₂.get, fun p => ?_⟩
    rw [Fin.update_cons_zero, List.ofFn_cons, List.ofFn_get]; rfl
  | cons a l₁ ih =>
    obtain ⟨k, j, w, h⟩ := ih
    refine ⟨k + 1, j.succ, Fin.cons a w, fun p => ?_⟩
    rw [← Fin.cons_update, List.ofFn_cons, ← h p]; rfl

theorem split2 {α : Type*} (l₁ l₂ : List α) (p₀ : α) : ∃ (k : ℕ) (i j : Fin k) (w : Fin k → α), i.val + 1 = j.val ∧
    ∀ p q, l₁ ++ p :: q :: l₂ = List.ofFn (update (update w i p) j q) := by
  induction l₁ with
  | nil =>
    refine ⟨l₂.length + 1 + 1, 0, (0 : Fin (l₂.length + 1)).succ, Fin.cons p₀ (Fin.cons p₀ l₂.get), rfl, fun p q => ?_⟩
    rw [Fin.update_cons_zero, ← Fin.cons_update, Fin.update_cons_zero, List.ofFn_cons, List.ofFn_cons, List.ofFn_get]; rfl
  | cons a l₁ ih =>
    obtain ⟨k, i, j, w, e, h⟩ := ih
    refine ⟨k + 1, i.succ, j.succ, Fin.cons a w, by simp [e], fun p q => ?_⟩
    rw [← Fin.cons_update, ← Fin.cons_update, List.ofFn_cons, ← h p q]; rfl

theorem forall₂_fn {α β : Type*} {R : α → β → Prop} : ∀ {k : ℕ} (w : Fin k → α) (l' : List β),
    List.Forall₂ R (List.ofFn w) l' → ∃ w' : Fin k → β, l' = List.ofFn w' ∧ ∀ j, R (w j) (w' j)
  | 0, w, l', h => by
    rw [List.ofFn_zero, List.forall₂_nil_left_iff] at h
    exact ⟨Fin.elim0, by simp [h], fun j => j.elim0⟩
  | k + 1, w, l', h => by
    rw [List.ofFn_succ, List.forall₂_cons_left_iff] at h
    obtain ⟨b, l, hb, hl, rfl⟩ := h
    obtain ⟨w', rfl, hw⟩ := forall₂_fn _ _ hl
    exact ⟨Fin.cons b w', by simp [List.ofFn_cons], fun j => Fin.cases hb hw j⟩

theorem sepA_ofFn {k : ℕ} (f : Fin k → Test) : SepA (List.ofFn f) ↔ Sp f := by
  unfold SepA Sp
  rw [List.pairwise_ofFn]
  refine and_congr (by simp [List.mem_ofFn]) ⟨fun h i j n => ?_, fun h i j l => h i j l.ne⟩
  rcases lt_or_gt_of_ne n with l | l
  · exact h l
  · exact (h l).symm

theorem sepA_tests {L : Type} {k : ℕ} (w : Fin k → L × Test) : SepA (tests (List.ofFn w)) ↔ Sp fun j => (w j).2 := by
  rw [tests, List.map_ofFn, sepA_ofFn]; rfl

/-! ## Integrals -/

theorem injective_open (k : ℕ) : IsOpen {x : Fin k → E4 | Injective x} := by
  have : {x : Fin k → E4 | Injective x} = ⋂ i, ⋂ j, {x | i ≠ j → x i ≠ x j} := by
    ext x; simp [Injective, not_imp_not]
  rw [this]
  refine isOpen_iInter_of_finite fun i => isOpen_iInter_of_finite fun j => ?_
  by_cases e : i = j
  · simp [e]
  · simpa [e] using isOpen_ne_fun (continuous_apply i) (continuous_apply j)

/-- The product of the supports. -/
def box {k : ℕ} (f : Fin k → Test) : Set (Fin k → E4) := Set.pi Set.univ fun j => tsupport (f j)

theorem box_compact {k : ℕ} {f : Fin k → Test} (h : Sp f) : IsCompact (box f) :=
  isCompact_univ_pi fun j => (h.1 j).isCompact

theorem box_inj {k : ℕ} {f : Fin k → Test} (h : Sp f) : box f ⊆ {x | Injective x} := fun x hx i j e => by
  by_contra n
  have a := hx i trivial
  have b := hx j trivial
  beta_reduce at a b
  rw [e] at a
  exact Set.disjoint_left.1 (h.2 i j n) a b

theorem prod_out {k : ℕ} {f : Fin k → Test} {x : Fin k → E4} (hx : x ∉ box f) : ∏ j, f j (x j) = 0 := by
  by_contra n
  exact hx fun j _ => subset_tsupport _ (Finset.prod_ne_zero_iff.1 n j (Finset.mem_univ j))

theorem prod_noninj {k : ℕ} {f : Fin k → Test} (h : Sp f) {x : Fin k → E4} (hx : ¬ Injective x) :
    ∏ j, f j (x j) = 0 := prod_out fun m => hx (box_inj h m)

theorem prod_smooth {k : ℕ} (f : Fin k → Test) : ContDiff ℝ (⊤ : ℕ∞) fun x : Fin k → E4 => ∏ j, f j (x j) :=
  contDiff_prod fun j _ => ((f j).smooth ⊤).comp (contDiff_apply ℝ E4 j)

section kernel
variable {K : Ker T.L} (h : Clauses T K)
include h

theorem dens_integrable {k : ℕ} (V : Fin k → T.L) {f : Fin k → Test} (hf : Sp f) :
    Integrable fun x : Fin k → E4 => K k x V * ∏ j, f j (x j) := by
  refine (integrableOn_iff_integrable_of_support_subset (s := box f) fun x hx => ?_).mp ?_
  · by_contra n
    exact hx (by beta_reduce; rw [prod_out n, mul_zero])
  · refine ContinuousOn.integrableOn_compact (box_compact hf) ?_
    exact ((h.smooth k V).continuousOn.mono (box_inj hf)).mul (prod_smooth f).continuous.continuousOn

theorem dens_smooth {k : ℕ} (V : Fin k → T.L) {f : Fin k → Test} (hf : Sp f) :
    ContDiff ℝ (⊤ : ℕ∞) fun x : Fin k → E4 => K k x V * ∏ j, f j (x j) := by
  rw [contDiff_iff_contDiffAt]
  intro x
  by_cases hx : Injective x
  · exact ((h.smooth k V).contDiffAt ((injective_open k).mem_nhds hx)).mul (prod_smooth f).contDiffAt
  · have : (fun x : Fin k → E4 => K k x V * ∏ j, f j (x j)) =ᶠ[𝓝 x] fun _ => 0 := by
      filter_upwards [(box_compact hf).isClosed.isOpen_compl.mem_nhds fun m => hx (box_inj hf m)] with y hy
      rw [prod_out hy, mul_zero]
    exact contDiffAt_const.congr_of_eventuallyEq this

/-! ## Rules -/

variable {ω : Word T.L → ℂ} (r : Rep K ω)
include r

theorem rep_upd {k : ℕ} (w : Fin k → T.L × Test) (j : Fin k) (V : T.L) (f : Test)
    (hs : Sp (update (fun i => (w i).2) j f)) :
    ω (List.ofFn (update w j (V, f))) =
      ∫ x : Fin k → E4, K k x (update (fun i => (w i).1) j V) * ∏ i, update (fun i => (w i).2) j f i (x i) := by
  have e1 : (fun i => (update w j (V, f) i).1) = update (fun i => (w i).1) j V := by
    funext i; by_cases e : i = j
    · subst e; simp
    · simp [e]
  have e2 : (fun i => (update w j (V, f) i).2) = update (fun i => (w i).2) j f := by
    funext i; by_cases e : i = j
    · subst e; simp
    · simp [e]
  have e3 : ∀ i, (update w j (V, f) i).2 = update (fun i => (w i).2) j f i := fun i => congrFun e2 i
  rw [r k _ (by rw [e2]; exact hs)]
  simp only [e1, e3]

omit h r in
theorem sp_of {k : ℕ} {w : Fin k → T.L × Test} {j : Fin k} {V : T.L} {f : Test}
    (hs : SepA (tests (List.ofFn (update w j (V, f))))) : Sp (update (fun i => (w i).2) j f) := by
  rw [sepA_tests] at hs
  convert hs using 1
  funext i; by_cases e : i = j
  · subst e; simp
  · simp [e]

theorem rep_perm {k : ℕ} {i j : Fin k} (ij : i.val + 1 = j.val) (w : Fin k → T.L × Test) (hs : Sp fun a => (w a).2)
    (c : ℂ) (hc : ∀ x, Injective x → K k (x ∘ Equiv.swap i j) ((fun a => (w a).1) ∘ Equiv.swap i j) =
      c * K k x fun a => (w a).1) : ω (List.ofFn (w ∘ Equiv.swap i j)) = c * ω (List.ofFn w) := by
  have hs' : Sp fun a => ((w ∘ Equiv.swap i j) a).2 :=
    ⟨fun a => hs.1 _, fun a b n => hs.2 _ _ ((Equiv.swap i j).injective.ne n)⟩
  rw [r _ _ hs, r _ _ hs', ← integral_const_mul,
    ← (volume_measurePreserving_piCongrLeft (fun _ : Fin k => E4) (Equiv.swap i j)).integral_comp'
      (g := fun x : Fin k → E4 => K k x (fun a => ((w ∘ Equiv.swap i j) a).1) * ∏ a, ((w ∘ Equiv.swap i j) a).2 (x a))]
  refine integral_congr_ae (Eventually.of_forall fun x => ?_)
  have e : MeasurableEquiv.piCongrLeft (fun _ : Fin k => E4) (Equiv.swap i j) x = x ∘ Equiv.swap i j := by
    funext a
    have := Equiv.piCongrLeft_apply_apply (fun _ : Fin k => E4) (Equiv.swap i j) x (Equiv.swap i j a)
    rw [Equiv.swap_apply_self] at this
    simpa using this
  beta_reduce
  rw [e]
  have p : ∏ a, ((w ∘ Equiv.swap i j) a).2 ((x ∘ Equiv.swap i j) a) = ∏ a, (w a).2 (x a) :=
    Equiv.prod_comp (Equiv.swap i j) fun a => (w a).2 (x a)
  rw [p]
  by_cases hx : Injective x
  · rw [← mul_assoc, ← hc x hx]; rfl
  · rw [prod_noninj hs hx]; simp

omit h r in
theorem swap_update {k : ℕ} {i j : Fin k} (n : i ≠ j) {α : Type*} (w : Fin k → α) (p q : α) :
    update (update w i q) j p = update (update w i p) j q ∘ Equiv.swap i j := by
  funext a
  by_cases h1 : a = i
  · subst h1; simp only [comp_apply, Equiv.swap_apply_left, update_self, update_of_ne n]
  by_cases h2 : a = j
  · subst h2; simp only [comp_apply, Equiv.swap_apply_right, update_self, update_of_ne n]
  simp [h1, h2, Equiv.swap_apply_of_ne_of_ne h1 h2]

theorem int_deriv {k : ℕ} (V : Fin k → T.L) (f : Fin k → Test) (hf : Sp f) (j : Fin k) (μ : Fin 4) :
    ∫ x : Fin k → E4, K k x (update V j (T.der μ (V j))) * ∏ i, f i (x i) =
      -∫ x : Fin k → E4, K k x V * ∏ i, update f j (partialT μ (f j)) i (x i) := by
  let v : Fin k → E4 := Pi.single j (EuclideanSpace.single μ (1 : ℝ))
  let u : (Fin k → E4) → ℂ := fun x => K k x V * ∏ i, f i (x i)
  have su : ContDiff ℝ (⊤ : ℕ∞) u := dens_smooth h V hf
  have hf' : Sp (update f j (partialT μ (f j))) := by
    have s : ∀ i, tsupport (update f j (partialT μ (f j)) i) ⊆ tsupport (f i) := fun i => by
      by_cases e : i = j
      · subst e; simpa using partial_support μ (f i)
      · simp [e]
    exact ⟨fun i => (hf.1 i).of_isClosed_subset (isClosed_tsupport _) (s i),
      fun a b n => (hf.2 a b n).mono (s a) (s b)⟩
  have cu : HasCompactSupport u := HasCompactSupport.intro (box_compact hf) fun x hx => by
    simp only [u, prod_out hx, mul_zero]
  have z : ∫ x, fderiv ℝ u x v = 0 := by
    have := integral_mul_fderiv_eq_neg_fderiv_mul_of_integrable (μ := (volume : Measure (Fin k → E4)))
      (f := u) (g := fun _ => (1 : ℂ)) (v := v)
      (by simpa using ((su.continuous_fderiv (by simp)).clm_apply continuous_const).integrable_of_hasCompactSupport
          (cu.fderiv_apply (𝕜 := ℝ) v))
      (by simp) (by simpa using su.continuous.integrable_of_hasCompactSupport cu)
      (su.differentiable (by simp)) (differentiable_const _)
    simpa using this.symm
  have d : ∀ x, fderiv ℝ u x v = K k x (update V j (T.der μ (V j))) * ∏ i, f i (x i) +
      K k x V * ∏ i, update f j (partialT μ (f j)) i (x i) := by
    intro x
    by_cases hx : x ∈ box f
    · have ix := box_inj hf hx
      have line : ∀ t : ℝ, x + t • v = update x j (x j + t • EuclideanSpace.single μ (1 : ℝ)) := fun t => by
        funext i
        by_cases e : i = j
        · subst e; simp [v]
        · simp [v, e]
      have h1 : HasDerivAt (fun t : ℝ => u (x + t • v)) (fderiv ℝ u x v) 0 := by
        have a : HasFDerivAt u (fderiv ℝ u x) (x + (0 : ℝ) • v) := by
          rw [zero_smul, add_zero]; exact (su.differentiable (by simp) x).hasFDerivAt
        have b : HasDerivAt (fun t : ℝ => x + t • v) v 0 := by
          simpa using ((hasDerivAt_id (0 : ℝ)).smul_const v).const_add x
        exact a.comp_hasDerivAt 0 b
      have h2 := h.der k j V x μ ix
      have h3 : HasDerivAt (fun t : ℝ => ∏ i, f i (update x j (x j + t • EuclideanSpace.single μ (1 : ℝ)) i))
          (∏ i, update f j (partialT μ (f j)) i (x i)) 0 := by
        have p : ∀ t : ℝ, ∏ i, f i (update x j (x j + t • EuclideanSpace.single μ (1 : ℝ)) i) =
            f j (x j + t • EuclideanSpace.single μ (1 : ℝ)) * ∏ i ∈ Finset.univ.erase j, f i (x i) := fun t => by
          rw [← Finset.mul_prod_erase _ _ (Finset.mem_univ j), update_self]
          congr 1
          exact Finset.prod_congr rfl fun i hi => by rw [update_of_ne (Finset.ne_of_mem_erase hi)]
        have q : ∏ i, update f j (partialT μ (f j)) i (x i) =
            partialT μ (f j) (x j) * ∏ i ∈ Finset.univ.erase j, f i (x i) := by
          rw [← Finset.mul_prod_erase _ _ (Finset.mem_univ j), update_self]
          congr 1
          exact Finset.prod_congr rfl fun i hi => by rw [update_of_ne (Finset.ne_of_mem_erase hi)]
        simp only [p]
        rw [q]
        refine HasDerivAt.mul_const ?_ _
        have a : HasFDerivAt (f j) (fderiv ℝ (f j) (x j)) (x j + (0 : ℝ) • EuclideanSpace.single μ (1 : ℝ)) := by
          rw [zero_smul, add_zero]; exact (f j).differentiableAt.hasFDerivAt
        have b : HasDerivAt (fun t : ℝ => x j + t • EuclideanSpace.single μ (1 : ℝ)) (EuclideanSpace.single μ (1 : ℝ)) 0 := by
          simpa using ((hasDerivAt_id (0 : ℝ)).smul_const (EuclideanSpace.single μ (1 : ℝ))).const_add (x j)
        exact a.comp_hasDerivAt 0 b
      have h4 := h2.mul h3
      simp only [zero_smul, add_zero, update_eq_self] at h4
      refine (h1.congr_of_eventuallyEq (Eventually.of_forall fun t => ?_)).unique h4
      simp only [u, line]; rfl
    · have hx' : x ∉ box (update f j (partialT μ (f j))) := fun m => hx fun i _ => by
        have := m i trivial
        by_cases e : i = j
        · subst e; simp only [update_self] at this; exact partial_support μ _ this
        · simpa [e] using this
      have : u =ᶠ[𝓝 x] fun _ => 0 := by
        filter_upwards [(box_compact hf).isClosed.isOpen_compl.mem_nhds hx] with y hy
        simp only [u, prod_out hy, mul_zero]
      rw [this.fderiv_eq, prod_out hx, prod_out hx']; simp
  simp only [d] at z
  rw [integral_add (dens_integrable h _ hf) (dens_integrable h _ hf')] at z
  linear_combination z

end kernel

end LatticeDag.Xi
