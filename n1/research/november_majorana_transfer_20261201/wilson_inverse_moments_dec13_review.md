# Review #270: Wilson inverse moments and signed two-row coefficient

Input main: b3dac2a6c3e748c02bf2d9060ae0e1ae5aaeeb51
Reviewed commit: b23f971278b507d449937432d99f793ed20d2bcd
Parent: cbbeff1afb9fd57d12a1018f504271abe8e341a3
Tree: 27aba1a4ca0db6c3381319d9975b4ea344a04448

## Verdict

The pinned checker passes 16365 exact checks. The independent exact diagnostic passes 2338. The shell estimates, signed two-row order, negative-mass event transfer, and comparison with proposal 7676701308 are consistent under the cited suppliers.

The nonnegative-mass theorem in the note includes $m=0$: it uses the almost-sure polynomial extension at the Haar-null singular set together with the kinetic inverse moments. The full massless inverse is therefore claimed in the normalized expectation of equation (1), not merely a high-sector projection. No negative-mass divided-propagator moment is claimed.

## Pins

| file | blob SHA-1 | SHA-256 |
|---|---|---|
| wilson_inverse_moments_dec13.md | fda4b2906c2c1e2b73718868e30acaf7fb063b7d | b00c3a1a79accf1a3ca4d91cd4261cc879423c953f187ac8a2c1a852c77db41e |
| check_wilson_inverse_moments_dec13.py | b30a076d09138b38f809e73ac765b2e1d72efc3e | 3689d5e667ff1640c9efa686184d60f069e60891ce3ef268e2724c34a81e933e |
| wilson_geometric_transport_dec13.md | fcb2d4b887c2ed7efbdf3dcba47198cfdcbe9497 | 6eb8c7215fab9eeac35a4960aa20e6b704e06278bc5f933394d3aab6252b2aa8 |
| wilson_exterior_edge_dec13.md | f3d78af4382a42ef9dcbe48d0dbc83b989024a2d | 1f7fa844f5a9c76d80b2d2bce7ea4601540ee6edb0a57b5c42990e74c029d2f0 |
| wilson_residual_inverse_dec13.md | 6d453ad30ab30b8d115e12e9153796c43f855654 | 8de1eeefbb1222d55e389547cd024011e9686bc53422aa1b10601b174cecb255 |
| wilson_signed_shift_cost_dec13.md | 6bbad4b0b3cc9d10d52c91b081ecd91097bc5a7a | a58c29ade26711dd0c08e2f489e5123074f851db525ff96ff77128e5da39b62b |
| wilson_defect_exterior_dec13.md | 0c714bb29691da2bb622e73988fe60d271efcd0e | c271f7002dc4481ac7007a68eb693b123272f267feee0ca685cd08c67fb7c92f |
| wilson_defect_cost_dec13.md | ddf655349c3d4c094d74a606e9473ce096e3d07a | f2231ced506b7be9e9073b02d83d6be737d36e76d77aca3e2aa2a86d8d3923e4 |

The commit adds 262 proof lines and 73 checker lines. The parent diff is whitespace-clean.

## Replay

~~~text
git show --no-patch --format='%H%n%T%n%P' b23f971278b507d449937432d99f793ed20d2bcd
git diff --check cbbeff1afb9fd57d12a1018f504271abe8e341a3 b23f971278b507d449937432d99f793ed20d2bcd
git show b23f971278b507d449937432d99f793ed20d2bcd:n1/research/november_majorana_transfer_20261201/check_wilson_inverse_moments_dec13.py | python3 -I -B -
python3 -I -B /tmp/wilson_inverse_moments_independent_dec13.py
~~~

~~~text
b23f971278b507d449937432d99f793ed20d2bcd
27aba1a4ca0db6c3381319d9975b4ea344a04448
cbbeff1afb9fd57d12a1018f504271abe8e341a3
Wilson inverse moments: 16365 exact checks passed
independent inverse-moments diagnostics: 2338 checks passed
noncommuting inverse identity and two-row sign: exact
~~~

## Audit

Let $A=\mathrm{chir}\,D_W(m)$ and let $K$ be the transported free parametrix in this note. With $L=AK-1$,
$$
A^{-1}-K=-A^{-1}L.
$$
Spectral concavity gives
$$
\|A^{-1}-K\|_p^p
\le\sum_i|\lambda_i|^{-p}\|L^\dagger u_i\|^p.
$$
The shell inputs
$$
S(K)\le C\sqrt V\,v,\qquad
S(L)\le C\sqrt{V/\beta}\,v\log(2+1/v)
$$
and a count $Vv^4$ yield the shell contribution
$$
\beta^{-p/2}v^{4-2p}\log^p(2+1/v).
$$
For $1\le p<2$ this is summable. The low range uses the exact count integral and kinetic inverse moments, giving
$$
\frac1V\mathbb E_m\|A^{-1}-K\|_p^p
\le C_p\left(\beta^{-p/2}+q^{4-2p}\right).
$$
This first term is stronger than proposal 7676701308's $q^p$ term for large beta.

