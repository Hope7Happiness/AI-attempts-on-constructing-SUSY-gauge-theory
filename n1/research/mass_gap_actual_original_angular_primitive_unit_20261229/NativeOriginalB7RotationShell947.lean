import XuGap.NativeOriginalB7ShellWardFit947
noncomputable section
open Filter Topology
namespace XuGap.NativeOriginalB7ShellQuotient947
variable {V T I : Type} [AddCommGroup V] [Module ℂ V]
    [AddCommGroup T] [Module ℂ T]
variable (R : RotationFields V) (F : RotationTests T)
variable (L : ℕ → T →ₗ[ℂ] V →ₗ[ℂ] V →ₗ[ℂ] I → ℂ)
    (ibp : ∀ n b i h v, L n h (shellFieldDeriv R b i v) =
      -L n (shellTestDeriv F b i h) v)

def rawFluxRow (n : ℕ) (O : V) (k : I) (i : Fin 2) : ℂ :=
  (L n (F.ξ₁ i (F.df 1)) (R.Tpp i 0) O k -
    L n (F.ξ₁ i (F.df 0)) (R.Tpp i 1) O k) -
  (L n (F.ξ₁ i (F.pf 1)) (R.Tpm i 0) O k -
    L n (F.ξ₁ i (F.pf 0)) (R.Tpm i 1) O k) +
  (L n (F.ξ₂ i (F.df 1)) (R.Tpm 0 i) O k -
    L n (F.ξ₂ i (F.df 0)) (R.Tpm 1 i) O k) -
  (L n (F.ξ₂ i (F.pf 1)) (R.Tmm i 0) O k -
    L n (F.ξ₂ i (F.pf 0)) (R.Tmm i 1) O k)

theorem rawFlux_exact (n : ℕ) (O : V) (k : I) :
    shellReading R F (L n) (ibp n) (R.flux F (shellPhi R F)) O k =
      rawFluxRow R F L n O k 0 + rawFluxRow R F L n O k 1 := by
  simp only [RotationFields.flux,RotationFields.fluxRow,rawFluxRow,map_add,map_sub,
    LinearMap.add_apply,LinearMap.sub_apply,Pi.add_apply,Pi.sub_apply,shellReading_phi]

variable (sign rotation : Module.End ℂ V)
    (hqCommute : ∀ b i v, R.q (shellFieldDeriv R b i v) = shellFieldDeriv R b i (R.q v))
    (hsCommute : ∀ b i v, sign (shellFieldDeriv R b i v) = shellFieldDeriv R b i (sign v))
    (eval : V →ₗ[ℂ] I → ℂ) (separates : Function.Injective eval) (move : I → I)
    (c : ℂ) (hc : c ≠ 0)

/-- Actual physical radius-family shell. It is assembled from the
literal pure separated Ward, whole-profile Wilson and full finite
measured flux, rather than the weaker #1388 q-closed limit. -/
def nativeOriginalRotationShell
    (point : ∀ Y i, eval (R.q Y) i = eval Y (move i))
    (ward : ∀ h v O i, ∀ᶠ n in atTop,
      L n h (R.q v) O i + L n h (sign v) (R.q O) i = L n h v O (move i))
    (flux : ∀ O i, ∀ᶠ n in atTop,
      rawFluxRow R F L n O i 0 + rawFluxRow R F L n O i 1 = eval (c • rotation O) i)
    (fit : ∀ h v O, ∃ (E : Submodule ℂ V) (_ : FiniteDimensional ℂ E) (Y : ℕ → E),
      ∀ i, Tendsto (fun n => L n h v O i - eval (Y n) i) atTop (𝓝 0)) :
    RotationShell R F (shellPhi R F) I where
  qShell := shellEnd R F R.q hqCommute
  sign := shellEnd R F sign hsCommute
  rotation := rotation
  c := c
  hc := hc
  hq h v := (shellEnd_phi R F R.q hqCommute h v).symm
  hp i h v := shellPhi_ibp R F false i h v
  hd i h v := shellPhi_ibp R F true i h v
  eval := eval
  separates := separates
  probe n := shellReading R F (L n) (ibp n)
  move := move
  pointWard := point
  shellWard := shellWard_of_pure R F R.q sign hqCommute hsCommute L ibp move ward
  rotationWard O i := by
    filter_upwards [flux O i] with n hn
    rw [rawFlux_exact R F L ibp n O i]
    exact hn
  wilson := shellWilson_of_pure R F L ibp eval fit

#print axioms XuGap.NativeOriginalB7ShellQuotient947.rawFlux_exact
#print axioms XuGap.NativeOriginalB7ShellQuotient947.nativeOriginalRotationShell
end XuGap.NativeOriginalB7ShellQuotient947
