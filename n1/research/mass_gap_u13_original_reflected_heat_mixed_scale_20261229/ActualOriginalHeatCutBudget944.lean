import XuGap.KernelLimit
import XuGap.BufferSymbol

/-! Direct original Energy(3)+(6) cut budget. Undo physical heat
at time 1/K only on the same finite band; split low/high K at
exp(t/6) in logarithmic radius t. No D.6-only measured substitute. -/
noncomputable section
open MeasureTheory Filter Topology Set
open scoped ComplexConjugate InnerProductSpace
namespace XuGap
set_option maxHeartbeats 1000000

def nativeHeatTimeSymbol944 (s:ℝ) (p:FourMomentum) : ℂ :=
  Real.exp (-s * max p.1 0)

def nativeHeatUndoSymbol944 (s K:ℝ) (p:FourMomentum) : ℂ :=
  (Real.exp (s * min (max p.1 0) (max K 0)):ℂ) * energySymbol K p

theorem nativeHeatTimeSymbol944_bdd {s:ℝ} (hs:0≤s) :
    BoundedSymbol (nativeHeatTimeSymbol944 s) := by
  refine ⟨by unfold nativeHeatTimeSymbol944; fun_prop,1,fun p=>?_⟩
  rw [nativeHeatTimeSymbol944,Complex.norm_real,Real.norm_of_nonneg (Real.exp_pos _).le,
    Real.exp_le_one_iff]
  exact mul_nonpos_of_nonpos_of_nonneg (neg_nonpos.mpr hs) (le_max_right _ _)

theorem nativeHeatUndoSymbol944_cost {s K:ℝ} (hs:0≤s) (p:FourMomentum):
    ‖nativeHeatUndoSymbol944 s K p‖≤Real.exp (s*max K 0) := by
  rw [nativeHeatUndoSymbol944,norm_mul,Complex.norm_real,Real.norm_of_nonneg (Real.exp_pos _).le]
  exact (mul_le_of_le_one_right (Real.exp_pos _).le (energySymbol_unit _ _)).trans
    (Real.exp_le_exp.mpr (mul_le_mul_of_nonneg_left (min_le_right _ _) hs))

theorem nativeHeatUndoSymbol944_bdd {s:ℝ} (hs:0≤s) (K:ℝ):
    BoundedSymbol (nativeHeatUndoSymbol944 s K) :=
  ⟨Measurable.mul (by fun_prop) (energySymbol_bounded K).1,
    _,nativeHeatUndoSymbol944_cost hs⟩

variable {H:Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H]
    (J:JointSpectrum H)

theorem nativeHeatUndo944 {s K:ℝ} (hs:0≤s) :
    J.read (nativeHeatUndoSymbol944 s K) * J.read (nativeHeatTimeSymbol944 s) = J.cut K := by
  rw [← J.mul (nativeHeatUndoSymbol944_bdd hs K) (nativeHeatTimeSymbol944_bdd hs),JointSpectrum.cut]
  apply congrArg J.read
  funext p
  by_cases h:p.1≤K
  · rw [nativeHeatUndoSymbol944,nativeHeatTimeSymbol944,energySymbol,if_pos h,
      min_eq_left (max_le_max h le_rfl),mul_one,← Complex.ofReal_mul,← Real.exp_add]
    simp [neg_mul]
  · simp [nativeHeatUndoSymbol944,energySymbol,h]

