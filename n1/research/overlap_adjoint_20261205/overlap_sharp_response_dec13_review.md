# Review #305: sharper mass response on original overlap probabilities

Input main: 4bad2d64ec7c281518b6a2f71ac36542a392dacb
Reviewed commit: 9072d600858eab7bf25455c6620f4b2095d3eb3e
Parent: 43cd1c74637ad6304a6805deca8f4ee22ca368a3
Tree: b1c452d3cecd8e11bb491cab01e3ee5606d52f4f

Human operator: Li Botao. Internal AI review: OpenAI Codex GPT-6 /root/scope.

## Verdict

The pinned checker passes 13223 exact checks. The order-uniform derivative estimate, the split at $\lambda=m/\sqrt r$, the separate $r=1$ logarithmic trace estimate, and the positive-mass pressure integration are consistent.

No P0 algebraic counterexample was found. The theorem is a positive-probe comparison. It does not establish the $m=0$ inverse, a fixed physical $m$ limit, a susceptibility bound, or singular source moments. The estimates remain conditional on the smooth-comparison, repeated-grid, all-rank, coefficient-law, and common-event inputs.

## Pins and replay

| artifact | Git blob SHA-1 | SHA-256 |
|---|---|---|
| overlap_sharp_response_dec13.md | 5f8fbb642d15e22981fd77cfee0aa7e124c78140 | 31afd0f6e7e02d688f18c748565907c2f3744348df8d8eb23d8df6dc98b0b21d |
| check_overlap_sharp_response_dec13.py | ac2cb6925a0c67bcbe199a817050bed3b59d82d3 | 77d50156ca20a75cf82e5e01aee89d7496df00c36c8369576c4e137c8c9cdcee |
| overlap_smooth_comparison_dec13.md | 9b8bbe1a05da673b9970fdedb3d1eff6c04439f8 | a144e9be16eec408c8587d9559de8202f85f98d59f65608dfb803acf55a40439 |
| overlap_repeated_grid_dec13.md | 72420379ee90bc858577f7dc324f4e67d392bc9e | 1632c2a824307e47c5973bce654eb3ac4799f1a6a98ccbae9c0c9ad6068f7fd9 |
| overlap_all_rank_inverse_dec13.md | 225d9ac643890565229223ee7e157bb6db3b8901 | 8b38b013407369c2dedf2c020a1fbd80bd1cc5c7147a63b5af2ef1678879e2ba |
| overlap_two_sided_counts_dec13.md | 0eeb6135d6be34c96628ee3cb760d2d26f2ae571 | 2a8942993017310bd7c0f84ce5add78090ebb9d6e62725d11d5f7b6a6899f177 |
| overlap_coefficient_laws_dec13.md | cfe0608166ac0852715f81b19fdab8077ea3b58b | 1bfd20458d7970633b01c906f283b8c827e82816b45f1fab1a77919e1e013c93 |

Replay from the repository root:

~~~text
git show --no-patch --format='%H%n%T%n%P' 9072d600858eab7bf25455c6620f4b2095d3eb3e
git diff --check 43cd1c74637ad6304a6805deca8f4ee22ca368a3 9072d600858eab7bf25455c6620f4b2095d3eb3e
git show 9072d600858eab7bf25455c6620f4b2095d3eb3e:n1/research/overlap_adjoint_20261205/check_overlap_sharp_response_dec13.py | python3 -I -B -
~~~

~~~text
9072d600858eab7bf25455c6620f4b2095d3eb3e
b1c452d3cecd8e11bb491cab01e3ee5606d52f4f
43cd1c74637ad6304a6805deca8f4ee22ca368a3
Overlap sharp response: 13223 exact checks passed
~~~

## Independent exact diagnostic

~~~python
from fractions import Fraction as F
from itertools import product

checks = 0

