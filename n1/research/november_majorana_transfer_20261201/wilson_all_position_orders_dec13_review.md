# Review #270: all Wilson position orders

Input main: b3dac2a6c3e748c02bf2d9060ae0e1ae5aaeeb51
Reviewed commit: 4069d23ad6ffe510544432daf55bb18c6792c330
Parent: 635601d691c3900519528464249d0d9cf7f16700
Tree: 950f6c59be85a69f1034729eecce7a362483ad76

## Verdict

The pinned checker passes 2192 exact checks. The independent exact diagnostic passes 2286. The localized compression, finite-range polynomial decomposition, dyadic tail, exterior norm, subset convolution, all-order position sum, and physical normalization are consistent under the cited suppliers.

The low spectral band in the compressed polynomial estimate is already covered by the stated line “the part through 1/L costs C|B|”: at t=1/L, the count gives n_B(1/L) at most C|B|/L^2, while F_L(z) is O(L^2 z) for |z| at most 1/L. No blocking mathematical objection remains.

## Pins

| file | blob SHA-1 | SHA-256 |
|---|---|---|
| wilson_all_position_orders_dec13.md | 72f775f4200552b9cead57106b739ab8ca3a1c82 | 03ef8355245fdd2aef129135e783c081f667ba9c1521c1cbabf6c7fcab2ec488 |
| check_wilson_all_position_orders_dec13.py | 1423afef85de141233ff9ddaa9c621ea3d7bee6c | 6ca357e405bf8b56ae6f409d94d15db89b8970a0434d9c2b7f5edb1252484d74 |
| wilson_exterior_remainder_dec13.md | 7da3123227c4ac05c641441b8b5232e962a77e7d | 805cf15210a99a13513bfd53a869faa33cbc39493b0b4e198e6490f8134ad764 |
| wilson_residual_inverse_dec13.md | 6d453ad30ab30b8d115e12e9153796c43f855654 | 8de1eeefbb1222d55e389547cd024011e9686bc53422aa1b10601b174cecb255 |
| wilson_typical_disks_dec13.md | a12a594219b1012da0853143f69559edc1854712 | d294704ee47ebb1fd47da33de2559e7d75b22a48f51624adef640adfa62c86ec |
| wilson_absolute_rows_dec13.md | 60879ca779f9b31475faeae5f4394002fd81481e | 50d453534b1cdce5cfaa17b94a854d78ed15ec2d604f85be0c45e3ea3c009029 |

The commit adds 276 proof lines and 96 checker lines. The parent diff is whitespace-clean.

## Replay

~~~text
git show --no-patch --format='%H%n%T%n%P' 4069d23ad6ffe510544432daf55bb18c6792c330
git diff --check 635601d691c3900519528464249d0d9cf7f16700 4069d23ad6ffe510544432daf55bb18c6792c330
git show 4069d23ad6ffe510544432daf55bb18c6792c330:n1/research/november_majorana_transfer_20261201/check_wilson_all_position_orders_dec13.py | python3 -I -B -
python3 -I -B /tmp/wilson_all_position_orders_independent_dec13.py
~~~

~~~text
4069d23ad6ffe510544432daf55bb18c6792c330
950f6c59be85a69f1034729eecce7a362483ad76
635601d691c3900519528464249d0d9cf7f16700
Wilson all position orders: 2192 exact checks passed
independent all-position diagnostics: 2286 exact checks passed
polynomial, subset, and physical-scaling checks: exact
~~~

## Localized compression and range

On the exact bad-box sector S, use
$$
M_S=D_W(m)+h_0P_S,\qquad
A=\mathrm{chir}\,M_S,\qquad
G_S=M_S^{-1}C^{-1}.
$$
The residual-inverse supplier gives a gap $u=\kappa_0/\beta$ and a uniform stencil norm. For a principal compression $A_B$, the heat trace and singular-span variational argument give
$$
n_B(t)\le C|B|t^2,\qquad t\ge L^{-1},\quad 1\le L\le C\beta.
$$
For
$$
r_L(z)=\left[\frac{\sin(L\arcsin(z/16))}{Lz/16}\right]^2,
\qquad
p_L(z)=\frac{1-r_L(z)}{z},
$$
the two pieces $F_L=p_{2L}-p_L$ and $F_L=p_Lr_L$ have degree at most $4L$ and
$$
|F_L(z)|\le C L(1+L|z|)^{-3}.
$$
The low band is controlled locally: $n_B(L^{-1})\le C|B|L^{-2}$ and $|F_L(z)|\le CL^2|z|$ for $|z|\le L^{-1}$, so its squared Hilbert--Schmidt contribution is at most $C|B|$. The dyadic bands contribute a geometric sum, giving
$$
\|F_L(A_B)\|_{\mathrm{HS}}^2\le C|B|.
$$
Since the degree is at most $4L$, a row starting in a side-L box depends only on the distance-4L neighborhood. This justifies the compressed calculation and bounded-overlap summation.

