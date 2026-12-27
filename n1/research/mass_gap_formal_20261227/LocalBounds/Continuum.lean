import LocalBounds.Hook
import LocalBounds.Compose
import LocalBounds.Bounded
import XuGap.EnergyBlocks
import Mathlib.Analysis.InnerProductSpace.ProdL2
import XuGap.Anomaly
import XuGap.ChargeBounds
import XuGap.ScaledField
import XuGap.TensorGap
import XuGap.OddBox
import Mathlib.Analysis.InnerProductSpace.LinearPMap
import Mathlib.Topology.Algebra.Module.LinearPMap
import Mathlib.Analysis.Normed.Operator.Banach
import Mathlib.Tactic.Module

/-!
# The common physical domain (Xu §3, Appendix C.1)

One positive-metric vacuum sector. All unbounded products below are on
the same smooth energy submodule. The two-sided polynomial estimate is
an input on forms. There is no one-sided estimate on a point field.
Only smooth smears and their finite words have full-output columns.

The bounded right columns use the closed graph theorem. In particular
no extra smooth-to-smooth continuity axiom is needed for a word.
-/

noncomputable section
open MeasureTheory Set Filter Topology
open scoped InnerProductSpace ComplexConjugate ContDiff ENat
namespace XuGap.Continuum
set_option maxHeartbeats 600000
set_option synthInstance.maxHeartbeats 100000

variable {H : Type*} [NormedAddCommGroup H] [InnerProductSpace ℂ H]
  {D : Submodule ℂ H}

local notation "Op" => H →L[ℂ] H
local notation "EndD" => Module.End ℂ D
local notation "adj" => ContinuousLinearMap.adjoint

/-- Membership in the domain of the n-th power of 1 + G.
Only vectors in the domain of G may take a step. -/
def powerDomain (G : H →ₗ.[ℂ] H) : ℕ → H → Prop
  | 0, _ => True
  | n+1, x => ∃ h : x ∈ G.domain, powerDomain G n (x + G ⟨x,h⟩)

/-- A coordinate-free presentation of the whole intersection of domains.
The spectral projection laws are the A2 input, on this very restriction.
The normalization excludes the zero Hilbert space. -/
structure Sector (D : Submodule ℂ H) [CompleteSpace H] where
  G : H →ₗ.[ℂ] H
  self : IsSelfAdjoint G
  smooth : ∀ x : H, x ∈ D ↔ ∀ n, powerDomain G n x
  energy : Module.End ℂ D
  action : ∀ x : D, ((x : H), (energy x : H)) ∈ G.graph
  P : ℝ → H →L[ℂ] H
  cut : EnergyCut energy P
  exhaust : ∀ x, Tendsto (fun n : ℕ => P n x) atTop (𝓝 x)
  Ω : D
  unit : ‖Ω‖ = 1
  ground : energy Ω = 0
  unique : ∀ x, energy x = 0 → (x : H) ∈ Submodule.span ℂ ({(Ω : H)} : Set H)

variable [CompleteSpace H] (s : Sector D)

include s in
theorem Sector.dense : Dense (D : Set H) := by
  intro x
  exact mem_closure_of_tendsto (s.exhaust x)
    (Eventually.of_forall fun n => s.cut.domain n (Nat.cast_nonneg _) x)

theorem Sector.symmetry : CoreAdjoint s.energy s.energy := by
  intro x y
  have h := LinearPMap.adjoint_isFormalAdjoint s.self.dense_domain
  rw [show s.G.adjoint = s.G from s.self] at h
  obtain ⟨a,ha,hx⟩ := s.G.mem_graph_iff.mp (s.action x)
  obtain ⟨b,hb,hy⟩ := s.G.mem_graph_iff.mp (s.action y)
  simpa only [ha,hb,hx,hy] using h a b

theorem Sector.nest {e t : ℝ} (he : 0 ≤ e) (het : e ≤ t) (x : H) :
    s.P t (s.P e x) = s.P e x := by
  apply s.cut.of_powers (he.trans het) (ψ := s.cut.core he x) ‖s.cut.core he x‖
  intro n
  exact (s.cut.low_powers he (s.cut.core_fixed he x) n).2.trans
    (mul_le_mul_of_nonneg_right (pow_le_pow_left₀ he het n) (norm_nonneg _))

theorem Sector.fix {e : ℝ} (he : 0 ≤ e) : s.P e s.Ω = (s.Ω : H) := by
  apply s.cut.of_powers he ‖s.Ω‖
  rintro (_ | n)
  · simp
  rw [pow_succ, Module.End.mul_apply, s.ground, map_zero, norm_zero]
  positivity

theorem Sector.projection {e : ℝ} (he : 0 ≤ e) :
    adj (s.P e) * s.P e = s.P e := by
  have h : adj (s.P e) = s.P e := by
    ext x
    apply ext_inner_left ℂ
    intro y
    rw [ContinuousLinearMap.adjoint_inner_right, s.cut.hermitian e he]
  rw [h]
  exact ContinuousLinearMap.ext (s.cut.idem e he)

/-- The actual *-algebra for the external legs. The unrestricted ring of
all algebraic endomorphisms need not have an adjoint on D. -/
def algebra (D : Submodule ℂ H) : Subalgebra ℂ (Module.End ℂ D) where
  carrier := {A | ∃ B, CoreAdjoint A B}
  add_mem' := by
    rintro A B ⟨U,h⟩ ⟨V,k⟩
    exact ⟨U+V,fun x y => by
      rw [LinearMap.add_apply,LinearMap.add_apply,inner_add_left,inner_add_right,h,k]⟩
  mul_mem' := by
    rintro A B ⟨U,h⟩ ⟨V,k⟩
    exact ⟨V*U,h.mul k⟩
  algebraMap_mem' := by
    intro z
    refine ⟨conj z • (1 : Module.End ℂ D),fun x y => ?_⟩
    rw [Algebra.algebraMap_eq_smul_one,LinearMap.smul_apply,
      LinearMap.smul_apply,inner_smul_left,inner_smul_right,Module.End.one_apply,Module.End.one_apply]

abbrev Ops (D : Submodule ℂ H) := ↥(algebra D)

namespace Ops
variable (A B : Ops D)

def act : EndD := A.val

def dagger : Ops D :=
  let h : ∃ B, CoreAdjoint A.act B := A.property
  ⟨h.choose, A.act, fun x y => by
    rw [← inner_conj_symm, ← h.choose_spec, inner_conj_symm]⟩

omit [CompleteSpace H] in
theorem pair : CoreAdjoint A.act A.dagger.act :=
  (show ∃ B, CoreAdjoint A.act B from A.property).choose_spec

omit [CompleteSpace H] in
theorem involution : A.dagger.dagger = A := by
  apply Subtype.ext
  exact A.dagger.pair.unique fun x y => by
    rw [← inner_conj_symm, ← A.pair, inner_conj_symm]
    rfl

omit [CompleteSpace H] in
theorem reverse : (A * B).dagger = B.dagger * A.dagger := by
  apply Subtype.ext
  exact (A*B).pair.unique (A.pair.mul B.pair)

def unbounded : H →ₗ.[ℂ] H := ⟨D,D.subtype.comp A.act⟩

omit [CompleteSpace H] in
theorem graph :
    (A.unbounded.graph : Set (H × H)) = range (fun x : D => ((x : H),(A.act x : H))) := by
  ext z
  exact A.unbounded.mem_graph_iff'

omit [CompleteSpace H] in
/-- Passing the adjoint relation to the closure in the ambient product. -/
theorem graph_pair {z : H × H} (hz : z ∈ A.unbounded.graph.topologicalClosure)
    (y : D) : ⟪z.2,(y : H)⟫_ℂ = ⟪z.1,(A.dagger.act y : H)⟫_ℂ := by
  have hc : IsClosed {p : H × H | ⟪p.2,(y : H)⟫_ℂ = ⟪p.1,(A.dagger.act y : H)⟫_ℂ} :=
    isClosed_eq (continuous_snd.inner continuous_const) (continuous_fst.inner continuous_const)
  refine closure_minimal ?_ hc hz
  change (A.unbounded.graph : Set (H × H)) ⊆ _
  rw [A.graph]
  rintro _ ⟨x,rfl⟩
  exact A.pair x y

omit [CompleteSpace H] in
theorem closable (hd : Dense (D : Set H)) : A.unbounded.IsClosable := by
  refine ⟨A.unbounded.graph.topologicalClosure.toLinearPMap,?_⟩
  rw [Submodule.toLinearPMap_graph_eq]
  intro z hz h
  apply hd.eq_of_inner_left
  intro y
  rw [A.graph_pair hz, h, inner_zero_left, inner_zero_left]

theorem closed (hd : Dense (D : Set H)) :
    A.unbounded.closure.IsClosed ∧ A.unbounded.closure.HasCore D ∧
    A.unbounded.closure ≤ A.dagger.unbounded.adjoint := by
  refine ⟨(A.closable hd).closure_isClosed,A.unbounded.closureHasCore,?_⟩
  apply LinearPMap.IsFormalAdjoint.le_adjoint (show Dense (A.dagger.unbounded.domain : Set H) from hd)
  apply LinearPMap.IsFormalAdjoint.symm
  intro x y
  have hz := A.unbounded.closure.mem_graph x
  rw [← (A.closable hd).graph_closure_eq_closure_graph] at hz
  exact A.graph_pair hz y

/-- For any bounded input map whose image is smooth, the output of an
adjointable smooth operator is bounded in H, with no output projection. -/
def column (hd : Dense (D : Set H)) (V : Op) (hV : ∀ x, V x ∈ D) : Op :=
  let L := V.toLinearMap.codRestrict D hV
  let B := D.subtype.comp (A.act.comp L)
  { toLinearMap := B
    cont := by
      apply B.continuous_of_seq_closed_graph
      intro u x y hu hy
      apply hd.eq_of_inner_left
      intro z
      have h := ((V.continuous.tendsto x).comp hu).inner (𝕜 := ℂ)
        (tendsto_const_nhds (x := (A.dagger.act z : H)))
      have g := hy.inner (𝕜 := ℂ) (tendsto_const_nhds (x := (z : H)))
      exact (tendsto_nhds_unique (g.congr' (Eventually.of_forall
        fun n => A.pair (L (u n)) z)) h).trans (A.pair (L x) z).symm }

end Ops

namespace Sector
variable {e t : ℝ}

def right (he : 0 ≤ e) (A : Ops D) : Op :=
  A.column s.dense (s.P e) (s.cut.domain e he)

def rightStar (he : 0 ≤ e) (A : Ops D) : Op := s.right he A.dagger

def compress (he : 0 ≤ e) : Ops D →ₗ[ℝ] (H →L[ℂ] H) where
  toFun A := s.P e * s.right he A
  map_add' A B := by
    ext x
    exact map_add (s.P e) (s.right he A x) (s.right he B x)
  map_smul' c A := by
    ext x
    exact map_smul ((s.P e).restrictScalars ℝ) c (s.right he A x)

theorem product (he : 0 ≤ e) (A B : Ops D) :
    s.compress he (A * B) = adj (s.rightStar he A) * s.right he B := by
  ext y
  apply ext_inner_left ℂ
  intro x
  rw [ContinuousLinearMap.mul_apply, ContinuousLinearMap.adjoint_inner_right]
  change ⟪x,s.P e (A.act (B.act (s.cut.core he y)) : H)⟫_ℂ = _
  rw [← s.cut.hermitian e he]
  exact (show CoreAdjoint A.dagger.act A.act from by
    simpa only [A.involution] using A.dagger.pair) (s.cut.core he x) (B.act (s.cut.core he y)) |>.symm

def Hamiltonian : Ops D := ⟨s.energy,s.energy,s.symmetry⟩

def HP (d : ℝ) : Op := if h : 0 ≤ d then s.right h s.Hamiltonian else 0

theorem HP_apply (he : 0 ≤ e) (x : H) :
    s.HP e x = (s.energy (s.cut.core he x) : H) := by rw [HP,dif_pos he]; rfl

theorem vac (he : 0 ≤ e) : s.right he s.Hamiltonian s.Ω = 0 := by
  change (s.energy (s.cut.core he s.Ω) : H) = 0
  rw [show s.cut.core he s.Ω = s.Ω from Subtype.ext (s.fix he), s.ground]
  rfl

theorem ham (he : 0 ≤ e) (A : Ops D) :
    s.compress he (s.Hamiltonian * A) s.Ω = s.HP e (s.right he A s.Ω) := by
  rw [s.HP_apply he]
  exact s.cut.reduce e he (A.act (s.cut.core he s.Ω))

theorem unique_low (he : 0 < e) (x : H) (h : s.HP e x = 0) :
    s.P e x ∈ Submodule.span ℂ ({(s.Ω : H)} : Set H) := by
  rw [s.HP_apply he.le] at h
  exact s.unique (s.cut.core he.le x) (Subtype.ext h)

end Sector


/-! ## From forms to finite-energy blocks -/

/-- Matrix element in the convention ⟪bra, A ket⟫.
The bound is only requested on two cut vectors. -/
structure Point (s : Sector D) where
  form : D →ₗ⋆[ℂ] D →ₗ[ℂ] ℂ
  cost : ℝ
  order : ℕ
  nonneg : 0 ≤ cost
  poly : ∀ (e : ℝ), 0 < e → ∀ u v : D, s.P e u = (u : H) → s.P e v = (v : H) →
    ‖form u v‖ ≤ cost * (1+e)^order * ‖u‖ * ‖v‖

variable {s}
namespace Point
variable (A : Point s) {e t : ℝ}

def onBand (he : 0 < e) : H →ₗ⋆[ℂ] H →ₗ[ℂ] ℂ where
  toFun x := (A.form (s.cut.core he.le x)).comp (s.cut.core he.le)
  map_add' x y := by ext z; simp
  map_smul' c x := by ext z; simp

theorem onBand_bound (he : 0 < e) (x y : H) :
    ‖A.onBand he x y‖ ≤ A.cost * (1+e)^A.order * ‖x‖ * ‖y‖ := by
  have hc := A.nonneg
  refine (A.poly e he _ _ (s.cut.core_fixed he.le x) (s.cut.core_fixed he.le y)).trans ?_
  exact mul_le_mul (mul_le_mul_of_nonneg_left (s.cut.core_contract he.le x)
    (by positivity)) (s.cut.core_contract he.le y) (norm_nonneg _) (by positivity)

/-- Riesz representation, with an adjoint to put the operator on the ket. -/
def block (e : ℝ) : Op :=
  if he : 0 < e then adj (InnerProductSpace.continuousLinearMapOfBilin
    ((A.onBand he).mkContinuous₂ _ (A.onBand_bound he))) else 0

theorem matrix (he : 0 < e) (x y : H) :
    ⟪x,A.block e y⟫_ℂ = A.form (s.cut.core he.le x) (s.cut.core he.le y) := by
  rw [block,dif_pos he,ContinuousLinearMap.adjoint_inner_right,
    InnerProductSpace.continuousLinearMapOfBilin_apply]
  rfl

theorem bound (he : 0 < e) : ‖A.block e‖ ≤ A.cost * (1+e)^A.order := by
  have hc := A.nonneg
  apply ContinuousLinearMap.opNorm_le_bound _ (by positivity)
  intro y
  by_cases h : A.block e y = 0
  · rw [h,norm_zero]; positivity
  have p := A.onBand_bound he (A.block e y) y
  change ‖A.form _ _‖ ≤ _ at p
  rw [← A.matrix he,mul_right_comm (A.cost * _) ‖A.block e y‖] at p
  have q := (Complex.re_le_norm _).trans p
  have a : (⟪A.block e y,A.block e y⟫_ℂ).re = ‖A.block e y‖ ^ 2 :=
    inner_self_eq_norm_sq (𝕜 := ℂ) _
  rw [a,sq] at q
  exact le_of_mul_le_mul_right q (norm_pos_iff.mpr h)

