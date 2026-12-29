import XuGap.NativeOriginalE3Terminal948

/-! Original E3 without the closed-graph OperatorLocality premise.
D5/D6 give direct native scaling decay, not the old bounded
observations/affiliation argument. The all-band split and E2 norm
and charge data are unchanged. -/
noncomputable section
open MeasureTheory Filter Topology Set
open scoped ComplexConjugate InnerProductSpace ENNReal Classical
namespace XuGap
set_option maxHeartbeats 1000000
variable {H ι Λ : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H]
  [CompleteSpace H] [Group Λ] [TopologicalSpace Λ] {J : JointSpectrum H}
  (Z : ContinuumSector J Λ ι) (i : TripleIndex → ι)

def OriginalD6PointDecay : Prop :=
  ∀ p : TripleIndex,
    Tendsto (fun E : ℝ => ‖Z.tensorFamily i p E‖ / E^5) (𝓝[>] 0) (𝓝 0)

theorem nativeE3SmallTensor_direct (h : OriginalD6PointDecay Z i) :
    Z.smallTensor i := by
  intro δ hδ
  have e : ∀ᶠ E : ℝ in 𝓝[>] 0, ∀ p : TripleIndex,
      ‖Z.tensorFamily i p E‖ / E^5 < δ :=
    eventually_all.mpr (fun p => (h p).eventually (gt_mem_nhds hδ))
  filter_upwards [self_mem_nhdsWithin, e] with E hE he
  change 0<E at hE
  exact Finset.sup'_le _ _ (fun p _ => ((div_lt_iff₀ (pow_pos hE 5)).mp (he p)).le)

/-- Same E3 terminal conclusion with only the named E1 data and
direct D6 point decay plus E2 stress; no OperatorLocality or
WardLocality hypothesis anywhere in this statement. -/
theorem nativeE3Terminal_direct
    (hi : ∀ p, Z.fields.conjugate (i p)=i p)
    (stress : StressSystem Z.fields i)
    (e1 : OriginalE1ComponentData Z i) (h : OriginalD6PointDecay Z i) :
    ∃ d : ℝ, 0<d ∧ J.HP d=0 ∧
      LinearMap.range (J.cut d).toLinearMap =
        Submodule.span ℂ ({(Z.fields.vacuum:H)} : Set H) ∧
      ∀ p ∈ jointSupport J.μ, p=0 ∨ d^2≤p.1^2-‖p.2‖^2 := by
  exact Z.gap_of_split i stress hi (nativeE3SmallTensor_direct Z i h)
    (by norm_num : (0:ℝ)<1/8) (by norm_num) (nativeE3CommonSplit Z i e1)

#print axioms XuGap.nativeE3SmallTensor_direct
#print axioms XuGap.nativeE3Terminal_direct
end XuGap
