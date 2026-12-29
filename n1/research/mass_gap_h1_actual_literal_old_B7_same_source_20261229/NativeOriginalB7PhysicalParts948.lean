import XuGap.NativeOriginalB7PhysicalRead948
import XuGap.NativeOriginalB7ReferencePointContent947
import XuGap.NativeOriginalB7RotationShell947
import D4Bridge.AnnularSpin

noncomputable section
open MeasureTheory Filter Topology Set
open scoped SchwartzMap InnerProductSpace FourierTransform ComplexConjugate Classical
namespace XuGap.NativeSchwartz
set_option maxHeartbeats 2000000
set_option synthInstance.maxHeartbeats 250000
open NativeOriginalB7PhysicalAnnulus947 NativeOriginalB7ShellQuotient947
variable {V τ H Λ ι I : Type} [AddCommGroup V] [Module ℂ V]
    [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    [Group Λ] [TopologicalSpace Λ] {J : JointSpectrum H}
    {Z : ContinuumSector J Λ ι} (F : PointMultiplet Z.fields.susy V τ)
    (A₀ : SiteData I V)
variable (s : ℕ → ℝ)
variable (pos : ∀ n,0<s n)
local notation "r" => fun n => (s n : ℂ)

theorem shapeSpinParts
    (d : A₀.positionLaw (fun j => F.vectorEnd (euclidAxis j)))
    (k : I) (r₀ : ℝ) (a : siteFits A₀ k r₀)
    (h : AnnularShape) (v y : V) (i j : Fin 2) :
    (r₀:ℂ) * shapeReading A₀ k r₀ y h (F.deriv i j v) =
      -shapeReading A₀ k r₀ y (annularD i j h) v := by
  rw [← real_spin_read F i j, ← wick_axes]
  have e := fun l : Fin 4 => integral_axis d a h v y l
  unfold testPauli pauliEntry
  split_ifs <;>
    simp only [LinearMap.add_apply,LinearMap.sub_apply,LinearMap.smul_apply,LinearMap.neg_apply,
      map_add,map_sub,map_smul,smul_eq_mul,mul_add,mul_sub,
      mul_left_comm (r₀:ℂ) Complex.I,e] <;> try ring
  · change -shapeReading A₀ k r₀ y (wickAxis 0 h) v +
      shapeReading A₀ k r₀ y (wickAxis 3 h) v =
      -shapeReading A₀ k r₀ y (wickAxis 0 h - wickAxis 3 h) v
    have hh := congrArg (fun L : V →ₗ[ℂ] ℂ => L v)
      (map_sub (shapeReading A₀ k r₀ y) (wickAxis 0 h) (wickAxis 3 h))
    change shapeReading A₀ k r₀ y (wickAxis 0 h - wickAxis 3 h) v =
      shapeReading A₀ k r₀ y (wickAxis 0 h) v - shapeReading A₀ k r₀ y (wickAxis 3 h) v at hh
    rw [hh]
    ring
  · change -shapeReading A₀ k r₀ y (wickAxis 1 h) v +
      Complex.I * shapeReading A₀ k r₀ y (wickAxis 2 h) v =
      -shapeReading A₀ k r₀ y (wickAxis 1 h - Complex.I • wickAxis 2 h) v
    have hh := congrArg (fun L : V →ₗ[ℂ] ℂ => L v)
      (map_sub (shapeReading A₀ k r₀ y) (wickAxis 1 h) (Complex.I • wickAxis 2 h))
    have hs := congrArg (fun L : V →ₗ[ℂ] ℂ => L v)
      (map_smul (shapeReading A₀ k r₀ y) Complex.I (wickAxis 2 h))
    change shapeReading A₀ k r₀ y (wickAxis 1 h - Complex.I • wickAxis 2 h) v =
      shapeReading A₀ k r₀ y (wickAxis 1 h) v - shapeReading A₀ k r₀ y (Complex.I • wickAxis 2 h) v at hh
    change shapeReading A₀ k r₀ y (Complex.I • wickAxis 2 h) v =
      Complex.I * shapeReading A₀ k r₀ y (wickAxis 2 h) v at hs
    rw [hh,hs]
    ring

def physicalFamilyRotationTests :=
  physicalRotationTests r annularCartan (fun n => Complex.ofReal_ne_zero.mpr (pos n).ne')

theorem nativePhysicalRead_spin_parts
    (d : A₀.positionLaw (fun j => F.vectorEnd (euclidAxis j)))
    (n : ℕ) (h : PhysicalShapeFamily s) (v y : V) (k : I) (i j : Fin 2) :
    nativePhysicalRead A₀ s n h (F.deriv i j v) y k =
      -nativePhysicalRead A₀ s n
        (familyEnd r (fun n => Complex.ofReal_ne_zero.mpr (pos n).ne') (-1)
          (annularD i j) h) v y k := by
  simp only [nativePhysicalRead_apply,annular_read,familyEnd_read,zpow_neg_one,map_smul,
    LinearMap.smul_apply,Pi.smul_apply,smul_eq_mul,annular_read]
  by_cases a : siteFits A₀ k (s n)
  · have e := shapeSpinParts F A₀ d k (s n) a (h.val n) v y i j
    have hn : (s n : ℂ) ≠ 0 := Complex.ofReal_ne_zero.mpr (pos n).ne'
    calc
      _ = (s n : ℂ)^4 * ((s n : ℂ)⁻¹ * ((s n : ℂ) * shapeReading A₀ k (s n) y (h.val n) (F.deriv i j v))) := by
        rw [inv_mul_cancel_left₀ hn]
      _ = _ := by rw [e]; ring
  · simp [shapeReading,a]

theorem nativePhysicalRead_ibp
    (d : A₀.positionLaw (fun j => F.vectorEnd (euclidAxis j)))
    (n : ℕ) (b : Bool) (i : Fin 2) (h : PhysicalShapeFamily s) (v : V) :
    nativePhysicalRead A₀ s n h (shellFieldDeriv F.fields b i v) =
      -nativePhysicalRead A₀ s n (familyEnd r (fun n => Complex.ofReal_ne_zero.mpr (pos n).ne') (-1)
          (annularD i (if b then 1 else 0)) h) v := by
  ext y k
  cases b <;> simp only [shellFieldDeriv,if_false,if_true,
    
    LinearMap.neg_apply,Pi.neg_apply]
  · exact nativePhysicalRead_spin_parts F A₀ s pos d n h v y k i 0
  · exact nativePhysicalRead_spin_parts F A₀ s pos d n h v y k i 1

#print axioms XuGap.NativeSchwartz.shapeSpinParts
#print axioms XuGap.NativeSchwartz.physicalFamilyRotationTests
#print axioms XuGap.NativeSchwartz.nativePhysicalRead_spin_parts
#print axioms XuGap.NativeSchwartz.nativePhysicalRead_ibp
end XuGap.NativeSchwartz