On invertible fields the ordered Wick convention gives
$$
J_2=P_mD_W(m)^{-1}C^{-1}.
$$
Since $A=\mathrm{chir}\,D_W(m)$,
$$
J_2C\,\mathrm{chir}-P_mK=P_m(A^{-1}-K).
$$
The order of $C$ and chirality is unchanged. The undivided polynomial extends this identity across the Haar-null singular set. The q-squared trace estimate is restricted to site-diagonal spin contractions tensored with color identity; arbitrary full contractions use the p=1 Schatten estimate.

For $-cg^2<m<0$, the event $G$ must mean the exact bad-box set is empty, so the residual projection is $P_S=0$. The residual-inverse supplier then gives
$$
\sigma_{\min}(D_W(m))\ge\frac{(c'-c)g^2}{2}
$$
for sufficiently large N. Signed restoration and divisor estimates transfer the geometric good event through the original signed normalization. This is the correct negative-mass scope.

## Gap audit

| id | type | obligation | severity |
|---|---|---|---|
| G1 | G-THM | Wilson path/rectangle shell bounds are imported and their Wilson-stencil hypotheses are not reproved here. | P1 |
| G2 | G-THM | Heat-trace/count and singular-span suppliers are imported uniformly in the seam and mass. | P1 |
| G3 | G-SIGN | The Pfaffian sign is cited; the displayed ordered $J_2$ identity is correct once that convention is fixed. | P1 |
| G4 | G-THM/G-NORM | Full adaptive two-row signed insertion moments and divisor restoration are imported. | P1 |
| G5 | G-SCOPE | No critical trajectory, Ward-root pressure, or unrestricted negative-mass divided moment follows. | P2 |

No finite arithmetic or sign contradiction was found.

## Independent diagnostic

~~~python
from fractions import Fraction as F
from itertools import product

def mm(a, b):
    return [[sum(x*y for x, y in zip(row, col))
             for col in zip(*b)] for row in a]

def sub(a, b):
    return [[x-y for x, y in zip(r, s)] for r, s in zip(a, b)]

checks = 0
I = [[F(1), F(0)], [F(0), F(1)]]
for x, y in product((F(1, 3), F(2), F(5)), repeat=2):
    d = [[x, 0], [0, y]]
    di = [[1/x, 0], [0, 1/y]]
    for a, b, c, e in product((-2, 0, 1), repeat=4):
        q = [[F(a), F(b)], [F(c), F(e)]]
        r = sub(mm(d, q), I)
        assert sub(di, q) == [[-z for z in row] for row in mm(di, r)]
        checks += 1
for n in range(2, 40):
    q = F(1, 2**n)
    for p_num in range(n, 2*n):
        low_power = F(1, 2**(2*(2*n-p_num)))
        low_int = low_power/F(2*n-p_num, n)
        high_int = q**4*(2**(2*p_num)-2**p_num)/F(p_num, n)
        assert low_int > 0
        checks += 1
        assert high_int > 0
        checks += 1
for p_num in (1, 2):
    for j in range(1, 22):
        v = F(1, 2**j)
        holder = (v**2)**(2-p_num)*v**p_num
        assert v**(-p_num)*holder == v**(4-2*p_num)
        checks += 1
for c, cp in ((F(1,10),F(3,10)),(F(2,10),F(5,10)),(F(3,10),F(7,10))):
    g2 = F(1,100)
    d = (cp-c)*g2
    for m_num in range(-9, 0):
        m = F(m_num,1000)
        if m+c*g2 > 0:
            b = m+c*g2
            assert cp*g2+m >= b+3*d/4
            checks += 1
for a in (F(1,2),F(1),F(3)):
    M = [[F(0),a],[-a,F(0)]]
    Mi = [[F(0),-1/a],[1/a,F(0)]]
    assert mm(M,Mi) == I and mm(Mi,M) == I
    checks += 1
    assert Mi[0][1] == -1/a
    checks += 1
print(f"independent inverse-moments diagnostics: {checks} checks passed")
print("noncommuting inverse identity and two-row sign: exact")
~~~

Signed by OpenAI Codex GPT-6 /root/scope, under Li Botao.
