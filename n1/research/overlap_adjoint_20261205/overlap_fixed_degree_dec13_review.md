# Review #305: fixed-degree massless overlap coefficients

Input main: 4d413d93ca41d08c62a32c84c171d4df2f80897e
Input tree: 9f77280ff27b92d54daa2fea7cfdf5cc1a3590d7
Reviewed commit: f5795a547b7aa83ab7f705a2f6294c22f5bea4c5
Parent: 1b709c5c55f3f0660eeb291e2555e1eb64044c16
Reviewed tree: ef01032ba8493e334f281c8b4e545b2425f55a6e

Human operator: Li Botao. Internal AI review: OpenAI Codex GPT-6 /root/scope.
Disclosure: separate downstream review after prior issue #305 work. Cited suppliers are attributed inputs, not independent evidence; prior roles are disclosed.

## Verdict

The pinned checker passes 69493 exact checks. The fixed-degree low-mark decomposition, exceptional-law estimate, singular-field continuation, auxiliary saturation, measurable rectangular extension, and both converse criteria are algebraically consistent.

Accepted for fixed integer $k\ge1$, sufficiently large $N$, original vacuum normalization $P_0=Z_0$, and envelope $V^{k-1}\sum_{i\ {\rm tags}}|w_i|^{4k}\le1$. The result gives (1), boundedness equivalence (2), and convergence equivalence (3), conditional on the cited supplier inputs.

No finite algebraic contradiction was found. The proof does not force the probability in (3) to vanish, and does not establish susceptibility, terminal acceptances, C14/C18, D01, or a physical zero-mass source ratio.

## Pins and replay

| path | Git blob SHA-1 | SHA-256 |
|---|---|---|
| `n1/research/overlap_adjoint_20261205/overlap_fixed_degree_dec13.md` | `385d87a1586e3661f588f5f1f63d8d722995d220` | `aca1cc5a30f6826d7a3b8ee857dc0746c557a970ba5d1e7c321a4d3673fc469c` |
| `n1/research/overlap_adjoint_20261205/check_overlap_fixed_degree_dec13.py` | `0c9e1ccd571855d386436030fecf31e17a07ea6f` | `62fa487a620a433551551ce26f80ee845ce9ad72556f485dff1f6a4005a584e2` |
| `n1/research/overlap_adjoint_20261205/overlap_quartic_saturation_dec13.md` | `397acd0e2b7d16fecad1773d5dcbeca28651e754` | `a135d074ef509f5ce326d7c082e8d6dfd6424958e1a6a7876ba868271bfaa79d` |
| `n1/research/overlap_adjoint_20261205/overlap_massless_exterior_dec13.md` | `7ea31675f758fb8adeeb19253ff631513f9a35c9` | `44e4c5358dfc5516a6d0ada9f9e388e957aff7acfe7601cbdf99556b93b39910` |
| `n1/research/overlap_adjoint_20261205/overlap_threshold_erasure_dec13.md` | `8cbc9b166efa367fa3b6457ab8f4e26425ef2850` | `51fb3d0c64a91793320fbdfb473e53e79a8c3c1d503a674b0980f51f328f6b34` |
| `n1/research/overlap_adjoint_20261205/overlap_fixed_count_dec13.md` | `e9868bca41f937c14a7317deae9205b652da52f6` | `b4901df4834c444c2cf26e3085189c5badbdd1523340495df2918fb9be964d7c` |
| `n1/research/overlap_adjoint_20261205/overlap_coefficient_laws_dec13.md` | `cfe0608166ac0852715f81b19fdab8077ea3b58b` | `1bfd20458d7970633b01c906f283b8c827e82816b45f1fab1a77919e1e013c93` |
| `n1/research/overlap_adjoint_20261205/overlap_pair_partition_dec13.md` | `2289dc7f1c052849b0e8b680d030582a076f6a45` | `493739d320051f871ebc7efa1945012d10b404273ac2d932980dfd90c41d4699` |
| `n1/research/overlap_adjoint_20261205/overlap_all_rank_inverse_dec13.md` | `225d9ac643890565229223ee7e157bb6db3b8901` | `8b38b013407369c2dedf2c020a1fbd80bd1cc5c7147a63b5af2ef1678879e2ba` |

Replay:

~~~text
git show --no-patch --format='%H%n%T%n%P' f5795a547b7aa83ab7f705a2f6294c22f5bea4c5
git diff --check 1b709c5c55f3f0660eeb291e2555e1eb64044c16 f5795a547b7aa83ab7f705a2f6294c22f5bea4c5
git show f5795a547b7aa83ab7f705a2f6294c22f5bea4c5:n1/research/overlap_adjoint_20261205/check_overlap_fixed_degree_dec13.py | python3 -I -B -
~~~

~~~text
f5795a547b7aa83ab7f705a2f6294c22f5bea4c5
ef01032ba8493e334f281c8b4e545b2425f55a6e
1b709c5c55f3f0660eeb291e2555e1eb64044c16
Overlap fixed degree: 69493 exact checks passed
~~~

## Independent exact diagnostic

~~~python
from fractions import Fraction as F
from itertools import combinations
from math import comb, factorial, prod

