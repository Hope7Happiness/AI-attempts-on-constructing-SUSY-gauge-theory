import XuGap.ActualGraphRiemannSymbol
noncomputable section
open Filter Topology
namespace XuGap
variable {H:Type*} [NormedAddCommGroup H] [InnerProductSpace ℂ H]
  (S:JointSpectrum H)

def actualGraphRiemannRead (K n:ℕ):Module.End ℂ S.resolution.smooth:=
  actualReadSmooth S (actualGraphRiemannSymbol K n) (actualGraphRiemann_bounded K n)

theorem actualGraphRiemannRead_limit (K m:ℕ) (w:S.resolution.smooth):
    Tendsto (fun n:ℕ=>S.resolution.pieces.p m
      (actualGraphRiemannRead S K n w-actualGraphPlateauMap S K w)) atTop (𝓝 0):=by
  have h:=actualReadSmooth_graph_tendsto S
    (actualGraphRiemannSymbol K) (actualGraphPlateau ((K:ℝ)+1))
    (actualGraphRiemann_bounded K) (actualGraphPlateau_bounded ((K:ℝ)+1))
    (K:=actualGraphRiemannError K) (actualGraphRiemannError_nonneg K)
    (actualGraphRiemannError_bound K) (actualGraphRiemann_limit K) w m
  have he:actualReadSmooth S (actualGraphPlateau ((K:ℝ)+1))
      (actualGraphPlateau_bounded ((K:ℝ)+1)) w=actualGraphPlateauMap S K w:=by
    apply Subtype.ext
    rw [actualGraphPlateauMap_val]
    rfl
  rw [he] at h
  exact h
#print axioms XuGap.actualGraphRiemannRead_limit
end XuGap
