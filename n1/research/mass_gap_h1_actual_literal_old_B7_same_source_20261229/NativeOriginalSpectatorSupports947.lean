import XuGap.NativeOriginalSpectatorSupportCore947
import XuGap.NativeOriginalSpectatorRead947

noncomputable section
namespace XuGap.NativeOriginalSpectatorSupports947
variable {T : Type*} (support : T → Set Momentum)

/-- A formal valid central pair is truly disjoint from the actual
supports of every exterior factor and has different central sites. -/
theorem physical_separated {n : ℕ} {f : Fin n → T}
    (h : admitted support n f) (x : SitePair)
    (hx : separatedAt (radius support n f) x) :
    x.1 ≠ x.2 ∧ ∀ j : Fin n,
      x.1 ∉ support (f j) ∧ x.2 ∉ support (f j) := by
  refine ⟨hx.2,fun j=>⟨?_,?_⟩⟩
  · intro hz
    have hb : ‖x.1‖ ≤ ‖x‖ := by rw [Prod.norm_def]; exact le_max_left _ _
    exact (not_lt_of_ge (radius_le_support support h j x.1 hz))
      (hb.trans_lt hx.1)
  · intro hz
    have hb : ‖x.2‖ ≤ ‖x‖ := by rw [Prod.norm_def]; exact le_max_right _ _
    exact (not_lt_of_ge (radius_le_support support h j x.2 hz))
      (hb.trans_lt hx.1)

#print axioms XuGap.NativeOriginalSpectatorSupports947.physical_separated
end XuGap.NativeOriginalSpectatorSupports947
