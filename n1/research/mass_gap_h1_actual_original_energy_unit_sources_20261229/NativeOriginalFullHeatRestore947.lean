import XuGap.NativeOriginalFullRead947
import D4Bridge.ThermalRestore
import XuGap.OriginalEnergyPairCoherence851
import XuGap.ReferencePower
import XuGap.DenseProbe

/-! From the original four compact pair observations, one physical
fixed-order weighted word operator recovers every positive exterior cut
of the same ordered pair. No independent cut-normalization or scalar
reader enters. This specializes the collaborator's heat restoration. -/
noncomputable section
open MeasureTheory Filter Topology Set Metric
open scoped InnerProductSpace ComplexConjugate ENNReal Classical
namespace XuGap.NativeSchwartz
set_option maxHeartbeats 900000
variable {V τ : Type} [AddCommGroup V] [Module ℂ V]
  {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
  {Λ ι : Type} [Group Λ] [TopologicalSpace Λ] {J : JointSpectrum H}
  {Z : ContinuumSector J Λ ι} {F : PointMultiplet Z.fields.susy V τ}
  (C : MultipletChart Z F) {x y : Spatial}

omit [CompleteSpace H] in
theorem heatsTo_add_full {X Y : H → H → ℕ → ℂ}
    {B E : ℝ → H →L[ℂ] H} (hx : heatsTo J X B) (hy : heatsTo J Y E) :
    heatsTo J (fun u v j => X u v j + Y u v j) (B+E) := by
  obtain ⟨A,P,hA,eA,hP⟩ := hx
  obtain ⟨G,Q,hG,eG,hQ⟩ := hy
  refine ⟨fun j => A j+G j,P+Q,hA.add hG,?_,?_⟩
  · intro j u v
    simp only [ContinuousLinearMap.add_apply,inner_add_right,eA,eG]
  · intro u v
    simpa only [Pi.add_apply,ContinuousLinearMap.add_apply,inner_add_right] using
      (hP u v).add (hQ u v)

theorem full_piece_heat (h : x ≠ y) (a b : V) (p q : Bool) :
    heatsTo J (fun u v => fullCorePiece C h a b p q (J.buffered u) (J.buffered v))
      (J.atPair physicalUnit x y (Z.pointSlice (C.label p a) physicalUnit)
        (Z.pointSlice (C.label q b) physicalUnit)) := by
  let r := ‖y-x‖/16
  have hx : 0 < ‖y-x‖ := norm_pos_iff.mpr (sub_ne_zero.mpr h.symm)
  have hr : 0 < r := by unfold r; positivity
  have hs : 12*r < ‖y-x‖ := by unfold r; linarith
  exact heat_pair (Z.pointApprox (C.label p a) physicalUnit hr)
    (Z.pointApprox (C.label q b) physicalUnit hr) hr hs

theorem full_observation_heat (h : x ≠ y) (a b : V) :
    heatsTo J (fun u v => fullCoreObservation C h a b (J.buffered u) (J.buffered v))
      (J.atPair physicalUnit x y (C.scaledPoint physicalUnit a)
        (C.scaledPoint physicalUnit b)) := by
  rw [full_pair_sum C h a b]
  exact heatsTo_add_full
    (heatsTo_add_full (full_piece_heat C h a b false false)
      (full_piece_heat C h a b false true))
    (heatsTo_add_full (full_piece_heat C h a b true false)
      (full_piece_heat C h a b true true))

theorem full_line_heat (h : x ≠ y) (a b : V) (t : ℝ) :
    heatsTo J (fun u v => fullLineObservation C h a b t (J.buffered u) (J.buffered v))
      (fun c => C.linePair physicalUnit x y a b (Real.exp (-t)) c) :=
  full_observation_heat C
    (fun eq => h ((smul_right_injective _ (ne_of_gt (Real.exp_pos (-t)))) eq)) a b

theorem original_full_point_limit (k : V) (u v : J.resolution.smooth) :
    Tendsto (fun n : ℕ => ⟪(u:H),C.full k n (v:H)⟫_ℂ) atTop (𝓝 (C.point k u v)) := by
  have h := (J.form_limit tendsto_natCast_atTop_atTop
    (Z.fields.form (C.label false k)) 0 u v).add
    (J.form_limit tendsto_natCast_atTop_atTop (Z.fields.form (C.label true k)) 0 u v)
  refine h.congr' ?_
  filter_upwards [eventually_gt_atTop 0] with n hn
  exact (C.full_entry k (show 0 < (n:ℝ) by exact_mod_cast hn) u v).symm

theorem full_line_fixed_word_restore (h : x ≠ y) (a b k : V) (t : ℝ)
    (m : ℕ) (D : H →L[ℂ] H)
    (hw : ∀ u ∈ exteriorWords Z, ∀ v ∈ exteriorWords Z,
      Tendsto (fun j => fullLineObservation C h a b t
        (J.buffered u) (J.buffered v) j -
        C.point k (J.buffered u) (J.buffered v)) atTop
        (𝓝 ⟪weightedBuffer J m u,D (weightedBuffer J m v)⟫_ℂ))
    (c : ℝ) (hc : 0 < c) :
    C.linePair physicalUnit x y a b (Real.exp (-t)) c =
      C.full k c + J.restore m D c := by
  let R := fun e => C.linePair physicalUnit x y a b (Real.exp (-t)) e - C.full k e
  have hs : Real.exp (-t) • x ≠ Real.exp (-t) • y :=
    fun eq => h ((smul_right_injective _ (ne_of_gt (Real.exp_pos (-t)))) eq)
  have ha : CoherentSlice J physicalUnit
      (fun e => C.linePair physicalUnit x y a b (Real.exp (-t)) e) :=
    originalEnergy_chart_pair_coherent C physicalUnit hs a b
  have hR : CoherentSlice J physicalUnit R := by
    intro e f he hf
    have hp := ha he hf
    have hq := C.full_coherent k he hf
    simp only [R,compressed,mul_sub,sub_mul]
    simp only [compressed] at hp hq
    rw [hp,hq]
  obtain ⟨_,P,_,_,hP⟩ := full_line_heat C h a b t
  obtain ⟨p,bnd,hg⟩ := C.label_growth k
  obtain ⟨Q,hQ⟩ := heat_growth (C.full_coherent k) hg
  have hLim (u v : H) : Tendsto (fun n : ℕ =>
      ⟪J.buffer u,R n (J.buffer v)⟫_ℂ) atTop (𝓝 ⟪u,(P-Q) v⟫_ℂ) := by
    simpa only [R,ContinuousLinearMap.sub_apply,inner_sub_right] using (hP u v).sub (hQ u v)
  have heq : P-Q = heatSandwich (weightedBuffer J m) D := by
    apply total_heat (S := exteriorWords Z) (T := exteriorWords Z)
      (exterior_dense Z) (exterior_dense Z)
    intro u hu v hv
    rw [heat_entry]
    obtain ⟨h1,h2⟩ := full_line_read_limits C h a b t (J.buffered u) (J.buffered v)
    have h3 := original_full_point_limit C k (J.buffered u) (J.buffered v)
    have h4 := tendsto_nhds_unique (h1.sub tendsto_const_nhds) (hw u hu v hv)
    apply tendsto_nhds_unique (hLim u v)
    rw [← h4]
    simpa only [R,ContinuousLinearMap.sub_apply,inner_sub_right] using h2.sub h3
  rw [heq] at hLim
  have he := lowered_heat hR hLim c hc
  rw [← J.lower_restore D m hc] at he
  have hr := congrArg (fun A => J.restore m A c) he
  change J.restore m (J.lower m (R c)) c =
    J.restore m (J.lower m (J.restore m D c)) c at hr
  rw [J.restore_lower _ _ hc,J.restore_lower _ _ hc] at hr
  have hr₁ : compressed (J.cut c) (R c) = R c := by
    simpa only [physicalUnit,mul_one] using hR hc le_rfl
  have hr₂ : compressed (J.cut c) (J.restore m D c) = J.restore m D c := by
    simpa only [physicalUnit,mul_one] using J.restore_coherent m D hc le_rfl
  rw [hr₁,hr₂] at hr
  exact (sub_eq_iff_eq_add.mp hr).trans (add_comm _ _)

#print axioms XuGap.NativeSchwartz.heatsTo_add_full
#print axioms XuGap.NativeSchwartz.full_piece_heat
#print axioms XuGap.NativeSchwartz.full_observation_heat
#print axioms XuGap.NativeSchwartz.full_line_heat
#print axioms XuGap.NativeSchwartz.original_full_point_limit
#print axioms XuGap.NativeSchwartz.full_line_fixed_word_restore
end XuGap.NativeSchwartz
