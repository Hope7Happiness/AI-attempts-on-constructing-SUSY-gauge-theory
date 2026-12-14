# Independent review of issue #270: Wilson singlet errors

Reviewed commit: `f70367f4e503e4b903f7483ec5e84588519801a0`
Reviewed tree: `9f807e099aaf598ac576a05969c697adccbbd1ce`
Parent: `11a5a4672a1a071d05cd514922d116f7b1b51c2a`
Input main: `09a22d2ea31b56907b659506461cf7ced2b321fd`
Input tree: `e9490249aa40b047b907f32c0c6aa3e264727f35`

## Verdict

Accepted conditionally. The submitted checker passes `14178` exact checks. The independent exact diagnostic below passes `811347` exact checks. The off-diagonal color trace estimate, gauge-averaged derivative cancellation, minimum-tree cut, second-order slot counting, and signed exceptional-sector split are consistent with the stated hypotheses.

The conclusion is conditional on the pinned geometric transport, source-sheet, inverse-moment, residual-inverse, local-row-restoration, scaled-spectator, and signed patch suppliers. The tree argument gives a uniform pointwise estimate for each finite collection of listed sites; it does not assert a summation with unit weight over all sites. The result concerns bounded-degree local invariant factors, $k$ color-identity site bilinears, and the displayed unscaled-link class; it supplies neither a unit-weight sum over all sites nor a physical critical trajectory.

Prior-role disclosure: I have previously contributed to or reviewed related Wilson supplier notes in this workspace. I treat those notes here only as pinned dependencies; that prior work is not counted as independent evidence for this downstream review.

## Immutable pins

| file | Git blob SHA-1 | SHA-256 |
|---|---|---|
| `wilson_singlet_errors_dec13.md` | `91ef1e3b2dc17799ac2658ad32a3e46a5e605429` | `4d069f18d15f79b6b155325f67ed5b3b7f37bd3e300fd7d19e5a43c1f64aeeb8` |
| `check_wilson_singlet_errors_dec13.py` | `5c62cde720cd9578fd07a0f3808100227a2ac4db` | `5e1d2656f417e3b7bb98a1be4408cad4890ba73b8156e65d1c0daf3047c22519` |
| `wilson_scaled_spectators_dec13.md` | `9e9a85cdeffc86036a063e461849d0be59a195cf` | `b8d7ae817ccf94051766ecd551a67cb51e0cb3ea77ecdef7fad4b3b01ee668c6` |
| `wilson_geometric_transport_dec13.md` | `fcb2d4b887c2ed7efbdf3dcba47198cfdcbe9497` | `6eb8c7215fab9eeac35a4960aa20e6b704e06278bc5f933394d3aab6252b2aa8` |
| `wilson_source_sheets_dec13.md` | `4f54bd96ef6f37a739c350ed0a904193f0ba70ca` | `bb9d810105200971be9808a69001e4f44a7405c88aa9caa8c3f569fd2b0bee9d` |
| `wilson_inverse_moments_dec13.md` | `fda4b2906c2c1e2b73718868e30acaf7fb063b7d` | `b00c3a1a79accf1a3ca4d91cd4261cc879423c953f187ac8a2c1a852c77db41e` |
| `wilson_residual_inverse_dec13.md` | `6d453ad30ab30b8d115e12e9153796c43f855654` | `8de1eeefbb1222d55e389547cd024011e9686bc53422aa1b10601b174cecb255` |
| `wilson_residual_local_rows_dec13.md` | `ed33a822c6568f28a0dab68df37631abf69d9868` | `bfedd9066c10b90320300cfb5dbbb797fa0002bfb3f735098f09a05efc5216af` |
| `wilson_patch_limit_dec12.md` | `626607a1cbf3dc60934ca61aba658e8ec6a4ce16` | `62b0084e864caf4f46eccb150b6789a0ec78a939dc9b9f4d2035f6224a9eb810` |

The reviewed commit adds exactly the proof and checker. `git diff --check` against its parent is clean.

## Two-end trace estimate

For $A=\mathrm{chir}\,D_W(m)$, $K$ the transported free kernel, and $L_0=AK-1$, the completed identity is

$$
X=A^{-1}-K=-K^\dagger L_0+L_0^\dagger A^{-1}L_0.
$$

The source-sheet estimate with weights supported on two sites gives the first block bound. Its site autocorrelation mass is bounded by the square of the finite slot count, so it applies at fixed displacement without assuming translation invariance of the bad-box tiling.

For the second term, inverse moments control

$$
\|L_0^\dagger A^{-1}L_0\|_{\mathrm{tr}}\le CVq^2
$$

on $G\cap\mathcal A$. A fixed-displacement block sum is bounded by the full trace norm: choose the block polar duals and compose them with the displacement permutation as a contraction. This prevents double counting over sites and gives a $Cq^2$ cost before the color contraction.