# The rescaled repeated scalar and its first two derivatives.
for r, j, m in product((2, 3, 5, 8, 17, 41), range(13),
                        (F(1), F(1, 3), F(2, 5))):
    v = F(j, 16)
    lam2 = m*m/r
    d = v + m*m*(1-v)
    p = m*m*(1-v)/d
    g = p**r/lam2**2
    dp = -m*m/d**2
    d2p = 2*m*m*(1-m*m)/d**3
    g1 = r*p**(r-1)*dp/lam2**2
    g2 = (r*(r-1)*p**(r-2)*dp*dp + r*p**(r-1)*d2p)/lam2**2
    # Direct finite differences in the quadratic polynomial jet.
    def mul(x, y):
        a, b, c = x
        d0, e, f = y
        return (a*d0, b*d0+a*e, c*d0+2*b*e+a*f)
    z = (p, dp, d2p)
    out = (1, 0, 0)
    for _ in range(r):
        out = mul(out, z)
    assert out[0]/lam2**2 == g
    assert out[1]/lam2**2 == g1
    assert out[2]/lam2**2 == g2
    checks += 3

# Exact quartet polynomial and logarithmic pressure derivative.
def quartet(v):
    q = [F(1)]
    for a in v:
        nxt = [F(0)]*(len(q)+1)
        for i, c in enumerate(q):
            nxt[i] += a*c
            nxt[i+1] += (1-a)*c
        q = nxt
    return q

def value(q, x):
    return sum(c*x**i for i, c in enumerate(q))

def deriv(q, x):
    return sum(i*c*x**(i-1) for i, c in enumerate(q) if i)

for x in (F(1, 2), F(1, 7), F(1, 31), F(1, 1024)):
    fields = [(F(2), (F(0), F(1, 3), F(3, 5))),
              (F(5), (F(1, 4), F(2, 5), F(1))),
              (F(7), (F(1, 9), F(4, 9), F(2, 3)))]
    poly = [sum(w*quartet(v)[k] for w, v in fields) for k in range(4)]
    z = value(poly, x)
    expected = F(0)
    for w, v in fields:
        prodv = 1
        odds = 0
        for a in v:
            prodv *= a + x*(1-a)
            odds += (1-a)/(a+x*(1-a))
        expected += w*prodv*odds/z
        assert value(quartet(v), x) == prodv
        checks += 1
    assert deriv(poly, x)/z == expected
    checks += 1

# The dyadic estimates used for the r=1 low interval.
for n in range(1, 52):
    h = F(1, 2**n)
    levels = [h*2**k for k in range(n+1)]
    assert sum(t**-2 for t in levels) <= 2/h**2
    assert sum(t**-1 for t in levels) <= 2/h
    assert sum(t for t in levels) <= 2
    assert sum(t*t*t**-2 for t in levels) == n+1
    checks += 4

# Positive pressure pole and its exact mass dependence.
for a, b in ((F(1, 64), F(1, 4)), (F(1, 1000), F(1, 8)),
             (F(1, 9), F(1, 3))):
    assert a > 0 and a <= b <= 1
    # Integral of x^{-1} from a^2 to b^2 is 2 log(b/a); the
    # rational identity below is the corresponding derivative check.
    assert (b*b-a*a)/(b*b*a*a) == (1/a/a - 1/b/b)
    checks += 1

print(f"independent sharp-response diagnostics: {checks} exact checks passed")
print("repeated jets, coefficient mixtures, dyadic costs, and positive-mass pressure: exact")
~~~

The embedded diagnostic was executed under Python 3.13. Its verbatim stdout was:

~~~text
independent sharp-response diagnostics: 925 exact checks passed
repeated jets, coefficient mixtures, dyadic costs, and positive-mass pressure: exact
~~~

## Analytical audit

