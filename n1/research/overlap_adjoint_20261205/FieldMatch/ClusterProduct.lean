import ClusterRead

/-!
# Linearity in both entries before and after the ordered limit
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

def clusterOrdered (D : GradedLabels M₀ P q encode) (p p' : Bool) (u u' : V)
    (w : Momentum) : ℝ → ℝ → Op H :=
  fun t d => limUnder atTop (fun j => cutAt s d (orderedWord g q.positive (resolved P)
    (D.label p u) (D.label p' u') w (Real.exp (-t)) j))

theorem cluster_ordered_limit (D : GradedLabels M₀ P q encode)
    (loc : (resolved P).Local g q.positive hookTests)
    (hw : w 0 = 0) (hu : ‖w‖ = 1) (p p' : Bool) (u u' : V) (t e : ℝ) (he : 0 < e) :
    Tendsto (fun j => cutAt s e (orderedWord g q.positive (resolved P)
      (D.label p u) (D.label p' u') w (Real.exp (-t)) j)) atTop
      (𝓝 (clusterOrdered D p p' u u' w t e)) :=
  by
    obtain ⟨A,_,lim⟩ := heat_ordered (P := resolved P) (q := q) loc hw hu (Real.exp_pos (-t))
      (D.label p u) (D.label p' u')
    unfold clusterOrdered
    rw [(lim e he).limUnder_eq]
    exact lim e he

theorem cluster_product (D : GradedLabels M₀ P q encode)
    (tst : splitTests C encode) (loc : (resolved P).Local g q.positive hookTests)
    (hw : w 0 = 0) (hw' : ‖w‖ = 1)
    (hu : SingleParity F p u) (hf : ∀ i, SingleParity F p (f i))
    (hu' : SingleParity F p' u') (hf' : ∀ i, SingleParity F p' (f' i))
    (e : ∑ i, c i • f i = u) (e' : ∑ i, c' i • f' i = u')
    (t d : ℝ) (hd : 0 < d) :
    clusterOrdered D p p' u u' w t d =
      ∑ i, c i • ∑ k, c' k • clusterOrdered D p p' (f i) (f' k) w t d := by
  have lim := cluster_ordered_limit D loc hw hw' p p'
  refine tendsto_nhds_unique (lim u u' t d hd)
    ((tendsto_finset_sum Finset.univ fun i _ =>
      (tendsto_finset_sum Finset.univ fun k _ =>
        (lim (f i) (f' k) t d hd).const_smul (c' k)).const_smul (c i)).congr
        (fun j => ?_))
  unfold orderedWord
  rw [cluster_read D tst hu hf e,cluster_read D tst hu' hf' e',Finset.sum_mul,map_sum]
  apply Finset.sum_congr rfl
  intro i _
  rw [smul_mul_assoc,map_smul,Finset.mul_sum,map_sum]
  simp only [mul_smul_comm,map_smul]

#print axioms XuGap.EnergyUnits.cluster_ordered_limit
#print axioms XuGap.EnergyUnits.cluster_product

end EnergyUnits
end XuGap
