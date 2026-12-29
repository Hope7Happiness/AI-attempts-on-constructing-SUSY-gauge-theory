import Lean
import AssignmentLimit

/-! Read-only client. Run after the proof modules have been compiled. -/
open Lean
namespace Query



#eval show CoreM Unit from do
  let env ← getEnv
  let wanted := [`E07.Review.assigned_sup,
    `E07.Review.common_to_assigned,
    `E07.Review.linear_to_assigned,
    `E07.Review.assigned_limit]
  let localNames := [`SummableTests, `AssignmentLimit]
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
        if localNames.contains owner || k == `E07.Review.assigned_sup then
          IO.println s!"USES\t{n}\t{k}"
    if n == `E07.Review.assigned_limit then
      unless state.visited.contains `E07.Review.assigned_sup do throwError "missing upstream dependency"
    count := count + 1
  unless count == 4 do throwError "incomplete selection"

end Query
