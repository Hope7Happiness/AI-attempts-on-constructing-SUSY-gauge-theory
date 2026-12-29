import XuGap.KernelCoordinates
import XuGap.SlotTable
import XuGap.RadialTable

/-! One literal finite coordinate realization of the original equivariant
Expansion/Energy(20) coefficient polynomial, before any tail-germ
repair. Real angular monomials use the official complex-linear reader. -/
noncomputable section
open MeasureTheory Filter Topology Set
open scoped InnerProductSpace ComplexConjugate ENNReal Classical
namespace XuGap
attribute [local instance] sphere_compact angularHilbert_finite
variable {V:Type} [AddCommGroup V] [Module ℂ V] {d m k:ℕ}

abbrev OriginalCoeffIndex (d m k:ℕ) := AngleIndex d × Fin m × Fin m × Fin k

def originalCoeffRow (d m k:ℕ) :=
  (Fintype.equivFin (OriginalCoeffIndex d m k)).symm

def originalCoeffPair (i j:Fin m) (v:V) : SlotPairing m V :=
  (LinearMap.proj i).smulRight ((LinearMap.proj j).smulRight v)

theorem originalCoeffPair_apply (i j:Fin m) (v:V) (x y:SlotSpace m) :
    originalCoeffPair i j v x y = x i • y j • v := rfl

/-- The scalar radial coefficient arrays are the fixed tensor coordinates
of the actual original equivariant coefficient, including the identity. -/
def originalCoefficientTable
    (out:Fin k→V) (c:OriginalCoeffIndex d m k→ℝ→ℂ) :
    SlotTable (AngularHilbert d) V m where
  n := Fintype.card (OriginalCoeffIndex d m k)
  c j := c (originalCoeffRow d m k j)
  op j := let a := originalCoeffRow d m k j
          (monomialReader a.1).smulRight (originalCoeffPair a.2.1 a.2.2.1 (out a.2.2.2))

theorem originalCoefficientTable_read
    (out:Fin k→V) (c:OriginalCoeffIndex d m k→ℝ→ℂ)
    (w:V→ₗ[ℂ] SlotSpace m) (a b:V) (ω:UnitSphere₃) (t:ℝ) :
    ((originalCoefficientTable out c).extend w).value a b (sphereInput d ω) t =
    ∑ j:OriginalCoeffIndex d m k,
      c j t • indexedMonomial d j.1 ω • w a j.2.1 • w b j.2.2.1 • out j.2.2.2 := by
  unfold WilsonTable.value
  simp only [originalCoefficientTable,SlotTable.extend_apply,LinearMap.smulRight_apply,
    monomialReader_apply,LinearMap.smul_apply,originalCoeffPair_apply]
  exact (originalCoeffRow d m k).sum_comp (fun j:OriginalCoeffIndex d m k =>
      c j t • indexedMonomial d j.1 ω • w a j.2.1 • w b j.2.2.1 • out j.2.2.2)

theorem originalCoefficientTable_integrable
    (out:Fin k→V) (c:OriginalCoeffIndex d m k→ℝ→ℂ)
    (w:V→ₗ[ℂ] SlotSpace m) (hc:∀ j,Continuous (c j)) :
    ((originalCoefficientTable out c).extend w).integrable := by
  intro j t ht
  exact (hc (originalCoeffRow d m k j)).intervalIntegrable 0 t

#print axioms XuGap.originalCoeffPair_apply
#print axioms XuGap.originalCoefficientTable_read
#print axioms XuGap.originalCoefficientTable_integrable
end XuGap
