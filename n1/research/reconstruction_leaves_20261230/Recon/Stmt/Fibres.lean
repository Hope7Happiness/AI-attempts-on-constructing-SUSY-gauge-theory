import LatticeDag.SectorNodes

/-!
# Nodes for `SectorFibres`

No measurable family of Hilbert spaces is chosen. For a word `l` the function `E ↦ ⟪Ω, R E (l Ω)⟫` is a measure with a density `ν a l`. The estimates of the
fields are uniform, because `R E Ω` has energy zero. So the densities can be chosen for all words at once, continuous in the test functions (`Densities`). Outside one
null set `ν a` has all properties of a vacuum expectation value (`StateLaws`): each property is a closed condition, so countably many words are enough. A functional with these
properties is the vacuum expectation value of a sector (`StateSector`): the Hilbert space is the completion of the combinations of words.
Source: Schedule sectors, Theorem 3 (4) and (a). The pointwise construction replaces the direct integral.
-/

noncomputable section

open scoped ContDiff ComplexConjugate SchwartzMap InnerProductSpace Topology GoT.LineDeriv
open MeasureTheory Filter Complex GoT GoT.Theory LatticeGap LatticeDag LatticeDag.Sectors

namespace Recon

variable (T : Theory)

/-- A value for each word of labels and test functions. -/
abbrev Values := List (T.L × Test) → ℂ

