# Independent technical review of unequal Wilson slabs

[Issue 270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), `november-majorana-source-pressure-20261201`, Wilson–Majorana C14 and C18 at the B08 interface. Human operator Li Botao. Proof and submitted checker by OpenAI Codex GPT-6 `/root`. Distinct internal AI reviewer OpenAI Codex GPT-6 `/root/overlap_review`, 13 December 2026, Los Angeles.

**Accepted (2) under (1) and the cited repeated-face, transfer and pressure inputs.** No blocking, major or minor issue found. In (3) the power $n/2$ is inside the trace, as specified by the alternating copies in the text. The preliminary bound must be used with the current total splitting weight in §5.

## Immutable inputs

| Revision | Commit | Tree |
|---|---|---|
| Input main | `2e304602a1040db9a389b5f5fcf8d2ed04d8318c` | `21b97b40bb5724703dc405642d5b6e9baef0725e` |
| Sole direct parent | `96319e22e57cd1236195ea31e5325515907987ae` | `83fa7b8ab993f320021d76ff4e43381315936dd0` |
| Unequal slabs | `48f8b43f1d3eb0b9d5f333f2453c912aae82f759` | `c4d4992e64916f010260e5a56a3314e452cf5bad` |

Only the first two files were added. The six direct local citations match the stated blobs and the sole direct parent. The repeated-face pair entered after input main. Paths are relative to `n1/research/november_majorana_transfer_20261201`.

| Target and direct inputs | Git blob | SHA-256 |
|---|---|---|
| `wilson_unequal_slabs_dec13.md` | `bd79176535aa56c7b89941b46c721e318c590a28` | `ac6037e90d55ad4e23e7ed530a58e22e23b96b645f5d57d373af2e27ab9fa3ea` |
| `check_wilson_unequal_slabs_dec13.py` | `081302f7cc85e985e2a89b04bbae91cac17a6544` | `2aad22be2ed959e06e606c411c0ed22acded9c426f05e424949e223cae358611` |
| `wilson_repeated_faces_dec13.md` | `cd42c1b8a64fbb5b720804e92a60cff7562f4f13` | `f37f742b204d6c0e6a00ae0fd363044ee8b1c73b4cfa8b0fe575e9abe083a680` |
| `check_wilson_repeated_faces_dec13.py` | `f9ce781b53fea9fd246ffe0e7b0d9bc2dfc8f2ae` | `b102f14b2014b2803d86943442bfabb3557d3970e84c84c96c3cfa3581dacbe5` |
| `wilson_nested_cuts_dec13.md` | `05f36235fcc169c28191e916c1b0561a36ad7ef3` | `1f211d88048fdc4fbfc438774514055e9bc5e518163dc95660f85c6e042894f9` |
| `check_wilson_nested_cuts_dec13.py` | `1035ba2fd53be40ff02978bee7a3559c8969a25d` | `7627c21255499a620d72815b21e471ac0710d4c1fac422f05e06d37245d1bd0e` |
| `wilson_random_reflections_dec12.md` | `18bf06f1fc5107f8d4afac954b0e5d38fa4f3ac8` | `43da052925d88fba254803e007f5547bf632e44a4dded136a7c5ef0ffcbcffb8` |
| `check_wilson_random_reflections_dec12.py` | `f5dcf98c8c43a7593c0fb9a8eaade9379fe7b495` | `e526a8590d3bfa62e958b9c7ba8daff2b0937ec075c7e5a138e03ab8313ff542` |
| `wilson_sparse_steps_dec13.md` | `8e9b8457282a10ec6795b38ef5b9d98c61f2236e` | `fd754f2244ebb3c1506d8396b5cfbbb70d87f3043197227e0a4ae7367cc2d900` |
| `check_wilson_sparse_steps_dec13.py` | `eb1157ea97a938b6cdfec441952bfd7e36306cf0` | `bd145f6ce7623a244ef89c78912dfadac315714b8e0eecfc7f2ec2020350048b` |
| `../joint65_20261211/wilson_thermal_tails_dec12.md` | `bdd92061d8a44a6f38bc55222cb440319b45cd2e` | `2d55f83fffffbeebbd82f47e1cf973fa1033ff5bc1e420502834979b804de58c` |
| `../joint65_20261211/check_wilson_thermal_tails_dec12.py` | `538ba144399e2a722c55150ca784759d778cd328` | `05aae850a9e5050b5d8945511de8bdbfd10c379fce85128c17bbe082b2d65806` |
| `../joint65_20261211/signed_surface_dec12.md` | `57d14e93a5474be5fd5cf7591344fdd4e6ce8c2f` | `17029db45de18d77045b186d473bb7edcc4501baf5297777e39c3bb290c4418c` |

