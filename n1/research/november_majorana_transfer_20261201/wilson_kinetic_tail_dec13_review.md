# Review #270: Wilson kinetic tails below the coupling scale

Input main: b3dac2a6c3e748c02bf2d9060ae0e1ae5aaeeb51
Reviewed commit: cc6a0c2d6a1b118ab811fdc2ea3e4a7a098db09d
Parent: b6b0c77639455f7a3a5ce1141d7268059066f68d
Tree: 167caca7919ac9407250dc86c67b0166faf75d80

## Verdict

The pinned checker passes 88030 exact checks; the independent exact diagnostic passes 7419. Tiling, cube counts, constants, direct-sum min--max, singular-vector comparison, and tail integration are consistent. The theorem is conditional on the pinned directional-density and residual-box suppliers and does not close Issue #270's actual-history estimate.

The singular-value extension is valid as written:
$$
\operatorname{Re}\langle v,D_W(m)v\rangle\le\|v\|\,\|D_W(m)v\|
\le\sigma_j\|v\|^2,\qquad \operatorname{Re}D_W(m)\ge K.
$$
Min--max gives $\lambda_j(K)\le\sigma_j$.

## Pins and replay

| file | blob SHA-1 | SHA-256 |
|---|---|---|
| wilson_kinetic_tail_dec13.md | 7805887369a9c3aa8cce1a53365c825073241d02 | c0689e514e7c6119cbc90be230653c8e6609f7274db34d0971f46e6175e4f6bb |
| check_wilson_kinetic_tail_dec13.py | ae953f7eead8ff2400c295a0b019fa511e605cef | 7410aa8458265369432940912a23bd0cfee5c184ca7f480a5007638f496fcbbb |
| wilson_directional_density_dec13.md | b574f516b343ed9c6510fe7e71ab0f5848de77fd | 739ea3d174d28c1574494055a962e94dbc5fb7b52618b4d1a914f3fc5eb4aee3 |
| wilson_residual_boxes_dec13.md | ad298f044deb59396fd87f373906ca20657f378a | ccc117b787f07102a982d071be103fa5710ca28195a25601900eb5f10b99a723 |
| wilson_exterior_edge_dec13.md | f3d78af4382a42ef9dcbe48d0dbc83b989024a2d | 1f7fa844f5a9c76d80b2d2bce7ea4601540ee6edb0a57b5c42990e74c029d2f0 |
| wilson_defect_exterior_dec13.md | 0c714bb29691da2bb622e73988fe60d271efcd0e | c271f7002dc4481ac7007a68eb693b123272f267feee0ca685cd08c67fb7c92f |

~~~text
git show --no-patch --format='%H%n%T%n%P' cc6a0c2d6a1b118ab811fdc2ea3e4a7a098db09d
git diff --check b6b0c77639455f7a3a5ce1141d7268059066f68d cc6a0c2d6a1b118ab811fdc2ea3e4a7a098db09d
git show cc6a0c2d6a1b118ab811fdc2ea3e4a7a098db09d:n1/research/november_majorana_transfer_20261201/check_wilson_kinetic_tail_dec13.py | python3 -I -B -
python3 -I -B /tmp/wilson_kinetic_tail_independent_dec13.py
~~~

~~~text
cc6a0c2d6a1b118ab811fdc2ea3e4a7a098db09d
167caca7919ac9407250dc86c67b0166faf75d80
b6b0c77639455f7a3a5ce1141d7268059066f68d
Wilson kinetic tails: 88030 exact checks passed
independent exact diagnostics: 7419 checks passed
tail identity and direct-sum checks: exact
~~~

## Exact checks

