import Recon.Stmt.Fibres

/-! # `SectorFibres` from its nodes -/

noncomputable section

open scoped ComplexConjugate InnerProductSpace
open MeasureTheory Filter Complex GoT GoT.Theory LatticeGap LatticeDag LatticeDag.Sectors

namespace Recon

theorem sectorFibres_of_nodes (de : Densities) (sl : StateLaws) (ss : StateSector) : SectorFibres := by
  intro T hL hR hF hr C hC
  obtain ⟨ν, hν⟩ := de T hL hF C
  obtain ⟨N, c, s, c0, st⟩ := sl T hL hR hF hr C hC ν hν
  classical
  let F (a : C.Λ) : Sector T := if h : State N c s (ν a) then (ss T hL hR N c s (ν a) c0 h).choose else whole T
  have key : ∀ᵐ a ∂C.μ, NormFields (F a).theory ∧ (∀ l, vev (F a).theory l = ν a l) ∧
      (∀ V (A A' : SL2) (h h' : Test), A'.1 = A.1.map conj → (∀ x, h' (lorentz A x) = h x) →
        ∀ v : (F a).U.smooth, (F a).U.lor A ((F a).field V h v) =
          ((F a).field (T.rot (A, A') V) h' ⟨(F a).U.lor A v, PoincareRep.lor_mem v.2 A⟩ : (F a).H)) ∧
      ∀ V k h w, ‖((F a).U.energy k ((F a).field V h w) : (F a).H)‖ ≤
        c V k * (s V k).sup (schwartzSeminormFamily ℂ E4 ℂ) h * ‖((F a).U.energy (k + N V) w : (F a).H)‖ := by
    filter_upwards [st] with a h
    have e : F a = (ss T hL hR N c s (ν a) c0 h).choose := dif_pos h
    rw [e]
    exact (ss T hL hR N c s (ν a) c0 h).choose_spec
  refine ⟨F, fun l _ => ?_, key.mono fun a h => h.1, key.mono fun a h => h.2.2.1, fun V => ⟨N V, fun k => ⟨c V k, s V k, key.mono fun a h => h.2.2.2 V k⟩⟩⟩
  have e : (fun a => vev (F a).theory l) =ᵐ[C.μ] fun a => ν a l := key.mono fun a h => h.2.1 l
  obtain ⟨i, v⟩ := hν.2 l
  exact ⟨i.congr e.symm, fun E hE => (integral_congr_ae (ae_restrict_of_ae e)).trans (v E hE)⟩

end Recon
