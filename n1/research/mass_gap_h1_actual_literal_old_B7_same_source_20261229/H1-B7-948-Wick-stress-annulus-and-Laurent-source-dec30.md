# Exact original measured stress phase and annular/seed source

Original physical time t_phys=-i x0 in formal W_E but primary x4=-i t_phys, so x4=-x0. Reflection J as exact ActualOriginalWickReflection851, and same formal reflected primary Θ'_{0k}=-Θ_{4k}, Θ'00=Θ44. Primary upper stress T^00=−Θ44,T^0k=iΘ4k; lower T0k=−iΘ4k=iΘ'0k. Standard lower Pauli transform is U=AΘ'A^T (the same fzStress F κ, κ+2 as A2 calibrated standard lower convention; mirrored κ−2 not used). A time coefficient i corresponds to actual WickPhase -i. Dual coordinate X: A^T X=I, A^T E A=-2 I (exact 947). β=A^T M X=(i/2)(x3,x2,-x1,-x0)=-iG, G=(−x3,−x2,x1,x0)/2 real formal leftPlaneTurn from actual finite orbital registration, derivative i tb.axis diagonalRate. Full literal spin flux = -2β contraction = 2i times ordinary real rotation moment M_G; primary all-center local Ward M_G=i tb.axis O on original common paper source and formal reflected profiles as proven in prior stress note. Thus spin flux=-2 tb.axis, the original FZ physical_flux multiplies iκ, so c=-2iκ (κ+2 gives -4i). Nonzero exact. Independent u10 accepted phase math subject actual typed U and source registration. No hidden extra scalar G or sign; point action nativeMeasuredPointRotation_act rfl. Exact measured stress called in old referenceShell remains in typed assembly under completion, not a claim B2 grade.

Actual Laurent seeds: fixed k,h and pair v,y, true annulus x selected s_n x,0, uniform Expansion Eq2 with fixed sufficiently large varpi so exponent positive after r^{4+k}; common same K, finite fixed span E. Unit cases Taylor separately. See dedicated accepted primary note. The following four author modules passed strict Lean with standard axioms (3,1,3,1 reports respectively) and give literal finite seed and spin flux row algebra:

## NativeOriginalB7LaurentSeed948
```
d8329306c666467a721341e8975c03c4cf046e4cd2b87026c1e50c3dfcaf3c61  NativeOriginalB7LaurentSeed948.lean
2481 NativeOriginalB7LaurentSeed948.lean
import XuGap.NativeOriginalB7PhysicalFit948

noncomputable section
open MeasureTheory Filter Topology Set Metric
open scoped InnerProductSpace ComplexConjugate Classical SchwartzMap FourierTransform
namespace XuGap.NativeSchwartz
open NativeOriginalB7PhysicalAnnulus947
set_option maxHeartbeats 1300000
set_option synthInstance.maxHeartbeats 250000
variable {I V : Type} [AddCommGroup V] [Module ℂ V]
  (A₀ : SiteData I V) (s : ℕ → ℝ) (P₀ : Separated I V)
  (k : ℤ) (h : AnnularShape) (v y : V)
  {N : ℕ} (out : Fin N → V) (c : ℕ → Momentum → Fin N → ℂ)

/-- One fixed actual finite coefficient roster at each off-centre
annular geometry, before varying spectator and radial index. -/
def nativeSeedCoefficient (n : ℕ) (j : Fin N) : ℂ :=
  ((s n : ℂ)^4 * (s n : ℂ)^k) * ∫ x, h.val.val x * c n x j

def nativeSeedValue (n : ℕ) : V :=
  ∑ j, nativeSeedCoefficient s k h c n j • out j

theorem nativeSeedValue_mem (n : ℕ) :
    nativeSeedValue s k h out c n ∈ Submodule.span ℂ (Set.range out) := by
  exact Submodule.sum_mem _ (fun j _=>Submodule.smul_mem _ _ (Submodule.subset_span (mem_range_self j)))

theorem nativeSeedValue_read
    (intC : ∀ n j, Integrable (fun x => h.val.val x * c n x j))
    (n : ℕ) (i : I) :
    P₀.eval i (nativeSeedValue s k h out c n) =
      ((s n : ℂ)^4 * (s n : ℂ)^k) *
        ∫ x, h.val.val x * ∑ j, c n x j * P₀.eval i (out j) := by
  simp only [nativeSeedValue,nativeSeedCoefficient,map_sum,map_smul,smul_eq_mul,
    mul_assoc]
  simp_rw [← Finset.mul_sum]
  congr 1
  simp_rw [Finset.mul_sum]
  rw [integral_finset_sum]
  · rw [Finset.mul_sum]
    apply Finset.sum_congr rfl
    intro j _
    congr 1
    rw [← integral_mul_const]
    simp_rw [mul_assoc]
  · intro j _
    simpa only [mul_assoc] using (intC n j).mul_const (P₀.eval i (out j))

theorem nativeSeedRead
    (n : ℕ) (i : I) (a : siteFits A₀ i (s n)) :
    nativePhysicalRead A₀ s n (familyCutoffJet (fun l => (s l : ℂ)) k h) v y i =
      ((s n : ℂ)^4 * (s n : ℂ)^k) *
        ∫ x, h.val.val x * siteResponse A₀ i (s n) v y x := by
  simp only [nativePhysicalRead_apply,annular_read,familyCutoffJet,familySeed,
    map_smul,LinearMap.smul_apply,Pi.smul_apply,smul_eq_mul,annular_read,shape_read a]
  ring

#print axioms XuGap.NativeSchwartz.nativeSeedValue_mem
#print axioms XuGap.NativeSchwartz.nativeSeedValue_read
#print axioms XuGap.NativeSchwartz.nativeSeedRead
end XuGap.NativeSchwartz
```