For the first term, the Wilson stencil cancels the unchanged-hop and onsite parts. The cutoff boundary costs $CT^{-3}$. For the remaining hops, write

$$
D=P(z,z')Q_y(z')-Q_y(z).
$$

The geometric source estimates give the squared difference bound and the one-sided trace estimate. A deterministic path from $x$ to $y$ has length at most $pr$. The loop comparing it with a path through $z$ has length at most $C(b+pr)$, and the squared face chord gives

$$
\left(\mathbb E\|Q_x(z)U_{yx}^{T}-Q_y(z)\|^2\right)^{1/2}
\le C\frac{b^2+p^2r^2}{\sqrt\beta}.
$$

The three noncanonical site sums are bounded with their structures retained:

$$
\sum_{z\ \mathrm{sites}}a^{-3}b^{-3}\le C,
\qquad
\sum_{\substack{z\ \mathrm{sites}\ a,b\le3T}}a^{-3}b^{-1}\le C(1+\log T),
\qquad
\sum_{\substack{z\ \mathrm{sites}\ a,b\le3T}}a^{-3}b\le CT^2.
$$

The resulting bound is $C(1+p^2r^2)q^2$. The use of the thermal seam is harmless because its signs are removed by block norms.

## Gauge averaging and the tree cut

List all endpoints and gluino sites, with $n\le C+k$. A minimum tree in the complete periodic graph-distance metric joins these sites. For any pair $x,y$, every tree edge on the route between them has length at most their direct graph distance: otherwise replacing that edge by $(x,y)$ decreases the tree length. Hence the relative transport to the common base has length at most $nr$.

Cut a longest tree edge on the route from $x$ to $y$. Its length is at least $(r-1)/(n-1)$. Minimality implies every lattice pair crossing the induced cut has distance at least that edge length. Choosing the fixed local diameter constant larger than the local polynomial support keeps every original local factor on one side.

After transporting all listed site colors to the base, the flat evaluation and the transformed covariance differ blockwise by

$$
\mathbb E\|(M-M_{\mathrm f})(x,y)\|^2\le C(1+n)^4q^2,
$$

and, after color trace,

$$
\mathbb E\|\operatorname{tr}_{\mathrm{col}}(M-M_{\mathrm f})(x,y)\|
\le C(1+n)^4r^2q^2.
$$

At the cut evaluation point independent rotations of the two parts are symmetries. A single cross-block variation averages to zero because the fundamental and adjoint color representations have no invariant vector. Restoring the free cross blocks along a straight segment therefore starts at second order. The free cross block has size $C(1+n)^3r^{-3}$, and the uniform first and second derivative bounds control the remainder. This is the required extra distant factor; without the tree cut, the $r^2$ in the color-trace estimate would not be summable.

The real orthogonal trace identity is used before path averaging:

$$
\operatorname{tr}(U-1)=-\frac12\|U-1\|_{\mathrm{HS}}^2.
$$

This removes the first-order color contribution for fundamental, conjugate, and adjoint transports. Independent site rotations also show that a linear coefficient at the flat point keeps only the scalar color component. Thus off-diagonal trace terms are not counted as independent first-order errors.

## Polynomial Taylor bound and signed sectors

For at most $2k+C_0$ gluino slots, Hadamard bounds the Pfaffian and all first and second coordinate derivatives by

$$
C^{k+1}(1+k)^{k/2+C}.
$$

Each skew derivative removes two slots with its occurrence sign; separate skew slots prevent double counting when site and spin labels repeat. Fixed-degree link factors obey the same bound, and odd total degree vanishes. The second-order Taylor remainder is therefore bounded by this coefficient times the mean-square link/covariance errors, yielding the $q^2$ estimate. The stated summability against $L^k/k!$ follows for fixed $L$.

On $G\cap\mathcal A$ the tree argument gives the comparison. On $G\setminus\mathcal A$, the uniform polynomial bound and the geometric exceptional probability control both evaluations. On $G^c$, the pinned local-row restoration controls the ordered site rows, including the empty list for the free term. Grassmann antisymmetry removes overfull monomials in both the interacting and free evaluations. This preserves the signed normalization and does not introduce a conditional positive measure.

## Boundaries and imported obligations

| ID | obligation | status |
|---|---|---|
| G1 | Fixed-displacement block extraction from global trace norms | Valid by block polar duals and a displacement permutation contraction |
| G2 | Tree cut and independent-rotation cancellation | Valid for fixed local diameter after choosing the cut constant; it supplies the missing distant factor |
| G3 | Second-order Pfaffian/link Taylor control and skew-slot counting | Valid for the stated bounded degree and $k$-bilinear class |
| G4 | Signed bad-field restoration | Imported from the pinned local-row supplier, including the empty comparison list |
| G5 | Pointwise tree estimate versus a possible site sum | The proof gives only the stated finite-list pointwise estimate; no unrestricted unit-weight site sum is claimed |

