import D4Bridge.AnnularMeasurement
import XuGap.NativeOriginalB7PhysicalAnnulus947

noncomputable section
open MeasureTheory Filter Topology Set
open scoped InnerProductSpace ComplexConjugate Classical
namespace XuGap.NativeSchwartz
open NativeOriginalB7PhysicalAnnulus947
variable {I V : Type} [AddCommGroup V] [Module ℂ V]
  (A₀ : SiteData I V) (s : ℕ → ℝ)

abbrev PhysicalShapeFamily (s : ℕ → ℝ) :=
  familySpace (E:=AnnularShape) (fun n => (s n : ℂ))

theorem shapeReading_add_center (i : I) (r : ℝ) (h : AnnularShape) (v y z : V) :
    shapeReading A₀ i r (y+z) h v =
      shapeReading A₀ i r y h v + shapeReading A₀ i r z h v := by
  by_cases a : siteFits A₀ i r
  · rw [shape_read a,shape_read a,shape_read a]
    simp only [siteResponse,map_add,mul_add]
    exact integral_add (shape_integrable h.property (response_diff a v y))
      (shape_integrable h.property (response_diff a v z))
  · simp [shapeReading,a]

theorem shapeReading_smul_center (i : I) (r : ℝ) (h : AnnularShape) (v y : V) (c : ℂ) :
    shapeReading A₀ i r (c • y) h v = c * shapeReading A₀ i r y h v := by
  by_cases a : siteFits A₀ i r
  · rw [shape_read a,shape_read a]
    simp only [siteResponse,map_smul,smul_eq_mul]
    simp_rw [mul_left_comm (h.val.val _) c]
    exact integral_const_mul _ _
  · simp [shapeReading,a]

/-- The old radius-family reader uses the actual annular position and
same exterior spectator. Its (s n)^4 is the physical four-volume. -/
def nativePhysicalRead (n : ℕ) :
    PhysicalShapeFamily s →ₗ[ℂ] V →ₗ[ℂ] V →ₗ[ℂ] I → ℂ where
  toFun h := LinearMap.mk₂ ℂ
    (fun v y i => annularMeasurement A₀ s y (h.val n) v n i)
    (by intros; funext i; simp)
    (by intros; funext i; simp)
    (by
      intro v y z
      funext i
      simp only [annular_read,Pi.add_apply,shapeReading_add_center,mul_add])
    (by
      intro c v y
      funext i
      simp only [annular_read,Pi.smul_apply,smul_eq_mul,shapeReading_smul_center]
      ring)
  map_add' h k := by ext v y i; simp [LinearMap.mk₂_apply]
  map_smul' c h := by ext v y i; simp [LinearMap.mk₂_apply]

theorem nativePhysicalRead_apply (n : ℕ) (h : PhysicalShapeFamily s) (v y : V) (i : I) :
    nativePhysicalRead A₀ s n h v y i =
      annularMeasurement A₀ s y (h.val n) v n i := rfl

variable {P₀ : Separated I V} {q p : Module.End ℂ V}
theorem nativePhysicalRead_ward (W : SiteWard P₀ A₀ q p)
    (pos : ∀ n,0<s n) (hs : Tendsto s atTop (𝓝 0))
    (h : PhysicalShapeFamily s) (v y : V) (i : I) :
    ∀ᶠ n in atTop,
      nativePhysicalRead A₀ s n h (q v) y i +
      nativePhysicalRead A₀ s n h (p v) (q y) i =
      nativePhysicalRead A₀ s n h v y (W.move i) := by
  filter_upwards [fits_eventually A₀ i pos hs, fits_eventually A₀ (W.move i) pos hs] with n a b
  simp only [nativePhysicalRead_apply,annular_read,shape_read a,shape_read b]
  rw [← mul_add, ← integral_add (shape_integrable (h.val n).property (response_diff a (q v) y))
    (shape_integrable (h.val n).property (response_diff a (p v) (q y)))]
  congr 1
  refine integral_congr_ae (Eventually.of_forall fun x => ?_)
  by_cases hx : onAnnulus x
  · simp only [siteResponse,W.two i _ (annular_separated a hx) (annular_separated b hx),mul_add]
  · simp only [(shape_absent (h.val n).property hx).eq_of_nhds,zero_mul,add_zero]

#print axioms XuGap.NativeSchwartz.nativePhysicalRead
#print axioms XuGap.NativeSchwartz.nativePhysicalRead_apply
#print axioms XuGap.NativeSchwartz.nativePhysicalRead_ward
end XuGap.NativeSchwartz
