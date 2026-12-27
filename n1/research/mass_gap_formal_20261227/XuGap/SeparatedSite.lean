import XuGap.PairedDescent

/-!
# The two-color split on smeared operators, Xu §5

The direction of the first descendant has translation generator P.
Both sites here use the same second generator T. Relative signs enter
when differentiating a curve of pairs of smears.
-/
noncomputable section
namespace XuGap
open ChiralRootDescent
variable {R : Type} [Ring R] [Algebra ℂ R]

structure SeparatedSite (Q P T : R) where
  s : R
  a : R
  e : R
  b : R
  qs : rotatedAction Q false s = 0
  qa : rotatedAction Q true a = translationAction P s
  qe : rotatedAction Q true e = translationAction T s
  curl : translationAction T a = translationAction P e + rotatedAction Q false b

variable {Q P T : R} (x y : SeparatedSite Q P T)

/-- Subtracting a constant leaves both descents and the curl unchanged. -/
def SeparatedSite.center (v : ℂ) : SeparatedSite Q P T where
  s := x.s - v • (1 : R)
  a := x.a
  e := x.e
  b := x.b
  qs := by rw [map_sub, map_smul, rotatedAction_one, smul_zero, sub_zero, x.qs]
  qa := by rw [map_sub, map_smul, translationAction_one, smul_zero, sub_zero, x.qa]
  qe := by rw [map_sub, map_smul, translationAction_one, smul_zero, sub_zero, x.qe]
  curl := x.curl

def SeparatedSite.U : R := x.a * y.s + x.s * y.a

def SeparatedSite.W (v : ℂ) : R := (x.center v).U (y.center v)

theorem paired_descendant (Q s t a b : R) :
    letI := pairedDescent Q
    descendant [((s,s),(a,-a)), ((t,t),(b,-b))] =
      (a*t+s*b, -(a*t+s*b)) := by
  letI := pairedDescent Q
  simp only [descendant, phi]
  change (a,-a) * ((t,t) * (1 : R × R)) +
    (s,s) * ((b,-b) * (1 : R × R) + (t,t) * (0 : R × R)) = _
  simp [Prod.ext_iff, neg_add, add_comm]

theorem SeparatedSite.first :
    rotatedAction Q true (x.U y) = translationAction P (x.s * y.s) := by
  letI := pairedDescent Q
  have h := descendant_exact (pairedTranslation Q P)
    [((x.s,x.s),(x.a,-x.a)), ((y.s,y.s),(y.a,-y.a))] (by
      intro u hu
      simp only [List.mem_cons, List.not_mem_nil, or_false] at hu
      rcases hu with rfl | rfl
      · exact ⟨(pairedDescent_even Q x.s).trans (by rw [x.qs, neg_zero]; rfl), rfl,
          (pairedDescent_odd Q x.a).trans (by rw [x.qa]; rfl)⟩
      · exact ⟨(pairedDescent_even Q y.s).trans (by rw [y.qs, neg_zero]; rfl), rfl,
          (pairedDescent_odd Q y.a).trans (by rw [y.qa]; rfl)⟩)
  rw [paired_descendant, pairedDescent_odd] at h
  have e := congrArg Prod.fst h
  change rotatedAction Q true (x.U y) = translationAction P (x.s * (y.s * 1)) at e
  rwa [mul_one] at e

theorem SeparatedSite.split (v : ℂ) :
    x.U y = v • (x.a + y.a) + x.W y v := by
  letI := pairedDescent Q
  let c := v • (1 : R)
  have h := two_color_split (c,c) ((x.center v).s,(x.center v).s)
    ((y.center v).s,(y.center v).s) (x.a,-x.a) (y.a,-y.a) (by
      ext <;> simp [c, smul_mul_assoc, mul_smul_comm])
  have hx : (c,c) + ((x.center v).s,(x.center v).s) = (x.s,x.s) := by
    ext <;> simp [c, SeparatedSite.center]
  have hy : (c,c) + ((y.center v).s,(y.center v).s) = (y.s,y.s) := by
    ext <;> simp [c, SeparatedSite.center]
  rw [hx, hy, paired_descendant] at h
  have e := congrArg Prod.fst h
  change x.U y = v • (1 : R) * (x.a + y.a) + x.W y v at e
  rwa [smul_mul_assoc, one_mul] at e

theorem SeparatedSite.fluctuations (v : ℂ) :
    x.W y v = x.U y - v • (x.a + y.a) := by
  rw [x.split y v, add_sub_cancel_left]

#print axioms XuGap.paired_descendant
#print axioms XuGap.SeparatedSite.first
#print axioms XuGap.SeparatedSite.split
#print axioms XuGap.SeparatedSite.fluctuations

end XuGap
