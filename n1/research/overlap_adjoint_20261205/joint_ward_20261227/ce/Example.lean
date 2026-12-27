import RawFields

/-! The weight -4, degree 5 block with no tensor generators.
The unique incoming coefficient is 1 before clearing denominators. -/
namespace SparseInverse.Split.Volume
noncomputable section

def A : Mat := fun _ => [(0, 25200)]
def G : Mat := fun _ => []
def H : Mat := fun _ => [(0, 1)]
def S : Mat := fun _ => []

theorem witness : Witness 1 1 0 A G H S 25200 where
  nonzero := by decide
  square := On.batch_ok (test := cycleTest 1 A G) (lo := 0) (n := 0) rfl
  split := On.batch_ok (test := splitTest 1 0 A G H S 25200) (lo := 0) (n := 1)
    (by decide +kernel)
  domainH := On.batch_ok (test := fun i => inside (H i) 1) (lo := 0) (n := 1)
    (by decide +kernel)

theorem normalized {K : Type*} [Field K] [CharZero K] (x : Fin 1 → K) (i : Fin 1) :
    matVec 1 A (primitive 1 H 25200 x) i / 25200 = x i := by
  rw [witness.liftOriginal x (fun k => Fin.elim0 k) i, mul_div_cancel_left₀ _ (by norm_num)]

theorem wrongScale :
    matVec 1 A (fun _ : Fin 1 => (1 : ℚ) / 25200) 0 / 25200 ≠ 1 := by
  norm_num [matVec, A, ZModule.dot, overField, pad]
  decide +kernel

theorem rejectBadIndex : splitTest 1 0 A G H (fun _ => [(0,1)]) 25200 0 = false := by
  decide +kernel

theorem rejectBadSign : splitTest 1 0 A G H S (-25200) 0 = false := by
  decide +kernel

#print axioms witness
#print axioms normalized
#print axioms wrongScale
#print axioms rejectBadIndex
#print axioms rejectBadSign

end
end SparseInverse.Split.Volume
