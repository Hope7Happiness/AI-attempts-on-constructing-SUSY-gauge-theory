import XuGap.ActualPresectorAxisFlow
noncomputable section
open scoped InnerProductSpace
open Filter Topology
namespace XuGap
variable {H:Type*} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
  (S:JointSpectrum H) (G:Superalgebra S.resolution.smooth)
  (r:EnergyCut (G.P 0) S.cut)
omit [CompleteSpace H] in
theorem actualPresectorQ_support (i:Fin 2) {c:ℝ} (hc:0≤c):
    G.cutQ r hc i*S.cut c=G.cutQ r hc i ∧
      S.cut c*G.cutQ r hc i=G.cutQ r hc i:=by
  constructor
  · apply ContinuousLinearMap.ext
    intro x
    change (G.Q i (r.core hc (S.cut c x)):H)=G.Q i (r.core hc x)
    have h:r.core hc (S.cut c x)=r.core hc x:=
      Subtype.ext (r.idem c hc x)
    rw [h]
  · apply ContinuousLinearMap.ext
    intro x
    exact (G.preserve r hc (r.core_fixed hc x) i).1
omit [CompleteSpace H] in
theorem actualPresectorBar_support (i:Fin 2) {c:ℝ} (hc:0≤c):
    G.cutBar r hc i*S.cut c=G.cutBar r hc i ∧
      S.cut c*G.cutBar r hc i=G.cutBar r hc i:=by
  constructor
  · apply ContinuousLinearMap.ext
    intro x
    change (G.bar i (r.core hc (S.cut c x)):H)=G.bar i (r.core hc x)
    have h:r.core hc (S.cut c x)=r.core hc x:=
      Subtype.ext (r.idem c hc x)
    rw [h]
  · apply ContinuousLinearMap.ext
    intro x
    exact (G.preserve r hc (r.core_fixed hc x) i).2
include r in
theorem actualPresectorQ_move (hGen:∀ j,IsTranslationGenerator S j (G.P j))
    (i:Fin 2) (x:Momentum) (v:S.resolution.smooth):
    G.Q i (S.translate x v)=S.translate x (G.Q i v):=by
  apply Subtype.ext
  apply tendsto_nhds_unique (S.cut_tendsto (G.Q i (S.translate x v):H))
  refine (S.cut_tendsto (S.translate x (G.Q i v):H)).congr' (Eventually.of_forall fun n=>?_ )
  change S.cut n (S.move x (G.Q i v:H))=S.cut n (G.Q i (S.translate x v):H)
  let c:ℝ:=n
  have hc:0≤c:=by positivity
  have hP:=actualPresectorQ_support S G r i hc
  have hU:=actualPresectorCommute_allAxes S (G.cutQ r hc i)
    (fun j t=>actualPresectorCommute_axis S G r j (hGen j) hc (G.cutQ r hc i)
      (actualPresectorQ_momentum S G r j i (hGen j) hc) hP.1 hP.2 t) x
  have hComm:Commute (S.move x) (S.cut c):=S.U_cut (splitPosition x) c
  change S.cut c (S.move x (G.Q i v:H))=S.cut c (G.Q i (S.translate x v):H)
  rw [←ContinuousLinearMap.mul_apply,←hComm.eq,ContinuousLinearMap.mul_apply,
    actualPresectorQ_cut S G r i hc,actualPresectorQ_cut S G r i hc]
  exact DFunLike.congr_fun hU.eq.symm (v:H)
include r in
theorem actualPresectorBar_move (hGen:∀ j,IsTranslationGenerator S j (G.P j))
    (i:Fin 2) (x:Momentum) (v:S.resolution.smooth):
    G.bar i (S.translate x v)=S.translate x (G.bar i v):=by
  apply Subtype.ext
  apply tendsto_nhds_unique (S.cut_tendsto (G.bar i (S.translate x v):H))
  refine (S.cut_tendsto (S.translate x (G.bar i v):H)).congr' (Eventually.of_forall fun n=>?_ )
  change S.cut n (S.move x (G.bar i v:H))=S.cut n (G.bar i (S.translate x v):H)
  let c:ℝ:=n
  have hc:0≤c:=by positivity
  have hP:=actualPresectorBar_support S G r i hc
  have hU:=actualPresectorCommute_allAxes S (G.cutBar r hc i)
    (fun j t=>actualPresectorCommute_axis S G r j (hGen j) hc (G.cutBar r hc i)
      (actualPresectorBar_momentum S G r j i (hGen j) hc) hP.1 hP.2 t) x
  have hComm:Commute (S.move x) (S.cut c):=S.U_cut (splitPosition x) c
  change S.cut c (S.move x (G.bar i v:H))=S.cut c (G.bar i (S.translate x v):H)
  rw [←ContinuousLinearMap.mul_apply,←hComm.eq,ContinuousLinearMap.mul_apply,
    actualPresectorBar_cut S G r i hc,actualPresectorBar_cut S G r i hc]
  exact DFunLike.congr_fun hU.eq.symm (v:H)
#print axioms XuGap.actualPresectorQ_support
#print axioms XuGap.actualPresectorBar_support
#print axioms XuGap.actualPresectorQ_move
#print axioms XuGap.actualPresectorBar_move
end XuGap