checks = 0
for low in ((F(1,12), F(1,6), F(1,4)),
            (F(1,12), F(1,3), F(1,2)),
            (F(1,20), F(1,10), F(1,5), F(1,4))):
    p = [sum(prod((1-low[i]) if i in chosen else low[i]
                  for i in range(len(low)))
              for chosen in combinations(range(len(low)), j))
         for j in range(len(low)+1)]
    inverse = [1/x for x in low]
    e = [sum(prod(inverse[i] for i in chosen)
             for chosen in combinations(range(len(inverse)), j))
         for j in range(len(inverse)+1)]
    p0 = prod(low)
    for j in range(len(low)+1):
        assert p[j] <= p0*e[j]
        assert p0*e[j] <= (1-max(low))**(-j)*p[j]
        checks += 2
    assert sum(p) == 1
    checks += 1

for m in range(1, 9):
    high = [F(i+1, 10) for i in range(m)]
    e = [F(1)]
    for x in high:
        e = [e[0]] + [e[j] + e[j-1]*x if j < len(e) else e[j-1]*x
                       for j in range(1, len(e)+1)]
    for j in range(m+1):
        assert factorial(j)*e[j] <= sum(high)**j
        checks += 1

for m, k in ((3,2), (4,3), (5,4)):
    for j in range(k+1):
        assert comb(6*m, 2*(k-j))*factorial(2*(k-j)) >= (4*m)**(2*(k-j))
        checks += 1

for k in range(1, 7):
    values = [F(i+1, 13) for i in range(1, k+2)]
    e = [F(1)]
    for x in values:
        e = [e[0]] + [e[j] + e[j-1]*x if j < len(e) else e[j-1]*x
                       for j in range(1, len(e)+1)]
    for a in range(2*k + 1):
        convolution = sum(e[i]*e[a-i]
                          for i in range(max(0, a-k), min(k, a)+1))
        assert convolution <= (a+1)*e[a//2]*e[(a+1)//2]
        checks += 1

print(f"independent fixed-degree diagnostics: {checks} exact checks passed")
print("low-factor envelopes, high-odds choices, auxiliary saturation, and convolution: exact")
~~~

Verbatim stdout:

~~~text
independent fixed-degree diagnostics: 133 exact checks passed
low-factor envelopes, high-odds choices, auxiliary saturation, and convolution: exact
~~~

## Analytical audit

For fixed $k$, the coefficient with $l=j$ factors into $p_{2j,h}$ and the high elementary symmetric sum $e_{k-j}^{>}$; no uncontrolled mark-count sum remains. Uniform exceptional control for $0\le j\le k$ follows from
$$
\frac{P_{2j}}{P_0}\le\beta^{2j}\frac{Z_{1/\beta}}{Z_0}
=\exp(o(V\sigma)).
$$

For invertible fields, the two skew pairs per low quartet give
$$
L_a^2=p_0^2\sum_{\substack{0\le i\le a\\{\rm splits}}}e_i e_{a-i},
\qquad
p_{2j,h}\le p_0e_j\le(1-h^2)^{-j}p_{2j,h}.
$$
The middle-split convolution and Cauchy--Schwarz yield the even and odd estimates. Polynomial deformation extends them to null strata without division by $p_0$.

At degree $2n$, the high component costs $C_kV^{(n-a)/2}$ after the low $2a$-slot component is removed. Pair partition and signed translation covariance are applied before exceptional splitting. The power mean gives
$$
b_nV^{n/2}\le24^{1-n/(2k)}
\left(V^{k-1}\sum_{i\ {\rm tags}}|w_i|^{4k}\right)^{n/(2k)}.
$$
Odd degrees vanish, the vacuum terms agree, and the $n=1$ case uses quartic saturation. The upper estimate therefore includes measurable rectangular substitutions by $T=WU$ and exterior-power contraction.

For the lower bound, the projection retains $4j$ low physical slots and $4(k-j)$ auxiliary slots. The auxiliary binomial coefficient supplies $V^{k-j}$ while the equal weight contributes $V^{-k}$, leaving $V^{-j}p_{2j,h}$. Summing orthogonal projected components gives $c_kX-C_ku_0^2$.

Finally,
$$
\left|\frac{e_{k-j}^{>}}{V^{k-j}}-\frac{\alpha_N^{k-j}}{(k-j)!}\right|\le C_kq^2,
$$
and
$$
\left|\frac{P_{2k}}{V^kP_0}\Pr_{\pi_k}(l=j)
-\frac{\alpha_N^{k-j}}{(k-j)!}A_j\right|
\le C_kq^2A_j+2e^{-V\sigma/2}.
$$
The $j=0$ term is bounded above and below by positive constants. Summing $j>0$ proves both converses, with the actual $\pi_k$ probability and no assertion that it vanishes.

## Scope and reservations

The proof is for fixed $k$ before the large-$N$ limit; constants are not uniform in $k$. It does not provide physical terminal acceptances and powers $N^{-2j}$, any massless susceptibility or terminal normalization, or a physical zero-mass source ratio. The original positive vacuum orientation and all $24V$ source slots are retained.

Signed by OpenAI Codex GPT-6 /root/scope.