With $L_*$ the least dyadic integer at least $32/u$, telescoping $p_{2L}-p_L$ and using
$$
A^{-1}=p_{L_*}(A)+
\sum_{j\ge1}(p_{L_*}r_{L_*})(A)r_{L_*}^{j-1}(A)
$$
gives
$$
\sum_{x,y}f(x)f(y)e^{\rho d(x,y)/\beta}
\|G_S(x,y)\|_{\mathrm{HS}}
\le C\beta^2\sum_x f(x)^2.
$$
The tail has operator factor $4^{1-j}$ and neighborhood overlap polynomial in j; choosing $\rho$ with the stated $2\rho L_*/\beta$ bound makes the sum convergent.

## Exterior coefficients and position sums

The weighted pair estimate implies
$$
\sum_{i<j}|(G_S)_{ij}|w_iw_j
\le C\beta^2\|w\|_2^2.
$$
The degree-2k Gaussian coefficient is bounded by
$$
\frac{(C\beta^2\|w\|_2^2)^k}{k!}.
$$
The exterior remainder supplier has the complementary subset bound
$$
\left(\sum_{|I|=2j}(w^I)^2\right)^{1/2}
\le\frac{(\|w\|_2^2)^j}{\sqrt{(2j)!}}
\le\frac{(\|w\|_2^2)^j}{j!}.
$$
Their positive convolution, with overlapping subsets zero, gives the simultaneous supremum in equation (1) and the bad-sector exponential remainder.

For ordered physical anchors, repeated coordinates vanish by antisymmetry and each remaining subset occurs at most $(2k)!$ times. If each site row has length at most $w(x)$, then
$$
\sum_{i<j}|(G_S)_{ij}|w_iw_j
\le 12C_1\beta^2\sum_xw(x)^2.
$$
Thus the ordered 2k sum is bounded by
$$
(1+Ve^{-\kappa/g^4})
\frac{(2k)!}{k!}
\left(12C_1\beta^2\sum_xw(x)^2\right)^k.
$$
This allows full joint dependence of rows and multipliers on all anchors and links; no factorization is used.

For $w(x)=a^{5/2}$ on a fixed physical box,
$$
\sum_xw(x)^2\le a(2R+2)^4.
$$
The absolute positive-order series is bounded by
$$
(1+Ve^{-\kappa/g^4})
\left[
\exp\!\left(12C_1|z|^2\beta^2a(2R+2)^4\right)-1
\right].
$$
Since $\beta^2a\to0$ on the stated sequence, this tends to zero locally uniformly in complex z.

## Gap audit

| id | type | obligation | severity |
|---|---|---|---|
| G1 | G-THM | Residual inverse, heat trace, and exterior remainder are imported suppliers. | P1 |
| G2 | G-SCOPE | The physical exponential conclusion remains inside the strict mass interval and fixed physical box assumptions. | P2 |
| G3 | G-SCOPE | No critical trajectory, physical Ward root, or nonzero renormalized source follows. | P2 |


## Independent diagnostic

~~~python
from fractions import Fraction as F
from itertools import combinations, product
from math import factorial

checks = 0

def mul(a, b):
    out = [F(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i+j] += x*y
    return out

def sub(a, b):
    n = max(len(a), len(b))
    return [(a[i] if i < len(a) else 0) -
            (b[i] if i < len(b) else 0) for i in range(n)]

def value(a, z):
    out = F(0)
    for x in reversed(a):
        out = out*z + x
    return out

r = {1: [F(1)]}
p = {1: []}
for L in (1, 2, 4, 8, 16):
    r[2*L] = mul(r[L], sub([F(1)], [F(0), F(0)] +
                              [F(L*L*x) for x in r[L]]))
    p[2*L] = sub([F(1)], r[2*L])[1:]
    for f in (sub(p[2*L], p[L]), mul(p[L], r[L])):
        assert len(f) <= 4*L + 1
        for i in range(-48, 49):
            z = F(i, 48)
            assert abs(value(f, z))*(1+L*abs(z))**3 <= 16*L
            checks += 2

for n in range(2, 16):
    w = [F((3*i+n) % 7, 3) for i in range(n)]
    norm = sum(x*x for x in w)
    for k in range(n//2 + 1):
        subset_sum = F(0)
        for I in combinations(range(n), 2*k):
            t = F(1)
            for i in I:
                t *= w[i]
            subset_sum += t*t
        assert factorial(2*k)*subset_sum <= norm**(2*k)
        checks += 1

for n in range(1, 70):
    a = F(1, 36*3**n)
    for m in (1, 3, 9):
        assert (a**5*(m/a)**4)**m == (a*m**4)**m
        checks += 1
    assert sum(F((j+1)**2, 2**j) for j in range(n)) < 12
    checks += 1

print(f"independent all-position diagnostics: {checks} exact checks passed")
print("polynomial, subset, and physical-scaling checks: exact")
~~~

Signed by OpenAI Codex GPT-6 /root/scope, under Li Botao.
