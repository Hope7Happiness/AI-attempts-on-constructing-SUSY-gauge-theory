# Frozen H1.B3 criterion audit, actual physical circle and null shell

Frozen rubric version 1.0: B3 weight 6, “Realize gradient, circle and null-shell elimination on the same H1 field with exact normalization.” Dependencies H1.B1 and H1.B2. H1 grade 1 expressly permits a closed connector conditional only on named upstream contracts, not extra unresolved hypotheses. Author proposes B3=1 at that conditional scope subject to independent replay and independent B1/U13 frozen-criterion audit. B2 itself remains open; no unconditional H1 claim or score write. The integrated theorem nativeOriginalB7_nullShell takes exactly the original GapFromCollisionTensors.lines roster (same all w, two dotted WilsonAlong columns, CommonCollision a.rays p w s) as named B2 input, not a separately asserted PhysicalCircles or rooted gradient. All source parameters share the fixed C, Z, F, A, p, J, and s/one/v. A1 fixes typed common sector, spectral/field/SpinMultiplet chart R, B, A, p and C.realTests k, including actual common field band connections. A2 fixes charge law d, parity hs and ho, physical CapLift T, normalized FZ stress and generator (encoded upstream B2 output), and translation/right/left band data in the same chart C; no free physical stress input here. A3 fixes unit, normalized unit, scalar/even, scalarSpin, expectation hz and hv nonzero, same one s v. B1 actual angular gradient and unit separation appear in B2's exact output K and a. A.laboratory consumes the actual original WilsonAlong same K/n for j and the actual a.rays via CommonCollision.laboratory, deriving the laboratory circle on that very same s. lab.inputs derives physical CircleInputs from named unit/normalization/even; .physical transports to PhysicalCircles (not a premise). a.both T k gives exactly the two original oriented curl source inequalities, with v and conj v * I, the latter nonzero algebraically from hv (not another normalization assumption). Z.shell.curl_estimate and reflect.curl_estimate use C.right_band and C.left_band directly, same original interior/vacuum and actual primary/secondary curlRead, fixed arbitrary compact χ away from origin, Weyl u,y,z, scale. No B3-local supplier beyond named upstream contracts: compact χ/away, arbitrary scale and Weyl arguments are the conclusion's quantifiers, MeasurableSpace Λ and Hilbert/field topology are A1 structure. B3 itself does not settle B2 all-probe actual grouped measured source, which remains an upstream H1 HOLD. On canonical rubric dependency-aware grade this source closes B3 increment +1.5 diagnostic only once independent acceptance/replay. No GitHub/scoring actions by this agent.

Exact source NativeOriginalB7RootElimination948.lean, 4994 bytes SHA256 9030e0afd41c9fb1d78e585481803cff316e7714c5c7afc34140202d87534a79. Author Lean 4.19 trust=0 warningAsError=true exit0 and strict3 standard axioms reports: nullShell, physicalCircles, rootElimination. Exact original source (retain terminal LF):

```lean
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
```
