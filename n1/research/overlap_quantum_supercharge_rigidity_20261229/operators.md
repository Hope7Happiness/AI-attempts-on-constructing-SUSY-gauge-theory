# The charge on physical operators, for every SU(N)

This translates [action.md](action.md) into field strengths, gauginos and covariant derivatives, and into traces. The first translation is exact and needs no choice of gauge.

**Status.** The charge below is the one of the formal (twisted, perturbative) theory. That the lattice operators obey it in the continuum limit is conditional on the four properties in [lattice.md](lattice.md).

**Conventions.** `S = (1/4g²) ∫ f_{μν}^A f_{μν}^A`, `∇ = ∂ + [A,·]`, `[t_b,t_c] = f_{abc}t_a` with an orthonormal basis, for SU(N) `tr t_a t_b = -½δ_{ab}`. The charge is `Q = q_-`, normalized by `Q A_{+i} = -2λ̄_i`
as in Li–Liu–Chang, [arXiv:2611.24160v2](https://arxiv.org/pdf/2611.24160v2). Write `D_i = ∇_{+i}` with `i = 1, 2` the dotted index, `f = f_{++} = [D_1,D_2]`, `ε^{12} = 1`, `(ad_A)_{DE} = f_{AED}`. For the SU(2) lattice theory `g² = 4/β_W` at leading order.
All statements are modulo the gaugino equation `D_1λ̄_2 = D_2λ̄_1`, equivalently up to the antifield terms of the paper.

## 1. Covariant words are the jets of the formal letters

At tree level

    Q f = 0,     Q λ̄_i = 0,     Q D_i X = D_i Q X - 2[λ̄_i, X].                                          (1)

**Lemma.** Put `(z·D) = z_1D_1 + z_2D_2` and

    b(z) = ¼ Σ_k (z·D)^k f / k!,        c(z) = -2 Σ_k (z·D)^k (z·λ̄) / (k+1)! .                          (2)

Then `Q b(z) = [c(z), b(z)]` and `Q c(z) = ½[c(z), c(z)]`, exactly and to all orders in the fields.

*Proof.* `e^{sz·D}` is an automorphism of the bracket. Let `W_s = -2e^{sz·D}(z·λ̄)` and `C_s = ∫_0^s W_r dr`, so `C_1 = c(z)`. Varying each `D` in the exponential with (1) gives `Q(e^{sz·D}X) = [C_s, e^{sz·D}X] + e^{sz·D}QX`. With `X = f` and `s = 1`
this is the first claim. With `X = z·λ̄` it gives `QW_s = [C_s, W_s]`, and the integral over `s` is `½[C_1,C_1]`. ∎

So the dictionary is

    ∂_{i_1}…∂_{i_k} b  ↔  ¼ D_{(i_1}…D_{i_k)} f,        ∂_{i_1}…∂_{i_k} c  ↔  -2 D_{(i_1}…D_{i_{k-1}}λ̄_{i_k)},

with total symmetrization and no further terms. The undifferentiated ghost does not appear, which is the relative complex for gauge invariants. Any other ordering of derivatives is reduced to symmetric ones with `[D_1,D_2] = f`. For example `D_1D_2X = D_{(1}D_{2)}X + ½[f,X]`.

## 2. All loops in physical letters

Let `d_n` be the fans of [action.md (1)](action.md), and replace `b → f`, `∂c → λ̄` in them. The factors ¼ and -2 combine with the value `g²/(32π²)` from [descent.md (4)](descent.md) to

    Q = -2 Σ_{n≥0} (g²/8π²)^n d_n[f, λ̄] .                                                                  (3)

`Q_n` removes `n` letters `f` and adds one `λ̄`, so the factor is the same on every operator. In particular

    Q_n( f^{A_1} ⋯ f^{A_{n+1}} ) = 2/((n!)³(n+1)) (g²/8π²)^n Σ_σ (ad_{A_σ(1)}⋯ad_{A_σ(n+1)})_{DE}
                                     ε^{i_1j_1}⋯ε^{i_nj_n}  D_{(i_1}…D_{i_{n-1}}λ̄_{i_n)}^D  D_{(j_1}…D_{j_n)}f^E,      n ≥ 1.     (4)

The first cases, for any simple gauge group:

    Q_1( f^A f^B )    = (g²/8π²) {ad_A, ad_B}_{DE} ε^{ij} λ̄_i^D D_jf^E,
    Q_1( f^A λ̄_i^B )  = (g²/24π²) (ad_A ad_B)_{DE} ε^{jk} ( D_iλ̄_j^D λ̄_k^E + 2 λ̄_j^D D_iλ̄_k^E ),
    Q_1( λ̄_i^A λ̄_j^B ) = 0,
    Q_2( f^A f^B f^C ) = (1/12)(g²/8π²)² Σ_σ (ad ad ad)_{DE} ε^{ij}ε^{kl} D_iλ̄_k^D D_{(j}D_{l)}f^E .             (5)

On a longer word sum over the choices of letters. `Q_n` vanishes on fewer than `n+1` letters and when two of the chosen letters are gauginos.

## 3. Traces, for every N at once

For matrices `Σ_a t_a ⊗ t_a = -½(P - 1/N)` with `P` the exchange. In a fan every contracted pair has one member inside a commutator, so the `1/N` part drops out at all orders. Each fan is a polynomial in `N` on multi-trace words. The path in (4)
becomes a nested commutator: replace `n` of the letters by `t_1, …, t_n` and the last one by

    [ f', [ … [[λ̄', t_1], t_2] …, t_n ] ],                                                                  (6)

