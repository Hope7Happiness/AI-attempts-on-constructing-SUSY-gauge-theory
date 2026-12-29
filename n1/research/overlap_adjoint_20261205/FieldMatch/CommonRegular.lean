import CommonProducts

/-!
# Continuity and exact restriction of the two differences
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

variable {φ : V} {z₀ : Z}
    [MeasurableSpace L] {B₀ : SpinKinematics Z₀.action}
    {R₀ : SpinSlots 1 5 →ₗ[ℂ] V} {encode : Hook.S → τ}
    {M₀ : SpinMultiplet C B₀ R₀}

variable {A B : Momentum → ℝ → ℝ → Op H}

def commonRegular (J : JointSpectrum H) (A : Momentum → ℝ → ℝ → Op H) : Prop :=
  (∀ w : clusterSphere, heatCompatible J (A w.val)) ∧
  ∀ K : ℝ, 0 < K → Continuous (fun z : clusterSphere × ℝ => A z.1.val z.2 K)

omit [MeasurableSpace L] in
theorem commonRegular.plus (h : commonRegular J A) (b : commonRegular J B) :
    commonRegular J (fun w t K => A w t K + B w t K) := by
  refine ⟨?_,fun K hk => (h.2 K hk).add (b.2 K hk)⟩
  intro w t ht d K hd hk
  rw [mul_add,add_mul,h.1 w t ht d K hd hk,b.1 w t ht d K hd hk]

omit [CompleteSpace H] in
theorem commonRegular.difference (h : commonRegular J A) :
    commonRegular J (fun w t K => A w t K - A (-w) t K) := by
  let n : clusterSphere → clusterSphere := fun w =>
    ⟨-w.val,by simp [w.property.1],by rw [norm_neg,w.property.2]⟩
  have c : Continuous n := (continuous_subtype_val.neg).subtype_mk _
  constructor
  · intro w t ht d K hd hk
    rw [mul_sub,sub_mul,h.1 w t ht d K hd hk]
    exact congrArg (fun v => A w.val t d - v) (h.1 (n w) t ht d K hd hk)
  intro K hk
  exact (h.2 K hk).sub ((h.2 K hk).comp
    ((c.comp continuous_fst).prodMk continuous_snd))

theorem common_regular (D : GradedLabels M₀ P q encode) (same : q.physical = Z₀.fields.susy)
    (loc : (resolved P).Local g q.positive hookTests)
    (p p' : Bool) (u v : V) : commonRegular J (clusterOrdered D p p' u v) := by
  obtain ⟨cut,_,ht⟩ := heat_shared P q same
  let l := fun j : Fin 4 => if j = 0 then D.label p' v else D.label p u
  have e (y : Momentum) : clusterPair (resolved P) q l y 0 =
      clusterOrdered D p p' u v y :=
    cluster_as_pair D p p' u v 0 (by simp [l,siteTag]) (by simp [l,siteTag])
  constructor
  · intro y
    rw [← e]
    exact (cluster_match (P := resolved P) (q := q) loc (fun d hd => cut d hd.le)
      y.property.1 y.property.2 l 0).1
  intro K hK
  simp only [← e]
  exact cluster_continuous (P := resolved P) (q := q) loc cut ht (Z₀.generators 0) hK l 0

theorem common_regular_difference (D : GradedLabels M₀ P q encode)
    (same : q.physical = Z₀.fields.susy) (loc : (resolved P).Local g q.positive hookTests)
    (φ : V) (p : Bool) (u : clusterParameter) : commonRegular J (commonDifference D φ p u) := by
  have h (i j : Fin 4) : commonRegular J (commonProduct D φ i j u) :=
    common_regular D same loc _ _ _ _
  apply commonRegular.difference (A := commonDisplacement D φ p u)
  cases p
  · exact (h 3 0).plus (h 2 1)
  exact h 2 0

omit [MeasurableSpace L] in
theorem commonRegular.apply (h : commonRegular J A) (hg : J.cut 0 Ω = Ω)
    (discrete : clusterDiscrete C Ω p (fun z e => A z.1.val z.2 e)) (w : clusterSphere) :
    clusterSpan C Ω p (fun t K => halfDistance (-t) • A w.val t K) := by
  obtain ⟨U,grid,B,β,T,k,hu,pu,dense,hB,hβ,samples⟩ := discrete
  exact cluster_sampled (A := fun z e => A z.1.val z.2 e)
    hg h.1 dense hB hβ h.2 samples hu pu w

#print axioms XuGap.EnergyUnits.commonRegular.plus
#print axioms XuGap.EnergyUnits.commonRegular.difference
#print axioms XuGap.EnergyUnits.common_regular
#print axioms XuGap.EnergyUnits.common_regular_difference
#print axioms XuGap.EnergyUnits.commonRegular.apply

end EnergyUnits
end XuGap
