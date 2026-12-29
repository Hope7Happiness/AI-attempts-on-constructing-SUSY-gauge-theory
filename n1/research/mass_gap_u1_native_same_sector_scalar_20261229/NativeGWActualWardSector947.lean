import XuGap.NativeGWActualPair9OrderedSharedHistory947
import XuGap.NativeWardScalar947
import XuGap.NativeSectorChiralSquare947

namespace XuGap.NativeGWActualWardSector947
noncomputable section
set_option maxHeartbeats 5000000
set_option synthInstance.maxHeartbeats 2000000
open MeasureTheory Filter Topology
open scoped Matrix BigOperators ENNReal InnerProductSpace
open XuGap.NativeGWActualPair9OrderedFixedSource947
open XuGap.NativeGWActualPair9OrderedSharedHistory947
open XuGap.NativePairActualVacuumSource947 XuGap.NativeWardScalar947
open XuGap.NativeSectorChiralSquare947

variable {X I P Q : Type*} [TopologicalSpace X] [MeasurableSpace X]
  [Fintype I] [Fintype P] [DecidableEq P] [Fintype Q] [DecidableEq Q]
  {μ : Measure X} [IsProbabilityMeasure μ] [Measure.IsOpenPosMeasure μ]
  {A : Set X} {n : ℕ} [NeZero n] (S : ActualPair9FixedRoster μ A n I)

/-- Same original positive microscopic Pair and vacuum history.
The outer limit is complex because the physical chiral scalar is
not assumed real; the real microscopic ratios enforce that fact. -/
theorem actual_shared_history_complex_lower
    {Period Cutoff : Type*} (lPeriod : Filter Period) [NeBot lPeriod]
    (lCutoff : Period → Filter Cutoff) (hCutoff : ∀ D, NeBot (lCutoff D))
    (Ω : Period → Cutoff → Type*) [∀ D t, MeasurableSpace (Ω D t)]
    (k : Period → Cutoff → ℕ)
    (Z u : Period → Cutoff → ℝ) (N : I → Period → Cutoff → ℝ)
    (Aflat : Set X) (hAflat : MeasurableSet Aflat) (ho : IsOpen Aflat) (hne : Aflat.Nonempty)
    (Cv cv d : ℝ) (hcv : 0 < cv) (hd : 0 < d)
    (hShared : ∀ᶠ D in lPeriod, ∀ᶠ t in lCutoff D,
      Nonempty (ActualPair9SharedRawSourceAt S Aflat Cv cv (k D t) P Q (Ω D t)
        (fun i => Real.exp (-(u D t))*N i D t) (Real.exp (-(u D t))*Z D t)))
    (inner : I → Period → ℝ)
    (hInner : ∀ᶠ D in lPeriod, ∀ i,
      Tendsto (fun t => N i D t/Z D t) (lCutoff D) (𝓝 (inner i D)))
    (fMass gMass : I → ℝ) (hf : ∀ i, 0 ≤ fMass i) (hg : ∀ i, 0 ≤ gMass i)
    (ξP ξ : ℂ) (hSame : ξP = ξ)
    (hOuter : ∀ i, Tendsto (fun D => (inner i D : ℂ)) lPeriod
      (𝓝 (ξP * ((d^8*fMass i*gMass i : ℝ) : ℂ)))) :
    (0 < ∑ i,d^8*fMass i*gMass i) ∧
    S.lowerMargin / (vacuumCeiling Cv S.x n*(∑ i,d^8*fMass i*gMass i)) ≤ ξ.re ∧
    0 < ξ.re ∧ ξ.im = 0 := by
  have hBound : ∀ᶠ D in lPeriod, ∀ᶠ t in lCutoff D,
      0 < Real.exp (-(u D t))*Z D t ∧
      Real.exp (-(u D t))*Z D t ≤ vacuumCeiling Cv S.x n ∧
      S.lowerMargin ≤ ∑ i, Real.exp (-(u D t))*N i D t := by
    filter_upwards [hShared] with D hD
    filter_upwards [hD] with t ht
    obtain ⟨T⟩ := ht
    have hv := ActualPairVacuumSource.bounds hAflat ho hne hcv T.vacuum
    exact ⟨hv.1,hv.2,ActualPair9CutoffSource.lower S T.marked⟩
  have hPeriod : ∀ᶠ D in lPeriod,
      S.lowerMargin / vacuumCeiling Cv S.x n ≤ ∑ i, inner i D := by
    filter_upwards [hBound,hInner] with D hD hLim
    letI : NeBot (lCutoff D) := hCutoff D
    exact (XuGap.NativePairMarginalIntegral947.fixed_roster_positive_limit
      (lCutoff D) (Z D) (u D) (fun i => N i D)
      (vacuumCeiling Cv S.x n) S.lowerMargin (Real.exp_pos _) S.lowerMargin_pos hD
      (fun i => inner i D) hLim).1
  have hSum : Tendsto (fun D => ((∑ i, inner i D : ℝ) : ℂ)) lPeriod
      (𝓝 (ξP * ((∑ i,d^8*fMass i*gMass i : ℝ) : ℂ))) := by
    simpa only [Complex.ofReal_sum,Finset.mul_sum] using
      (tendsto_finset_sum Finset.univ (fun i _ => hOuter i))
  have hw : 0 ≤ ∑ i,d^8*fMass i*gMass i := Finset.sum_nonneg fun i _ =>
    mul_nonneg (mul_nonneg (pow_nonneg hd.le _) (hf i)) (hg i)
  exact actual_roster_complex_lower (fun D => ∑ i, inner i D) _
    S.lowerMargin (vacuumCeiling Cv S.x n) hw S.lowerMargin_pos (Real.exp_pos _)
    ξ ξP hSame hPeriod hSum