With
$$
\epsilon_0=2^{-24}D_\beta^{-1},\quad
R=\min\left(N,\left\lfloor(32\sqrt{\epsilon})^{-1}\right\rfloor\right),\quad V=N^4,
$$
one has $\lfloor L/2\rfloor\ge L/3$ for $R\le L\le2R$, so
$$
M=\prod_{\mu=1}^{4}\left\lfloor L_\mu/2\right\rfloor\ge n_B/81.
$$
The imported scalar variance gives
$$
\|h-1\|_2^2\le8R^2\sum_{\rm internal}|h(x)-h(y)|^2
\le16R^2\epsilon n_B\le n_B/64.
$$
At least half the cubes are bad, each costing $(2^{22}D_\beta\epsilon)^{16}$; successive conditioning gives
$$
2^M(2^{22}D_\beta\epsilon)^{8M}
\le(2^{23}D_\beta\epsilon)^{n_B/16}.
$$
Therefore
$$
\frac{\mathbb E\,\#\{\lambda(K)\le\epsilon\}}{12V}
\le(2^{23}D_\beta\epsilon)^{R^4/16},
\qquad
\Pr(\lambda_{\min}(K)\le\epsilon)
\le\frac{V}{R^4}(2^{23}D_\beta\epsilon)^{R^4/16}.
$$
For $R_0=R(\epsilon_0)$ and $s=R_0^4/16$,
$$
\int_0^{\epsilon_0}k\epsilon^{-k-1}
\left(\frac{\epsilon}{2\epsilon_0}\right)^s d\epsilon
=\epsilon_0^{-k}2^{-s}\frac{k}{s-k}.
$$
This yields the stated inverse moment. With
$$
D_\beta=e\pi49^4\max(256,36\beta)
$$
and beta divided by log N in a compact positive interval, $s$ is bounded below by a fixed positive multiple of $\beta^2$ eventually; hence $1\le k\le s/2$ gives $(C\beta)^k$.

## Gap audit

| id | type | obligation | severity |
|---|---|---|---|
| G1 | G-THM | Directional-density and residual-box suppliers are imported. | P1 |
| G2 | G-NORM | The residual supplier fixes the internal-energy normalization in the factor 16. | P1 |
| G3 | G-THM | Ordered exterior coefficients and negative-mass absolute laws are imported. | P1 |
| G4 | G-SCOPE | Finite checks do not establish uniform cutoff/volume limits or physical Ward-root pressure. | P2 |

No P0/P1 algebraic error was found.

## Independent diagnostic

~~~python
from fractions import Fraction
from itertools import product

def tilings(n, r):
    if n == 0:
        return [()]
    out = []
    for w in range(r, 2*r + 1):
        if w <= n:
            out += [(w,) + t for t in tilings(n-w, r)]
    return out

checks = 0
for r in range(2, 6):
    for n in range(r, 5*r + 1):
        for t in tilings(n, r):
            assert sum(t) == n and all(r <= w <= 2*r for w in t)
            checks += 1
for L in product(range(2, 11), repeat=4):
    sites = 1
    cubes = 1
    for x in L:
        sites *= x
        cubes *= x // 2
    assert cubes >= Fraction(sites, 81)
    checks += 1
assert 16*Fraction(1, 32)**2 == Fraction(1, 64)
assert 1024*2**6*64 == 2**22
assert 2**3*(2*3-4) == 16
checks += 3
for s in range(2, 18):
    for k in range(1, s):
        e0 = Fraction(3, 8)
        integrated = Fraction(k, s-k)*e0**(s-k)/(2*e0)**s
        stated = e0**(-k)*Fraction(1, 2**s)*Fraction(k, s-k)
        assert integrated == stated
        checks += 1
blocks = [[Fraction(2), Fraction(5)], [Fraction(7), Fraction(11)], [Fraction(13)]]
all_values = [x for b in blocks for x in b]
assert min(all_values) == 2
assert sum(x <= 8 for x in all_values) == sum(sum(x <= 8 for x in b) for b in blocks)
checks += 2
print(f"independent exact diagnostics: {checks} checks passed")
print("tail identity and direct-sum checks: exact")
~~~

Signed by OpenAI Codex GPT-6 /root/scope, under Li Botao.
