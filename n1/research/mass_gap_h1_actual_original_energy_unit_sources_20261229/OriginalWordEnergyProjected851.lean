import XuGap.OriginalWordEnergyCorrection851

/-! Replacing one actual canonical coefficient table by its nearby
invariant representative retains the same physical full-word residual
with a controlled exact operator correction. -/
noncomputable section
open MeasureTheory Filter Topology Set
open scoped InnerProductSpace ComplexConjugate ENNReal Classical
namespace XuGap
open NativeSchwartz
attribute [local instance] sphere_compact angularHilbert_finite
variable {V τ H Λ ι:Type} [AddCommGroup V] [Module ℂ V]
    [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    [Group Λ] [TopologicalSpace Λ] {J:JointSpectrum H}
    {Z:ContinuumSector J Λ ι} {F:PointMultiplet Z.fields.susy V τ}
    (C:MultipletChart Z F)
    {d q k m:ℕ} (out:Fin k→V) (E:Fin k→H→L[ℂ]H)
    (hE:∀ j,∀ u∈exteriorWords Z,∀ v∈exteriorWords Z,
      C.point (out j) (J.buffered u) (J.buffered v)=
        ⟪weightedBuffer J m u,E j (weightedBuffer J m v)⟫_ℂ)
    (w:V→ₗ[ℂ]SlotSpace q) (a b:V) (ω:UnitSphere₃) (hw:ω.val 0=0)
    (δ Bnd A:ℝ)
variable (c c':OriginalCoeffIndex d q k→ℝ→ℂ)
local notation "L" => originalWordCorrection (d:=d) E w a b ω
local notation "diff" => fun t j => c j t-c' j t

include hE in
theorem originalWordEnergy_projected
    (hClose:∀ᶠ t in atTop, ‖diff t‖≤A*Real.exp (-δ*t))
    (hWord:∀ᶠ t in atTop,∃ D:H→L[ℂ]H,‖D‖≤Bnd*Real.exp (-δ*t) ∧
        ∀ u∈exteriorWords Z,∀ v∈exteriorWords Z,
          Tendsto (fun j=>fullLineObservation C (actual_half_sites_distinct hw) a b t
            (J.buffered u) (J.buffered v) j - C.point (((originalCoefficientTable out c).extend w).value a b (sphereInput d ω) t) (J.buffered u) (J.buffered v))
            atTop (𝓝 ⟪weightedBuffer J m u,D (weightedBuffer J m v)⟫_ℂ)) :
    ∀ᶠ t in atTop,∃ D:H→L[ℂ]H,‖D‖≤(Bnd+‖(L).toContinuousLinearMap‖*A)*Real.exp (-δ*t) ∧
        ∀ u∈exteriorWords Z,∀ v∈exteriorWords Z,
          Tendsto (fun j=>fullLineObservation C (actual_half_sites_distinct hw) a b t
            (J.buffered u) (J.buffered v) j - C.point (((originalCoefficientTable out c').extend w).value a b (sphereInput d ω) t) (J.buffered u) (J.buffered v))
            atTop (𝓝 ⟪weightedBuffer J m u,D (weightedBuffer J m v)⟫_ℂ) := by
  filter_upwards [hClose,hWord] with t ht ⟨D,hD,hRead⟩
  refine ⟨D+L (diff t),?_,?_⟩
  · have h := originalWordCorrection_bound (d:=d) E w a b ω (diff t)
    calc
      ‖D+L (diff t)‖≤‖D‖+‖L (diff t)‖ := norm_add_le _ _
      _≤Bnd*Real.exp (-δ*t)+‖(L).toContinuousLinearMap‖*(A*Real.exp (-δ*t)) :=
        add_le_add hD (h.trans (mul_le_mul_of_nonneg_left ht (norm_nonneg ((L).toContinuousLinearMap))))
      _=_ := by ring
  · intro u hu v hv
    have hdiff : C.point (((originalCoefficientTable out c).extend w).value a b (sphereInput d ω) t) (J.buffered u) (J.buffered v) -
        C.point (((originalCoefficientTable out c').extend w).value a b (sphereInput d ω) t) (J.buffered u) (J.buffered v) =
        ⟪weightedBuffer J m u,L (diff t) (weightedBuffer J m v)⟫_ℂ := by
      simp only [originalCoefficientTable_read]
      rw [← originalWordCorrection_read C out E hE w a b ω (diff t) u v hu hv]
      change C.formAt _ _ _ - C.formAt _ _ _ = C.formAt _ _ _
      simp only [map_sum,map_smul,sub_smul,← Finset.sum_sub_distrib]
      apply Finset.sum_congr rfl
      intro j _
      simp only [map_sub,map_smul]
    have hlim := (hRead u hu v hv).add (tendsto_const_nhds (x:=
      C.point (((originalCoefficientTable out c).extend w).value a b (sphereInput d ω) t) (J.buffered u) (J.buffered v) -
      C.point (((originalCoefficientTable out c').extend w).value a b (sphereInput d ω) t) (J.buffered u) (J.buffered v)))
    simpa only [sub_add_sub_cancel, ContinuousLinearMap.add_apply,inner_add_right,←hdiff] using hlim

#print axioms XuGap.originalWordEnergy_projected
end XuGap
