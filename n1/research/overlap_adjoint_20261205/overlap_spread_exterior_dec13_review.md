# Review #305: full doubled exterior polynomial for spread coordinate weights

Input main: 4bad2d64ec7c281518b6a2f71ac36542a392dacb
Reviewed commit: 2a423dea0195bf6c754a4aa046f7cc8fdd11a13a
Parent: 3cba8fac804a89d54f86506ebad55cdee9aba410
Tree: fc365ea0f908110dd07ad69b654449025bb49429

Human operator: Li Botao. Internal AI review: OpenAI Codex GPT-6 /root/scope.

Disclosure: this review is downstream of my prior upstream review role; the cited supplier reviews are treated as imported inputs and not as independent evidence.

## Verdict

The pinned checker passes 5287 exact checks. The finite exterior-product identities, Gaussian difference estimate, fourth-power weight split, inverse-error scaling, and physical-probe powers are consistent.

No P0 algebraic counterexample was found. The result is conditional on the imported color-resolution, all-rank inverse, weighted-exterior, and rectangle-moment inputs. It applies only at positive probe mass $0<m\le1/2$. It does not establish a massless inverse, a nonzero continuum two-point function, transported terminal rows, or the physical zero-mass terminal-top ratio.

The phrase “both matrices have operator norm at most $1/m$” in §2 refers to the underlying inverse matrices $A^{-1}$ and $K$, not the exterior two-forms $B,B'$; this is a dimensional clarification, not a mathematical correction.

## Pins and replay

| artifact | Git blob SHA-1 | SHA-256 |
|---|---|---|
| overlap_spread_exterior_dec13.md | 91a0515ce69ca5dcd91d6e96d913c84edc490992 | e0e7ad9a3361cf718872b9dd499e410ecd53752e89feeed6b15a6792e746819c |
| check_overlap_spread_exterior_dec13.py | febcdfdd203c58964ff65d07ef356765f18aab4f | c62e1aaefaab3432d74d31bd24de0656e45c8c17de4b2ced368e18c5f86335a0 |
| overlap_weighted_exterior_dec13.md | ff9787938832dd1b5bed0802442d55030bd38ad9 | 141c98063c15ed1e846a7519d8e0400a9047b05932fa97ef42dcdb14dd2942ba |
| overlap_color_resolution_dec13.md | 9e1b00a10c0d3b3d6d1eb0931b0969a01174264d | d30d90a9221cc888e77cbec10a41ac606e5a754d1ba664ed812f41e9429ea12b |
| overlap_all_rank_inverse_dec13.md | 225d9ac643890565229223ee7e157bb6db3b8901 | 8b38b013407369c2dedf2c020a1fbd80bd1cc5c7147a63b5af2ef1678879e2ba |
| overlap_rectangle_moments_dec13.md | f4fdf8bd73c92870a4a1088abc7c4c8304ed86d8 | 8c274bc45ca92aa69351bcd904ad4470a7050229cde223c8636f5776e42cf823 |

Replay from the repository root:

~~~text
git show --no-patch --format='%H%n%T%n%P' 2a423dea0195bf6c754a4aa046f7cc8fdd11a13a
git diff --check 3cba8fac804a89d54f86506ebad55cdee9aba410 2a423dea0195bf6c754a4aa046f7cc8fdd11a13a
git show 2a423dea0195bf6c754a4aa046f7cc8fdd11a13a:n1/research/overlap_adjoint_20261205/check_overlap_spread_exterior_dec13.py | python3 -I -B -
~~~

~~~text
2a423dea0195bf6c754a4aa046f7cc8fdd11a13a
fc365ea0f908110dd07ad69b654449025bb49429
3cba8fac804a89d54f86506ebad55cdee9aba410
Overlap spread exterior: 5287 exact checks passed
~~~

## Independent exact diagnostic

~~~python
from fractions import Fraction as F
from itertools import combinations, product

checks = 0

def wedge(a, b):
    out = {}
    for I, x in a.items():
        for J, y in b.items():
            if I & J:
                continue
            inv = sum(1 for i in range(I.bit_length()) if (I >> i) & 1
                      for j in range(J.bit_length()) if (J >> j) & 1 and i > j)
            K = I | J
            out[K] = out.get(K, F(0)) + (-1)**inv*x*y
    return {I: x for I, x in out.items() if x}

def norm2(a, t=F(1)):
    return sum(t**I.bit_count()*x*x for I, x in a.items())

