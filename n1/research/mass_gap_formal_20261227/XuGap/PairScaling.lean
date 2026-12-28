import XuGap.HighDerivative

/-!
# The two products in the rescaled displacement at separation r

All products are taken in the original algebra before applying read
or lift. The half in the velocity is kept in the two-site formula.
-/
noncomputable section
open MeasureTheory Real Filter Topology
open scoped SchwartzMap FourierTransform ContDiff ENat InnerProductSpace
namespace XuGap

variable {R : Type} [Ring R] [Algebra ℂ R] {Q P T : R}
    {r : ℝ} {v : ℂ}

theorem scaled_product (x y : R) {a b : ℝ} (hr : 0 < r) :
    ((↑(r^a) : ℂ) • x) * ((↑(r^b) : ℂ) • y) = (↑(r^(a+b)) : ℂ) • (x*y) := by
  rw [smul_mul_assoc, mul_smul_comm, smul_smul, Real.rpow_add hr, Complex.ofReal_mul]

def SeparatedSite.scaledM (x y : SeparatedSite Q P T) (v : ℂ) (r : ℝ) : R :=
  ((↑(r^(3:ℝ)) : ℂ) • x.b) * ((↑(r^(2:ℝ)) : ℂ) • (y.center v).s) -
  ((↑(r^(2:ℝ)) : ℂ) • (x.center v).s) * ((↑(r^(3:ℝ)) : ℂ) • y.b) +
  (((↑(r^((5:ℝ)/2)) : ℂ) • x.e) * ((↑(r^((5:ℝ)/2)) : ℂ) • y.a) +
   ((↑(r^((5:ℝ)/2)) : ℂ) • x.a) * ((↑(r^((5:ℝ)/2)) : ℂ) • y.e))

def SeparatedSite.scaledW (x y : SeparatedSite Q P T) (v : ℂ) (r : ℝ) : R :=
  ((↑(r^((5:ℝ)/2)) : ℂ) • x.a) * ((↑(r^(2:ℝ)) : ℂ) • (y.center v).s) +
  ((↑(r^(2:ℝ)) : ℂ) • (x.center v).s) * ((↑(r^((5:ℝ)/2)) : ℂ) • y.a)

theorem SeparatedSite.exact_scale (x y : SeparatedSite Q P T) (hr : 0 < r) :
    x.scaledM y v r = (↑(r^(5:ℝ)) : ℂ) • x.M y v := by
  simp only [scaledM,scaled_product _ _ hr,M,smul_add,smul_sub]
  norm_num

theorem SeparatedSite.far_scale (x y : SeparatedSite Q P T) (hr : 0 < r) :
    x.scaledW y v r = (↑(r^((9:ℝ)/2)) : ℂ) • x.W y v := by
  simp only [scaledW,scaled_product _ _ hr,W,U,center,smul_add]
  norm_num

variable {V E H : Type} [NormedAddCommGroup V] [NormedSpace ℝ V]
  [NormedAddCommGroup E] [NormedSpace ℂ E] [NormedAddCommGroup H] [NormedSpace ℂ H]
  {p q : E →L[ℂ] H} (A : SmearedPair R V v p q)

def SmearedPair.scaledM (t : ℝ) : E :=
  (1/2:ℂ) • A.lift ((A.x (halfDistance t)).scaledM (A.y (-halfDistance t)) v (exp t))

def SmearedPair.scaledW (t : ℝ) : H :=
  A.read ((A.x (halfDistance t)).scaledW (A.y (-halfDistance t)) v (exp t))

theorem SmearedPair.exact_scale (t : ℝ) :
    A.scaledM t = (↑(exp t ^ (4:ℝ)) : ℂ) • A.M t := by
  rw [scaledM,SeparatedSite.exact_scale _ _ (exp_pos t), map_smul,
    SmearedPair.M,smul_smul,smul_smul]
  congr 1
  rw [show (5:ℝ) = 4+1 by norm_num, Real.rpow_add (exp_pos t),Real.rpow_one,
    halfDistance]
  push_cast
  ring

theorem SmearedPair.far_scale (t : ℝ) :
    A.scaledW t = (↑(exp t ^ ((9:ℝ)/2)) : ℂ) • A.W t := by
  rw [scaledW,SeparatedSite.far_scale _ _ (exp_pos t),map_smul,SmearedPair.W]

#print axioms XuGap.scaled_product
#print axioms XuGap.SeparatedSite.exact_scale
#print axioms XuGap.SeparatedSite.far_scale
#print axioms XuGap.SmearedPair.exact_scale
#print axioms XuGap.SmearedPair.far_scale

end XuGap