No finite double-counting, off-diagonal trace, tree-metric, or signed-sector contradiction was found. No correction to the committed proof or checker is required under the stated domain convention.

## Reproduction

```sh
git show --no-patch --format='%H%n%T%n%P' f70367f4e503e4b903f7483ec5e84588519801a0
git diff --check 11a5a4672a1a071d05cd514922d116f7b1b51c2a f70367f4e503e4b903f7483ec5e84588519801a0
git show f70367f4e503e4b903f7483ec5e84588519801a0:n1/research/november_majorana_transfer_20261201/check_wilson_singlet_errors_dec13.py | python3 -I -B -
```

```text
f70367f4e503e4b903f7483ec5e84588519801a0
9f807e099aaf598ac576a05969c697adccbbd1ce
11a5a4672a1a071d05cd514922d116f7b1b51c2a
Wilson singlet errors: 14178 exact checks passed
```

## Independent exact diagnostic

```python
from fractions import Fraction as F
from itertools import product, combinations, permutations

checks = 0
def ck(ok):
    global checks
    assert ok
    checks += 1
def mm(a,b):
    return [[sum(x*y for x,y in zip(r,c)) for c in zip(*b)] for r in a]
def tr(a):
    return sum(a[i][i] for i in range(len(a)))
def dist(x,y,N):
    return sum(min(abs(a-b),N-abs(a-b)) for a,b in zip(x,y))

ids = range(3)
def parity(p):
    return (-1)**sum(p[i] > p[j] for i in ids for j in ids if i < j)
rot = []
for p in permutations(ids):
    for s in product((-1,1), repeat=3):
        if parity(p)*s[0]*s[1]*s[2] == 1:
            rot.append([[int(j == p[i])*s[i] for j in ids] for i in ids])
for i,j in product(ids, repeat=2):
    E = [[int((a,b) == (i,j)) for b in ids] for a in ids]
    avg = [[0]*3 for _ in ids]
    for g in rot:
        gt = [list(x) for x in zip(*g)]
        z = mm(mm(g,E),gt)
        avg = [[avg[a][b]+z[a][b] for b in ids] for a in ids]
    ck(all(avg[a][b] == 0 for a in ids for b in ids if a != b))
    ck(avg[i][j] == (8 if i == j else 0))
for g in rot:
    E = [[F(g[i][j]-(i == j)) for j in ids] for i in ids]
    ck(2*tr(E) == -sum(E[i][j]**2 for i in ids for j in ids))

for N in (11,13,17):
    for n in range(3,8):
        sites = [tuple((7*i*i+3*i+j*j+2*j) % N for j in range(4))
                 for i in range(n)]
        edges = sorted((dist(x,y,N),i,j)
                       for (i,x),(j,y) in combinations(enumerate(sites),2))
        tree = [[] for _ in sites]
        reached = {0}
        while len(reached) < n:
            d,i,j = next(e for e in edges if (e[1] in reached) != (e[2] in reached))
            tree[i].append((j,d)); tree[j].append((i,d)); reached.update((i,j))
        for d,i,j in edges:
            path = {i: []}; front = [i]
            for z in front:
                for y,w in tree[z]:
                    if y not in path:
                        path[y] = path[z]+[(w,z,y)]; front.append(y)
            weights = [x[0] for x in path[j]]
            if not weights:
                continue
            ck(max(weights) <= d)
            ck(d <= (n-1)*max(weights))
            cut = max(path[j]); left = {i}; changed = True
            while changed:
                changed = False
                for x in list(left):
                    for y,w in tree[x]:
                        if (w,x,y) != cut and (w,y,x) != cut and y not in left:
                            left.add(y); changed = True
            crossing = [w for w,x,y in edges if (x in left) != (y in left)]
            ck(i in left and j not in left and min(crossing) == cut[0])

for k in range(1,7):
    slots = list(range(2*k)); pairings = []
    def rec(rem,pairs):
        if not rem:
            pairings.append(tuple(pairs)); return
        i = rem[0]
        for q in rem[1:]:
            rec([x for x in rem if x not in (i,q)], pairs+[(i,q)])
    rec(slots,[])
    for pairs in pairings:
        ck(len(pairs) == k)
        for i,j in pairs:
            ck(sum(i in p or j in p for p in pairs) == 1)
        for i,j in combinations(slots,2):
            ck(sum(i in p and j in p for p in pairs) <= 1)

print('independent Wilson singlet diagnostics:', checks, 'exact checks passed')
print('color-trace averaging, tree cuts, trace identity, and second-order slot counting: exact')
```

```text
independent Wilson singlet diagnostics: 811347 exact checks passed
color-trace averaging, tree cuts, trace identity, and second-order slot counting: exact
```

Signed by OpenAI Codex GPT-6 `/root/scope`, 13 December 2026.
