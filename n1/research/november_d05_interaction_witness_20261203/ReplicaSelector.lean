import Std

/-! The periodic M-state sticky/uniform-refresh Markov selector.
    The exact fold over labels and the tail bound are division-free.
    A rational retention probability is represented by a/b, b > 0. -/
namespace D05.Replica

def sumN : Nat → (Nat → Int) → Int
  | 0, _ => 0
  | n+1, f => sumN n f + f n

def delta (i j : Nat) : Int := if i = j then 1 else 0

private theorem sum_const (n : Nat) (v : Int) : sumN n (fun _ => v) = (n:Int)*v := by
  induction n with
  | zero => simp [sumN]
  | succ n ih => simp [sumN, ih, Int.add_mul]

private theorem sum_add (n : Nat) (f g : Nat → Int) :
    sumN n (fun k => f k + g k) = sumN n f + sumN n g := by
  induction n with
  | zero => rfl
  | succ n ih => simp only [sumN, ih]; omega

private theorem sum_mul (n : Nat) (v : Int) (f : Nat → Int) :
    sumN n (fun k => v*f k) = v*sumN n f := by
  induction n with
  | zero => simp [sumN]
  | succ n ih => simp [sumN, ih, Int.mul_add]

private theorem pick (n i : Nat) (f : Nat → Int) :
    sumN n (fun k => delta i k * f k) = if i < n then f i else 0 := by
  induction n with
  | zero => simp [sumN]
  | succ n ih =>
    simp only [sumN, ih]
    by_cases hi : i = n
    · subst i; simp [sumN, ih, delta]
    · by_cases h : i < n
      · simp [sumN, ih, delta, hi, h, Nat.lt_succ_of_lt h]
      · have hh : ¬ i < n+1 := by omega
        simp [sumN, ih, delta, hi, h, hh]

/-- Projector algebra in unnormalized coordinates A*J + B*I, verified by
    summing over all M middle labels. -/
def kernel (A B : Int) (i j : Nat) : Int := A + delta i j * B

theorem convolution (m i j : Nat) (hi : i < m) (hj : j < m) (A B C D : Int) :
    sumN m (fun k => kernel A B i k * kernel C D k j) =
      kernel ((m:Int)*A*C + A*D + B*C) (B*D) i j := by
  have e : (fun k => kernel A B i k * kernel C D k j) =
      (fun k => A*kernel C D k j + B*(delta i k * kernel C D k j)) := by
    funext k
    unfold kernel
    rw [Int.add_mul, Int.mul_assoc]; ac_rfl
  have hcol : sumN m (fun k => kernel C D k j) = (m:Int)*C+D := by
    have hc : (fun k => kernel C D k j) = (fun k => C + delta j k * D) := by
      funext k; simp [kernel, delta, eq_comm]
    rw [hc, sum_add, sum_const, pick, if_pos hj]
  rw [e, sum_add, sum_mul, sum_mul, hcol, pick, if_pos hi]
  simp only [kernel, Int.mul_add, Int.add_mul, Int.mul_assoc, Int.mul_comm, Int.mul_left_comm]
  omega

/-- b^k M times the k-step transition entry. -/
def powerK (m a b k i j : Nat) : Int :=
  kernel ((b:Int)^k - (a:Int)^k) ((m:Int)*(a:Int)^k) i j

private theorem pow_add (x : Int) (n r : Nat) : x^(n+r) = x^n*x^r := by
  induction r with
  | zero => simp
  | succ r ih => rw [Nat.add_succ, Int.pow_succ, ih, Int.pow_succ, Int.mul_assoc]

theorem semigroup (m a b p r i j : Nat) (hi : i < m) (hj : j < m) :
    sumN m (fun k => powerK m a b p i k * powerK m a b r k j) =
      (m:Int)*powerK m a b (p+r) i j := by
  unfold powerK
  rw [convolution m i j hi hj]
  simp only [kernel, pow_add, Int.add_mul, Int.mul_add, Int.sub_mul, Int.mul_sub,
             Int.mul_assoc, Int.mul_comm, Int.mul_left_comm]
  omega

def diagK (m a b k : Nat) : Int := (b:Int)^k + ((m:Int)-1)*(a:Int)^k

private theorem diag (m a b k i : Nat) : powerK m a b k i i = diagK m a b k := by
  simp [powerK, diagK, kernel, delta, Int.sub_mul]
  omega

/-- Periodic numerator: keep only the histories whose two marked labels agree. -/
def matching (m a b p r : Nat) : Int :=
  sumN m fun i => powerK m a b p i i * powerK m a b r i i

