import ClusterPair

/-!
# Continuity of a centered pair in both sites at any fixed exterior cut
-/
noncomputable section
open MeasureTheory Filter Topology Set
open scoped InnerProductSpace ComplexConjugate
namespace XuGap
namespace EnergyUnits

set_option maxHeartbeats 1900000
set_option synthInstance.maxHeartbeats 200000
set_option maxRecDepth 5400

open Compose UniformGradient
open Continuum (PointFamily Motion Generators Sector Charges hookTests)

variable {V τ : Type} [AddCommGroup V] [Module ℂ V]
    {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    {L ι : Type} [Group L] [TopologicalSpace L] {J : JointSpectrum H}
    {Z₀ : ContinuumSector J L ι} {F : PointMultiplet Z₀.fields.susy V τ}
    {C : MultipletChart Z₀ F} {Ω : H} {one : V}
    {p : Bool} {X Y : ℝ → ℝ → Op H} {a : ℝ}

open Continuum (Point Ops)
variable {s : Sector J.resolution.smooth} {m : Motion s} {g : Generators m}
    {Λ : Type*} {P : PointFamily m Λ} {q : Charges g P.grade}
    {w : Momentum} {z : Z} {v : ℂ} {ℓ : Fin 4 → Λ}
    {x : ℕ → ℝ → physicalSite q z w}

open Continuum (space)
variable {G : Module.End ℂ J.resolution.smooth} {α : Type} {f : Filter α}

theorem cluster_tendsto (loc : P.Local g q.positive hookTests)
    (cut : ∀ e, 0 ≤ e → J.cut e = s.P e)
    (ht : heatTime m J) (hG : IsTranslationGenerator J 0 G)
    {d t : ℝ} (hd : 0 < d) (ℓ : Fin 4 → Λ) (i : Fin 8)
    (hw : w 0 = 0) (hu : ‖w‖ = 1) {u : α → Momentum} {v : α → ℝ}
    (h : Tendsto u f (𝓝 w)) (k : Tendsto v f (𝓝 t))
    (hs : ∀ᶠ z in f, u z 0 = 0 ∧ ‖u z‖ = 1) :
    Tendsto (fun z => clusterPair P q ℓ (u z) i (v z) d) f
      (𝓝 (clusterPair P q ℓ w i t d)) := by
  let a := ℓ (siteTag i false)
  let b := ℓ (siteTag i true)
  let x := sitePosition w (Real.exp (-t)) false
  let y := sitePosition w (Real.exp (-t)) true
  let X := fun z => sitePosition (u z) (Real.exp (-(v z))) false
  let Y := fun z => sitePosition (u z) (Real.exp (-(v z))) true
  have hsep : |x 0-y 0| < ‖space x-space y‖ := by
    simpa only [x,y,sitePosition,Bool.false_eq_true,if_false,if_true,map_neg,
      edgePlace_equator hw] using edge_separated hu hw t
  let r := (‖space x-space y‖ - |x 0-y 0|)/16
  have hr : 0 < r := by unfold r; linarith
  have e : 8*r + |x 0-y 0| < ‖space x-space y‖ := by unfold r; linarith
  have m₁ : Tendsto (fun i => (Real.exp (-(v i))/2) • u i) f
      (𝓝 ((Real.exp (-t)/2) • w)) :=
    (((Real.continuous_exp.tendsto _).comp k.neg).div_const (2:ℝ)).smul h
  have hx : Tendsto (fun z : α × ℕ => X z.1) (f ×ˢ atTop) (𝓝 x) :=
    ((coordinates.continuous.tendsto _).comp m₁).comp tendsto_fst
  have hy : Tendsto (fun z : α × ℕ => Y z.1) (f ×ˢ atTop) (𝓝 y) :=
    ((coordinates.continuous.tendsto _).comp m₁.neg).comp tendsto_fst
  have ha := edgeSite_single g q.positive (P.point a) 0 hx tendsto_snd
  have hb := edgeSite_single g q.positive (P.point b) 0 hy tendsto_snd
  have hc := graded_sites (a := a) (b := b) g q.positive loc hr
    (u := fun _ : ℕ => x) (u' := fun _ : ℕ => y)
    (Eventually.of_forall fun _ => e) (tendsto_id (x := atTop))
  have he := graded_sites (a := a) (b := b) g q.positive loc hr
    (edge_separation hx hy e) tendsto_snd
  have norm : ‖gradePhase (P.parity a) (P.parity b)‖ = 1 := by
    simp [gradePhase]
    split <;> simp
  have joint := graded_field_limit cut hd norm ht hG ha hb hr hc he
    (a := fun _ => 0) tendsto_const_nhds
  simp only [Complex.ofReal_zero,graded_zero,edgeSite,zero_smul,add_zero] at joint
  refine edge_remove_inner (F := fun z j => cutAt s d
    (orderedWord g q.positive P a b (u z) (Real.exp (-(v z))) j)) joint ?_
  filter_upwards [hs] with z hz
  exact (cluster_match (q := q) loc (fun d h => cut d h.le) hz.1 hz.2 ℓ i).2 (v z) d hd

abbrev clusterSphere := {w : Momentum // w 0 = 0 ∧ ‖w‖ = 1}

theorem cluster_continuous (loc : P.Local g q.positive hookTests)
    (cut : ∀ e, 0 ≤ e → J.cut e = s.P e)
    (ht : heatTime m J) (hG : IsTranslationGenerator J 0 G)
    {d : ℝ} (hd : 0 < d) (ℓ : Fin 4 → Λ) (i : Fin 8) :
    Continuous (fun z : clusterSphere × ℝ => clusterPair P q ℓ z.1.val i z.2 d) := by
  apply continuous_iff_continuousAt.mpr
  intro x
  exact cluster_tendsto (q := q) loc cut ht hG hd ℓ i x.1.property.1 x.1.property.2
    ((continuous_subtype_val.comp continuous_fst).tendsto x)
    (continuous_snd.tendsto x) (Eventually.of_forall fun z => z.1.property)

#print axioms XuGap.EnergyUnits.cluster_tendsto
#print axioms XuGap.EnergyUnits.cluster_continuous

end EnergyUnits
end XuGap
