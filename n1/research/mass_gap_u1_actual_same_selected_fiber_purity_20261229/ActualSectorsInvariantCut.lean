import XuGap.ActualSectorsOppositeRead
noncomputable section
open scoped InnerProductSpace
namespace XuGap
variable {H:Type*} [NormedAddCommGroup H] [InnerProductSpace ℂ H]
  (S:JointSpectrum H)

/-- Full invariant vectors are exactly the image of the true zero-energy
projection on the same forward-cone calculus. No gap or energy atom
assumption. -/
theorem actualSectorsCut_of_fixed (v:H)
    (h:∀ x:FourMomentum,S.U x v=v):S.cut 0 v=v:=by
  have he:=actualSectorsOppositeHighZero S v v v v (fun x=>by rw [h,h])
  have hz:⟪v-S.cut 0 v,v-S.cut 0 v⟫_ℂ=0:=by
    rw [inner_sub_left,he,(S.cut_band 0).hermitian,map_sub,(S.cut_band 0).idem,
      sub_self,inner_zero_right,sub_self]
  exact (sub_eq_zero.mp (inner_self_eq_zero.mp hz)).symm

theorem actualSectorsCut_fixed_iff (v:H):
    S.cut 0 v=v↔∀ x:FourMomentum,S.U x v=v:=
  ⟨fun h x=>S.fixed_of_ground h x,actualSectorsCut_of_fixed S v⟩

#print axioms XuGap.actualSectorsCut_of_fixed
#print axioms XuGap.actualSectorsCut_fixed_iff
end XuGap
