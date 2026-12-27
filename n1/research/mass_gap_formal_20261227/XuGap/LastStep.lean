import XuGap.Ward

/-!
# Xu §7 from the transfer estimates and the smeared translation identity

The hypotheses name the physical compressions and the two separate
high-transfer limits. The low part of the charge and its adjoint are
actual weak integrals. The conclusion includes the full cyclic space.
-/
noncomputable section
open MeasureTheory Filter Topology Set
open scoped InnerProductSpace ENNReal
namespace XuGap

variable {H : Type*} [NormedAddCommGroup H] [InnerProductSpace ℂ H]
variable {ι κ : Type*} [Fintype ι] [Nonempty ι] [Fintype κ] [Nonempty κ]
variable {X : Type*} [MeasurableSpace X] {α : Type*}

/-- The estimates on the compressed hook tensor and its first derivatives.
The split is stated before division by the fifth power of the outer energy. -/
structure BandEstimates (P : ℝ → H →L[ℂ] H)
    (D : ι → ℝ → H →L[ℂ] H) (grad : κ → ℝ → H →L[ℂ] H) (e₀ : ℝ) : Prop where
  contract : ∀ x, 0 < x → ‖P x‖ ≤ 1
  restrict : ∀ i x y, 0 < x → x ≤ y → D i x = (P x).comp ((D i y).comp (P x))
  small : ∀ δ : ℝ, 0 < δ → ∃ e, 0 < e ∧ e ≤ e₀ ∧ magnitude D e ≤ δ * e^5
  bounds : ∃ C T : ℝ, 0 ≤ C ∧
    (∀ E, 0 < E → E ≤ e₀ → ∀ m : ℕ,
      magnitude D E ≤ C * (E^5 * (1/2:ℝ)^(3*m) + 2^(2*m) * magnitude grad E / E)) ∧
    (∀ e, 0 < e → e ≤ e₀ → ∀ l : ℕ, 2 ≤ l → ∀ n : ℕ,
      magnitude grad (band e (n+1)) ≤
        C * 2^(4*l + 8*n) * (magnitude D (band e n) * magnitude D (band e n)) / e^4 +
        T * (1/2:ℝ)^(44*l + 40*n) * e^6)

theorem BandEstimates.zero_compression {P : ℝ → H →L[ℂ] H}
    {D : ι → ℝ → H →L[ℂ] H} {grad : κ → ℝ → H →L[ℂ] H} {e₀ : ℝ}
    (h : BandEstimates P D grad e₀) :
    ∃ e, 0 < e ∧ e ≤ e₀ ∧ ∀ i, D i (e/2) = 0 := by
  obtain ⟨C,T,hC,split,quad⟩ := h.bounds
  obtain ⟨e,he,hle,hzero⟩ := empty_band (magnitude D) (magnitude grad) C T e₀ hC
    (magnitude_nonneg D) (magnitude_nonneg grad)
    (fun _ _ hx hxy _ => magnitude_mono D P h.contract h.restrict hx hxy) h.small split quad
  exact ⟨e,he,hle,magnitude_zero D _ hzero⟩

/-- Weak matrix element formula for the low intermediate-energy part
of either charge. The translations act on both sides of the insertion. -/
def LowSmear (ν : Measure X) (U : X → H →L[ℂ] H)
    (A P : H →L[ℂ] H) (D : ι → H →L[ℂ] H) : Prop :=
  ∃ f : ι → X → ℂ, ∀ a b : H, ⟪a, A b⟫_ℂ =
    ∫ x, ∑ i : ι, f i x * ⟪U x a, D i (U x (P b))⟫_ℂ ∂ν

/-- Matrix elements at one pair of cutoffs, with the input already restricted
to the smaller one. The adjoint family has its own transfer estimate. -/
structure WardBand (ν : Measure X) (U : X → H →L[ℂ] H)
    (Ω : H) (u : α → H) (P Pout HP : H →L[ℂ] H) (D : ι → H →L[ℂ] H) where
  L : ℕ → H →L[ℂ] H
  Lstar : ℕ → H →L[ℂ] H
  Astar : α → H →L[ℂ] H
  low : ∀ n, LowSmear ν U (Pout.comp (L n)) P D
  lowStar : ∀ n, LowSmear ν U (Pout.comp (Lstar n)) P D
  high : Tendsto (fun n => ‖L n - Pout.comp (L n)‖) atTop (𝓝 0)
  highStar : Tendsto (fun n => ‖Lstar n - Pout.comp (Lstar n)‖) atTop (𝓝 0)
  ward : ∀ i v, ∀ᶠ n in atTop,
      ⟪v, HP (u i)⟫_ℂ = ⟪Lstar n v, u i⟫_ℂ - ⟪Astar i v, L n Ω⟫_ℂ

