import XuGap.NativeOriginalB7ShellQuotient947
import XuGap.RotationCollision
noncomputable section
open Filter Topology
namespace XuGap.NativeOriginalB7ShellQuotient947
variable {V T I : Type} [AddCommGroup V] [Module ℂ V]
    [AddCommGroup T] [Module ℂ T]
variable (R : RotationFields V) (F : RotationTests T)
variable (A qSign : Module.End ℂ V)
    (hA : ∀ b i v, A (shellFieldDeriv R b i v) = shellFieldDeriv R b i (A v))
    (hSign : ∀ b i v, qSign (shellFieldDeriv R b i v) = shellFieldDeriv R b i (qSign v))
variable (L : ℕ → T →ₗ[ℂ] V →ₗ[ℂ] V →ₗ[ℂ] I → ℂ)
    (ibp : ∀ n b i h v, L n h (shellFieldDeriv R b i v) =
      -L n (shellTestDeriv F b i h) v)
variable (move : I → I)

theorem shellWard_of_pure
    (ward : ∀ h v O i, ∀ᶠ n in atTop,
      L n h (A v) O i + L n h (qSign v) (A O) i = L n h v O (move i))
    (x : shellSpace R F) (O : V) (i : I) :
    ∀ᶠ n in atTop,
      shellReading R F (L n) (ibp n) (shellEnd R F A hA x) O i +
      shellReading R F (L n) (ibp n) (shellEnd R F qSign hSign x) (A O) i =
      shellReading R F (L n) (ibp n) x O (move i) := by
  refine Submodule.Quotient.induction_on _ x ?_
  intro y
  induction y using TensorProduct.induction_on with
  | zero => exact Eventually.of_forall (fun n => by simp)
  | tmul h v =>
      change ∀ᶠ n in atTop,
        shellReading R F (L n) (ibp n) (shellEnd R F A hA (shellPhi R F h v)) O i +
        shellReading R F (L n) (ibp n) (shellEnd R F qSign hSign (shellPhi R F h v)) (A O) i =
        shellReading R F (L n) (ibp n) (shellPhi R F h v) O (move i)
      simpa only [shellEnd_phi,shellReading_phi] using ward h v O i
  | add y z hy hz =>
      filter_upwards [hy,hz] with n en zn
      simp only [← Submodule.mkQ_apply,map_add,LinearMap.add_apply,Pi.add_apply]
      simp only [← Submodule.mkQ_apply] at en zn
      rw [← en,← zn]
      abel

variable (eval : V →ₗ[ℂ] I → ℂ)

/-- The source fit is kept for each whole physical annular seed and
central field. Finite tensor sums cannot create an n-dependent
truncation or require differentiated remainders. -/
theorem shellWilson_of_pure
    (fit : ∀ h v O, ∃ (E : Submodule ℂ V) (_ : FiniteDimensional ℂ E) (Y : ℕ → E),
      ∀ i, Tendsto (fun n => L n h v O i - eval (Y n) i) atTop (𝓝 0))
    (x : shellSpace R F) (O : V) :
    ∃ (E : Submodule ℂ V) (_ : FiniteDimensional ℂ E) (Y : ℕ → E),
      ∀ i, Tendsto (fun n => shellReading R F (L n) (ibp n) x O i -
        eval (Y n) i) atTop (𝓝 0) := by
  refine Submodule.Quotient.induction_on _ x ?_
  intro y
  induction y using TensorProduct.induction_on with
  | zero =>
      refine ⟨⊥,inferInstance,fun _ => 0,fun i => ?_⟩
      simpa only [← Submodule.mkQ_apply,map_zero,LinearMap.zero_apply,Pi.zero_apply,
        Submodule.coe_zero,sub_zero] using tendsto_const_nhds (x:=0)
  | tmul h v =>
      obtain ⟨E,hE,Y,e⟩ := fit h v O
      refine ⟨E,hE,Y,fun i => ?_⟩
      change Tendsto (fun n => shellReading R F (L n) (ibp n) (shellPhi R F h v) O i -
        eval (Y n) i) atTop (𝓝 0)
      simpa only [shellReading_phi] using e i
  | add y z hy hz =>
      obtain ⟨E,hE,Y,e⟩ := hy
      obtain ⟨G,hG,Z,g⟩ := hz
      letI : FiniteDimensional ℂ E := hE
      letI : FiniteDimensional ℂ G := hG
      refine ⟨E ⊔ G,inferInstance,fun n => ⟨(Y n:V)+(Z n:V),
        Submodule.add_mem _ (Submodule.mem_sup_left (Y n).property)
          (Submodule.mem_sup_right (Z n).property)⟩,
        fun i => ?_⟩
      have t := (e i).add (g i)
      rw [add_zero] at t
      refine t.congr' (Eventually.of_forall fun n => ?_)
      simp only [← Submodule.mkQ_apply,map_add,LinearMap.add_apply,Pi.add_apply]
      abel

#print axioms XuGap.NativeOriginalB7ShellQuotient947.shellWard_of_pure
#print axioms XuGap.NativeOriginalB7ShellQuotient947.shellWilson_of_pure
end XuGap.NativeOriginalB7ShellQuotient947
