import EdgeUnitary

/-!
# Affine lifted offsets in the counting Hilbert space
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

def affineField (v : Fields n) (W : Fin 4 → Fields n) (z : Index) :=
  v + ∑ i, (winding z i:ℂ) • W i

def affineOffset (m : ℕ) (v : Fields n) (W : Fin 4 → Fields n) (z : Index) : Fields n :=
  asSite.symm fun x => multiplier m z (affineField v W z x)

def affineDirac (W : Fin 4 → Fields n) : Fields n :=
  asSite.symm fun x => asSite.symm fun j => (1/2:ℂ) • physicalSlash j (fun i => W i x)

omit [NeZero n] in
theorem affine_color (v : Fields n) (W : Fin 4 → Fields n) (x : Site n) (j : Fin 3) (z : Index) :
    readColor j (affineField v W z x) =
      readColor j (v x) + ∑ i, (z i:ℂ) • magneticRow j (fun k => W k x) i := by
  rw [affineField,PiLp.add_apply,map_add]
  congr 1
  have e := map_sum (PiLp.proj (𝕜:=ℂ) 2 (fun _ : Site n => Fiber) x)
    (fun i => (winding z i:ℂ) • W i) univ
  change (∑ i, (winding z i:ℂ) • W i : Fields n) x = ∑ i, ((winding z i:ℂ) • W i) x at e
  rw [e,map_sum]
  apply sum_congr rfl
  intro i _
  rw [PiLp.smul_apply,map_smul,reflected_entry,magneticRow]
  split <;> simp

omit [NeZero n] in
theorem affine_read (m : ℕ) (v : Fields n) (W : Fin 4 → Fields n) (x : Site n) (j : Fin 3) :
    HasSum (fun z => affineOffset m v W z x j) (affineDirac W x j) := by
  have a := affine_sum m (readColor j (v x)) (magneticRow j (fun k => W k x)) 1
  simp only [one_smul] at a
  have b := toSpin.toContinuousLinearMap.hasSum a
  change HasSum (fun z => toSpin (KOp m z (readColor j (v x) +
    ∑ i, (z i:ℂ) • magneticRow j (fun k => W k x) i))) (toSpin ((1/2:ℂ) • _)) at b
  simp only [←affine_color] at b
  rw [map_smul,frame_derivative] at b
  exact b

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.affine_color
#print axioms XuGap.MagneticGrid.affine_read
