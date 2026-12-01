import YM.Shoot.Criteria
import YM.RG.History
import OctoberInterface
import PhysicalWard
import Stability

/-! # The issue's October imports

On a compact parameter set the two-coordinate surface uses the original Rep,
budget, fixed activity labels and exact activity deviation. Every continuous
path in it restricts to the original October Curve. The added mass is a
coordinate to be identified by the application. -/

set_option autoImplicit false
noncomputable section
namespace YM.RG.Shoot.L1
open Lattice Supply Wilson Set Filter
open scoped Topology

structure Trial (G : Gauge) (n : Side) where
  body : Rep G n
  mass : ℝ

variable {G : Gauge} {n : Side} {X : Set L1October.Point}

abbrev Surface (P : BudgetPoint) (f : X → Trial G n) : Prop :=
  L1October.Surface₂ (fun a : Trial G n => a.body.beta) Trial.mass (fun a => a.body.v)
    (fun a => a.body.activities.reg) (fun a => a.body.activities.forced)
    (fun a b ε => deviation P a.body.activities b.body.activities ε) f

/-- Pull a planar history back along a continuous legal scalar path. The
inclusion of all October flags and of the original deviation permits using
the October Curve, with the added mass still continuous on the same path. -/
theorem curve_on_path {P : BudgetPoint} {f : X → Trial G n}
    (h : Surface P f) {s : Set ℝ} (path : ℝ → X) (hc : ContinuousOn path s) :
    Curve P (fun t => (f (path t)).body) s ∧
    ContinuousOn (fun t => (f (path t)).mass) s := by
  refine ⟨⟨?_, ?_, ?_, ?_, ?_⟩, ?_⟩
  · intro t ht
    exact h.beta.continuousAt.comp_continuousWithinAt (hc t ht)
  · intro t ht
    exact h.vacuum_cont.continuousAt.comp_continuousWithinAt (hc t ht)
  · intro x _ y _
    exact h.reg_fixed (path x) (path y)
  · intro x _ y _
    exact h.forced_fixed (path x) (path y)
  · intro ε hε t ht
    exact (hc t ht) (h.activity ε hε (path t))
  · intro t ht
    exact h.mass.continuousAt.comp_continuousWithinAt (hc t ht)

end YM.RG.Shoot.L1
#print axioms YM.RG.Shoot.L1.curve_on_path
