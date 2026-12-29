import ScatterSelection

/-!
# Identification of every separated product with its actual microscopic reading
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
open MeasureTheory Filter Topology
open XuGap.ActualFiniteSU2OverlapU01 (SU2 Mat2 fundamental traceReal collar cutoffBump gaugeHaar
  linkMeasure plaquetteWeight)
open XuGap.ActualU1GaugeAdmissionU01 (fund_mul fund_inv fund_unitaryL fund_norm_one fundamental_chord_sq)
open XuGap.NativePTransitions947 (Mat)
open TopologicalSpace
open scoped CompactlySupported
variable {n : ℕ} [NeZero n] {β C : ℝ} {A : Config n}
open XuGap.ActualFiniteSU2OverlapU01 (Link)
variable {M : ℕ} {ρ : ℝ} {U : Config n}
variable {S : MagneticScales} {b : Micro S} {p : PatchChoice}
local instance (S : MagneticScales) : NeZero S.n := ⟨S.hn.ne'⟩
local instance (a : Micro S) : NeZero a.side := ⟨(micro_side a).ne'⟩
local instance (n : ℕ) : IsProbabilityMeasure (linkMeasure n) := by unfold linkMeasure; infer_instance
open XuGap.MagneticMixedDerivatives947 (MagCoord)
variable {f g : MagCoord → ℝ} {K : ℕ}
variable {h : C(UnitBox,ℝ)} {r : ℝ}
variable {Y : Boxes S} {l : ℕ → ℕ}
variable {I : Type*} {w : I → C(UnitBox,ℝ)} {a : ∀ i, 0 ≤ w i}
variable (L : CutLimits Y l a) (i : I) (m : ℕ)
variable {χ : MagCoord → ℝ}
open scoped ContDiff

def profileSupport (f g : MagCoord → ℝ) : Set PairBox :=
  {z | z.1.val ∈ tsupport f ∧ z.2.val ∈ tsupport g}

theorem closed_profiles (f g : MagCoord → ℝ) : IsCompact (profileSupport f g) :=
  IsClosed.isCompact ((isClosed_tsupport _).prod (isClosed_tsupport _)
    |>.preimage ((continuous_subtype_val.comp continuous_fst).prodMk
      (continuous_subtype_val.comp continuous_snd)))

theorem profile_radius (e : tsupport f ×ˢ tsupport g ⊆ offPeriods) :
    ∃ m, ∀ z : PairBox, f z.1.val * g z.2.val ≠ 0 → cutRadius m < pairDistance z := by
  have t (z : PairBox) (u : f z.1.val * g z.2.val ≠ 0) : z ∈ profileSupport f g :=
    ⟨subset_tsupport f (left_ne_zero_of_mul u),subset_tsupport g (right_ne_zero_of_mul u)⟩
  by_cases p : (profileSupport f g).Nonempty
  · obtain ⟨z,b,r⟩ := (closed_profiles f g).exists_isMinOn p distance_continuous.continuousOn
    have a : 0 < pairDistance z := (distance_positive _).mpr (e b)
    obtain ⟨m,w⟩ := cut_radius_small a
    exact ⟨m,fun y u => w.trans_le (r (t y u))⟩
  exact ⟨0,fun z u => False.elim (p ⟨z,t z u⟩)⟩

def readsWindow (χ : MagCoord → ℝ) (h : C(UnitBox,ℝ)) := ∀ z : UnitBox, χ z.val = h z

theorem cut_product (t : Even b.side) (k : readsWindow χ h) (u : Continuous f) (v : Continuous g)
    (s : ∀ z : PairBox, f z.1.val * g z.2.val ≠ 0 → r < pairDistance z) :
    normalizedMass b (χ*f) (χ*g) =
      ((cutRead b h r (pairedTest u v) : ℝ) : ℂ) := by
  rw [source_cells t,cut_read_eval,div_mul_eq_mul_div]
  apply congrArg (fun x : ℝ => ((b.mass^2 * x / b.vac.integral : ℝ) : ℂ))
  apply congrArg (cellSum b)
  funext j l
  let z := (location j, location l)
  change χ z.1.val * f z.1.val * (χ z.2.val * g z.2.val) =
    sliceWindow h r z * (f z.1.val * g z.2.val)
  rw [k,k,show h z.1 * f z.1.val * (h z.2 * g z.2.val) =
      h z.1 * h z.2 * (f z.1.val * g z.2.val) by ring]
  rcases eq_or_ne (f z.1.val * g z.2.val) 0 with c|c
  · rw [c,mul_zero,mul_zero]
  rw [sliceWindow,sliceValue,if_pos (s z c),one_mul]

theorem cut_product_le (t : Even b.side) (k : readsWindow χ h) (p : 0 ≤ h) (r : ℝ)
    (u : Continuous f) (v : Continuous g) (y : 0 ≤ f) (z : 0 ≤ g) :
    cutRead b h r (pairedTest u v) ≤ (normalizedMass b (χ*f) (χ*g)).re := by
  rw [source_cells t,Complex.ofReal_re,cut_read_eval,div_mul_eq_mul_div]
  apply div_le_div_of_nonneg_right _ (vac_nonneg _)
  apply mul_le_mul_of_nonneg_left _ (sq_nonneg _)
  refine sum_le_sum fun j _ => sum_le_sum fun l _ => mul_le_mul_of_nonneg_right ?_ (cell_positive _ _ _)
  let x := (location j,location l)
  change sliceWindow h r x * (f x.1.val*g x.2.val) ≤
    χ x.1.val * f x.1.val * (χ x.2.val * g x.2.val)
  rw [k,k,show h x.1 * f x.1.val * (h x.2 * g x.2.val) =
      h x.1 * h x.2 * (f x.1.val * g x.2.val) by ring]
  exact mul_le_mul_of_nonneg_right
    (mul_le_of_le_one_left (mul_nonneg (p _) (p _)) (slice_bounds _ _).2)
    (mul_nonneg (y _) (z _))

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.closed_profiles
#print axioms XuGap.MagneticGrid.profile_radius
#print axioms XuGap.MagneticGrid.cut_product
#print axioms XuGap.MagneticGrid.cut_product_le