omit [Nonempty ι] in
theorem WardBand.zero_energy {ν : Measure X} {U : X → H →L[ℂ] H}
    {Ω : H} {u : α → H} {P Pout HP : H →L[ℂ] H} {D : ι → H →L[ℂ] H}
    (w : WardBand ν U Ω u P Pout HP D)
    (cyclic : Dense (↑(Submodule.span ℂ (range u)) : Set H))
    (hD : ∀ i, D i = 0) : HP = 0 := by
  have remove (A : H →L[ℂ] H) (h : LowSmear ν U A P D) : A = 0 := by
    obtain ⟨f, hf⟩ := h
    exact low_charge_zero ν D A f (fun x => U x) (fun x b => U x (P b)) hf hD
  exact cyclic_ward Ω u w.Astar HP w.L w.Lstar cyclic w.ward
    (recover_charge Pout _ (fun n => remove _ (w.low n)) w.high)
    (recover_charge Pout _ (fun n => remove _ (w.lowStar n)) w.highStar)
/-- Xu (1.3) from the low-energy estimates, the final Ward identity, the
two transfer tails and the usual spectral hypotheses in the given sector. -/
theorem sector_gap (ν : Measure X) (U : X → H →L[ℂ] H)
    (Ω : H) (u : α → H) (P HP : ℝ → H →L[ℂ] H)
    (D : ι → ℝ → H →L[ℂ] H) (grad : κ → ℝ → H →L[ℂ] H) (e₀ : ℝ)
    (bands : BandEstimates P D grad e₀)
    (cyclic : Dense (↑(Submodule.span ℂ (range u)) : Set H))
    (ward : ∀ d x : ℝ, 0 < d → d < x → x ≤ e₀ →
      WardBand ν U Ω u (P d) (P x) (HP d) (fun i => D i x))
    (fixes : ∀ d : ℝ, 0 < d → P d Ω = Ω)
    (unique : ∀ d : ℝ, 0 < d → ∀ v, HP d v = 0 →
      P d v ∈ Submodule.span ℂ ({Ω} : Set H)) :
    ∃ d : ℝ, 0 < d ∧ HP d = 0 ∧
      LinearMap.range (P d).toLinearMap = Submodule.span ℂ ({Ω} : Set H) := by
  obtain ⟨e,he,he₀,hzero⟩ := bands.zero_compression
  have hd : 0 < e/4 := by positivity
  have w := ward (e/4) (e/2) hd (by linarith) (by linarith)
  have hhp := w.zero_energy cyclic hzero
  exact ⟨e/4,hd,hhp,vacuum_range Ω _ _ (fixes _ hd) (unique _ hd) hhp⟩

/-- On the same cutoff the vector spectral measures have no low positive
support, and every nonzero momentum has mass at least that cutoff. -/
theorem sector_invariant_mass {V : Type*} [NormedAddCommGroup V] [MeasurableSpace V]
    (μ : H → Measure (ℝ × V)) (HP : ℝ → H →L[ℂ] H)
    (spectral : ∀ d : ℝ, 0 < d → ∀ v,
      (∫⁻ p in {p : ℝ × V | p.1 ≤ d}, ENNReal.ofReal p.1 ∂μ v) =
        ENNReal.ofReal (⟪v, HP d v⟫_ℂ).re)
    (future : ∀ p ∈ jointSupport μ, ‖p.2‖ ≤ p.1)
    (boost : ∀ p ∈ jointSupport μ, ∀ u : ℝ, 0 < u → ∃ q ∈ jointSupport μ,
      q.1 = (u * (p.1 - ‖p.2‖) + (p.1 + ‖p.2‖)/u)/2)
    {d : ℝ} (hd : 0 < d) (hzero : HP d = 0) :
    ∀ p ∈ jointSupport μ, p = 0 ∨ d^2 ≤ p.1^2 - ‖p.2‖^2 :=
  invariant_gap _ hd future boost (fun _ hp =>
    energy_gap μ (measure_empty μ (HP d) (spectral d hd) hzero) hp)

#print axioms XuGap.BandEstimates.zero_compression
#print axioms XuGap.WardBand.zero_energy
#print axioms XuGap.sector_gap
#print axioms XuGap.sector_invariant_mass

end XuGap
