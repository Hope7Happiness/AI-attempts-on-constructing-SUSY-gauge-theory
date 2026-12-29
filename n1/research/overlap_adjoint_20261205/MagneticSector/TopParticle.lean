import TopFrames

/-!
# Removing the occupied projection in a chain of creations
-/
noncomputable section
namespace XuGap.MagneticGrid
open scoped InnerProductSpace BigOperators ComplexConjugate
set_option maxHeartbeats 1350000
set_option synthInstance.maxHeartbeats 180000
set_option maxRecDepth 5000

open Finset Submodule Module
open XuGap.MagneticFock947
open XuGap.ActualFiniteSU2OverlapU01 (Site Slot Op Config)
variable {n m k r K : ℕ} {P : Submodule ℂ (Fields n)}
variable {u v w t : Fields n} {f g : Site n → ℝ}

variable [NeZero n] {U : Config n} {B D β : ℝ} {s : Selection}
variable {d : Band U B} {T : BandSlope d}
open Matrix
variable {Z : Reading d m} {c : ℝ}

def saturated (d : Band U B) (x : State n) : Prop :=
  ∀ u ∈ occupied d.H, insertField u x = 0

theorem saturated_add {x : State n} (p : saturated d x) (v : Fields n) :
    saturated d (insertField v x) := by
  intro u hu
  rw [eq_neg_of_add_eq_zero_left (insert_car u _ _),p u hu,map_zero,neg_zero]

theorem saturated_particle {x : State n} (p : saturated d x) (v : Fields n) :
    insertField (particle d v) x = insertField v x := by
  have h := insert_add (particle d v) (onFields d.H v) x
  rw [p _ (LinearMap.mem_range_self _ _),add_zero,
    show particle d v + onFields d.H v = v from sub_add_cancel _ _] at h
  exact h.symm

theorem saturated_four {x : State n} (p : saturated d x) (i j : RootColor n) :
    letters (initialLetter d)
      (fourLetters (fieldUnit i 0) (fieldUnit i 1) (fieldUnit j 0) (fieldUnit j 1)) x =
        singleMass i (singleMass j x) := by
  rw [double_mass]
  change insertField (particle d (fieldUnit i 0)) (insertField (particle d (fieldUnit i 1))
    (insertField (particle d (fieldUnit j 0)) (insertField (particle d (fieldUnit j 1)) x))) = _
  rw [saturated_particle p,saturated_particle (saturated_add p _),
      saturated_particle (saturated_add (saturated_add p _) _),
      saturated_particle (saturated_add (saturated_add (saturated_add p _) _) _)]
  rfl

theorem top_particle (h : d.C₀ = 0) (a : u ∈ missing d.F) : particle d u = u := by
  have e : d.F = d.H := by rw [Band.F,h,empty_graph _ d.hH d.hh]
  rw [e] at a
  have z := ((missing_iff _ (onFields_projection _ d.hH d.hh) _).mp a).1
  rw [particle,z,sub_zero]

theorem top_creation (o : Ordered Z) (T : BandSlope d) (h : d.C₀ = 0)
    (p : u ∈ missing d.F) (q : v ∈ missing d.F) (f g : Site n → ℝ) :
    markedPair Z f g u (gridJ physicalJ u) v (gridJ physicalJ v) =
      Z.D.det * slotPair f g (asSite u) (asSite (gridJ physicalJ u))
        (asSite v) (asSite (gridJ physicalJ v)) := by
  rw [pair_factor o T p (graph_partner d p) q (graph_partner d q),top_particle h p,
    top_particle h q,top_particle h (graph_partner d p),top_particle h (graph_partner d q),
    creation_exact f g p.2 q.2]

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.saturated_add
#print axioms XuGap.MagneticGrid.saturated_particle
#print axioms XuGap.MagneticGrid.saturated_four
#print axioms XuGap.MagneticGrid.top_particle
#print axioms XuGap.MagneticGrid.top_creation
