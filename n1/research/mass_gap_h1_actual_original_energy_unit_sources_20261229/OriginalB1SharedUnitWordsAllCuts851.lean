import XuGap.OriginalB1GradientRealization851

/-! Complete actual B1 raw unit-separation equality using the same
linear gradient family fixed before the null spinor. The current and
primitive words are actual physical radial words on that chart. -/
noncomputable section
open MeasureTheory Filter Topology Set
open scoped ComplexConjugate InnerProductSpace ENNReal Classical
namespace XuGap
set_option maxHeartbeats 1200000
variable {V τ H Λ ι:Type} [AddCommGroup V] [Module ℂ V]
    [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    [Group Λ] [TopologicalSpace Λ] {J:JointSpectrum H}
    {Z:ContinuumSector J Λ ι} {F:PointMultiplet Z.fields.susy V τ}
    (C:MultipletChart Z F)
    [MeasurableSpace Λ] {B:SpinKinematics Z.action} {R:PointLorentz C B}
    (Y:SpecialTensor R) (P:PointParity R)
    {s l:V} (src:ScalarSource C s l)
variable {α E I:Type} {G:SphereFlows α} {ρ:SphereLaw}
    [NormedAddCommGroup E] [InnerProductSpace ℂ E] [FiniteDimensional ℂ E] [Fintype α]
    (A:AngleModes ρ G E) (O:WilsonTable E V)
    {P₀:Separated I V} {L:I→ℝ→SpherePair V}
    (d:OrderedOPE Y A O P₀ L s) (surface:SurfaceRemainders Y A O s)
    (T:CapLift Z.action)
    {ω:UnitSphere₃} (hw:ω.val 0=0)
    {u:WeylPair} (hu:spinRay u 0=1) (hp:⟪ω.val,spinRay u⟫_ℝ=0)

include T P hu hp in
theorem originalB1SharedUnitWordsAllCuts :
    let G₀:=originalB1GradientOPE C Y src A O d surface hw
    ∃ (mU mM:ℕ) (U M:WilsonWord (H→L[ℂ]H)),
      WilsonAlong J mU U (C.logCurrent (halfSite ω) s (F.rayCurrent u)) ∧
      WilsonAlong J mM M (Y.logPrimitive u (halfSite ω) s) ∧
      ∀ (fp:FinitePart) (c:ℝ), 0<c→
      C.lineW (halfSite ω) (C.scalarFluctuation s l) (F.rayCurrent u) 1 c+
        (C.mean s) • (Z.shell.orbit C.primary u c (spaceVector (halfSite ω)) +
          Z.shell.orbit C.primary u c (-spaceVector (halfSite ω))) =
      J.restore mU (U.localPart fp) c+
        (J.rayAct u c (J.restore G₀.order ((G₀.ray (conj u)).integrated fp) c) +
          bandAct (Z.spinBandBar c (conj (oppositeColumn u))) false (J.restore mM (M.integrated fp) c)) := by
  let a:=F.rayCurrent u
  let G₀:=originalB1GradientOPE C Y src A O d surface hw
  have hx:=halfSite_ne hw
  have k:=C.annular_current hx src.scalar.1 u
  obtain ⟨U₀⟩ : Nonempty (ShortExpansion J (C.logCurrent (halfSite ω) s a)) :=
    (surface.current ω hw u hu hp).short O.c (O.both s a (1,A.eval ω))
      surface.local_c (fun t=>WilsonTable.ray_sum (A:=A) (O:=O) ω s a t) k
  obtain ⟨mU,U,hU⟩:=U₀.along k
  have motion:=Y.motion T src P.axial (B.rest hu) (halfSite_normal hw hp)
  obtain ⟨M₀⟩:=surface.radial_at src hu hw hp T P
  obtain ⟨mM,M,hM⟩:=M₀.along (C.annular_M motion hx)
  refine ⟨mU,mM,U,M,hU,hM,?_⟩
  intro fp c hc
  apply unitWilson_distinct_orders C src motion hx hc fp U (G₀.ray (conj u)) M
  · filter_upwards [eventually_ge_atTop (0:ℝ)] with t ht
    exact hU c hc t ht
  · exact G₀.along (conj u)
  · exact hM

#print axioms XuGap.originalB1SharedUnitWordsAllCuts
end XuGap