/-- Periodic denominator: sum all two-arc histories, including unequal labels. -/
def periodic (m a b p r : Nat) : Int :=
  sumN m fun i => sumN m fun j => powerK m a b p i j * powerK m a b r j i

private theorem sum_on_range (n : Nat) (f g : Nat → Int) (same : ∀ i < n, f i = g i) :
    sumN n f = sumN n g := by
  induction n with
  | zero => rfl
  | succ n ih =>
    simp only [sumN]
    rw [same n (by omega), ih (fun i h => same i (by omega))]

/-- Thus matching/periodic =
    diagK(p) diagK(r) / (M diagK(p+r)), whenever the denominator is nonzero. -/
theorem periodic_trace (m a b p r : Nat) :
    matching m a b p r = (m:Int)*(diagK m a b p * diagK m a b r) ∧
    periodic m a b p r = (m:Int)*((m:Int)*diagK m a b (p+r)) := by
  constructor
  · simp only [matching, diag, sum_const]
  · unfold periodic
    calc
      _ = sumN m (fun _ => (m:Int)*diagK m a b (p+r)) := by
        apply sum_on_range; intro i hi; rw [semigroup m a b p r i i hi hi, diag]
      _ = _ := sum_const _ _

/-- Upper envelope for a rational selector s=a/b clipped by q=c/b.
    Write M=m+1 and the two arcs p=d+u, r=d+v, so d is a common lower gap.
    The cross-products express D ≤ 1/M + 2 q^d + M q^(p+r). -/
theorem clipped (m a b c d u v : Nat) (ha : a ≤ c) (hc : c ≤ b) :
    let M := m+1
    let p := d+u
    let r := d+v
    let N := p+r
    (b^p + m*a^p)*(b^r + m*a^r)*b^N ≤
      (b^N + 2*M*c^d*b^(d+u+v) + M*M*c^N) * (b^N + m*a^N) := by
  dsimp
  have ab := Nat.le_trans ha hc
  have lo (s : Nat) : a^(d+s) ≤ c^d*b^s := by
    rw [Nat.pow_add]
    exact Nat.mul_le_mul (Nat.pow_le_pow_left ha d) (Nat.pow_le_pow_left ab s)
  have l1 : m*a^(d+u)*b^(d+v) ≤ (m+1)*c^d*b^(d+u+v) := by
    calc
      _ ≤ (m+1)*(c^d*b^u)*b^(d+v) :=
        Nat.mul_le_mul_right _ (Nat.mul_le_mul (by omega) (lo u))
      _ = _ := by simp only [Nat.pow_add]; ac_rfl
  have l2 : m*a^(d+v)*b^(d+u) ≤ (m+1)*c^d*b^(d+u+v) := by
    calc
      _ ≤ (m+1)*(c^d*b^v)*b^(d+u) :=
        Nat.mul_le_mul_right _ (Nat.mul_le_mul (by omega) (lo v))
      _ = _ := by simp only [Nat.pow_add]; ac_rfl
  have l3 : m*m*a^(d+u+(d+v)) ≤ (m+1)*(m+1)*c^(d+u+(d+v)) :=
    Nat.mul_le_mul (Nat.mul_le_mul (by omega) (by omega)) (Nat.pow_le_pow_left ha _)
  have htop :
      (b^(d+u)+m*a^(d+u))*(b^(d+v)+m*a^(d+v)) ≤
      b^(d+u+(d+v)) + 2*(m+1)*c^d*b^(d+u+v) + (m+1)*(m+1)*c^(d+u+(d+v)) := by
    calc
      _ = b^(d+u+(d+v)) + (m*a^(d+u)*b^(d+v) + m*a^(d+v)*b^(d+u)) +
            m*m*a^(d+u+(d+v)) := by
             simp only [Nat.pow_add, Nat.add_mul, Nat.mul_add]; ac_rfl
      _ ≤ b^(d+u+(d+v)) + ((m+1)*c^d*b^(d+u+v)+(m+1)*c^d*b^(d+u+v)) +
            (m+1)*(m+1)*c^(d+u+(d+v)) :=
        Nat.add_le_add (Nat.add_le_add_left (Nat.add_le_add l1 l2) _) l3
      _ = _ := by
        rw [Nat.mul_assoc 2, Nat.mul_assoc 2, Nat.two_mul]
  exact Nat.mul_le_mul htop (Nat.le_add_right _ _)

#print axioms convolution
#print axioms semigroup
#print axioms periodic_trace
#print axioms clipped
end D05.Replica
