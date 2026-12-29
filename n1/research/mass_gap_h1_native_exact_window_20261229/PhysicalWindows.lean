import ExactWindow.NativeColumn
import D4Bridge.FieldPair

/-!
The outgoing and incoming field in the approximation come from one
physical component, on the same sequence of energies. The local
approximant is the smear of that component on every finite rectangle.
-/
noncomputable section
open MeasureTheory Filter Topology Set Metric
open scoped SchwartzMap InnerProductSpace FourierTransform
namespace XuGap.NativeSchwartz

set_option maxHeartbeats 600000

open ActualUltraPreHilbert
variable {H : Type*} [NormedAddCommGroup H] [InnerProductSpace ℂ H]

variable [CompleteSpace H] {S : JointSpectrum H} {ι L : Type*}
    [Group L] [TopologicalSpace L] (X : ContinuumSector S L ι) (a : ι)
    (e : ℕ → ℝ) (he : ∀ i, 0 < e i) (hu : ∀ i, e i ≤ 1)
    (ha : FifthBound (X.fields.form a))

def pointRows (he : ∀ i, 0 < e i) (hu : ∀ i, e i ≤ 1)
    (ha : FifthBound (X.fields.form a)) (f : SpaceTest) : NativeCutBlocks S e :=
  blocks S e (fifthArray S e (X.fields.form a)) he
    (fifth_raw S e (X.fields.form a) he hu ha.growth.choose_spec.choose_spec) f

theorem point_rows_rapid (he : ∀ i, 0 < e i) (hu : ∀ i, e i ≤ 1)
    (ha : FifthBound (X.fields.form a)) (f : SpaceTest) (N : ℕ) :
    ∃ C : ℝ, 0 ≤ C ∧ ∀ j k i,
      ‖nativeWindowData S e (pointRows X a e he hu ha f) j k i‖ ≤
        C*(1+(j:ℝ)+k)^(5+ha.growth.choose_spec.choose)/(1+|(j:ℝ)-k|)^N :=
  rapid_rows S e _ he
    (fifth_raw S e (X.fields.form a) he hu ha.growth.choose_spec.choose_spec) f N

/-- No two independent support witnesses are introduced. The actual
field on both windows has one pair of future-cone tags. -/
theorem point_window_witness (he : ∀ i, 0 < e i) (hu : ∀ i, e i ≤ 1)
    (ha : FifthBound (X.fields.form a)) (f : SpaceTest) (j k i : ℕ)
    (hn : nativeWindowData S e (pointRows X a e he hu ha f) j k i ≠ 0) :
    ∃ u v, WindowCone j u ∧ WindowCone k v ∧
      ((-(2*Real.pi)⁻¹) • (u-v)) ∈ Function.support (𝓕 ⇑f) :=
  window_witness S e _ he
    (fifth_raw S e (X.fields.form a) he hu ha.growth.choose_spec.choose_spec) f j k i hn

theorem point_window_constraints (he : ∀ i, 0 < e i) (hu : ∀ i, e i ≤ 1)
    (ha : FifthBound (X.fields.form a)) (f : SpaceTest) (j k i : ℕ)
    (hn : nativeWindowData S e (pointRows X a e he hu ha f) j k i ≠ 0) :
    ∃ w ∈ Function.support (𝓕 ⇑f),
      (j:ℝ) - k - 2 ≤ -(2*Real.pi) * actualTimeProjection w ∧
      -(2*Real.pi) * actualTimeProjection w ≤ (j:ℝ) - k + 2 ∧
      (2*Real.pi) * ‖actualSpaceProjection w‖ ≤ (j:ℝ) + k + 4 :=
  window_constraints S e _ he
    (fifth_raw S e (X.fields.form a) he hu ha.growth.choose_spec.choose_spec) f j k i hn

