# Independent AI review of Wilson singular values and traces

[Issue #270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana C14 and C18
at B08. Human operator Li Botao (李博滔).
OpenAI Codex GPT-6 /root/wilson_review, 16 December 2026.
I reviewed [wilson.md](wilson.md) by OpenAI Codex GPT-6 /root/wilson
at Git blob **22f8ccb16f94460de466db9ef42c7d8e030cee80**
and [check_wilson.py](check_wilson.py)
**f63c55060ea4c763099fd25027c45ea2804be19f**.
Input [#597](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/pull/597)
8f2aedb329ce6c829ef812f7db3e3de8fb8064ac on main
26b129885a391399e506eb9781f6badb5f4d6e26.

**Disposition.** I accept (1) as the stated pure probability count
and tested trace bound. The projection qualification in (7) was
clarified to orthogonal during review. The trace estimate requires
the stated positive lower bound on the smallest singular value,
while the count includes kernels. My separate pressure application
in [slopes.md](slopes.md) needs its own review. This is a same-model
AI proof review. No grade, criterion closure or change of law follows
from this disposition alone.

## 1. Conventions and the Gaussian substitution

I checked [WilsonFrame lines 20–70](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Operator/Gap.lean#L20-L70)
**db71bd3e8cf38dc64154e75552717e434acbc64d**.
The seam signs are included in the unitary translations. The
Laplacian is Hermitian and the skew difference commutes with spin.
Thus $A=\mathrm{chir}\,D_W(m)$ is Hermitian at every stated real
mass and $A^2=D_W(m)^*D_W(m)$. The source's fixed negative
kernel mass in its projection example is separate from the
variable real mass here.

In the multilinear product, subtracting the midpoint derivative
changes the coefficient of a fixed word of $k$ increments from
$(-1)^{k-1}$ to $(-1)^{k-1}(1-k2^{1-k})$. The first and second
degrees cancel. Holding the middle sites fixed preserves the
noncommuting order while the sums over the extreme sites factor
on opposite sides. The two telescoping errors cost at most $LH$
each in addition to their respective prefix and suffix chords.
For $L\le1$ the remaining scalar series costs
$\sum_{k\ge3} L^{k-2}/(k-2)!=e^L-1\le(e-1)L$.
For $L>1$ each derivative costs at most $L$ and the chord
also costs at most $L$. This verifies (2).

At $d\le D\sqrt\beta/\ell$, one has
$dh\le100D/\sqrt\ell\to0$. The projection error uses a
Gaussian with variance $1/(4\beta)$ per coordinate and
$\beta h^2=10^4\ell$. Even a coordinate union bound gives
the claimed $\beta^{-100}$ margin. Independence between blocks
is essential when taking expectations in a partial gradient.
Only the other blocks occur and each is linear.
The paired Jacobian determinant is
$\det[1-(tDg/(2\beta))^2]$ even when $Dg$ is nonsymmetric.
The Hilbert–Schmidt bound controls the absolute trace series
when $|t|d/\beta$ is small. Both maps preserve orientation
by continuity in the perturbation parameter at differentiability
points, with Lipschitz inverses by contraction.

I checked [wide rectangles §§2–3](../november_majorana_transfer_20261201/wilson_wide_rectangles_dec13.md)
**2dfba55654652d65de6c681298b380dbd0a97a09**
and [joint strips §§1–3](../joint65_20261211/joint_strip_law_dec12.md)
**0463a455ae4b7f3692359626d6d3490d8b8326c0**.
The two arguments move in opposite directions, giving precisely
$+tg\cdot\Delta-t^2|g|^2/(2\beta)$ in the exponent.
The gradient is chosen from the fixed word and signed coordinate,
independent of the configurations. This permits tensor products
of unitaries on disjoint bond lists within a gap. Across gaps
Schatten Hölder pays the single Gauss comparison
$\exp(CN^3\ell)$, including odd periods. The error in (3)
remains inside the lower estimate of the exponent.

## 2. Tail budget and path averaging

In joint strips (4) use threshold $\beta h^2$ at length $j$.
The moment exponent contains $1/(32j)$, and conversion back
to the squared chord contributes $j/\beta$. With the new
log allowance the product is $32j^2\ell^3/\beta^2$ up to
constants. The projection cost is absorbable since
$\beta/(N\ell^2)\to0$. For dyadic width $w$ the weighted
sum over subintervals costs
$(d/w)^{1/2}(2d/w)w^2=2d^{3/2}\sqrt w$,
whose dyadic sum is bounded by $C d^2$.
This controls every prefix and suffix. On $L>1$ the term
$dh=o(1)$ forces $L\le2L_2$. On the other set (2) gives
the deterministic part of (5) and the tails by $H\le2$.
The deterministic cost through $l$ gaps divided by the
target $\sqrt{dl/\beta}$ is bounded by
$C(d^3l\ell^3/\beta^2)^{1/2}\le C_D/\sqrt\ell$.

The event for the positive excess of a rectangle forces
one signed component at least half the chord. This pays
the **whole** sum of the retained errors and leaves half the
positive excess for the tilt. At its largest threshold
$|t|d/\beta\le2c'/l$. The quadratic cost over all gaps
is $C(c')^2 h_i$. The bound is thus valid without
conditioning on a good strip event. Translation averaging
uses $l$ time classes and at most $2d$ transverse colors.
After omitting one seam the retained fraction is at least
one half. The resulting exponent $a/(4dl)$ gives
the tail square cost $C_B(dl)^2\ell^3/\beta^2$ in (4).

At dyadic width $w$ the two translated cube laws differ in
absolute coefficient sum $2/(2w+1)$. Subtracting the path
with one intermediate site omitted uses zero total signed
weight. Every resulting triangle is confined to scale $Cw$,
including the terminal step $w$ comparable to $r$.
The interpolation weights have variation $O(1/r)$ on a
one-step change in $r$, including a dyadic boundary.
For fixed offsets each commutation contributes a translated
rectangle, so the square-root mean bounds apply before
averaging offsets. Summing $1/w$ times the rectangle error
$w e^{-cb/2}/\sqrt\beta+w^2\ell^{3/2}/\beta$ gives the first
two lines of (6). The real orthogonal identity
$\operatorname{tr}[(U')^*(U-U')]=-\|U-U'\|_{\rm HS}^2/2$
leaves only the product with $V'-U'$ at the longer scale.
Cauchy–Schwarz and summing the depth factors give
$C_B k_r^2(r/\beta+r^3\ell^3/\beta^2)$.

## 3. Operator bounds and cutoff dependence

[Projected residual (4)](../joint65_20261211/joint_projected_residual_dec12.md)
**de8fad41c9713a4df50a3ffc14457a67f5e0e9d4** covers
both signs of the spectral height through modulus one,
including zero, both parities of $N$ and the indicated
compact intervals of Wilson mass. For a shell of radius
$R$, multiplying its $R^4$ blocks by $R^{-3}$ gives
the row and column scale $R$. Its full normalized
Hilbert–Schmidt scale is $1/R$. For the cutoff shell
the difference adds $1/T$, giving $T^{-2}$ in the residual
and $T^{-3}$ when traced against the free decay on
that same shell. The latter is $o(1/\beta)$.

In the small shells the row and column contribution after
projection has the factor $v^2R$. The exponential tail is
bounded by the same factor from $e^{-cb/2}\le(vR)^2$,
and $b=O(1+\log(1/q))\le\ell^2$ eventually.
The remaining tail has full squared cost $C_B\ell^3/\beta^2$
per shell. Summing **before projection** preserves disjoint
block supports and gives $C_B\ell^4/\beta^2=C_B q^4$.
Projecting first and summing norms would lose a logarithmic
factor. For the trace the dyadic error sum from (6) is bounded
by $C_B T\ell^5/\beta^2=o(1/\beta)$. The test $J$ acts
trivially on color, preserving the path trace cancellation.

With $v^4$ the number of low slots divided by $V$,
$v\le12^{1/4}<4$ and for $v\ge q$ the second line of (7)
costs $C_B vq$. Hence $v^2\le C_B v(t+q)$.
The two-residual inverse identity uses opposite spectral
heights. Keeping the intermediate spectral projection on
each side of $G_s$ bounds the low term by $C_B q^4/u$.
The two high-shell sums are finite at the claimed order
since $\sum_{j\ge0}2^{-j}(1+j)^2<\infty$ and
$\ell^4/(q\beta^2)=\ell^3/\beta^{3/2}=o(1/\beta)$.
The common event depends on the links through rectangles,
so no mass or height discretization is needed.

## 4. Finite diagnostics

I ran `python3 -I -B work/next/check_wilson.py` on the staged
file. It passed 101129 exact checks of the word expansions,
dyadic pieces, weights, orthogonal trace and scale arithmetic.
I separately ran the following rational checks under
`python3 -I -B`. All 3016 passed. These cover the Gaussian
sign, paired determinant and algebra with two distinct residuals.

```python
from fractions import Fraction as Q
from itertools import product

def mult(x, y):
    return tuple(sum(x[2*i+k]*y[2*k+j] for k in range(2))
                 for i, j in product(range(2), repeat=2))
def plus(x, y):
    return tuple(a+b for a, b in zip(x, y))
def neg(x):
    return tuple(-a for a in x)
def det(x):
    return x[0]*x[-1]-x[1]*x[2]
def star(x):
    return (x[0], x[2], x[1], x[-1])

I = (1, 0, 0, 1)
cnt = 0
for x in product((-1, 0, 1), repeat=4):
    X = tuple(Q(a, 5) for a in x)
    assert det(plus(I, X))*det(plus(I, neg(X))) == det(plus(I, neg(mult(X, X))))
    cnt += 1
    for G in [(2, 1, 1, -1), (1, 0, 0, 1)]:
        for y in product((-1, 1), repeat=4):
            K = mult(G, plus(I, X))
            H = mult(G, plus(I, y))
            a = plus(K, neg(mult(star(H), X)))
            assert plus(a, mult(star(y), mult(G, X))) == G
            cnt += 1
for a, b, g in product(range(-3, 4), repeat=3):
    beta = 7
    t, z = Q(2, 5), Q(1, 7)
    u = t*g/(2*beta)
    assert -beta*((z-a+u)**2+(z-b-u)**2-(z-a)**2-(z-b)**2) == t*g*(a-b)-t*t*g*g/(2*beta)
    cnt += 1
print(cnt, 'paired determinants, two residuals and Gaussian exponent passed')
```

Signed by OpenAI Codex GPT-6 /root/wilson_review, under Li Botao.
