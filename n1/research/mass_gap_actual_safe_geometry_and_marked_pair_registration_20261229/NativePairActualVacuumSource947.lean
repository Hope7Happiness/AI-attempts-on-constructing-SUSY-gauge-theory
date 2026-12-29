import XuGap.NativePairActualRawMarginalRN947
import XuGap.NativePairMarginalIntegral947
import Mathlib.MeasureTheory.Measure.OpenPos
import Mathlib.Analysis.SpecialFunctions.Exp
namespace XuGap.NativePairActualVacuumSource947
noncomputable section
open MeasureTheory Set
open XuGap.NativePairMarginalIntegral947
open scoped ENNReal BigOperators
variable {X Ω:Type*} [TopologicalSpace X] [MeasurableSpace X] [MeasurableSpace Ω]

/-- Original First boxes flat P occupied determinant and gauge floor.
Unlike the magnetic numerator, the flat color-seam mesh has no
missing columns, and the exponent is full rank 6n^4. -/
def vacuumFloor (C x c:ℝ) (n:ℕ):ℝ:=
  Real.exp (-C*(1+x)*(n:ℝ)^4)*(c/(2*(n:ℝ)))^(6*n^4)/2

def vacuumCeiling (C x:ℝ) (n:ℕ):ℝ:=
  Real.exp (C*(1+x)*(n:ℝ)^4)

theorem vacuumFloor_pos (C x c:ℝ) (n:ℕ) [NeZero n] (hc:0<c):
    0<vacuumFloor C x c n:=by
  unfold vacuumFloor
  have hn:0<(n:ℝ):=by exact_mod_cast Nat.pos_of_ne_zero (NeZero.ne n)
  positivity

theorem vacuumFlat_point_floor (C x c:ℝ) (n:ℕ) [NeZero n] (hc:0<c)
    (G A R K:ℝ)
    (hG:Real.exp (-C*(1+x)*(n:ℝ)^4)≤G)
    (hA:(c/(2*(n:ℝ)))^(6*n^4)≤A)
    (hRel:|R-1|≤1/2) (hK:K=G*A*R):
    vacuumFloor C x c n≤K:=by
  unfold vacuumFloor
  rw [hK]
  have hn:0<(n:ℝ):=by exact_mod_cast Nat.pos_of_ne_zero (NeZero.ne n)
  have hA0:0≤(c/(2*(n:ℝ)))^(6*n^4):=by positivity
  have hG0:0≤G:=(Real.exp_pos _).le.trans hG
  have hR:1/2≤R:=by have h:=neg_le_abs (R-1); linarith
  have hGA:=mul_le_mul hG hA hA0 hG0
  calc
    _=Real.exp (-C*(1+x)*(n:ℝ)^4)*(c/(2*(n:ℝ)))^(6*n^4)*(1/2):=by ring
    _≤_:=mul_le_mul hGA hR (by norm_num) (mul_nonneg hG0 (hA0.trans hA))

/-- Original companion vacuum source on the SAME fixed terminal Haar
space, separate flat patch, same scalar compensation. Relative read
and absolute majorant are the original First boxes primitive bounds,
not an assumed lower/upper on the integrated denominator. -/
structure ActualPairVacuumSource (μ:Measure X) (Aflat:Set X)
    (n:ℕ) (C x c:ℝ) (Zcomp:ℝ) where
  raw:Measure Ω
  hfinite:IsFiniteMeasure raw
  terminal:Ω→X
  hterminal:Measurable terminal
  hAC:raw.map terminal ≪ μ
  K:X→ℝ
  hDensity:K =ᵐ[μ] fun U=>((raw.map terminal).rnDeriv μ U).toReal
  hRawMass:Zcomp=raw.real Set.univ
  G:X→ℝ
  Aocc:X→ℝ
  R:X→ℝ
  hG:∀ U∈Aflat,Real.exp (-C*(1+x)*(n:ℝ)^4)≤G U
  hA:∀ U∈Aflat,(c/(2*(n:ℝ)))^(6*n^4)≤Aocc U
  hRel:∀ U∈Aflat,|R U-1|≤1/2
  hK:∀ U∈Aflat,K U=G U*Aocc U*R U
  hAbsolute:∀ᵐ U ∂μ,‖K U‖≤vacuumCeiling C x n

