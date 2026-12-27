import XuGap.TestMotion

/-!
# Logarithmic displacement of the smeared pair, Xu (5.4)–(5.8)

The two reads refer to the same matrix elements at two choices of
energy weights. Intertwining is required only on two products for
the translation and four for the supersymmetry action.
-/
open MeasureTheory
noncomputable section
namespace XuGap

variable {R V E H : Type} [Ring R] [Algebra ℂ R]
  [NormedAddCommGroup V] [NormedSpace ℝ V]
  [NormedAddCommGroup E] [NormedSpace ℂ E]
  [NormedAddCommGroup H] [NormedSpace ℂ H]

structure SmearedPair (R V : Type) [Ring R] [Algebra ℂ R]
    [NormedAddCommGroup V] [NormedSpace ℝ V] (v : ℂ) (p q : E →L[ℂ] H) where
  Q : R
  P : R
  T : R
  x : ℝ → SeparatedSite Q P T
  y : ℝ → SeparatedSite Q P T
  read : R →ₗ[ℂ] H
  lift : R →ₗ[ℂ] E
  tests : PairTests x y v read V
  translate : ∀ u, ∀ A ∈ ({(x u).e * ((y (-u)).center v).s,
      ((x u).center v).s * (y (-u)).e} : Set R),
    read (translationAction P A) = p (lift A)
  charge : ∀ u, ∀ A ∈ ({(x u).b * ((y (-u)).center v).s,
      ((x u).center v).s * (y (-u)).b, (x u).e * (y (-u)).a,
      (x u).a * (y (-u)).e} : Set R),
    read (rotatedAction Q false A) = q (lift A)

variable {v : ℂ} {p q : E →L[ℂ] H} (A : SmearedPair R V v p q)

def SmearedPair.W (t : ℝ) : H :=
  A.read ((A.x (halfDistance t)).W (A.y (-halfDistance t)) v)

def SmearedPair.N (t : ℝ) : E :=
  (halfDistance t : ℂ) • A.lift ((A.x (halfDistance t)).N (A.y (-halfDistance t)) v)

def SmearedPair.M (t : ℝ) : E :=
  (halfDistance t : ℂ) • A.lift ((A.x (halfDistance t)).M (A.y (-halfDistance t)) v)

def SmearedPair.U : H := A.read ((A.x (1/2)).U (A.y (-(1/2))))

def SmearedPair.plus : H := A.read (A.x (1/2)).a

def SmearedPair.minus : H := A.read (A.y (-(1/2))).a

theorem SmearedPair.unit :
    A.U = v • (A.plus + A.minus) + A.W 0 := by
  simp only [SmearedPair.U, SmearedPair.plus, SmearedPair.minus, SmearedPair.W,
    halfDistance, Real.exp_zero]
  rw [SeparatedSite.split _ _ v, map_add, map_smul, map_add]

theorem SmearedPair.tested (u : ℝ) :
    A.read ((A.x u).relative (A.y (-u)) v) =
      p (A.lift ((A.x u).N (A.y (-u)) v)) + q (A.lift ((A.x u).M (A.y (-u)) v)) := by
  rw [SeparatedSite.motion, map_add, SeparatedSite.N, SeparatedSite.M]
  have a := A.translate u
  have b := A.charge u
  simp only [map_add, map_sub, a _ (Set.mem_insert _ _),
    a _ (Set.mem_insert_of_mem _ (Set.mem_singleton _)), b _ (Set.mem_insert _ _),
    b _ (Set.mem_insert_of_mem _ (Set.mem_insert _ _)),
    b _ (Set.mem_insert_of_mem _ (Set.mem_insert_of_mem _ (Set.mem_insert _ _))),
    b _ (Set.mem_insert_of_mem _ (Set.mem_insert_of_mem _ (Set.mem_insert_of_mem _
      (Set.mem_singleton _))))]

theorem SmearedPair.motion (t : ℝ) :
    HasDerivAt A.W (p (A.N t) + q (A.M t)) t := by
  have h := A.tests.log_derivative t
  rw [A.tested] at h
  unfold SmearedPair.N SmearedPair.M
  rw [map_smul, map_smul, ← smul_add, Complex.coe_smul]
  exact h

variable [CompleteSpace E] [CompleteSpace H]

theorem SmearedPair.integrate (b : ℝ) (hn : IntervalIntegrable A.N volume 0 b)
    (hm : IntervalIntegrable A.M volume 0 b) :
    v • (A.plus + A.minus) =
      A.U + (p (∫ t in (0:ℝ)..b, A.N t) + q (∫ t in (0:ℝ)..b, A.M t)) - A.W b := by
  have e := log_displacement p q A.W A.N A.M 0 b hn hm (fun t _ => A.motion t)
  rw [← e, A.unit]
  abel

#print axioms XuGap.SmearedPair.unit
#print axioms XuGap.SmearedPair.tested
#print axioms XuGap.SmearedPair.motion
#print axioms XuGap.SmearedPair.integrate

end XuGap