## NativeOriginalB7WickFluxCoefficient948
```
c5a29d213bdef939ecaf3ef197dd1c209d7e8c3964506e7023539c50bc25151e  NativeOriginalB7WickFluxCoefficient948.lean
1052 NativeOriginalB7WickFluxCoefficient948.lean
import XuGap.NativeOriginalB7WickVelocity948

noncomputable section
open scoped BigOperators ComplexConjugate
namespace XuGap.NativeOriginalB7WickCartan947

/-- This coefficient expands the full symmetric spin stress flux
on the actual Cartesian Wick derivative and coordinate slots.
The field/stress normalization is a separate physical source. -/
def wickStressFluxCoeff (μ ν ρ l : Fin 4) : ℂ :=
  ∑ a : SpinSlot, ∑ b : SpinSlot, ∑ c : SpinSlot,
    wickA a l * contractedMetric a b * wickA b ν *
      (wickA c μ * leftEigen c.1 * wickX c ρ)

theorem wickStressFluxCoeff_read (μ ν ρ l : Fin 4) :
    wickStressFluxCoeff μ ν ρ l = (if l=ν then -2 else 0) * wickVelocity μ ρ := by
  unfold wickStressFluxCoeff
  simp_rw [← Finset.mul_sum]
  change (∑ a : SpinSlot, ∑ b : SpinSlot, (wickA a l * contractedMetric a b * wickA b ν) * wickVelocity μ ρ) = _
  simp_rw [← Finset.sum_mul]
  rw [wickA_metric]

#print axioms XuGap.NativeOriginalB7WickCartan947.wickStressFluxCoeff_read
end XuGap.NativeOriginalB7WickCartan947
```

