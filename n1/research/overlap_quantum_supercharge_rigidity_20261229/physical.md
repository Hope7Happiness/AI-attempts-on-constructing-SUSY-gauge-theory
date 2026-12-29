# The physical charge on separated fields through dimension twelve

Status: conditional on the field comparison of [#1098](../overlap_adjoint_20261205/reduced_differential_20261228/First.md) and its November inputs. No new estimate for the overlap measure is proved here. What is new is a finite exact calculation and what follows from it.

The question left open in [lattice.md](lattice.md) was whether the charge of the lattice theory is the complete formula of [action.md](action.md), and there the answer needed four structural assumptions about composites. This note gives an answer that does not use them.
It is weaker in one respect: it determines the charge up to a linear change of basis in each graded piece, not coefficient by coefficient.

## 1. What is taken from the repository

All of this is due to Shaoyang Guo's packets [reduced differential](../overlap_adjoint_20261205/reduced_differential_20261228/README.md) and [current rays](../overlap_adjoint_20261205/current_rays_20261228/README.md), with the hypotheses stated there. I have read these proofs and use them as input. I did not check their analytic estimates again.

`U` is the space of separated gauge-invariant fields modulo null fields and constants, `q` the physical charge, `n` the left weight, `w` the dimension. `q` preserves the filtration by `β = w+n`. Pass to one graded piece `β = 3N/2`. After the free pairs of
the other letters are cancelled, the physical complex becomes `(A_N, T_l)` for every large normalization level `l`. Here `A_N` is the space of invariant words in the jets of `b` and `∂c` with `w_1+w_2 = N` in the bidegree of [cohomology.md](cohomology.md). It is graded by the ghost number `r`, and
`2n = N-r`, `w = N+r/2`.

* **(a)** `T_l = s_l (δ + o(1))` with numbers `s_l ≠ 0`, `s_l → 0`. The operator `δ` is the tree charge `d_0`.
* **(b)** A *list* is a monomial in formal derivatives of `S = c_1·c_2`, `J_i = c_i·b`, `B = b·b`. `E` evaluates it as a word and `D` is the odd derivation of lists

      D S = 0,     D J_i = ∂_i S,     D B = 2(∂_2 J_1 - ∂_1 J_2).                                              (1)

  For every list `F` there are vectors `v_l → EF` in `A_N` with `T_l v_l / α_l → E D F`. The numbers `α_l ≠ 0` do not depend on `F`, and `α_l/s_l → 0`. The factor 2 in (1) is the [two-product test](../overlap_adjoint_20261205/current_rays_20261228/Scale.md).

The [rank comparison](../overlap_adjoint_20261205/current_rays_20261228/Incoming.md) of these two scales was used there at `N = 28`, `r = 10` and at `N = 8`, `r = 1`. Below it is applied to every word with `N ≤ 12`.

## 2. The triangle is the same derivation

Let `H = H(A_N, d_0)`. All `EF` are `d_0`-closed.

**Lemma 6.** On `H` the triangle acts by `d_1 [EF] = c [E D F]`, with one number `c ≠ 0` that depends only on the normalization of the letters (`c = -1` in the code). In particular `[EF] ↦ [EDF]` is well defined on the span of the `[EF]`.

*Proof.* By [Proposition 5 of descent.md](descent.md) there is a bilinear `P_1` with `d_1(XY) - d_1(X)Y - (-1)^{|X|}X d_1(Y) = -(d_0 P_1(X,Y) - P_1(d_0X,Y) - (-1)^{|X|}P_1(X,d_0Y))`. For closed `X, Y` the right side is exact. So `d_1` is a derivation of `H`, and it commutes
with `∂_i`. The values on `S, J_i, B` are `c` times (1). ∎

The ratio 2 that Scale.md finds for the physical charge is therefore the ratio of the triangle. By itself this does not exclude `X'`, since on the generators `X'` is proportional to `d_1` as well. The derivation property on products does.

## 3. The calculation

[check_physical.py](check_physical.py) computes for each bidegree with `N ≤ 12` and each `r`

    h_r = dim H^r,     g_r = dim span [EF] with r ghosts,     i_r = dim span [EDF] in H^r.

**Result.** `g_r = h_r` in all cases, so the lists generate the tree cohomology. And `h_r - i_r - i_{r+1}` is zero except for

| `(w_1,w_2)` | `r` | `n` | `w` | |
|---|---|---|---|---|
| (1,1) | 2 | 0 | 3 | `S`, the gaugino bilinear |
| (3,3) | 2 | 2 | 7 | `X = J_1J_2 - ½ S B` |
| (5,5) | 2 | 4 | 11 | `C_4` of arXiv:2306.01039 |
| (5,5) | 5 | 5/2 | 25/2 | `Y`, the partner found there |
| (6,6) | 4 | 4 | 14 | the term `p⁶q⁶` of the index |

where the value is one. These are the classes of the complete charge in [cohomology.md](cohomology.md), now also for `N = 11, 12`.

The ranks are computed modulo one prime. A rank modulo a prime is a lower bound for the rational rank, and the dimension of `A_N^r` is exact. The two facts used below are lower bounds on ranks (for `d_0` together with the columns `EDF`, and for `d_0` together with the `EF`), so nothing depends on the choice of the prime.

## 4. The charge up to a change of basis

**Theorem 7.** Assume (a) and (b). Let `N ≤ 12` and `d(h) = d_0 + h d_1 + h² d_2 + …` the complete charge. There are numbers `h_l → 0`, `h_l ≠ 0`, and linear maps `G_l → 1` on `A_N` that preserve `r` and commute with the dotted rotations, with

    T_l = s_l G_l d(h_l) G_l^{-1}          for all large l.                                                     (2)

The numbers `h_l` do not depend on `N`. A field of dimension `w` has `n ≤ w/2`, so `N ≤ w`. So on the associated graded of all separated fields of dimension at most twelve, with any number of letters and derivatives, the physical charge is the complete charge with all its loops, up to
the size of the charge and a linear redefinition of the operators close to the identity.

*Proof.* Split `A_N = B ⊕ H ⊕ K` with `d_0: K → B` bijective, compatibly with the rotations. Let `D̂` be the map `[EF] ↦ [EDF]` on `H` of Lemma 6, defined on all of `H` because the lists generate. We show for both families

    t = s·g (d_0 + (α/s) τ) g^{-1},      g → 1,   τ: H → H,   τ → D̂,   τ² = 0.                                  (3)

By (a) and the perturbation lemma, `T_l/s_l = g_l(d_0 + θ_l)g_l^{-1}` with `g_l → 1` and `θ_l: H → H`, `θ_l² = 0`, `θ_l → 0`. Put `τ_l = (s_l/α_l) θ_l`. For a list `F` the vectors `u_l = g_l^{-1}v_l` tend to `EF`, and `(s_l d_0 + α_l τ_l)u_l/α_l` tends to `EDF`. Project to `H`, where `d_0` contributes nothing:
`τ_l (u_l)_H → [EDF]` and `(u_l)_H → [EF]`. Choose lists whose classes are a basis of `H`. Then `τ_l → D̂`. For the formal family `d(h)` take `s = 1`, `α = ch`, and `v = EF` corrected at first order: `d(h)EF = h d_1EF + O(h²)`, and by Lemma 6 `d_1 EF = c EDF + d_0 z`, so `v = EF - h z` works.

Next, `D̂² = 0` as a limit, `rank τ_l ≥ rank D̂` in each degree for large `l`, and `rank τ^{r-1} + rank τ^r ≤ h_r`. By §3 the number `h_r - i_r - i_{r+1}` is the dimension of the cohomology of `D̂` at `r`, and it is nonzero in no two neighbouring degrees. So for each arrow
`H^r → H^{r+1}` one of the two ends has no cohomology, and there the inequality fixes both ranks. Hence `τ_l` and `D̂` have the same ranks. The differentials on `H` with given ranks form one orbit of the group of graded linear maps, and the map from the group to the orbit has continuous local sections. So `τ_l = k_l D̂ k_l^{-1}` with
`k_l → 1`, and `τ_l` in (3) can be replaced by `D̂`. The same holds for the formal family. Compare the two at `c h_l = α_l/s_l`. All steps can be done equivariantly, on each isotypic component. ∎

**Corollary 8.** The cohomology of `q` on the associated graded of `U` at `N ≤ 12` has dimension one at the five places of the table and is zero elsewhere. All five classes are scalars of the dotted rotations.

This uses no expansion in the coupling, no bound on the number of letters that the charge touches, and no statement about coincident products. `h_l` is small because of (a) and (b), not by assumption.

## 5. Beyond the associated graded

The charge can also lower `N`. The left weight and the charge modulo four leave only the outputs

    (N, r) → (N-4s, r+1-4s),      s ≥ 0,                                                                     (4)

which lower the dimension by `6s`. These are the places for `Λ^{6s}`, that is, for instanton effects.

**Theorem 9.** Assume (a) and (b). Consider all separated fields of left weight `n ≤ 3`, of **every** dimension. Modulo `q`-exact fields, the `q`-closed ones are spanned by

* `S`, at `n = 0`, which is not exact, and
* either nothing else, or one class `X` at `n = 2` and one class `Y` at `n = 5/2`.

The second alternative holds exactly when `Y` can be completed to a closed field, that is, when the one possible matrix element `q Y = κ X`, with `X` of dimension 7 and `qY` of dimension 13, vanishes.

*Proof.* The bound `H^r_h(d_0; j) = 0` for `j < c(r)` of [Rays](../overlap_adjoint_20261205/current_rays_20261228/RAYS.md), with `c(r) = 1,2,4,6,8,11,14,…`, and `j ≤ N = 2n+r` give `c(r)-r ≤ 2n`. For `2n ≤ 6` this means `r ≤ 6` and `N ≤ 12`. So Corollary 8 covers every dimension at these weights. Negative `n` is
excluded because `c(r) ≥ r`. At a filtration bound the complex is finite, and the spectral sequence of the filtration starts with Corollary 8 and has the differentials (4) with `s ≥ 1`. The entries that are left at these weights are `(N,r) = (2,2), (6,2), (10,5)`, and among them only
`(10,5) → (6,2)` is of the form (4). A source outside this list would have `n = 1/2` for `S`, `n = 5/2` for `X` and `n = 3` for `Y`, where nothing else is left. The union over filtration bounds is exact. ∎

So a closed field of left weight 1/2, 1, 3/2 or 3 is exact, whatever its dimension. The first question about the charge that the loop formula does not answer is a single number, `κ`. Budzik et al. expect that instantons remove everything except the chiral ring, which here means `κ ≠ 0`. We have not determined it.

## 6. Why so little survives

Without relations the lists form a free graded commutative algebra on the jets of `B, J_i, S`. The complex (1) of generators, `B → J_1, J_2 → S` over `C[∂_1,∂_2]`, is the Koszul complex, whose cohomology is the undifferentiated `S`. So the cohomology of `D` on free lists is `C[S]`.
All other surviving classes measure relations between products. With `K` the lists that evaluate to zero in `H`, the class at `(w_1,w_2;r)` corresponds to a class of `K` at `(w_1,w_2;r+1)`:

* `X` comes from `SJ_i = 0`, since `D X = ∂_1(SJ_2) - ∂_2(SJ_1)`.
* `Y` comes from a relation between three `S` with four derivatives. In Taylor coefficients it is dual to the polynomial `((z_1-z_3)∧(z_2-z_3))²`. The products `(S²)_a S_c` span 7 of the 8 cubic monomials at `(5,5)`, and all seven are `D` of lists that evaluate to zero. The eighth is a new relation, special to SU(2).

`S² = 0` itself is the relation that becomes `S² = const·Λ⁶` in the [chiral ring note](../overlap_adjoint_20261205/overlap_chiral_ring_relation_dec27.md).

## 7. What remains between this and "the lattice charge is the formula"

* Equation (2) holds on the associated graded and up to `G_l`, which is only known to be linear, to commute with rotations and to tend to one. It is not shown to respect translations or products between different `N`. The assumptions (G), (C), (N), (S) of [lattice.md](lattice.md) are what a statement for single coefficients would need.
* `κ`, and for `N > 12` further elements of type (4).
* Products at coincident points and the full algebra of the four charges are not addressed.
* The range `N ≤ 12` is a limit of the calculation. For larger `N` the argument works wherever the lists generate and the remaining classes are not neighbours.

No mass gap, no grade change and no statement about a different regulator is claimed.
