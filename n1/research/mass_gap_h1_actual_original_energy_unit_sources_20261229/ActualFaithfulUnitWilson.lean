import XuGap.ActualFaithfulScalarSource
import XuGap.ChartSplit
import XuGap.UnitWilson
import XuGap.SegmentIntegral

/- Actual original B6 unit connector, different orders permitted.
The scalar source is 945's actualFaithfulScalar_source, not a second
ScalarSource or grading constructor. Requires literal original Wilson reads. -/
noncomputable section
open Filter Topology Set MeasureTheory
open scoped InnerProductSpace ComplexConjugate ENNReal Classical
namespace XuGap
set_option maxHeartbeats 1000000
section General
variable {V τ : Type} [AddCommGroup V] [Module ℂ V]
    {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    {Λ ι : Type} [Group Λ] [TopologicalSpace Λ] {J : JointSpectrum H}
    {Z : ContinuumSector J Λ ι} {F : PointMultiplet Z.fields.susy V τ}
    {x : Spatial} {u z : WeylPair} {s l d b : V}
    (C : MultipletChart Z F)

/-- Exact same original scalar and identity, with the physical inward
line law. Keeping distinct energy orders avoids requiring the numerical
local coefficients in the three words to be artificially identical.
Both N/M use full all-t primitive reads, not a tail-only fit. -/
theorem unitWilson_distinct_orders
    (src : ScalarSource C s l)
    (h : MovingSite F x u z s (F.rayCurrent u) d b)
    (hx : x ≠ 0) {c : ℝ} (hc : 0 < c)
    (fp : FinitePart) {mU mN mM : ℕ}
    (U N M : WilsonWord (H →L[ℂ] H))
    (hU : ∀ᶠ t in atTop,
      J.restore mU (U.field t) c = C.lineW x s (F.rayCurrent u) (Real.exp (-t)) c)
    (hN : WilsonAlong J mN N (C.logN x s d))
    (hM : WilsonAlong J mM M (C.logM x s (F.rayCurrent u) d b)) :
    C.lineW x (C.scalarFluctuation s l) (F.rayCurrent u) 1 c +
      (C.mean s) • (Z.shell.orbit C.primary u c (spaceVector x) +
        Z.shell.orbit C.primary u c (-spaceVector x)) =
      J.restore mU (U.localPart fp) c +
        (J.rayAct u c (J.restore mN (N.integrated fp) c) +
         bandAct (Z.spinBandBar c (conj z)) false (J.restore mM (M.integrated fp) c)) := by
  rw [← C.unit_split hx src.fluctuation_center u hc]
  let p := (J.rayAct u c).comp (J.restoreAt mN c)
  let q := (bandAct (Z.spinBandBar c (conj z)) false).comp (J.restoreAt mM c)
  have v := ((U.point fp).map (J.restoreAt mU c)).add
    (((N.radial fp).map p).add ((M.radial fp).map q))
  refine (fp.constant _).unique (v.congr ?_)
  filter_upwards [hU,eventually_ge_atTop (0:ℝ)] with t hUt ht
  have hd (w : ℝ) (hw : w ∈ Set.uIcc 0 t) :
      HasDerivAt (fun a => -C.lineW x s (F.rayCurrent u) (Real.exp (-a)) c)
        (p (N.field w) + q (M.field w)) w := by
    rw [Set.uIcc_of_le ht] at hw
    change HasDerivAt (fun a => -C.lineW x s (F.rayCurrent u) (Real.exp (-a)) c)
      (J.rayAct u c (J.restore mN (N.field w) c) +
       bandAct (Z.spinBandBar c (conj z)) false (J.restore mM (M.field w) c)) w
    rw [hN c hc w hw.1, hM c hc w hw.1]
    simpa only [neg_neg] using (h.inward_derivative C hx hc w).neg
  have e := log_displacement p q _ _ _ _ _ (N.field_local ht) (M.field_local ht) hd
  simp only [neg_zero,Real.exp_zero,p,q,ContinuousLinearMap.comp_apply] at e
  change J.restore mU (U.field t) c +
    (p (∫ w in (0:ℝ)..t, N.field w) + q (∫ w in (0:ℝ)..t, M.field w)) =
      C.lineW x s (F.rayCurrent u) 1 c
  rw [hUt]
  simp only [p,q,ContinuousLinearMap.comp_apply]
  rw [← e]
  abel

end General

variable {H ι Λ : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H]
  [CompleteSpace H] [Group Λ] [TopologicalSpace Λ]
  {J : JointSpectrum H} (Z : ContinuumSector J Λ ι)
  (K : ActualOperators8Labels Z.fields) (A : ActualFreeFZAnchors Z.fields)
  (L₀ : ActualFreeLabelClosure Z.fields) (B₀ : ActualFreeScalarAnchors Z A)

def actualFaithful_unitWilson_distinct_orders
    {x : Spatial} {u z : WeylPair} {d b : ActualFaithfulFieldSpace Z.fields K A}
    (hInv : ∀ g, (actualFaithfulChart Z K A L₀).contravariant g
      (actualFaithfulScalar Z K A B₀) (actualFaithfulScalar Z K A B₀)) :=
  @unitWilson_distinct_orders
    (ActualFaithfulFieldSpace Z.fields K A) OriginalRealCompactTest
    _ _ H _ _ _ Λ ι _ _ J Z (actualFaithfulPointMultiplet Z.fields K A)
    (C := actualFaithfulChart Z K A L₀) (x := x) (u := u) (z := z) (d := d) (b := b)
    (s := actualFaithfulScalar Z K A B₀) (l := actualFaithfulOne Z K A B₀)
    (src := actualFaithfulScalar_source Z K A L₀ B₀ hInv)

#print axioms XuGap.unitWilson_distinct_orders
#print axioms XuGap.actualFaithful_unitWilson_distinct_orders
end XuGap
