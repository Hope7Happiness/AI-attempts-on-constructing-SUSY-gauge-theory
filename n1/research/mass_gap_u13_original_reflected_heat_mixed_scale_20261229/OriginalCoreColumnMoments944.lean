import XuGap.FieldClosure
import XuGap.DyadicGrowth

/-! The physical reflected column may initially be an unbounded operator
on the common smooth core. Exact formal adjoint and dyadic moment estimates
suffice for its norm bound. No boundedness is assumed before taking roots. -/
noncomputable section
open MeasureTheory Filter Topology Set
open scoped ComplexConjugate InnerProductSpace
namespace XuGap
set_option maxHeartbeats 1000000
variable {H:Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H]
    {D:Submodule ℂ H} (A:CoreField D)

def coreColumnGram944 : Module.End ℂ D := A.back * A.act

theorem coreColumnGramSym944 (x y:D):
    ⟪(coreColumnGram944 A x:H),(y:H)⟫_ℂ=
      ⟪(x:H),(coreColumnGram944 A y:H)⟫_ℂ := by
  change ⟪(A.back (A.act x):H),(y:H)⟫_ℂ=⟪(x:H),(A.back (A.act y):H)⟫_ℂ
  have er:=A.reverse.formal (A.act x) y
  change ⟪(A.back (A.act x):H),(y:H)⟫_ℂ=⟪(A.act x:H),(A.act y:H)⟫_ℂ at er
  exact er.trans (A.formal x (A.act y))

