import XuGap.NativeOriginalSpectatorWord947
import XuGap.NativeOriginalSeparatedTests947
import XuGap.NativeOriginalUndottedParity947

noncomputable section
open scoped BigOperators ComplexConjugate InnerProductSpace
namespace XuGap.NativeOriginalSpectatorRead947
open NativeOriginalSpectatorWord947 NativeOriginalFreeSpectator947

variable {V T : Type} [AddCommGroup V] [Module ℂ V]
variable {sign : Module.End ℂ V}
variable (admitted : ∀ n : ℕ, (Fin n → T) → Prop)
variable (q : Module.End ℂ V)
variable (hOdd : ∀ v, sign (q v) = -q (sign v))

/-- Each raw finite-word expectation of the actual graded spectator
variation is exactly the linear read of the moved free index. -/
theorem moveSeed_read {M : Type*} [AddCommGroup M] [Module ℂ M]
    (ev : Word admitted (sign:=sign) → M) (w : Word admitted (sign:=sign)) :
    Finsupp.linearCombination ℂ ev (moveSeed admitted q hOdd w) =
      ∑ j : Fin w.length, (-(-1:ℂ)^(parityCount admitted w+prefixCount admitted w j)) •
        ev (variationWord admitted q hOdd w j) := by
  classical
  rw [moveSeed,map_sum]
  simp

variable {τ : Type} {H : Type} [NormedAddCommGroup H]
  [InnerProductSpace ℂ H] [CompleteSpace H]
  {Λ ι : Type} [Group Λ] [TopologicalSpace Λ] {J : JointSpectrum H}
  {Z : ContinuumSector J Λ ι} {F : PointMultiplet Z.fields.susy V τ}
  {C : MultipletChart Z F}
  [MeasurableSpace Λ] {B : SpinKinematics Z.action} {R : PointLorentz C B}
  (P : PointParity R)

theorem originalCharge_odd (b : Bool) (j : Fin 2) (v : V) :
    P.sign (originalCharge (F:=F) b j v) =
      -originalCharge (F:=F) b j (P.sign v) := by
  cases b
  · exact undotted_odd P j v
  · exact P.odd j v

abbrev ActualWord := Word admitted (sign:=P.sign)

def actualMove (b : Bool) (j : Fin 2) (w : ActualWord admitted P) :
    ProbeIndex (ActualWord admitted P) :=
  moveSeed admitted (originalCharge (F:=F) b j) (originalCharge_odd P b j) w

variable (radius : ∀ n : ℕ, (Fin n → T) → ℝ)
variable (hRadius : ∀ n tests, admitted n tests → 0 < radius n tests)
variable (one : ActualWord admitted P → V →ₗ[ℂ] ℂ)
  (two : ActualWord admitted P → SitePair → PairValue V)
  (detects : ∀ v w, (∀ g,one g v=one g w) → v=w)
  (smooth : ∀ g x, separatedAt (wordRadius admitted radius g) x → ∀ v w,
    DifferentiableAt ℝ (fun y=>two g y v w) x)

/-- The input is the literal primary graded Ward on original homogeneous
words with finite sums of its ordered slot variations. No arbitrary
choice of a move function on the original probe catalogue is made. -/
def nativeOriginalWordSeparatedTests
    (hOne : ∀ b j (g : ActualWord admitted P) v,
      one g (originalCharge (F:=F) b j v) =
      ∑ l : Fin g.length,
        (-(-1:ℂ)^(parityCount admitted g+prefixCount admitted g l)) *
          one (variationWord admitted (originalCharge (F:=F) b j)
            (originalCharge_odd P b j) g l) v)
    (hTwo : ∀ b j (g : ActualWord admitted P) x,
      separatedAt (wordRadius admitted radius g) x → ∀ v w,
      (∑ l : Fin g.length,
        (-(-1:ℂ)^(parityCount admitted g+prefixCount admitted g l)) *
          two (variationWord admitted (originalCharge (F:=F) b j)
            (originalCharge_odd P b j) g l) x v w) =
        two g x (originalCharge (F:=F) b j v) w+
          two g x (P.sign v) (originalCharge (F:=F) b j w))
    (hPos : ∀ g x, separatedAt (wordRadius admitted radius g) x → ∀ v w j,
      fderiv ℝ (fun y => two g y v w) x (euclidAxis j,0) =
        wickPhase j * two g x (F.vectorEnd (euclidAxis j) v) w ∧
      fderiv ℝ (fun y => two g y v w) x (0,euclidAxis j) =
        wickPhase j * two g x v (F.vectorEnd (euclidAxis j) w)) :
    SeparatedTests P (freeProbeEval one detects)
      (freeProbeSiteData (wordRadius admitted radius)
        (fun g => hRadius g.length _ g.safe) two smooth) :=
  nativeOriginalSeparatedTests P (wordRadius admitted radius)
    (fun g=>hRadius g.length _ g.safe) one two detects smooth
    (actualMove admitted P)
    (by
      intro b j g v
      rw [actualMove,moveSeed_read]
      simpa [LinearMap.sum_apply,LinearMap.smul_apply,smul_eq_mul] using hOne b j g v)
    (by
      intro b j g x hx v w
      rw [actualMove,moveSeed_read]
      simpa [LinearMap.sum_apply,LinearMap.smul_apply,smul_eq_mul] using hTwo b j g x hx v w)
    hPos

#print axioms XuGap.NativeOriginalSpectatorRead947.moveSeed_read
#print axioms XuGap.NativeOriginalSpectatorRead947.originalCharge_odd
#print axioms XuGap.NativeOriginalSpectatorRead947.nativeOriginalWordSeparatedTests
end XuGap.NativeOriginalSpectatorRead947