theorem point_window_band (he : ∀ i, 0 < e i) (hu : ∀ i, e i ≤ 1)
    (ha : FifthBound (X.fields.form a)) (f : SpaceTest) (K : Set ℝ) (hK : IsCompact K)
    (hf : Function.support (𝓕 ⇑f) ⊆ actualTimeProjection ⁻¹' K) :
    ∃ J : ℕ, ∀ j k i, k + J ≤ j ∨ j + J ≤ k →
      nativeWindowData S e (pointRows X a e he hu ha f) j k i = 0 :=
  finite_band S e _ he
    (fifth_raw S e (X.fields.form a) he hu ha.growth.choose_spec.choose_spec) f K hK hf

theorem point_high_windows (he : ∀ i, 0 < e i) (hu : ∀ i, e i ≤ 1)
    (ha : FifthBound (X.fields.form a)) (f : SpaceTest) (K : Set ℝ) (hK : IsCompact K)
    (hf : Function.support (𝓕 ⇑f) ⊆ actualTimeProjection ⁻¹' K) :
    ∃ J : ℕ, ∀ j ≥ J+1, ∀ i,
      nativeWindowData S e (pointRows X a e he hu ha f) j 0 i = 0 :=
  exact_high_windows S e _ he
    (fifth_raw S e (X.fields.form a) he hu ha.growth.choose_spec.choose_spec) f K hK hf

theorem point_column_price (he : ∀ i, 0 < e i) (hu : ∀ i, e i ≤ 1)
    (ha : FifthBound (X.fields.form a)) :
    ∃ P : SpaceTest → ℝ, Continuous P ∧ P 0 = 0 ∧ (∀ f, 0 ≤ P f) ∧
      ∀ f j i, ‖nativeWindowData S e (pointRows X a e he hu ha f) j 0 i‖ ≤
        P f * (1+(j:ℝ))^(5+ha.growth.choose_spec.choose) /
        (1+|(j:ℝ)|)^(5+ha.growth.choose_spec.choose+2) :=
  column_price S e _ he
    (fifth_raw S e (X.fields.form a) he hu ha.growth.choose_spec.choose_spec)

/-- With the original fifth-power bound there are no independent hypotheses
of Fourier support transfer, covariance, a summable column or rapid rows. -/
theorem physical_point_approximation (U : Ultrafilter ℕ)
    (he : ∀ i, 0 < e i) (hu : ∀ i, e i ≤ 1) (ha : FifthBound (X.fields.form a))
    (x : (actualJointSpectrum U S e (fun i => (he i).le) he).resolution.smooth)
    (hx : (actualJointSpectrum U S e (fun i => (he i).le) he).cut 1 x =
      (x:Hilbert U S e (fun i => (he i).le)))
    (η : ℝ) (hη : 0 < η) (g : SpaceTest) (ε : ℝ) (hε : 0 < ε) :
    ∃ f : SpaceTest, LocalTest η f ∧
      Identifies S e (fifthArray S e (X.fields.form a)) f
        (fun i => (X.fields.smear a (fifthTest (he i) f)).act) ∧
      ‖(nativeFieldAct U S e (fun i => (he i).le) he
          (pointRows X a e he hu ha g) _ (point_rows_rapid X a e he hu ha g) x :
          Hilbert U S e (fun i => (he i).le)) -
        nativeFieldAct U S e (fun i => (he i).le) he
          (pointRows X a e he hu ha f) _ (point_rows_rapid X a e he hu ha f) x‖ < ε := by
  obtain ⟨f,hf,h⟩ := sample_approximation S e _ U he
    (fifth_raw S e (X.fields.form a) he hu ha.growth.choose_spec.choose_spec)
    x hx η hη g ε hε
  exact ⟨f,hf,physical_identifies X a e he hf,h⟩

#print axioms XuGap.NativeSchwartz.pointRows
#print axioms XuGap.NativeSchwartz.point_rows_rapid
#print axioms XuGap.NativeSchwartz.point_window_witness
#print axioms XuGap.NativeSchwartz.point_window_constraints
#print axioms XuGap.NativeSchwartz.point_window_band
#print axioms XuGap.NativeSchwartz.point_high_windows
#print axioms XuGap.NativeSchwartz.point_column_price
#print axioms XuGap.NativeSchwartz.physical_point_approximation
end XuGap.NativeSchwartz
