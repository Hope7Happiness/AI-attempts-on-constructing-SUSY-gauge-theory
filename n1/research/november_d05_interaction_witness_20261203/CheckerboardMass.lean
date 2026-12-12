import Std
/-! Mass reflection at t=m+4 on a bipartite Wilson torus, at the level
    of individual Pfaffian matching terms and their local source minors.
    Coefficients are integer identities; no Galois or positivity input. -/
namespace D05.Checkerboard

structure Edge where
  leftOdd : Bool
  rightOdd : Bool
  diagonal : Int
  hop : Int
  source : Int

/-- Same-sublattice entries are linear in the mass. Opposite-sublattice
    entries are independent of mass. Fermion boundary signs live in hop. -/
def bare (e : Edge) (t : Int) := if e.leftOdd = e.rightOdd then e.diagonal*t else e.hop
def mark (e : Edge) := if e.leftOdd = e.rightOdd then e.source else 0
def sign (e : Edge) : Int := if e.leftOdd = e.rightOdd then -1 else 1

private theorem edge_parity (e : Edge) (t : Int) : bare e (-t) = sign e * bare e t := by
  by_cases h : e.leftOdd = e.rightOdd <;> simp [bare, sign, h, Int.mul_neg]

private theorem mark_parity (e : Edge) : mark e = -sign e * mark e := by
  by_cases h : e.leftOdd = e.rightOdd <;> simp [mark, sign, h]

def orientation : List Edge → Int
  | [] => 1
  | e::l => sign e * orientation l

def val (t : Int) : List Edge → Int
  | [] => 1
  | e::l => bare e t * val t l

/-- Formal derivative in the local additive mass source at zero. -/
def derivative (t : Int) : List Edge → Int
  | [] => 0
  | e::l => mark e * val t l + bare e t * derivative t l

theorem unmarked_reflection (t : Int) (l : List Edge) :
    val (-t) l = orientation l * val t l := by
  induction l with
  | nil => simp [val, orientation]
  | cons e l ih => simp only [val, orientation, edge_parity, ih]; ac_rfl

theorem marked_reflection (t : Int) (l : List Edge) :
    derivative (-t) l = -(orientation l) * derivative t l := by
  induction l with
  | nil => simp [derivative, orientation]
  | cons e l ih =>
    simp only [derivative, orientation, unmarked_reflection, edge_parity, ih, Int.mul_add]
    congr 1
    · calc
        mark e * (orientation l * val t l) = (-sign e * mark e) * (orientation l * val t l) := by
          conv => lhs; lhs; rw [mark_parity]
        _ = -(sign e * orientation l) * (mark e * val t l) := by
          simp only [Int.neg_mul, Int.mul_neg]; ac_rfl
    · simp only [Int.neg_mul, Int.mul_neg]; ac_rfl

private def bnat : Bool → Nat | false => 0 | true => 1
def oddEndpoints : List Edge → Nat
  | [] => 0
  | e::l => bnat e.leftOdd + bnat e.rightOdd + oddEndpoints l

/-- One minus sign per pair and another per odd-sublattice endpoint. -/
theorem sign_count (l : List Edge) :
    orientation l = if (l.length + oddEndpoints l) % 2 = 0 then 1 else -1 := by
  induction l with
  | nil => decide
  | cons e l ih =>
    rcases e with ⟨a,b,d,k,q⟩
    simp only [orientation, ih, List.length_cons, oddEndpoints, sign]
    cases a <;> cases b <;> simp [bnat] <;>
      split <;> split <;> omega

/-- Every perfect matching pairs 12V spin-colour indices once, and covers
    12 indices at each odd site. Both counts have known even parity. -/
theorem wilson_matching (t : Int) (l : List Edge) (volume oddSites : Nat)
    (pairs : l.length = 6*volume) (odd : oddEndpoints l = 12*oddSites) :
    val (-t) l = val t l ∧ derivative (-t) l = -derivative t l := by
  have hor : orientation l = 1 := by rw [sign_count, if_pos (by omega)]
  simp [unmarked_reflection t l, marked_reflection t l, hor]

/-- Pfaffian permutation signs and signed, t-independent weights can be
    absorbed into a row multiplier; finite sums preserve both parities. -/
def pfSum (f : Int → List Edge → Int) (t : Int) : List (Int × List Edge) → Int
  | [] => 0
  | (c,l)::rest => c*f t l + pfSum f t rest

theorem signed_sum (t : Int) (rows : List (Int × List Edge)) (volume oddSites : Nat)
    (perfect : ∀ row ∈ rows, row.2.length = 6*volume ∧ oddEndpoints row.2 = 12*oddSites) :
    pfSum val (-t) rows = pfSum val t rows ∧
    pfSum derivative (-t) rows = -pfSum derivative t rows := by
  induction rows with
  | nil => simp [pfSum]
  | cons head tail ih =>
    obtain ⟨hp,ho⟩ := perfect head (List.mem_cons_self ..)
    obtain ⟨he,hh⟩ := wilson_matching t head.2 volume oddSites hp ho
    obtain ⟨te,th⟩ := ih (fun row h => perfect row (List.mem_cons_of_mem _ h))
    simp [pfSum, he, hh, te, th, Int.mul_neg, Int.neg_add]

#print axioms unmarked_reflection
#print axioms marked_reflection
#print axioms sign_count
#print axioms wilson_matching
#print axioms signed_sum
end D05.Checkerboard