For $r\ge2$, set $d=v+m^2(1-v)$, $p=m^2(1-v)/d$, and $\lambda=m/\sqrt r$. The rescaled scalar is
$$
g(v)=\lambda^{-4}p^r.
$$
The exact derivatives are
$$
p'=-\frac{m^2}{d^2},\qquad
p''=\frac{2m^2(1-m^2)}{d^3},
$$
and
$$
g''(v)=\lambda^{-4}\left[r(r-1)p^{r-2}(p')^2+r p^{r-1}p''\right].
$$
The same product rule gives, for $k=0,1,2$,
$$
|g^{(k)}(v)|
\le C\lambda^{-4-2k}\left(1+\frac{v}{m^2}\right)^{-r-k}.
$$
Since the coefficient of $y^{k+2}$ in $(1+y/r)^{r+k}$ is
$$
\frac{(r+k)(r+k-1)\cdots(r-1)}{r^{k+2}(k+2)!}
\ge\frac{1}{2(k+2)!},
$$
the bound is converted uniformly in $r$ to
$$
|g^{(k)}(v)|\le C(\lambda^2+v)^{-2-k}.
$$
For $\lambda\ge u_0$, the smooth-comparison dyadic sums are
$$
u_0\sum_{t\ge\lambda}t^3t^{-4}\le C\frac{u_0}{\lambda},qquad
u_0^2\sum_{t\ge\lambda}t^2t^{-4}\le C\left(\frac{u_0}{\lambda}\right)^2.
$$
For $\lambda<u_0$, the repeated-grid estimate is bounded by $C(u_0/\lambda)^4$, because $(u_0/\lambda)^{1/3}\le(u_0/\lambda)^4$. This gives the stated $r\ge2$ bounds, including the zero-quartet contribution before rescaling.

For $r=1$, the relevant scalar functions satisfy
$$
|g^{(k)}(v)|\le C(m^2+v)^{-1-k},qquad k=0,1,2.
$$
The smooth comparison at $m\ge u_0$ gives a bounded kernel cost and the trace cost
$$
C u_0^2\sum_{m\le t\le1}t^{-0}
\le C u_0^2\log\frac{2}{m}.
$$
For $m<u_0$, the change from $m$ to $u_0$ is bounded by $m^{-2}$ for $v=0$, and by $u_0^2/v^2$ for $v>0$. The all-rank count gives
$$
C\frac{u_0^4}{m^2}+C u_0^2\log\frac{2}{u_0},
$$
which is bounded by the stated $e(m)$. This explains the separate $u_0^4/m^2$ term and the fact that the $r=1$ trace is not covered by the $r\ge2$ power estimate.

Finally, for $x=m^2>0$, each quartet factor is $v_i+x(1-v_i)$, so
$$
\frac{d}{dx}\log\prod_{i=1}^{3V}[v_i+x(1-v_i)]
=\sum_{i=1}^{3V}\frac{1-v_i}{v_i+x(1-v_i)}=V R_1(x).
$$
The zero-quartet term is exactly $1/x$. Integrating the expectation identity between $a^2$ and $b^2$, with $0<a\le b\le1$, gives
$$
\frac1V\left|\log\frac{Z_b p_{a,\mathrm f}}{Z_a p_{b,\mathrm f}}\right|
\le C\left[u_0^2(b^2-a^2)\log\frac{2}{\max(b,u_0)}+u_0^4\log\frac ba\right].
$$
The first integral uses $x=b^2y$ and the finite bound
$$
\int_0^1\frac12\log\frac1y\,dy=\frac12;
$$
the second is $u_0^4\int_{a^2}^{b^2}dx/x=2u_0^4\log(b/a)$, absorbed into the constant.

## Supplier applicability and scope

The derivative proof is uniform in the integer order; the factor $r\le r^2$ and the binomial lower bound control the $p''$ and endpoint terms. The smooth comparison is used only for $\lambda\ge u_0$, while the repeated-grid estimate handles $\lambda<u_0$, so no unsupported interpolation between those regimes is needed. The pressure step differentiates the mass parameter $x=m^2$ and is valid only for $x>0$.

The smooth-comparison, repeated-grid, all-rank inverse, two-sided-count, coefficient-law, free-grid, and common-event assertions are imported inputs. The result does not pass to $a=0$, does not prove a massless low-subspace inverse, and does not control susceptibility or singular source moments. No finite algebraic or normalization contradiction was found.

Signed by OpenAI Codex GPT-6 /root/scope.
