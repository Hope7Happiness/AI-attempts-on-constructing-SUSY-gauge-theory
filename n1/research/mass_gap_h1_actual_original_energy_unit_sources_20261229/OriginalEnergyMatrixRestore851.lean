import XuGap.ReferencePower
import XuGap.DampKernel

/-! Register the original graph-tested Euclidean boundary remainder on
every actual physical cut. The analytic read and weighted estimate are
the primary Energy/Operators source hypotheses. The operator equality
required by the Wilson words is derived, never an independent hpair. -/
noncomputable section
open Filter Topology
open scoped InnerProductSpace ComplexConjugate
namespace XuGap
variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H]
  (S : JointSpectrum H)

theorem originalEnergy_powerCut_inner (m : ℕ) (c : ℝ) (u v : H) :
    ⟪S.powerCut m c u,v⟫_ℂ = ⟪u,S.powerCut m c v⟫_ℂ := by
  let A := S.cut c + S.axisMoment 0 c
  have ha (x y : H) : ⟪A x,y⟫_ℂ = ⟪x,A y⟫_ℂ := by
    simp only [A,ContinuousLinearMap.add_apply,inner_add_left,inner_add_right,
      (S.cut_band c).hermitian,S.axis_inner]
  have hcomm (n : ℕ) : Commute A (S.powerCut n c) := by
    induction n with
    | zero =>
      change Commute (S.cut c+S.axisMoment 0 c) (S.cut c)
      exact (Commute.refl _).add_left
        (S.cut_comm (momentum_bounded 0 c) c)
    | succ n ih => exact (Commute.refl A).mul_right ih
  induction m generalizing u v with
  | zero => exact (S.cut_band c).hermitian u v
  | succ m ih =>
    change ⟪A (S.powerCut m c u),v⟫_ℂ=⟪u,A (S.powerCut m c v)⟫_ℂ
    rw [ha,ih]
    have eq : S.powerCut m c (A v)=A (S.powerCut m c v) :=
      DFunLike.congr_fun (hcomm m).eq.symm v
    rw [eq]

variable [CompleteSpace H]
variable {V τ Λ ι : Type} [AddCommGroup V] [Module ℂ V]
  [Group Λ] [TopologicalSpace Λ] {Z : ContinuumSector S Λ ι}
  {F : PointMultiplet Z.fields.susy V τ}
  (C : MultipletChart Z F)

/-- A literal analytical matrix reader on actual smooth vectors, e.g.
the common original Euclidean adjacent pair limit (Operators (27)).
The energy bound is for that reader, with the same original local
coefficient and one actual weighted remainder independently of c. -/
theorem originalEnergy_matrix_restore
    (M : ℝ → ℝ → H →L[ℂ] H) (K : ℝ → V)
    (read : ℝ → S.resolution.smooth → S.resolution.smooth → ℂ)
    (hRead : ∀ t c, 0 < c → ∀ u v : H,
      ⟪u,M c (-t) v⟫_ℂ =
        read t ((S.input c).includeBand u) ((S.input c).includeBand v))
    {m : ℕ} {b δ : ℝ}
    (hE : ∀ᶠ t in atTop, ∃ D : H →L[ℂ] H,
      ‖D‖ ≤ b * Real.exp (-δ*t) ∧
      ∀ c, 0 < c → ∀ u v : H,
        read t ((S.input c).includeBand u) ((S.input c).includeBand v) =
          C.point (K t) ((S.input c).includeBand u) ((S.input c).includeBand v) +
          ⟪S.powerCut m c u, D (S.powerCut m c v)⟫_ℂ) :
    ∀ᶠ t in atTop, ∃ D : H →L[ℂ] H,
      ‖D‖ ≤ b * Real.exp (-δ*t) ∧
      ∀ c, 0 < c → M c (-t) = C.full (K t) c + S.restore m D c := by
  filter_upwards [hE] with t he
  obtain ⟨D,hD,hE⟩ := he
  refine ⟨D,hD,?_⟩
  intro c hc
  apply ContinuousLinearMap.ext
  intro v
  apply ext_inner_left ℂ
  intro u
  rw [hRead t c hc u v,hE c hc u v,← C.full_entry (K t) hc u v]
  simp only [ContinuousLinearMap.add_apply,inner_add_right, S.restore_eq,
    ContinuousLinearMap.mul_apply, ← originalEnergy_powerCut_inner S m c]

#print axioms XuGap.originalEnergy_powerCut_inner
#print axioms XuGap.originalEnergy_matrix_restore
end XuGap