theorem nativeHeatCutUndo944 {K:ℝ} (hK:1≤K) (D:H→L[ℂ]H)
    (hCut:compressed (J.cut K) D=D) :
    ‖D‖≤Real.exp 1 * ‖J.read (nativeHeatTimeSymbol944 (1/K)) * D *
      J.read (nativeHeatTimeSymbol944 (1/K))‖ * Real.exp 1 := by
  have hKpos:0<K:=zero_lt_one.trans_le hK
  have hs:0≤1/K:=by positivity
  let U:=J.read (nativeHeatUndoSymbol944 (1/K) K)
  let E:=J.read (nativeHeatTimeSymbol944 (1/K))
  have hUE:U*E=J.cut K:=nativeHeatUndo944 J hs
  have hEU:E*U=J.cut K:=
    ((J.borel_commute (nativeHeatTimeSymbol944_bdd hs) (nativeHeatUndoSymbol944_bdd hs K)).eq).trans hUE
  have hU:‖U‖≤Real.exp 1:=by
    have h:=J.cost (nativeHeatUndoSymbol944_bdd hs K) _ (nativeHeatUndoSymbol944_cost hs)
    simpa only [U,max_eq_left hKpos.le,div_mul_cancel₀ 1 hKpos.ne'] using h
  have e:U*(E*D*E)*U=D:=by
    rw [← mul_assoc U (E*D) E,← mul_assoc U E D,hUE,mul_assoc _ E U,hEU,← compressed,hCut]
  calc
    ‖D‖ = ‖U*(E*D*E)*U‖ := congrArg norm e.symm
    _ ≤ Real.exp 1*‖E*D*E‖*Real.exp 1 :=
      (norm_mul_le _ _).trans (mul_le_mul
        ((norm_mul_le _ _).trans (mul_le_mul_of_nonneg_right hU (norm_nonneg _)))
        hU (norm_nonneg _) (by positivity))

/-- At the high-energy end the very same crude physical heat bound is
absorbed into one extra polynomial order. t is minus log radius. -/
theorem nativeHeatHighAbsorb944 {t K N δ:ℝ} {b:ℕ}
    (ht:0≤t) (hK:Real.exp (t/6)≤K)
    (hb:6*(N+δ)≤(b:ℝ)) :
    Real.exp (N*t)≤Real.exp (-δ*t)*K^b := by
  have e : Real.exp ((N+δ)*t) ≤ (Real.exp (t/6))^b := by
    rw [← Real.exp_nat_mul]
    apply Real.exp_le_exp.mpr
    nlinarith [mul_nonneg (sub_nonneg.mpr hb) ht]
  have p:=e.trans (pow_le_pow_left₀ (Real.exp_pos _).le hK b)
  have eq:Real.exp (N*t)=Real.exp (-δ*t)*Real.exp ((N+δ)*t):=by
    rw [← Real.exp_add]
    congr 1
    ring
  rw [eq]
  exact mul_le_mul_of_nonneg_left p (Real.exp_pos _).le

variable [CompleteSpace H]
variable {D:ℝ→H→L[ℂ]H} (coh:CoherentSlice J physicalUnit D)
variable {t δ N A B:ℝ} (ht:0≤t) (hA:0≤A) (hB:0≤B) {m b:ℕ}
    (hb:6*(N+δ)≤(b:ℝ))
local notation "Q" K => J.read (nativeHeatTimeSymbol944 (1/K)) * D K * J.read (nativeHeatTimeSymbol944 (1/K))
omit [CompleteSpace H] in
include coh ht hA hB hb in
/- Both original heat estimates at time 1/K imply a single polynomial
budget at all positive integer cuts, with unchanged physical radius. -/
theorem nativeHeatCutGrowth944
    (low:∀ K:ℝ,1≤K→K≤Real.exp (t/6)→‖Q K‖≤A*Real.exp (-δ*t)*K^m)
    (crude:∀ K:ℝ,1≤K→‖Q K‖≤B*Real.exp (N*t)*K^m) :
    SliceGrowth D (m+b) (Real.exp 1*(A+B)*Real.exp (-δ*t)*Real.exp 1) := by
  constructor
  · positivity
  intro j
  let K:ℝ:=1+(j:ℝ)
  have hK:1≤K:=le_add_of_nonneg_right (show (0:ℝ)≤(j:ℝ) by positivity)
  have kc:0<K:=zero_lt_one.trans_le hK
  have hD:compressed (J.cut K) (D K)=D K:=by
    simpa [physicalUnit] using coh kc (le_refl K)
  have hU:=nativeHeatCutUndo944 J hK (D K) hD
  have hQ:‖Q K‖≤(A+B)*Real.exp (-δ*t)*K^(m+b):=by
    by_cases h:K≤Real.exp (t/6)
    · refine (low K hK h).trans ?_
      rw [pow_add]
      have ha:A*Real.exp (-δ*t)≤(A+B)*Real.exp (-δ*t):=by
        exact mul_le_mul_of_nonneg_right (le_add_of_nonneg_right hB) (Real.exp_pos _).le
      have hp:K^m≤K^m*K^b:=le_mul_of_one_le_right (by positivity) (one_le_pow₀ hK)
      exact mul_le_mul ha hp (by positivity) (by positivity)
    · have hp:=nativeHeatHighAbsorb944 ht (le_of_not_ge h) hb
      refine (crude K hK).trans ?_
      rw [pow_add]
      calc
        B*Real.exp (N*t)*K^m ≤ B*(Real.exp (-δ*t)*K^b)*K^m :=
          mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_left hp hB) (by positivity)
        _ = B*Real.exp (-δ*t)*(K^m*K^b) := by ring
        _ ≤ _ := mul_le_mul_of_nonneg_right
          (mul_le_mul_of_nonneg_right (le_add_of_nonneg_left hA) (Real.exp_pos _).le) (by positivity)
  exact hU.trans ((mul_le_mul_of_nonneg_right
    (mul_le_mul_of_nonneg_left hQ (Real.exp_pos _).le) (Real.exp_pos _).le).trans_eq (by ring))