## NativeOriginalB7WickAnnularTests948
```
bea639343da1011f19ffe98254d52b8b2e81d20104b779d87646f528fac144a5  NativeOriginalB7WickAnnularTests948.lean
1935 NativeOriginalB7WickAnnularTests948.lean
import XuGap.NativeOriginalB7WickFluxCoefficient948
import D4Bridge.AnnularCartan

noncomputable section
open MeasureTheory Filter Topology Set Metric
open scoped BigOperators ComplexConjugate SchwartzMap InnerProductSpace FourierTransform
namespace XuGap.NativeSchwartz
open NativeOriginalB7WickCartan947
set_option maxHeartbeats 1700000
set_option synthInstance.maxHeartbeats 250000

def nativeCartesianMomentShape (ρ l : Fin 4) : AnnularShape :=
  ⟨realCoordinate ρ * shapePartial (euclidAxis l) annularCut,
    shape_annulus_mul _ (shape_cutoff_deriv _)⟩

theorem nativeWickXGrad (i j k l : Fin 2) :
    annularX i j (annularF k l) =
      ∑ ρ : Fin 4, ∑ μ : Fin 4,
        (wickX (i,j) ρ * wickA (k,l) μ) • nativeCartesianMomentShape ρ μ := by
  apply Subtype.ext
  apply Subtype.ext
  funext x
  fin_cases i <;> fin_cases j <;> fin_cases k <;> fin_cases l <;>
    simp [annularX,annularF,nativeCartesianMomentShape,wickX,wickA,wickPartial,wickCoordinate,
      pauliEntry,wickPhase,Fin.sum_univ_four,Complex.inv_I,smul_smul,smul_eq_mul,
      Submodule.coe_sum,Submodule.coe_smul,Subalgebra.coe_smul,
      Subalgebra.coe_mul,Subalgebra.coe_add,Subalgebra.coe_sub,Pi.add_apply,Pi.sub_apply,
      Pi.smul_apply,Pi.mul_apply] <;> ring

theorem nativeAnnularXi1 (i : Fin 2) (h : AnnularShape) :
    annularCartan.ξ₁ i h = leftEigen i • annularX i 0 h := by
  fin_cases i <;> simp [RotationTests.ξ₁,annularCartan,cartanPath,spinUnit,Pi.single_apply,
    leftEigen,entryWeight]

theorem nativeAnnularXi2 (i : Fin 2) (h : AnnularShape) :
    annularCartan.ξ₂ i h = leftEigen i • annularX i 1 h := by
  fin_cases i <;> simp [RotationTests.ξ₂,annularCartan,cartanPath,spinUnit,Pi.single_apply,
    leftEigen,entryWeight]

#print axioms XuGap.NativeSchwartz.nativeWickXGrad
#print axioms XuGap.NativeSchwartz.nativeAnnularXi1
#print axioms XuGap.NativeSchwartz.nativeAnnularXi2
end XuGap.NativeSchwartz
```

## NativeOriginalB7StressRowSum948
```
c5f12181a914906db991b1bb97e5a90e755f38af0cc4ce028de611e01261846b  NativeOriginalB7StressRowSum948.lean
1529 NativeOriginalB7StressRowSum948.lean
import XuGap.NativeOriginalB7WickAnnularTests948
import D4Bridge.PhysicalRotationFlux

noncomputable section
open MeasureTheory Filter Topology Set Metric
open scoped BigOperators ComplexConjugate SchwartzMap InnerProductSpace FourierTransform
namespace XuGap.NativeSchwartz
open NativeOriginalB7WickCartan947
set_option maxHeartbeats 2500000
set_option synthInstance.maxHeartbeats 250000
variable {V W : Type} [AddCommGroup V] [Module ℂ V]
    [AddCommGroup W] [Module ℂ W]
variable (φ : AnnularShape →ₗ[ℂ] V →ₗ[ℂ] W)
  (U : SpinStress V)

/-- The literal original eight stress entries in each row, with their
actual symmetric stress, are the spin epsilon contraction. -/
def nativeStressRowSum : W :=
  ∑ a : SpinSlot, ∑ b : SpinSlot, ∑ c : SpinSlot,
    (contractedMetric a b * leftEigen c.1) •
      φ (annularX c.1 c.2 (annularF a.1 a.2)) (U c b)

theorem nativeStressRowSum_eq (sym : ∀ x y, U x y=U y x) :
    spinStressFlux annularCartan φ U = nativeStressRowSum φ U := by
  unfold spinStressFlux stressRow nativeStressRowSum
  simp only [nativeAnnularXi1,nativeAnnularXi2]
  simp only [annularCartan, map_smul,
    LinearMap.smul_apply,contractedMetric,leftEigen,entryWeight,
    Fintype.sum_prod_type,Fin.sum_univ_two,spinEps]
  simp [show (0:Fin 2)≠1 by decide,show (1:Fin 2)≠0 by decide]
  simp_rw [sym (0:SpinSlot) (0,1),sym (1,0) (0,1),sym (0:SpinSlot) (1:SpinSlot),sym (1,0) (1:SpinSlot)]
  module

#print axioms XuGap.NativeSchwartz.nativeStressRowSum_eq
end XuGap.NativeSchwartz
```

## Exact standard lower Pauli inversion

