import Std

/-! The nearest-neighbor budget of (F5), for arbitrary fold width.
The changing depth is a → a+1. Sort the other depths b ≥ c ≥ d,
carrying their original disjoint damping intervals along. -/

namespace CenterSheet

def shrink (x p w : Int) : Int := min (max p (x-w)) (x+w)
def dist (x y : Int) : Int := max (x-y) (y-x)
def second (a b c : Int) := min b (max a c)
def out (x p z h u a s : Int) :=
  shrink x p (if z = 0 then max 0 (s-u) else max a h)

theorem stopped {x p w : Int} (hp : dist x p ≤ w) : shrink x p w = p := by
  unfold dist at hp
  unfold shrink
  omega

theorem dampStep {x p w w' : Int} (hw : 0 ≤ w) (h : w ≤ w') (h' : w' ≤ w+1) :
    dist (shrink x p w) (shrink x p w') ≤ 1 := by
  unfold dist shrink
  omega

theorem foldStep {x y p w : Int} (hw : 0 ≤ w) (h : dist x y ≤ 1) :
    dist (shrink x p w) (shrink y p w) ≤ 1 := by
  unfold dist shrink at *
  omega

theorem secondStep {a b c : Int} (hc : c ≤ b) :
    let s := second a b c
    let t := second (a+1) b c
    s ≤ t ∧ t ≤ s+1 ∧ (s ≠ t → s = a ∧ a < b) := by
  unfold second
  omega

def cost (x p z h u a s t : Int) :=
  dist (out x p z h u a s) (out x p z h u (a+1) t)

/-- At entry the moving coordinate has old folded value p. -/
theorem activeStep {x y p a b : Int} (hb : 0 ≤ b)
    (hx : dist x p ≤ a) (hy : dist y p ≤ a+1) (h : dist x y ≤ 1) :
    let q := dist (shrink x p b) (shrink y p b)
    q ≤ 1 ∧ (q > 0 → b ≤ a) := by
  refine ⟨foldStep hb h, ?_⟩
  intro hq
  by_cases e : b ≤ a
  · exact e
  · have e1 : dist x p ≤ b := by omega
    have e2 : dist y p ≤ b := by omega
    simp [stopped e1, stopped e2, dist] at hq

/-- z is this coordinate's depth, h the maximum of the two
other stationary depths, u the start of the dormant interval. -/
theorem stationaryStep {x p z h u a s t l : Int}
    (ha : 0 ≤ a) (hz : 0 ≤ z) (hl : dist x p ≤ l)
    (hp : z > 0 → dist x p ≤ z) (hs : s ≤ t) (ht : t ≤ s+1) :
    let q := cost x p z h u a s t
    q ≤ 1 ∧ (q > 0 →
      (a < z ∧ h ≤ a ∧ a < l) ∨
      (z = 0 ∧ s ≠ t ∧ u ≤ s ∧ s < u+l)) := by
  dsimp [cost, out]
  by_cases ez : z = 0
  · simp only [ez, if_true]
    refine ⟨dampStep (by omega) (by omega) (by omega), ?_⟩
    intro hq
    right
    by_cases e : s < u+l
    · by_cases same : max 0 (s-u) = max 0 (t-u)
      · rw [same] at hq
        simp [dist] at hq
      · refine ⟨True.intro, ?_, ?_, e⟩
        · intro eq
          exact same (by rw [eq])
        · apply Decidable.byContradiction
          intro lt
          apply same
          rw [Int.max_eq_left (by omega : s-u ≤ 0),
              Int.max_eq_left (by omega : t-u ≤ 0)]
    · have e1 : dist x p ≤ max 0 (s-u) := by omega
      have e2 : dist x p ≤ max 0 (t-u) := by omega
      simp [stopped e1, stopped e2, dist] at hq
  · simp only [ez, if_false]
    refine ⟨dampStep (by omega) (by omega) (by omega), ?_⟩
    intro hq
    left
    have dh := hp (by omega)
    by_cases e : dist x p ≤ a
    · have e1 : dist x p ≤ max a h := by omega
      have e2 : dist x p ≤ max (a+1) h := by omega
      simp [stopped e1, stopped e2, dist] at hq
    · by_cases e1 : h ≤ a
      · omega
      · have e2 : max a h = max (a+1) h := by omega
        rw [e2] at hq
        simp [dist] at hq

def apart (l u v : Int) : Prop := u + l ≤ v ∨ v + l ≤ u

/-- One changing coordinate and three sorted stationary coordinates. -/
theorem edge {a b c d x y p xb pb xc pc xd pd u v w l : Int}
    (ha : 0 ≤ a) (hb : c ≤ b) (hc : d ≤ c) (hd : 0 ≤ d)
    (hx : dist x p ≤ a) (hy : dist y p ≤ a+1) (h : dist x y ≤ 1)
    (hb1 : dist xb pb ≤ l) (hc1 : dist xc pc ≤ l) (hd1 : dist xd pd ≤ l)
    (hb2 : b > 0 → dist xb pb ≤ b) (hc2 : c > 0 → dist xc pc ≤ c)
    (hd2 : d > 0 → dist xd pd ≤ d)
    (hv : l ≤ v) (hw : l ≤ w)
    (hvw : apart l v w) :
    let s := second a b c
    let t := second (a+1) b c
    dist (shrink x p b) (shrink y p b) +
    cost xb pb b c u a s t +
    cost xc pc c b v a s t +
    cost xd pd d b w a s t ≤ 1 := by
  obtain ⟨hs, ht, hs'⟩ := secondStep (a := a) hb
  obtain ⟨q0, q0'⟩ := activeStep (b := b) (by omega) hx hy h
  obtain ⟨q1, q1'⟩ := stationaryStep (u := u) (h := c) ha (by omega) hb1 hb2 hs ht
  obtain ⟨q2, q2'⟩ := stationaryStep (u := v) (h := b) ha (by omega) hc1 hc2 hs ht
  obtain ⟨q3, q3'⟩ := stationaryStep (u := w) (h := b) ha hd hd1 hd2 hs ht
  unfold apart at *
  omega

end CenterSheet

#print axioms CenterSheet.foldStep
#print axioms CenterSheet.secondStep
#print axioms CenterSheet.activeStep
#print axioms CenterSheet.stationaryStep
#print axioms CenterSheet.edge