/-- Linear in each letter, and bounded by seminorms that depend only on the labels. -/
structure Regular (K : List T.L → ℝ) (m : List T.L → Finset (ℕ × ℕ)) (ν : Values T) : Prop where
  add_label : ∀ l l' V V' h, ν (l ++ (V + V', h) :: l') = ν (l ++ (V, h) :: l') + ν (l ++ (V', h) :: l')
  smul_label : ∀ l l' (c : ℂ) V h, ν (l ++ (c • V, h) :: l') = c * ν (l ++ (V, h) :: l')
  add_test : ∀ l l' V h h', ν (l ++ (V, h + h') :: l') = ν (l ++ (V, h) :: l') + ν (l ++ (V, h') :: l')
  smul_test : ∀ l l' V (c : ℂ) h, ν (l ++ (V, c • h) :: l') = c * ν (l ++ (V, h) :: l')
  bound : ∀ l, ‖ν l‖ ≤ K (l.map Prod.fst) * (l.map fun p => (m (l.map Prod.fst)).sup (schwartzSeminormFamily ℂ E4 ℂ) p.2).prod

/-- `ν` is the family of densities of the measures `⟪Ω, R E (l Ω)⟫`. -/
def IsDensity {T : Theory} (C : Central T) (ν : C.Λ → Values T) : Prop :=
  (∃ K m, ∀ a, Regular T K m (ν a)) ∧ ∀ l, Integrable (fun a => ν a l) C.μ ∧
    ∀ E, MeasurableSet E → ∫ a in E, ν a l ∂C.μ = ⟪(T.Ω : T.H), C.R E (word (whole T) l : T.H)⟫_ℂ

/-- The densities exist for all words at once. -/
def Densities : Prop := ∀ T : Theory, LabelSpaces T → Fields T → ∀ C : Central T, ∃ ν, IsDensity C ν

variable {T}

/-- The scalar product of combinations of words that `ν` gives. -/
def pair (ν : Values T) (Y X : Combo T) : ℂ := X.sum fun l c => Y.sum fun l' c' => conj c' * c * ν (adj T l' ++ l)

/-- The momentum of a word, by the rule for products. -/
def momWord (μ : Fin 4) : List (T.L × Test) → Combo T
  | [] => 0
  | p :: l => op p.1 p.2 (momWord μ l) + Finsupp.single ((p.1, -(pc μ) • ∂_{EuclideanSpace.single μ (1 : ℝ)} p.2) :: l) 1

/-- The momentum of a combination of words. -/
def mom (μ : Fin 4) : Combo T →ₗ[ℂ] Combo T := Finsupp.linearCombination ℂ (momWord μ)

/-- `(1 + H)ᵏ` on combinations of words. -/
def en (k : ℕ) : Module.End ℂ (Combo T) := (1 + mom 0) ^ k

/-- A Lorentz map on combinations of words. -/
def turnC (A : SL2) : Combo T →ₗ[ℂ] Combo T := Finsupp.lmapDomain ℂ ℂ (turn T A)

/-- The square of the norm that `ν` gives. -/
def sq (ν : Values T) (X : Combo T) : ℝ := (pair ν X X).re

/-- The properties of a vacuum expectation value, for one `ν`. The constants `N`, `c`, `s` of the energy bounds are given. -/
structure State (N : T.L → ℕ) (c : T.L → ℕ → ℝ) (s : T.L → ℕ → Finset (ℕ × ℕ)) (ν : Values T) : Prop where
  regular : ∃ K m, Regular T K m ν
  one : ν [] = 1
  symm : ∀ X Y, pair ν Y X = conj (pair ν X Y)
  pos : ∀ X, 0 ≤ sq ν X
  star : ∀ V h X Y, pair ν Y (op V h X) = pair ν (op (T.star V) (Deriv.cj h) Y) X
  der : ∀ V μ h X Y, pair ν Y (op (T.der μ V) h X) =
    (if μ = 0 then -I else -1) * pair ν Y (op V (∂_{EuclideanSpace.single μ (1 : ℝ)} h) X)
  trans : ∀ x X Y, pair ν (shift T x Y) (shift T x X) = pair ν Y X
  lor : ∀ A X Y, pair ν (turnC A Y) (turnC A X) = pair ν Y X
  mono : ∀ X, sq ν X ≤ sq ν (en 1 X)
  momentum : ∀ μ X, sq ν (mom μ X) ≤ sq ν (en 1 X)
  bound : ∀ V k h X, sq ν (en k (op V h X)) ≤ (c V k * (s V k).sup (schwartzSeminormFamily ℂ E4 ℂ) h) ^ 2 * sq ν (en (k + N V) X)

/-- Almost every density is a state, with the same constants. -/
def StateLaws : Prop :=
  ∀ T : Theory, LabelSpaces T → LabelRotations T → Fields T → Relativity T → ∀ C : Central T,
    (∀ E, MeasurableSet E → ∀ A (v : T.U.smooth), C.R E (T.U.lor A v) = T.U.lor A (C.R E v)) →
    ∀ ν, IsDensity C ν → ∃ N c s, (∀ V k, 0 ≤ c V k) ∧ ∀ᵐ a ∂C.μ, State N c s (ν a)

/-- A state is the vacuum expectation value of a sector. No measure. -/
def StateSector : Prop :=
  ∀ T : Theory, LabelSpaces T → LabelRotations T → ∀ N c s (ν : Values T), (∀ V k, 0 ≤ c V k) → State N c s ν →
    ∃ F : Sector T, NormFields F.theory ∧ (∀ l, vev F.theory l = ν l) ∧
      (∀ V (A A' : SL2) (h h' : Test), A'.1 = A.1.map conj → (∀ x, h' (lorentz A x) = h x) →
        ∀ v : F.U.smooth, F.U.lor A (F.field V h v) = (F.field (T.rot (A, A') V) h' ⟨F.U.lor A v, PoincareRep.lor_mem v.2 A⟩ : F.H)) ∧
      ∀ V k h w, ‖(F.U.energy k (F.field V h w) : F.H)‖ ≤ c V k * (s V k).sup (schwartzSeminormFamily ℂ E4 ℂ) h * ‖(F.U.energy (k + N V) w : F.H)‖

/-! ## Parts of `StateSector` -/

/-- No fields. An operator with energy bounds on a dense space of smooth vectors extends to all smooth vectors, with the same bounds. -/
def CoreExtend : Prop :=
  ∀ (H : Type) [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H] (U : PoincareRep H) (W : Submodule ℂ U.smooth),
    LocalCore.Stable U W → LocalCore.Total U W → (∀ μ, ∀ w ∈ W, U.P μ w ∈ W) → (∀ w ∈ W, ‖(w : H)‖ ≤ ‖(U.energy 1 w : H)‖) →
    (∀ μ, ∀ w ∈ W, ‖(U.P μ w : H)‖ ≤ ‖(U.energy 1 w : H)‖) → ∀ (A : W →ₗ[ℂ] U.smooth) (N : ℕ) (c : ℕ → ℝ), (∀ w, A w ∈ W) →
    (∀ k, 0 ≤ c k) → (∀ k w, ‖(U.energy k (A w) : H)‖ ≤ c k * ‖(U.energy (k + N) (w : U.smooth) : H)‖) →
    ∃ B : Module.End ℂ U.smooth, (∀ w : W, B w = A w) ∧ ∀ k v, ‖(U.energy k (B v) : H)‖ ≤ c k * ‖(U.energy (k + N) v : H)‖

/-- The space of a state, with the representation of the Poincaré group. The momentum of a word is the word of `mom`. -/
def StateSpace : Prop :=
  ∀ T : Theory, LabelSpaces T → LabelRotations T → ∀ N c s (ν : Values T), (∀ V k, 0 ≤ c V k) → State N c s ν →
    ∃ (H : Type) (_ : NormedAddCommGroup H) (_ : InnerProductSpace ℂ H) (_ : CompleteSpace H) (U : PoincareRep H) (j : Combo T →ₗ[ℂ] U.smooth),
      (∀ X Y, ⟪(j Y : H), (j X : H)⟫_ℂ = pair ν Y X) ∧ LocalCore.Total U (LinearMap.range j) ∧
      (∀ x X, (j (shift T x X) : H) = U.trans x (j X)) ∧ (∀ A X, (j (turnC A X) : H) = U.lor A (j X)) ∧ ∀ μ X, j (mom μ X) = U.P μ (j X)

end Recon
