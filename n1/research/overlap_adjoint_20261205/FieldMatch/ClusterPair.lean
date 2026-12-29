import ClusterSingle

/-!
# Ordered centered pairs and the four vacuum corrections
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

def clusterPair (P : PointFamily m Λ) (q : Charges g P.grade)
    (ℓ : Fin 4 → Λ) (w : Momentum) (i : Fin 8) (t K : ℝ) : Op H :=
  limUnder atTop (fun j => cutAt s K (orderedWord g q.positive P
    (ℓ (siteTag i false)) (ℓ (siteTag i true)) w (Real.exp (-t)) j))

theorem cluster_match (loc : P.Local g q.positive hookTests)
    (cut : ∀ d, 0 < d → J.cut d = s.P d)
    (hw : w 0 = 0) (hu : ‖w‖ = 1) (ℓ : Fin 4 → Λ) (i : Fin 8) :
    heatCompatible J (clusterPair P q ℓ w i) ∧
    ∀ t K : ℝ, 0 < K → Tendsto (fun j => cutAt s K (orderedWord g q.positive P
      (ℓ (siteTag i false)) (ℓ (siteTag i true)) w (Real.exp (-t)) j))
      atTop (𝓝 (clusterPair P q ℓ w i t K)) := by
  choose U hU lU using fun t : ℝ => heat_ordered (q := q) loc hw hu (Real.exp_pos (-t))
    (ℓ (siteTag i false)) (ℓ (siteTag i true))
  have eq (t K : ℝ) (hk : 0 < K) : clusterPair P q ℓ w i t K = U t K :=
    (lU t K hk).limUnder_eq
  refine ⟨?_,fun t K hk => by rw [eq _ _ hk]; exact lU t K hk⟩
  have h : heatCompatible J U := by
    apply heat_field_compatible (P := P) (q := q) (c := 1/2)
      (p := xor (P.parity (ℓ (siteTag i false))) (P.parity (ℓ (siteTag i true)))) cut
    intro t _
    rw [one_div,inv_mul_eq_div]
    exact hU t
  intro t ht d K hd hk
  rw [eq t d hd,eq t K (hd.trans_le hk),h t ht d K hd hk]

theorem cluster_slot_span (cut : ∀ d, 0 < d → J.cut d = s.P d)
    (loc : P.Local g q.positive hookTests) (hw : w 0 = 0) (hu : ‖w‖ = 1)
    (hx : siteComponents P ℓ v x)
    (hs : P.parity (ℓ 0) = false) (ha : P.parity (ℓ 1) = true)
    (he : P.parity (ℓ 2) = true) (hb : P.parity (ℓ 3) = false)
    (i : Fin 8) (est : clusterSpan C s.Ω (wilsonParity i)
      (fun t K => halfDistance (-t) • clusterPair P q ℓ w i t K)) :
    clusterSpan C s.Ω (wilsonParity i)
      (fun t K => halfDistance (-t) • inwardWord x K i t) := by
  obtain ⟨_,lim⟩ := cluster_match (q := q) loc cut hw hu ℓ i
  obtain ⟨Y,_,_,lY⟩ := wilson_correction hw hu hx hs ha he hb i
  refine cluster_convert (cluster_combine est
    (cluster_correction hx i lY) v) ?_
  intro t K hk
  have e : Tendsto (siteBlock 0 x x K i (Real.exp (-t))) atTop
      (𝓝 (clusterPair P q ℓ w i t K + v • Y t K)) := by
    refine ((lim t K hk).add ((lY t K hk).const_smul v)).congr fun j => ?_
    let r := Real.exp (-t)
    have b := restore_slots (cutAt s K) (x j (r/2)) (x j (-(r/2))) v i
    change cutAt s K (siteWord 0 x x i r j) =
      cutAt s K (firstSite v (x j (r/2)) i * secondSite v (x j (-(r/2))) i) + _ at b
    rw [first_component P ℓ hx,second_component P ℓ hx] at b
    exact b.symm
  rw [inwardWord,e.limUnder_eq,smul_add,smul_comm (halfDistance (-t)) v]

theorem cluster_slot (k : ScalarIdentity F one) (hn : C.normalizedUnit one)
    (hg : J.cut 0 s.Ω = (s.Ω:H)) (cut : ∀ d, 0 < d → J.cut d = s.P d)
    (loc : P.Local g q.positive hookTests) (hw : w 0 = 0) (hu : ‖w‖ = 1)
    (hx : siteComponents P ℓ v x)
    (hs : P.parity (ℓ 0) = false) (ha : P.parity (ℓ 1) = true)
    (he : P.parity (ℓ 2) = true) (hb : P.parity (ℓ 3) = false)
    (i : Fin 8) (est : clusterEstimate C s.Ω (wilsonParity i) (clusterPair P q ℓ w i)) :
    clusterSpan C s.Ω (wilsonParity i)
      (fun t K => halfDistance (-t) • inwardWord x K i t) := by
  exact cluster_slot_span cut loc hw hu hx hs ha he hb i
    (cluster_bound k hn hg (cluster_match (q := q) loc cut hw hu ℓ i).1 est)

#print axioms XuGap.EnergyUnits.cluster_slot_span
#print axioms XuGap.EnergyUnits.cluster_match
#print axioms XuGap.EnergyUnits.cluster_slot

end EnergyUnits
end XuGap
