import Std

namespace D05.FiniteDifference

/-- Forward step h, iterated, on arbitrary signed integer data. -/
def diff (h : Int) (f : Int → Int) (x : Int) : Int := f (x+h) - f x
def iter (h : Int) : Nat → (Int → Int) → Int → Int
  | 0, f => f
  | n+1, f => iter h n (diff h f)

/-- F_n is monic with roots 0,h,...,(n-1)h. -/
def fall (h : Int) : Nat → Int → Int
  | 0, _ => 1
  | n+1, x => (x-(n : Int)*h) * fall h n x

def fact : Nat → Int
  | 0 => 1
  | n+1 => ((n+1 : Nat) : Int) * fact n

private theorem fall_shift (h x : Int) (n : Nat) :
    fall h (n+1) (x+h) = (x+h)*fall h n x := by
  induction n with
  | zero => simp [fall]
  | succ n ih =>
    change (x+h-((n+1 : Nat) : Int)*h) * fall h (n+1) (x+h)
      = (x+h)*((x-(n:Int)*h)*fall h n x)
    have he : x+h-((n+1 : Nat) : Int)*h = x-(n:Int)*h := by
      simp [Int.add_mul]; omega
    rw [ih, he]
    ac_rfl

theorem diff_fall (h : Int) (n : Nat) :
    diff h (fall h (n+1)) = fun x => ((n+1 : Nat) : Int)*h*fall h n x := by
  funext x
  change fall h (n+1) (x+h) - fall h (n+1) x = _
  rw [fall_shift, fall]
  simp only [Int.natCast_succ, Int.add_mul, Int.sub_mul, Int.one_mul]
  omega

private theorem iter_scale (h a : Int) (n : Nat) (f : Int → Int) (x : Int) :
    iter h n (fun z => a*f z) x = a*iter h n f x := by
  induction n generalizing f with
  | zero => rfl
  | succ n ih =>
    change iter h n (diff h (fun z => a*f z)) x = a*iter h n (diff h f) x
    have hd : diff h (fun z => a*f z) = fun z => a*diff h f z := by
      funext z; simp [diff, Int.mul_sub]
    rw [hd, ih]

/-- The top forward difference detects the leading monic coefficient for
    arbitrary degree. All arithmetic is signed and division-free. -/
theorem leading_difference (h : Int) (n : Nat) (x : Int) :
    iter h n (fall h n) x = fact n * h^n := by
  induction n with
  | zero => simp [iter, fall, fact]
  | succ n ih =>
    change iter h n (diff h (fall h (n+1))) x = _
    rw [diff_fall, iter_scale, ih]
    simp only [fact, Int.pow_succ]
    ac_rfl

private theorem iter_add (h : Int) (n : Nat) (f g : Int → Int) (x : Int) :
    iter h n (fun z => f z+g z) x = iter h n f x + iter h n g x := by
  induction n generalizing f g with
  | zero => rfl
  | succ n ih =>
    change iter h n (diff h (fun z => f z+g z)) x = iter h n (diff h f) x + iter h n (diff h g) x
    have hd : diff h (fun z => f z+g z) = fun z => diff h f z+diff h g z := by
      funext z; simp [diff]; omega
    rw [hd, ih]

private theorem iter_zero (h x : Int) (n : Nat) :
    iter h n (fun _ => 0) x = 0 := by
  induction n with
  | zero => rfl
  | succ n ih => simpa [iter, diff] using ih

theorem lower_difference (h x : Int) (d n : Nat) (lt : d < n) :
    iter h n (fall h d) x = 0 := by
  induction d generalizing n with
  | zero =>
    cases n with
    | zero => omega
    | succ n =>
      change iter h n (diff h (fall h 0)) x = 0
      simpa [diff, fall] using iter_zero h x n
  | succ d ih =>
    cases n with
    | zero => omega
    | succ n =>
      change iter h n (diff h (fall h (d+1))) x = 0
      rw [diff_fall, iter_scale, ih n (by omega), Int.mul_zero]

/-- A Newton expansion with arbitrary coefficients strictly below d. -/
def lower (h : Int) (a : Nat → Int) : Nat → Int → Int
  | 0, _ => 0
  | d+1, x => lower h a d x + a d * fall h d x

private theorem iter_lower (h x : Int) (a : Nat → Int) (d n : Nat) (le : d ≤ n) :
    iter h n (lower h a d) x = 0 := by
  induction d with
  | zero => exact iter_zero h x n
  | succ d ih =>
    change iter h n (fun z => lower h a d z + a d * fall h d z) x = 0
    rw [iter_add, iter_scale, ih (by omega), lower_difference h x d n (by omega)]
    simp

theorem coefficient_extraction (h x b : Int) (a : Nat → Int) (d : Nat) :
    iter h d (fun z => b*fall h d z + lower h a d z) x = b*(fact d*h^d) := by
  rw [iter_add, iter_scale, leading_difference, iter_lower h x a d d (by omega), Int.add_zero]

/-- A magnitude bound at the d+1 equally spaced nodes propagates to at
    most 2^d times that bound at the top forward difference. -/
theorem node_bound (h x : Int) (f : Int → Int) (d M : Nat)
    (bh : ∀ j : Nat, j ≤ d → (f (x+(j:Int)*h)).natAbs ≤ M) :
    (iter h d f x).natAbs ≤ 2^d*M := by
  induction d generalizing f M with
  | zero => simpa [iter] using bh 0 (by omega)
  | succ d ih =>
    have bdiff : ∀ j : Nat, j ≤ d → (diff h f (x+(j:Int)*h)).natAbs ≤ 2*M := by
      intro j hj
      have h1 := bh (j+1) (by omega)
      have h2 := bh j (by omega)
      have he : x+(j:Int)*h+h = x+((j+1:Nat):Int)*h := by simp [Int.add_mul]; omega
      have ht := Int.natAbs_sub_le (f (x+(j:Int)*h+h)) (f (x+(j:Int)*h))
      rw [he] at ht
      unfold diff
      rw [he]
      omega
    simpa [iter, Nat.pow_succ, Nat.mul_assoc] using ih (diff h f) (2*M) bdiff

/-- Denominator-cleared rational-grid certificate. After bounding every node
    by M the leading coefficient b still forces this size. -/
theorem grid_inequality (h x b : Int) (a : Nat → Int) (d M : Nat)
    (bh : ∀ j : Nat, j ≤ d →
      (b * fall h d (x+(j:Int)*h) + lower h a d (x+(j:Int)*h)).natAbs ≤ M) :
    (b*(fact d*h^d)).natAbs ≤ 2^d*M := by
  have H := node_bound h x (fun z => b*fall h d z+lower h a d z) d M bh
  rwa [coefficient_extraction] at H

#print axioms grid_inequality
#print axioms diff_fall
#print axioms leading_difference
#print axioms lower_difference
#print axioms coefficient_extraction
#print axioms node_bound
end D05.FiniteDifference
