import CommonMixed

/-!
# Universal finite sampling before the choice of a sector
-/
noncomputable section
open MeasureTheory Filter Topology Set
open scoped InnerProductSpace ComplexConjugate
namespace XuGap
namespace EnergyUnits

set_option maxHeartbeats 1900000
set_option synthInstance.maxHeartbeats 200000
set_option maxRecDepth 5400

attribute [local instance] CommonPoint.add CommonPoint.modC CommonPoint.norm
  CommonPoint.inner CommonPoint.complete CommonPoint.group CommonPoint.top

open Compose UniformGradient
open Continuum (PointFamily Motion Generators Sector Charges hookTests)

variable {V τ : Type} [AddCommGroup V] [Module ℂ V]
    {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    {L ι : Type} [Group L] [TopologicalSpace L] {J : JointSpectrum H}
    {Z₀ : ContinuumSector J L ι} {F : PointMultiplet Z₀.fields.susy V τ}
    {C : MultipletChart Z₀ F} {Ω : H} {one : V}
    {p : Bool} {X Y : ℝ → ℝ → Op H} {a : ℝ}

theorem common_column (i : Fin 4) :
    clusterFinite (fun z (x : CommonPoint) => x.column i z) := by
  fin_cases i
  · exact common_scalar
  · exact common_current (fun u : clusterParameter => components (bar u.1.val))
  · exact common_oneform (fun u : clusterParameter => u.2.val) (fun u => components u.1.val)
  exact common_primitive (fun u : clusterParameter => components (bar u.1.val))
    (fun u => components (perp u.1.val)) (fun u => u.2.val)

structure CommonDirections where
  n : Fin 4 → ℕ
  f : ∀ i, Fin (n i) → clusterParameter
  span : ∀ i u, ∃ c : Fin (n i) → ℂ, ∀ x : CommonPoint,
    (∑ j, c j • x.column i (f i j)) = x.column i u

theorem common_directions : Nonempty CommonDirections := by
  choose n f hf using fun i => (common_column i).choose
  refine ⟨n,f,fun i u => ?_⟩
  obtain ⟨c,hc⟩ := hf i u
  refine ⟨c,fun x => ?_⟩
  simpa only [Finset.sum_apply,Pi.smul_apply] using congrFun hc x

theorem CommonDirections.spans (d : CommonDirections)
    (F : PointMultiplet Z₀.fields.susy V τ) (R : SpinSlots 1 5 →ₗ[ℂ] V)
    (φ one : V) (v : ℂ) : clusterSpans F R φ one v d.n d.f := by
  intro i u
  obtain ⟨c,hc⟩ := d.span i u
  let x : CommonPoint :=
    { V := V, H := H, L := L, ι := ι, τ := τ, spec := J, sector := Z₀
      fields := F, tensor := R, scalar := φ, unit := one, mean := v }
  exact ⟨c,hc x⟩

theorem CommonDirections.finite (d : CommonDirections) : Finite (clusterIndex d.n) := by
  classical
  infer_instance

#print axioms XuGap.EnergyUnits.common_column
#print axioms XuGap.EnergyUnits.common_directions
#print axioms XuGap.EnergyUnits.CommonDirections.spans
#print axioms XuGap.EnergyUnits.CommonDirections.finite

end EnergyUnits
end XuGap