theorem restrict (he : 0 < e) (het : e ≤ t) :
    A.block e = (s.P e).comp ((A.block t).comp (s.P e)) := by
  ext y
  apply ext_inner_left ℂ
  intro x
  have h (v : H) : s.cut.core (he.trans_le het).le (s.P e v) = s.cut.core he.le v :=
    Subtype.ext (s.nest he.le het v)
  rw [ContinuousLinearMap.comp_apply,ContinuousLinearMap.comp_apply,
    ← s.cut.hermitian e he.le,A.matrix he,A.matrix (he.trans_le het),h,h]

/-- The exponent-zero instance needs no infrared assumption.
A nonzero dimension is supplied separately by the low-energy analysis. -/
theorem growth : FieldGrowth A.block 0 (A.cost * 2^A.order) A.order := by
  have hc := A.nonneg
  refine ⟨le_rfl, by positivity, ?_, ?_⟩
  · intro e he h1
    rw [Real.rpow_zero,mul_one]
    exact (A.bound he).trans (mul_le_mul_of_nonneg_left
      (pow_le_pow_left₀ (by positivity) (by linarith : 1+e ≤ 2) _) hc)
  · intro e he
    exact (A.bound (zero_lt_one.trans_le he)).trans (mul_le_mul_of_nonneg_right
      (le_mul_of_one_le_right hc (one_le_pow₀ (by norm_num))) (by positivity))

theorem adjoint_block {B : Point s}
    (pair : ∀ x y, B.form x y = conj (A.form y x)) (he : 0 < e) :
    B.block e = adj (A.block e) := by
  ext y
  apply ext_inner_left ℂ
  intro x
  rw [B.matrix he, pair,← A.matrix he,inner_conj_symm,ContinuousLinearMap.adjoint_inner_right]

end Point

/-- A2 identifies the finite-energy translations with the restrictions
of one full translation action. U acts on vectors in the weak formula.
No operator-norm continuity is required of the full translation group. -/
structure Motion (s : Sector D) where
  U : Spacetime → H →L[ℂ] H
  zero : U 0 = 1
  add : ∀ x y, U (x+y) = U x * U y
  unitary : ∀ x, ContinuousLinearMap.adjoint (U x) = U (-x)
  strong : ∀ v, Continuous (fun x => U x v)
  domain : ∀ x (v : D), U x v ∈ D
  tr : ℝ → Translations H
  right : ∀ b, 0 < b → ∀ x v, s.P b ((tr b).R x v) = U x (s.P b v)
  left : ∀ b, 0 < b → ∀ x v, s.P b (ContinuousLinearMap.adjoint ((tr b).L x) v) =
    U x (s.P b v)

namespace Motion
variable (m : Motion s) {d b : ℝ}

def move (x : Spacetime) (v : D) : D := ⟨m.U x v,m.domain x v⟩

abbrev sliceOrbit (Q V W : Op) (b : ℝ) (x : Spacetime) :=
  (Q * (m.tr b).L x) * W * ((m.tr b).R x * V)

end Motion


/-! ## Real compact tests and the generators of the graded algebra -/

abbrev I := Fin 4
abbrev X := Spacetime
def basis (i : I) : X := Pi.single i 1

/-- The test type may be Hook.S. Its linear reads are only constrained
on compact tests. The two operations below are evaluation and the
ordinary lower-index spacetime derivative. -/
structure Tests (S : Type*) [AddCommGroup S] [Module ℝ S] where
  val : S →ₗ[ℝ] (X → ℝ)
  smooth : ∀ f, ContDiff ℝ ∞ (val f)
  D : I → Module.End ℝ S
  deriv : ∀ i f x, val (D i f) x = fderiv ℝ (val f) x (basis i)
  full : ∀ f : X → ℝ, ContDiff ℝ ∞ f → HasCompactSupport f → ∃ g, val g = f

variable {S : Type*} [AddCommGroup S] [Module ℝ S] (t : Tests S)

def Tests.compact : Submodule ℝ S where
  carrier := {f | HasCompactSupport (t.val f)}
  zero_mem' := by simp [HasCompactSupport.zero]
  add_mem' := by
    intro f g hf hg
    rw [mem_setOf_eq,map_add]
    exact (show HasCompactSupport (t.val f) from hf).add hg
  smul_mem' := by
    intro c f hf
    rw [mem_setOf_eq,map_smul]
    exact (show HasCompactSupport (t.val f) from hf).comp_left
      (g := fun x : ℝ => c • x) (smul_zero c)

theorem Tests.deriv_mem (i : I) {f : S} (h : f ∈ t.compact) : t.D i f ∈ t.compact := by
  change HasCompactSupport (t.val _)
  rw [show t.val (t.D i f) = (fun L : X →L[ℝ] ℝ => L (basis i)) ∘ fderiv ℝ (t.val f)
    from funext (t.deriv i f)]
  exact ((show HasCompactSupport (t.val f) from h).fderiv ℝ).comp_left rfl

