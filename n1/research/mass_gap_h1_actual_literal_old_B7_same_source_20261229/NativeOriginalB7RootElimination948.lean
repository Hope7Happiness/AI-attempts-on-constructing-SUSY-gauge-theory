import XuGap.GapFromCollisionTensors
import XuGap.ChartOrbit
import XuGap.PauliTransfer

/-! The exact frozen B3 conclusion from the original B2 collision
and its two dotted WilsonAlong columns, on the same A1/A2/A3 chart.
No independent circle, gradient, reflected source, or null shell. -/
noncomputable section
open MeasureTheory Filter Topology Set
open scoped ComplexConjugate InnerProductSpace Classical
namespace XuGap
set_option maxHeartbeats 1500000
variable {V τ : Type} [AddCommGroup V] [Module ℂ V]
    {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    {Λ ι : Type} [Group Λ] [TopologicalSpace Λ] {J : JointSpectrum H}
    {Z : ContinuumSector J Λ ι} {F : PointMultiplet Z.fields.susy V τ}
    {C : MultipletChart Z F}
variable [MeasurableSpace Λ] {B : SpinKinematics Z.action}
    {R : SpinSlots 1 5 →ₗ[ℂ] V} (A : SpinMultiplet C B R)
variable {Ω E₀ E₁ I : Type} [MeasurableSpace Ω]
    [NormedAddCommGroup E₀] [InnerProductSpace ℂ E₀] [FiniteDimensional ℂ E₀]
    [NormedAddCommGroup E₁] [InnerProductSpace ℂ E₁] [FiniteDimensional ℂ E₁]
    {D : AngularExpansion Ω E₀ E₁} {P₀ : Separated I V} {S : DottedSpin V WeylPair}
variable {s one : V} {v : ℂ} {w : Momentum}
    (p : A.tensorFields) (hs : A.statistics) (ho : A.oddStatistics) (d : B.chargeLaw)
    (T : CapLift Z.action) (k : C.realTests) (hv : v≠0)
    (unit : ScalarIdentity F one) (hn : C.normalizedUnit one)
    (scalar : PointScalar F s) (scalarSpin : ∀ g, A.act g s=s)
    (hz : C.point s Z.fields.vacuum Z.fields.vacuum=v)

include hs ho d T unit hn scalar scalarSpin hz in
/-- Same original B2 input, no assumption of the laboratory circle
or reflected line. The actual low current transport and normalized
centered scalar exactly give PhysicalCircles. -/
theorem nativeOriginalB7_physicalCircles
    (lines : ∀ w : Momentum, ‖w‖ = 1 → w 0 = 0 →
      ∃ (D : AngularExpansion Ω E₀ E₁) (S : DottedSpin V WeylPair)
        (P : Separated I V) (K : UnitGradient D S P (H →L[ℂ] H))
        (L : FinitePart) (n : ℕ) (a : CommonCollision A K L one v),
        (let x := (1/2:ℝ) • spatialPart w
         ∀ j, WilsonAlong J n (K.ray (spinUnit j))
           (C.logN x s (F.oneForm (spaceVector x) (spinUnit j)))) ∧ a.rays p w s) :
    PhysicalCircles C v := by
  intro w hw he
  obtain ⟨D,S,P,K,L,n,a,col,ray⟩ := lines w hw he
  have e : C.HasParity false s := hs s (scalarSpin B.central)
  let lab := A.laboratory d T scalar unit hn e hz scalarSpin he col
    (CommonCollision.laboratory ray unit hs ho d)
  obtain ⟨g⟩ := lab.inputs unit hn scalar.even hw he
  exact ⟨g.physical⟩

include hv T k in
omit [MeasurableSpace Λ] in
/-- Both orientations of the original physical circle force the
actual normalized shell curl estimates with reflected root phase i. -/
theorem nativeOriginalB7_rootElimination
    (a : PhysicalCircles C v) (scale : ℝ) (χ : CompactTransfer)
    (away : 0 ∉ tsupport χ.f) (u y z : WeylPair) :
    ShellEstimate J.interior Z.fields.vacuum scale (7/2) (1/2)
      (lowShell (Z.shell.curlRead C.primary χ u y z)) ∧
    ShellEstimate J.interior Z.fields.vacuum scale (7/2) (1/2)
      (lowShell (Z.shell.reflect.curlRead C.secondary χ u y z)) := by
  obtain ⟨h,h'⟩ := a.both T k (S:=scale)
  have hv' : conj v * Complex.I ≠ 0 := mul_ne_zero (by simpa using hv) Complex.I_ne_zero
  exact ⟨Z.shell.curl_estimate hv (fun u _=>C.right_band u) h χ away u y z,
    Z.shell.reflect.curl_estimate hv' (fun u _=>C.left_band u) h' χ away u y z⟩

include hs ho d T k hv unit hn scalar scalarSpin hz in
/-- Fully integrated B3 from exactly the B2 output: the same old
collision witness is used to construct both rooted and reflected
physical gradients and eliminate the null-shell curls. -/
theorem nativeOriginalB7_nullShell
    (lines : ∀ w : Momentum, ‖w‖ = 1 → w 0 = 0 →
      ∃ (D : AngularExpansion Ω E₀ E₁) (S : DottedSpin V WeylPair)
        (P : Separated I V) (K : UnitGradient D S P (H →L[ℂ] H))
        (L : FinitePart) (n : ℕ) (a : CommonCollision A K L one v),
        (let x := (1/2:ℝ) • spatialPart w
         ∀ j, WilsonAlong J n (K.ray (spinUnit j))
           (C.logN x s (F.oneForm (spaceVector x) (spinUnit j)))) ∧ a.rays p w s)
    (scale : ℝ) (χ : CompactTransfer) (away : 0 ∉ tsupport χ.f)
      (u y z : WeylPair) :
    ShellEstimate J.interior Z.fields.vacuum scale (7/2) (1/2)
      (lowShell (Z.shell.curlRead C.primary χ u y z)) ∧
    ShellEstimate J.interior Z.fields.vacuum scale (7/2) (1/2)
      (lowShell (Z.shell.reflect.curlRead C.secondary χ u y z)) := by
  exact nativeOriginalB7_rootElimination T k hv
    (nativeOriginalB7_physicalCircles A p hs ho d T unit hn scalar scalarSpin hz lines)
    scale χ away u y z

#print axioms XuGap.nativeOriginalB7_nullShell
#print axioms XuGap.nativeOriginalB7_physicalCircles
#print axioms XuGap.nativeOriginalB7_rootElimination
end XuGap
