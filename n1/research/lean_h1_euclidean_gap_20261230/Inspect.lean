import Lean
import SectorDecay

/-! Read-only client. Run after the proof modules have been compiled. -/
open Lean
namespace Query

def sameBinders : Expr → Expr → Option Nat
  | .forallE _ d b i, .forallE _ d' b' i' =>
    if i == i' && d == d' then
      (sameBinders b b').map fun n => if i.isExplicit then n+1 else n
    else none
  | .forallE .., _ => none
  | _, .forallE .. => none
  | _, _ => some 0

#eval show CoreM Unit from do
  let env ← getEnv
  let wanted := [`XuGap.JointSpectrum.buffer_ground,
    `XuGap.JointSpectrum.undo_ground,
    `XuGap.JointSpectrum.buffer_of_flat_cut,
    `XuGap.JointSpectrum.flat_cut_of_buffer,
    `XuGap.JointSpectrum.gap_iff_buffer,
    `XuGap.JointSpectrum.buffer_iterates,
    `XuGap.JointSpectrum.connected_bound,
    `XuGap.MultipletChart.gap_and_euclidean_decay]
  let localNames := [`BufferGap, `SectorDecay]
  let mut count := 0
  for n in wanted do
    let some ci := env.find? n | throwError "missing theorem {n}"
    unless ci.isTheorem do throwError "expected theorem {n}"
    let some idx := env.getModuleIdxFor? n | throwError "missing owner {n}"
    let m := env.header.moduleNames[idx.toNat]!
    unless localNames.contains m do throwError "unlisted owner {n}: {m}"
    let (_, state) := ((CollectAxioms.collect n).run env).run {}
    for ax in state.axioms do
      unless ([`propext, `Classical.choice, `Quot.sound] : List Name).contains ax do
        throwError "unexpected axiom {n}: {ax}"
    IO.println s!"THEOREM\t{m}\t{n}\t{state.visited.size}\t{state.axioms}"
    for k in state.visited.toList do
      if k == n then continue
      if let some i := env.getModuleIdxFor? k then
        let owner := env.header.moduleNames[i.toNat]!
        if localNames.contains owner || k == `XuGap.MultipletChart.gap_from_continuum then
          IO.println s!"USES\t{n}\t{k}"
    if n == `XuGap.MultipletChart.gap_and_euclidean_decay then
      unless state.visited.contains `XuGap.MultipletChart.gap_from_continuum do throwError "missing upstream dependency"
    count := count + 1
  unless count == 8 do throwError "incomplete selection"
  let some before := env.find? `XuGap.MultipletChart.gap_from_continuum | throwError "missing old terminal"
  let some after := env.find? `XuGap.MultipletChart.gap_and_euclidean_decay | throwError "missing new terminal"
  unless sameBinders before.type after.type == some 20 do
    throwError "changed telescope"
  IO.println "TELESCOPE\tidentical\t20"
end Query