where `λ̄'`, `f'` are the two outputs, and contract. For two neighbours

    Q_1( … f f … ) = -(g²/16π²) ε^{ij} ( N ( … (λ̄_i D_jf + D_jf λ̄_i) … ) + 2 tr(λ̄_i D_jf) ( … 1 … ) ),           (7)

with a minus sign for each gaugino to the left.

**Planar limit.** At leading order in `N` with `g²N` fixed, only neighbours in the same trace interact, in the order of the trace or its reverse. In the formal letters with `a = g²N/(64π²)`,

    Q_n( … b(z_1) ⋯ b(z_{n+1}) … ) = a^n F_n(z; p, q) (p∧q)^n ( c(p) b(q) - b(p) c(q) ),
    Q_n( … b(z_1) ⋯ c(z_m) ⋯ b(z_{n+1}) … ) = a^n F_n(z; p, q) (p∧q)^n c(p) c(q),   for every m,                (8)

as products of matrices, with the sign from the ghosts to the left of the run. With `C = c + θb` this is one rule, `C⋯C ↦ a^n F_n (p∧q)^n C C`: `n+1` neighbours become two.

*Proof of (8).* Peel off the first letter of the path. For the order of the trace the innermost step is `Σ_t t [c, t] = ½(N c - tr c)`, which closes one index loop, and `n` steps give `(N/2)^n c b`. The case `n = 0` is `[c, b]`.
The reversed path gives the mirror image, with `F_n(z_{n+1}…z_1;p,q) = F_n(z_1…z_{n+1};q,p)`. In double-line notation any other order is nonplanar, or has legs on both edges of the ribbon, and has fewer index loops. ∎

## 4. Low operators

The unit of the `n`-loop entry is `(g²/16π²)^n`. Indices on `f` are symmetrized derivatives, and those on `λ̄` include its own: `f_{ij} = D_{(i}D_{j)}f`, `λ̄_{12} = D_1λ̄_2 = D_2λ̄_1`. The tree charge vanishes on all of them.

| Operator | One loop | Two loops | Three loops |
|---|---|---|---|
| `tr λ̄_1λ̄_2` | 0 | 0 | 0 |
| `tr f λ̄_i` | `2N ∂_i tr λ̄_2λ̄_1` | 0 | 0 |
| `tr ff` | `-4N ε^{ij} tr λ̄_i f_j` | 0 | 0 |
| `tr fff` | `-3N ε^{ij} tr f{λ̄_i, f_j}` | 0 | 0 |
| `tr f λ̄_1λ̄_2` | `(N/3) tr(λ̄_2λ̄_2λ̄_{11} - λ̄_{22}λ̄_1λ̄_1)` | 0 | 0 |
| `(tr ff)²` | `-8 ε^{ij}( N tr ff tr λ̄_i f_j - tr [f,λ̄_i][f,f_j] )` | `(10N/3) W_2` | `-(5N²/27) W_3` |
| `tr ffff` | `-4 ε^{ij}( N tr ff{λ̄_i,f_j} + 2 tr ff tr λ̄_i f_j - 2 tr fλ̄_i tr ff_j )` | `(N²/3 + 2) W_2` | `-(N³/54 + N/9) W_3` |

Here `W_2 = ε^{ij}ε^{kl} tr f [f_{jl}, λ̄_{ik}]` and `W_3 = ε^{ij}ε^{kl}ε^{mn} tr λ̄_{ikm} f_{jln}`. For `N = 2` the last two rows agree with `tr ffff = ½(tr ff)²`.

[act_physical.py](act_physical.py) prints the charge on any product of traces:

```sh
python3 -I -B act_physical.py "tr(f f) tr(f f)" --loops 3
python3 -I -B act_physical.py "tr(f10 l01 f)"        # f10 = D_1 f, l01 = the gaugino with dotted index 2
```

It does not use the trace relations of small `N`, so for a fixed `N` the printed terms can be dependent.

## 5. The product of two curvature squares

For the product of two separated `tr ff`, [descent.md (6)](descent.md) becomes, for every `N`,

    tr ff ⋆ tr ff = (tr ff)² + (g²/4π²) ε^{ij} tr f f_i f_j + O(g⁴).                                          (9)

It satisfies the Leibniz rule at first order: `Q_1` on `(tr ff)²` minus its action on the two factors is the single trace in the table, and it cancels against `-2ε^{ij} tr [f,λ̄_i][f,f_j]`, the tree charge of `ε^{ij} tr f f_i f_j`.

## 6. Checks

[check_operators.py](check_operators.py), about 20 seconds with `--jobs 9`:

* the Lemma in the free associative superalgebra on `D_i, λ̄_i, f`, through fourth order in `z`,
* the trace rule against the SU(2) component formula of #1437, on random words with derivatives and ghosts, up to `Q_3`,
* `Σ_{i+j=m} d_i d_j = 0` for `m = 1, 2, 3` as polynomials in `N`, on random multi-trace words with derivatives and ghosts,
* (4), (5), (7), (8) for `n ≤ 3`, the table and (9).

## Not covered

* The charge acts here on words in `f`, `λ̄_i` and `D_i`. The other letters of the theory pair up at tree level, and quantum corrections on them are a choice of scheme, see [lattice.md](lattice.md).
* The charge `q_+` acts in the same way on `f_{--}`, `λ̄_i` and `∇_{-i}`, and the conjugate charges on the reflected letters.
* A redefinition of the operators at second order in `g²` changes `Q_2` and higher terms, see [Theorem 1](rigidity.md).
* We have not searched the literature for the planar rule (8), and claim no priority.
