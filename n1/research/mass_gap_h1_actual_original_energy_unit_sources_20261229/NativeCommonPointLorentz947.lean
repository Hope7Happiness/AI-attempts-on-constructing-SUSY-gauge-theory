import XuGap.NativeCommonAngularTransport947
import XuGap.PointLorentz
import XuGap.SpecialTensor

noncomputable section
namespace XuGap
open scoped ComplexConjugate
variable {V W : Type} [AddCommGroup V] [Module ℂ V]
  [AddCommGroup W] [Module ℂ W]

def commonPullAction {Λ : Type*} [Monoid Λ]
    (e : V ≃ₗ[ℂ] W) (a : Λ →* Module.End ℂ W) : Λ →* Module.End ℂ V where
  toFun g := commonPullEnd e (a g)
  map_one' := by
    ext v
    apply e.injective
    simp
  map_mul' g h := by
    ext v
    apply e.injective
    simp [Module.End.mul_apply]

@[simp] theorem commonPullAction_read {Λ : Type*} [Monoid Λ]
    (e : V ≃ₗ[ℂ] W) (a : Λ →* Module.End ℂ W) (g : Λ) (v : V) :
    e (commonPullAction e a g v) = a g (e v) :=
  commonPullEnd_read e (a g) v

def commonPolar (Q : Fin 2 → Module.End ℂ W) (u : WeylPair) : Module.End ℂ W :=
  spinEval u Q

def commonAxial (J : Fin 2 → Fin 2 → W) (u d : WeylPair) : W :=
  spinEval u (fun i => spinEval d (J i))

variable {H τ : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H]
  [CompleteSpace H]
  {Λ ι : Type} [Group Λ] [TopologicalSpace Λ] [MeasurableSpace Λ]
  {J : JointSpectrum H} {Z : ContinuumSector J Λ ι}
  {F : PointMultiplet Z.fields.susy V τ}

omit [MeasurableSpace Λ] in
theorem read_leftHook_q (e : V ≃ₗ[ℂ] W) (Q : Fin 2 → Module.End ℂ W)
    (hQ : ∀ i v, e (F.Q i v) = Q i (e v)) (u : WeylPair) (v : V) :
    e (F.leftHook.q u v) = commonPolar Q u (e v) := by
  simp [HookFrame.q,PointMultiplet.leftHook,commonPolar,spinEval,hQ]

omit [MeasurableSpace Λ] in
theorem read_rightHook_q (e : V ≃ₗ[ℂ] W) (Q : Fin 2 → Module.End ℂ W)
    (hQ : ∀ i v, e (F.bar i v) = Q i (e v)) (u : WeylPair) (v : V) :
    e (F.rightHook.q u v) = commonPolar Q u (e v) := by
  simp [HookFrame.q,PointMultiplet.rightHook,commonPolar,spinEval,hQ]

omit [MeasurableSpace Λ] in
theorem read_axialState (e : V ≃ₗ[ℂ] W) (R : Fin 2 → Fin 2 → W)
    (hJ : ∀ i j, e (F.J i j) = R i j) (u d : WeylPair) :
    e (F.axialState (u,d)) = commonAxial R u d := by
  change e.toLinearMap (F.axialState (u,d)) = commonAxial R u d
  rw [F.axialState_map e.toLinearMap]
  simp [PointMultiplet.axialForm,commonAxial,spinColumn,spinEval,hJ]

/-- Use the actual common Lorentz representation and its exact original
field/current/charge laws. The physical form and smooth-domain covariance
are the same actual sector inputs, not another representation. -/
def PointLorentz.fromFaithfulCommon
    (C : MultipletChart Z F) (B : SpinKinematics Z.action)
    (e : V ≃ₗ[ℂ] W) (a : Λ →* Module.End ℂ W)
    (Q Qbar : Fin 2 → Module.End ℂ W) (R : Fin 2 → Fin 2 → W)
    (hQ : ∀ i v, e (F.Q i v) = Q i (e v))
    (hb : ∀ i v, e (F.bar i v) = Qbar i (e v))
    (hJ : ∀ i j, e (F.J i j) = R i j)
    (hfield : ∀ g w, C.contravariant g (e.symm w) (e.symm (a g w)))
    (ha : ∀ g u d, a g (commonAxial R u d) =
      commonAxial R (B.matrix g u) (dottedMap (B.matrix g) d))
    (hl : ∀ g u w, a g (commonPolar Q u w) =
      commonPolar Q (B.matrix g u) (a g w))
    (hr : ∀ g u w, a g (commonPolar Qbar u w) =
      commonPolar Qbar (dottedMap (B.matrix g) u) (a g w))
    (hc : ∀ g u x, Z.coreQ (B.matrix g u) (Z.action.transform g x) =
      Z.action.transform g (Z.coreQ u x)) : PointLorentz C B where
  act := commonPullAction e a
  field g v := by
    simpa [commonPullAction,commonPullEnd] using hfield g (e v)
  axial g u d := by
    apply e.injective
    simpa only [commonPullAction_read,read_axialState e R hJ] using ha g u d
  left g u v := by
    apply e.injective
    simpa only [commonPullAction_read,read_leftHook_q e Q hQ] using hl g u (e v)
  right g u v := by
    apply e.injective
    simpa only [commonPullAction_read,read_rightHook_q e Qbar hb] using hr g u (e v)
  charge := hc

#print axioms XuGap.commonPullAction_read
#print axioms XuGap.read_leftHook_q
#print axioms XuGap.read_rightHook_q
#print axioms XuGap.read_axialState
#print axioms XuGap.PointLorentz.fromFaithfulCommon
end XuGap

