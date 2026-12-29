import WideCount

/-!
# Missing columns and pointwise control on the enlarged patch
-/
noncomputable section
namespace XuGap.MagneticGrid
open scoped InnerProductSpace BigOperators ComplexConjugate
set_option maxHeartbeats 1350000
set_option synthInstance.maxHeartbeats 180000
set_option maxRecDepth 5000

open Finset Submodule Module
open XuGap.MagneticFock947
open XuGap.ActualFiniteSU2OverlapU01 (Site Slot Op Config)
variable {n m k r K : ℕ} {P : Submodule ℂ (Fields n)}
variable {u v w t : Fields n} {f g : Site n → ℝ}

variable [NeZero n] {U : Config n} {B D β : ℝ} {s : Selection}
variable {d : Band U B} {T : BandSlope d}
open Matrix
variable {Z : Reading d m} {c : ℝ}
variable {C : ℝ}
open scoped Matrix.L2OpNorm
open XuGap.NativePTransitions947 (Mat)
variable {A : Config n} {ρ : ℝ}

theorem injective_det (Z : Reading d m)
    (h : Function.Injective (plusRead (physicalPlus n) (occupied d.F))) : Z.D.det ≠ 0 := by
  intro a
  obtain ⟨x,ne,b⟩ := Matrix.exists_mulVec_eq_zero_iff.mpr a
  let v := onFields (d.H+d.C₀) (Z.L x)
  have hv : v ∈ occupied d.F := by
    rw [(band_graph d).2.1]
    exact LinearMap.mem_range_self _ _
  have e : plusRead (physicalPlus n) (occupied d.F) ⟨v,hv⟩ = 0 := by
    change ((physicalPlus n).orthogonalProjection (onFields (d.H+d.C₀) (Z.L x)) : Fields n) = _
    rw [←Z.read,b,map_zero]
  have z : v = 0 := congrArg Subtype.val (h (e.trans (map_zero _).symm))
  have u : Z.L x ∈ occupied d.H := by rw [←Z.source]; exact LinearMap.mem_range_self _ _
  have r := graph_gain _ _ d.hh d.hH d.hc _ u
  change ‖Z.L x‖ ≤ ‖v‖ at r
  rw [z,norm_zero] at r
  exact ne (Z.inj ((norm_le_zero_iff.mp r).trans (map_zero _).symm))

theorem wide_measure (g : wideTime s B n K)
    (p : 0 ≤ D) (h : loops (seam U) (D*(n:ℝ)⁻¹^2))
    (d : Band U B) (q : U ∈ patch (reference s.ε n) ((n:ℝ)⁻¹^4)) :
    finrank ℂ (occupied d.F) + 4 = 6*n^4 ∧
    Function.Injective (plusRead (physicalPlus n) (occupied d.F)) ∧
    measuredPair (missing d.F) physicalJ K ∧
    (∀ u ∈ (missing d.F)ᗮ, ∀ x, ‖u x‖ ≤ complementCost D s*‖bandDirac d.F u‖) := by
  have hn : (1:ℝ) ≤ n := by exact_mod_cast NeZero.one_le
  have e := s.shift.1
  have hd : 0 < s.ε/(96*(n:ℝ)) := by positivity
  have hd' : s.ε/(96*(n:ℝ)) ≤ 1 :=
    (div_le_iff₀ (by positivity)).mpr (by linarith only [hn,s.shift.2.1])
  obtain ⟨proj,ran,_,_⟩ := band_graph d
  obtain ⟨rank,cap,lift⟩ := wide_estimates s g d q
  have b (w) (hw : w ∈ (physicalPlus n)ᗮ) :
      s.ε/(96*(n:ℝ)) * ‖w‖ ≤ ‖(occupied d.F)ᗮ.orthogonalProjection w‖ := by
    rw [occupied_complement_norm d.F proj]
    exact lift w hw
  have four := four_missing _ _ hd hd' b rank
  have comm := graph_reality d.F _ proj ran d.transport
  have pair := capture_pair d.F four cap (zero_pair d.F proj comm)
  rw [physicalPlus_rank] at rank
  refine ⟨rank,read_injective _ _ hd hd' b,pair,?_⟩
  have f : s.ε/(192*n) ≤ s.ε/(96*n) := by gcongr; norm_num
  have z : ∀ u ∈ (missing d.F)ᗮ ⊓ physicalPlus n, s.ε/(192*n)*‖u‖ ≤ ‖onFields d.F u‖ := by
    intro u hu
    rw [←proj,← show s.ε/(96*(n:ℝ))/2 = s.ε/(192*n) by ring]
    exact reduced_lower _ _ hd hd' b u hu
  intro u hu x
  have a := full_floor proj (by positivity) z
    (fun y hy => (mul_le_mul_of_nonneg_right f (norm_nonneg y)).trans (lift y hy)) u hu
  have r : (2*B+1)*(n:ℝ)⁻¹^2 ≤ (96+192/s.ε)*(s.ε/(192*n)) := by
    have w := (div_le_iff₀ e).mp (wide_price g)
    have pn := zero_lt_one.trans_le hn
    calc
      _ ≤ ((n:ℝ)*s.ε/2+n)*(n:ℝ)⁻¹^2 := mul_le_mul_of_nonneg_right
        (by linarith only [w,hn,s.hD,le_abs_self (2*B+s.D)]) (sq_nonneg _)
      _ = _ := by field_simp; ring
  refine (point_graph (size_eight g.1) p h d u x).trans ?_
  rw [complementCost,mul_assoc (pointCost D)]
  apply mul_le_mul_of_nonneg_left _ (pointCost_pos p).le
  linarith only [mul_le_mul_of_nonneg_right r (norm_nonneg u),
    mul_le_mul_of_nonneg_left a (by positivity : 0 ≤ 96+192/s.ε)]

end XuGap.MagneticGrid
end

#print axioms XuGap.MagneticGrid.injective_det
#print axioms XuGap.MagneticGrid.wide_measure
