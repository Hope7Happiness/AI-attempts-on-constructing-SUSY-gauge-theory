import ClusterProduct
import ClusterCommon
import ClusterSums

/-!
# Ordered field tests on a dense grid and sharp energy cuts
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

variable {I K : Type} [Fintype I] [Fintype K] {u u' : V} {p' : Bool}
    {f : I → V} {c : I → ℂ} {f' : K → V} {c' : K → ℂ}

theorem cluster_as_pair (D : GradedLabels M₀ P q encode) (p p' : Bool) (u u' : V)
    (i : Fin 8) (h : ℓ (siteTag i false) = D.label p u)
    (h' : ℓ (siteTag i true) = D.label p' u') :
    clusterPair (resolved P) q ℓ w i = clusterOrdered D p p' u u' w := by
  funext t K
  unfold clusterPair clusterOrdered
  rw [h,h']

theorem cluster_apply (D : GradedLabels M₀ P q encode)
    (same : q.physical = Z₀.fields.susy) (loc : (resolved P).Local g q.positive hookTests)
    (hw : w 0 = 0) (hw' : ‖w‖ = 1) {p p' b : Bool} {u u' : V}
    (h : clusterDiscrete C s.Ω b
      (fun z e => clusterOrdered D p p' u u' z.1.val z.2 e)) :
    clusterSpan C s.Ω b (fun t K => halfDistance (-t) • clusterOrdered D p p' u u' w t K) := by
  obtain ⟨cut,hg,ht⟩ := heat_shared P q same
  obtain ⟨U,grid,B,β,T,k,hu,pu,dense,hB,hβ,samples⟩ := h
  let l := fun j : Fin 4 => if j = 0 then D.label p' u' else D.label p u
  have e (y : Momentum) : clusterPair (resolved P) q l y 0 =
      clusterOrdered D p p' u u' y :=
    cluster_as_pair D p p' u u' 0 (by simp [l,siteTag]) (by simp [l,siteTag])
  refine cluster_sampled (A := fun z e => clusterOrdered D p p' u u' z.1.val z.2 e)
    hg ?_ dense hB hβ ?_ samples hu pu ⟨w,hw,hw'⟩
  · intro y
    simp only [← e]
    exact (cluster_match (P := resolved P) (q := q) loc (fun d hd => cut d hd.le)
      y.property.1 y.property.2 l 0).1
  intro K hK
  simp only [← e]
  exact cluster_continuous (P := resolved P) (q := q) loc cut ht (Z₀.generators 0) hK l 0

theorem cluster_paired (D : GradedLabels M₀ P q encode)
    (same : q.physical = Z₀.fields.susy) (loc : (resolved P).Local g q.positive hookTests)
    (tst : splitTests C encode) (hw : w 0 = 0) (hw' : ‖w‖ = 1) {b : Bool}
    (hu : SingleParity F p u) (hf : ∀ i, SingleParity F p (f i))
    (hu' : SingleParity F p' u') (hf' : ∀ i, SingleParity F p' (f' i))
    (e : ∑ i, c i • f i = u) (e' : ∑ i, c' i • f' i = u')
    (test : ∀ i j, clusterDiscrete C s.Ω b
      (fun z d => clusterOrdered D p p' (f i) (f' j) z.1.val z.2 d)) :
    clusterSpan C s.Ω b (fun t d => halfDistance (-t) • clusterOrdered D p p' u u' w t d) := by
  refine cluster_double (X := clusterOrdered D p p' u u' w)
    (A := fun i j => clusterOrdered D p p' (f i) (f' j) w) c c' ?_
    (cluster_product D tst loc hw hw' hu hf hu' hf' e e')
  exact fun i j => cluster_apply D same loc hw hw' (test i j)

#print axioms XuGap.EnergyUnits.cluster_as_pair
#print axioms XuGap.EnergyUnits.cluster_apply
#print axioms XuGap.EnergyUnits.cluster_paired

end EnergyUnits
end XuGap
