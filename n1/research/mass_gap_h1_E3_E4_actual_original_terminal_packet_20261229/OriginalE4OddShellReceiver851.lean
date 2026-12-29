import XuGap.ActualNativePhysicalPointDecayFromAllShells
import XuGap.NativeOriginalE4Terminal948
import XuGap.NativeOriginalE4OddForward948

/-! Apply the actual native all-shell detector to the conjugate label.
The forward strict vacuum is the original odd curl's vacuum, not a
separate selected physical field. -/
noncomputable section
open Filter Topology Set
open scoped InnerProductSpace ComplexConjugate
namespace XuGap.NativeSchwartz
open ActualUltraPreHilbert
set_option maxHeartbeats 1200000

variable {V τ : Type} [AddCommGroup V] [Module ℂ V]
    {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    {Λ ι : Type} [Group Λ] [TopologicalSpace Λ] {J : JointSpectrum H}
    {Z : ContinuumSector J Λ ι} {F : PointMultiplet Z.fields.susy V τ}
    (C : MultipletChart Z F)

theorem originalE4PhysicalConjugate851 (i : ι) (E : ℝ) (x : Momentum) :
    physicalPoint (Z.fields.form (Z.fields.conjugate i)) E x =
      (physicalPoint (Z.fields.form i) E x).adjoint := by
  apply ContinuousLinearMap.ext
  intro v
  apply ext_inner_left ℂ
  intro u
  rw [ContinuousLinearMap.adjoint_inner_right,physicalPoint_element,Z.fields.adjoint,
    ← physicalPoint_element]
  exact inner_conj_symm _ _

variable (w : WardLocality Z.fields) (seed : ShortSeed (1/16))
variable {x : V} (hx : ∀ f, F.smear f false x = 0)
variable {B₀ : ℝ} (hB₀ : 0≤B₀)
  (hGrowth : ∀ E:ℝ, 0<E → E≤1/8 → ‖C.full x E‖≤B₀*E^((9:ℝ)/2))
  (hVac : Tendsto (fun E:ℝ=>‖C.full x E Z.fields.vacuum‖/E^((9:ℝ)/2))
      (𝓝[>] 0) (𝓝 0))

include w seed hx hB₀ hGrowth hVac in
theorem originalE4OddDecayFromAllShells851
    (hStrong : ∀ (e:ℕ→ℝ), (∀ n,0<e n) → (∀ n,e n≤1) → Tendsto e atTop (𝓝 0) →
      ∀ U:Ultrafilter ℕ, (U:Filter ℕ)≤atTop →
      ∀ (f:SpaceTest) (η:ℝ), 0<η → η≤1 → NativeSchwartz.LocalTest η f →
      ∀ r:ℕ,
      ActualRawLinearShell J U e
        (actualOriginalTimeReadFamily Z e (Z.fields.conjugate (C.label true x)) f
          (fun n=>↑((e n)^(-((9:ℝ)/2)))) r) ∧
      ActualRawLinearShell J U e
        (actualOriginalTimeReadFamily Z e (Z.fields.conjugate (Z.fields.conjugate (C.label true x)))
          (actualConjugateSpaceTest f) (fun n=>↑((e n)^(-((9:ℝ)/2)))) r)) :
    nativeE4CurlDecay C x := by
  let i := C.label true x
  have hlabel : C.full x = originOp (Z.fields.form i) := nativeE4OddLabel C hx
  have hG (E:ℝ) (he:0<E) (hu:E≤1/8) :
      ‖physicalPoint (Z.fields.form i) E 0‖≤B₀*E^((9:ℝ)/2) := by
    have h:=hGrowth E he hu
    rw [hlabel] at h
    exact h
  have hF (E:ℝ) (he:0<E) (hu:E≤1/8) :
      ‖physicalPoint (Z.fields.form (Z.fields.conjugate i)) E 0‖≤B₀*E^((9:ℝ)/2) := by
    rw [originalE4PhysicalConjugate851 (Z := Z) i E 0,ContinuousLinearMap.adjoint.norm_map]
    exact hG E he hu
  have hv : Tendsto
      (fun E:ℝ=>‖physicalPoint (Z.fields.form (Z.fields.conjugate (Z.fields.conjugate i))) E 0 Z.fields.vacuum‖/
        E^((9:ℝ)/2)) (𝓝[>] 0) (𝓝 0) := by
    rw [Z.fields.involutive i]
    rw [hlabel] at hVac
    exact hVac
  have hg (E:ℝ) (he:0<E) (hu:E≤1/8) :
      ‖physicalPoint (Z.fields.form (Z.fields.conjugate (Z.fields.conjugate i))) E 0‖≤B₀*E^((9:ℝ)/2) := by
    rw [Z.fields.involutive i]
    exact hG E he hu
  have h := actualNativePhysicalPoint_decayFromAllShells Z (Z.fields.conjugate i) w
    ((9:ℝ)/2) (by norm_num) 5 (by norm_num) hB₀ hB₀ hF hg hv seed hStrong
  unfold nativeE4CurlDecay
  rw [hlabel]
  refine h.congr' (Eventually.of_forall fun E=>?_ )
  simp only [originalE4PhysicalConjugate851 (Z := Z) i E 0,ContinuousLinearMap.adjoint.norm_map,originOp]

#print axioms XuGap.NativeSchwartz.originalE4PhysicalConjugate851
#print axioms XuGap.NativeSchwartz.originalE4OddDecayFromAllShells851
end XuGap.NativeSchwartz
