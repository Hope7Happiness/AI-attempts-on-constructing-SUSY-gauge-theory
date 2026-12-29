import CommonPairs
import CommonExchange

/-!
# Simultaneous interpolation of ordered pairs at a fixed spatial separation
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

variable {φ : V} {z₀ : Z}
    [MeasurableSpace L] {B₀ : SpinKinematics Z₀.action}
    {R₀ : SpinSlots 1 5 →ₗ[ℂ] V} {encode : Hook.S → τ}
    {M₀ : SpinMultiplet C B₀ R₀}

def commonLabel (F : PointMultiplet Z₀.fields.susy V τ)
    (R : SpinSlots 1 5 →ₗ[ℂ] V) (φ : V) (i : Fin 4) (u : clusterParameter) :=
  radialField F R φ u.1.val u.2.val i

def commonProduct (D : GradedLabels M₀ P q encode) (φ : V) (i j : Fin 4)
    (u : clusterParameter) :=
  clusterOrdered D (clusterGrade i) (clusterGrade j)
    (commonLabel F R₀ φ i u) (commonLabel F R₀ φ j u)

omit [MeasurableSpace L] in
theorem CommonDirections.raw (d : CommonDirections) (i : Fin 4) (u : clusterParameter)
    (F : PointMultiplet Z₀.fields.susy V τ) (R : SpinSlots 1 5 →ₗ[ℂ] V) (φ : V) :
    (∑ j, d.coeff i u j • commonLabel F R φ i (d.f i j)) = commonLabel F R φ i u := by
  simpa only [clusterColumn,common_field,commonLabel] using d.expand i u F R φ 0 0

theorem common_product (d : CommonPairs) (D : GradedLabels M₀ P q encode)
    (loc : (resolved P).Local g q.positive hookTests) (tst : splitTests C encode)
    (par : ∀ i u, SingleParity F (clusterGrade i) (commonLabel F R₀ φ i u))
    (i j : Fin 4) (u : clusterParameter) (hw : ‖w‖ = 1) (h₀ : w 0 = 0)
    (t K : ℝ) (hk : 0 < K) :
    commonProduct D φ i j u w t K =
      ∑ a, d.weights u a • commonProduct D φ i j (d.test a) w t K := by
  let L := commonLabel F R₀ φ
  let X := fun b c => clusterOrdered D (clusterGrade i) (clusterGrade j)
    (L i (d.f i b)) (L j (d.f j c)) w t K
  have e (y : clusterParameter) : commonProduct D φ i j y w t K =
      ∑ b, d.coeff i y b • ∑ c, d.coeff j y c • X b c :=
    cluster_product (f := fun b => L i (d.f i b)) (f' := fun c => L j (d.f j c))
      (c := d.coeff i y) (c' := d.coeff j y)
      D tst loc h₀ hw (par i y) (fun _ => par i _) (par j y) (fun _ => par j _)
      (d.raw i y F R₀ φ) (d.raw j y F R₀ φ) t K hk
  simp_rw [e]
  exact d.expand_pair u i j X

def commonDisplacement (D : GradedLabels M₀ P q encode) (φ : V)
    (p : Bool) (u : clusterParameter) (w : Momentum) (t K : ℝ) : Op H :=
  if p then commonProduct D φ 2 0 u w t K else
    commonProduct D φ 3 0 u w t K + commonProduct D φ 2 1 u w t K

def commonDifference (D : GradedLabels M₀ P q encode) (φ : V)
    (p : Bool) (u : clusterParameter) (w : Momentum) (t K : ℝ) : Op H :=
  commonDisplacement D φ p u w t K - commonDisplacement D φ p u (-w) t K

theorem common_difference (d : CommonPairs) (D : GradedLabels M₀ P q encode)
    (loc : (resolved P).Local g q.positive hookTests) (tst : splitTests C encode)
    (par : ∀ i u, SingleParity F (clusterGrade i) (commonLabel F R₀ φ i u))
    (p : Bool) (u : clusterParameter) (hw : ‖w‖ = 1) (h₀ : w 0 = 0)
    (t K : ℝ) (hk : 0 < K) :
    commonDifference D φ p u w t K =
      ∑ a, d.weights u a • commonDifference D φ p (d.test a) w t K := by
  have e (w : Momentum) (hw : ‖w‖ = 1) (h₀ : w 0 = 0) :
      commonDisplacement D φ p u w t K =
        ∑ a, d.weights u a • commonDisplacement D φ p (d.test a) w t K := by
    have h (i j : Fin 4) := common_product d D loc tst par i j u hw h₀ t K hk
    cases p
    · simp only [commonDisplacement,Bool.false_eq_true,if_false,smul_add,Finset.sum_add_distrib]
      rw [h 3 0,h 2 1]
    exact h 2 0
  simp only [commonDifference,smul_sub,Finset.sum_sub_distrib]
  rw [e w hw h₀,e (-w) (by rw [norm_neg,hw]) (by simp [h₀])]

#print axioms XuGap.EnergyUnits.CommonDirections.raw
#print axioms XuGap.EnergyUnits.common_product
#print axioms XuGap.EnergyUnits.common_difference

end EnergyUnits
end XuGap
