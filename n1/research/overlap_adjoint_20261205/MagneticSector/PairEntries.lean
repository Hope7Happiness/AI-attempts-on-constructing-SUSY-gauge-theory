import PairTotal

/-!
# Positive symmetric site and color weights, with the exact exclusion of one repeated color slot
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

omit [NeZero n] in
theorem commute_pair (i : RootColor n) (u : Fields n) (v : State n) :
    plusPair i (insertField u v) = insertField u (plusPair i v) := by
  unfold plusPair
  rw [eq_neg_of_add_eq_zero_left (insert_car _ u v), map_neg,
    eq_neg_of_add_eq_zero_left (insert_car _ u _),neg_neg]

omit [NeZero n] in
theorem commute_both (i j : RootColor n) (v : State n) :
    plusPair i (plusPair j v) = plusPair j (plusPair i v) := by
  change plusPair i (insertField (fieldUnit j 0) (insertField (fieldUnit j 1) v)) = _
  rw [commute_pair,commute_pair]
  rfl

omit [NeZero n] in
theorem repeat_pair (i : RootColor n) (v : State n) : plusPair i (plusPair i v) = 0 := by
  unfold plusPair
  rw [eq_neg_of_add_eq_zero_left (insert_car (fieldUnit i 1) (fieldUnit i 0) _),
    map_neg,insert_square,neg_zero]

def pairEntry (U : Config n) (i j : RootColor n) :=
  ‖bareEntry (plusKet n) (fineKet U) i j‖

theorem pair_symmetric (U : Config n) (i j : RootColor n) :
    pairEntry U i j = pairEntry U j i := by
  rw [pairEntry,pairEntry,bareEntry,bareEntry,commute_both]

theorem pair_repeat (U : Config n) (i : RootColor n) : pairEntry U i i = 0 := by
  rw [pairEntry,bareEntry,repeat_pair,inner_zero_right,norm_zero]

theorem reading_sum (U : Config n) (f g : Site n → ℝ) (c : ℝ) :
    barePair (plusKet n) (fineKet U) f g c =
    ↑(c^2 * ∑ i : RootColor n, ∑ j : RootColor n, f i.1*g j.1*pairEntry U i j) := by
  obtain ⟨_,a,e⟩ := plus_choice n
  obtain ⟨_,b,r⟩ := fine_choice U
  simp only [barePair,pairEntry,e,r,double_mass,Complex.ofReal_mul,Complex.ofReal_pow,
    Complex.ofReal_sum]
  congr 1
  refine sum_congr rfl fun i _ => sum_congr rfl fun j _ => ?_
  rw [←entry_sign]
  rfl

theorem sum_pairEntry (U : Config n) :
    ∑ i : RootColor n, ∑ j : RootColor n, pairEntry U i j = 2*fourWeight U := by
  rw [fourWeight,reading_sum,Complex.ofReal_re]
  simp only [Pi.one_apply,one_mul,one_pow]
  ring

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.commute_pair
#print axioms XuGap.MagneticGrid.commute_both
#print axioms XuGap.MagneticGrid.repeat_pair
#print axioms XuGap.MagneticGrid.pair_symmetric
#print axioms XuGap.MagneticGrid.pair_repeat
#print axioms XuGap.MagneticGrid.reading_sum
#print axioms XuGap.MagneticGrid.sum_pairEntry