NativeOriginalB7WickStress948.lean strict2 3458 bytes SHA256 168b557017a4239bb70c8a9adc086266e92dedec139a9b9361a8d474c886d203. From *same actual* standard lower spinStress U (never a free fitted auxiliary), wickCartesianStress is the literal phase transform of the existing upperStress U. Inversion exact using single-spin Pauli entry/read isomorphism twice, not numerical. Author PASS.
```lean
import XuGap.NativeOriginalB7WickFluxCoefficient948
import XuGap.StressEntry
import D4Bridge.WickSlots

noncomputable section
open scoped BigOperators ComplexConjugate
namespace XuGap.NativeOriginalB7WickCartan947
set_option maxHeartbeats 4500000
set_option synthInstance.maxHeartbeats 200000
open NativeSchwartz
variable {V : Type} [AddCommGroup V] [Module ℂ V]

/-- Actual standard lower stress read continued to the formal
Euclidean axes, x0=-x4(primary), spatial coordinates unchanged. -/
def wickCartesianStress (U : SpinStress V) (μ ν : Fin 4) : V :=
  (wickPhase μ * wickPhase ν) • readTwo U μ ν

theorem wickCartesianStress_fromUpper (U : SpinStress V) (μ ν : Fin 4) :
    wickCartesianStress U μ ν =
      (wickPhase μ * wickPhase ν * (hookSign μ * hookSign ν:ℝ)) • upperStress U μ ν := by
  fin_cases μ <;> fin_cases ν <;>
    simp [wickCartesianStress,upperStress,wickPhase,hookSign,smul_smul]

private theorem wickA_phase (a : SpinSlot) (μ : Fin 4) :
    wickA a μ * wickPhase μ = pauliSlot a μ := by
  rcases a with ⟨i,j⟩
  fin_cases i <;> fin_cases j <;> fin_cases μ <;>
    simp [wickA,wickPhase,pauliEntry,pauliSlot,Complex.inv_I,Complex.I_mul_I]

private theorem pauliEntry_sum (v : Fin 4 → V) (a : SpinSlot) :
    pauliEntry v a.1 a.2 = ∑ μ, pauliSlot a μ • v μ := by
  rcases a with ⟨i,j⟩
  fin_cases i <;> fin_cases j <;>
    simp [pauliEntry,pauliSlot,Fin.sum_univ_four] <;> module

private theorem readTwo_right (U : SpinStress V) (μ : Fin 4) (b : SpinSlot) :
    pauliEntry (fun ν => readTwo U μ ν) b.1 b.2 = pauliRead μ (fun x => U x b) := by
  let F : (Fin 4 → V) →ₗ[ℂ] V := {
    toFun := fun v => ∑ ν, pauliSlot b ν • v ν
    map_add' := by
      intros
      simp [smul_add,Finset.sum_add_distrib]
    map_smul' := by
      intro r v
      simp only [Pi.smul_apply,smul_smul,RingHom.id_apply,Finset.smul_sum]
      simp_rw [mul_comm r] }
  let p : SpinSlot → Fin 4 → V := fun x ν => pauliRead ν (U x)
  have hk : (fun ν => readTwo U μ ν) = pauliRead μ p := by
    funext ν
    exact (pauliRead_map (LinearMap.proj ν) μ p).symm
  rw [pauliEntry_sum]
  change F (fun ν => readTwo U μ ν) = _
  rw [hk]
  change F (pauliRead μ p) = _
  rw [pauliRead_map]
  congr 1
  funext x
  change (∑ ν, pauliSlot b ν • pauliRead ν (U x)) = U x b
  rw [←pauliEntry_sum,spin_entry_read]

/-- No missing transpose or chirality change in this exact
inverse standard lower Pauli read. -/
theorem wickCartesianStress_restore (U : SpinStress V) (a b : SpinSlot) :
    ∑ μ : Fin 4, ∑ ν : Fin 4, (wickA a μ * wickA b ν) • wickCartesianStress U μ ν =
      U a b := by
  calc
    _ = ∑ μ : Fin 4, ∑ ν : Fin 4,
          (pauliSlot a μ * pauliSlot b ν) • readTwo U μ ν := by
      apply Finset.sum_congr rfl
      intro μ _
      apply Finset.sum_congr rfl
      intro ν _
      simp only [wickCartesianStress,smul_smul]
      rw [mul_mul_mul_comm,wickA_phase,wickA_phase]
    _ = ∑ μ : Fin 4, pauliSlot a μ • (∑ ν : Fin 4, pauliSlot b ν • readTwo U μ ν) := by
      simp_rw [Finset.smul_sum,smul_smul]
    _ = U a b := by
      simp_rw [←pauliEntry_sum,readTwo_right]
      exact spin_entry_read (fun x => U x b) a.1 a.2

#print axioms XuGap.NativeOriginalB7WickCartan947.wickCartesianStress_fromUpper
#print axioms XuGap.NativeOriginalB7WickCartan947.wickCartesianStress_restore
end XuGap.NativeOriginalB7WickCartan947
```