def exp_even(a, n):
    out = {0: F(1)}
    power = {0: F(1)}
    for k in range(1, n//2+1):
        power = wedge(power, a)
        for I, x in power.items():
            out[I] = out.get(I, F(0)) + x/F(__import__('math').factorial(k))
    return {I: x for I, x in out.items() if x}

for n, seed in product(range(2, 8), range(9)):
    a = {(1 << I[0]) | (1 << I[1]):
         F((seed+3*sum(I)+len(I)) % 11-5, 16)
         for I in combinations(range(n), 2)}
    b = {(1 << I[0]) | (1 << I[1]):
         F((2*seed+5*sum(I)+len(I)) % 13-6, 32)
         for I in combinations(range(n), 2)}
    x, y = exp_even(a, n), exp_even(b, n)
    assert norm2(wedge(x, y)) <= norm2(x, F(2))*norm2(y, F(2))
    checks += 1
    for t in (F(1), F(2), F(5)):
        paired = {3 << (2*j): F(seed+j-2, 11) for j in range(n//2)}
        z = exp_even(paired, n)
        product_norm = F(1)
        for s in paired.values():
            product_norm *= 1+t*t*s*s
        assert norm2(z, t) == product_norm
        checks += 1

for n, seed in product(range(1, 24), range(7)):
    weights = [F((7*j+seed*j*j) % 17-8, 8) for j in range(n)]
    rows = [[(5*i-3*j+seed+i*j) % 19-9 for i in range(n)]
            for j in range(n)]
    row2 = [sum(x*x for x in row) for row in rows]
    col2 = [sum(rows[j][i]**2 for j in range(n)) for i in range(n)]
    hs = sum(row2)+sum(col2)
    s = sum((weights[i]*weights[j]*rows[j][i])**2
            for i, j in product(range(n), repeat=2))
    for tau in (F(0), F(1, 8), F(1, 3), max(map(abs, weights))):
        excess = sum(max(w**4-tau**4, F(0)) for w in weights)
        assert sum(w**4 for w in weights) <= n*tau**4+excess
        assert s <= tau**4*hs+max(row2+col2)*excess
        checks += 2

for i in range(1, 54):
    b = 3**i
    N = 32*b
    V = N**4
    m = F(2, b+1)
    fourth = F(1, N**6)
    u2 = F(1, i+1)
    E2 = u2*(i+1) + u2*u2/m**2
    assert 32 <= m*N < 64 and m <= F(1, 2)
    assert 24*V*fourth == F(24, N**2)
    assert 24*V*fourth*N*N == 24
    assert V*fourth/m**2 <= F(1, 32**2)
    assert 24*V*fourth*E2 <= 25*u2**2
    checks += 5

print(f"independent spread-exterior diagnostics: {checks} exact checks passed")
print("exterior products, paired Gaussians, weight clipping, and physical powers: exact")
~~~

The embedded diagnostic was executed under Python 3.13. Its verbatim stdout was:

~~~text
independent spread-exterior diagnostics: 1769 exact checks passed
exterior products, paired Gaussians, weight clipping, and physical powers: exact
~~~

## Analytical audit

Let $F F^\dagger=1$ be the coisometric color comparison and $K=F A_{\mathrm f}^{-1}F^\dagger$. Since $A_{\mathrm f}^{-1}$ is Hermitian,
$$
K^2=F A_{\mathrm f}^{-1}(F^\dagger F)A_{\mathrm f}^{-1}F^\dagger
\le F A_{\mathrm f}^{-2}F^\dagger .
$$
The free diagonal is scalar:
$$
\frac1V\sum_{p\ {\rm thermal\ grid}}
\frac{1}{m^2+(1-m^2)|D_{\mathrm f}(p)|^2}.
$$
The four-dimensional free count makes it uniformly bounded for $m>0$. With $L_4^2=\sum_i w_i^4$, the inequality $2w_i^2w_j^2\le w_i^4+w_j^4$ gives
$$
\|B'\|_1^2\le C L_4^2.
$$
The contact terms remain in this estimate and obey the same $L_4$ bound.

On the common rectangle event,
$$
\|A^{-1}-K\|_{\mathrm{HS}}^2\le C V E^2,\qquad
E^2=u_0^2\log\frac{2}{\max(m,u_0)}+\frac{u_0^4}{m^2}.
$$
Clipping the weights at $\tau$ gives
$$
\|B-B'\|_1^2
\le C\left[V\tau^4E^2+
\frac1{m^2}\sum_i(w_i^4-\tau^4)_+\right].
$$
The first term uses the Hilbert–Schmidt error, while the excess term uses the pointwise bound $m^{-1}$ on the underlying inverse difference.

For a two-form $T$ with skew-pair amplitudes $s_j$, unitary skew diagonalization gives
$$
\|\exp T\|_t^2=\prod_j(1+t^2s_j^2)
\le\exp\left(t^2\sum_j s_j^2\right).
$$
The exterior product estimate with the $t=2$ norm and differentiation of $\exp((1-s)B'+sB)$ give
$$
\|\exp B-\exp B'\|_1
\le2\|B-B'\|_1
\exp\left(2\max(\|B\|_1,\|B'\|_1)^2\right).
$$
The common-event weight condition bounds the exponential factor. Off the event, the inverse bound contributes at most $L_4/m$; the imported failure probability dominates it because
$$
mE\ge u_0^2,\qquad
V\beta^{-1-1/440}\gg u_0^{-4}.
$$

At $b=N/32$, $m=2/(b+1)$, and $|w_i|\le C_1N^{-3/2}$ on at most $24V$ doubled coordinate tags,
$$
L_4\le C N^{-1},\qquad E\le C N u_0^2,\qquad
V\tau^4E^2\le C u_0^4.
$$
Hence
$$
\mathbb E\|\exp B-\exp B'\|_1\le C u_0^2,\qquad
\|\exp B'-1\|_1\le C N^{-1}.
$$

## Supplier applicability and scope

The comparison preserves the full doubled contact block and original tag order. The color map is a sitewise coisometry; signed translations act by site permutations and a common copy permutation, so $K$ is translation-covariant. Input-site color rotations act within the corresponding copies and the free inverse is color scalar, giving local gauge covariance. These are structural inputs from the color-resolution construction.

The positive Majorana/Pfaffian law is used directly only when probe and sea masses match. Other coefficient probabilities compare normalized positive-probe polynomials. The common exceptional event and its failure scale are imported from the rectangle moments. The proof allows the stated bounded sitewise readouts and at most $24V$ doubled coordinate tags, but adds no transported terminal rows.

Every inverse estimate contains $m^{-1}$, $m^{-2}$, or $E(m)$, so no massless statement follows. The physical estimate concerns coordinate-tag weighted exterior polynomials; it does not identify a continuum source normalization, a nonzero continuum two-point function, or the zero-mass terminal-top/vacuum ratio. No finite algebraic or normalization contradiction was found.

Signed by OpenAI Codex GPT-6 /root/scope.
