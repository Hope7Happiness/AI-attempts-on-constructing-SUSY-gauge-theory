import XuGap.ActualGroundWordLocality
import XuGap.ActualSectorsWordCovariance
import XuGap.ActualFarGridGeometry
noncomputable section
open Set Metric Filter Topology
open scoped InnerProductSpace
namespace XuGap
variable {H ι:Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H]
  [CompleteSpace H] {S:JointSpectrum H} (F:ContinuumFields S.resolution ι)

theorem actualGroundTestShift_support_radius (f:SpaceTest) (y:Momentum) {r:ℝ}
    (hf:tsupport f⊆closedBall 0 r):
    tsupport (actualTestShift y f)⊆closedBall y r:=by
  apply closure_minimal
  rw [actualTestShift_support]
  rintro z ⟨x,hx,rfl⟩
  rw [mem_closedBall,dist_eq_norm,add_sub_cancel_left]
  simpa only [mem_closedBall,dist_zero_right] using hf (subset_closure hx)
  exact isClosed_closedBall

theorem actualGroundWord_radius (l:List (ActualGroundAtom F)):
    ∃ r:ℝ,0≤r ∧ ∀ A∈l,tsupport A.f⊆closedBall 0 r:=by
  induction l with
  | nil=>exact ⟨0,le_rfl,by simp⟩
  | cons A l ih=>
    obtain ⟨r,hr,h⟩:=ih
    obtain ⟨s,hs⟩:=(show IsCompact (tsupport A.f) from A.compact).exists_bound_of_continuousOn
      (continuousOn_id (s:=tsupport A.f))
    refine ⟨max r s,hr.trans (le_max_left _ _),?_⟩
    intro B hB
    rw [List.mem_cons] at hB
    rcases hB with rfl|hB
    · intro x hx
      rw [mem_closedBall,dist_zero_right]
      exact (hs x hx).trans (le_max_right _ _)
    · exact (h B hB).trans (closedBall_subset_closedBall (le_max_left _ _))

variable
  (hTrans:∀ i (f:SpaceTest),HasCompactSupport (⇑f:Momentum→ℂ)→
    ∀ y:Momentum,∀ v:S.resolution.smooth,
      S.translate y ((F.smear i f).act v)=
        (F.smear i (actualTestShift y f)).act (S.translate y v))

include hTrans in
theorem actualGroundWord_shift_act (l:List (ActualGroundAtom F)) (y:Momentum)
    (v:S.resolution.smooth):
    S.translate y (actualGroundAtomAct l v)=
      actualGroundAtomAct (l.map (fun A=>A.shift y)) (S.translate y v):=by
  induction l with
  | nil=>rfl
  | cons A l ih=>
    simp only [actualGroundAtomAct_cons,Module.End.mul_apply,List.map_cons]
    change S.translate y ((F.smear A.i A.f).act (actualGroundAtomAct l v))=
      (F.smear A.i (actualTestShift y A.f)).act
        (actualGroundAtomAct (l.map (fun A=>A.shift y)) (S.translate y v))
    rw [hTrans A.i A.f A.compact y,ih]

include hTrans in
theorem actualGroundWord_shift_back (l:List (ActualGroundAtom F)) (y:Momentum)
    (v:S.resolution.smooth):
    S.translate y (actualGroundAtomBack l v)=
      actualGroundAtomBack (l.map (fun A=>A.shift y)) (S.translate y v):=
  actualSectorsWordBack_covariant F y _ _ (actualGroundWord_shift_act F hTrans l y) v

theorem actualGroundWord_shift_local (l q:List (ActualGroundAtom F)) (r:ℝ)
    (hl:∀ A∈l,tsupport A.f⊆closedBall 0 r) (hq:∀ A∈q,tsupport A.f⊆closedBall 0 r)
    (n:ℕ) (j:Fin 4→Fin (actualFarN n)) (hR:2*r<(n:ℝ)+1):
    actualGroundAtomAct l*actualGroundAtomAct (q.map (fun A=>A.shift (jointVector (actualFarPoint n j))))=
      actualGroundSign (actualGroundWordParity l) (actualGroundWordParity q)•
        (actualGroundAtomAct (q.map (fun A=>A.shift (jointVector (actualFarPoint n j))))*
          actualGroundAtomAct l):=by
  let y:=jointVector (actualFarPoint n j)
  have hpar:actualGroundWordParity (q.map (fun A=>A.shift y))=actualGroundWordParity q:=by
    induction q with
    | nil=>rfl
    | cons B q ih=>
      have hq' : ∀ A∈q,tsupport A.f⊆closedBall 0 r := fun A hA=>hq A (by simp [hA])
      simp only [List.map_cons,actualGroundWordParity,ih hq']
      rfl
  rw [←hpar]
  apply actualGroundWord_pair
  intro A hA B hB
  obtain ⟨C,hC,rfl⟩:=List.mem_map.mp hB
  exact apart_mono (actualFarGrid_apart n j r hR)
    (hl A hA) (actualGroundTestShift_support_radius C.f y (hq C hC))

#print axioms XuGap.actualGroundTestShift_support_radius
#print axioms XuGap.actualGroundWord_radius
#print axioms XuGap.actualGroundWord_shift_act
#print axioms XuGap.actualGroundWord_shift_back
#print axioms XuGap.actualGroundWord_shift_local
end XuGap
