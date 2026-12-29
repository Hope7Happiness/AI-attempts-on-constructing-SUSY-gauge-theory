import XuGap.RotationTests
import Mathlib.LinearAlgebra.TensorProduct.Basic
import Mathlib.LinearAlgebra.Quotient.Basic
noncomputable section
open scoped TensorProduct
namespace XuGap.NativeOriginalB7ShellQuotient947

variable {V T : Type} [AddCommGroup V] [Module ℂ V]
    [AddCommGroup T] [Module ℂ T]
variable (R : RotationFields V) (F : RotationTests T)

def shellFieldDeriv (b : Bool) (i : Fin 2) : Module.End ℂ V :=
  if b then R.d i else R.p i

def shellTestDeriv (b : Bool) (i : Fin 2) : Module.End ℂ T :=
  if b then F.d i else F.p i

def shellRelation (b : Bool) (i : Fin 2) (h : T) (v : V) : T ⊗[ℂ] V :=
  h ⊗ₜ[ℂ] (shellFieldDeriv R b i v) +
    (shellTestDeriv F b i h) ⊗ₜ[ℂ] v

def shellRelations : Submodule ℂ (T ⊗[ℂ] V) :=
  Submodule.span ℂ (Set.range (fun a : Bool × Fin 2 × T × V =>
    shellRelation R F a.1 a.2.1 a.2.2.1 a.2.2.2))

abbrev shellSpace := (T ⊗[ℂ] V) ⧸ shellRelations R F

theorem relation_mem (b : Bool) (i : Fin 2) (h : T) (v : V) :
    shellRelation R F b i h v ∈ shellRelations R F :=
  Submodule.subset_span ⟨(b,i,h,v),rfl⟩

def shellPhi : T →ₗ[ℂ] V →ₗ[ℂ] shellSpace R F :=
  LinearMap.mk₂ ℂ
    (fun h v => (shellRelations R F).mkQ (h ⊗ₜ[ℂ] v))
    (by intros; simp [TensorProduct.add_tmul])
    (by
      intro c h v
      change (shellRelations R F).mkQ ((c • h) ⊗ₜ[ℂ] v) =
        c • (shellRelations R F).mkQ (h ⊗ₜ[ℂ] v)
      rw [← TensorProduct.smul_tmul',map_smul])
    (by intros; simp [TensorProduct.tmul_add])
    (by intros; simp [TensorProduct.tmul_smul])

theorem shellPhi_read (h : T) (v : V) :
    shellPhi R F h v = (shellRelations R F).mkQ (h ⊗ₜ[ℂ] v) := rfl

theorem shellPhi_ibp (b : Bool) (i : Fin 2) (h : T) (v : V) :
    shellPhi R F h (shellFieldDeriv R b i v) =
      -shellPhi R F (shellTestDeriv F b i h) v := by
  apply eq_neg_of_add_eq_zero_left
  rw [shellPhi_read,shellPhi_read,← map_add]
  exact (Submodule.Quotient.mk_eq_zero _).mpr (relation_mem R F b i h v)

/-- Every physical derivative commutes with the actual charge and
parity (proved on the actual PointMultiplet). No assumption about
the stress flux or the Wilson remainder is made by this quotient. -/
theorem shellRelations_stable (A : Module.End ℂ V)
    (hA : ∀ b i v, A (shellFieldDeriv R b i v) = shellFieldDeriv R b i (A v)) :
    shellRelations R F ≤ (shellRelations R F).comap (TensorProduct.map LinearMap.id A) := by
  apply Submodule.span_le.mpr
  rintro _ ⟨⟨b,i,h,v⟩,rfl⟩
  change TensorProduct.map LinearMap.id A (shellRelation R F b i h v) ∈ shellRelations R F
  simp only [shellRelation,map_add,TensorProduct.map_tmul,LinearMap.id_apply,hA]
  exact relation_mem R F b i h (A v)

def shellEnd (A : Module.End ℂ V)
    (hA : ∀ b i v, A (shellFieldDeriv R b i v) = shellFieldDeriv R b i (A v)) :
    Module.End ℂ (shellSpace R F) :=
  (shellRelations R F).mapQ (shellRelations R F)
    (TensorProduct.map LinearMap.id A) (shellRelations_stable R F A hA)

theorem shellEnd_phi (A : Module.End ℂ V) (hA)
    (h : T) (v : V) :
    shellEnd R F A hA (shellPhi R F h v) = shellPhi R F h (A v) := by
  rw [shellPhi_read,shellPhi_read,shellEnd]
  change (shellRelations R F).mkQ ((TensorProduct.map LinearMap.id A) (h ⊗ₜ[ℂ] v)) = _
  rw [TensorProduct.map_tmul,LinearMap.id_apply]

variable {O : Type} [AddCommGroup O] [Module ℂ O]

theorem shellReading_annihilates (L : T →ₗ[ℂ] V →ₗ[ℂ] O)
    (ibp : ∀ b i h v, L h (shellFieldDeriv R b i v) =
      -L (shellTestDeriv F b i h) v) :
    shellRelations R F ≤ LinearMap.ker (TensorProduct.lift L) := by
  apply Submodule.span_le.mpr
  rintro _ ⟨⟨b,i,h,v⟩,rfl⟩
  change shellRelation R F b i h v ∈ LinearMap.ker (TensorProduct.lift L)
  rw [LinearMap.mem_ker,shellRelation,map_add,TensorProduct.lift.tmul,
    TensorProduct.lift.tmul,ibp,neg_add_cancel]

/-- Actual finite physical annular reading annihilates the quotient
by physical IBP, including the invalid-radius zero branch. -/
def shellReading (L : T →ₗ[ℂ] V →ₗ[ℂ] O)
    (ibp : ∀ b i h v, L h (shellFieldDeriv R b i v) =
      -L (shellTestDeriv F b i h) v) :
    shellSpace R F →ₗ[ℂ] O :=
  (shellRelations R F).liftQ (TensorProduct.lift L) (shellReading_annihilates R F L ibp)

theorem shellReading_phi (L : T →ₗ[ℂ] V →ₗ[ℂ] O) (ibp)
    (h : T) (v : V) :
    shellReading R F L ibp (shellPhi R F h v) = L h v := by
  change TensorProduct.lift L (h ⊗ₜ[ℂ] v) = L h v
  rw [TensorProduct.lift.tmul]

#print axioms XuGap.NativeOriginalB7ShellQuotient947.relation_mem
#print axioms XuGap.NativeOriginalB7ShellQuotient947.shellPhi_ibp
#print axioms XuGap.NativeOriginalB7ShellQuotient947.shellRelations_stable
#print axioms XuGap.NativeOriginalB7ShellQuotient947.shellEnd_phi
#print axioms XuGap.NativeOriginalB7ShellQuotient947.shellReading_annihilates
#print axioms XuGap.NativeOriginalB7ShellQuotient947.shellReading_phi
end XuGap.NativeOriginalB7ShellQuotient947
