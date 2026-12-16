# Independent review of the exact order of contact subtraction

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), `overlap-adjoint-20261205`, adjoint overlap C14 and C18 at D01, D02 and E11. Human operator Li Botao. Manuscript and submitted checker by OpenAI Codex GPT-6 `/root`. Distinct internal AI review by OpenAI Codex GPT-6 `/root/overlap_review`, 15 December 2026, Los Angeles.

**Accepted the three-way equivalence, (1)–(2), convergence addendum and general positive-measure sharpness at `8559b8b6f4a404d19de8111c8db56e0be763ace9`.** No blocking defect found. The convergence addendum assumes the separated limit **in addition to** one of the equivalent uniform bounds at the stated order. The actual interacting moment at physical normalization remains open.

I authored neither reviewed file and supplied no part of this proof. I previously reviewed the ordered positions, prescribed points and single-site occupation arguments and contributed upstream geometric transport and observations in the local spectral law and two-sided counts. This review covers the two files added at the head. This is an internal technical review without a grade or formal verification claim.

## Immutable sources

The table follows the sole-parent chain after input main. The two intervening commits are recorded for provenance. Every cited project input agrees with input main. Paths are relative to `n1/research/overlap_adjoint_20261205`. SHA-256 covers raw Git payloads. I verified the manuscript pin and the [Overlap](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L52-L63), [Cliff](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Cliff.lean#L34-L74) and [Gap](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Operator/Gap.lean#L21-L48) donor hashes against the full-operator manifest. The analytic argument uses only positivity and finiteness of the measures at each cutoff. No Lean build was run.

| Revision | Commit | Tree | SHA-256 of commit | SHA-256 of tree |
|---|---|---|---|---|
| Input main | `8609bef29759ff6a5b72832e53b27aed12bca160` | `dfd352b9afd8a14e29809b9d0b11f3e2f07fca93` | `eea52219328d66c4ceaef9567ccb55c0683ba51a0ee19b8c768a8e0ac261d760` | `0a080e2c0fa8f841f9045565a6a09fe39022439071602d0b2f039e41b331f768` |
| Site occupation | `4c34c70862bfc82025c6ef68ffc940619ce7daf4` | `1068fd8806f505faaac3ed2177c9cadceb1c3493` | `80adb9645e64f7ea4276ef0867303d2d9a7420d5659c96d9bd8cfb7dfd2cc659` | `569e2b4e1d317ab3a53134bd44d1d1a510742d26be9454c127393b70f61acb1c` |
| Distinct sites and sole parent | `93da907258df042776b5be09364ccbf1cde8d337` | `1beffb1eedd30bfcd415f7fb24eda9e19ee246e4` | `ca743b7d4e4fdecf0065c3e1895bcaade6c5f64bb31d668614a0e0d543d29745` | `a02826b79ad10450d22965137f552710c0e91105daaa5364bc3f044d376c854b` |
| Reviewed | `8559b8b6f4a404d19de8111c8db56e0be763ace9` | `93fa45d42dac924f6ffb0b25d785a3568a9a9899` | `c99a555e4b18149db754f575ff336a8a3dcc4a91bc7f0a337f904d7c5b99038f` | `739119e658e70d63becab97c6f1c26c4885c4a30400b634dc2216d7357b92355` |

| Source | Git blob | SHA-256 |
|---|---|---|
| `overlap_contact_order_dec15.md` | `3bd3d50b539c55505c5c7c193ddf363a65a65d8a` | `d3445ccf08d9d37940a1f2e7e4ecb0f206fce846e64f86e6632a89fb7cec0ff5` |
| `check_overlap_contact_order_dec15.py` | `1dda78a95e1ec77a07ab0a16351f8a15d891193d` | `2dfcb848987fc261da0773cb2ba6d21fed3540395bab43a49ad2a7fa4a45fbe7` |
| `overlap_chiral_collision_dec15.md` | `2707f9c1a667840613584bb2a4e78e625a6f18bc` | `2f627667ded73231db7df50fba14f92afbdb25ae4c233fac7d85d78e8669ccb8` |
| `overlap_chiral_positions_dec15.md` | `c480bc750f47d20342d9b38fca2e3aedcc6e1d87` | `b81a3889869621d8b3c00b869f7628a9c471ce29c6b06207249f17ff664e644b` |
| `measure_and_chiral.md` | `1fd51842e3580d4434ec28a75565c891257b1d13` | `9055d2f9277aab8a17c63934c7b89ebc5bead1fa73cfb06267add305f9326ca0` |
| `gauge_weight.md` | `b48862a87ad76d1e70707bb647f582671a73238f` | `a9a6ae89ee618ed675866a1e5916a867cd9c7c1aa22da1280ae411bb007a191b` |
| `../november_majorana_transfer_20261201/adjoint_full_operator_audit.md` | `e0df2c4aea51bad1a8258f4d1d01f2cfa63d50e8` | `f3f3083e3c1dae7fdd2c97caa3fbded1a2df86d9d7e702b6ff6883f947bafa03` |
| `../november_majorana_transfer_20261201/adjoint_full_operator_sources.json` | `b51853f63237ff5ad1f473e70d707ef04554cc34` | `518cadf7bc967fab0662dc79e7fab6f2ba6f2deef2b59ba6268f3ffb75e3dd96` |
| `overlap_chiral_points_dec15.md` | `5c2c9c5bc4d9799a94ebcc4a0486613244929993` | `c7266286fe3fa66f729c326333b5c0380bac468239ef49f9b65a525653cac99d` |
| `chiral_bilinear_separation_law.md` | `8293366e08570ef85a84c8eb35f9a8f85281594c` | `5a289b097a903b395737fb589fbdb269b5972b16143f0a41578d582174fb2a19` |
| `reflected_chiral_powers.md` | `d2bf399dc4abe6e977c17d17dd8ed9c8ea378ed1` | `ef3323fd053089f598916103bf2ce28c0887ca4920bb9b9775830f6e28eac135` |
| `nonabelian_center_index.md` | `2d17682fdcb527df320e3797973cdd1b4a13802c` | `f9006f4364c8042322b34c7e2c1625b6094b1d622faf66d7c3068d61c013cdde` |
| `YM/CF/Lattice/Overlap.lean` | `87963f7dd352d0ef4ef29b075298251b2d95ad86` | `80559b4027fc19f5b84d9a7ec61434aa5a715866504678de9f69508a8e3f06e2` |
| `YM/CF/Lattice/Cliff.lean` | `aaea3fc5d8732937cb78b2bf3ab4575ca3fae30d` | `ad109e1a00a03e7b0a600bb9caa7661e9a07092d114c2c17b8cf7eb7f6edc46e` |
| `YM/CF/Operator/Gap.lean` | `db71bd3e8cf38dc64154e75552717e434acbc64d` | `397fe604231ed98f14f6488d466c8da8873d7b785066deab1ac07119af6d48e2` |

## 1. Input measure and endpoint necessity

In the physical application $Z_N$ is the ordered chiral coefficient measure of collision (1). It retains the thermal half overlap, the original smooth gauge collar, the positive Majorana exponent, the centered factors on the three color lines per site and the massless vacuum divisor $Z_0$. For degree $d=2k\ge2$ its total mass is

$$
 Z_N(1)=\frac{d!}{Z_0}
   \int_{\substack{4k\ {\rm complex\ zero\ modes}\\
                    \mathrm{all\ of\ chosen\ chirality}}}
               p_{\rm red}\,d\mu_\beta ,
$$

where $p_{\rm red}$ is the product of square roots of the positive singular values and $d\mu_\beta$ the original gauge weight. The positions law gives positive ordered weights, including coincidences. No division by sector mass is required. The proof applies to every fixed $d\ge2$ and finite positive measures $\mu_N$ on the product of $d$ unit four-tori.

For tuple $X$ let $q_{ij}$ be the squared chord of labels $i,j$, $\delta=\min_{i<j}q_{ij}$ and $\Delta=\{\delta=0\}$. Thus $0\le\delta\le16$. A smooth separated test has support disjoint from $\Delta$. For an integer $m\ge0$, $\|F\|_{C^m}$ includes all coordinate derivative suprema through $m$. A contact distribution supported on $\Delta$ vanishes on these tests, giving assertion 1 from 3.

For the converse estimate let $\chi$ be the smooth nondecreasing step in §2 and $\chi_\rho$ the product of $\chi(q_{ij}/\rho^2)$ over label pairs. In the transition region,

$$
 \left|\frac{\partial q_{ij}}{\partial (X_i)_\ell}\right|
 =4\pi|\sin(2\pi(X_i-X_j)_\ell)|
 \le4\pi\sqrt{q_{ij}}\le4\pi\sqrt2\,\rho .
$$

A first derivative of the scaled argument costs at most $C/\rho$. A derivative of order $l\ge2$ costs at most $C_l/\rho^2\le C_l/\rho^l$. Chain and product rules give the same $C_{l,d}\rho^{-l}$ bound for every mixed derivative of order $l$ of the step product. Only a fixed number of pairs enters, even at simultaneous collisions.

With $\rho_j=2^{-j}/4$, the nonnegative difference $\chi_{\rho_{j+1}}-\chi_{\rho_j}$ and all its derivatives are supported in $\rho_j^2/4\le\delta\le 2\rho_j^2$. Thus $\sqrt{\delta/2}\le\rho_j\le2\sqrt\delta$ on a contributing shell. Since $\sqrt8<4$, at most two dyadic shells contribute at any point. Each weighted shell costs at most $C_{l,d}\rho_j^{m-l}$ through order $l\le m$, including the endpoint $l=m$. The finite tests

$$
 F_J=\chi_{\rho_0}+
 \sum_{\substack{0\le j\le J\\\mathrm{dyadic\ shells}}}
    \rho_j^m(\chi_{\rho_{j+1}}-\chi_{\rho_j})
$$

are separated, nondecreasing in $J$ and uniformly bounded in $C^m$. Off $\Delta$ the unweighted sum telescopes to one in the limit. The leading coefficient one dominates $(\delta/16)^{m/2}$, and each contributing shell weight dominates $(\delta/2)^{m/2}$. By positivity and monotone convergence, for each $N$,

$$
 \int_{\Delta^c}\delta^{m/2}\,d\mu_N
 \le16^{m/2}\lim_{J\to\infty}\mu_N(F_J)\le C_{m,d}.
$$

At $m=0$ one has $F_J=\chi_{\rho_{J+1}}$ and the integral is exactly $\mu_N(\Delta^c)$. Mass on the diagonals never contributes to this test. This proves necessity without an extra derivative or a logarithmic loss.

## 2. Contacts at multiple diagonals

For the shortest coordinate displacements $h_\ell=(X_j-X_i)_\ell$ chosen in $[-1/2,1/2]$,

$$
 q_{ij}=\sum_{\ell\ {\rm axes}}4\sin^2(\pi h_\ell)
 \ge16\sum_{\ell\ {\rm axes}}|h_\ell|^2 .
$$

A half-period coordinate would give $q_{ij}\ge4$. The cutoff supported in $q_{ij}\le1/2$ therefore makes the Taylor polynomial $T_{ij}^l F$ in the moving label $X_j$ smooth throughout the torus. Its coefficients use derivatives at $X_j=X_i$ with the other arguments fixed. Set $T_{ij}^{-1}F=0$. On $q_{ij}\le1/4$, the integral Taylor remainder through degree $m-1$ costs $C\|F\|_{C^m}q_{ij}^{m/2}$. Including the degree-$m$ term retains that bound. The remainder through degree $m$ also costs $C\|F\|_{C^{m+1}} q_{ij}^{(m+1)/2}$. For $m=0$ the first bound follows directly by the sup norm. Outside the inner chart the lower bound $q_{ij}\ge1/4$ absorbs the bounded jet coefficients.

Off $\Delta$ the manuscript weights $\omega_{ij}$ are normalized inverse powers with exponent $m+1$. For $0\le a\le m+1$,

$$
 \sum_{i<j\ {\rm label\ pairs}}\omega_{ij}=1,\qquad
 \omega_{ij}q_{ij}^{a}
 \le\delta^a(\delta/q_{ij})^{m+1-a}\le\delta^a .
$$

Writing $R_lF$ as the weighted sum of $F-T_{ij}^lF$ proves both estimates (2), with $a=m/2$ or $(m+1)/2$. This also covers tied minima and arbitrarily different approach rates to different diagonals. No division by an angle between diagonals or uniform derivative bound on $\omega_{ij}$ enters.

Set $R_lF=0$ on $\Delta$. The quantities integrated here are bounded Borel functions for each fixed test. For $m\ge1$,

$$
 U_N(F)=\mu_N(F-R_{m-1}F),\qquad
 |U_N(F)|\le C_{d,m}\mu_N(1)\|F\|_{C^{m-1}} .
$$

The integrand uses only derivatives through $m-1$ on $\Delta$, including $F$ itself there. Thus $U_N$ is a distribution supported on $\Delta$. Its norm may grow with $N$. At $m=0$ it is precisely the measure restricted to $\Delta$. In both cases

$$
 |(\mu_N-U_N)(F)|
 \le C_{d,m}\|F\|_{C^m}\int_{\Delta^c}\delta^{m/2}\,d\mu_N .
$$

This proves assertion 3 from 2.

## 3. Distributional convergence at the same uniform order

Assume the uniform moment (1) and convergence on separated tests to $c\,dX$, where $c\ge0$ and $dX$ is product unit Haar volume. Both hypotheses enter. For example, a mass $N^{m+1}$ on a two-label tuple separated by one grid step tends to zero on every fixed separated test, yet its moment is at least $4^mN$.

With the degree-$m$ remainder choose

$$
 \begin{aligned}
 U_N(F)&=\mu_N(F-R_mF)-c\int(F-R_mF)\,dX,\\
 (\mu_N-U_N)(F)-c\int F\,dX
    &=\int R_mF\,(d\mu_N-c\,dX).
 \end{aligned}
$$

The first line defines a contact of order at most $m$ by the same jet bound. The first estimate of (2) bounds the second line uniformly by $C\|F\|_{C^m}$ since $\delta^{m/2}\le16^{m/2}$ for the Haar term. For each fixed $\rho>0$, $\chi_\rho R_mF$ is smooth and separated. It vanishes on a neighborhood of the singular set of the weights. On the discarded part $\delta\le2\rho^2$, and the contribution on $\Delta$ is zero. Thus

$$
 \left|\int(1-\chi_\rho)R_mF\,(d\mu_N-c\,dX)\right|
 \le C\rho\|F\|_{C^{m+1}}
       \int_{\Delta^c}\delta^{m/2}(d\mu_N+c\,dX).
$$

Take the limit superior in $N$ first and let $\rho$ decrease to zero at fixed $F$. The extra derivative is used only to prove this limit. The uniform estimate stays of order $m$. The argument proves convergence tested on smooth functions. It makes no assertion of convergence in the dual norm of $C^m$. The construction is covariant under common translations, and for symmetric measures finite permutation averaging preserves all bounds.

The additional Taylor degree has a concrete use. For $d=2$, $m\ge1$, put mass $N^m$ at separation $1/N$ along the first axis. Its order-$m$ moment is at most $(2\pi)^m$ and its separated limit is zero. The smooth test $F(X)=\sin^m(2\pi(X_2-X_1)_1)$ has all derivatives through $m-1$ zero on $\Delta$, but its integral tends to $(2\pi)^m$. Every contact of order at most $m-1$ annihilates this test, since cutting it off near the diagonal changes its $C^{m-1}$ norm by at most $C\rho$. Thus the lower contact order for boundedness alone does not in general suffice for convergence.

## 4. Fixed momenta and sharpness

For $M=\binom d2$ and $W_d=\prod_{i<j}q_{ij}$, fix an integer $r\ge1$. The collision criterion at frequency zero bounds the total mass of the positive measures $W_d^r\,d\mu_N$. Since $\delta^{rM}\le W_d^r$, the desired moment is bounded at $m=2rM$. The differences $L_{ij}$ there multiply the integrand by $q_{ij}$ exactly. Convergence at all fixed frequency tuples gives convergence on trigonometric polynomials to $cW_d^r\,dX$. The mass bound and uniform approximation give weak convergence. For a separated test divide by $W_d^r$ and extend by zero near $\Delta$. This supplies the other hypothesis of §3. It reduces the previous sufficient uniform order $2rM+1$ to $2rM$. The earlier forward implication with $2r>m$ is a separate statement with its own strict inequality.

For side $N=32\cdot3^j>2d$, the consecutive $d$-tuple in one axis has, for all pairs,

$$
 \frac4N\le 2\sin\!\left(\frac{\pi(j'-i)}{N}\right)
 \le\frac{2\pi(d-1)}{N},\qquad 1\le i<j'\le d .
$$

Translations and label permutations preserve $\delta$ and $W_d$. Add the equally averaged tuple with total mass $N^{2rM-1/2}$ to product grid probability. For each frequency tuple $p$, its character $e_p$ has modulus one. The added contribution and the next lower moment obey

$$
 \begin{aligned}
 \left|\int W_d^r e_p\,d(\text{added mass})\right|
   &\le [2\pi(d-1)]^{2rM}N^{-1/2},\\
 \int_{\Delta^c}\delta^{(2rM-1)/2}\,d(\text{added mass})
   &\ge 4^{2rM-1}\sqrt N .
 \end{aligned}
$$

The product grid part has the required limits by Riemann summation. Hence every fixed weighted Fourier limit holds with $c=1$, while necessity in §1 excludes any uniform estimate of order $2rM-1$ or smaller after arbitrary contact subtraction. This proves sharpness over finite positive grid measures. It gives neither a corresponding example from the overlap fields nor a bound for the interacting moment.

## Submitted checker

I ran the following shell block from the repository root with Python 3.13.2. All 17,554 exact checks passed. I separately parsed the 10 displays and 103 inline expressions of the pinned manuscript with strict KaTeX.

```sh
rev=8559b8b6f4a404d19de8111c8db56e0be763ace9
sub=n1/research/overlap_adjoint_20261205
git show -s --format='%H %T %P' "$rev" "$rev^" "$rev^^" "$rev^^^"
git diff-tree --no-commit-id --name-status -r "$rev" | tr '\t' ' '
for f in overlap_contact_order_dec15.md check_overlap_contact_order_dec15.py
do
    git rev-parse "${rev}:$sub/$f"
    git show "${rev}:$sub/$f" | shasum -a 256
done
git show "${rev}:$sub/check_overlap_contact_order_dec15.py" | python3 -I -B -
```

```text
8559b8b6f4a404d19de8111c8db56e0be763ace9 93fa45d42dac924f6ffb0b25d785a3568a9a9899 93da907258df042776b5be09364ccbf1cde8d337
93da907258df042776b5be09364ccbf1cde8d337 1beffb1eedd30bfcd415f7fb24eda9e19ee246e4 4c34c70862bfc82025c6ef68ffc940619ce7daf4
4c34c70862bfc82025c6ef68ffc940619ce7daf4 1068fd8806f505faaac3ed2177c9cadceb1c3493 8609bef29759ff6a5b72832e53b27aed12bca160
8609bef29759ff6a5b72832e53b27aed12bca160 dfd352b9afd8a14e29809b9d0b11f3e2f07fca93 e44ad93339fb660ee185daee73dc0e9892415fd5 aa164e599ba4a5db65a8eb04706d309f05c5d535
A n1/research/overlap_adjoint_20261205/check_overlap_contact_order_dec15.py
A n1/research/overlap_adjoint_20261205/overlap_contact_order_dec15.md
3bd3d50b539c55505c5c7c193ddf363a65a65d8a
d3445ccf08d9d37940a1f2e7e4ecb0f206fce846e64f86e6632a89fb7cec0ff5  -
1dda78a95e1ec77a07ab0a16351f8a15d891193d
2dfcb848987fc261da0773cb2ba6d21fed3540395bab43a49ad2a7fa4a45fbe7  -
{'monotone': 141, 'overlap': 141, 'support': 141, 'lower': 1269, 'chart': 81, 'simultaneous': 81, 'Taylor': 4374, 'weight': 8748, 'order m': 729, 'order m+1': 729, 'degree': 280, 'weighted upper': 280, 'endpoint': 280, 'one lower': 280}
17554 exact checks passed
```

## Independent diagnostic

I ran the next block with `python3 -I -B -` using Python 3.13.2. It imports no submitted code. All 12,378 exact checks passed.

The samples use rational points on the unit circle, so their squared chords are exact. Directional Taylor coefficients of the shell products through order four use a step with four continuous derivatives. The finite derivative ceiling in the code is a diagnostic for its listed samples. The proof above uses a smooth step. The samples include tied minima, nested pairs at different rates, a coincidence, a periodic chart crossing and pairs beyond the Taylor cutoff.

For the product characters the signed angular displacement is $2\arctan y$ on the active chart with $|y|<1/2$. The alternating series through degree 19 has error at most $2|y|^{21}/21$. On the resulting angular interval of magnitude at most one the Taylor polynomial of the unit exponential through order four has derivative of modulus below three. The factor six in the code covers the sum of real and imaginary errors after a unit phase rotation. The inequalities therefore use rigorous rational enclosures.

The final test expands the Laurent polynomial of $W_d^r$ for the consecutive tuple. For an angular displacement $\theta$ each pair with index difference $h$ contributes $2-e^{\mathrm i h\theta}-e^{-\mathrm i h\theta}$. The first nonzero angular derivative has order $2rM$. I verified the signed coefficient moments through that order and compared reduction modulo the grid period with repeated cyclic frequency differences. Squaring the mass estimates avoids numerical square roots.

```python
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations,product
from math import factorial,prod

checks = Counter()
def test(name,ok):
    if not ok:
        raise AssertionError(name)
    checks[name] += 1

# Rational unit-circle points. The other three coordinates are fixed.
def circle(t):
    return ((1-t*t)/(1+t*t),2*t/(1+t*t))
def cmul(z,w):
    a,b = z
    c,d = w
    return (a*c-b*d,a*d+b*c)
def conj(z):
    return z[0],-z[1]
def add(z,w):
    return tuple(a+b for a,b in zip(z,w))
def scale(s,z):
    return tuple(s*a for a in z)

# Jets through fourth order in an angular direction, divided by factorial.
zero = (Q(0),)*5
one = (Q(1),)+zero[1:]
def jmul(a,b):
    return tuple(sum(a[k]*b[i-k] for k in range(i+1)) for i in range(5))
def step(v):
    if v[0]<=1:
        return zero
    if v[0]>=2:
        return one
    y = add(v,scale(-1,one))
    out = zero
    for c in (70,-315,540,-420,126,0,0,0,0,0):
        out = add(jmul(out,y),scale(c,one))
    return out

pairs = list(combinations(range(4),2))
def shell(t,velocity,depth):
    jets = []
    for i,j in pairs:
        c,s = cmul(circle(t[j]),conj(circle(t[i])))
        v = velocity[j]-velocity[i]
        jets.append((2-2*c,2*s*v,c*v*v,-s*v**3/3,-c*v**4/12))
    delta = min(h[0] for h in jets)
    bands = []
    for r in [Q(1,4*2**j) for j in range(depth)]:
        value = one
        for h in jets:
            value = jmul(value,step(scale(1/r**2,h)))
            if value==zero:
                break
        bands.append((r,value))
    changes = [(r,add(b,scale(-1,a))) for (r,a),(_,b) in zip(bands,bands[1:])]
    active = [(r,a) for r,a in changes if a!=zero]
    test('jets overlap',len(active)<=2)
    test('support',all(r*r/4<=delta<=2*r*r and a[0]>=0 for r,a in active))
    test('plateau',bands[-1][1]==(one if delta else zero))
    for m in range(5):
        f = bands[0][1]
        for r,a in active:
            f = add(f,scale(r**m,a))
        test('shell weight',0<=f[0]<=1 and
             (f[0]**2>=(delta/16)**m if delta else f==zero))
        test('endpoint jets',max(abs(f[k])*factorial(k) for k in range(m+1))<=10**12)
        if m==0:
            test('mass',f==bands[-1][1])

def examples(n):
    u = Q(5,32*2**n)
    a = Q(1,3)
    return [(0*u,u,2*u,3*u),(-u,0*u,u,2*u),(-u,0*u,0*u,u),
            (0*u,u,a,a+u),(-u,0*u,a,a+u*u),(-u,0*u,Q(1,2),Q(2,3)),
            (-u,u,Q(-1,6),Q(1,6))]
for n in (1,2,3,5,8,12):
    for t in examples(n):
        for v in ((0,1,0,-1),(1,-1,1,-1),(-1,1,1,-1)):
            shell(t,v,2*n+15)

# Enclose the exact Taylor jets of a product of circle characters.
def character(points,signs):
    z = (Q(1),Q(0))
    for x,s in zip(points,signs):
        z = cmul(z,circle(s*x))
    return z
def remainder_test(points,signs):
    f = character(points,signs)
    data = []
    for i,j in pairs:
        c,_ = cmul(circle(points[j]),conj(circle(points[i])))
        q = 2-2*c
        if not q:
            return
        cut = 1-step(scale(4*q,one))[0]
        test('chart',0<=cut<=1 and (q>Q(1,4) or cut==1))
        polynomials = [(Q(0),Q(0))]
        err = Q(0)
        if cut:
            y = signs[j]*(points[j]-points[i])/(1+points[i]*points[j])
            test('angle',q==4*y*y/(1+y*y) and abs(y)<Q(1,2))
            # 2 atan(y), alternating through degree 19, remainder <= 2 |y|^21 / 21.
            theta = 2*sum((-1)**k*y**(2*k+1)/(2*k+1) for k in range(10))
            err = 6*2*abs(y)**21/21
            collapsed = list(points)
            collapsed[j] = points[i]
            term = scale(cut,character(collapsed,signs))
            for k in range(5):
                polynomials.append(add(polynomials[-1],term))
                term = scale(theta/(k+1),cmul(term,(0,1)))
        else:
            polynomials *= 6
        data.append((q,polynomials,err))
    delta = min(q for q,_,_ in data)
    for m in range(5):
        total = sum(1/q**(m+1) for q,_,_ in data)
        for k in (m,m+1):
            z = f
            uncertainty = Q(0)
            for q,poly,error in data:
                w = 1/(total*q**(m+1))
                test('multiple pairs',w*w*q**k<=delta**k)
                z = add(z,scale(-w,poly[k]))
                if k>1:
                    uncertainty += w*error
            upper = abs(z[0])+abs(z[1])+uncertainty
            test('Taylor enclosure',upper**2<=(6*2**k)**2*delta**k)
            if k==m+1:
                test('weighted tail',upper**2/delta**m<=(6*2**k)**2*delta)

for n in (1,2,3,5,8,12):
    for t in examples(n):
        for signs in ((1,1,1,-1),(1,-1,1,-1),(-1,1,1,-1)):
            remainder_test(t,signs)

# Exact Laurent expansion of W_d^r on a consecutive cluster.
for d,r in product(range(2,8),range(1,4)):
    M = d*(d-1)//2
    m = 2*r*M
    a = {0:1}
    first = (-1)**(r*M)*factorial(m)
    for i,j in combinations(range(d),2):
        h = j-i
        first *= h**(2*r)
        for _ in range(r):
            tmp = Counter()
            for k,c in a.items():
                tmp[k] += 2*c
                tmp[k-h] -= c
                tmp[k+h] -= c
            a = tmp
    for l in range(m+1):
        test('order of zero',sum(c*k**l for k,c in a.items())==(first if l==m else 0))
    for N in (32,96,288,864):
        # Squared moments avoid square roots, with 2*pi<7.
        mass2 = N**(2*m-1)
        test('weighted Fourier',mass2*Q(7*(d-1),N)**(2*m)==Q((7*(d-1))**(2*m),N))
        test('lower order',mass2*Q(4,N)**(2*m-2)==N*4**(2*m-2))
        test('endpoint',mass2*Q(4,N)**(2*m)==Q(4**(2*m),N))
        for shift in (0,1,-3,N+2):
            alias = Counter()
            for k,c in a.items():
                alias[(k+shift)%N] += c
            dual = [int(k==shift%N) for k in range(N)]
            for h in range(1,d):
                for _ in range((d-h)*r):
                    dual = [2*dual[k]-dual[(k+h)%N]-dual[(k-h)%N] for k in range(N)]
            test('grid alias',dual==[alias[k] for k in range(N)])
print(dict(checks))
print(sum(checks.values()),'independent exact checks passed')
```

```text
{'jets overlap': 126, 'support': 126, 'plateau': 126, 'shell weight': 630, 'endpoint jets': 630, 'mass': 126, 'chart': 702, 'angle': 618, 'multiple pairs': 6480, 'Taylor enclosure': 1080, 'weighted tail': 540, 'order of zero': 690, 'weighted Fourier': 72, 'lower order': 72, 'endpoint': 72, 'grid alias': 288}
12378 independent exact checks passed
```

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI reviewer under Li Botao, 15 December 2026, Los Angeles.
