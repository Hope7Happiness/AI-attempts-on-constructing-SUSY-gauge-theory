import Std

/-! Integer coefficient check for the polarized curvature Wick identity.
    Each side is bilinear in two complex symmetric 4 by 4 Hessians (with the
    second Hessian conjugated when evaluating a physical color character).
    The 100 coefficient equalities suffice over every characteristic-zero field. -/
namespace D05.AxialCurvature

abbrev IndexPair := Nat × Nat
def symmetricBasis : List IndexPair :=
  [(0,0), (0,1), (0,2), (0,3), (1,1), (1,2), (1,3), (2,2), (2,3), (3,3)]

def basisEntry (b : Fin 10) (i j : Nat) : Int :=
  let p := symmetricBasis[b.val]!
  if (i,j) = p ∨ (j,i) = p then 1 else 0

def curvaturePairs : List IndexPair :=
  [(0,1), (0,2), (0,3), (2,3), (3,1), (1,2)]

def kron (i j : Nat) : Int := if i = j then 1 else 0

/-- Curvature covariance −δjl Hik + δjk Hil + δil Hjk − δik Hjl. -/
def curvature (b : Fin 10) (s t : Nat) : Int :=
  let (i,j) := curvaturePairs[s]!
  let (k,l) := curvaturePairs[t]!
  let a := kron j l * basisEntry b i k
  let d := kron i k * basisEntry b j l
  kron j k * basisEntry b i l + kron i l * basisEntry b j k - a - d

def star (s : Nat) : Nat := (s + 3) % 6

def traceH (b : Fin 10) : Int := ((List.range 4).map (fun i => basisEntry b i i)).sum

def innerH (b c : Fin 10) : Int :=
  ((List.range 4).flatMap (fun i => (List.range 4).map
    (fun j => basisEntry b i j * basisEntry c i j))).sum

/-- Trace(S K_b S K_c^T), or twice the polarized Wick coefficient of E·B. -/
def wickTwice (b c : Fin 10) : Int :=
  ((List.range 6).flatMap (fun i => (List.range 6).map
    (fun j => curvature b (star i) (star j) * curvature c i j))).sum

set_option maxRecDepth 10000 in
set_option maxHeartbeats 8000000 in
theorem polarized_wick_coefficients : ∀ b c : Fin 10,
    wickTwice b c = 2 * (traceH b * traceH c - innerH b c) := by decide

#print axioms polarized_wick_coefficients

end D05.AxialCurvature
