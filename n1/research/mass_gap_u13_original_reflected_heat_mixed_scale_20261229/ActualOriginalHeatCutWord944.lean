import XuGap.ActualOriginalHeatCutBudget944
import XuGap.NativeOriginalFullHeatRestore947

/-! Register the direct physical heat cut budget with the exact original
full compact observation, taking the same ordered line-pair and point
coefficient. Output is the literal B1/U13 hWord, not a new fitted read. -/
noncomputable section
open MeasureTheory Filter Topology Set
open scoped ComplexConjugate InnerProductSpace
namespace XuGap.NativeSchwartz
set_option maxHeartbeats 1200000
variable {V τ H Λ ι:Type} [AddCommGroup V] [Module ℂ V]
    [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    [Group Λ] [TopologicalSpace Λ] {J:JointSpectrum H}
    {Z:ContinuumSector J Λ ι} {F:PointMultiplet Z.fields.susy V τ}
    (C:MultipletChart Z F) {x y:Spatial}
    (h:x≠y) (a b k:V) {t δ N A B:ℝ} (ht:0≤t)
    (hA:0≤A) (hB:0≤B) {m p:ℕ} (hb:6*(N+δ)≤(p:ℝ))

def originalHeatResidual944 (C:MultipletChart Z F) (x y:Spatial)
    (a b k:V) (t:ℝ) (c:ℝ) : H→L[ℂ]H :=
  C.linePair physicalUnit x y a b (Real.exp (-t)) c - C.full k c

include h in
theorem originalHeatResidualCoherent944 :
    CoherentSlice J physicalUnit (originalHeatResidual944 C x y a b k t) := by
  have hs : Real.exp (-t) • x ≠ Real.exp (-t) • y :=
    fun eq => h ((smul_right_injective _ (ne_of_gt (Real.exp_pos (-t)))) eq)
  have ha : CoherentSlice J physicalUnit
      (fun e => C.linePair physicalUnit x y a b (Real.exp (-t)) e) :=
    originalEnergy_chart_pair_coherent C physicalUnit hs a b
  intro e f he hf
  have hp := ha he hf
  have hq := C.full_coherent k he hf
  simp only [originalHeatResidual944,compressed,mul_sub,sub_mul]
  simp only [compressed] at hp hq
  rw [hp,hq]

local notation "R₀" => originalHeatResidual944 C x y a b k t
local notation "Q" K => J.read (nativeHeatTimeSymbol944 (1/K)) * R₀ K * J.read (nativeHeatTimeSymbol944 (1/K))
include h ht hA hB hb in
theorem originalHeatCutWord944
    (low:∀ K:ℝ,1≤K→K≤Real.exp (t/6)→‖Q K‖≤A*Real.exp (-δ*t)*K^m)
    (crude:∀ K:ℝ,1≤K→‖Q K‖≤B*Real.exp (N*t)*K^m) :
    let Bnd:=Real.exp 1*(A+B)*Real.exp 1*
      (1+2*(2:ℝ)^(m+p)*∑' i:ℕ,1/(1+(i:ℝ))^2)
    ∃ D:H→L[ℂ]H, ‖D‖≤Bnd*Real.exp (-δ*t) ∧
      (∀ c,0<c→J.restore (m+p+2) D c=R₀ c) ∧
      ∀ u v:H,
        Tendsto (fun j=>fullLineObservation C h a b t (J.buffered u) (J.buffered v) j-
          C.point k (J.buffered u) (J.buffered v)) atTop
          (𝓝 ⟪weightedBuffer J (m+p+2) u,D (weightedBuffer J (m+p+2) v)⟫_ℂ) := by
  obtain ⟨D,hD,hR,hNorm⟩ := nativeHeatCutRealizeDecay944 J
    (originalHeatResidualCoherent944 C h a b k (t:=t)) ht hA hB hb low crude
  refine ⟨D,hNorm,hR,fun u v=>?_⟩
  have hHeat:=heat_restore hR u v
  rw [heat_entry] at hHeat
  obtain ⟨hObs,hCut⟩:=full_line_read_limits C h a b t (J.buffered u) (J.buffered v)
  have hPoint:=original_full_point_limit C k (J.buffered u) (J.buffered v)
  have hLim:=hCut.sub hPoint
  have e:=tendsto_nhds_unique hLim (by
    simpa only [originalHeatResidual944,ContinuousLinearMap.sub_apply,inner_sub_right,
      JointSpectrum.buffered] using hHeat)
  rw [←e]
  exact hObs.sub tendsto_const_nhds

#print axioms XuGap.NativeSchwartz.originalHeatResidualCoherent944
#print axioms XuGap.NativeSchwartz.originalHeatCutWord944
end XuGap.NativeSchwartz