## Final same actual Cartesian measured shell

The following author modules now compile strict (1+1+2+5=9 reports) and connect the complete literal original spin row to Cartesian annular G moment, exact physical stress flux and nonzero phase, then actual referenceShell/point rotation/dotted decomposition from the SAME A₀/P₀. The only analytic inputs in final wrapper are actual Cartesian rotationWard and fixed Laurent fit; reviewed primary source notes above derive these in the original common Euclidean source (not extra assumed spin Ward). No replacement FZ tensor. Dotted action and reference rotation are rfl equal to same tb.axis, and physicalFamilyRotationTests.M exactly leftEigen diagonal. Full B2 local grade gated by strict same grouped old endpoint. Exact sources:

## NativeOriginalB7CartesianFlux948
```
2bc00e71ba0edfedf3422514c93c39dbebae0b0be0f9870ee9f5a6a88ccb3db5  NativeOriginalB7CartesianFlux948.lean
2929 NativeOriginalB7CartesianFlux948.lean
import XuGap.NativeOriginalB7StressRowSum948
import XuGap.NativeOriginalB7WickStress948

noncomputable section
open scoped BigOperators ComplexConjugate
namespace XuGap.NativeSchwartz
open NativeOriginalB7WickCartan947
set_option maxHeartbeats 5000000
set_option synthInstance.maxHeartbeats 250000
variable {V W : Type} [AddCommGroup V] [Module ℂ V]
    [AddCommGroup W] [Module ℂ W]

omit [Module ℂ W] in
private theorem swapOne {α β : Type} [Fintype α] [Fintype β]
    (f : α → β → W) : (∑ a, ∑ b, f a b) = ∑ b, ∑ a, f a b :=
  Finset.sum_comm

omit [Module ℂ W] in
private theorem swapDouble {α β γ : Type} [Fintype α] [Fintype β]
    [Fintype γ] (f : α → β → γ → W) :
    (∑ a, ∑ b, ∑ c, f a b c) = ∑ c, ∑ a, ∑ b, f a b c := by
  simp_rw [swapOne (fun b c => f _ b c)]
  exact Finset.sum_comm

omit [Module ℂ W] in
private theorem swapTriple {α β γ δ : Type} [Fintype α] [Fintype β]
    [Fintype γ] [Fintype δ] (f : α → β → γ → δ → W) :
    (∑ a, ∑ b, ∑ c, ∑ d, f a b c d) = ∑ d, ∑ a, ∑ b, ∑ c, f a b c d := by
  simp_rw [swapOne (fun c d => f _ _ c d)]
  simp_rw [swapOne (fun b d => ∑ c, f _ b c d)]
  exact Finset.sum_comm

theorem nativeStressRowSum_cartesian (φ : AnnularShape →ₗ[ℂ] V →ₗ[ℂ] W)
    (U : SpinStress V) :
    nativeStressRowSum φ U = ∑ ρ : Fin 4, ∑ l : Fin 4, ∑ μ : Fin 4, ∑ ν : Fin 4,
      wickStressFluxCoeff μ ν ρ l • φ (nativeCartesianMomentShape ρ l) (wickCartesianStress U μ ν) := by
  unfold nativeStressRowSum
  simp_rw [nativeWickXGrad, ← wickCartesianStress_restore U, map_sum,
    LinearMap.sum_apply, map_smul, LinearMap.smul_apply, Finset.smul_sum, smul_smul]
  calc
    _ = ∑ μ : Fin 4, ∑ ν : Fin 4, ∑ ρ : Fin 4, ∑ l : Fin 4,
          wickStressFluxCoeff μ ν ρ l • φ (nativeCartesianMomentShape ρ l) (wickCartesianStress U μ ν) := by
      rw [swapTriple]
      apply Finset.sum_congr rfl
      intro μ _
      rw [swapTriple]
      apply Finset.sum_congr rfl
      intro ν _
      rw [swapTriple]
      apply Finset.sum_congr rfl
      intro ρ _
      rw [swapTriple]
      apply Finset.sum_congr rfl
      intro l _
      unfold wickStressFluxCoeff
      simp_rw [Finset.sum_smul]
      apply Finset.sum_congr rfl
      intro a _
      apply Finset.sum_congr rfl
      intro b _
      apply Finset.sum_congr rfl
      intro c _
      congr 1
      cases a
      cases c
      ring
    _ = _ := by
      rw [swapTriple]
      calc
        _ = ∑ l : Fin 4, ∑ ρ : Fin 4, ∑ μ : Fin 4, ∑ ν : Fin 4,
              wickStressFluxCoeff μ ν ρ l • φ (nativeCartesianMomentShape ρ l) (wickCartesianStress U μ ν) := by
          apply Finset.sum_congr rfl
          intro l _
          exact swapDouble _
        _ = _ := Finset.sum_comm

#print axioms XuGap.NativeSchwartz.nativeStressRowSum_cartesian
end XuGap.NativeSchwartz
```

