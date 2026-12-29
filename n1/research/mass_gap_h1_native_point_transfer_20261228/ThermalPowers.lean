import D4Bridge.GraphLimit
import XuGap.BufferedState

/-! The fixed Euclidean buffer lifted through every inverse polynomial weight. The formulas are for the original joint spectral measure. -/
noncomputable section
open MeasureTheory Filter Topology Set Metric
open scoped InnerProductSpace
namespace XuGap.NativeSchwartz

set_option maxHeartbeats 600000

open scoped Classical
variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] {J : JointSpectrum H}
def weightedBufferSymbol (m : ℕ) (p : FourMomentum) : ℂ :=
  ((1 + max p.1 0) ^ m : ℝ) * bufferSymbol p

theorem weighted_symbol (m : ℕ) : BoundedSymbol (weightedBufferSymbol m) := by
  refine ⟨Measurable.mul (by fun_prop) bufferSymbol_bounded.1,Real.exp 1 * m.factorial,?_⟩
  intro p
  rw [weightedBufferSymbol,norm_mul,Complex.norm_real,Real.norm_of_nonneg (by positivity),
    bufferSymbol_norm]
  have h := Real.pow_div_factorial_le_exp (1 + max p.1 0) (by positivity) m
  rw [div_le_iff₀ (by positivity : 0 < (m.factorial:ℝ))] at h
  refine (mul_le_mul_of_nonneg_right h (Real.exp_pos _).le).trans_eq ?_
  rw [mul_right_comm,← Real.exp_add,add_neg_cancel_right]

def weightedBuffer (J : JointSpectrum H) (m : ℕ) := J.read (weightedBufferSymbol m)

theorem damp_weighted (J : JointSpectrum H) (m : ℕ) :
    J.damp m * weightedBuffer J m = J.buffer := by
  rw [JointSpectrum.damp,weightedBuffer,← J.mul (dampSymbol_bounded _) (weighted_symbol _),
    JointSpectrum.buffer]
  congr 1
  funext p
  have h : (((1 + max p.1 0) ^ m : ℝ) : ℂ) ≠ 0 := by exact_mod_cast
    (show (1 + max p.1 0) ^ m ≠ 0 by positivity)
  simp only [dampSymbol,weightedBufferSymbol,Complex.ofReal_inv,← mul_assoc,
    inv_mul_cancel₀ h,one_mul]

def bufferedGraph (J : JointSpectrum H) (u : H) : rapidGraph J :=
  ⟨fun m => weightedBuffer J m u, by
    intro m
    rw [← ContinuousLinearMap.mul_apply,damp_weighted]
    have k := damp_weighted J 0
    rw [J.damp_zero,one_mul] at k
    exact congrArg (fun A : H →L[ℂ] H => A u) k.symm⟩

theorem buffered_zero (J : JointSpectrum H) (u : H) :
    (bufferedGraph J u).val 0 = J.buffer u := by
  rw [← (bufferedGraph J u).property 0]
  exact DFunLike.congr_fun (damp_weighted J 0) u

theorem buffered_continuous (J : JointSpectrum H) : Continuous (bufferedGraph J) :=
  (continuous_pi fun m => (weightedBuffer J m).continuous).subtype_mk _

#print axioms XuGap.NativeSchwartz.weightedBufferSymbol
#print axioms XuGap.NativeSchwartz.weighted_symbol
#print axioms XuGap.NativeSchwartz.weightedBuffer
#print axioms XuGap.NativeSchwartz.damp_weighted
#print axioms XuGap.NativeSchwartz.bufferedGraph
#print axioms XuGap.NativeSchwartz.buffered_zero
#print axioms XuGap.NativeSchwartz.buffered_continuous
end XuGap.NativeSchwartz
