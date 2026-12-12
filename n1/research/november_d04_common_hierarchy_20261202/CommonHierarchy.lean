import Mathlib.Analysis.Complex.Basic
import Mathlib.Topology.Sequences
import Mathlib.Topology.Compactness.Compact
import Mathlib.Topology.Constructions
import Mathlib.Analysis.Normed.Module.Seminorm.Basic
import Mathlib.Topology.MetricSpace.Cauchy
import Mathlib.Topology.Order.OrderClosed
import Mathlib.Tactic.Linarith

open Filter Set
open scoped Topology BigOperators

namespace D04

/-- Countably many scalar coordinates, each in a compact set, have one
strictly increasing subsequence converging in every coordinate. The index
set can simultaneously encode degree, chart, contact type and dense tests. -/
theorem common_compact_subseq {I : Type*} [Countable I]
    (x : ℕ → I → ℂ) (K : I → Set ℂ)
    (hK : ∀ i, IsCompact (K i)) (hx : ∀ n i, x n i ∈ K i) :
    ∃ v : I → ℂ, (∀ i, v i ∈ K i) ∧
      ∃ φ : ℕ → ℕ, StrictMono φ ∧
        ∀ i, Tendsto (fun n => x (φ n) i) atTop (𝓝 (v i)) := by
  have hprod : IsCompact {z : I → ℂ | ∀ i, z i ∈ K i} :=
    isCompact_pi_infinite hK
  obtain ⟨v,hv,φ,hφ,ht⟩ := hprod.tendsto_subseq hx
  refine ⟨v,hv,φ,hφ,?_⟩
  intro i
  exact tendsto_pi_nhds.mp ht i

/-- Coordinate-dependent uniform bounds suffice; no uniform all-degree bound. -/
theorem common_bounded_subseq {I : Type*} [Countable I]
    (x : ℕ → I → ℂ) (B : I → ℝ)
    (hx : ∀ n i, ‖x n i‖ ≤ B i) :
    ∃ v : I → ℂ, (∀ i, ‖v i‖ ≤ B i) ∧
      ∃ φ : ℕ → ℕ, StrictMono φ ∧
        ∀ i, Tendsto (fun n => x (φ n) i) atTop (𝓝 (v i)) := by
  obtain ⟨v,hv,φ,hφ,hlim⟩ := common_compact_subseq x
    (fun i => Metric.closedBall 0 (B i))
    (fun _ => isCompact_closedBall _ _)
    (fun n i => by simpa [Metric.mem_closedBall, dist_zero_right] using hx n i)
  refine ⟨v,?_,φ,hφ,hlim⟩
  intro i
  simpa [Metric.mem_closedBall,dist_zero_right] using hv i

/-- One countable index allows arbitrary finite degree and finite ordered tuples
of countable dense tests. Add other countable tags by products or sigma types. -/
theorem arbitrary_degree_countable : Countable (Σ n : ℕ, Fin n → ℕ) := by infer_instance

/-- A strictly monotone regulator subsequence tends to infinity. -/
theorem common_subseq_cofinal (φ : ℕ → ℕ) (hφ : StrictMono φ) :
    Tendsto φ atTop atTop := hφ.tendsto_atTop