| Further inputs | Git blob | SHA-256 |
|---|---|---|
| `wilson_shrinking_mass_dec13.md` | `7d138650ae1835598e391ad8628442637ecbe4b9` | `bb4fbfb72f2ff750b937502ea6a227918ec22d356bee504dac77394842b94dbd` |
| `wilson_straight_reflections_dec12.md` | `d4f62c93c370f7f14c65bad77694bb991abe225d` | `6f282f5f284d948e79eea9bc5fc05bc4be63a5b8999a9ddcccd67ab00d08533d` |
| `wilson_signed_pressure_dec12.md` | `893f67f7d8ca929e450324d9ac63a467876355fd` | `95b528d18ccfca00d08a133de66112a3c13b152aaa27e42f918fafcac7ccd929` |
| `signed_pressure_dec12_inputs/source_transfer_theorem.md` | `75324f1cb1179284b54652d2eb2dc8f16e2087a5` | `2957edc0d24f105e3a76027259bd089a6a7ae08cb2b47fe95d146829b0970de3` |
| `wilson_box_sign_dec13.md` | `2a9039c1a74803ad85dbca484d41594b2b2089b9` | `37702f15d40b46b28ca8ed3d96d4dcf14291e9d25ed43390bc51f44a94745dd9` |

I fetched [Squares.lean, lines 57–106](https://github.com/yang-mills-group/OpenAI-QCD-20261104/blob/53f81cafe5cb9cd18cd0d5b49b8364cce50a0fe7/proof/YM/Massive/Finite/Squares.lean#L57-L106) at donor commit `53f81cafe5cb9cd18cd0d5b49b8364cce50a0fe7`. The 4,929 bytes in 107 lines gave Git blob `54c559d296f3d93181a2b035994c0d4967a9f8da` and SHA-256 `384892b98b4c4a69a7e0fe288880bfc9801681d037ddf6179be9f6b837364132`. Both `raw_reflection` and `schwarz` require invariance. Colored marks require the calculation below. I did not run a Lean build.

## 1. Coherent joins and periods

At $V=N^4$, $\beta=4/g^2$ and real mass $m$, keep the original $I^\eta$ with negative Majorana exponent, division by $\operatorname{Pf}(C)$ and normalized Haar links. The denominator $Z_4$ is the original signed all-antiperiodic vacuum for every initial spin $\eta$. For the current axis let

$$
 n=8\lfloor N/(8L)\rfloor,\qquad N'=nL,\qquad
 0\le N-N'<8L .
$$

The lengths $d_i$ consist of $n-1$ copies of $L$ and one of $L+N-N'$. Their sum is $N$. On this axis all slabs map the same spatial-link and full Fock space to itself. The other three periods stay fixed during this step. Keep every temporal link in its transition before integration. Each mixed face weight is real, bounded and central, unchanged by reversing its orientation. The adjoint reverses the transition with inverse temporal transport. This uses no positivity of the exceptional convolution.

In the coherent coordinates of the chosen axis the source-map normalization cancels the row scaling. A unit row in twelve coordinates has absolute coefficient sum at most $\sqrt{12}$. Expand once per axis. With the annihilation and creation lists in their specified orders the endpoint is $c_I B c_J^\dagger$. The canonical density is positive at $m>-1$ and includes the scalar spatial weight. At a boundary factor it as $(c_I B^{1/2})(B^{1/2}c_J^\dagger)$. The square root of the spatial weight is pointwise, including at zero. Tangential scalar marks can be assigned whole to one side.

For one slab write $B_l,B_r$ for the endpoint densities and $M$ for its intervening product. With scalar marks suppressed the slab is $A=B_l^{1/2}c_J^\dagger M c_I B_r^{1/2}$. Cyclically taking the trace gives

$$
 \operatorname{Tr}[(A^\dagger A)^{n/2}]
 =\operatorname{Tr}[
  (c_J B_l c_J^\dagger M c_I B_r c_I^\dagger M^\dagger)^{n/2}].
$$

Adjunction of a list reverses its order. Both endpoint products have the required coherent form. No annihilation operator is moved through a density. Interior monomials are reversed and adjointed with the interior product. A cyclic shift past fermion parity contributes only the corresponding sign. After the finite internal integrations each spatial kernel is bounded on a probability space with finite Fock factor, hence Hilbert–Schmidt and in Schatten class $n$. For the unitary parity $\Pi$ or the identity,

$$
 |\operatorname{Tr}(\Pi A_1\cdots A_n)|
 \le \prod_{i\ {\rm slabs}}
       \big(\operatorname{Tr}[(A_i^\dagger A_i)^{n/2}]\big)^{1/n}.
$$

Ordinary trace on each right-hand factor gives antiperiodic spin at period $n d_i$. The $n$ copies reassemble exactly $n d_i$ complete slice densities. Consecutive copies share a boundary field. Interior link variables on different copies are independent integration variables.

| Occurrence | Possible retained slabs | Multiplicity in each | Mean over slab index |
|---|---:|---:|---:|
| Interior, mixed face or assigned scalar piece | 1 | $n$ | 1 |
| Spatial face on shared slice | 2 | $n/2$ | 1 |
| Assigned row at a shared slice | 1 | $2(n/2)$ | 1 |

The mean is over indices with weight $1/n$ even on the longer slab. Hence the expected number of rows, exceptional count $l$, label cost $W$ and path length $\Lambda$ are preserved. The remaining unprocessed periods are still $N$. The four coordinate folds on face labels commute. Use the smaller folded endpoint for a spanning edge and the folded point for a transverse coordinate. Shared edges and corners have compatible labels. If all lengths selected are $L$, the terminal labels therefore come from one closed cell with $8\mid n$.

For a degree-$d$ matrix entry from a site, project onto its ball of radius $rd$ for hop range $r$. Every walk through degree $d$ remains in this ball. The larger recorded cube includes the fixed collar for the coefficients. After a period change its links extend to the old torus because the cube has width $o(L)$ and its copied coordinates are injective. Compression followed by zero extension has operator norm at most one, is Hermitian and reproduces the entry, including the constant term at coincident endpoints. Conjugation and link reversal preserve the bounds. An unexpanded selected cube avoids the planes and lies in a single open slab. Copies in different interiors are disjoint, so bounded overlap is preserved.

## 2. Choosing terms before the next cut

In this section $W$ denotes band size, distinct from the face cost. The first band for a fixed ordinary occurrence has $d\le W<Md$. Before the step its position is fixed. A uniformly translated band, followed by independent uniform choices of equal subbands, has uniform starting point at each level. Earlier splits of other factors leave this still untested occurrence fixed. For radius $rd+r_0$ the first test costs

$$
 \Pr(\text{hit})\le
 \frac{n(2rd+2r_0+W)}{N}\le C_M d/L .
$$

Use $R$ in place of $d$ for a deferred factor. At a nonsingleton hit, pay the absolute coefficient sum and maximize the modulus of the **uncut** integral. Draw the next digit afterwards. The Chebyshev identities give at most $M$ children, total degree at most $d$ and maximum degree $\lceil d/M\rceil$. Each intermediate site and fiber costs at most $C(1+d)^4$ choices, yielding logarithmic cost $C_M\log\beta$. The next start is within $r$ times the preceding degree, so each new cube is contained in the parent.

For the child band length $H=W/M$ each possible child has radius at most $rH+r_0$. Inside its parent band at most one grid plane can reach it since $W_0+O(R)=o(L)$ for the initial band size $W_0\le MR$. An interval of $2rH+2r_0+1$ translations meets at most $2r+2r_0+2$ subbands. Denote this bound, increased to at least two, by $C_*$. The chosen children are fixed before the draw, so their conditional mean number hit is at most $M C_*/M=C_*$. A deferred split has only a fixed extra multiplier in its first generation. Choose the fixed power of two $M$ with $\log_M C_*<\epsilon=1/1760$. The mean logarithmic charge is bounded by

$$
 \frac{C_M d\log\beta}{L}
 \sum_{\substack{0\le j\le\log_M W\\{\rm levels}}} C_*^j
 \le \frac{C_\epsilon d^{1+\epsilon}\log\beta}{L}.
$$

At the singleton, the one-link polynomial space has dimension at most $(1+\lceil\beta^{C_0}\rceil)^4$. Its translation representation and the bounded number $B_0$ of links cost $C\log\beta$ in the logarithm. At a grid slice all elementary entries are assigned whole. The weight $d^{1+\epsilon}$ dominates the sum of child weights by superadditivity. At degree one it covers at most $B_0$ elementary weights $1/B_0$. A deferred weight $C R^{1+\epsilon}$ covers the bounded constituent list. After each replication these weights have unchanged conditional mean for the retained pieces.

Break a path where the slab changes. Each break uses a bounded-dimensional basis. There are at most two breaks per plane visit and at most twice the path length in vertices on nonempty paths, counting repetitions. Each visit has probability $n/N$. Thus the logarithmic cost over four axes is bounded by (5). With $L=\lfloor\beta^{1/2+1/1760}\rfloor$ and $R\le C\sqrt\beta\log\beta$,

$$
 R^{1+\epsilon}\log\beta/L
 \le C\beta^{-1/3520}(\log\beta)^{2+\epsilon}\longrightarrow0 .
$$

## 3. Terminal normalization

Return to the sum $W$ of the squared exceptional radii and use primes for terminal data. Write $u=|m|$ and $\rho_0^2=D\log\beta/\beta$ as in (1). On the all-short torus $N'=nL\ge N-8L$ the mass and coupling are unchanged. The repeated-face hypotheses hold since $L^{-2}\le 4096\rho_0\le u$ eventually, $\beta\rho_0^2=D\log\beta$ and

$$
 \beta^{-221/220}L^4\le\beta^{1-1/440}=o(\beta).
$$

On the support of the label weights every failed intact selected test contains an exceptional face. Bounded overlap limits their number to $C l'$. Divide the scalar by $\beta^{C_2 l'}$ and put it zero outside the label support to obtain the bounded scalar of repeated faces (3). Relative to the signed vacuum on the new torus the log upper bound is

