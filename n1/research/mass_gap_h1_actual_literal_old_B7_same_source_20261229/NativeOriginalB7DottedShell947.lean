import XuGap.NativeCommonShellTransport947
import XuGap.LeftCartan
noncomputable section
namespace XuGap
variable {V : Type*} [AddCommGroup V] [Module ℂ V]

/-- Data equality of two rotation fields follows from equality on
all ten originally registered point-label slots. Proof fields
are irrelevant and no stress field is separately refitted. -/
theorem nativeOriginalRotationFields_data_ext (R U : RotationFields V)
    (hQ : R.Q=U.Q) (hq : R.q=U.q) (hq' : R.q'=U.q')
    (hp : R.p=U.p) (hd : R.d=U.d) (hj : R.j=U.j) (hl : R.l=U.l)
    (hX : R.X=U.X) (hXs : R.Xstar=U.Xstar) (hB : R.B=U.B) : R=U := by
  cases R
  cases U
  simp_all

theorem nativeOriginalRotationFields_dotted_pull (R U : RotationFields V)
    (e : V ≃ₗ[ℂ] V)
    (hQ : ∀ i v, e (U.Q i v) = R.Q i (e v))
    (hq : ∀ v, e (U.q v) = R.q (e v))
    (hq' : ∀ v, e (U.q' v) = R.q' (e v))
    (hp : ∀ i v, e (U.p i v) = R.p i (e v))
    (hd : ∀ i v, e (U.d i v) = R.d i (e v))
    (hj : ∀ i, e (U.j i) = R.j i)
    (hl : ∀ i, e (U.l i) = R.l i)
    (hX : e U.X=R.X) (hXs : e U.Xstar=R.Xstar) (hB : e U.B=R.B) :
    U=R.onFaithful e := by
  apply nativeOriginalRotationFields_data_ext
  · funext i
    apply LinearMap.ext
    intro v
    apply e.injective
    simpa [RotationFields.onFaithful] using hQ i v
  · apply LinearMap.ext
    intro v
    apply e.injective
    simpa [RotationFields.onFaithful] using hq v
  · apply LinearMap.ext
    intro v
    apply e.injective
    simpa [RotationFields.onFaithful] using hq' v
  · funext i
    apply LinearMap.ext
    intro v
    apply e.injective
    simpa [RotationFields.onFaithful] using hp i v
  · funext i
    apply LinearMap.ext
    intro v
    apply e.injective
    simpa [RotationFields.onFaithful] using hd i v
  · funext i
    apply e.injective
    simpa [RotationFields.onFaithful] using hj i
  · funext i
    apply e.injective
    simpa [RotationFields.onFaithful] using hl i
  · apply e.injective
    simpa [RotationFields.onFaithful] using hX
  · apply e.injective
    simpa [RotationFields.onFaithful] using hXs
  · apply e.injective
    simpa [RotationFields.onFaithful] using hB

variable {T W I : Type*} [AddCommGroup T] [Module ℂ T] [AddCommGroup W] [Module ℂ W]
    {R U : RotationFields V} {F : RotationTests T} {φ : T →ₗ[ℂ] V →ₗ[ℂ] W}

/-- Reuse the already checked exact old shell transport. The sole
new field equality is provided by the actual compact dotted-label
action above, not by a hypothesis on the rotated stress integral. -/
def nativeOriginalDottedShell (S : RotationShell R F φ I) (e : V ≃ₗ[ℂ] V)
    (h : U=R.onFaithful e) : RotationShell U F (commonPullMiddle e φ) I :=
  h.symm ▸ S.onFaithful e

theorem nativeOriginalDottedShell_rotation (S : RotationShell R F φ I) (e : V ≃ₗ[ℂ] V)
    (h : U=R.onFaithful e) (comm : ∀ x, e (S.rotation x)=S.rotation (e x)) :
    (nativeOriginalDottedShell S e h).rotation = S.rotation := by
  subst U
  apply LinearMap.ext
  intro x
  apply e.injective
  simpa [nativeOriginalDottedShell,RotationShell.onFaithful] using (comm x).symm

#print axioms XuGap.nativeOriginalRotationFields_data_ext
#print axioms XuGap.nativeOriginalRotationFields_dotted_pull
#print axioms XuGap.nativeOriginalDottedShell
#print axioms XuGap.nativeOriginalDottedShell_rotation
end XuGap