theorem coreColumnGramPowSym944 (n:ℕ) (x y:D):
    ⟪(((coreColumnGram944 A)^n) x:H),(y:H)⟫_ℂ=
      ⟪(x:H),(((coreColumnGram944 A)^n) y:H)⟫_ℂ := by
  induction n generalizing x y with
  | zero => simp
  | succ n ih =>
    rw [pow_succ',Module.End.mul_apply,coreColumnGramSym944,ih]
    rw [← Module.End.mul_apply,← pow_succ,pow_succ']

theorem coreColumnInitialSchwarz944 (x:D) :
    ‖(A.act x:H)‖^2 ≤ ‖(x:H)‖*‖(coreColumnGram944 A x:H)‖ := by
  have e:=A.formal x (A.act x)
  have h:=congrArg norm e
  rw [inner_self_eq_norm_sq_to_K,norm_pow,RCLike.norm_ofReal,abs_of_nonneg (norm_nonneg _)] at h
  exact h.trans_le (norm_inner_le_norm _ _)

theorem coreColumnPowerSchwarz944 (n:ℕ) (x:D):
    ‖(((coreColumnGram944 A)^n) x:H)‖^2 ≤
      ‖(x:H)‖*‖(((coreColumnGram944 A)^(n+n)) x:H)‖ := by
  have e:=coreColumnGramPowSym944 A n x (((coreColumnGram944 A)^n) x)
  rw [← Module.End.mul_apply,←pow_add] at e
  have h:=congrArg norm e
  rw [inner_self_eq_norm_sq_to_K,norm_pow,RCLike.norm_ofReal,abs_of_nonneg (norm_nonneg _)] at h
  exact h.trans_le (norm_inner_le_norm _ _)

/-- Unit-core vector version of the recursive column estimate (17). -/
theorem coreColumnDyadic944 (x:D) (hx:‖(x:H)‖=1) (i:ℕ):
    ‖(A.act x:H)‖^(2*2^i) ≤ ‖(((coreColumnGram944 A)^(2^i)) x:H)‖ := by
  induction i with
  | zero => simpa [hx] using coreColumnInitialSchwarz944 A x
  | succ i ih =>
    have s := pow_le_pow_left₀ (by positivity : 0≤‖(A.act x:H)‖^(2*2^i)) ih 2
    have h := coreColumnPowerSchwarz944 A (2^i) x
    rw [hx,one_mul] at h
    calc
      ‖(A.act x:H)‖^(2*2^(i+1)) = (‖(A.act x:H)‖^(2*2^i))^2 := by
        rw [←pow_mul,pow_succ]; congr 1; omega
      _ ≤ ‖(((coreColumnGram944 A)^(2^i)) x:H)‖^2 := s
      _ ≤ ‖(((coreColumnGram944 A)^(2^(i+1))) x:H)‖ := by
        simpa [pow_succ,Nat.mul_two] using h

theorem coreColumnDyadicRoot944 (x:D) (hx:‖(x:H)‖=1)
    {ρ C:ℝ} (hρ:0≤ρ) (_hC:0≤C)
    (mom:∀ i:ℕ,
      ‖(((coreColumnGram944 A)^(2^i)) x:H)‖≤C*ρ^(2*2^i)) :
    ‖(A.act x:H)‖≤ρ := by
  by_cases hzero:ρ=0
  · have e:‖(A.act x:H)‖^2≤0:=by
      simpa [hzero] using (coreColumnDyadic944 A x hx 0).trans (mom 0)
    rw [hzero]
    nlinarith [sq_nonneg ‖(A.act x:H)‖]
  have hp:0<ρ:=lt_of_le_of_ne hρ (Ne.symm hzero)
  by_contra! h
  let r:ℝ:=‖(A.act x:H)‖/ρ
  have hr:1<r:=(lt_div_iff₀ hp).mpr (by simpa using h)
  have H (i:ℕ):r^(2*2^i)≤C:=by
    have z:‖(A.act x:H)‖^(2*2^i)≤C*ρ^(2*2^i):=
      (coreColumnDyadic944 A x hx i).trans (mom i)
    unfold r
    rw [div_pow,div_le_iff₀ (by positivity)]
    exact z
  have g:Tendsto (fun i:ℕ=>r^i) atTop atTop:=tendsto_pow_atTop_atTop_of_one_lt hr
  obtain ⟨i,hi⟩ := (g.eventually (eventually_gt_atTop C)).exists
  have aa : ∀ j:ℕ,j≤2^j:=by
    intro j
    induction j with
    | zero => decide
    | succ j ih =>
      rw [pow_succ]
      have p : 0<(2:ℕ)^j := by positivity
      omega
  have a:=aa i
  have e:i≤2*2^i:=by omega
  exact (not_lt_of_ge ((pow_le_pow_right₀ hr.le e).trans (H i))) hi

/-- The source estimates may use a different finite constant for each
unit vector; the resulting operator bound is uniform on the original core. -/
theorem coreColumnMomentBound944 {ρ:ℝ} (hρ:0≤ρ)
    (mom:∀ x:D,‖(x:H)‖=1→∃ C:ℝ,0≤C∧∀ i:ℕ,
      ‖(((coreColumnGram944 A)^(2^i)) x:H)‖≤C*ρ^(2*2^i))
    (x:D) : ‖(A.act x:H)‖≤ρ*‖(x:H)‖ := by
  by_cases hx:x=0
  · simp [hx]
  have hp:0<‖(x:H)‖:=by
    apply norm_pos_iff.mpr
    exact fun e=>hx (Subtype.ext e)
  let y:D:=((‖(x:H)‖:ℂ)⁻¹) • x
  have hy:‖(y:H)‖=1:=by
    change ‖((‖(x:H)‖:ℂ)⁻¹) • (x:H)‖=1
    rw [norm_smul,norm_inv,Complex.norm_real,Real.norm_of_nonneg hp.le,
      inv_mul_cancel₀ hp.ne']
  obtain ⟨C,hC,hM⟩:=mom y hy
  have e:=coreColumnDyadicRoot944 A y hy hρ hC hM
  change ‖(A.act (((‖(x:H)‖:ℂ)⁻¹) • x):H)‖≤ρ at e
  rw [map_smul]
    at e
  change ‖((‖(x:H)‖:ℂ)⁻¹) • (A.act x:H)‖≤ρ at e
  rw [norm_smul,norm_inv,Complex.norm_real,Real.norm_of_nonneg hp.le,←div_eq_inv_mul] at e
  exact (div_le_iff₀ hp).mp e

theorem coreColumnGramSquare944 (n:ℕ) (x:D):
    ‖(((coreColumnGram944 A)^n) x:H)‖^2=
      (⟪(x:H),(((coreColumnGram944 A)^(n+n)) x:H)⟫_ℂ).re := by
  have e:=coreColumnGramPowSym944 A n x (((coreColumnGram944 A)^n) x)
  rw [← Module.End.mul_apply,←pow_add] at e
  have h:=congrArg Complex.re e
  simpa only [inner_self_eq_norm_sq_to_K,← RCLike.ofReal_pow,RCLike.ofReal_re] using h

/-- Direct reflected positive moment conclusion: the original column of
2*(2^i) Gram factors yields the square of the dyadic power norm. -/
theorem coreColumnReflectedMomentBound944 {ρ:ℝ} (hρ:0≤ρ)
    (mom:∀ x:D,‖(x:H)‖=1→∃ M:ℝ,0≤M∧∀ i:ℕ,
      (⟪(x:H),(((coreColumnGram944 A)^(2^i+2^i)) x:H)⟫_ℂ).re
        ≤ M*ρ^(4*2^i)) (x:D) :
    ‖(A.act x:H)‖≤ρ*‖(x:H)‖ := by
  apply coreColumnMomentBound944 A hρ _ x
  intro y hy
  obtain ⟨M,hM,hMom⟩:=mom y hy
  refine ⟨Real.sqrt M,Real.sqrt_nonneg _,fun i=>?_⟩
  apply le_of_sq_le_sq _ (by positivity)
  rw [coreColumnGramSquare944,mul_pow,Real.sq_sqrt hM,←pow_mul]
  have e:(2*2^i)*2=4*2^i:=by omega
  rw [e]
  exact hMom i

#print axioms XuGap.coreColumnReflectedMomentBound944
#print axioms XuGap.coreColumnInitialSchwarz944
#print axioms XuGap.coreColumnPowerSchwarz944
#print axioms XuGap.coreColumnDyadic944
#print axioms XuGap.coreColumnDyadicRoot944
#print axioms XuGap.coreColumnMomentBound944
end XuGap
