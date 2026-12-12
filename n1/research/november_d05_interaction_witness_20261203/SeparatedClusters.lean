import Mathlib.Analysis.SpecialFunctions.Exp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.NoncommRing

set_option autoImplicit false
namespace SeparatedClusters

theorem even_remaining (d k internal cross : ℕ)
    (hd : d = 2*k) (hp : d = 2*internal+cross) :
    cross % 2 = 0 := by omega

theorem even_positive_edges (n : ℕ) (he : n % 2 = 0) (hn : 0 < n) :
    2 ≤ n := by omega

theorem triple_product_split {R : Type*} [Ring R]
    (a b c A B C : R) :
    a*b*c-A*B*C=(a-A)*b*c+A*(b-B)*c+A*B*(c-C) := by noncomm_ring

theorem third_cumulant_split (a b c u v w t A B C U V W T : ℝ) :
    (t-a*u-b*v-c*w+2*a*b*c)-(T-A*U-B*V-C*W+2*A*B*C)
      =(t-T)-((a-A)*u+A*(u-U))-((b-B)*v+B*(v-V))
       -((c-C)*w+C*(w-W))
       +2*((a-A)*b*c+A*(b-B)*c+A*B*(c-C)) := by ring

theorem matched_wick_ratio (gg gj w d : ℝ) (hg : gg ≠ 0) (hd : d ≠ 0) :
    (gj-w)/d=(gg/d)*(1-w/gg)+(gj-gg)/d := by
  field_simp
  ring

theorem two_term_tail (a b t₁ t₂ : ℝ)
    (ha : |a| ≤ t₁) (hb : |b| ≤ t₂) : |a+b| ≤ t₁+t₂ := by
  have h : |a+b| ≤ |a|+|b| := abs_add_le a b
  linarith only [h,ha,hb]

#print axioms even_remaining
#print axioms even_positive_edges
#print axioms triple_product_split
#print axioms third_cumulant_split
#print axioms matched_wick_ratio
#print axioms two_term_tail
end SeparatedClusters