/-- All limits below use the same fixed subsequence, where identity equalities
may even hold only eventually on it. -/
theorem pass_normalization {u : ℕ → ℂ} {z : ℂ}
    (hu : Tendsto u atTop (𝓝 z)) (h : ∀ᶠ n in atTop, u n = 1) : z = 1 := by
  exact tendsto_nhds_unique hu (tendsto_const_nhds.congr' (h.mono fun _ hn => hn.symm))

theorem pass_addition {u v w : ℕ → ℂ} {a b c : ℂ}
    (hu : Tendsto u atTop (𝓝 a)) (hv : Tendsto v atTop (𝓝 b))
    (hw : Tendsto w atTop (𝓝 c)) (h : ∀ᶠ n in atTop, w n = u n + v n) :
    c = a+b := by
  exact tendsto_nhds_unique hw ((hu.add hv).congr' (h.mono fun _ hn => hn.symm))

theorem pass_scaling {u v k : ℕ → ℂ} {a b s : ℂ}
    (hu : Tendsto u atTop (𝓝 a)) (hv : Tendsto v atTop (𝓝 b))
    (hk : Tendsto k atTop (𝓝 s)) (h : ∀ᶠ n in atTop, v n = k n*u n) :
    b = s*a := by
  exact tendsto_nhds_unique hv ((hk.mul hu).congr' (h.mono fun _ hn => hn.symm))

theorem pass_adjoint {u v : ℕ → ℂ} {a b : ℂ} (sgn : ℂ)
    (hu : Tendsto u atTop (𝓝 a)) (hv : Tendsto v atTop (𝓝 b))
    (h : ∀ᶠ n in atTop, v n = sgn*star (u n)) :
    b = sgn*star a := by
  have hs : Tendsto (fun n => star (u n)) atTop (𝓝 (star a)) :=
    (continuous_star.continuousAt.tendsto.comp hu)
  exact tendsto_nhds_unique hv ((tendsto_const_nhds.mul hs).congr' (h.mono fun _ hn => hn.symm))

theorem pass_overlap {u v : ℕ → ℂ} {a b : ℂ}
    (hu : Tendsto u atTop (𝓝 a)) (hv : Tendsto v atTop (𝓝 b))
    (h : ∀ᶠ n in atTop, u n = v n) : a=b := by
  exact tendsto_nhds_unique hu (hv.congr' (h.mono fun _ hn => hn.symm))

theorem pass_vanishing_error {u v e : ℕ → ℂ} {a b : ℂ}
    (hu : Tendsto u atTop (𝓝 a)) (hv : Tendsto v atTop (𝓝 b))
    (he : Tendsto e atTop (𝓝 0)) (h : ∀ᶠ n in atTop, u n=v n+e n) :
    a=b := by
  have ht : Tendsto u atTop (𝓝 (b+0)) := (hv.add he).congr' (h.mono fun _ hn => hn.symm)
  simpa using tendsto_nhds_unique hu ht

/-- Uniform approximation by dense coordinates suffices to extend convergence
on the same subsequence to every test, without re-extraction. This hypothesis
is supplied by common test seminorm estimates; no topology on the raw test
set is needed in this formulation. -/
theorem extend_common_limits {I X : Type*}
    (F : ℕ → X → ℂ) (dense : I → X) (φ : ℕ → ℕ)
    (v : I → ℂ)
    (hd : ∀ i, Tendsto (fun n => F (φ n) (dense i)) atTop (𝓝 (v i)))
    (ha : ∀ x (ε : ℝ), 0 < ε → ∃ i, ∀ n, dist (F n x) (F n (dense i)) < ε) :
    ∃ L : X → ℂ, (∀ x, Tendsto (fun n => F (φ n) x) atTop (𝓝 (L x))) ∧
      (∀ i, L (dense i) = v i) := by
  have hC : ∀ x, CauchySeq (fun n => F (φ n) x) := by
    intro x
    apply Metric.cauchySeq_iff.mpr
    intro ε hε
    obtain ⟨i, hi⟩ := ha x (ε/3) (by linarith)
    obtain ⟨N,hN⟩ := Metric.cauchySeq_iff.mp (hd i).cauchySeq (ε/3) (by linarith)
    refine ⟨N, ?_⟩
    intro m hm n hn
    have h1 := hi (φ m)
    have h2 := hN m hm n hn
    have h3 := hi (φ n)
    have h4 := dist_triangle (F (φ m) x) (F (φ m) (dense i)) (F (φ n) x)
    have h5 := dist_triangle (F (φ m) (dense i)) (F (φ n) (dense i)) (F (φ n) x)
    rw [dist_comm (F (φ n) (dense i)) (F (φ n) x)] at h5
    linarith
  choose L hL using fun x => cauchySeq_tendsto_of_complete (hC x)
  exact ⟨L,hL,fun i => tendsto_nhds_unique (hL (dense i)) (hd i)⟩

/-- Retain every actual uniform test bound rather than losing a constant. -/
theorem pass_test_bound {X : Type*} (F : ℕ → X → ℂ) (L : X → ℂ)
    (b : X → ℝ) (hL : ∀ x, Tendsto (fun n => F n x) atTop (𝓝 (L x)))
    (hb : ∀ n x, ‖F n x‖ ≤ b x) : ∀ x, ‖L x‖ ≤ b x := by
  intro x
  exact le_of_tendsto' (continuous_norm.continuousAt.tendsto.comp (hL x)) fun n => hb n x

/-- Moving tests can be compared by a vanishing scalar coefficient error,
on the same full limit sequence. -/
theorem pass_moving_tests {u v : ℕ → ℂ} {a : ℂ}
    (hu : Tendsto u atTop (𝓝 a)) (h : Tendsto (fun n => v n-u n) atTop (𝓝 0)) :
    Tendsto v atTop (𝓝 a) := by
  have ht := h.add hu
  simpa only [sub_add_cancel, zero_add] using ht

/-- On a prescribed subsequence, extend a linear family from seminorm-dense
tests. This lemma does not select a new subsequence. -/
theorem linear_extend_on_subseq {I X : Type*} 
    [AddCommGroup X] [Module ℂ X]
    (F : ℕ → X →ₗ[ℂ] ℂ) (dense : I → X) (p : Seminorm ℂ X) (C : ℝ)
    (hc : 0 ≤ C) (hb : ∀ n x, ‖F n x‖ ≤ C*p x)
    (ha : ∀ x (ε : ℝ), 0 < ε → ∃ i, p (x-dense i) < ε)
    (φ : ℕ → ℕ) (v : I → ℂ)
    (hd : ∀ i, Tendsto (fun n => F (φ n) (dense i)) atTop (𝓝 (v i))) :
    ∃ L : X →ₗ[ℂ] ℂ,
      (∀ x, Tendsto (fun n => F (φ n) x) atTop (𝓝 (L x))) ∧
      (∀ x, ‖L x‖ ≤ C*p x) := by
  have happrox : ∀ x (ε : ℝ), 0 < ε →
      ∃ i, ∀ n, dist (F n x) (F n (dense i)) < ε := by
    intro x ε hε
    have hp : 0 < C+1 := by linarith
    obtain ⟨i,hi⟩ := ha x (ε/(C+1)) (div_pos hε hp)
    refine ⟨i,?_⟩
    intro n
    have hineq := (lt_div_iff₀ hp).mp hi
    have hp0 : 0≤p (x-dense i) := apply_nonneg p _
    rw [dist_eq_norm,← map_sub]
    exact (hb n (x-dense i)).trans_lt (by nlinarith)
  obtain ⟨L,hL,_⟩ := extend_common_limits (fun n x => F n x) dense φ v hd happrox
  have hadd : ∀ x y, L (x+y)=L x+L y := by
    intro x y
    exact pass_addition (hL x) (hL y) (hL (x+y))
      (Eventually.of_forall fun n => map_add (F (φ n)) x y)
  have hsmul : ∀ (z : ℂ) x, L (z • x)=z • L x := by
    intro z x
    apply pass_scaling (hL x) (hL (z • x)) (tendsto_const_nhds (x := z))
    exact Eventually.of_forall fun n => by simp [map_smul]
  let L' : X →ₗ[ℂ] ℂ := {
    toFun := L
    map_add' := hadd
    map_smul' := hsmul }
  exact ⟨L',hL,pass_test_bound (fun n x => F (φ n) x) L
    (fun x => C*p x) hL (fun n x => hb (φ n) x)⟩

/-- One common subsequence and extension for a linear test family with an
actual complex seminorm. Dense means dense for this seminorm; uniform
bounds imply approximation simultaneously at every cutoff. -/
theorem linear_seminorm_subseq {I X : Type*} [Countable I]
    [AddCommGroup X] [Module ℂ X]
    (F : ℕ → X →ₗ[ℂ] ℂ) (dense : I → X) (p : Seminorm ℂ X) (C : ℝ)
    (hc : 0 ≤ C) (hb : ∀ n x, ‖F n x‖ ≤ C*p x)
    (ha : ∀ x (ε : ℝ), 0 < ε → ∃ i, p (x-dense i) < ε) :
    ∃ (φ : ℕ → ℕ) (L : X →ₗ[ℂ] ℂ), StrictMono φ ∧
      (∀ x, Tendsto (fun n => F (φ n) x) atTop (𝓝 (L x))) ∧
      (∀ x, ‖L x‖ ≤ C*p x) := by
  obtain ⟨v,_,φ,hφ,hd⟩ := common_bounded_subseq
    (fun n i => F n (dense i)) (fun i => C*p (dense i))
    (fun n i => hb n (dense i))
  obtain ⟨L,hL,hbound⟩ := linear_extend_on_subseq F dense p C hc hb ha φ v hd
  exact ⟨φ,L,hφ,hL,hbound⟩

/-- The D04 hierarchy: countably many chart/word/contact types, possibly
different test modules and seminorms, one and the same cutoff subsequence.
No uniform bound over all chart types is assumed, and no identification of
separated with coincident charts is made. -/
theorem family_linear_seminorm_subseq {W : Type*} [Countable W]
    {I X : W → Type*} [∀ w, Countable (I w)]
    [∀ w, AddCommGroup (X w)] [∀ w, Module ℂ (X w)]
    (F : ℕ → (w : W) → X w →ₗ[ℂ] ℂ)
    (dense : (w : W) → I w → X w)
    (p : (w : W) → Seminorm ℂ (X w)) (C : W → ℝ)
    (hc : ∀ w, 0 ≤ C w) (hb : ∀ n w x, ‖F n w x‖ ≤ C w * p w x)
    (ha : ∀ w x (ε : ℝ), 0 < ε → ∃ i, p w (x-dense w i) < ε) :
    ∃ (φ : ℕ → ℕ) (L : (w : W) → X w →ₗ[ℂ] ℂ), StrictMono φ ∧
      (∀ w x, Tendsto (fun n => F (φ n) w x) atTop (𝓝 (L w x))) ∧
      (∀ w x, ‖L w x‖ ≤ C w*p w x) := by
  obtain ⟨v,_,φ,hφ,hd⟩ := common_bounded_subseq
    (fun n (i : Σ w, I w) => F n i.1 (dense i.1 i.2))
    (fun i => C i.1*p i.1 (dense i.1 i.2))
    (fun n i => hb n i.1 (dense i.1 i.2))
  have hex : ∀ w, ∃ L : X w →ₗ[ℂ] ℂ,
      (∀ x, Tendsto (fun n => F (φ n) w x) atTop (𝓝 (L x))) ∧
      (∀ x, ‖L x‖ ≤ C w*p w x) := by
    intro w
    exact linear_extend_on_subseq (fun n => F n w) (dense w) (p w) (C w)
      (hc w) (fun n x => hb n w x) (ha w) φ (fun i => v ⟨w,i⟩)
      (fun i => hd ⟨w,i⟩)
  choose L hL hbound using hex
  exact ⟨φ,L,hφ,hL,hbound⟩

/-- Finite sums of converging source coefficients with converging scalar
weights, e.g. overlap, grading or contact identities. The finite roster is
fixed, and no interchange of an infinite sum and a limit is claimed. -/
theorem tendsto_finite_weighted_sum {J : Type*} (S : Finset J)
    (u k : ℕ → J → ℂ) (a b : J → ℂ)
    (hu : ∀ i, Tendsto (fun n => u n i) atTop (𝓝 (a i)))
    (hk : ∀ i, Tendsto (fun n => k n i) atTop (𝓝 (b i))) :
    Tendsto (fun n => ∑ i ∈ S, k n i*u n i) atTop (𝓝 (∑ i ∈ S, b i*a i)) := by
  classical
  induction S using Finset.induction_on with
  | empty => simp
  | @insert j S hj ih =>
    simp only [Finset.sum_insert hj]
    exact ((hk j).mul (hu j)).add ih

theorem pass_finite_relation {J : Type*} (S : Finset J)
    (u k : ℕ → J → ℂ) (a b : J → ℂ)
    (r e : ℕ → ℂ) (z : ℂ)
    (hu : ∀ i, Tendsto (fun n => u n i) atTop (𝓝 (a i)))
    (hk : ∀ i, Tendsto (fun n => k n i) atTop (𝓝 (b i)))
    (hr : Tendsto r atTop (𝓝 z))
    (he : Tendsto e atTop (𝓝 0))
    (h : ∀ᶠ n in atTop, r n = (∑ i ∈ S,k n i*u n i)+e n) :
    z = ∑ i ∈ S, b i*a i :=
  pass_vanishing_error hr (tendsto_finite_weighted_sum S u k a b hu hk) he h

end D04
#print axioms D04.common_compact_subseq
#print axioms D04.common_bounded_subseq
#print axioms D04.arbitrary_degree_countable
#print axioms D04.common_subseq_cofinal
#print axioms D04.pass_normalization
#print axioms D04.pass_addition
#print axioms D04.pass_scaling
#print axioms D04.pass_adjoint
#print axioms D04.pass_overlap
#print axioms D04.pass_vanishing_error
#print axioms D04.extend_common_limits
#print axioms D04.pass_test_bound
#print axioms D04.pass_moving_tests
#print axioms D04.linear_seminorm_subseq
#print axioms D04.linear_extend_on_subseq
#print axioms D04.family_linear_seminorm_subseq
#print axioms D04.tendsto_finite_weighted_sum
#print axioms D04.pass_finite_relation