## NativeOriginalB7MeasuredStressPhase948
```
36d9f3a0873b385a4c7df0446ef05c02d3b619da0b15eb5b3a88de34bfa327ae  NativeOriginalB7MeasuredStressPhase948.lean
1730 NativeOriginalB7MeasuredStressPhase948.lean
import XuGap.NativeOriginalB7CartesianFlux948
import XuGap.NativeOriginalB7MeasuredReference948

noncomputable section
open MeasureTheory Filter Topology Set Metric
open scoped BigOperators ComplexConjugate SchwartzMap InnerProductSpace FourierTransform
namespace XuGap.NativeSchwartz
open NativeOriginalB7WickCartan947 NativeOriginalB7PhysicalAnnulus947
set_option maxHeartbeats 4000000
set_option synthInstance.maxHeartbeats 250000
variable {V W : Type} [AddCommGroup V] [Module ℂ V]
    [AddCommGroup W] [Module ℂ W]

/-- True real left rotation moment G=(−x3,−x2,x1,x0)/2
on the literal formal-Wick Cartesian stress read. -/
def nativeMeasuredMomentG (φ : AnnularShape →ₗ[ℂ] V →ₗ[ℂ] W)
    (U : SpinStress V) : W := (1/2:ℂ) • ∑ l : Fin 4,
      (φ (nativeCartesianMomentShape 0 l) (wickCartesianStress U 3 l) -
       φ (nativeCartesianMomentShape 3 l) (wickCartesianStress U 0 l) +
       φ (nativeCartesianMomentShape 1 l) (wickCartesianStress U 2 l) -
       φ (nativeCartesianMomentShape 2 l) (wickCartesianStress U 1 l))

theorem nativeMeasuredStress_spinFlux (φ : AnnularShape →ₗ[ℂ] V →ₗ[ℂ] W)
    (U : SpinStress V) (sym : ∀ x y, U x y=U y x) :
    spinStressFlux annularCartan φ U = (2*Complex.I:ℂ) • nativeMeasuredMomentG φ U := by
  rw [nativeStressRowSum_eq φ U sym, nativeStressRowSum_cartesian]
  simp_rw [wickStressFluxCoeff_read,wickVelocity_read]
  unfold nativeMeasuredMomentG
  rw [smul_smul,Finset.smul_sum]
  rw [Finset.sum_comm]
  apply Finset.sum_congr rfl
  intro l _
  simp [Fin.sum_univ_four]
  fin_cases l <;> simp [smul_smul,smul_add,smul_sub] <;> module

#print axioms XuGap.NativeSchwartz.nativeMeasuredStress_spinFlux
end XuGap.NativeSchwartz
```

## NativeOriginalB7MeasuredStressWard948
```
6a50593134116cd9119b010c5e250254d2863b48a8750d8d24991e2f159a7390  NativeOriginalB7MeasuredStressWard948.lean
1967 NativeOriginalB7MeasuredStressWard948.lean
import XuGap.NativeOriginalB7MeasuredStressPhase948

noncomputable section
open MeasureTheory Filter Topology Set Metric
open scoped BigOperators ComplexConjugate SchwartzMap InnerProductSpace FourierTransform
namespace XuGap.NativeSchwartz
set_option maxHeartbeats 3000000
set_option synthInstance.maxHeartbeats 250000
variable {V τ H Λ ι I : Type} [AddCommGroup V] [Module ℂ V]
    [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    [Group Λ]