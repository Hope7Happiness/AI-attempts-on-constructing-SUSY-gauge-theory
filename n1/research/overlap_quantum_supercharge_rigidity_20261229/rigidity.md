# The higher quantum supercharges are forced by the first one

Everything here is algebra in the formal holomorphic BF complex of a simple gauge algebra. The use for the lattice theory is in
[lattice.md](lattice.md). The conventions, `d_0`, the triangle `d_1` and all fans `d_n` are those of
[#1437](../overlap_bf_quadratic_jets_20261229/fans.md). In particular the family `d(h) = d_0 + Σ_{n≥1} h^n d_n` with `d(h)² = 0` is taken from there.

## 1. Statement

Let `g` be a complex simple Lie algebra with invariant form `κ`, `A = C[x_1,x_2]`, `R = A[θ]` with `θ` odd, and `L = g ⊗ R`.
The jets of `C(x,θ) = c(x) + θ b(x)` are linear functionals on `L`. The algebra `𝒪` of all polynomials in the jets of `b` and `c`,
undifferentiated ghosts included, is the cochain algebra of `L`, and `d_0` is its differential.

Define on `𝒪` the total derivatives `T_j`, the odd derivations `H_i` with `H_i b = ∂_i c`, `H_i c = 0`, and

    X' = ε^{ij} H_i T_j .                                                                   (1)

Consider operators `Q = d_0 + Q_1 + Q_2 + …` on `𝒪` with these properties.

* **(G)** `Q_n` raises the ghost number by 1, lowers the number of `b`'s by `n`, raises the number of derivatives by `2n`, and is
  invariant under the dotted `SL_2`.
* **(C)** `Q_n` is a differential operator of order at most `n+1` in the letters, and `Q_n(1) = 0`.
* **(N)** `Q² = 0` in each degree `n`.

**Theorem 1.** There are unique numbers `α, β` with

    Q_1 = α d_1 + β X',        Q_n = α^n d_n   for all n ≥ 2.                               (2)

Conversely (2) has all the properties for every `α, β`.

**Theorem 2.** Suppose in addition that there is a bilinear product `A⋆B = AB + P_1(A,B) + …` on gauge-invariant operators for which
`Q` is a graded derivation, where `P_1` lowers the number of `b`'s by one. Then `β = 0`.

So `Q_2, Q_3, …` contain no new information, on any operator and at any derivative order. Property (C) is what connected graphs
through one operator insertion give: a graph with `n` loops touches at most `n+1` letters. Translation invariance is not
assumed. It follows.

The theorem rests on a cohomology computation that uses neither (G) nor translations.

**Theorem 3.** With all algebraic cochains, `L^{⊗k}` the tensor power of the adjoint module and `Der R` the derivations of `R`:

* (a) `H^j(L; L^{⊗k}) = 0` for `k ≥ 3` and `j ≤ 2`;
* (b) `H²(L; L⊗L)` is an extension of `Der R ⊗ Der R` by a copy of `R`, up to parity.

The second part of (b) is where `X'` lives, and the copy of `R` is the triangle with a position-dependent coupling `h(x,θ)`.

## 2. From operators to cochains

A connected operator that turns `m` letters into `l` letters is dual to an `l`-cochain on `L` with values in `S^m L ⊂ L^{⊗m}`. A
letter `C^a(z,θ)` is evaluation at the point `(z,θ)`, and
`L^{⊗m} = g^{⊗m} ⊗ C[z_1,…,z_m, θ_1,…,θ_m]`. Homogeneity in (G) means that the dual map lowers the polynomial degree by `2n`, so its
values are polynomials and no completion is needed. The homogeneous cochains form a direct summand of all cochains. The part of
`[d_0, X]` with `l+1` outputs is the Chevalley–Eilenberg differential `δX`.

**Lemma 1.** Under (G) and (C) only `n+1` letters to 2 letters occurs, for `n ≥ 1`. Its kernel has the form

    X_n( C(z_1) … C(z_{n+1}) ) = (p∧q)^n φ(z_i·p, z_i·q) C(p) C(q),                         (3)

with a colour tensor in each coefficient of `φ`. Here `p, q` are the derivatives acting on the two output letters. An operator
with `n+1` inputs and one output letter that lowers the number of `b`'s by `n` and preserves the ghost number is zero.

*Proof.* The changes in ghost number and `b` number give `l = m+1-n`, and `m ≤ n+1` leaves `l = 2, 1, 0`. The kernel is an
`SL_2` invariant polynomial in the vectors `z_i` and the output derivatives, of degree `deg_p - deg_z = 2n`. By the first
fundamental theorem it is a polynomial in the pairings `z_i·p`, `z_i∧z_j` and, for two outputs, `p∧q`. With one output or none each
generator has `deg_p ≤ deg_z`, so the kernel vanishes. This also proves the last sentence. With two outputs a monomial with `r`
factors `z_i∧z_j` contains `n+r` factors `p∧q`. The identity
`(p∧q)(z_i∧z_j) = (z_i·p)(z_j·q) - (z_i·q)(z_j·p)` removes all `z_i∧z_j`. ∎

In words: the derivatives on each input split binomially between the two outputs with weights that depend only on their total
numbers, followed by `n` antisymmetric pairs of derivatives. [solve.py](solve.py) uses exactly these unknowns.

## 3. Distinct points

Let `k ≥ 1`, `O = C[z_1,…,z_k]`. For a linear form `ℓ` on `C²` put `Δ_ℓ = Π_{i<j} ℓ(z_i-z_j)`. Let `B` be any localization of `O` in
which some `Δ_ℓ` is invertible, `L_B = B ⊗ L`, `M_i = g ⊗ B[θ_i]` and `M = M_1 ⊗_B … ⊗_B M_k`, where `f ∈ L_B` acts on `M_i` through
`f(z_i, θ_i)`. All cochains are `B`-linear, and `H^j(L; L^{⊗k} ⊗_O B) = H^j(L_B; M)`.

**Proposition 1.** `H^j(L_B; M) = 0` for `j < k`.

*Proof.* With `e_i(x) = Π_{j≠i} (ℓ(x)-ℓ(z_j))/(ℓ(z_i)-ℓ(z_j))` we have `e_i(z_j) = δ_ij`. So evaluation maps `L_B` onto
`S = ⊕ S_i`, `S_i = g ⊗ B[θ_i]`. The kernel is `J = g ⊗ I[θ]`, where `I ⊂ B[x]` is the ideal of polynomials that vanish at all `z_i`. It acts
trivially on `M`, which is free of finite rank. The Hochschild–Serre spectral sequence is

    E_2^{a,b} = H^a( S; H^b(J; B) ⊗_B M )  ⇒  H^{a+b}(L_B; M).                                (4)

*Step 1. A product of elements of `b+1` different `S_i` acts as zero on `H^b(J;B)`.* For `u_r ∈ g[θ]` and `a_r ∈ B[x]`
the Lie derivatives along `u_0 a_0, …, u_b a_b` act on the cochains of `J`. Their product is multilinear in the `a_r`, so it is defined for
every `P(x_0,…,x_b) ∈ B[x_0,…,x_b]` in place of `a_0(x_0)⋯a_b(x_b)`. A `b`-cochain has `b` arguments, so in every term two of the `b+1`
derivatives hit the same argument, and the term depends on `P` only through its restriction to some `x_r = x_{r'}`. Take
`P = Π_{r<r'} ℓ(x_r - x_{r'}) · Π_r e_{i_r}(x_r)` with distinct `i_r`. The product is zero on cochains. On cohomology `J` acts
trivially, so there it equals `P(z_{i_0},…,z_{i_b})` times the product of the elements `u_r ∈ S_{i_r}`. The number in front is a unit of `B`.

*Step 2.* Let `N` be an `S`-module on which the product of the augmentation ideals `𝔞_i` of any `b+1` different `S_i` vanishes. Then `N` has a finite
filtration by submodules such that on each quotient all `S_i` with `i` outside a set `F` of at most `b` indices act trivially. For
`b = 0` this is clear, and also when `b` is at least the number of indices. Otherwise pick `i`. The module `N/𝔞_iN` has one index less to consider,
and `𝔞_iN` is killed by products over any `b` of the other indices. Use induction on both and add `i` to the sets for `𝔞_iN`.

*Step 3.* On such a quotient `N'` the ideal `S' = ⊕_{i∉F} S_i` acts only on `M' = ⊗_{i∉F} M_i`. By Künneth
`H^q(S'; N' ⊗ M) = N' ⊗ ⊗_{i∈F} M_i ⊗ H^q(S'; M')`, and `H^q(S'; M')` is a sum of products of `H^{q_i}(g[θ]; g[θ])` with `Σ q_i = q`. The group
`H^0(g[θ]; g[θ])` is the centre of `g[θ]`, which is zero. So `q ≥ k - b` in every nonzero term, and `E_2^{a,b} = 0` for `a < k-b`. ∎

**Proposition 2.** For `k = 2` the cup product `W_1 ⊗_B W_2 → H²(L_B; M_1⊗M_2)` is an isomorphism, where `W_i` is the free `B`-module of derivations
`R → B[θ_i]` over evaluation at `z_i`, with basis `∂_1, ∂_2, ∂_θ, θ∂_1, θ∂_2, θ∂_θ`.

*Proof.* By Proposition 1 nothing in total degree 1 can hit total degree 2 in (4). The cocycles `D_1 ⊗ D_2` are defined on `L_B`, so it is
enough to see that their symbols give all of `E_2^{a,b}`, `a+b=2`.

* `E_2^{2,0} = H^1(g[θ];g[θ])^{⊗2}` since `H^0 = 0`. A class in `H^1(g[θ]; g[θ])` has a `g`-equivariant representative that vanishes on `g`,
  that is `θu ↦ (λ+μθ)u`. This is `λ∂_θ + μθ∂_θ`.
* For `b = 1`, `[J,J] = g ⊗ I²[θ]` because `g` is perfect. So `J/[J,J]` is the sum of `g[θ_i] ⊗ T_i^*` over `i = 1, 2`, with
  `T_i^* = 𝔪_i/𝔪_i²` at `z_i`. The endomorphisms of the `g[θ]`-module `g[θ]` are `C[θ]`. Hence the summand `i = 1` contributes
  `T_1[θ_1] ⊗ H^1(S_2;M_2)`, and similarly for `i = 2`.
* `E_2^{0,2} = H^0(S; H²(J;M))`. Let `ω` represent an invariant class. It is well defined on the cycles in `Λ²J`, and there
  `ω(ŝF) = s·ω(F)` for `ŝ ∈ L_B` over `s ∈ S`. Write elements of `Λ²J` as functions of two points `x, y`. Apply this to two pairs of dual bases
  of `g`, with functions `P(x_1,x_1',x_2,x_2') = e_1(x_1)e_1(x_1')e_2(x_2)e_2(x_2') Q(x_1,x_2) Π ℓ(·)/ℓ(z_1-z_2)^4`, where the product runs over the four
  differences of an unprimed or primed `x_1` and an unprimed or primed `x_2`. On the right only the points `(z_1,z_1,z_2,z_2)` contribute, with the square of the
  adjoint Casimir. On the left a term where an `x_1` and an `x_2` meet in one argument vanishes, so each argument carries one full Casimir.
  With `Π_0(x,y) = e_1(x)²e_2(y)²ℓ(x-y)^4/ℓ(z_1-z_2)^4` this gives, for all cycles `F` and all polynomials `Q`,

      ω( (Π_0Q + (Π_0Q)^{sw}) F ) = Q(z_1,z_2) ω(F),                                        (5)

  where `sw` exchanges `x` and `y`. Any element of `Λ²J` divisible by `ℓ(x-y)` is a cycle, since the bracket restricts to `x = y`. So
  `ω'(F) = ω((Π_0+Π_0^{sw})F)` is defined on all of `Λ²J`. It agrees with `ω` on cycles by (5) with `Q = 1`. As `[J,J]` is a direct summand of the
  `B`-module `J`, the two are cohomologous. For symmetric `t(x,y)` (5) gives `ω'(tF) = t(z_1,z_2) ω'(F)`. So `ω'` factors through the
  fibre of `Λ²J` at the pair `{z_1,z_2}`, which is `(g[θ_1]⊗T_1^*) ⊗ (g[θ_2]⊗T_2^*)`, and it is `S`-equivariant there. The equivariant maps to `M_1⊗M_2` are
  `T_1[θ_1] ⊗ T_2[θ_2]`, the symbols of the products of `∂_i, θ∂_i`. ∎

## 4. Coincident points

Let `D ⊂ C^{2k}` be the union of the diagonals `z_i = z_j`. Its codimension is two. This is the only place where the two complex
dimensions of the problem enter. Choose more than `k(k-1)/2` pairwise independent forms `ℓ_α`. At a point off `D` each difference
is killed by at most one of them, so `D` is the common zero set of the `Δ_α`. Let `Č` be the finite Čech complex
`N → ⊕ N[1/Δ_α] → …` for `N = L^{⊗k}`. Its cohomology is `H^q_D(O) ⊗ g^{⊗k}[θ_1,…,θ_k]`, which vanishes for `q < 2`. The functor
`C^j(L; ·)` is exact. Compute the double complex `C^j(L; Č^q)` in both ways. By Proposition 1 the terms with `q ≥ 1` have cohomology
only for `j ≥ k`. This gives

    H^j(L;L^{⊗k}) = 0  for j ≤ 1 < k,      H²(L;L^{⊗k}) = 𝒯_k  for k ≥ 3,
    0 → 𝒯_2 → H²(L;L⊗L) → ⊕_α H²(L; (L⊗L)[1/Δ_α]),        𝒯_k = H^0( L; H²_D(O) ⊗ g^{⊗k}[θ] ).    (6)

**`𝒯_k = 0` for `k ≥ 3`.** Two different diagonals meet in codimension four, so Mayer–Vietoris gives `H²_D(O) = ⊕_{i<j} H²_{D_ij}(O)`. The action
of `L` preserves the summands. Let `m` be an invariant in the summand of `D_12`. A power of `ℓ(z_1-z_2)` kills `m`, and a polynomial that does not vanish
identically on `D_12` acts injectively. The invariance extends `O`-linearly to `T a(x)` with `T ∈ g` and
`a(x) = (ℓ(x)-ℓ(z_1))^s Π_{i>3}(ℓ(x)-ℓ(z_i))`. For large `s` only the point `z_3` contributes, with a polynomial factor that is nonzero on `D_12`. So the
third factor of `m` is a `g`-invariant in `g[θ_3]`, hence zero. This proves (a).

**`𝒯_2 ≅ R`.** Put `ζ = z_1 - z_2`. Invariance under constants puts the colour in `(g⊗g)^g = C·Ω`. Invariance under `T x_i` and `Tθ` gives
`ζ_i m = 0` and `(θ_1-θ_2) m = 0`. So `m = [1/(ζ_1ζ_2)] (θ_1-θ_2) h(z_1,θ_1) Ω` with any `h ∈ R`, and all these are invariant.

**The rest of `H²(L;L⊗L)`.** By Proposition 2 the image in (6) is a compatible family of elements of `W_1⊗W_2`. The `Δ_α` are pairwise coprime in the factorial
ring `O`, so the coefficients lie in the intersection of the localizations, which is `O[θ_1,θ_2]`. Thus the image is in
`Der R ⊗ Der R`, and every such element is realized by a cup product. This proves (b). ∎

The first class comes from the residue class `[1/(ζ_1ζ_2)]`, that is from the propagator. For three or more inputs there is no invariant residue.

## 5. Proof of Theorems 1 and 2

**Cocycles with property (G).** Such a cocycle `X_n` is homogeneous of degree `-2n` in the points and raises the `θ` degree by `n`.

* `n ≥ 2`. Theorem 3(a) with `k = n+1` gives `X_n = δY`. Since `SL_2` is reductive we can take `Y` homogeneous and invariant. Then `Y = 0` by the last
  sentence of Lemma 1. So **`X_n = 0`**.
* `n = 1`. The class in `𝒯_2` has degree `-2` and `θ` degree 1 for `h = 1`, so `h` is constant. In `Der R ⊗ Der R` degree `-2` requires two `∂_i` with
  constant coefficients, and `SL_2` and the `θ` degree leave `ε^{ij}θ_1 ∂_i⊗∂_j` and `ε^{ij}θ_2 ∂_i⊗∂_j`. The exchange of the two inputs
  maps one to minus the other, so one combination has the required symmetry. Again primitives vanish. So the space has dimension at most two. It contains `d_1 ≠ 0`
  and `X'`. They are independent for every `g`: with all letters in a Cartan subalgebra the kernel of `d_1` vanishes, since it contains `ad_b` acting on that subalgebra, and the kernel of `X'` does not.

**`X'` and the family.** `T_j` commutes with every `d_n`. Also `{d_n, H_i} = 0` for all `n ≥ 0`. Indeed by [fans.md (1)](../overlap_bf_quadratic_jets_20261229/fans.md)
the kernel is the same up to the letters, which are `b^Dc^E - c^Db^E` for even inputs and `-c^Dc^E` with one ghost. Acting with `H_i` on the
output gives `(p_i+q_i) c^Dc^E` times the kernel, and on the inputs `-Σ_j ∂_{z_j,i}` of the kernel. They cancel by translation covariance. The `H_i` anticommute
with each other and the `T_j` commute, so `X'² = 0`. Hence `d(αh) + βX'` has square zero for all `α, β`.

**Induction.** The degree-one part of `Q² = 0` says that `Q_1` is a cocycle, so `Q_1 = αd_1 + βX'`. Let `N ≥ 2` and suppose (2) holds below `N`. The degree-`N` parts of
`Q² = 0` and of `(d(α)+βX')² = 0` differ by `[d_0, Q_N - α^N d_N] = 0`. The difference is a cocycle with property (G), hence zero. ∎

**Theorem 2.** Take `A = B = O = κ(b,b)`. The degree-one part of the Leibniz rule is

    d_0 P_1(O,O) = 2 O Q_1(O) - Q_1(O²).

Restrict the output letters to a Cartan subalgebra. Each term in the image of `d_0` contains a bracket, so the left side becomes zero. The cross terms of `d_1` contain
`κ([b,D],[b,E])` with all letters in the Cartan subalgebra and vanish too. The cross terms of `X'` are

    2 ε^{ij} (H_iO)(T_jO) = 8 ε^{ij} κ(∂_ic, b) κ(b, ∂_jb),

which is not zero there. So `β = 0`. ∎

## 6. Remarks

* The two-letter outputs can be read as a bivector. The connected part of `Q² = 0` says that `Σ_n Q_n` is a graded Poisson bracket on the dual of `L` whose linear part is
  the Lie–Poisson bracket. The quantum supercharge is then a nonlinear deformation with a term of every degree, and Theorem 1 says that this
  deformation has one parameter besides the twist `X'`. The remaining part of `Q² = 0`, where both outputs are contracted, is a separate condition, satisfied by the fans.
* Without (C) more freedom appears already at `n = 1`, for instance coefficients that depend on the number of letters.
* The proof gives uniqueness. Existence of all `d_n` is the content of the graph calculation used in #1437.
