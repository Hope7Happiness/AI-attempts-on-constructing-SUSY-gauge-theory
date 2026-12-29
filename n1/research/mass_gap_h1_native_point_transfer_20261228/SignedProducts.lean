import D4Bridge.AxisProducts

/-! Recover the three signed products from the same ordered errors. The odd-odd pair enters the curl with a plus sign in both orders. -/
noncomputable section
open MeasureTheory Filter Topology Set
open scoped InnerProductSpace ComplexConjugate ENNReal Classical
namespace XuGap.NativeSchwartz

set_option maxHeartbeats 600000

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    {Λ ι : Type} [Group Λ] [TopologicalSpace Λ] {J : JointSpectrum H}
    {Z : ContinuumSector J Λ ι}
variable {V τ : Type} [AddCommGroup V] [Module ℂ V]
    {F : PointMultiplet Z.fields.susy V τ} {C : MultipletChart Z F} {s l : V}

variable {α : Type} {G : SphereFlows α} {ρ : SphereLaw}
    {E : Type} [NormedAddCommGroup E] [InnerProductSpace ℂ E]
    {A : AngleModes ρ G E} {O : WilsonTable E V}
    {ω : UnitSphere₃} {a w : V} {p q : Bool}

theorem entry_sub (C : MultipletChart Z F) (x y : J.resolution.smooth) (a w : V) :
    C.point (a-w) x y = C.point a x y - C.point w x y :=
  map_sub (C.formAt x y) a w

theorem signal_gradient (hs : SingleParity F false s) (hw : SingleParity F true w)
    (h : onBoth (fun a b => orderedSignal C A O ω true a b ∈ energySignals Z) w s) :
    wordEnergy C (measuredN C (halfSite ω) s w) (O.gradientAt A ω s w) := by
  rw [← signal_word]
  convert (energySignals Z).sub_mem h.1 h.2 using 1
  funext u v t j
  simp only [Pi.sub_apply,ordered_entry C A O ω true hw hs,ordered_entry C A O ω true hs hw,
    measuredN,WilsonTable.gradientAt,C.point_scale,entry_sub,SiteData.rate,↓reduceIte,radiusC]
  ring

theorem signal_current (hs : SingleParity F false s) (ha : SingleParity F true a)
    (h : onBoth (fun x y => orderedSignal C A O ω false x y ∈ energySignals Z) s a) :
    wordEnergy C (measuredCurrent C (halfSite ω) s a) (O.rayValue A ω s a) := by
  rw [← signal_word]
  convert (energySignals Z).add_mem h.2 h.1 using 1
  funext u v t j
  simp only [Pi.add_apply,ordered_entry C A O ω false ha hs,ordered_entry C A O ω false hs ha,
    measuredCurrent,WilsonTable.rayValue,C.point_add,SiteData.rate,Bool.false_eq_true,
    ↓reduceIte,one_mul]
  ring

theorem signal_curl {d : V} (hs : SingleParity F false s) (ha : SingleParity F true a)
    (hd : SingleParity F true d) (hw : SingleParity F false w)
    (h : onBoth (fun x y => orderedSignal C A O ω true x y ∈ energySignals Z) w s)
    (k : onBoth (fun x y => orderedSignal C A O ω true x y ∈ energySignals Z) d a) :
    wordEnergy C (measuredM C (halfSite ω) s a d w) (O.curlAt A ω s a d w) := by
  rw [← signal_word]
  let L := energySignals Z
  convert L.add_mem (L.sub_mem h.1 h.2) (L.add_mem k.1 k.2) using 1
  funext u v t j
  simp only [Pi.sub_apply,Pi.add_apply,ordered_entry C A O ω true hw hs,
    ordered_entry C A O ω true hs hw,ordered_entry C A O ω true hd ha,
    ordered_entry C A O ω true ha hd,measuredM,WilsonTable.curlAt,WilsonTable.gradientAt,
    WilsonTable.rayValue,C.point_add,C.point_scale,entry_sub,SiteData.rate,↓reduceIte,radiusC]
  ring

#print axioms XuGap.NativeSchwartz.entry_sub
#print axioms XuGap.NativeSchwartz.signal_gradient
#print axioms XuGap.NativeSchwartz.signal_current
#print axioms XuGap.NativeSchwartz.signal_curl
end XuGap.NativeSchwartz