variable {G E F Y α Λ H : Type*} [Fintype G]
  [NormedAddCommGroup E] [NormedSpace ℂ E] [FiniteDimensional ℂ E]
  [NormedAddCommGroup F] [NormedSpace ℂ F] [AddCommGroup Y] [Module ℂ Y]
  {l : Filter α} [NeBot l] [MeasurableSpace Λ]
  [NormedAddCommGroup H] [InnerProductSpace ℂ H]

/-- One actual U17 chain. No independent ξP=ξ, realness, lower
bound on a limiting scalar, or sectorwise vacuum square premise:
  actual shared raw history
  → same A/periodic Ward scalar
  → positive real common coefficient
  → common Ring(4)/central Sectors(6),(13) selected square.
The physical source inputs are the original U13/U16 constructions. -/
theorem actual_shared_history_Ward_sector
    {Period Cutoff : Type*} (lPeriod : Filter Period) [NeBot lPeriod]
    (lCutoff : Period → Filter Cutoff) (hCutoff : ∀ D, NeBot (lCutoff D))
    (Ω : Period → Cutoff → Type*) [∀ D t, MeasurableSpace (Ω D t)]
    (k : Period → Cutoff → ℕ)
    (Z u : Period → Cutoff → ℝ) (N : I → Period → Cutoff → ℝ)
    (Aflat : Set X) (hAflat : MeasurableSet Aflat) (ho : IsOpen Aflat) (hne : Aflat.Nonempty)
    (Cv cv d : ℝ) (hcv : 0 < cv) (hd : 0 < d)
    (hShared : ∀ᶠ D in lPeriod, ∀ᶠ t in lCutoff D,
      Nonempty (ActualPair9SharedRawSourceAt S Aflat Cv cv (k D t) P Q (Ω D t)
        (fun i => Real.exp (-(u D t))*N i D t) (Real.exp (-(u D t))*Z D t)))
    (inner : I → Period → ℝ)
    (hInner : ∀ᶠ D in lPeriod, ∀ i,
      Tendsto (fun t => N i D t/Z D t) (lCutoff D) (𝓝 (inner i D)))
    (fMass gMass : I → ℝ) (hf : ∀ i, 0 ≤ fMass i) (hg : ∀ i, 0 ≤ gMass i)
    (ξ ξP : ℂ)
    (hOuter : ∀ i, Tendsto (fun D => (inner i D : ℂ)) lPeriod
      (𝓝 (ξP * ((d^8*fMass i*gMass i : ℝ) : ℂ))))
    (act : G → E →ₗ[ℂ] E) (weight : G → ℂ) (hWeight : ∑ g, weight g = 1)
    (neutral : Submodule ℂ E) (b : Y →ₗ[ℂ] E) (q : E →ₗ[ℂ] F)
    (m : E →ₗ[ℂ] ℂ) (Dfield : α → E) (Ufield : G → α → E)
    (hNeutral : ∀ x, (∑ g, weight g • act g x) ∈ neutral)
    (hExact : ∀ x ∈ neutral, q x = 0 → ∃ y, b y = x)
    (hPWard : ∀ y, m (b y) = 0)
    (hRotate : ∀ g, Tendsto (fun r => Ufield g r - act g (Dfield r)) l (𝓝 0))
    (hClosed : ∀ g, Tendsto (fun r => q (act g (Dfield r))) l (𝓝 0))
    (hPeriodic : ∀ g, Tendsto (fun r => ξP - ξ - m (Ufield g r)) l (𝓝 0))
    (ν : Measure Λ) [IsProbabilityMeasure ν] (v : Λ → ℂ)
    (hv : AEMeasurable v ν) (K : ℝ) (hBound : ∀ᵐ t ∂ν, ‖v t‖ ≤ K)
    (test vacuum : H) (Φ qY : ℕ → H)
    (hRing : Tendsto (fun j => Φ j - ξ • vacuum - qY j) atTop (𝓝 (0 : H)))
    (hPair : ∀ᶠ j in atTop, ⟪test, Φ j⟫_ℂ = ∫ t, chiralTest v ξ t * v t^2 ∂ν)
    (hVac : ⟪test,vacuum⟫_ℂ = ∫ t, chiralTest v ξ t ∂ν)
    (hCharge : ∀ᶠ j in atTop, ⟪test,qY j⟫_ℂ = 0)
    (Good : Λ → Prop) (hGood : ∀ᵐ t ∂ν, Good t) :
    ξP = ξ ∧ (0 < ∑ i,d^8*fMass i*gMass i) ∧
    S.lowerMargin/(vacuumCeiling Cv S.x n*(∑ i,d^8*fMass i*gMass i)) ≤ ξ.re ∧
    0 < ξ.re ∧ ξ.im = 0 ∧
    (∀ᵐ t ∂ν, Good t ∧ v t^2 = ξ ∧ v t ≠ 0) := by
  have hEq := actual_rotated_scalar_equal act weight hWeight neutral b q m ξ ξP
    Dfield Ufield hNeutral hExact hPWard hRotate hClosed hPeriodic
  obtain ⟨hw,hlo,hpos,him⟩ :=
    actual_shared_history_complex_lower S lPeriod lCutoff hCutoff Ω k Z u N
    Aflat hAflat ho hne Cv cv d hcv hd hShared inner hInner fMass gMass hf hg ξP ξ hEq hOuter
  have hs := actual_sector_square ν v ξ hv K hBound test vacuum Φ qY hRing hPair hVac hCharge
  have hn := actual_sector_nonzero ν v ξ hpos hs
  refine ⟨hEq,hw,hlo,hpos,him,?_⟩
  filter_upwards [hGood,hs,hn] with t ht hs' hn'
  exact ⟨ht,hs',hn'⟩

end
end XuGap.NativeGWActualWardSector947
#print axioms XuGap.NativeGWActualWardSector947.actual_shared_history_complex_lower
#print axioms XuGap.NativeGWActualWardSector947.actual_shared_history_Ward_sector