def space : X →L[ℝ] Spatial :=
  LinearMap.toContinuousLinearMap
    { toFun := fun x => (WithLp.equiv 2 (Fin 3 → ℝ)).symm (fun j => x j.succ)
      map_add' := by intros; rfl
      map_smul' := by intros; rfl }

def Apart (V W : Set X) :=
  ∀ x ∈ V, ∀ y ∈ W, |x 0 - y 0| < ‖space x - space y‖

/-- The grading is implemented on the ambient Hilbert space. -/
structure Grading (s : Sector D) where
  Γ : H →L[ℂ] H
  self : ContinuousLinearMap.adjoint Γ = Γ
  square : Γ * Γ = 1
  invariant : ∀ v : D, Γ v ∈ D
  evenVac : Γ s.Ω = (s.Ω : H)
  energy : ∀ e, 0 ≤ e → Commute Γ (s.P e)

def Grading.core (g : Grading s) : EndD :=
  (g.Γ.toLinearMap.comp D.subtype).codRestrict D g.invariant

def sign (odd : Bool) : ℂ := if odd then -1 else 1

variable {t} {m : Motion s} {Λ : Type*}

/-- Real smears of the generating fields. A field and its conjugate
are labels in one family. Both act on D, the pairing is only assumed
at a point. Locality is imposed on spacelike compact supports. -/
structure Fields (m : Motion s) (t : Tests S) (Λ : Type*) where
  grade : Grading s
  parity : Λ → Bool
  dual : Λ → Λ
  involutive : Function.Involutive dual
  parity_dual : ∀ a, parity (dual a) = parity a
  point : Λ → Point s
  conjugate : ∀ a u v, (point (dual a)).form u v = conj ((point a).form v u)
  smear : Λ → t.compact →ₗ[ℝ] Module.End ℂ D
  integrable : ∀ a (f : t.compact) (u v : D),
    Integrable (fun x => (t.val f x : ℂ) * (point a).form (m.move x u) (m.move x v))
  weak : ∀ a f (u v : D), ⟪u,smear a f v⟫_ℂ =
    ∫ x, (t.val f x : ℂ) * (point a).form (m.move x u) (m.move x v)
  homogeneous : ∀ a f, grade.core * smear a f = sign (parity a) • (smear a f * grade.core)
  local_comm : ∀ a b (f g : t.compact), Apart (tsupport (t.val f)) (tsupport (t.val g)) →
    smear a f * smear b g = sign (parity a && parity b) • (smear b g * smear a f)

namespace Fields
variable (F : Fields m t Λ)

theorem paired (a : Λ) (f : t.compact) :
    CoreAdjoint (F.smear a f) (F.smear (F.dual a) f) := by
  intro x y
  rw [← inner_conj_symm,F.weak,F.weak,← integral_conj]
  apply integral_congr_ae
  filter_upwards with z
  rw [map_mul,Complex.conj_ofReal,F.conjugate]

def generator (a : Λ) : t.compact →ₗ[ℝ] Ops D where
  toFun f := ⟨F.smear a f,F.smear (F.dual a) f,F.paired a f⟩
  map_add' f g := Subtype.ext (map_add (F.smear a) f g)
  map_smul' c f := Subtype.ext (map_smul (F.smear a) c f)

/-- Arbitrary extension to match the ordinary stress test interface.
All physical identities below quantify over the compact submodule. -/
def read (a : Λ) : S →ₗ[ℝ] Ops D := (F.generator a).exists_extend.choose

theorem read_eq (a : Λ) {f : S} (hf : f ∈ t.compact) :
    F.read a f = F.generator a ⟨f,hf⟩ :=
  DFunLike.congr_fun (F.generator a).exists_extend.choose_spec ⟨f,hf⟩

theorem generator_star (a : Λ) (f : t.compact) :
    (F.generator a f).dagger = F.generator (F.dual a) f := by
  apply Subtype.ext
  exact (F.generator a f).pair.unique (F.paired a f)

theorem dual_read (a : Λ) {f : S} (hf : f ∈ t.compact) :
    (F.read a f).dagger = F.read (F.dual a) f := by
  rw [F.read_eq a hf,F.read_eq _ hf,F.generator_star]

theorem close_pair (a : Λ) (f : t.compact) :
    (F.generator a f).unbounded.closure.IsClosed ∧
    (F.generator a f).unbounded.closure.HasCore D ∧
    (F.generator a f).unbounded.closure ≤
      (F.generator (F.dual a) f).unbounded.adjoint := by
  rw [← F.generator_star]
  exact (F.generator a f).closed s.dense

/-- Every generator, including an adjoint, is smeared against an actual
compact test. The empty product acts as the identity. -/
def word (w : List (Λ × t.compact)) : Ops D :=
  (w.map (fun a => F.generator a.1 a.2)).prod

theorem word_cons (a : Λ × t.compact) (w : List (Λ × t.compact)) :
    F.word (a::w) = F.generator a.1 a.2 * F.word w := by simp [word]

theorem word_star (w : List (Λ × t.compact)) :
    (F.word w).dagger = F.word (w.reverse.map (fun a => (F.dual a.1,a.2))) := by
  induction w with
  | nil =>
    apply Subtype.ext
    exact (F.word []).pair.unique (fun _ _ => rfl)
  | cons a w ih =>
    rw [word_cons,Ops.reverse,ih,F.generator_star]
    simp [word,List.prod_append]

def state (w : List (Λ × t.compact)) : H := ((F.word w).act s.Ω : H)

/-- Density in each energy norm, phrased directly on the algebraic span. -/
def EnergyCyclic : Prop :=
  ∀ (n : ℕ) (v : D) (ε : ℝ), 0 < ε →
    ∃ w : D, (w : H) ∈ Submodule.span ℂ (range F.state) ∧
      ‖(((1 : EndD) + s.energy)^n) (v-w)‖ < ε

theorem cyclic (h : F.EnergyCyclic) :
    Dense (Submodule.span ℂ (range F.state) : Set H) := by
  intro x
  refine closure_minimal ?_ isClosed_closure (s.dense x)
  intro v hv
  refine Metric.mem_closure_iff.mpr fun ε hε => ?_
  obtain ⟨u,hu,hεu⟩ := h 0 ⟨v,hv⟩ ε hε
  rw [pow_zero,Module.End.one_apply] at hεu
  exact ⟨u,hu,by rw [dist_eq_norm]; exact hεu⟩

theorem right_state {e : ℝ} (he : 0 ≤ e) (w : List (Λ × t.compact)) :
    s.right he (F.word w) s.Ω = F.state w := by
  change ((F.word w).act (s.cut.core he s.Ω) : H) = _
  rw [show s.cut.core he s.Ω = s.Ω from Subtype.ext (s.fix he)]
  rfl

theorem cyclic_right (h : F.EnergyCyclic) {e : ℝ} (he : 0 ≤ e) :
    Dense (Submodule.span ℂ (range (fun w => s.right he (F.word w) s.Ω)) : Set H) := by
  rw [funext (F.right_state he)]
  exact F.cyclic h

end Fields


/-! ## The equal-cutoff integral and its rectangular consequences -/

namespace Ops

omit [CompleteSpace H] in
theorem self_iff (A : Ops D) : A.dagger = A ↔ CoreAdjoint A.act A.act := by
  constructor
  · intro h
    simpa only [h] using A.pair
  · intro h
    exact Subtype.ext (A.pair.unique h)

def starRead : Ops D →ₗ[ℝ] Ops D where
  toFun u := u.dagger
  map_add' A B := by
    apply Subtype.ext
    apply (A+B).pair.unique
    intro x y
    change ⟪A.act x + B.act x,y⟫_ℂ = ⟪x,A.dagger.act y + B.dagger.act y⟫_ℂ
    rw [inner_add_left,inner_add_right,A.pair,B.pair]
  map_smul' c A := by
    apply Subtype.ext
    apply (c • A).pair.unique
    intro x y
    change ⟪c • A.act x,y⟫_ℂ = ⟪x,c • A.dagger.act y⟫_ℂ
    rw [← Complex.coe_smul c,← Complex.coe_smul c,inner_smul_left,inner_smul_right,
      Complex.conj_ofReal,A.pair]

end Ops

private theorem test_int {f : S} (hf : f ∈ t.compact) {W : X → H →L[ℂ] H}
    (hw : Continuous W) : Integrable (fun x => t.val f x • W x) := by
  exact ((t.smooth f).continuous.smul hw).integrable_of_hasCompactSupport
    (show HasCompactSupport (t.val f) from hf).smul_right

/-- One real field. Its point value is specified in each common energy
band. This predicate is proved below for the primitive generators and is
preserved by the real linear operations and distributional derivatives. -/
structure Represents (m : Motion s) (t : Tests S) (A : S → Ops D) (W : ℝ → H →L[ℂ] H) : Prop where
  symmetric : ∀ f ∈ t.compact, (Ops.starRead (D := D)) (A f) = A f
  test : ∀ b, ∀ hb : 0 < b, ∀ f ∈ t.compact,
    s.compress hb.le (A f) = ∫ x, t.val f x • (m.tr b).orbit (W b) x

theorem Fields.test (F : Fields m t Λ) (a : Λ) (b : ℝ) (hb : 0 < b)
    (f : S) (hf : f ∈ t.compact) :
    s.compress hb.le (F.read a f) =
      ∫ x, t.val f x • (m.tr b).orbit ((F.point a).block b) x := by
  have hi := test_int hf ((m.tr b).differentiable ((F.point a).block b)).continuous
  ext v
  apply ext_inner_left ℂ
  intro u
  rw [F.read_eq a hf]
  change ⟪u,s.P b (F.smear a ⟨f,hf⟩ (s.cut.core hb.le v) : H)⟫_ℂ = _
  rw [← s.cut.hermitian b hb.le]
  change ⟪s.cut.core hb.le u,F.smear a ⟨f,hf⟩ (s.cut.core hb.le v)⟫_ℂ = _
  rw [F.weak,ContinuousLinearMap.integral_apply hi,← integral_inner (hi.apply_continuousLinearMap v)]
  apply integral_congr_ae
  filter_upwards with x
  rw [ContinuousLinearMap.smul_apply,← Complex.coe_smul,inner_smul_right,
    Translations.orbit, ContinuousLinearMap.mul_apply, ContinuousLinearMap.mul_apply,
    ← ContinuousLinearMap.adjoint_inner_left,(F.point a).matrix hb]
  have e₁ : s.cut.core hb.le (adj ((m.tr b).L x) u) = m.move x (s.cut.core hb.le u) :=
    Subtype.ext (m.left b hb x u)
  have e₂ : s.cut.core hb.le ((m.tr b).R x v) = m.move x (s.cut.core hb.le v) :=
    Subtype.ext (m.right b hb x v)
  rw [e₁,e₂]
theorem Fields.represents (F : Fields m t Λ) {a : Λ} (ha : F.dual a = a) :
    Represents m t (F.read a) (F.point a).block := by
  exact ⟨fun f hf => (F.dual_read a hf).trans (by rw [ha]),F.test a⟩

namespace Represents
variable {A B : S → Ops D} {W Z : ℝ → H →L[ℂ] H}
  (r : Represents m t A W) (u : Represents m t B Z)
include r

theorem post {d b : ℝ} (hd : 0 < d) (hdb : d ≤ b) (Q : Op)
    (hq : Q * s.P b = Q) {f : S} (hf : f ∈ t.compact) :
    (∫ x, t.val f x • m.sliceOrbit Q (s.P d) (W b) b x) = Q * s.right hd.le (A f) := by
  have hb := hd.trans_le hdb
  let L : (H →L[ℂ] H) →L[ℂ] (H →L[ℂ] H) :=
    ((ContinuousLinearMap.mul ℂ _).flip (s.P d)).comp (ContinuousLinearMap.mul ℂ _ Q)
  have h : L (s.compress hb.le (A f)) = Q * s.right hd.le (A f) := by
    change Q * (s.P b * s.right hb.le (A f)) * s.P d = _
    rw [← mul_assoc,hq,mul_assoc]
    congr 1
    ext v
    change ((A f).act (s.cut.core hb.le (s.P d v)) : H) = ((A f).act (s.cut.core hd.le v) : H)
    rw [show s.cut.core hb.le (s.P d v) = s.cut.core hd.le v from Subtype.ext (s.nest hd.le hdb v)]
  rw [← h,r.test _ hb f hf,← L.integral_comp_comm
    (test_int hf ((m.tr b).differentiable _).continuous)]
  apply integral_congr_ae
  filter_upwards with x
  rw [← Complex.coe_smul,← Complex.coe_smul,map_smul]
  change _ = _ • (Q * ((m.tr b).orbit (W b) x) * s.P d)
  simp only [Motion.sliceOrbit,Translations.orbit,mul_assoc]

theorem physical {d b : ℝ} (hd : 0 < d) (hdb : d ≤ b) (Q : Op)
    (hq : Q * s.P b = Q) {f : S} (hf : f ∈ t.compact) :
    let B := ∫ x, (t.val f x : ℂ) • m.sliceOrbit Q (s.P d) (W b) b x
    B = Q * s.right hd.le (A f) ∧ B = Q * s.rightStar hd.le (A f) := by
  have h : (A f).dagger = A f := r.symmetric f hf
  simp only [Complex.coe_smul,Sector.rightStar,h,and_self]
  exact r.post hd hdb Q hq hf

include u in
theorem add : Represents m t (fun f => A f + B f) (fun b => W b + Z b) := by
  refine ⟨fun f hf => by rw [map_add,r.symmetric _ hf,u.symmetric _ hf],?_⟩
  intro b hb f hf
  rw [map_add,r.test b hb f hf,u.test b hb f hf,← integral_add
    (test_int hf ((m.tr b).differentiable (W b)).continuous)
    (test_int hf ((m.tr b).differentiable (Z b)).continuous)]
  simp only [Translations.orbit, mul_add,add_mul,smul_add]

theorem smul (z : ℝ) : Represents m t (fun f => z • A f) (fun b => z • W b) := by
  refine ⟨fun f hf => by rw [map_smul,r.symmetric _ hf],?_⟩
  intro b hb f hf
  rw [map_smul,r.test b hb f hf,← integral_smul]
  apply integral_congr_ae
  filter_upwards with x
  simp only [Translations.orbit,mul_smul_comm,smul_mul_assoc]
  exact smul_comm _ _ _

theorem neg : Represents m t (fun f => -A f) (fun b => -W b) := by
  have h (v : Ops D) : (-1:ℝ) • v = -v := neg_one_smul ℝ v
  simpa only [h,neg_one_smul] using r.smul (-1)

include u in
theorem sub : Represents m t (fun f => A f - B f) (fun b => W b - Z b) := by
  have h (v w : Ops D) : v - w = v + -w := sub_eq_add_neg v w
  simpa only [h,sub_eq_add_neg] using r.add u.neg

omit r in
theorem sum {ι : Type*} [Fintype ι] {A : ι → S → Ops D} {W : ι → ℝ → H →L[ℂ] H}
    (h : ∀ i, Represents m t (A i) (W i)) :
    Represents m t (fun f => ∑ i, A i f) (fun b => ∑ i, W i b) := by
  classical
  suffices ∀ l : Finset ι, Represents m t (fun f => ∑ i ∈ l, A i f)
      (fun b => ∑ i ∈ l, W i b) from this Finset.univ
  intro l
  induction l using Finset.induction with
  | empty => exact ⟨by simp,by simp [Translations.orbit]⟩
  | @insert i l hi ih =>
    simp only [Finset.sum_insert hi]
    exact (h i).add ih

end Represents


/-! ## First derivatives from translations, with no field norm input -/

/-- The four translation generators on D. The bounded generators are
defined by the same cuts. The norm estimate is the spectral cone input. -/
structure Generators (m : Motion s) where
  π : I → Ops D
  time : π 0 = s.Hamiltonian
  hermitian : ∀ i, (π i).dagger = π i
  reduce : ∀ d, ∀ hd : 0 < d, ∀ i (v : D),
    s.P d ((π i).act v) = ((π i).act (s.cut.core hd.le v) : H)
  cone : ∀ d, ∀ hd : 0 < d, ∀ i, ‖s.right hd.le (π i)‖ ≤ d
  left : ∀ d, ∀ hd : 0 < d, ∀ i, HasLineDerivAt ℝ (m.tr d).L
    (Complex.I • s.right hd.le (π i)) 0 (basis i)
  right : ∀ d, ∀ hd : 0 < d, ∀ i, HasLineDerivAt ℝ (m.tr d).R
    (-Complex.I • s.right hd.le (π i)) 0 (basis i)

namespace Generators
variable (g : Generators m)

def omega (i : I) (b : ℝ) : Op :=
  if h : 0 < b then s.right h.le (g.π i) else 0

def partialBlock (i : I) (W : ℝ → H →L[ℂ] H) (b : ℝ) :=
  timeAction 1 (g.omega i b) (g.omega i b) (W b)

theorem partial_apply (i : I) (W : ℝ → H →L[ℂ] H) (b : ℝ) :
    g.partialBlock i W b = Complex.I • (g.omega i b * W b - W b * g.omega i b) := by
  unfold partialBlock timeAction
  rw [Complex.ofReal_one,mul_one]
  rfl

theorem direction (i : I) (W : ℝ → H →L[ℂ] H) {b : ℝ} (hb : 0 < b)
    (x : X) : HasLineDerivAt ℝ ((m.tr b).orbit (W b))
      ((m.tr b).orbit (g.partialBlock i W b) x) x (basis i) := by
  apply (m.tr b).direction
  have l := g.left b hb i
  have r := g.right b hb i
  rw [g.partial_apply,omega,dif_pos hb]
  unfold HasLineDerivAt at l r ⊢
  simpa only [Translations.orbit,zero_smul,add_zero,zero_add,(m.tr b).l0,(m.tr b).r0,
    mul_one,one_mul,smul_mul_assoc,mul_smul_comm,neg_smul,mul_neg,sub_eq_add_neg,
    smul_add,smul_neg,add_comm] using (l.mul_const (W b)).mul r

theorem bracket {d : ℝ} (hd : 0 < d) (i : I) (A : Ops D) :
    s.compress hd.le (g.π i * A - A * g.π i) =
      g.omega i d * s.compress hd.le A - s.compress hd.le A * g.omega i d := by
  rw [map_sub (s.compress hd.le) (g.π i * A) (A * g.π i),omega,dif_pos hd]
  have h (x : D) : s.cut.core hd.le (s.P d x) = s.cut.core hd.le x :=
    Subtype.ext (s.cut.idem d hd.le x)
  have u (x : H) : s.cut.core hd.le (s.right hd.le (g.π i) x) =
      (g.π i).act (s.cut.core hd.le x) := by
    apply Subtype.ext
    change s.P d ((g.π i).act (s.cut.core hd.le x)) = _
    rw [g.reduce d hd,show s.cut.core hd.le (s.cut.core hd.le x) = s.cut.core hd.le x
      from Subtype.ext (s.cut.core_fixed hd.le x)]
  ext x
  rw [ContinuousLinearMap.sub_apply,ContinuousLinearMap.sub_apply]
  congr 1
  · change s.P d ((g.π i).act (A.act (s.cut.core hd.le x))) =
      ((g.π i).act (s.cut.core hd.le (s.P d (A.act (s.cut.core hd.le x)))) : H)
    rw [g.reduce d hd,h]
  · change s.P d (A.act ((g.π i).act (s.cut.core hd.le x))) =
      s.P d (A.act (s.cut.core hd.le (s.right hd.le (g.π i) x)))
    rw [u]

end Generators

private theorem integration (g : Generators m) (i : I) (W : ℝ → H →L[ℂ] H)
    {b : ℝ} (hb : 0 < b) {f : S} (hf : f ∈ t.compact) :
    (∫ x, t.val f x • (m.tr b).orbit (g.partialBlock i W b) x) =
      -∫ x, t.val (t.D i f) x • (m.tr b).orbit (W b) x := by
  have hd (x : X) : HasLineDerivAt ℝ (t.val f) (t.val (t.D i f) x) x (basis i) := by
    rw [t.deriv]
    exact ((t.smooth f).differentiable (by simp) x).hasFDerivAt.hasLineDerivAt _
  have h := integral_bilinear_hasLineDerivAt_right_eq_neg_left_of_integrable
    (B := ContinuousLinearMap.lsmul ℝ ℝ)
    (test_int (t.deriv_mem i hf) ((m.tr b).differentiable (W b)).continuous)
    (test_int hf ((m.tr b).differentiable (g.partialBlock i W b)).continuous)
    (test_int hf ((m.tr b).differentiable (W b)).continuous)
    hd (g.direction i W hb)
  exact h

theorem Represents.preDeriv {A : S → Ops D} {W : ℝ → H →L[ℂ] H}
    (r : Represents m t A W) (g : Generators m) (i : I) :
    Represents m t (fun f => A (t.D i f)) (fun b => -g.partialBlock i W b) := by
  refine ⟨fun f hf => r.symmetric _ (t.deriv_mem i hf),?_⟩
  intro b hb f hf
  have h := integration g i W hb hf
  rw [r.test b hb _ (t.deriv_mem i hf)]
  simpa only [Translations.orbit, mul_neg, neg_mul, smul_neg,integral_neg,neg_neg]
    using (congrArg Neg.neg h).symm


/-- The upstream Mollifier type permits a merely continuous kernel and
zero radii. To make a genuine smooth local insertion choose positive
radii and a smooth kernel. Neither depends on the external energies. -/
structure Packet where
  p : Mollifier
  smooth : ContDiff ℝ ∞ p.f
  pos : ∀ n, 0 < p.radius n

namespace Packet
variable (a : Packet) (t : Tests S)

def kernel (n : ℕ) (x : X) : ℝ :=
  ((a.p.radius n)^4)⁻¹ • a.p.f ((a.p.radius n)⁻¹ • x)

theorem compact (n : ℕ) : HasCompactSupport (a.kernel n) := by
  have h := a.p.supp.comp_homeomorph (Homeomorph.smulOfNeZero
    (a.p.radius n)⁻¹ (inv_ne_zero (a.pos n).ne') : X ≃ₜ X)
  exact h.comp_left (g := fun r : ℝ => ((a.p.radius n)^4)⁻¹ • r) (smul_zero _)

def probe (n : ℕ) : S :=
  (t.full (a.kernel n) ((a.smooth.comp (contDiff_const.smul contDiff_id)).const_smul _)
    (a.compact n)).choose

theorem evaluates (n : ℕ) : t.val (a.probe t n) = a.kernel n :=
  (t.full (a.kernel n) ((a.smooth.comp (contDiff_const.smul contDiff_id)).const_smul _)
    (a.compact n)).choose_spec

theorem valid (n : ℕ) : a.probe t n ∈ t.compact := by
  change HasCompactSupport (t.val _)
  rw [a.evaluates]
  exact a.compact n

theorem integrate (W : X → H →L[ℂ] H) (n : ℕ) :
    a.p.test W n = ∫ x, t.val (a.probe t n) x • W x := by
  have dim : Module.finrank ℝ X = 4 := by simp [X,Spacetime,Module.finrank_pi_fintype]
  have h := Measure.integral_comp_inv_smul_of_nonneg volume
    (fun y : X => a.p.f y • W (a.p.radius n • y)) (a.pos n).le
  rw [dim] at h
  simp only [smul_inv_smul₀ (a.pos n).ne'] at h
  rw [a.evaluates]
  unfold kernel
  simp only [smul_assoc,integral_smul,h,inv_smul_smul₀ (pow_ne_zero 4 (a.pos n).ne')]
  rfl

end Packet

namespace Represents
variable {A : S → Ops D} {W : ℝ → H →L[ℂ] H}
  (r : Represents m t A W) (a : Packet)
include r

theorem inserts {d b : ℝ} (hd : 0 < d) (hdb : d ≤ b) (Q : Op)
    (hq : Q * s.P b = Q) (n : ℕ) :
    let B := a.p.test (m.sliceOrbit Q (s.P d) (W b) b) n
    B = Q * s.right hd.le (A (a.probe t n)) ∧
    B = Q * s.rightStar hd.le (A (a.probe t n)) := by
  have h : (A (a.probe t n)).dagger = A (a.probe t n) := r.symmetric _ (a.valid t n)
  simp only [a.integrate t,Sector.rightStar,h,and_self]
  exact r.post hd hdb Q hq (a.valid t n)

theorem point_limit {d : ℝ} (hd : 0 < d) :
    Tendsto (fun n => s.compress hd.le (A (a.probe t n))) atTop (𝓝 (W d)) := by
  have h := a.p.point ((m.tr d).differentiable (W d)).continuous ((m.tr d).bound (W d))
  rw [(m.tr d).origin] at h
  exact h.congr fun n => (a.integrate t _ n).trans (r.test d hd _ (a.valid t n)).symm

include a in
theorem restrict {d b : ℝ} (hd : 0 < d) (hdb : d ≤ b) :
    W d = (s.P d).comp ((W b).comp (s.P d)) := by
  have hb := hd.trans_le hdb
  have h := (tendsto_const_nhds (x := s.P d)).mul
    ((r.point_limit a hb).mul (tendsto_const_nhds (x := s.P d)))
  refine tendsto_nhds_unique (r.point_limit a hd) (h.congr fun n => ?_)
  have hq : s.P d * s.P b = s.P d := by
    ext v
    apply ext_inner_left ℂ
    intro u
    rw [ContinuousLinearMap.mul_apply,← s.cut.hermitian d hd.le,← s.cut.hermitian b hb.le,
      s.nest hd.le hdb,s.cut.hermitian d hd.le]
  let L := A (a.probe t n)
  change s.P d * (s.P b * s.right hb.le L * s.P d) = s.P d * s.right hd.le L
  rw [← mul_assoc,← mul_assoc,hq,mul_assoc]
  congr 1
  ext v
  change (L.act (s.cut.core hb.le (s.P d v)) : H) = (L.act (s.cut.core hd.le v) : H)
  rw [show s.cut.core hb.le (s.P d v) = s.cut.core hd.le v from Subtype.ext (s.nest hd.le hdb v)]

end Represents


namespace Generators

variable (g : Generators m)

/-- Both factors of a scaled orbit have the prescribed time generator.
The product law moves the entire derivative to the origin. -/
theorem scaled {b : ℝ} (hb : 0 < b) (i : I) (R : ℝ) (y : X) :
    HasLineDerivAt ℝ (fun z : X => (m.tr b).L (R • z))
      ((Complex.I * (R:ℂ)) • (g.omega i b * (m.tr b).L (R • y))) y (basis i) ∧
    HasLineDerivAt ℝ (fun z : X => (m.tr b).R (R • z))
      (-(Complex.I * (R:ℂ)) • ((m.tr b).R (R • y) * g.omega i b)) y (basis i) := by
  have l := g.left b hb i
  have r := g.right b hb i
  unfold HasLineDerivAt at l r ⊢
  simp only [zero_add] at l r
  have hr : HasDerivAt (fun t : ℝ => R * t) R 0 := by
    simpa using (hasDerivAt_id' (0:ℝ)).const_mul R
  have l' := (show HasDerivAt (fun t : ℝ => (m.tr b).L (t • basis i))
      (Complex.I • s.right hb.le (g.π i)) (R * 0) by simpa using l).scomp (0:ℝ) hr
  have r' := (show HasDerivAt (fun t : ℝ => (m.tr b).R (t • basis i))
      (-Complex.I • s.right hb.le (g.π i)) (R * 0) by simpa using r).scomp (0:ℝ) hr
  have eq (t : ℝ) : R • (y + t • basis i) = (R*t) • basis i + R • y := by
    rw [smul_add,smul_smul,add_comm]
  simp only [eq,(m.tr b).mulL,(m.tr b).mulR,omega,dif_pos hb]
  constructor
  · simpa only [Function.comp_def,smul_mul_assoc,← Complex.coe_smul R,smul_smul,
      mul_comm (R:ℂ)] using l'.mul_const ((m.tr b).L (R • y))
  · simpa only [Function.comp_def,mul_smul_comm,← Complex.coe_smul R,smul_smul,
      mul_neg,neg_mul,mul_comm (R:ℂ)] using r'.const_mul ((m.tr b).R (R • y))

include g in
theorem timeLaw (b : ℝ) (hb : 0 < b) (R : ℝ) (_ : 0 < R) (y : X) :
    HasLineDerivAt ℝ (fun z : X => (m.tr b).L (R • z))
      ((Complex.I * (R:ℂ)) • (s.HP b * (m.tr b).L (R • y))) y (basis 0) ∧
    HasLineDerivAt ℝ (fun z : X => (m.tr b).R (R • z))
      (-(Complex.I * (R:ℂ)) • ((m.tr b).R (R • y) * s.HP b)) y (basis 0) := by
  simpa only [omega,dif_pos hb,g.time,Sector.HP,dif_pos hb.le] using g.scaled hb 0 R y

theorem orbit_diff (i : I) (W : ℝ → H →L[ℂ] H) {b : ℝ} (hb : 0 < b) (x : X) :
    (m.tr b).orbit (g.partialBlock i W b) x =
      timeAction 1 (g.omega i b) (g.omega i b) ((m.tr b).orbit (W b) x) := by
  apply (g.direction i W hb x).unique
  obtain ⟨l,r⟩ := g.scaled hb i 1 x
  simp only [one_smul,Complex.ofReal_one,mul_one] at l r
  unfold HasLineDerivAt at l r ⊢
  change HasDerivAt (fun z : ℝ => (m.tr b).L (x + z • basis i) * W b *
      (m.tr b).R (x + z • basis i))
    ((Complex.I * (↑(1:ℝ) : ℂ)) • (g.omega i b * (m.tr b).orbit (W b) x -
      (m.tr b).orbit (W b) x * g.omega i b)) _
  simpa only [Translations.orbit,zero_smul,add_zero,Complex.ofReal_one,mul_one,
    smul_mul_assoc,mul_smul_comm,neg_smul,mul_neg,sub_eq_add_neg,smul_add,smul_neg,
    mul_assoc,add_comm] using (l.mul_const (W b)).mul r

end Generators

theorem Represents.infinitesimal {A : S → Ops D} {W : ℝ → H →L[ℂ] H}
    (r : Represents m t A W) (g : Generators m) (a : Packet)
    {d : ℝ} (hd : 0 < d) (i : I) (n : ℕ) :
    a.p.test ((m.tr d).orbit (g.partialBlock i W d)) n =
      Complex.I • s.compress hd.le (g.π i * A (a.probe t n) - A (a.probe t n) * g.π i) := by
  rw [g.bracket hd, r.test _ hd _ (a.valid t n),a.integrate t]
  let L := timeAction 1 (g.omega i d) (g.omega i d)
  have eq (B : Op) : L B = Complex.I • (g.omega i d * B - B * g.omega i d) := by
    unfold L timeAction
    rw [Complex.ofReal_one,mul_one]
    rfl
  rw [← eq,← L.integral_comp_comm (test_int (a.valid t n) ((m.tr d).differentiable _).continuous)]
  apply integral_congr_ae
  filter_upwards with x
  rw [← Complex.coe_smul,← Complex.coe_smul,map_smul,g.orbit_diff i W hd]

/-- The polynomial order and coefficient may depend on the field.
No bound is uniform in a test or the number of factors. -/
def Growth (W : ℝ → H →L[ℂ] H) : Prop :=
  ∃ (n : ℕ) (C : ℝ), 0 ≤ C ∧ ∀ x : ℝ, 0 < x → ‖W x‖ ≤ C * (1+x)^n

namespace Growth
variable {W V : ℝ → H →L[ℂ] H}

omit [CompleteSpace H] in
theorem add (h : Growth W) (k : Growth V) : Growth (fun x => W x + V x) := by
  obtain ⟨n,C,hc,h⟩ := h
  obtain ⟨l,K,hk,k⟩ := k
  refine ⟨max n l,C+K,by positivity,fun x hx => ?_⟩
  rw [add_mul]
  have hu : 1 ≤ 1+x := by linarith
  exact (norm_add_le _ _).trans (add_le_add ((h x hx).trans (mul_le_mul_of_nonneg_left
    (pow_le_pow_right₀ hu (le_max_left _ _)) hc)) ((k x hx).trans
      (mul_le_mul_of_nonneg_left (pow_le_pow_right₀ hu (le_max_right _ _)) hk)))

omit [CompleteSpace H] in
theorem smul (h : Growth W) (z : ℝ) : Growth (fun b => z • W b) := by
  obtain ⟨n,C,hc,h⟩ := h
  refine ⟨n,‖z‖*C,by positivity,fun b hb => ?_⟩
  change ‖z • W b‖ ≤ _
  rw [norm_smul z (W b),mul_assoc]
  exact mul_le_mul_of_nonneg_left (h b hb) (norm_nonneg _)

omit [CompleteSpace H] in
theorem neg (h : Growth W) : Growth (fun b => -W b) := by
  simpa using h.smul (-1)

omit [CompleteSpace H] in
theorem sub (h : Growth W) (k : Growth V) : Growth (fun b => W b - V b) := by
  simpa only [sub_eq_add_neg] using h.add k.neg

omit [CompleteSpace H] in
theorem sum {ι : Type*} [Fintype ι] {W : ι → ℝ → H →L[ℂ] H}
    (h : ∀ i, Growth (W i)) : Growth (fun b => ∑ i, W i b) := by
  classical
  suffices ∀ l : Finset ι, Growth (fun b => ∑ i ∈ l, W i b) from this Finset.univ
  intro l
  induction l using Finset.induction with
  | empty => exact ⟨0,0,le_rfl,by simp⟩
  | @insert i l hi ih =>
    simp only [Finset.sum_insert hi]
    exact (h i).add ih

theorem diff (h : Growth W) (g : Generators m) (i : I) : Growth (g.partialBlock i W) := by
  obtain ⟨n,C,hc,h⟩ := h
  refine ⟨n+1,2*C,by positivity,fun x hx => ?_⟩
  rw [g.partial_apply,norm_smul Complex.I (g.omega i x * W x - W x * g.omega i x),Complex.norm_I,one_mul,Generators.omega,dif_pos hx]
  have hu := (g.cone x hx i).trans (by linarith : x ≤ 1+x)
  refine (norm_sub_le _ _).trans ((add_le_add
    ((norm_mul_le _ _).trans (mul_le_mul hu (h x hx) (norm_nonneg _) (by positivity)))
    ((norm_mul_le _ _).trans (mul_le_mul (h x hx) hu (norm_nonneg _) (by positivity)))).trans_eq ?_)
  rw [pow_succ]
  ring

omit [CompleteSpace H] in
theorem uniform {ι : Type*} [Fintype ι] [Nonempty ι] {W : ι → ℝ → H →L[ℂ] H}
    (h : ∀ i, Growth (W i)) :
    ∃ (n : ℕ) (C : ℝ), 0 ≤ C ∧ ∀ i x, 0 < x → ‖W i x‖ ≤ C * (1+x)^n := by
  unfold Growth at h
  choose n C hc h using h
  refine ⟨Finset.univ.sup' Finset.univ_nonempty n, ∑ i, C i, Finset.sum_nonneg (fun i _ => hc i),
    fun i x hx => (h i x hx).trans ?_⟩
  exact mul_le_mul
    (Finset.single_le_sum (f := C) (fun j _ => hc j) (Finset.mem_univ i))
    (pow_le_pow_right₀ (by linarith : 1 ≤ 1+x) (Finset.le_sup' n (Finset.mem_univ i)))
    (by positivity) (Finset.sum_nonneg (fun j _ => hc j))

end Growth

/-! ## Specialization to the Hook test algebra -/

def hookTests : Tests Hook.S where
  val := { toFun := Hook.S.val, map_add' := fun _ _ => rfl, map_smul' := fun _ _ => rfl }
  smooth f := (show ↥Hook.smooth from f).property
  D := Hook.D
  deriv _ _ _ := rfl
  full f hf _ := ⟨Hook.mk f hf,rfl⟩

def Sector.external (s : Sector D) (d : ℝ) (hd : 0 < d) : Hook.External (Ops D) H where
  right := s.right hd.le
  rightStar := s.rightStar hd.le
  compress := s.compress hd.le
  product := s.product hd.le



/-- A label for each of the ordinary local fields. The tests are real
and the component labels for the stress and axial currents are fixed
points of the conjugation on labels. -/
structure Currents (F : Fields m hookTests Λ) where
  stress : I → I → Λ
  axial : I → Λ
  realT : ∀ j k, F.dual (stress j k) = stress j k
  realJ : ∀ j, F.dual (axial j) = axial j
  evenT : ∀ j k, F.parity (stress j k) = false
  evenJ : ∀ j, F.parity (axial j) = false

variable {F : Fields m hookTests Λ}

namespace Currents
variable (C : Currents F) (g : Generators m)

def T (j k : I) : Hook.Read (Ops D) := F.read (C.stress j k)
def J (j : I) : Hook.Read (Ops D) := F.read (C.axial j)

/-- One slot in the *unprojected* test. Projection is performed by the
actual Hook.field, including the trace subtraction. -/
def single (l : Hook.Index) (f : Hook.S) : Hook.Tensor :=
  fun i j k => if (i,j,k) = l then f else 0

private theorem splitTensor (f : Hook.Tensor) :
    f = ∑ l : Fin Hook.N, single (Hook.index l) (Hook.component f l) := by
  classical
  funext i j k
  simp only [Finset.sum_apply,single,Hook.component,Hook.index]
  let e := Fintype.equivFin Hook.Index
  rw [Finset.sum_eq_single (e (i,j,k))]
  · simp [e]
  · intro l _ hl
    exact if_neg (fun h => hl (e.symm_apply_eq.mp h.symm))
  · simp

private theorem add (f f' : Hook.Tensor) (c : ℝ) :
    Hook.field C.T C.J c (f+f') = Hook.field C.T C.J c f + Hook.field C.T C.J c f' := by
  have a (i j k : I) : Hook.alt (f+f') i j k = Hook.alt f i j k + Hook.alt f' i j k := by
    simp only [Hook.alt,Pi.add_apply,smul_sub,smul_add]
    abel
  have b (i : I) : Hook.tr (Hook.alt (f+f')) i =
      Hook.tr (Hook.alt f) i + Hook.tr (Hook.alt f') i := by
    simp only [Hook.tr,a,smul_add,Finset.sum_add_distrib]
  have p (i j k : I) : Hook.project (f+f') i j k =
      Hook.project f i j k + Hook.project f' i j k := by
    simp only [Hook.project,b,a,smul_add,smul_sub]
    abel
  simp only [Hook.field,p,map_add,Finset.sum_add_distrib,smul_add]
  abel

/-- Components to pass to the composition theorem. -/
def Z (c : ℝ) (l : Hook.Index) : Hook.Read (Ops D) where
  toFun f := Hook.field C.T C.J c (single l f)
  map_add' f h := by
    rw [show single l (f+h) = single l f + single l h by
      funext i j k; simp only [single,Pi.add_apply]; split <;> simp]
    exact C.add _ _ c
  map_smul' a f := by
    have u (i j k : I) : single l (a • f) i j k = a • single l f i j k := by
      unfold single; split <;> simp
    have v (i j k : I) : Hook.alt (single l (a • f)) i j k =
        a • Hook.alt (single l f) i j k := by
      rw [Hook.alt,u,u,← smul_sub,smul_comm]
      rfl
    have w (i : I) : Hook.tr (Hook.alt (single l (a • f))) i =
        a • Hook.tr (Hook.alt (single l f)) i := by
      simp only [Hook.tr,v,Finset.smul_sum,smul_comm a]
    have p (i j k : I) : Hook.project (single l (a • f)) i j k =
        a • Hook.project (single l f) i j k := by
      simp only [Hook.project,w,v,smul_add,smul_sub]
      module
    simp only [Hook.field,p,map_smul,← Finset.smul_sum, RingHom.id_apply]
    rw [smul_sub,smul_neg,smul_comm a c]

theorem project (c : ℝ) (f : Hook.Tensor) :
    Hook.field C.T C.J c f =
      ∑ l : Fin Hook.N, C.Z c (Hook.index l) (Hook.component f l) := by
  classical
  have h (L : Finset (Fin Hook.N)) :
      Hook.field C.T C.J c (∑ l ∈ L, single (Hook.index l) (Hook.component f l)) =
        ∑ l ∈ L, C.Z c (Hook.index l) (Hook.component f l) := by
    induction L using Finset.induction with
    | empty =>
      simp [Hook.field,Hook.project,Hook.tr,Hook.alt]
      apply Subtype.ext
      change -(0 : EndD) - 0 = 0
      simp
    | @insert l L hl ih =>
      rw [Finset.sum_insert hl,Finset.sum_insert hl,C.add,ih]
      rfl
  simpa only [← splitTensor f] using h Finset.univ

end Currents

/-- A component obtained from real linear combinations and distributional
derivatives. The witness is a *single* point family for all compact tests. -/
def RealComponent (m : Motion s) (A : Hook.S → Ops D) : Prop :=
  ∃ W, Represents m hookTests A W ∧ Growth W

namespace RealComponent
variable {A B : Hook.S → Ops D}

theorem of_label (F : Fields m hookTests Λ) {a : Λ} (ha : F.dual a = a) :
    RealComponent m (F.read a) :=
  ⟨_,F.represents ha,(F.point a).order,(F.point a).cost,(F.point a).nonneg,
    fun _ hx => (F.point a).bound hx⟩

theorem neg (h : RealComponent m A) : RealComponent m (fun f => -A f) := by
  obtain ⟨_,r,p⟩ := h
  exact ⟨_,r.neg,p.neg⟩

theorem smul (h : RealComponent m A) (c : ℝ) : RealComponent m (fun f => c • A f) := by
  obtain ⟨_,r,p⟩ := h
  exact ⟨_,r.smul c,p.smul c⟩

theorem sub (h : RealComponent m A) (k : RealComponent m B) :
    RealComponent m (fun f => A f - B f) := by
  obtain ⟨_,r,p⟩ := h
  obtain ⟨_,u,q⟩ := k
  exact ⟨_,r.sub u,p.sub q⟩

theorem sum {ι : Type*} [Fintype ι] {A : ι → Hook.S → Ops D}
    (h : ∀ i, RealComponent m (A i)) :
    RealComponent m (fun f => ∑ i, A i f) := by
  unfold RealComponent at h
  choose W r p using h
  exact ⟨_,Represents.sum r,Growth.sum p⟩

theorem preD (g : Generators m) (h : RealComponent m A) (i : I) :
    RealComponent m (fun f => A (Hook.D i f)) := by
  obtain ⟨_,r,p⟩ := h
  exact ⟨_,r.preDeriv g i,(p.diff g i).neg⟩

end RealComponent

namespace Currents

private theorem projected_single (l : Hook.Index) (i j k : I) :
    ∃ c : ℝ, ∀ f : Hook.S, Hook.project (single l f) i j k = c • f := by
  have u (x y z : I) : ∃ c : ℝ, ∀ f : Hook.S, single l f x y z = c • f := by
    by_cases h : (x,y,z) = l
    · exact ⟨1,by simp [single,h]⟩
    exact ⟨0,by simp [single,h]⟩
  choose a ha using u
  let b := fun x y z => (1/2:ℝ) * (a x y z - a y x z)
  have hb (x y z : I) (f : Hook.S) : Hook.alt (single l f) x y z = b x y z • f := by
    rw [Hook.alt,ha,ha,← sub_smul,smul_smul]
  let v := fun y => ∑ x, Hook.sg x * b x y x
  have hv (y : I) (f : Hook.S) : Hook.tr (Hook.alt (single l f)) y = v y • f := by
    simp only [Hook.tr,hb,v,smul_smul,Finset.sum_smul]
  refine ⟨b i j k - 1/3 * (b i j k + b j k i + b k i j) -
    1/3 * (Hook.g i k * v j - Hook.g j k * v i),?_⟩
  intro f
  simp only [Hook.project,hv,hb,sub_smul,add_smul,mul_smul]

variable (C : Currents F) (g : Generators m)

include g in
private theorem dual_component (i j : I) : RealComponent m (Hook.dual C.J i j) := by
  have h (r s : I) : RealComponent m (fun f => Hook.eps i j r s • C.J s (Hook.U r f)) := by
    have k : RealComponent m (C.J s) := RealComponent.of_label F (C.realJ s)
    have e (f : Hook.S) : C.J s (Hook.U r f) = Hook.sg r • C.J s (Hook.D r f) :=
      map_smul (C.J s) _ _
    simp_rw [e]
    exact ((k.preD g r).smul (Hook.sg r)).smul _
  have q := (RealComponent.sum (fun r => RealComponent.sum (h r))).neg
  simpa only [Hook.dual,LinearMap.neg_apply,LinearMap.sum_apply,LinearMap.comp_apply,
    LinearMap.smul_apply] using q

include g in
theorem component (c : ℝ) (l : Hook.Index) : RealComponent m (C.Z c l) := by
  choose a ha using projected_single l
  have r (j k i : I) : RealComponent m (fun f =>
      C.T j k (Hook.D i (Hook.project (single l f) i j k))) := by
    have u : RealComponent m (C.T j k) := RealComponent.of_label F (C.realT j k)
    simp only [ha,map_smul]
    exact (u.preD g i).smul _
  have u (i j k : I) : RealComponent m (fun f =>
      Hook.dual C.J i j (Hook.D k (Hook.project (single l f) i j k))) := by
    simp only [ha,map_smul]
    exact ((C.dual_component g i j).preD g k).smul _
  have p := (RealComponent.sum fun j => RealComponent.sum fun k => RealComponent.sum (r j k)).neg
  have q := (RealComponent.sum fun i => RealComponent.sum fun j => RealComponent.sum (u i j)).smul c
  have e : (⇑(C.Z c l)) = (fun f =>
      -(∑ j, ∑ k, ∑ i, C.T j k (Hook.D i (Hook.project (single l f) i j k))) -
        c • (∑ i, ∑ j, ∑ k, Hook.dual C.J i j (Hook.D k (Hook.project (single l f) i j k)))) := by
    funext f
    change Hook.field C.T C.J c (single l f) = _
    simp only [Hook.field,map_sum]
  rw [e]
  exact p.sub q

end Currents


/-! ## The canonical family and the rectangular integral identities -/

namespace Currents
variable (C : Currents F) (g : Generators m)

/-- The classical choice at nonpositive energies is immaterial. On every
positive cut the family is forced by the actual weak reads. -/
def block (c : ℝ) (l : Hook.Index) : ℝ → H →L[ℂ] H := (C.component g c l).choose

theorem represents (c : ℝ) (l : Hook.Index) :
    Represents m hookTests (C.Z c l) (C.block g c l) :=
  (C.component g c l).choose_spec.1

theorem unique (c : ℝ) (l : Hook.Index) (a : Packet) {W : ℝ → H →L[ℂ] H}
    (other : Represents m hookTests (C.Z c l) W) {b : ℝ} (hb : 0 < b) :
    W b = C.block g c l b :=
  tendsto_nhds_unique (other.point_limit a hb) ((C.represents g c l).point_limit a hb)

theorem polynomial (c : ℝ) :
    ∃ (n : ℕ) (M : ℝ), 0 ≤ M ∧ ∀ i b, 0 < b → ‖C.block g c i b‖ ≤ M * (1+b)^n :=
  Growth.uniform (W := C.block g c) fun i => (C.component g c i).choose_spec.2

def grad (c : ℝ) (l : I × Hook.Index) : ℝ → H →L[ℂ] H :=
  g.partialBlock l.1 (C.block g c l.2)

theorem derivative (c : ℝ) (b : ℝ) (hb : 0 < b) (i : I) (l : Hook.Index) :
    HasLineDerivAt ℝ ((m.tr b).orbit (C.block g c l b)) (C.grad g c (i,l) b) 0 (Hook.e i) := by
  have h := g.direction i (C.block g c l) hb 0
  rw [(m.tr b).origin] at h
  exact h

def obs (c : ℝ) (a : Packet) (i : Hook.Index) (n : ℕ) : Ops D :=
  C.Z c i (a.probe hookTests n)

private def column (s : Sector D) {d : ℝ} (hd : 0 < d) : Ops D →ₗ[ℝ] (H →L[ℂ] H) where
  toFun := s.right hd.le
  map_add' A B := by ext x; rfl
  map_smul' z A := by ext x; rfl

/-- The same integral for both legs, for every compact tensor and
every bounded postcomposition supported on the larger band. -/
theorem smears (c : ℝ) (d : ℝ) (hd : 0 < d) (b : ℝ) (hdb : d ≤ b)
    (Q : Op) (hq : Q * s.P b = Q) (f : Hook.Tensor) (hf : Hook.Compact f) :
    let E := fun i => m.sliceOrbit Q (s.P d) (C.block g c (Hook.index i) b) b
    Hook.physical f E = Q * (s.external d hd).right (Hook.field C.T C.J c f) ∧
    Hook.physical f E = Q * (s.external d hd).rightStar (Hook.field C.T C.J c f) := by
  have h (i : Fin Hook.N) := (C.represents g c (Hook.index i)).physical hd hdb Q hq
    (f := Hook.component f i) (hf _ _ _)
  dsimp only
  rw [C.project]
  constructor
  · change _ = Q * column s hd _
    rw [map_sum,Finset.mul_sum]
    exact Finset.sum_congr rfl fun i _ => (h i).1
  · change _ = Q * column s hd ((Ops.starRead (D := D)) _)
    rw [map_sum,map_sum,Finset.mul_sum]
    exact Finset.sum_congr rfl fun i _ => (h i).2

theorem inserts (c : ℝ) (a : Packet) (d : ℝ) (hd : 0 < d) (b : ℝ) (hdb : d ≤ b)
    (Q : Op) (hq : Q * s.P b = Q) (l : Hook.Index) (n : ℕ) :
    let E := m.sliceOrbit Q (s.P d) (C.block g c l b) b
    a.p.test E n = Q * (s.external d hd).right (C.obs c a l n) ∧
    a.p.test E n = Q * (s.external d hd).rightStar (C.obs c a l n) :=
  (C.represents g c l).inserts a hd hdb Q hq n

theorem translates (c : ℝ) (a : Packet) (d : ℝ) (hd : 0 < d) (i : I)
    (l : Hook.Index) (n : ℕ) :
    a.p.test ((m.tr d).orbit (C.grad g c (i,l) d)) n =
      Complex.I • (s.external d hd).compress
        (g.π i * C.obs c a l n - C.obs c a l n * g.π i) :=
  (C.represents g c l).infinitesimal g a hd i n

end Currents

/-! ## Supports, locality and ordinary stress measurements -/

namespace Fields
variable (F : Fields m t Λ)

/-- Generators in an arbitrary spacetime region, including both members
of each conjugate pair. -/
def generators (O : Set X) : Set (Ops D) :=
  {A | ∃ (a : Λ) (f : t.compact), tsupport (t.val f) ⊆ O ∧ F.generator a f = A}

/-- The algebra of finite products on the smooth domain. -/
def localAlgebra (O : Set X) : Subalgebra ℝ (Ops D) := Algebra.adjoin ℝ (F.generators O)

theorem read_mem {O : Set X} (a : Λ) {f : S} (hf : f ∈ t.compact)
    (h : tsupport (t.val f) ⊆ O) : F.read a f ∈ F.localAlgebra O := by
  rw [F.read_eq a hf]
  exact Algebra.subset_adjoin ⟨a,⟨f,hf⟩,h,rfl⟩

theorem commute {O : Set X} {A B : Ops D} (ha : A ∈ F.localAlgebra O)
    (h : ∀ a (f : t.compact), tsupport (t.val f) ⊆ O → Commute B (F.generator a f)) :
    Commute B A := by
  have hsub : F.localAlgebra O ≤ Subalgebra.centralizer ℝ ({B} : Set (Ops D)) := by
    apply Algebra.adjoin_le
    rintro _ ⟨a,f,hf,rfl⟩
    apply (Subalgebra.mem_centralizer_iff ℝ).mpr
    rintro _ rfl
    exact h a f hf
  exact (Subalgebra.mem_centralizer_iff ℝ).mp (hsub ha) B rfl

theorem even_commute {O : Set X} {A : Ops D} (ha : A ∈ F.localAlgebra O)
    {a : Λ} (he : F.parity a = false) {f : S} (hf : f ∈ t.compact)
    (h : Apart (tsupport (t.val f)) O) : Commute (F.read a f) A := by
  rw [F.read_eq a hf]
  apply F.commute ha
  intro b g hg
  apply Subtype.ext
  have p := F.local_comm a b ⟨f,hf⟩ g (fun x hx y hy => h x hx y (hg hy))
  rw [he] at p
  simpa only [Bool.false_and,sign,Bool.false_eq_true,if_false,one_smul] using p

end Fields

def box (ρ : ℝ) : Set X := {x | Hook.InBox ρ x}

private theorem in_box {f : X → ℝ} (h : HasCompactSupport f) :
    ∃ r, 0 < r ∧ tsupport f ⊆ box r := by
  have hc : Continuous (fun x : X => |x 0| + ‖Hook.spatial x‖) :=
    (continuous_apply _).abs.add Hook.spatial.continuous.norm
  obtain ⟨b,hb⟩ := (show IsCompact (tsupport f) from h).bddAbove_image hc.continuousOn
  refine ⟨max 1 b,lt_of_lt_of_le one_pos (le_max_left _ _),fun x hx => ?_⟩
  have u : |x 0| + ‖Hook.spatial x‖ ≤ max 1 b :=
    (hb (mem_image_of_mem _ hx)).trans (le_max_right _ _)
  exact ⟨(le_add_of_nonneg_right (norm_nonneg _)).trans u,
    (le_add_of_nonneg_left (abs_nonneg _)).trans u⟩

private theorem mono_box {ρ r : ℝ} (h : ρ ≤ r) : box ρ ⊆ box r :=
  fun _ hx => ⟨hx.1.trans h,hx.2.trans h⟩

theorem Fields.word_local (F : Fields m t Λ) (w : List (Λ × t.compact)) :
    ∃ ρ, 0 < ρ ∧ F.word w ∈ F.localAlgebra (box ρ) := by
  have mono {a b : ℝ} (h : a ≤ b) : F.localAlgebra (box a) ≤ F.localAlgebra (box b) := by
    apply Algebra.adjoin_mono
    rintro _ ⟨l,f,hf,rfl⟩
    exact ⟨l,f,hf.trans (mono_box h),rfl⟩
  induction w with
  | nil => exact ⟨1,one_pos,by simpa only [word,List.map_nil,List.prod_nil] using
      (F.localAlgebra (box 1)).one_mem⟩
  | cons a w ih =>
    obtain ⟨r,hr,h⟩ := ih
    obtain ⟨b,_,hb⟩ := in_box (f := t.val a.2) a.2.property
    refine ⟨max r b,hr.trans_le (le_max_left _ _),?_⟩
    rw [F.word_cons]
    exact (F.localAlgebra _).mul_mem
      (Algebra.subset_adjoin ⟨a.1,a.2,hb.trans (mono_box (le_max_right r b)),rfl⟩)
      (mono (le_max_left r b) h)


/-! ## Faithfulness and the derivative on the full domain -/

namespace Sector
variable (s : Sector D)

theorem scalar {d : ℝ} (hd : 0 ≤ d) (z : ℂ) (A : Ops D) :
    s.compress hd (z • A) = z • s.compress hd A := by
  ext v
  exact map_smul (s.P d) z (s.right hd A v)

/-- First hold the ket in a finite band and then use the adjoint on the
bra. No graph-boundedness of the uncut operator is used. -/
theorem detect {A : Ops D}
    (h : ∀ d, ∀ hd : 0 < d, s.compress hd.le A = 0) : A = 0 := by
  have high (d : ℝ) : ∀ᶠ n : ℕ in atTop, d < (n : ℝ) :=
    tendsto_natCast_atTop_atTop.eventually (eventually_gt_atTop d)
  have zero (d : ℝ) (hd : 0 ≤ d) (v : H) : (A.act (s.cut.core hd v) : H) = 0 := by
    refine tendsto_nhds_unique (s.exhaust _) (tendsto_const_nhds.congr' ?_)
    filter_upwards [high d] with n hn
    have hn' := hd.trans_lt hn
    have e := DFunLike.congr_fun (h _ hn') (s.P d v)
    change s.P n (A.act (s.cut.core hn'.le (s.P d v)) : H) = (0 : H) at e
    rw [show s.cut.core hn'.le (s.P d v) = s.cut.core hd v from
      Subtype.ext (s.nest hd hn.le v)] at e
    exact e.symm
  apply Subtype.ext
  apply LinearMap.ext
  intro v
  apply ext_inner_right ℂ
  intro u
  change ⟪A.act v,u⟫_ℂ = ⟪(0 : D),u⟫_ℂ
  rw [A.pair,inner_zero_left]
  have p := (s.exhaust v).inner (𝕜 := ℂ) (tendsto_const_nhds (x := (A.dagger.act u : H)))
  refine tendsto_nhds_unique p (tendsto_const_nhds.congr (fun n => ?_))
  rw [← inner_zero_left (𝕜 := ℂ) (u : H),← zero n (Nat.cast_nonneg n) v]
  exact A.pair _ _

theorem ext {A B : Ops D}
    (h : ∀ d, ∀ hd : 0 < d, s.compress hd.le A = s.compress hd.le B) : A = B := by
  apply sub_eq_zero.mp
  apply s.detect
  intro d hd
  rw [map_sub,h d hd,sub_self]

end Sector

/-- The distributional translation identity on the whole common domain.
The smearing field need not be real, even, or a current. -/
theorem Fields.translates (F : Fields m t Λ) (g : Generators m) (i : I) (a : Λ)
    {f : S} (hf : f ∈ t.compact) :
    Complex.I • (g.π i * F.read a f - F.read a f * g.π i) = -F.read a (t.D i f) := by
  apply s.ext
  intro d hd
  let W := (F.point a).block
  rw [s.scalar,g.bracket hd,F.test a d hd f hf,map_neg (s.compress hd.le) (F.read a (t.D i f)),
    F.test a d hd _ (t.deriv_mem i hf),
    ← integration g i W hd hf]
  let L := timeAction 1 (g.omega i d) (g.omega i d)
  have eq (B : Op) : L B = Complex.I • (g.omega i d * B - B * g.omega i d) := by
    unfold L timeAction
    rw [Complex.ofReal_one,mul_one]
    rfl
  rw [← eq,← L.integral_comp_comm (test_int hf ((m.tr d).differentiable _).continuous)]
  apply integral_congr_ae
  filter_upwards with x
  rw [← Complex.coe_smul,← Complex.coe_smul,map_smul,g.orbit_diff i W hd]

private theorem closed_box (r : ℝ) : IsClosed (box r) :=
  (isClosed_le (continuous_apply (0 : I)).abs continuous_const).inter
    (isClosed_le Hook.spatial.continuous.norm continuous_const)

theorem Packet.shrinking (a : Packet) {r : ℝ} (hr : 0 < r) :
    ∀ᶠ n in atTop, tsupport (a.probe hookTests n).val ⊆ box r := by
  obtain ⟨b,_,hb⟩ := in_box a.p.supp
  have h : Tendsto (fun n => a.p.radius n * b) atTop (𝓝 0) := by
    simpa only [zero_mul] using a.p.shrink.mul_const b
  filter_upwards [h.eventually (gt_mem_nhds hr)] with n hn
  change tsupport (hookTests.val (a.probe hookTests n)) ⊆ _
  rw [a.evaluates]
  apply closure_minimal _ (closed_box r)
  intro x hx
  let y := (a.p.radius n)⁻¹ • x
  have hy : y ∈ Function.support a.p.f := by
    intro h0
    apply hx
    change ((a.p.radius n)^4)⁻¹ • a.p.f y = 0
    rw [show a.p.f y = 0 from h0,smul_zero]
  have k := hb (subset_closure hy)
  have e : x = a.p.radius n • y := (smul_inv_smul₀ (a.pos n).ne' x).symm
  rw [e]
  change |(a.p.radius n) * y 0| ≤ r ∧ ‖Hook.spatial (a.p.radius n • y)‖ ≤ r
  rw [abs_mul,abs_of_pos (a.pos n),map_smul,norm_smul,Real.norm_of_nonneg (a.pos n).le]
  exact ⟨(mul_le_mul_of_nonneg_left k.1 (a.pos n).le).trans hn.le,
    (mul_le_mul_of_nonneg_left k.2 (a.pos n).le).trans hn.le⟩

/-- Exact support control, also for tests obtained by differentiation. -/
def Supported (O : Set X) (f : Hook.S) :=
  f ∈ hookTests.compact ∧ tsupport f.val ⊆ O

namespace Supported
variable {O : Set X} {f : Hook.S}

theorem smul (h : Supported O f) (z : ℝ) : Supported O (z • f) := by
  refine ⟨hookTests.compact.smul_mem _ h.1,?_⟩
  exact (tsupport_smul_subset_right (fun _ : X => z) f.val).trans h.2

theorem derivative (h : Supported O f) (i : I) : Supported O (Hook.D i f) := by
  refine ⟨hookTests.deriv_mem i h.1,?_⟩
  refine Subset.trans ?_ h.2
  apply closure_minimal _ isClosed_closure
  intro x hx
  by_contra hn
  apply hx
  change fderiv ℝ f.val x (Hook.e i) = 0
  rw [fderiv_of_not_mem_tsupport ℝ hn]
  rfl

end Supported

namespace Currents
variable (C : Currents F) (g : Generators m)

private theorem field_mem {Y : Type*} [AddCommGroup Y] [Module ℝ Y] (V : Submodule ℝ Y)
    (T : I → I → Hook.Read Y) (J : I → Hook.Read Y) (c : ℝ) (p : Hook.Tensor)
    (hT : ∀ j k i, T j k (Hook.D i (Hook.project p i j k)) ∈ V)
    (hJ : ∀ i j k r q, J q (Hook.U r (Hook.D k (Hook.project p i j k))) ∈ V) :
    Hook.field T J c p ∈ V := by
  simp only [Hook.field,map_sum,Hook.dual,LinearMap.neg_apply,LinearMap.sum_apply,
    LinearMap.comp_apply,LinearMap.smul_apply]
  exact V.sub_mem (V.neg_mem (V.sum_mem fun j _ => V.sum_mem fun k _ =>
    V.sum_mem fun i _ => hT j k i)) (V.smul_mem _ (V.sum_mem fun i _ =>
      V.sum_mem fun j _ => V.sum_mem fun k _ => V.neg_mem (V.sum_mem fun r _ =>
        V.sum_mem fun q _ => V.smul_mem _ (hJ i j k r q))))

/-- Differentiation in the Hook construction never enlarges the
support. This works for any open neighbourhood or closed box. -/
theorem component_local {O : Set X} {f : Hook.S} (hf : Supported O f) (c : ℝ)
    (l : Hook.Index) : C.Z c l f ∈ F.localAlgebra O := by
  have h (i j k : I) : Supported O (Hook.project (single l f) i j k) := by
    obtain ⟨b,hb⟩ := projected_single l i j k
    rw [hb]
    exact hf.smul b
  refine field_mem (Y := Ops D) (F.localAlgebra O).toSubmodule C.T C.J c (single l f) ?_ ?_
  · intro j k i
    have hh := (h i j k).derivative i
    exact F.read_mem (C.stress j k) hh.1 hh.2
  · intro i j k r q
    have hh := (((h i j k).derivative k).derivative r).smul (Hook.sg r)
    exact F.read_mem (C.axial q) hh.1 hh.2

theorem obs_local (c : ℝ) (a : Packet) (l : Hook.Index) {r : ℝ} (hr : 0 < r) :
    ∀ᶠ n in atTop, C.obs c a l n ∈ F.localAlgebra (box r) := by
  filter_upwards [a.shrinking hr] with n hn
  exact C.component_local ⟨a.valid hookTests n,hn⟩ c l

theorem local_read {ρ : ℝ} {A : Ops D} (ha : A ∈ F.localAlgebra (box ρ)) {a : Λ}
    (he : F.parity a = false) :
    Hook.Local (Y := Ops D) ρ ((Hook.bracket A).comp (F.read a)) := by
  intro f hf h
  change F.read a f * A - A * F.read a f = 0
  have e := (F.even_commute ha he (f := f) hf (fun x hx y hy => h x hx y hy)).eq
  rw [e]
  exact sub_self (A * F.read a f)

/-- The unprojected stress Ward input, on individual compact smears
only. At each length choose one normalized time profile for the whole
inner box. No Hook projection, word or mollifier occurs in the input. -/
structure StressProbe (C : Currents F) (r : ℝ) where
  h : ℝ → ℝ
  smooth : ContDiff ℝ ∞ h
  support : Function.support h ⊆ Set.Icc (-r) r
  mass : (∫ t, h t) = 1
  f : Hook.S
  value : ∀ x, Hook.ev x f = h (x 0)
  compact : HasCompactSupport (Hook.χ r * f).val
  acts : ∀ j a (k : hookTests.compact), tsupport (hookTests.val k) ⊆ box (r/4) →
    Complex.I • (C.T j 0 (Hook.χ r * f) * F.generator a k -
      F.generator a k * C.T j 0 (Hook.χ r * f)) = -F.read a (Hook.D j k)

def StressLaw (C : Currents F) : Prop :=
  ∀ r, 0 < r → Nonempty (StressProbe C r)

/-- This output unfolds to the ordinary test used in Appendix E. -/
def Ordinary (C : Currents F) (g : Generators m) (A : Ops D) (r : ℝ) : Prop :=
  0 < r ∧ ∃ ρ, 2*ρ < r ∧
    (∀ j k, Hook.Local ρ ((Hook.bracket A).comp (C.T j k))) ∧
    (∀ j, Hook.Local ρ ((Hook.bracket A).comp (C.J j))) ∧
    Hook.Measured (fun j k => (Hook.bracket A).comp (C.T j k))
      (fun j => Hook.bracket A (g.π j)) r

variable {C g}

private theorem bracket_eq {R : Type*} [Ring R] (u v w : R) :
    Commute (u-v) w ↔ u*w-w*u = v*w-w*v := by
  change (u-v)*w = w*(u-v) ↔ _
  rw [sub_mul,mul_sub,sub_eq_sub_iff_sub_eq_sub]

theorem ordinary (g : Generators m) (h : C.StressLaw) {r : ℝ} (hr : 0 < r) {A : Ops D}
    (ha : A ∈ F.localAlgebra (box (r/4))) : C.Ordinary g A r := by
  obtain ⟨p⟩ := h r hr
  refine ⟨hr,r/4,by linarith,fun j k => local_read ha (C.evenT j k),
    fun j => local_read ha (C.evenJ j),p.h,p.f,p.smooth,p.support,p.mass,p.value,?_⟩
  intro j
  have z (a : Λ) (k : hookTests.compact) (hk : tsupport (hookTests.val k) ⊆ box (r/4)) :
      Commute (C.T j 0 (Hook.χ r * p.f) - g.π j) (F.generator a k) := by
    have b := F.translates g j a (f := k.val) k.property
    rw [F.read_eq a k.property] at b
    have e := congrArg (fun u : Ops D => (-Complex.I) • u) ((p.acts j a k hk).trans b.symm)
    simp only [smul_smul,neg_mul,Complex.I_mul_I,neg_neg,one_smul] at e
    exact (bracket_eq _ _ _).mpr e
  exact (bracket_eq _ _ _).mp (F.commute ha z)

theorem word_ordinary (g : Generators m) (h : C.StressLaw) (w : List (Λ × hookTests.compact)) :
    ∃ r, C.Ordinary g (F.word w) r := by
  obtain ⟨ρ,hρ,hw⟩ := F.word_local w
  exact ⟨4*ρ,ordinary g h (by positivity) (by rwa [show 4*ρ/4 = ρ by ring])⟩

theorem obs_ordinary (g : Generators m) (h : C.StressLaw) (c : ℝ) (a : Packet) (l : Hook.Index) :
    ∀ᶠ n in atTop, C.Ordinary g (C.obs c a l n) 1 :=
  (C.obs_local c a l (by norm_num : 0 < (1:ℝ)/4)).mono fun _ hn => ordinary g h one_pos hn

theorem toWord (cons : Hook.Conserved C.T) {r : ℝ} {A : Ops D} (z : C.Ordinary g A r) :
    Hook.Word C.T C.J g.π A r := by
  obtain ⟨hr,_,hρ,t,j,p⟩ := z
  exact Hook.word_from_one hr hρ cons t j p

end Currents


/-! ## Direct consumption by the Appendix E interface

The ordinary stress input is confined to individual generators.
The infrared estimate, the transfer-shell construction, and the joint
spectral measure remain independent analytic inputs.
-/

namespace Currents
open Asymptotics
variable (C : Currents F) (g : Generators m)

theorem compose_smears (c : ℝ) :
    Compose.smears m.tr s.P (C.block g c) s.external C.T C.J c := C.smears g c

theorem compose_inserts (c : ℝ) (a : Packet) :
    Compose.inserts m.tr s.P (C.block g c) s.external a.p (C.obs c a) := C.inserts g c a

theorem compose_diff (c : ℝ) (a : Packet) :
    Compose.infinitesimal m.tr (C.grad g c) s.external g.π a.p (C.obs c a) :=
  fun d hd i l => Eventually.of_forall (C.translates g c a d hd i l)

theorem energy (s : Sector D) : Compose.Energy s.cut s.HP := fun _ hd => s.HP_apply hd.le

include g in
theorem time : Compose.timeLaw m.tr s.HP := g.timeLaw

theorem ward_family (c : ℝ) (a : Packet) (law : C.StressLaw) (cons : Hook.Conserved C.T)
    (small : magnitude (C.block g c) =o[𝓝[>] (0 : ℝ)] (fun t => t^5))
    {e₀ : ℝ} (cap : e₀ ≤ 1) :
    SmearedFamily (C.block g c) (C.grad g c) e₀ := by
  obtain ⟨_,_,_,poly⟩ := C.polynomial g c
  exact Compose.shrinking (energy s) s.dense (time g) cons (C.compose_smears g c)
    (C.compose_inserts g c a) (obs_ordinary g law c a) (C.compose_diff g c a) poly small cap

/-- Conditional interface only. In particular no conclusion about the
infrared behavior or the spectral measure is hidden in the definition
of a field or of a word. -/
theorem gap_of_shells (c : ℝ) (a : Packet) (law : C.StressLaw) (cons : Hook.Conserved C.T)
    (cyclic : F.EnergyCyclic) {e₀ : ℝ} (he₀ : 0 < e₀)
    (small : magnitude (C.block g c) =o[𝓝[>] (0 : ℝ)] (fun t => t^5))
    (shells : ∃ K : ℝ, 0 ≤ K ∧ ∀ t, 0 < t → t ≤ e₀ → ∀ i,
      Nonempty (TensorBand (m.tr t) (C.block g c i t) (fun j => C.grad g c j t) t K))
    {V : Type*} [NormedAddCommGroup V] [MeasurableSpace V] (μ : H → Measure (ℝ × V))
    (spectral : ∀ d, 0 < d → ∀ v,
      (∫⁻ z in {z : ℝ × V | z.1 ≤ d}, ENNReal.ofReal z.1 ∂μ v) =
        ENNReal.ofReal (⟪v, s.HP d v⟫_ℂ).re)
    (future : ∀ z ∈ jointSupport μ, ‖z.2‖ ≤ z.1)
    (boost : ∀ z ∈ jointSupport μ, ∀ u : ℝ, 0 < u → ∃ q ∈ jointSupport μ,
      q.1 = (u * (z.1 - ‖z.2‖) + (z.1 + ‖z.2‖)/u)/2) :
    ∃ d : ℝ, 0 < d ∧ d ≤ e₀/4 ∧ (∀ i, C.block g c i (2*d) = 0) ∧ s.HP d = 0 ∧
      LinearMap.range (s.P d).toLinearMap = Submodule.span ℂ ({(s.Ω : H)} : Set H) ∧
      ∀ z ∈ jointSupport μ, z = 0 ∨ d^2 ≤ z.1^2 - ‖z.2‖^2 := by
  obtain ⟨_,_,_,poly⟩ := C.polynomial g c
  refine Compose.gap (energy s) s.dense (time g) cons (C.compose_smears g c)
    (C.compose_inserts g c a) (obs_ordinary g law c a) (C.compose_diff g c a)
    he₀ poly (fun i _ _ hx hxy => (C.represents g c i).restrict a hx hxy) small shells
    F.word s.Ω (word_ordinary g law) (fun _ hd => F.cyclic_right cyclic hd.le)
    ?_ ?_ (fun _ hd => s.fix hd.le) (fun _ hd => s.unique_low hd) μ spectral future boost
  · intro d hd
    rw [g.time]
    exact s.vac hd.le
  · intro d hd w
    rw [g.time]
    exact s.ham hd.le (F.word w)

end Currents

/-! ## The bounded algebra and affiliation

Use the reducing symmetries of the *closed* graphs. This construction
does not require a bounded local operator to preserve the smooth domain.
It does not infer strong spacelike commutation merely from identities
among unbounded products on the core.
-/

namespace Ops
variable (A : Ops D)

/-- A convenient presentation compatible with the graph of a smooth
endomorphism used in the bounded-operator argument. -/
def closedGraph : Submodule ℂ (H × H) :=
  (LinearMap.range (D.subtype.prod (D.subtype.comp A.act))).topologicalClosure

omit [CompleteSpace H] in
theorem closedGraph_eq (hd : Dense (D : Set H)) :
    A.closedGraph = A.unbounded.closure.graph := by
  rw [← (A.closable hd).graph_closure_eq_closure_graph]
  unfold closedGraph
  congr 1
  exact SetLike.coe_injective A.graph.symm

def Preserves (U V : Op) : Prop :=
  ∀ z ∈ A.closedGraph, (U z.1,V z.2) ∈ A.closedGraph

def Reduces (U V : Op) : Prop := A.Preserves U V ∧ A.Preserves (adj U) (adj V)

omit [CompleteSpace H] in
theorem preserves_of_core {U V : Op} (h : ∀ x : D, ∃ y : D,
    (y : H) = U x ∧ (A.act y : H) = V (A.act x)) : A.Preserves U V := by
  have c : IsClosed (A.closedGraph : Set (H × H)) := isClosed_closure
  refine closure_minimal ?_ (c.preimage (U.prodMap V).continuous)
  rintro _ ⟨x,rfl⟩
  obtain ⟨y,hy,he⟩ := h x
  exact subset_closure ⟨y,Prod.ext hy he⟩

end Ops

def Grading.twist (e : Grading s) (odd : Bool) : Op := if odd then -e.Γ else e.Γ

theorem Grading.twist_self (e : Grading s) (odd : Bool) :
    adj (e.twist odd) = e.twist odd := by
  cases odd <;> simp [Grading.twist,e.self]

private theorem adj_commute {U V : Op} (h : Commute U V) : Commute (adj U) (adj V) := by
  have p := congrArg adj h.symm.eq
  change adj (V.comp U) = adj (U.comp V) at p
  rw [ContinuousLinearMap.adjoint_comp,ContinuousLinearMap.adjoint_comp] at p
  exact p

namespace Fields
variable (F : Fields m t Λ)

theorem graded_graph (a : Λ) (f : t.compact) :
    (F.generator a f).Reduces (F.grade.twist (F.parity a)) F.grade.Γ := by
  unfold Ops.Reduces
  rw [F.grade.twist_self,F.grade.self,and_self]
  apply Ops.preserves_of_core
  intro x
  refine ⟨sign (F.parity a) • F.grade.core x,?_,?_⟩
  · cases hp : F.parity a <;> simp [sign,Grading.twist,Grading.core]
  · have e := DFunLike.congr_fun (F.homogeneous a f) x
    change (F.smear a f (sign (F.parity a) • F.grade.core x) : H) = _
    rw [map_smul]
    exact congrArg (fun z : D => (z : H)) e.symm

/-- The common reducing operators of all the generating closed graphs. -/
def reducers (O : Set X) : Set (H →L[ℂ] H) :=
  {R | ∀ A ∈ F.generators O, A.Reduces R R}

/-- The algebra generated by the affiliated field closures. -/
def bounded (O : Set X) : Subalgebra ℂ (H →L[ℂ] H) := Subalgebra.centralizer ℂ (F.reducers O)

/-- The even local observations. -/
def observations (O : Set X) : Subalgebra ℂ (H →L[ℂ] H) :=
  F.bounded O ⊓ Subalgebra.centralizer ℂ ({F.grade.Γ} : Set (H →L[ℂ] H))

variable {F} {O W : Set X} {R B : H →L[ℂ] H}

theorem mem_bounded : B ∈ F.bounded O ↔ ∀ R ∈ F.reducers O, Commute R B := Iff.rfl

theorem mem_observations :
    B ∈ F.observations O ↔ B ∈ F.bounded O ∧ Commute F.grade.Γ B := by
  constructor
  · intro h
    exact ⟨h.1,(Subalgebra.mem_centralizer_iff ℂ).mp h.2 _ rfl⟩
  · rintro ⟨h,k⟩
    refine ⟨h,(Subalgebra.mem_centralizer_iff ℂ).mpr ?_⟩
    rintro _ rfl
    exact k

theorem reducers_adjoint (h : R ∈ F.reducers O) : adj R ∈ F.reducers O := by
  intro A hA
  exact ⟨(h A hA).2,by rw [ContinuousLinearMap.adjoint_adjoint]; exact (h A hA).1⟩

theorem bounded_adjoint (h : B ∈ F.bounded O) : adj B ∈ F.bounded O := by
  refine mem_bounded.mpr fun R hr => ?_
  simpa only [ContinuousLinearMap.adjoint_adjoint] using
    adj_commute (mem_bounded.mp h _ (reducers_adjoint hr))

theorem observations_adjoint (h : B ∈ F.observations O) : adj B ∈ F.observations O := by
  obtain ⟨h,k⟩ := mem_observations.mp h
  exact mem_observations.mpr ⟨bounded_adjoint h,by simpa only [F.grade.self] using adj_commute k⟩

theorem isotony (h : O ⊆ W) : F.bounded O ≤ F.bounded W := by
  apply Subalgebra.centralizer_le
  intro R hr A
  rintro ⟨a,f,hf,rfl⟩
  exact hr _ ⟨a,f,hf.trans h,rfl⟩

theorem observations_mono (h : O ⊆ W) : F.observations O ≤ F.observations W :=
  inf_le_inf (isotony h) le_rfl

theorem strong_closed {ι : Type*} {l : Filter ι} [l.NeBot] {u : ι → H →L[ℂ] H}
    (hu : ∀ i, u i ∈ F.bounded O) (h : ∀ x, Tendsto (fun i => u i x) l (𝓝 (B x))) :
    B ∈ F.bounded O := by
  refine mem_bounded.mpr fun R hr => ?_
  apply ContinuousLinearMap.ext
  intro x
  exact tendsto_nhds_unique ((R.continuous.tendsto _).comp (h x)) ((h (R x)).congr
    fun i => DFunLike.congr_fun (mem_bounded.mp (hu i) R hr).symm.eq x)

end Fields

namespace Ops
private abbrev Two (H : Type*) := WithLp 2 (H × H)

/-- Orthogonality lives in the Hilbert sum, whereas the graph of a
partial linear map lives in the ordinary product. Transport between them
by the canonical equivalence before projecting. -/
private theorem graph_projection (G : Submodule ℂ (H × H)) (hG : IsClosed (G : Set (H × H))) :
    ∃ p : (H × H) →L[ℂ] (H × H), (∀ z, p z ∈ G) ∧ (∀ z ∈ G, p z = z) ∧
      ∀ R : H →L[ℂ] H, (∀ z ∈ G, (R z.1,R z.2) ∈ G) →
        (∀ z ∈ G, (adj R z.1,adj R z.2) ∈ G) →
        ∀ z : H × H, p (R z.1,R z.2) = (R (p z).1,R (p z).2) := by
  let e := WithLp.prodContinuousLinearEquiv 2 ℂ H H
  let K := G.comap e.toContinuousLinearMap.toLinearMap
  have hc : IsClosed (K : Set (Two H)) := hG.preimage e.continuous
  letI : CompleteSpace K := hc.completeSpace_coe
  let P := K.subtypeL.comp K.orthogonalProjection
  let p := e.toContinuousLinearMap.comp (P.comp e.symm.toContinuousLinearMap)
  have hp (z : Two H) : P z ∈ K := (K.orthogonalProjection z).property
  refine ⟨p,fun z => hp (e.symm z),?_,?_⟩
  · intro z hz
    have hz' : e.symm z ∈ K := hz
    have he : P (e.symm z) = e.symm z := Submodule.orthogonalProjection_eq_self_iff.mpr hz'
    exact congrArg e he
  intro R h k z
  let B (A : Op) := e.symm.toContinuousLinearMap.comp ((A.prodMap A).comp e.toContinuousLinearMap)
  have dual (x y : Two H) : ⟪B R x,y⟫_ℂ = ⟪x,B (adj R) y⟫_ℂ := by
    rw [WithLp.prod_inner_apply,WithLp.prod_inner_apply]
    exact congrArg₂ (· + ·) (ContinuousLinearMap.adjoint_inner_right R x.1 y.1).symm
      (ContinuousLinearMap.adjoint_inner_right R x.2 y.2).symm
  have inv (x : Two H) (hx : x ∈ K) : B R x ∈ K := h (e x) hx
  have inv' (x : Two H) (hx : x ∈ K) : B (adj R) x ∈ K := k (e x) hx
  have move (x : Two H) : P (B R x) = B R (P x) := by
    refine Submodule.eq_orthogonalProjection_of_mem_orthogonal (inv _ (hp x)) ?_
    rw [← map_sub,Submodule.mem_orthogonal']
    intro y hy
    rw [dual]
    exact (K.mem_orthogonal' _).mp (K.sub_orthogonalProjection_mem_orthogonal x)
      (B (adj R) y) (inv' _ hy)
  exact congrArg e (move (e.symm z))

end Ops

namespace Fields
variable {F : Fields m t Λ} {O : Set X}

private theorem preserves {A : Ops D} (ha : A ∈ F.generators O) {V : H →L[ℂ] H}
    (hv : ∀ B ∈ F.bounded O, Commute V B) : A.Preserves V V := by
  obtain ⟨p,hp,fix,eq⟩ := Ops.graph_projection A.closedGraph isClosed_closure
  have move (j : H →L[ℂ] (H × H)) (hj : ∀ (R : Op) (x : H), j (R x) = (R (j x).1,R (j x).2))
      (x : H) : p (j (V x)) = (V (p (j x)).1,V (p (j x)).2) := by
    have e (R : Op) (hr : R ∈ F.reducers O) (y : H) :
        p (j (R y)) = (R (p (j y)).1,R (p (j y)).2) := by
      rw [hj]
      exact eq R (hr A ha).1 (hr A ha).2 _
    have h₁ : (ContinuousLinearMap.fst ℂ H H).comp (p.comp j) ∈ F.bounded O := by
      refine mem_bounded.mpr fun R hr => ContinuousLinearMap.ext fun y => ?_
      exact congrArg Prod.fst (e R hr y).symm
    have h₂ : (ContinuousLinearMap.snd ℂ H H).comp (p.comp j) ∈ F.bounded O := by
      refine mem_bounded.mpr fun R hr => ContinuousLinearMap.ext fun y => ?_
      exact congrArg Prod.snd (e R hr y).symm
    exact Prod.ext (DFunLike.congr_fun (hv _ h₁).symm.eq x) (DFunLike.congr_fun (hv _ h₂).symm.eq x)
  have left (x : H) : p (V x,0) = (V (p (x,0)).1,V (p (x,0)).2) :=
    move (ContinuousLinearMap.inl ℂ H H) (fun R y => by
      change (R y,0) = (R y,R 0)
      rw [map_zero]) x
  have right (y : H) : p (0,V y) = (V (p (0,y)).1,V (p (0,y)).2) :=
    move (ContinuousLinearMap.inr ℂ H H) (fun R x => by
      change (0,R x) = (R 0,R x)
      rw [map_zero]) y
  rintro ⟨x,y⟩ hz
  have e := congrArg (V.prodMap V) (fix _ hz)
  have split (a b : H) : p (a,b) = p (a,0) + p (0,b) := by
    rw [← map_add]
    simp
  have h : p (V x,V y) = (V x,V y) := by
    rw [split,left,right]
    rw [split,map_add] at e
    exact e
  have u := hp (V x,V y)
  rw [h] at u
  exact u

/-- Every compact generator, and in particular every conjugate one,
has its actual closed graph reduced by the entire commutant. -/
theorem affiliated {A : Ops D} (ha : A ∈ F.generators O) {V : H →L[ℂ] H}
    (hv : ∀ B ∈ F.bounded O, Commute V B) : A.Reduces V V := by
  refine ⟨preserves ha hv,preserves ha (fun B hB => ?_)⟩
  simpa only [ContinuousLinearMap.adjoint_adjoint] using adj_commute (hv _ (bounded_adjoint hB))

theorem commutant {V : H →L[ℂ] H} :
    V ∈ F.reducers O ↔ ∀ B ∈ F.bounded O, Commute V B :=
  ⟨fun h _ hb => mem_bounded.mp hb V h,fun h _ ha => affiliated ha h⟩

end Fields


/-! ## Uniformly defined regularizations and cyclicity -/

namespace Ops
variable (A : Ops D)

omit [CompleteSpace H] in
theorem on_graph (x : D) : ((x : H),(A.act x : H)) ∈ A.closedGraph :=
  subset_closure ⟨x,rfl⟩

omit [CompleteSpace H] in
theorem dual_on_graph (y : D) (u v : H) (h : (u,v) ∈ A.closedGraph) :
    ⟪(y : H),v⟫_ℂ = ⟪(A.dagger.act y : H),u⟫_ℂ := by
  have eq : LinearMap.range (D.subtype.prod (D.subtype.comp A.act)) = A.unbounded.graph :=
    SetLike.coe_injective A.graph.symm
  unfold closedGraph at h
  rw [eq] at h
  rw [← inner_conj_symm, A.graph_pair h, inner_conj_symm]

end Ops

namespace Fields
variable (F : Fields m t Λ)

/-- One bounded family in the same local algebra, approximating a smear
and its adjoint on every smooth vector with explicit graph errors. -/
theorem regularize {O : Set X} (a : Λ) (f : t.compact) (h : tsupport (t.val f) ⊆ O) :
    ∃ B : ℝ → H →L[ℂ] H, ∀ r : ℝ, 0 < r →
      B r ∈ F.bounded O ∧ ‖B r‖ ≤ r⁻¹ ∧
      F.grade.Γ * B r = B r * F.grade.twist (F.parity a) ∧
      B r * adj (B r) ∈ F.observations O ∧
      ∀ x : D, ‖B r x - (F.smear a f x : H)‖ ≤ r * ‖F.smear (F.dual a) f (F.smear a f x)‖ ∧
        ‖adj (B r) x - (F.smear (F.dual a) f x : H)‖ ≤ r * ‖F.smear a f (F.smear (F.dual a) f x)‖ := by
  let A := F.generator a f
  have hg : A ∈ F.generators O := ⟨a,f,h,rfl⟩
  obtain ⟨B,hB⟩ := D5.graph_regularization A.closedGraph isClosed_closure
  refine ⟨B,fun r hr => ?_⟩
  obtain ⟨hb,move,c,d⟩ := hB r hr
  have eq (U V : Op) (z : A.Reduces U V) : V * B r = B r * U :=
    move U V (fun x y hxy => z.1 (x,y) hxy) (fun x y hxy => z.2 (x,y) hxy)
  have loc : B r ∈ F.bounded O := mem_bounded.mpr fun R hR => eq R R (hR _ hg)
  have par := eq _ _ (F.graded_graph a f)
  refine ⟨loc,hb,par,mem_observations.mpr ⟨(F.bounded O).mul_mem loc (bounded_adjoint loc),?_⟩,?_⟩
  · have dual := congrArg adj par
    change adj (F.grade.Γ.comp (B r)) = adj ((B r).comp (F.grade.twist (F.parity a))) at dual
    rw [ContinuousLinearMap.adjoint_comp,ContinuousLinearMap.adjoint_comp,
      F.grade.self,F.grade.twist_self] at dual
    change adj (B r) * F.grade.Γ = F.grade.twist (F.parity a) * adj (B r) at dual
    change F.grade.Γ * (B r * adj (B r)) = (B r * adj (B r)) * F.grade.Γ
    rw [← mul_assoc,par,mul_assoc,← dual,mul_assoc]
  intro x
  have hy := c _ _ _ (A.on_graph x) (A.dual_on_graph (A.act x))
  have hw := d _ _ _ (A.dual_on_graph x) (A.on_graph (A.dagger.act x))
  rw [show A.dagger = F.generator (F.dual a) f from F.generator_star a f] at hy hw
  exact ⟨hy,hw⟩

theorem invariant_of_bounded {K : Submodule ℂ H} (hc : IsClosed (K : Set H))
    {O : Set X} (hi : ∀ B ∈ F.bounded O, ∀ x ∈ K, B x ∈ K)
    (a : Λ) (f : t.compact) (h : tsupport (t.val f) ⊆ O) (x : D) (hx : (x : H) ∈ K) :
    (F.smear a f x : H) ∈ K := by
  obtain ⟨B,hB⟩ := F.regularize a f h
  have pos : ∀ᶠ r in 𝓝[>] (0:ℝ), 0 < r := self_mem_nhdsWithin
  have conv : Tendsto (fun r => B r x) (𝓝[>] (0:ℝ)) (𝓝 (F.smear a f x : H)) := by
    apply tendsto_iff_norm_sub_tendsto_zero.mpr
    have idlim : Tendsto (fun x : ℝ => x) (𝓝[>] (0:ℝ)) (𝓝 0) :=
      tendsto_id.mono_left nhdsWithin_le_nhds
    have lim := idlim.mul_const ‖F.smear (F.dual a) f (F.smear a f x)‖
    rw [zero_mul] at lim
    exact squeeze_zero' (Eventually.of_forall fun _ => norm_nonneg _)
      (pos.mono fun r hr => ((hB r hr).2.2.2.2 x).1) lim
  exact hc.mem_of_tendsto conv (pos.mono fun r hr => hi _ (hB r hr).1 x hx)

theorem cyclic_fields (h : F.EnergyCyclic) (K : Submodule ℂ H) (hc : IsClosed (K : Set H))
    (hΩ : (s.Ω : H) ∈ K)
    (hi : ∀ r, 0 < r → ∀ A ∈ F.generators (box r), ∀ x : D, (x : H) ∈ K → (A.act x : H) ∈ K) :
    K = ⊤ := by
  have hw (w : List (Λ × t.compact)) : F.state w ∈ K := by
    induction w with
    | nil => exact hΩ
    | cons a w ih =>
      obtain ⟨r,hr,hf⟩ := in_box (f := t.val a.2) a.2.property
      unfold state
      rw [F.word_cons]
      exact hi r hr _ ⟨a.1,a.2,hf,rfl⟩ ((F.word w).act s.Ω) ih
  have hs : Submodule.span ℂ (range F.state) ≤ K :=
    Submodule.span_le.mpr (by rintro _ ⟨w,rfl⟩; exact hw w)
  exact top_unique fun x _ => closure_minimal hs hc (F.cyclic h x)

/-- Here both parities are allowed, since an even algebra alone cannot
generate a nonzero odd sector from an even vacuum. -/
def boundedStates : Set H :=
  {v | ∃ (r : ℝ) (_ : 0 < r) (B : H →L[ℂ] H), B ∈ F.bounded (box r) ∧ B s.Ω = v}

theorem cyclic_bounded (h : F.EnergyCyclic) :
    Dense (Submodule.span ℂ F.boundedStates : Set H) := by
  let J := Submodule.span ℂ F.boundedStates
  let K := J.topologicalClosure
  have hc : IsClosed (K : Set H) := isClosed_closure
  have hΩ : (s.Ω : H) ∈ K := subset_closure (Submodule.subset_span
    (show (s.Ω : H) ∈ F.boundedStates from ⟨1,one_pos,1,(F.bounded _).one_mem,rfl⟩))
  have hi (r : ℝ) (hr : 0 < r) (B : Op) (hb : B ∈ F.bounded (box r)) :
      ∀ x ∈ K, B x ∈ K := by
    refine closure_minimal ?_ (hc.preimage B.continuous)
    have e : J ≤ K.comap B.toLinearMap := by
      apply Submodule.span_le.mpr
      rintro _ ⟨u,hu,L,hl,rfl⟩
      have hs : B * L ∈ F.bounded (box (max r u)) :=
        (F.bounded _).mul_mem (isotony (mono_box (le_max_left r u)) hb)
          (isotony (mono_box (le_max_right r u)) hl)
      exact subset_closure (Submodule.subset_span (show B (L s.Ω) ∈ F.boundedStates from
        ⟨max r u,hr.trans_le (le_max_left _ _),B*L,hs,rfl⟩))
    exact e
  have eq := F.cyclic_fields h K hc hΩ (by
    rintro r hr _ ⟨a,f,hf,rfl⟩ x hx
    exact F.invariant_of_bounded hc (hi r hr) a f hf x hx)
  intro x
  change x ∈ K
  rw [eq]
  exact Submodule.mem_top

end Fields

/-! ## Two Weyl charges, with the conjugate relations derived on D -/

def Grading.parityOp (e : Grading s) : Ops D :=
  ⟨e.core,e.core,fun x y => by
    change ⟪e.Γ x,(y : H)⟫_ℂ = ⟪(x : H),e.Γ y⟫_ℂ
    rw [← ContinuousLinearMap.adjoint_inner_right,e.self]⟩

theorem Grading.hermitian (e : Grading s) : e.parityOp.dagger = e.parityOp := by
  apply (Ops.self_iff _).mpr
  intro x y
  change ⟪e.Γ x,(y : H)⟫_ℂ = ⟪(x : H),e.Γ y⟫_ℂ
  rw [← ContinuousLinearMap.adjoint_inner_right,e.self]

/-- Only the undotted charges are specified. Their mixed brackets use
the four generators already present in the translation action. -/
structure Charges (g : Generators m) (e : Grading s) where
  Q : Fin 2 → Ops D
  odd : ∀ i, e.parityOp * Q i + Q i * e.parityOp = 0
  mixed : ∀ i j, (Q i).act * (Q j).dagger.act + (Q j).dagger.act * (Q i).act =
    (2 : ℂ) • bispinor (fun k => (g.π k).act) i j
  qq : ∀ i j, Q i * Q j + Q j * Q i = 0
  comm : ∀ μ i, Commute (g.π μ) (Q i)

namespace Charges
variable {g : Generators m} {e : Grading s} (q : Charges g e)

omit [CompleteSpace H] in
private theorem reverse_zero {A B : Ops D} (h : A * B + B * A = 0) :
    B.dagger * A.dagger + A.dagger * B.dagger = 0 := by
  have k := congrArg (Ops.starRead (D := D)) h
  rw [map_add,map_zero] at k
  change (A*B).dagger + (B*A).dagger = 0 at k
  rw [Ops.reverse,Ops.reverse] at k
  exact k

theorem bar_odd (i : Fin 2) :
    e.parityOp * (q.Q i).dagger + (q.Q i).dagger * e.parityOp = 0 := by
  have h := reverse_zero (q.odd i)
  rw [e.hermitian] at h
  exact (add_comm _ _).trans h

theorem bar_comm (μ : I) (i : Fin 2) : Commute (g.π μ) (q.Q i).dagger := by
  have h := congrArg (fun A : Ops D => A.dagger) (q.comm μ i).symm.eq
  dsimp only at h
  rw [Ops.reverse,Ops.reverse,g.hermitian] at h
  exact h

def physical : Superalgebra D where
  dense := s.dense
  P μ := (g.π μ).act
  Q i := (q.Q i).act
  bar i := (q.Q i).dagger.act
  «adj» i := (q.Q i).pair
  mixed := q.mixed
  qq i j := congrArg Ops.act (q.qq i j)
  bb i j := congrArg Ops.act (reverse_zero (q.qq j i))
  commQ μ i := congrArg Ops.act (q.comm μ i).eq
  commBar μ i := congrArg Ops.act (q.bar_comm μ i).eq

theorem time : q.physical.P 0 = s.energy := by
  change (g.π 0).act = _
  rw [g.time]
  rfl

theorem cut : EnergyCut (q.physical.P 0) s.P := by rw [q.time]; exact s.cut

theorem vacuum (i : Fin 2) :
    (q.Q i).act s.Ω = 0 ∧ (q.Q i).dagger.act s.Ω = 0 :=
  q.physical.vacuum s.Ω (by rw [q.time,s.ground]) i

include q in
theorem positive (x : D) : 0 ≤ (⟪x,s.energy x⟫_ℂ).re := by
  rw [← q.time]
  exact q.physical.positive x

theorem bound {b : ℝ} (hb : 0 ≤ b) (i : Fin 2) :
    ‖s.right hb (q.Q i)‖ ≤ 2 * Real.sqrt b ∧
    ‖s.rightStar hb (q.Q i)‖ ≤ 2 * Real.sqrt b :=
  q.physical.op_norm q.cut hb i

theorem adjoint {b : ℝ} (hb : 0 ≤ b) (i : Fin 2) :
    adj (s.right hb (q.Q i)) = s.rightStar hb (q.Q i) :=
  q.physical.cut_adjoint q.cut hb i

end Charges

end XuGap.Continuum

#print axioms XuGap.Continuum.Sector.dense
#print axioms XuGap.Continuum.Sector.symmetry
#print axioms XuGap.Continuum.Sector.nest
#print axioms XuGap.Continuum.Sector.fix
#print axioms XuGap.Continuum.Sector.projection
#print axioms XuGap.Continuum.Ops.pair
#print axioms XuGap.Continuum.Ops.involution
#print axioms XuGap.Continuum.Ops.reverse
#print axioms XuGap.Continuum.Ops.graph
#print axioms XuGap.Continuum.Ops.graph_pair
#print axioms XuGap.Continuum.Ops.closable
#print axioms XuGap.Continuum.Ops.closed
#print axioms XuGap.Continuum.Sector.product
#print axioms XuGap.Continuum.Sector.HP_apply
#print axioms XuGap.Continuum.Sector.vac
#print axioms XuGap.Continuum.Sector.ham
#print axioms XuGap.Continuum.Sector.unique_low
#print axioms XuGap.Continuum.Point.onBand_bound
#print axioms XuGap.Continuum.Point.matrix
#print axioms XuGap.Continuum.Point.bound
#print axioms XuGap.Continuum.Point.restrict
#print axioms XuGap.Continuum.Point.growth
#print axioms XuGap.Continuum.Point.adjoint_block
#print axioms XuGap.Continuum.Tests.deriv_mem
#print axioms XuGap.Continuum.Fields.paired
#print axioms XuGap.Continuum.Fields.read_eq
#print axioms XuGap.Continuum.Fields.generator_star
#print axioms XuGap.Continuum.Fields.dual_read
#print axioms XuGap.Continuum.Fields.close_pair
#print axioms XuGap.Continuum.Fields.word_cons
#print axioms XuGap.Continuum.Fields.word_star
#print axioms XuGap.Continuum.Fields.cyclic
#print axioms XuGap.Continuum.Fields.right_state
#print axioms XuGap.Continuum.Fields.cyclic_right
#print axioms XuGap.Continuum.Ops.self_iff
#print axioms XuGap.Continuum.Fields.test
#print axioms XuGap.Continuum.Fields.represents
#print axioms XuGap.Continuum.Represents.post
#print axioms XuGap.Continuum.Represents.physical
#print axioms XuGap.Continuum.Represents.add
#print axioms XuGap.Continuum.Represents.smul
#print axioms XuGap.Continuum.Represents.neg
#print axioms XuGap.Continuum.Represents.sub
#print axioms XuGap.Continuum.Represents.sum
#print axioms XuGap.Continuum.Generators.partial_apply
#print axioms XuGap.Continuum.Generators.direction
#print axioms XuGap.Continuum.Generators.bracket
#print axioms XuGap.Continuum.Represents.preDeriv
#print axioms XuGap.Continuum.Packet.compact
#print axioms XuGap.Continuum.Packet.evaluates
#print axioms XuGap.Continuum.Packet.valid
#print axioms XuGap.Continuum.Packet.integrate
#print axioms XuGap.Continuum.Represents.inserts
#print axioms XuGap.Continuum.Represents.point_limit
#print axioms XuGap.Continuum.Represents.restrict
#print axioms XuGap.Continuum.Generators.scaled
#print axioms XuGap.Continuum.Generators.timeLaw
#print axioms XuGap.Continuum.Generators.orbit_diff
#print axioms XuGap.Continuum.Represents.infinitesimal
#print axioms XuGap.Continuum.Growth.add
#print axioms XuGap.Continuum.Growth.smul
#print axioms XuGap.Continuum.Growth.neg
#print axioms XuGap.Continuum.Growth.sub
#print axioms XuGap.Continuum.Growth.sum
#print axioms XuGap.Continuum.Growth.diff
#print axioms XuGap.Continuum.Growth.uniform
#print axioms XuGap.Continuum.Currents.project
#print axioms XuGap.Continuum.RealComponent.of_label
#print axioms XuGap.Continuum.RealComponent.neg
#print axioms XuGap.Continuum.RealComponent.smul
#print axioms XuGap.Continuum.RealComponent.sub
#print axioms XuGap.Continuum.RealComponent.sum
#print axioms XuGap.Continuum.RealComponent.preD
#print axioms XuGap.Continuum.Currents.component
#print axioms XuGap.Continuum.Currents.represents
#print axioms XuGap.Continuum.Currents.unique
#print axioms XuGap.Continuum.Currents.polynomial
#print axioms XuGap.Continuum.Currents.derivative
#print axioms XuGap.Continuum.Currents.smears
#print axioms XuGap.Continuum.Currents.inserts
#print axioms XuGap.Continuum.Currents.translates
#print axioms XuGap.Continuum.Fields.read_mem
#print axioms XuGap.Continuum.Fields.commute
#print axioms XuGap.Continuum.Fields.even_commute
#print axioms XuGap.Continuum.Fields.word_local
#print axioms XuGap.Continuum.Sector.scalar
#print axioms XuGap.Continuum.Sector.detect
#print axioms XuGap.Continuum.Sector.ext
#print axioms XuGap.Continuum.Fields.translates
#print axioms XuGap.Continuum.Packet.shrinking
#print axioms XuGap.Continuum.Supported.smul
#print axioms XuGap.Continuum.Supported.derivative
#print axioms XuGap.Continuum.Currents.component_local
#print axioms XuGap.Continuum.Currents.obs_local
#print axioms XuGap.Continuum.Currents.local_read
#print axioms XuGap.Continuum.Currents.ordinary
#print axioms XuGap.Continuum.Currents.word_ordinary
#print axioms XuGap.Continuum.Currents.obs_ordinary
#print axioms XuGap.Continuum.Currents.toWord
#print axioms XuGap.Continuum.Currents.compose_smears
#print axioms XuGap.Continuum.Currents.compose_inserts
#print axioms XuGap.Continuum.Currents.compose_diff
#print axioms XuGap.Continuum.Currents.energy
#print axioms XuGap.Continuum.Currents.time
#print axioms XuGap.Continuum.Currents.ward_family
#print axioms XuGap.Continuum.Currents.gap_of_shells
#print axioms XuGap.Continuum.Ops.closedGraph_eq
#print axioms XuGap.Continuum.Ops.preserves_of_core
#print axioms XuGap.Continuum.Grading.twist_self
#print axioms XuGap.Continuum.Fields.graded_graph
#print axioms XuGap.Continuum.Fields.mem_bounded
#print axioms XuGap.Continuum.Fields.mem_observations
#print axioms XuGap.Continuum.Fields.reducers_adjoint
#print axioms XuGap.Continuum.Fields.bounded_adjoint
#print axioms XuGap.Continuum.Fields.observations_adjoint
#print axioms XuGap.Continuum.Fields.isotony
#print axioms XuGap.Continuum.Fields.observations_mono
#print axioms XuGap.Continuum.Fields.strong_closed
#print axioms XuGap.Continuum.Fields.affiliated
#print axioms XuGap.Continuum.Fields.commutant
#print axioms XuGap.Continuum.Ops.on_graph
#print axioms XuGap.Continuum.Ops.dual_on_graph
#print axioms XuGap.Continuum.Fields.regularize
#print axioms XuGap.Continuum.Fields.invariant_of_bounded
#print axioms XuGap.Continuum.Fields.cyclic_fields
#print axioms XuGap.Continuum.Fields.cyclic_bounded
#print axioms XuGap.Continuum.Grading.hermitian
#print axioms XuGap.Continuum.Charges.bar_odd
#print axioms XuGap.Continuum.Charges.bar_comm
#print axioms XuGap.Continuum.Charges.time
#print axioms XuGap.Continuum.Charges.cut
#print axioms XuGap.Continuum.Charges.vacuum
#print axioms XuGap.Continuum.Charges.positive
#print axioms XuGap.Continuum.Charges.bound
#print axioms XuGap.Continuum.Charges.adjoint
