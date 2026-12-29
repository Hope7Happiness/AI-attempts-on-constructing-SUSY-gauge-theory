import XuGap.NativeOriginalB7FiniteConstraints948

noncomputable section
open MeasureTheory Filter Topology Set
open scoped InnerProductSpace ComplexConjugate ENNReal Classical
namespace XuGap
attribute [local instance] sphere_compact angularHilbert_finite
variable {V τ H Λ ι I : Type} [AddCommGroup V] [Module ℂ V]
    [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    [Group Λ] [TopologicalSpace Λ] {J : JointSpectrum H}
    {Z : ContinuumSector J Λ ι} {F : PointMultiplet Z.fields.susy V τ}
    {C : MultipletChart Z F} [MeasurableSpace Λ]
    {B : SpinKinematics Z.action} {R : PointLorentz C B}
    (P : PointParity R) (W : PointRotation (F.rightHook.q (spinUnit 1)))
    {d q k : ℕ} (K : OrbitalLift (cartesianModes d) B)
    (out : Fin k → V) (w : V →ₗ[ℂ] SlotSpace q)
    (P₀ : Separated I V)

abbrev NativeCovarianceIndex (I Λ V : Type) (d : ℕ) :=
  I × ((ModeInput d × V × V) ⊕ (Λ × ModeInput d × V × V) ⊕ (V × V))
local notation "Zc" => NativeCanonicalCoordinates d q k
local notation "read" => nativeCanonicalTensorRead out w
local notation "M" => nativeCovariantCoordinates P W K out w

/-- These are original scalar defective action rows read through a
single detecting family of actual spectators. -/
def nativeCovarianceRow : NativeCovarianceIndex I Λ V d → Zc →ₗ[ℂ] ℂ
  | (i,Sum.inl (p,a,b)) =>
      (P₀.eval i).comp ((P.sign.comp (read p a b)) - read p (P.sign a) (P.sign b))
  | (i,Sum.inr (Sum.inl (g,p,a,b))) =>
      (P₀.eval i).comp (((R.act g).comp (read p a b)) -
        read (modeLift (K.T g) p) (R.act g a) (R.act g b))
  | (i,Sum.inr (Sum.inr (a,b))) =>
      (P₀.eval i).comp ((W.act.comp (read (1,0) a b)) -
        read (1,0) (W.act a) b - read (1,0) a (W.act b))

theorem nativeCovarianceRows_iff (z : Zc) :
    z ∈ M ↔ ∀ j, nativeCovarianceRow P W K out w P₀ j z=0 := by
  constructor
  · intro hz j
    obtain ⟨hg,hr,hc⟩ := hz
    rcases j with ⟨i,j⟩
    rcases j with ⟨p,a,b⟩ | ⟨g,p,a,b⟩ | ⟨a,b⟩
    · simp [nativeCovarianceRow,hg]
    · simp [nativeCovarianceRow,hr]
    · simp [nativeCovarianceRow,hc]
  · intro hz
    refine ⟨fun p a b => P₀.detects (fun i => ?_),
      fun g p a b => P₀.detects (fun i => ?_),
      fun a b => P₀.detects (fun i => ?_)⟩
    · have e := hz (i,Sum.inl (p,a,b))
      simp only [nativeCovarianceRow,LinearMap.comp_apply,LinearMap.sub_apply,map_sub] at e
      exact sub_eq_zero.mp e
    · have e := hz (i,Sum.inr (Sum.inl (g,p,a,b)))
      simp only [nativeCovarianceRow,LinearMap.comp_apply,LinearMap.sub_apply,map_sub] at e
      exact sub_eq_zero.mp e
    · have e := hz (i,Sum.inr (Sum.inr (a,b)))
      simp only [nativeCovarianceRow,LinearMap.comp_apply,LinearMap.sub_apply,map_sub] at e
      rw [map_add]
      exact sub_eq_zero.mp (by rw [← sub_sub]; exact e)

/-- There is a fixed finite list of those very scalar rows, with
exactly the full physical covariance submodule as its kernel. -/
theorem nativeCovarianceRows_finite :
    ∃ (m : ℕ) (sel : Fin m → NativeCovarianceIndex I Λ V d), ∀ z,
      z ∈ M ↔ ∀ j, nativeCovarianceRow P W K out w P₀ (sel j) z=0 := by
  obtain ⟨m,sel,hs⟩ := nativeFiniteConstraints (nativeCovarianceRow P W K out w P₀)
  exact ⟨m,sel,fun z => (nativeCovarianceRows_iff P W K out w P₀ z).trans (hs z).symm⟩

theorem nativeCovarianceRows_projection :
    ∃ (m : ℕ) (sel : Fin m → NativeCovarianceIndex I Λ V d)
      (proj : Zc →ₗ[ℂ] Zc) (C₀ : ℝ), 0 ≤ C₀ ∧
      (∀ z, proj z ∈ M) ∧ (∀ z, z ∈ M → proj z=z) ∧
      (∀ z, ‖z-proj z‖ ≤ C₀ * ‖fun j => nativeCovarianceRow P W K out w P₀ (sel j) z‖) := by
  obtain ⟨m,sel,hsel⟩ := nativeCovarianceRows_finite P W K out w P₀
  let A : Zc →ₗ[ℂ] (Fin m → ℂ) := LinearMap.pi (fun j => nativeCovarianceRow P W K out w P₀ (sel j))
  obtain ⟨proj,C₀,hC,hker,hfix,hbound⟩ := nativeConstraintProjection A
  refine ⟨m,sel,proj,C₀,hC,fun z => (hsel _).mpr (fun j => ?_),fun z hz => hfix z ?_,hbound⟩
  · exact congrFun (hker z) j
  · funext j
    exact (hsel z).mp hz j

#print axioms XuGap.nativeCovarianceRows_projection
#print axioms XuGap.nativeCovarianceRows_iff
#print axioms XuGap.nativeCovarianceRows_finite
end XuGap
