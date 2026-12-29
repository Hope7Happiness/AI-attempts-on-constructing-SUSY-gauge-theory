import XuGap.ActualFaithfulScalarAnchors
import XuGap.SurfaceRemainders
import XuGap.CollisionWindow
import XuGap.CollisionPolarization
import XuGap.CartesianModes
import XuGap.SlotTable
import XuGap.SegmentIntegral

/- Source adapter draft only; actual donor registration and replay pending. -/
noncomputable section
open MeasureTheory Filter Topology Set
open scoped InnerProductSpace ComplexConjugate ENNReal Classical
namespace XuGap
set_option maxHeartbeats 1000000
section General
variable {V τ : Type} [AddCommGroup V] [Module ℂ V]
    {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    {Λ ι : Type} [Group Λ] [TopologicalSpace Λ] {J : JointSpectrum H}
    {Z : ContinuumSector J Λ ι} {F : PointMultiplet Z.fields.susy V τ}
    (C : MultipletChart Z F)
    [MeasurableSpace Λ] {B : SpinKinematics Z.action} {R : PointLorentz C B}
    (Y : SpecialTensor R) (s : V)

/-- Same actual source, same physical energy cut: only the full integrated
word (local finite part + integrated true remainder) is invariant. -/
theorem fullPrimitive_sameCut
    {x : Spatial} {u : WeylPair} {m n : ℕ}
    {U V : WilsonWord (H →L[ℂ] H)} (fp : FinitePart)
    (hU : WilsonAlong J m U (Y.logPrimitive u x s))
    (hV : WilsonAlong J n V (Y.logPrimitive u x s))
    {c : ℝ} (hc : 0 < c) :
    J.restore m (U.integrated fp) c = J.restore n (V.integrated fp) c :=
  (hU.radial fp hc).unique (hV.radial fp hc)

/- Forward weighted-kernel to integer-window passage in the actual chart.
No annular assumptions are needed for this implication alone. -/
omit [MeasurableSpace Λ] in
theorem cut_of_restore
    {M : ℝ → ℝ → H →L[ℂ] H} {k : ℝ → V} {m : ℕ} {b δ : ℝ}
    (hδ : 0 < δ)
    (h : ∀ᶠ t in atTop, ∃ D : H →L[ℂ] H,
      ‖D‖ ≤ b * Real.exp (-δ*t) ∧
      ∀ c, 0 < c → M c (-t) = C.full (k t) c + J.restore m D c) :
    CutRemainder C M k := by
  refine ⟨m,b,δ,hδ,?_⟩
  filter_upwards [h] with t ht
  obtain ⟨D,hD,e⟩ := ht
  intro n
  have hn : 0 < (1+(n:ℝ)) := by positivity
  have he : C.residual M k t (1+(n:ℝ)) = J.restore m D (1+(n:ℝ)) := by
    rw [MultipletChart.residual,Pi.sub_apply,e _ hn]
    abel
  rw [JointSpectrum.dampedCut,he,J.lower_restore _ _ hn]
  exact (compress_contracts _ _ (J.cut_band _).contraction).trans hD

/-- Literal original pair estimates, projected from one finite window, suffice
for the three ordered surface estimators. This statement describes the exact
remaining donor interface; no fitted stand-in for physicalUnit is accepted. -/
theorem surface_of_orderedPairs
    {tb : TensorBasis V} {q d m : ℕ}
    (W : TensorWindow tb q) (O : SlotTable (AngularHilbert d) V q)
    (mem : CollisionSpace Y s (LinearMap.range W.restore))
    (hInt : (O.extend W.read).integrable)
    {δ : ℝ} (hδ : 0 < δ) (Bnd : UnitSphere₃ → V → V → ℝ)
    (hpair : ∀ ω : UnitSphere₃, ω.val 0 = 0 → ∀ a b : V,
      a ∈ LinearMap.range W.restore → b ∈ LinearMap.range W.restore →
      ∀ᶠ t in atTop, ∃ D : H →L[ℂ] H,
        ‖D‖ ≤ Bnd ω a b * Real.exp (-δ*t) ∧
        ∀ c, 0 < c →
          C.linePair physicalUnit (halfSite ω) (-(halfSite ω)) a b (Real.exp (-t)) c =
          C.full ((O.extend W.read).value a b (1,(cartesianModes d).eval ω) t) c +
            J.restore m D c) :
    SurfaceRemainders Y (cartesianModes d) (O.extend W.read) s := by
  refine ⟨hInt,?_,?_,?_⟩
  · intro ω hw i
    let v := F.oneForm (spaceVector (halfSite ω)) (spinUnit i)
    have hv : v ∈ LinearMap.range W.restore := mem.covector _ _
    apply cut_of_restore C hδ (m := m)
      (b := Bnd ω v s + Bnd ω s v)
    filter_upwards [hpair ω hw v s hv mem.scalar,
      hpair ω hw s v mem.scalar hv,eventually_ge_atTop (0:ℝ)] with t ha hb ht
    obtain ⟨D,hD,eD⟩ := ha
    obtain ⟨E,hE,eE⟩ := hb
    have hr : ‖radiusC t‖ ≤ 1 := by
      simp only [radiusC,Complex.norm_real,Real.norm_eq_abs,abs_of_nonneg (Real.exp_pos _).le]
      exact Real.exp_le_one_iff.mpr (neg_nonpos.mpr ht)
    refine ⟨radiusC t • (D-E),?_,?_⟩
    · calc
        ‖radiusC t • (D-E)‖ ≤ ‖radiusC t‖ * ‖D-E‖ := ContinuousLinearMap.opNorm_smul_le (radiusC t) _
        _ ≤ 1 * ‖D-E‖ := mul_le_mul_of_nonneg_right hr (norm_nonneg _)
        _ ≤ (Bnd ω v s + Bnd ω s v)*Real.exp (-δ*t) := by
          rw [one_mul,add_mul]
          exact (norm_sub_le _ _).trans (add_le_add hD hE)
    · intro c hc
      change radiusC t •
        (C.linePair physicalUnit (halfSite ω) (-(halfSite ω)) v s (Real.exp (-t)) c -
         C.linePair physicalUnit (halfSite ω) (-(halfSite ω)) s v (Real.exp (-t)) c) =
        C.full (radiusC t • ((O.extend W.read).value v s (1,(cartesianModes d).eval ω) t -
          (O.extend W.read).value s v (1,(cartesianModes d).eval ω) t)) c +
          J.restore m (radiusC t • (D-E)) c
      rw [eD c hc,eE c hc]
      simp only [map_smul,map_sub,Pi.smul_apply,Pi.sub_apply,smul_add,smul_sub]
      abel
  · intro ω hw u hu hp
    let a := F.rayCurrent u
    have ha : a ∈ LinearMap.range W.restore := mem.light u
    apply cut_of_restore C hδ (m := m)
      (b := Bnd ω a s + Bnd ω s a)
    filter_upwards [hpair ω hw a s ha mem.scalar,
      hpair ω hw s a mem.scalar ha] with t hD hE
    obtain ⟨D,hD,eD⟩ := hD
    obtain ⟨E,hE,eE⟩ := hE
    refine ⟨D+E,?_,?_⟩
    · rw [add_mul]
      exact (norm_add_le _ _).trans (add_le_add hD hE)
    · intro c hc
      change
        C.linePair physicalUnit (halfSite ω) (-(halfSite ω)) a s (Real.exp (-t)) c +
        C.linePair physicalUnit (halfSite ω) (-(halfSite ω)) s a (Real.exp (-t)) c =
        C.full ((O.extend W.read).value a s (1,(cartesianModes d).eval ω) t +
          (O.extend W.read).value s a (1,(cartesianModes d).eval ω) t) c +
            J.restore m (D+E) c
      rw [eD c hc,eE c hc]
      simp only [map_add,Pi.add_apply]
      abel
  · intro ω hw u hu hp
    let a := F.rayCurrent u
    let v := F.oneForm (spaceVector (halfSite ω)) (conj u)
    let w := Y.primitive u (halfSite ω)
    have ha : a ∈ LinearMap.range W.restore := mem.light u
    have hv : v ∈ LinearMap.range W.restore := mem.covector _ _
    have hw' : w ∈ LinearMap.range W.restore := mem.velocity u (spaceVector (halfSite ω))
    apply cut_of_restore C hδ (m := m)
      (b := (Bnd ω w s + Bnd ω s w) + (Bnd ω v a + Bnd ω a v))
    filter_upwards [hpair ω hw w s hw' mem.scalar,
      hpair ω hw s w mem.scalar hw',hpair ω hw v a hv ha,
      hpair ω hw a v ha hv,eventually_ge_atTop (0:ℝ)] with t hD hE hG hI ht
    obtain ⟨D,dD,eD⟩ := hD
    obtain ⟨E,dE,eE⟩ := hE
    obtain ⟨G,dG,eG⟩ := hG
    obtain ⟨I,dI,eI⟩ := hI
    have hr : ‖radiusC t‖ ≤ 1 := by
      simp only [radiusC,Complex.norm_real,Real.norm_eq_abs,abs_of_nonneg (Real.exp_pos _).le]
      exact Real.exp_le_one_iff.mpr (neg_nonpos.mpr ht)
    refine ⟨radiusC t • ((D-E)+(G+I)),?_,?_⟩
    · calc
        ‖radiusC t • ((D-E)+(G+I))‖ ≤ ‖radiusC t‖ * ‖(D-E)+(G+I)‖ := ContinuousLinearMap.opNorm_smul_le (radiusC t) _
        _ ≤ 1 * ‖(D-E)+(G+I)‖ := mul_le_mul_of_nonneg_right hr (norm_nonneg _)
        _ ≤ _ := by
          rw [one_mul,add_mul,add_mul,add_mul]
          exact (norm_add_le _ _).trans (add_le_add
            ((norm_sub_le _ _).trans (add_le_add dD dE))
            ((norm_add_le _ _).trans (add_le_add dG dI)))
    · intro c hc
      change radiusC t •
        ((C.linePair physicalUnit (halfSite ω) (-(halfSite ω)) w s (Real.exp (-t)) c -
          C.linePair physicalUnit (halfSite ω) (-(halfSite ω)) s w (Real.exp (-t)) c) +
         (C.linePair physicalUnit (halfSite ω) (-(halfSite ω)) v a (Real.exp (-t)) c +
          C.linePair physicalUnit (halfSite ω) (-(halfSite ω)) a v (Real.exp (-t)) c)) =
        C.full (radiusC t • ((O.extend W.read).value w s (1,(cartesianModes d).eval ω) t -
          (O.extend W.read).value s w (1,(cartesianModes d).eval ω) t) +
          radiusC t • ((O.extend W.read).value v a (1,(cartesianModes d).eval ω) t +
          (O.extend W.read).value a v (1,(cartesianModes d).eval ω) t)) c +
          J.restore m (radiusC t • ((D-E)+(G+I))) c
      rw [eD c hc,eE c hc,eG c hc,eI c hc]
      simp only [map_add,map_sub,map_smul, Pi.add_apply,Pi.sub_apply,Pi.smul_apply,smul_add,smul_sub]
      abel
end General

variable {H ι Λ : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H]
  [CompleteSpace H] [Group Λ] [TopologicalSpace Λ] [MeasurableSpace Λ]
  {J : JointSpectrum H} (Z : ContinuumSector J Λ ι)
  (K : ActualOperators8Labels Z.fields) (A : ActualFreeFZAnchors Z.fields)
  (L₀ : ActualFreeLabelClosure Z.fields)
  (B₀ : ActualFreeScalarAnchors Z A)
variable {B : SpinKinematics Z.action}
  {R : PointLorentz (actualFaithfulChart Z K A L₀) B}
  (Y : SpecialTensor R)

/-- Literal same actual source and exact same physical chart. -/
def actualFaithful_surface_of_orderedPairs :=
  @surface_of_orderedPairs
    (ActualFaithfulFieldSpace Z.fields K A) OriginalRealCompactTest
    _ _ H _ _ _ Λ ι _ _ J Z (actualFaithfulPointMultiplet Z.fields K A)
    (C := actualFaithfulChart Z K A L₀)
    (Y := Y) (s := actualFaithfulScalar Z K A B₀)

#print axioms XuGap.fullPrimitive_sameCut
#print axioms XuGap.cut_of_restore
#print axioms XuGap.surface_of_orderedPairs
#print axioms XuGap.actualFaithful_surface_of_orderedPairs
end XuGap