theorem ActualPairVacuumSource.bounds
    {μ:Measure X} [IsProbabilityMeasure μ] [Measure.IsOpenPosMeasure μ]
    {Aflat:Set X} (hA:MeasurableSet Aflat) (ho:IsOpen Aflat) (hne:Aflat.Nonempty)
    {n:ℕ} [NeZero n] {C x c Zcomp:ℝ} (hc:0<c)
    (V:ActualPairVacuumSource (Ω:=Ω) μ Aflat n C x c Zcomp):
    0<Zcomp ∧ Zcomp≤vacuumCeiling C x n:=by
  letI:IsFiniteMeasure V.raw:=V.hfinite
  have hI:Integrable V.K μ:=Measure.integrable_toReal_rnDeriv.congr V.hDensity.symm
  have hNon:∀ᵐ U ∂μ,0≤V.K U:=by
    filter_upwards [V.hDensity] with U hU
    rw [hU];exact ENNReal.toReal_nonneg
  have hZ:∫ U,V.K U ∂μ=Zcomp:=by
    calc
      _=∫ U,((V.raw.map V.terminal).rnDeriv μ U).toReal ∂μ:=integral_congr_ae V.hDensity
      _=(V.raw.map V.terminal).real Set.univ:=Measure.integral_toReal_rnDeriv V.hAC
      _=V.raw.real Set.univ:=by
        rw [measureReal_def,measureReal_def,Measure.map_apply V.hterminal MeasurableSet.univ,preimage_univ]
      _=Zcomp:=V.hRawMass.symm
  have hLow:=compensated_roster_patch (I:=Fin 1) μ Aflat hA (fun _=>V.K)
      (vacuumFloor C x c n) (vacuumFloor_pos C x c n hc) (fun _=>hI)
      (by filter_upwards [hNon] with U hU i; exact hU)
      (by intro U hU
          simpa only [Fin.sum_univ_one] using vacuumFlat_point_floor C x c n hc
            (V.G U) (V.Aocc U) (V.R U) (V.K U)
              (V.hG U hU) (V.hA U hU) (V.hRel U hU) (V.hK U hU))
  have hLow':vacuumFloor C x c n*μ.real Aflat≤Zcomp:=by
    simpa only [Fin.sum_univ_one,hZ] using hLow
  have hPos:0<μ.real Aflat:=ENNReal.toReal_pos (ho.measure_ne_zero μ hne) (measure_ne_top μ Aflat)
  refine ⟨(mul_pos (vacuumFloor_pos C x c n hc) hPos).trans_le hLow',?_⟩
  rw [←hZ]
  have hi:Integrable (fun _:X=>vacuumCeiling C x n) μ:=integrable_const _
  have hle:V.K≤ᵐ[μ](fun _=>vacuumCeiling C x n):=by
    filter_upwards [V.hAbsolute] with U hU
    exact (le_abs_self _).trans (by simpa [Real.norm_eq_abs] using hU)
  calc
    _≤∫ _:X,vacuumCeiling C x n ∂μ:=integral_mono_ae hI hi hle
    _=_:=by simp [integral_const,measureReal_def,measure_univ]

end
end XuGap.NativePairActualVacuumSource947
#print axioms XuGap.NativePairActualVacuumSource947.vacuumFloor_pos
#print axioms XuGap.NativePairActualVacuumSource947.vacuumFlat_point_floor
#print axioms XuGap.NativePairActualVacuumSource947.ActualPairVacuumSource.bounds
