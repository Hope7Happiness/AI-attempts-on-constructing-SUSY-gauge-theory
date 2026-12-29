import TileTaylor

/-!
# Common estimates for the four true modes on every permitted graph
-/
noncomputable section
namespace XuGap.MagneticGrid
open scoped InnerProductSpace BigOperators
set_option maxHeartbeats 1200000
set_option maxRecDepth 4000

open Finset
open XuGap.ActualFiniteSU2OverlapU01 (Config Site Op Slot SU2 advance coord)
open XuGap.ActualMagneticSignedPaths (Step stepVector opposite stepVector_opposite opposite_opposite)
open XuGap.ActualNativeTorusWeight (torusShift torusShift_add torusShift_zero)
open XuGap.ActualNativeSpinColorLift
open XuGap.ActualMagneticPathTransport (displacement)
open XuGap.ActualNativeFinitePath (gridPath)
open XuGap.ActualNativeHaarWeights (Index indexLength)
open XuGap.MagneticSpin947 (Spin)
open XuGap.ActualNativeBandKernel (KOp KOp_weighted_summable KOp_weighted_uniform)
variable {n : ℕ} [NeZero n] {A : Config n} {δ D B C r : ℝ} {u v : Fields n}
open XuGap.NativePTransitions947 (Vec)
open XuGap.MagneticMixedDerivatives947 (e)
variable {m : ℕ} [NeZero m] {ε : ℝ}
open Module Submodule
variable {s : Selection} {K : ℕ} {F : Op n} {G : Op (n*m)}

structure ColumnControl (s : Selection) (B : ℝ) (F : Op n) : Prop where
  late : 8 ≤ n
  price : 0 ≤ B
  graph : ∃ k : ℕ, moved F s.ε k B
  kernel : LinearMap.ker (bandDirac F) = missing F
  four : finrank ℂ (missing F) = 4
  pair : ∀ u ∈ missing F, gridJ physicalJ u ∈ missing F
  reduced : ∀ u ∈ (missing F)ᗮ, s.ε/(192*n)*‖u‖ ≤ ‖bandDirac F u‖

theorem control_band (s : Selection) (g : ready s B n K) (d : Band A B)
    (q : A ∈ patch (reference s.ε n) ((n:ℝ)⁻¹^4)) :
    ColumnControl s |2*B+s.D| d.F := by
  obtain ⟨a,b,_⟩ := dirac_estimates s g d q
  exact ⟨by have := g.2.2.2.2.2.2.1;omega, abs_nonneg _,
    ⟨d.width,band_moved d s.hD.le s.words q⟩,a,
    (native_pair s g d q).2.2.1,fun _ hu => graph_partner d hu,b⟩

theorem control_word (z : ColumnControl s B F) (a : v ∈ missing F) :
    ∃ k : ℕ, ‖word k (seam (reference s.ε n)) (asSite v)‖ ≤ B*(n:ℝ)⁻¹^2*‖v‖ := by
  obtain ⟨k,h⟩ := z.graph
  have x : bandDirac F v = 0 := LinearMap.mem_ker.mp (by rw [z.kernel]; exact a)
  have b := h v
  rw [x,zero_sub,norm_neg] at b
  exact ⟨k,b⟩

theorem control_distance (z : ColumnControl s B F) (v : Fields n) :
    ‖v-((missing F).orthogonalProjection v : Fields n)‖ ≤
      (192/s.ε)*(n:ℝ)*‖bandDirac F v‖ := by
  have a := z.reduced _ ((missing F).sub_orthogonalProjection_mem_orthogonal v)
  have x : bandDirac F ((missing F).orthogonalProjection v) = 0 :=
    LinearMap.mem_ker.mp (by rw [z.kernel];exact ((missing F).orthogonalProjection v).property)
  rw [map_sub,x,sub_zero] at a
  have p := s.shift.1
  have hn : (0:ℝ)<n := by exact_mod_cast NeZero.pos n
  have b := (le_div_iff₀' (by positivity : 0 < s.ε/(192*n))).mpr a
  exact b.trans_eq (by field_simp;ring)

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.control_band
#print axioms XuGap.MagneticGrid.control_word
#print axioms XuGap.MagneticGrid.control_distance