include coh ht hA hB hb in
/- The restored kernel is the same original positive-cut family, not
an independently fitted bounded operator. -/
theorem nativeHeatCutRealize944
    (low:∀ K:ℝ,1≤K→K≤Real.exp (t/6)→‖Q K‖≤A*Real.exp (-δ*t)*K^m)
    (crude:∀ K:ℝ,1≤K→‖Q K‖≤B*Real.exp (N*t)*K^m) :
    let C:=Real.exp 1*(A+B)*Real.exp (-δ*t)*Real.exp 1
    ∃ Y:H→L[ℂ]H,
      Tendsto (J.dampedCut (m+b+2) D) atTop (𝓝 Y) ∧
      (∀ c,0<c→J.restore (m+b+2) Y c=D c) ∧
      ‖Y‖≤C + ∑' i,dampBill C (m+b) i :=
  (nativeHeatCutGrowth944 J coh ht hA hB hb low crude).realize coh

include coh ht hA hB hb in
theorem nativeHeatCutRealizeDecay944
    (low:∀ K:ℝ,1≤K→K≤Real.exp (t/6)→‖Q K‖≤A*Real.exp (-δ*t)*K^m)
    (crude:∀ K:ℝ,1≤K→‖Q K‖≤B*Real.exp (N*t)*K^m) :
    let Bnd:=Real.exp 1*(A+B)*Real.exp 1*
      (1+2*(2:ℝ)^(m+b)*∑' i:ℕ,1/(1+(i:ℝ))^2)
    ∃ Y:H→L[ℂ]H,
      Tendsto (J.dampedCut (m+b+2) D) atTop (𝓝 Y) ∧
      (∀ c,0<c→J.restore (m+b+2) Y c=D c) ∧
      ‖Y‖≤Bnd*Real.exp (-δ*t) := by
  obtain ⟨Y,hY,hRestore,hNorm⟩ := nativeHeatCutRealize944 J coh ht hA hB hb low crude
  refine ⟨Y,hY,hRestore,hNorm.trans_eq ?_⟩
  simp only [dampBill,tsum_mul_left]
  ring

#print axioms XuGap.nativeHeatCutRealizeDecay944
#print axioms XuGap.nativeHeatCutUndo944
#print axioms XuGap.nativeHeatHighAbsorb944
#print axioms XuGap.nativeHeatCutGrowth944
#print axioms XuGap.nativeHeatCutRealize944
end XuGap
