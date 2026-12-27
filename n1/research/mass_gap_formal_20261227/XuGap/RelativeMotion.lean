import XuGap.SeparatedSite

/-!
# Opposite velocities on an ordered pair, Xu Appendix B.2

Use the simultaneous displacement on both sites and isolate the
contribution of the second. No derivation on the operator ring that
translates only a designated site is required.
-/
noncomputable section
namespace XuGap
open ChiralRootDescent

variable {R : Type} [Ring R] [Algebra ℂ R] {Q P T : R} (x y : SeparatedSite Q P T)

theorem SeparatedSite.paired_curl :
    letI := pairedDescent Q
    (pairedTranslation Q T).d (x.a,-x.a) =
      (pairedTranslation Q P).d (x.e,-x.e) + (pairedDescent Q).q (x.b,x.b) := by
  letI := pairedDescent Q
  rw [pairedTranslation_odd, pairedTranslation_odd, pairedDescent_even, x.curl]
  simp [Prod.ext_iff, add_comm]

theorem SeparatedSite.simultaneous :
    translationAction T (x.U y) =
      translationAction P (x.e * y.s + x.s * y.e) +
      rotatedAction Q false (x.b * y.s + x.s * y.b + (x.e * y.a - x.a * y.e)) := by
  letI := pairedDescent Q
  have e := two_color_displacement (pairedTranslation Q P) (pairedTranslation Q T)
    (x.s,x.s) (y.s,y.s) (x.a,-x.a) (y.a,-y.a) (x.e,-x.e) (y.e,-y.e) (x.b,x.b) (y.b,y.b)
    ((pairedDescent_even Q x.s).trans (by rw [x.qs, neg_zero]; rfl))
    ((pairedDescent_even Q y.s).trans (by rw [y.qs, neg_zero]; rfl)) rfl
    ((pairedDescent_odd Q x.a).trans (by rw [x.qa]; rfl))
    ((pairedDescent_odd Q y.a).trans (by rw [y.qa]; rfl))
    ((pairedDescent_odd Q x.e).trans (by rw [x.qe]; rfl))
    ((pairedDescent_odd Q y.e).trans (by rw [y.qe]; rfl))
    (by change (-x.a,x.a) = - (x.a,-x.a); simp [Prod.ext_iff])
    (by change (-x.e,x.e) = - (x.e,-x.e); simp [Prod.ext_iff])
    x.paired_curl y.paired_curl
  have m : (x.b,x.b) * (y.s,y.s) + (x.s,x.s) * (y.b,y.b) +
      ((x.e,-x.e) * (y.a,-y.a) + -((x.a,-x.a) * (y.e,-y.e))) =
      (x.b * y.s + x.s * y.b + (x.e * y.a - x.a * y.e),
       x.b * y.s + x.s * y.b + (x.e * y.a - x.a * y.e)) := by
    simp [Prod.ext_iff, sub_eq_add_neg]
  rw [paired_descendant, paired_descendant, m, pairedDescent_even] at e
  exact congrArg Prod.fst e

theorem SeparatedSite.second_only :
    x.a * translationAction T y.s + x.s * translationAction T y.a =
      translationAction P (x.s * y.e) + rotatedAction Q false (x.s * y.b - x.a * y.e) := by
  have h := rotatedAction_product Q x.a y.e true true
  have k := rotatedAction_product Q x.s y.b false false
  simp only [Bool.true_xor, Bool.not_true, Bool.false_xor, Bool.false_eq_true, if_true,
    if_false, x.qa, y.qe, x.qs, zero_mul, zero_add, neg_mul] at h k
  rw [map_sub, h, k, translationAction_product, y.curl, mul_add]
  abel

/-- Both e and b use the positive velocity. The minus signs below
come from the motion of y in the opposite direction. -/
def SeparatedSite.N (v : ℂ) : R :=
  x.e * (y.center v).s - (x.center v).s * y.e

def SeparatedSite.M (v : ℂ) : R :=
  x.b * (y.center v).s - (x.center v).s * y.b + (x.e * y.a + x.a * y.e)

def SeparatedSite.relative (v : ℂ) : R :=
  (translationAction T x.a * (y.center v).s - x.a * translationAction T y.s) +
    (translationAction T x.s * y.a - (x.center v).s * translationAction T y.a)

theorem SeparatedSite.motion (v : ℂ) :
    x.relative y v = translationAction P (x.N y v) + rotatedAction Q false (x.M y v) := by
  have h := (x.center v).simultaneous (y.center v)
  have k := (x.center v).second_only (y.center v)
  simp only [SeparatedSite.U, SeparatedSite.center, map_add, translationAction_product,
    map_sub, map_smul, translationAction_one, smul_zero, sub_zero] at h k
  unfold SeparatedSite.relative SeparatedSite.N SeparatedSite.M
  simp only [SeparatedSite.center, map_add, map_sub, translationAction_product,
    map_smul, translationAction_one, smul_zero, sub_zero]
  linear_combination (norm := abel) h - k - k

#print axioms XuGap.SeparatedSite.paired_curl
#print axioms XuGap.SeparatedSite.simultaneous
#print axioms XuGap.SeparatedSite.second_only
#print axioms XuGap.SeparatedSite.motion

end XuGap
