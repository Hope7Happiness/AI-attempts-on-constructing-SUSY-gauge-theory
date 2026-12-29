import XuGap.ActualFaithfulUnitWilson
import XuGap.SurfaceCurl
import XuGap.GradientBasis

/-! Recover the complete actual inward words from the same registered
surface table. The current, gradient, and primitive all use the same
original table and finite part; each radial word is the full physical
one including the bounded initial interval, not just the tail. -/
noncomputable section
open Filter Topology Set MeasureTheory
open scoped InnerProductSpace ComplexConjugate ENNReal Classical
namespace XuGap
set_option maxHeartbeats 1000000
variable {V τ : Type} [AddCommGroup V] [Module ℂ V]
    {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    {Λ ι : Type} [Group Λ] [TopologicalSpace Λ] {J : JointSpectrum H}
    {Z : ContinuumSector J Λ ι} {F : PointMultiplet Z.fields.susy V τ}
    (C : MultipletChart Z F)
    [MeasurableSpace Λ] {B : SpinKinematics Z.action} {R : PointLorentz C B}
    (Y : SpecialTensor R) (P : PointParity R)
variable {α : Type} {G : SphereFlows α} {ρ : SphereLaw}
    {E : Type} [NormedAddCommGroup E] [InnerProductSpace ℂ E]
    (A : AngleModes ρ G E) (O : WilsonTable E V)
variable {s l : V} (src : ScalarSource C s l) (T : CapLift Z.action)

include src T P in
theorem originalEnergy_fullUnitWords
    (W : SurfaceRemainders Y A O s) {ω : UnitSphere₃} {u : WeylPair}
    (hw : ω.val 0=0) (hu : spinRay u 0=1) (hp : ⟪ω.val,spinRay u⟫_ℝ=0)
    (fp : FinitePart) {c : ℝ} (hc : 0<c) :
    ∃ (mU mN mM : ℕ) (U N M : WilsonWord (H →L[ℂ] H)),
      WilsonAlong J mU U (C.logCurrent (halfSite ω) s (F.rayCurrent u)) ∧
      WilsonAlong J mN N (C.logN (halfSite ω) s (F.oneForm (spaceVector (halfSite ω)) (conj u))) ∧
      WilsonAlong J mM M (Y.logPrimitive u (halfSite ω) s) ∧
      C.lineW (halfSite ω) (C.scalarFluctuation s l) (F.rayCurrent u) 1 c +
        (C.mean s) • (Z.shell.orbit C.primary u c (spaceVector (halfSite ω)) +
          Z.shell.orbit C.primary u c (-spaceVector (halfSite ω))) =
      J.restore mU (U.localPart fp) c +
        (J.rayAct u c (J.restore mN (N.integrated fp) c) +
          bandAct (Z.spinBandBar c (conj (oppositeColumn u))) false (J.restore mM (M.integrated fp) c)) := by
  let a := F.rayCurrent u
  have hx := halfSite_ne hw
  have k := C.annular_current hx src.scalar.1 u
  obtain ⟨U₀⟩ : Nonempty (ShortExpansion J (C.logCurrent (halfSite ω) s a)) :=
    (W.current ω hw u hu hp).short O.c (O.both s a (1,A.eval ω))
      W.local_c (fun t => WilsonTable.ray_sum (A:=A) (O:=O) ω s a t) k
  obtain ⟨mU,U,hU⟩ := U₀.along k
  obtain ⟨N₀⟩ := ShortGradient.realize src.scalar.1 hx (W.basis src hw)
  have hN := N₀.along hx (conj u)
  have motion := Y.motion T src P.axial (B.rest hu) (halfSite_normal hw hp)
  obtain ⟨M₀⟩ := W.radial_at src hu hw hp T P
  obtain ⟨mM,M,hM⟩ := M₀.along (C.annular_M motion hx)
  refine ⟨mU,N₀.order,mM,U,N₀.family (conj u),M,hU,hN,hM,?_⟩
  apply unitWilson_distinct_orders C src motion hx hc fp U (N₀.family (conj u)) M
  · filter_upwards [eventually_ge_atTop (0:ℝ)] with t ht
    exact hU c hc t ht
  · exact hN
  · exact hM

#print axioms XuGap.originalEnergy_fullUnitWords
end XuGap
