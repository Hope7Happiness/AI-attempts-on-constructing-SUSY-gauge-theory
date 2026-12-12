import Std

/-! Exact incidence of the 24 elementary plaquettes through 0 in the
    infinite four-dimensional cubic lattice. Edges are geometric links:
    traversing a segment backwards counts as the same link. -/
namespace D05.StarGram

structure Site where
  t : Int
  x : Int
  y : Int
  z : Int
  deriving DecidableEq, Inhabited

inductive Axis | t | x | y | z
  deriving Inhabited

def origin : Site := ⟨0, 0, 0, 0⟩

def step (p : Site) (a : Axis) (positive : Bool) : Site :=
  let s : Int := if positive then 1 else -1
  match a with
  | .t => { p with t := p.t + s }
  | .x => { p with x := p.x + s }
  | .y => { p with y := p.y + s }
  | .z => { p with z := p.z + s }

def planes : List (Axis × Axis) :=
  [(.t,.x), (.t,.y), (.t,.z), (.x,.y), (.x,.z), (.y,.z)]

abbrev Face := Fin 6 × Bool × Bool
abbrev Edge := Site × Site

/-- The two bits choose the positive/negative directions of the two sides
    leaving the root. The cycle is 0 → A → C → B → 0. -/
def boundary (f : Face) (side : Fin 4) : Edge :=
  let (a,b) := planes[f.1.val]!
  let A := step origin a f.2.1
  let B := step origin b f.2.2
  let C := step A b f.2.2
  match side.val with
  | 0 => (origin, A)
  | 1 => (A, C)
  | 2 => (C, B)
  | _ => (B, origin)

abbrev SameLink (e d : Edge) : Prop :=
  (e.1 = d.1 ∧ e.2 = d.2) ∨ (e.1 = d.2 ∧ e.2 = d.1)

theorem same_reverse (e d : Edge) :
    SameLink (e.2, e.1) d ↔ SameLink e d := by
  simp [SameLink, and_comm, or_comm]

def faces : List Face :=
  (List.finRange 6).flatMap fun i =>
    [(i, false, false), (i, false, true), (i, true, false), (i, true, true)]

def allSides : List Edge :=
  faces.flatMap fun f => (List.finRange 4).map (boundary f)

def multiplicity (e : Edge) : Nat :=
  allSides.countP fun d => decide (SameLink e d)

theorem multiplicity_reverse (e : Edge) : multiplicity (e.2,e.1) = multiplicity e := by
  simp [multiplicity, same_reverse]

set_option maxRecDepth 10000 in
set_option maxHeartbeats 4000000 in
/-- Both outer edges (A,C) and (C,B) occur exactly once in all 96 boundary
    entries. Each root edge occurs six times. -/
theorem boundary_multiplicity : ∀ (f : Face) (s : Fin 4),
    multiplicity (boundary f s) = (if s.val = 1 ∨ s.val = 2 then 1 else 6) := by
  rintro ⟨i, a, b⟩
  cases a <;> cases b <;> revert i <;> decide

set_option maxRecDepth 10000 in
theorem face_and_edge_counts : faces.length = 24 ∧ allSides.length = 96 := by decide

set_option maxRecDepth 10000 in
theorem time_support : ∀ (f : Face) (s : Fin 4),
    (-1 ≤ (boundary f s).1.t ∧ (boundary f s).1.t ≤ 1) ∧
    (-1 ≤ (boundary f s).2.t ∧ (boundary f s).2.t ≤ 1) := by
  rintro ⟨i, a, b⟩
  cases a <;> cases b <;> revert i <;> decide

def translateTime (p : Site) (lag : Int) : Site := { p with t := p.t + lag }

def translateEdge (e : Edge) (lag : Int) : Edge :=
  (translateTime e.1 lag, translateTime e.2 lag)

def endpoint (e : Edge) (last : Bool) : Site := if last then e.2 else e.1

/-- The two closed face stars have disjoint vertex supports on Z⁴. -/
theorem vertex_support_disjoint (f g : Face) (s r : Fin 4) (i j : Bool)
    (lag : Int) (h : 3 ≤ lag) :
    endpoint (boundary f s) i ≠ translateTime (endpoint (boundary g r) j) lag := by
  obtain ⟨⟨_, af⟩, _, bf⟩ := time_support f s
  obtain ⟨⟨ag, _⟩, bg, _⟩ := time_support g r
  intro eq
  have ht := congrArg Site.t eq
  cases i <;> cases j <;> simp [endpoint, translateTime] at ht <;> omega

/-- A temporal displacement of at least three prevents even a shared
    unoriented edge. This statement is on Z⁴, without periodic wrap. -/
theorem disjoint_after_three (f g : Face) (s r : Fin 4) (lag : Int) (h : 3 ≤ lag) :
    ¬ SameLink (boundary f s) (translateEdge (boundary g r) lag) := by
  have left := (time_support f s).1.2
  obtain ⟨hga, hgb⟩ := time_support g r
  intro eq
  rcases eq with he | he
  · have ht := congrArg Site.t he.1
    change (boundary f s).1.t = (boundary g r).1.t + lag at ht
    omega
  · have ht := congrArg Site.t he.1
    change (boundary f s).1.t = (boundary g r).2.t + lag at ht
    omega

#print axioms same_reverse
#print axioms multiplicity_reverse
#print axioms boundary_multiplicity
#print axioms face_and_edge_counts
#print axioms time_support
#print axioms vertex_support_disjoint
#print axioms disjoint_after_three

end D05.StarGram