$$
 (h'/2)\log\beta+C h'+(C+C_2\log\beta)l'-\beta W'/1024.
$$

At fixed parameters the signed surface bound gives a difference at most $C/N$ between the two log densities. Their absolute values are at most $C\log\beta$. Consequently

$$
 0\le N^4-(N')^4 \le 4N^3(N-N')\le32N^3L,\qquad
 |\log Z_4(N')-\log Z_4(N)|\le C V L\log\beta/N .
$$

If a longer slab is chosen, $V'\le9^4V$. The magnitude of any ordered row coefficient is bounded by the complementary singular product, at most $9^{6V'}$ since the Wilson norm is below nine and the row exterior norm is at most one. Odd or excessive row counts give zero. The first inequality in repeated faces (2) gives $C l'-\beta W'/256$ in the log in addition to the scalar cost. Normalized Haar mass one and the lower bound on the original $Z_4$ suffice for the second line of (6). A longer slab occurs with probability at most $4/n\le C L/N$.

Each logarithm uses the same original denominator because the exponents sum to one. The expectation of the two volume charges is at most $C V L\log\beta/N$. The first-moment identities of §1 apply to the other terms. Since $W\ge\rho_0^2 l$, choose fixed $D$ large enough that

$$
 (C+C_2\log\beta)l\le\beta W/2048,\qquad
 6V\log(1+J e^{-\beta\rho_0^2/2048})
 \le 6VJ\beta^{-D/2048}\le V\beta^{-12}.
$$

Here $J=O(\log\beta)$ is the number of nonzero layers. The triangle inequality over complete initial label assignments follows **after** the log bound for each one. Because $\beta/\log N$ lies in a compact positive interval, the preceding surface and layer errors together are bounded by $V\beta^{-10}$ eventually.

## 4. Removal of the pressure term

Apply the ordinary reflections first, to the full kernel $k$ before introducing labels. At even $N$ both mirrors bisect links. At odd $N$ one passes through a shared slice. At a bisected bond the central positive convolution $K$ commutes with the site representation $G$, giving

$$
 K G(g_-g_+)=G(g_-)K^{1/2}K^{1/2}G(g_+).
$$

Only this step needs the convolution square root. Maximize the product of both half norms at a singleton before the fair choice of side. Rejoin using the product of the retained half variables with one inverted and one common auxiliary variable per bond. With the auxiliary fixed, one entry is constant of modulus at most one, the other an entry on the rejoined link. This works simultaneously for repeated occurrences. Any remaining unitary at a subpath end can be absorbed in the allowed matrices. Take auxiliary suprema before subsequent independent cuts.

The hit estimate in §2 uses at most two mirrors in place of $n$ planes. Existing elementary entries pay $C\log\beta$ only on bisected bonds of probability at most $2/N$. Thus each step costs at most $C_\epsilon\log\beta/N$ times current total weight, plus $C\Lambda_{\rm current}/N$ for paths. The mean weight cannot increase. With $s=\lceil N/L\rceil$ steps per axis this gives (5), including one basis change per axis. For nonempty terminal lists apply the preliminary grid inequality in its weighted form, preserving this charge. For empty lists the all-antiperiodic vacuum ratio is exactly one.

For an image arc of length $d\le N/2$, a mirror in the middle half leaves length at most $3d/4$. For $d\ge8$ the probability is at least $d/(4N)$ by the translated unit grid. Independent identically distributed folds have the same law in reverse order. Convexity and then the reciprocal of the positive excess over eight give for the mean lengths $z_j$

$$
 z_1=N/2,\qquad
 z_{j+1}\le z_j-\frac{(z_j-8)_+^2}{16N},
 \qquad z_s\le8+32N/s\le8+32L.
$$

Translation invariance bounds the probability of intersecting a fixed interval of radius $a$ by $(z_s+2a+1)/N$. Use $a=O(L)$ for a scalar cube, a site or a path segment of at most $L$ steps. Every descendant projects into the original footprints, including bisected link midpoints. Thus independence of the four geometric folds suffices even when the maximizing terms depend on earlier planes. Covering the paths by $C(p+\Lambda/L)$ such cubes gives

$$
 \Pr(\text{nonempty})\le C(k+h+p+\Lambda/L)L^4/V,
 \qquad L^4\beta^{-10}\le\beta^{-8+1/440}.
$$

Only nonempty lists pay the preliminary volume error. Its expected contribution is $o(1)(k+p)+o(1)h+o(1)\Lambda/L$, which gives (2) with the advertised row and path constants.

## 5. Replay from the repository root in Bash

```sh
rev=48f8b43f1d3eb0b9d5f333f2453c912aae82f759
base=2e304602a1040db9a389b5f5fcf8d2ed04d8318c
sub=n1/research/november_majorana_transfer_20261201
set -eo pipefail
git merge-base --is-ancestor "$base" "$rev"
test "$(git rev-parse "$rev^")" = 96319e22e57cd1236195ea31e5325515907987ae
git diff --check "$rev^" "$rev"
git diff --name-status "$rev^" "$rev"
for f in "$sub"/check_wilson_{unequal_slabs,repeated_faces,nested_cuts,sparse_steps}_dec13.py "$sub"/check_wilson_random_reflections_dec12.py n1/research/joint65_20261211/check_wilson_thermal_tails_dec12.py; do
 git show "$rev:$f" | python3 -I -B -
done
```

```text
A	n1/research/november_majorana_transfer_20261201/check_wilson_unequal_slabs_dec13.py
A	n1/research/november_majorana_transfer_20261201/wilson_unequal_slabs_dec13.md
Wilson unequal slabs: 59516 exact checks
Wilson repeated faces: 24574 exact checks
88196 exact assertions
189944 exact assertions
{'planes': 638, 'fair descendant': 32132, 'grid type': 32132, 'nonexpanding': 32132, 'mean shortening': 1276, 'central cut': 8636, 'cube hit': 75, 'inverse image': 1020, 'translation invariance': 5, 'midpoint invariance': 5, 'unit': 512, 'orientation': 512, 'compose': 512, 'Haar gluing': 56, 'coincident': 425, 'mirror I': 425, 'mirror J': 425, 'contact': 1, 'free floor': 1250}
Total 112169
Wilson thermal tails {'centering': 6, 'curvature': 576, 'tangent': 36, 'midpoint': 180, 'ordered slope': 180, 'parity Holder': 7380, 'four axes': 65536, 'subset sum': 17, 'density': 192, 'disjoint': 192, 'multiplicity': 192, 'five faces': 192, 'ordered edge': 4, 'ordered boundary': 1, 'weights': 400, 'log scaling': 2400, 'rationalization': 2400, 'linear': 2400, 'lower tangent': 310} total 82594
```

The submitted checker has $57824+336+1350+6=59516$ assertions on slab labels and marks, band starts, four-axis volumes and exponents. The six pinned scripts total 556,993. The signed surface file has no same-name checker.

## 6. Independent finite calculations

The first calculation uses SymPy 1.14.0, two fermion modes with the canonical anticommutation relations, strictly positive even roots, noncommuting intervening matrices and nonidentical lengths. It compares the glued product with the trace of a power and tests the unrooted Hölder inequality for both spin choices. All 160 input traces are nonzero.

```sh
python3 -I -B - <<'PY'
import sympy as s
from math import prod
count = 0
def check(v):
    global count
    assert v
    count += 1
E = s.eye(4)
a = s.Matrix([[0,1],[0,0]])
x = s.kronecker_product(a,s.eye(2))
y = s.kronecker_product(s.diag(1,-1),a)
P = s.diag(1,-1,-1,1)
for u in (x,y):
    for v in (x,y):
        check(u*v+v*u == s.zeros(4))
        check(u*v.T+v.T*u == (E if u==v else s.zeros(4)))
def root(i):
    k = 4 + i%5
    return s.Matrix([[k,0,0,1],[0,k,2,0],[0,2,k+1,0],[1,0,0,k+2]])
def bulk(i,d):
    def step(j):
        return s.Matrix([[3+j%2,0,0,1],[0,1,2,0],[0,1,3,0],[2,0,0,3+i%2]])
    return prod((step(j) for j in range(d)),start=E)
def cycle(blocks):
    return prod(blocks,start=E)
nonzero = 0
for n in (8,16):
    for extra in (0,1,3,7,15):
        lengths = [2]*(n-1)+[2+extra]
        for r in range(8):
            I = [[E,x,y,x*y][(i+r)%4] for i in range(n)]
            J = [[E,x,y,y*x][(3*i+r)%4] for i in range(n)]
            A,W = [],[]
            rhs = 1
            for i,d in enumerate(lengths):
                j = (i+1)%n
                H,K = root(i+r),root(j+r)
                M = bulk(i,d)
                if r >= 4:
                    M = M*(E+x.T*y.T)
                slab = H*J[i].T*M*I[j]*K
                A.append(slab)
                W.append(I[i]*H**2*J[i].T*M)
                glued = J[i]*H**2*J[i].T*M*I[j]*K**2*I[j].T*M.T
                tr = ((slab.T*slab)**(n//2)).trace()
                check(tr == (glued**(n//2)).trace())
                check(tr > 0)
                rhs *= tr
            for Q in (E,P):
                z = (Q*cycle(A)).trace()
                w = (Q*cycle(W)).trace()
                check(z == (-w if Q==P and I[0] in [x,y] else w))
                check(abs(z)**n <= rhs)
                nonzero += int(z!=0)
print(count,'CAR, glued trace, parity and Holder checks,',nonzero,'nonzero traces')
PY
```

```text
2248 CAR, glued trace, parity and Holder checks, 160 nonzero traces
```

The second calculation allows the child location to vary over every relative translation of the given parent band. It tests hop range two and collar three. The finite branching numbers check the combinatorial constant. The asymptotic choice of $M$ is made in §2 above.

```sh
python3 -I -B - <<'PY'
from fractions import Fraction as F
count = 0
def check(v):
    global count
    assert v
    count += 1
for M in (2,4,8,16):
    for H in (1,M,M*M):
        W = M*H
        L = 8*W+17
        for extra in (0,1,8*L-1):
            N = 8*L+extra
            for d in (H+1,W):
                R = 2*d+3
                offsets = {(v-i*L)%N for i in range(8) for v in range(-R-W+1,R+1)}
                check(len(offsets) == 8*(2*R+W))
                check(F(len(offsets),N) <= F((M+10)*d,L))
            R = 2*H+3
            families = {}
            for i in range(8):
                for j in range(M):
                    for v in range(-R-H+1,R+1):
                        t = (i*L+j*H+v)%N
                        families.setdefault(t,set()).add((i,j))
            for hits in families.values():
                check(len({i for i,j in hits}) == 1)
                check(len(hits) <= 12)
            worst = max(map(len,families.values()))
            check(M*F(worst,M) <= 12)
def split(d,depth):
    if d<=1 or not depth:
        return [d]
    return split(d//2,depth-1)+split((d+1)//2,depth-1)
for b in range(1,8):
    for d in range(1,400):
        q = split(d,b)
        check(len(q)<=2**b and sum(q)==d)
        check(max(q)==(d+2**b-1)//(2**b))
e = F(1,1760)
ell = F(1,2)+e
check((1+e)/2-ell == -F(1,3520))
check(4*ell-F(221,220)-1 == -F(1,440))
check(4*ell-10 == -8+F(1,440))
print(count,'adaptive band, split and exponent checks')
PY
```

```text
323433 adaptive band, split and exponent checks
```

The last calculation enumerates exact arc laws in doubled coordinates modulo $2N$. Integer translation reduces the state to left endpoint parity and doubled length. Both mirrors, both fair sides, integer and half-integer test centers and the product over four independent axes are included.

```sh
python3 -I -B - <<'PY'
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
count = 0
def check(v):
    global count
    assert v
    count += 1
for N in (19,20,33,34,63,64,95,96):
    @lru_cache(None)
    def move(a,d):
        out = Counter()
        for x in range(1,2*N,2):
            for p in (x,x+N):
                def fold(u):
                    w = (u-p)%(2*N)
                    return min(w,2*N-w)
                lo = min(fold(a),fold(a+d))
                hi = max(fold(a),fold(a+d))
                if (p-a)%(2*N) <= d:
                    lo = 0
                if (p+N-a)%(2*N) <= d:
                    hi = N
                vals = {fold(t) for t in range(a,a+d+1)}
                check(vals == set(range(lo,hi+1)))
                check(hi-lo <= min(d,N))
                out[((p+lo)%2,hi-lo)] += 1
        check(sum(out.values()) == 2*N)
        return out
    for L in (1,2,4,7):
        s = (N+L-1)//L
        law = Counter({(0,2*N):1})
        den = 1
        for j in range(s):
            nxt = Counter()
            for arc,w in law.items():
                for end,c in move(*arc).items():
                    nxt[end] += w*c
            den *= 2*N
            check(sum(nxt.values()) == den)
            z = F(sum(d*w for (a,d),w in nxt.items()),2*den)
            if j:
                check(old-z >= max(old-8,0)**2/(16*N))
            else:
                check(z == F(N,2))
            old,law = z,nxt
        check(z <= 8+F(32*N,s) <= 8+32*L)
        for center in (0,1):
            for r in (0,1,2*L):
                hits = 0
                for (a,d),weight in law.items():
                    hits += weight*sum((center+r-a-2*t)%(2*N) <= d+2*r
                                       for t in range(N))
                prob = F(hits,N*den)
                check(prob <= (z+r+1)/N)
                check(prob**4 <= F((9+34*L)**4,N**4))
    move.cache_clear()
print(count,'fold, mean-length and footprint checks')
PY
```

```text
149553 fold, mean-length and footprint checks
```

The 475,234 independent assertions give 1,032,227 with the six pinned scripts. The finite calculations test the algebra and counting. The signed bound uses the cited analytic inputs. It gives no inverse or restoration estimate and does not by itself establish physical decay or complete C14 or C18.

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI reviewer under Li Botao, 13 December 2026, Los Angeles.
