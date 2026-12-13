# Independent technical review of the Wilson box sign test

[Issue 270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), `november-majorana-source-pressure-20261201`, Wilson–Majorana C14 and C18 at the B08 interface. Human operator Li Botao. Proof and submitted checker by OpenAI Codex GPT-6 `/root`. Distinct internal AI reviewer OpenAI Codex GPT-6 `/root/overlap_review`, 13 December 2026, Los Angeles.

**Accepted (1)–(4) and the reflected-cell implication.** No blocking, major or minor issue found. For (2) the ordinary-face bound remains in force in addition to (1). The gap holds through flat scalar seam interpolations. Pfaffian positivity is asserted at real seams.

## Immutable inputs

| Revision | Commit | Tree |
|---|---|---|
| Index source revision | `154e3f550b563977d207c7684456a7356dab35a7` | `44bb3c1cf46a4c908381f84f544d70c63be78f48` |
| Input main and sole direct parent | `2e304602a1040db9a389b5f5fcf8d2ed04d8318c` | `21b97b40bb5724703dc405642d5b6e9baef0725e` |
| Wilson box sign | `c0fc4b52b0a2fe0dc9dd9f96ceee3322365ccecc` | `987f7da824c4ab2e6c80654699d693ab422ae9a7` |

Only the first two files below were added. All suppliers agree with the sole parent. The first three local citations give blob IDs. The center-index citation gives a commit ID. Its proof and checker are identical there and at the reviewed commit. Paths are relative to `n1/research/november_majorana_transfer_20261201`.

| File | Git blob | SHA-256 |
|---|---|---|
| `wilson_box_sign_dec13.md` | `2a9039c1a74803ad85dbca484d41594b2b2089b9` | `37702f15d40b46b28ca8ed3d96d4dcf14291e9d25ed43390bc51f44a94745dd9` |
| `check_wilson_box_sign_dec13.py` | `3da832731d9395934c67630479e95916b78bfe45` | `dfe68d08673a1e96ba4ba189ed38b208d6f113c429f5283c4c832bd2d1af1c7e` |
| `wilson_onsite_gap_dec13.md` | `89c53902ee31f6907ab494645780a8e091989663` | `0d7b967ea4b2038a943eda158413b5214ca4af739a2bd5ff16f61bec3463a4ea` |
| `check_wilson_onsite_gap_dec13.py` | `6770d9af8139942348674bf6497580fe575661d7` | `2b65972ff0b0045a2c3a578a9f4c4e682b79da1a0832b61766089b82d28e6fb5` |
| `wilson_residual_local_rows_dec13.md` | `ed33a822c6568f28a0dab68df37631abf69d9868` | `bfedd9066c10b90320300cfb5dbbb797fa0002bfb3f735098f09a05efc5216af` |
| `check_wilson_residual_local_rows_dec13.py` | `53268963ea038b944e54d92399f1dae2137d144f` | `2a46849473bd658de35665fd531c9e2cda80f3645b6c2d914547019a23afbeb5` |
| `wilson_restricted_sign_dec12.md` | `14f86db51fda6831c02d9430ae7229d6d4124eb2` | `17f9bc63989d814890a32929ba13d7dab12f6288d50309efd6ae4222cc6f283a` |
| `check_wilson_restricted_sign_dec12.py` | `93f42f397d51013e041abff185ec872e9aae240e` | `d894d9f68d8146cdb9f4c93fce672fa33b11e201967b01ca33c78d6438ca300a` |
| `../overlap_adjoint_20261205/nonabelian_center_index.md` | `2d17682fdcb527df320e3797973cdd1b4a13802c` | `f9006f4364c8042322b34c7e2c1625b6094b1d622faf66d7c3068d61c013cdde` |
| `../overlap_adjoint_20261205/check_nonabelian_center_index.py` | `f85821c92d8475e4d3e5d684a3b752b05afcedad` | `ce2c5acb2bd3ba0fac404bb3d77acdc71fafec5a4aa2689f2cdc93483b113e02` |
| `adjoint_full_operator_audit.md` | `e0df2c4aea51bad1a8258f4d1d01f2cfa63d50e8` | `f3f3083e3c1dae7fdd2c97caa3fbded1a2df86d9d7e702b6ff6883f947bafa03` |
| `adjoint_full_operator_sources.json` | `b51853f63237ff5ad1f473e70d707ef04554cc34` | `518cadf7bc967fab0662dc79e7fab6f2ba6f2deef2b59ba6268f3ffb75e3dd96` |
| `../overlap_adjoint_20261205/quantitative_normalization.md` | `1c0b440b9dcc571ae4941fc828af3ff8a3554c9d` | `cda0a113fefa2af668108ba4b8bef181db24f0164b7d3d79c4b8e750eb23d45e` |
| `../overlap_adjoint_20261205/gauge_weight.md` | `b48862a87ad76d1e70707bb647f582671a73238f` | `a9a6ae89ee618ed675866a1e5916a867cd9c7c1aa22da1280ae411bb007a191b` |
| `../overlap_adjoint_20261205/smooth_index_bridge.md` | `c8f58df9632f992f9c1404a3302be2ca14ce7ca6` | `57af2d8665ad13c0989cc00863daccf9350efebdf69249dc82f0584e9f123948` |

I retrieved [`YM/CF/Operator/Gap.lean`, lines 21–48 and 128–216](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Operator/Gap.lean#L21-L216) at donor commit `986dd35e0c0c930b90b0cd5886fb066ff7126be0`. The 12,286 bytes in 236 lines give blob `db71bd3e8cf38dc64154e75552717e434acbc64d` and SHA-256 `397fe604231ed98f14f6488d466c8da8873d7b785066deab1ac07119af6d48e2`. The Git blob digest recomputed from the bytes agrees with the donor and the local manifest. I used the WilsonFrame polynomial and algebra and checked the finite-matrix implications independently. No Lean build was run.

## 1. Internal lines and counting norms

For the unit spin-color column $z$ on the even $N^4$ torus set $h(x)=|z(x)|$. Each forward adjoint shift $T_\mu$ includes the scalar seam and is unitary. Write $K=\operatorname{Re}D_W(0)$ for the Hermitian real part. Then

$$
 2\langle z,Kz\rangle
 =\sum_{\mu\ {\rm axes}}\langle z,(1-T_\mu)^\dagger(1-T_\mu)z\rangle
 =\sum_{\mu\ {\rm axes}}\|(1-T_\mu)z\|_2^2 .
$$

On an $L$-site line in box $B$, telescope the difference between $h^3$ at a point and at an arbitrary second point, then average the latter point. The resulting upper bound $F_\mu$ is the average of $h^3$ plus its total absolute internal difference on the line. It is independent of coordinate $\mu$. After multiplying the four bounds to powers $1/3$, sum one coordinate at a time. Its own factor is independent of that coordinate and Hölder with exponents $3,3,3$ replaces the other three underlying functions by their sums. Each function retains independence of its own coordinate after previous summations. Thus

$$
 \|h\|_{4,B}^4\le
 \prod_{\mu\ {\rm axes}}
   \left(\sum_{x_{\ne\mu}\ {\rm lines\ in}\ B} F_\mu\right)^{1/3}.
$$

For nonnegative endpoint values $p,q$, $p^2+pq+q^2\le3(p^2+q^2)/2$. Along internal edges of one axis,

$$
 \sum_{{\rm internal\ edges}}(p^2+q^2)^2
 \le2\sum_{{\rm internal\ edges}}(p^4+q^4)\le4\|h\|_{4,B}^4 .
$$

By Cauchy–Schwarz applied separately to the averages and differences,

$$
 \sum_{x_{\ne\mu}\ {\rm lines\ in}\ B}F_\mu
 \le \|h\|_{4,B}^2
     (L^{-1}\|h\|_{2,B}+3\|\partial_\mu h\|_{2,B}),
$$

where $\partial_\mu$ uses internal forward differences only. Bound each difference norm by the square root of the sum of their squares. For nonzero $\|h\|_{4,B}$ divide out its power $8/3$ and raise to $3/4$. Squaring gives, also for a zero box,

$$
 \|h\|_{4,B}^2
 \le 2 L^{-2}\|h\|_{2,B}^2
   +18\sum_{\mu\ {\rm axes}}\|\partial_\mu h\|_{2,B}^2 .
$$

At each edge the reverse triangle inequality with the unitary link bounds the scalar difference by the covariant difference. Internal edges form a subset of the full list. Summing gives (3), $2L^{-2}+36\langle z,Kz\rangle$, without an extension of $h$ by zero or an extra boundary term.

## 2. Plaquette cost and mixed-axis identity

For axes $i\ne j$ choose signed shifts $S_i,S_j$ with directions $\pm1$. The fundamental face at output $x$ of $[S_i,S_j]$ has positive base obtained by subtracting each backward unit step from $x$. The common input $y$ adds the two signed steps to $x$. The input $x'$ of $U$ equals $x$ or differs by one signed step. Relative to either endpoint the base is a fixed translation by at most two in maximum distance. This translation is injective modulo $N$ for that orientation. Flat seam factors cancel between the two paths. The fundamental quaternion chord equals the fundamental operator norm distance to identity. For each color matrix the identity

$$
 U_f X U_f^\dagger-X=(U_f-1)X U_f^\dagger+X(U_f^\dagger-1)
$$

bounds the adjoint defect by $2|1-U_f|$. A spin unitary does not change the bound. The mixed summand costs at most $|1-U_f|(h(x')^2+h(y)^2)$.

For one endpoint in box $B$ the face bases lie in at most $3^4$ boxes, since $L\ge8$. In fact each translated interval meets at most two per axis. The squared sum on the other faces is therefore at most $81\delta^2$ by (1), with $\delta=10^{-6}$. Cauchy costs $9\delta\|h\|_{4,B}^2$ for this endpoint. Ordinary faces contribute at most $\rho_0$ per endpoint after summing boxes. Thus for each of these forms

$$
 |\langle Uz,G[S_i,S_j]z\rangle|
 \le2\rho_0+18\delta(2L^{-2}+36\langle z,Kz\rangle).
$$

Use $L_i=1-(T_i+T_i^\dagger)/2$, $D_i=(T_i-T_i^\dagger)/2$ and $X_i=L_i+\gamma_i D_i$ of the site-potential proof, with the original self-adjoint Clifford matrices $\gamma_i$. For $H_m=\mathrm{chir}\,D_W(m)$, $D_W(-1)=-1+\sum_{i\ {\rm axes}}X_i$. Since $X_i^\dagger X_i=X_i+X_i^\dagger=2L_i$,

$$
 H_{-1}^2=1+\sum_{i<j\ {\rm axis\ pairs}}(X_i^\dagger X_j+X_j^\dagger X_i).
$$

Writing $A=1-T_i$, $A^\dagger A=2L_i$ gives the exact expansion

$$
 \begin{aligned}
 X_i^\dagger X_j+X_j^\dagger X_i
 &= A^\dagger L_j A+
 \tfrac12(A^\dagger[A,L_j]+[A,L_j]^\dagger A)\\
 &\quad+\gamma_j[L_i,D_j]+\gamma_i[L_j,D_i]
                      -\gamma_i\gamma_j[D_i,D_j].
 \end{aligned}
$$

The first term is positive. The symmetrized term gives the real part of $\langle Az,[A,L_j]z\rangle$. The two terms of $Az$ cost two copies of the form bound since $[A,L_j]=[T_i,T_j+T_j^\dagger]/2$. Each remaining commutator has absolute coefficients summing to one. Six pairs cost $6(2+1+1+1)=30$ copies. Consequently

$$
 \|H_{-1}z\|^2
 \ge1-60\rho_0-1080\delta L^{-2}-19440\delta\langle z,Kz\rangle .
$$

For $L^{-2}\le u\le1/2592$ and $\rho_0\le u/4096$,

$$
 \frac{60}{4096}+\frac{1080}{10^6}<\frac1{32},\qquad
 \frac{19440}{10^6}<\frac1{32},
$$

which proves (4).

## 3. Gap, index and orientation

For $u\le v\le1$, if $\|D_W(-v)z\|<v/2$ then $|\langle z,Kz\rangle-v|<v/2$. By (4) and $H_{-1}=H_{-v}-(1-v)\mathrm{chir}$,

$$
 1-\frac{5v}{64}
 \le 1-\frac{u+\langle z,Kz\rangle}{32}
 \le\|H_{-1}z\|^2
 <(1-v/2)^2\le1-\frac{3v}{4},
$$

impossible for $v>0$. At mass $+v$ the real part is $K+v1\ge v1$ without a face bound. Continuation to large positive mass preserves the real Pfaffian sign there.

Every actual chord is bounded by $\max(1/(2592\cdot4096),10^{-6})<1/960$. The test ball of radius $1/960$ in the convolution of `gauge_weight.md` leaves the second argument at distance at most $1/480$ from identity. Both factors are strictly positive by `quantitative_normalization.md` §2. This verifies membership in the domain of the cited index theorem without changing the Wilson weight. For the lifted periodic $\mathrm{SU}(2)$ links with zero center background all six binary periods vanish. At the thermal seam that theorem gives

$$
 \nu=-\tfrac12\operatorname{Tr}\operatorname{sign}(H_{-1})
     =n_-(H_{-1})-6N^4\in4\mathbb Z .
$$

Here $n_-$ counts negative eigenvalues with complex multiplicity. In the cited argument the oriented real three-plane bundle has vanishing second Stiefel–Whitney class at this background, so its lift to $\mathrm{SU}(2)$ gives first Pontryagin number $-4$ times the second Chern number. Reversing the index convention preserves divisibility by four. I use the cited index theorem, including its smooth comparison input.

Flat scalar boundary phases keep $H_{-v}$ Hermitian, preserve commutator costs, and connect all sixteen real spin choices to the thermal one. Gap preservation first at mass $-1$ and then along the negative mass segment fixes the negative rank modulo four. This includes the stated thermal and all-antiperiodic seams. Intermediate nonreal phases are used only for Hermitian inertia.

At a real seam the original charge $C$ and $J=C\,\mathrm{chir}$ are invertible skew matrices. The identity $H_m^T J=JH_m$ makes distinct eigenspaces orthogonal for the skew pairing. Congruence to a unitary eigenbasis block-diagonalizes $J$ into invertible skew blocks on the eigenspaces. Every complex multiplicity $d_\lambda$ is even. The common congruence determinant cancels and gives

$$
 \frac{\operatorname{Pf}(JH_m)}{\operatorname{Pf}(J)}
 =\prod_{\lambda\ {\rm distinct\ eigenvalues}}\lambda^{d_\lambda/2},
 \qquad \frac{\operatorname{Pf}(C)}{\operatorname{Pf}(J)}=(-1)^{3N^4},
$$

the latter by taking the matrix in place of $H_m$ to be chirality. The negative exponent gives $(-1)^{6N^4}=1$. In the stated orientation,

$$
 \operatorname{sign}P_{-v}
 =\operatorname{sign}\frac{\operatorname{Pf}(-CD_W(-v))}{\operatorname{Pf}(C)}
 =(-1)^{(n_-(H_{-v})-6N^4)/2}=1 .
$$

This establishes (2). The sign inference would fail from a gap alone, since a negative-rank change by two would reverse the sign.

## 4. Reflected boundaries

On each axis of a periodic tiling by an even number of $L$-step cells, fold a vertex coordinate $x$ to $\min(x\bmod 2L,\,2L-(x\bmod 2L))$. A positive face uses unit intervals on its two spanning axes and points on the other two axes. Fold an interval by its endpoints and use the smaller folded endpoint for its label. On one closed cell each interval coordinate permutes $0,\ldots,L-1$ and each point coordinate permutes $0,\ldots,L$. This gives a bijection on the $L^2(L+1)^2$ faces per orientation. Adjacent cells assign the same transverse endpoint on a shared slice, also at a double intersection and the periodic seam.

Positive faces based in the half-open box are a subset of this closed-cell list. An interval beginning at the last site terminates on its own upper boundary. The two transverse coordinates each omit one endpoint of the closed-cell list. Hence within a single box no source face is counted twice. For other faces the sum of actual squared chords is at most the sum of the copied squared radii in the closed cell. Inversion and conjugation preserve the chord. The conclusion requires each actual face to obey its assigned bound and each ordinary face to obey the ordinary cap when applying (2). The field variables are free subject to these constraints, with one link value on each shared edge. No statistical independence of neighboring face constraints is asserted.

## 5. Replay

From the repository root in Bash, the following commands run the immutable blobs. The last pass counts the successful assertions in the index checker in memory, without counting the original run twice.

```sh
rev=c0fc4b52b0a2fe0dc9dd9f96ceee3322365ccecc
base=2e304602a1040db9a389b5f5fcf8d2ed04d8318c
sub=n1/research/november_majorana_transfer_20261201
idx=154e3f550b563977d207c7684456a7356dab35a7
set -eo pipefail
test "$(git show -s --format=%P "$rev")" = "$base"
git diff --check "$base" "$rev"
git diff --name-status "$base" "$rev"
for f in "$sub"/check_wilson_{box_sign,onsite_gap,residual_local_rows}_dec13.py "$sub"/check_wilson_restricted_sign_dec12.py n1/research/overlap_adjoint_20261205/check_nonabelian_center_index.py; do
 git show "$rev:$f" | python3 -I -B -
done
git merge-base --is-ancestor "$idx" "$base"
python3 -I -B - "$rev" <<'PY'
import ast,sys,subprocess,contextlib,io
f = "n1/research/overlap_adjoint_20261205/check_nonabelian_center_index.py"
src = subprocess.check_output(['git','show',sys.argv[1]+':'+f])
class Count(ast.NodeTransformer):
    def visit_Assert(self,node):
        return [node,ast.copy_location(ast.parse("passed[0] += 1").body[0],node)]
g = {'__name__':'__main__','passed':[0]}
with contextlib.redirect_stdout(io.StringIO()):
    exec(compile(Count().visit(ast.parse(src)),f,'exec'),g)
print('Index checker successful assertions',g['passed'][0])
PY
```

```text
A	n1/research/november_majorana_transfer_20261201/check_wilson_box_sign_dec13.py
A	n1/research/november_majorana_transfer_20261201/wilson_box_sign_dec13.md
Wilson box sign: 14661 exact checks
208976 exact assertions
Wilson residual local rows: 15724 exact checks
{'unitary': 100, 'skew': 100, 'charge ratio': 100, 'inertia': 100, 'index': 10003, 'winding': 165, 'degree': 64, 'gap': 39, 'radius': 39, 'factor': 1209, 'log derivative': 13299}
Total 25218
24 directional orders, 6 orientations, donor gap and 12-round threshold: exact
16 center assignments on a noncommuting strip, mixed and transverse lifts: exact
Index checker successful assertions 509
```

The submitted checker counts $4092+1089+4+2048+6480+948=14661$ assertions on open lines, cubic differences, constants, mass bounds, translated bases and reflections. The four Wilson scripts total 264,579. With the 509 index assertions the total is 265,088.

## 6. Independent calculations

This test uses four-dimensional arrays including constant functions and boundary concentrations. Its first inequality clears the line averages and cubes the Hölder bound. The second squares the local energy inequality. It also checks closed and half-open face sets after folding all four coordinates together.

```sh
python3 -I -B - <<'PY'
from itertools import product,combinations
from math import prod
n = 0
def check(v):
    global n
    assert v
    n += 1
for L in (2,3,8,9):
    X = list(product(range(L),repeat=4))
    for choice in range(7):
        h = {x:[0,1,int(x == (0,)*4),int(max(x)==L-1),sum(x)%2,
                sum((j+1)*u*u for j,u in enumerate(x))%11,
                prod(1+u for u in x)%17][choice] for x in X}
        q = sum(t**4 for t in h.values())
        s = sum(t*t for t in h.values())
        F = []
        energy = 0
        for j in range(4):
            total = 0
            for y in product(range(L),repeat=3):
                a = [h[y[:j]+(t,)+y[j:]] for t in range(L)]
                total += sum(t**3 for t in a)
                total += L*sum(abs(u**3-v**3) for u,v in zip(a,a[1:]))
                energy += sum((u-v)**2 for u,v in zip(a,a[1:]))
            F.append(total)
        check(q**3*L**4 <= prod(F))
        check(q*L**4 <= (2*s+18*energy*L*L)**2)
print(n,"four-dimensional line and energy checks")
n = 0
for L in (3,8):
    def fold(t):
        u = t % (2*L)
        return min(u,2*L-u)
    for ij in combinations(range(4),2):
        source = set(product(*(range(L+int(i not in ij)) for i in range(4))))
        def label(x):
            return tuple(min(fold(v),fold(v+int(i in ij))) for i,v in enumerate(x))
        for bits in product([0,1],repeat=4):
            aligned = True
            closed,opened = set(),set()
            for x in source:
                a = tuple(L*b+t for b,t in zip(bits,x))
                b = tuple((L-1+int(i not in ij)-t) if bits[i] else t
                          for i,t in enumerate(x))
                c = label(a)
                aligned &= (b == c)
                closed.add(c)
                if max(x)<L:
                    opened.add(b)
            check(aligned and closed == source)
            check(len(opened)==L**4 and opened <= closed)
            check(sum(1+sum(t*t for t in x) for x in opened)
                  <= sum(1+sum(t*t for t in x) for x in source))
        for i in set(range(4))-set(ij):
            for j in (0,L):
                check(fold(j-1)==fold(j+1))
print(n,"closed and half-open reflection checks")
PY
```

```text
56 four-dimensional line and energy checks
624 closed and half-open reflection checks
```

For the next test the shifts are small noncommuting orthogonal color matrices multiplied by seam scalars. This is a twelve-coordinate algebraic model. It checks the individual mixed terms and their sum, all sixteen real endpoint sign choices and two complex twists. Skew elimination computes Pfaffians and Hermitian elimination counts negative pivots. The two complex cases test the limits of charge skew symmetry.

```sh
python3 -I -B - <<'PY'
import sympy as s
from itertools import product,combinations
n = 0
def check(v):
    global n
    assert v
    n += 1
def pf(A):
    out = 1
    while A.rows:
        j = next(j for j in range(1,A.cols) if A[0,j])
        if j != 1:
            A = A.as_mutable()
            A.row_swap(1,j)
            A.col_swap(1,j)
            out = -out
        u,v = A[0,2:],A[1,2:]
        out *= A[0,1]
        A = (A[2:,2:]+(v.T*u-u.T*v)/A[0,1]).expand()
    return out
def negative(A):
    k = 0
    while A.rows:
        a = A[0,0]
        assert a.is_real and a != 0
        k += int(bool(a<0))
        A = (A[1:,1:]-A[1:,0]*A[0,1:]/a).expand()
    return k
def comm(A,B):
    return A*B-B*A
kron = s.kronecker_product
I,E = s.I,s.eye(12)
Z = s.zeros(2)
J = s.Matrix([[0,1],[-1,0]])
chi = kron(s.diag(1,1,-1,-1),s.eye(3))
C = -kron(s.diag(J,J),s.eye(3))*chi
gamma = []
for B in [s.eye(2),s.Matrix([[0,I],[I,0]]),J,s.diag(I,-I)]:
    gamma.append(kron(Z.row_join(B).col_join(B.H.row_join(Z)),s.eye(3)))
for a in gamma:
    check(a == a.H and a*a == E and a.T*C == -C*a)
    check(a*chi == -chi*a)
for a,b in combinations(gamma,2):
    check(a*b == -b*a)
def rotation(i,j):
    A = s.eye(3)
    x = s.Rational(1,10000)
    A[i,i] = A[j,j] = (1-x*x)/(1+x*x)
    A[i,j],A[j,i] = 2*x/(1+x*x),-2*x/(1+x*x)
    return kron(s.eye(4),A)
U = [rotation(i,j) for i,j in [(0,1),(1,2),(2,0),(1,0)]]
check(U[0]*U[1] != U[1]*U[0])
real = list(product([-1,1],repeat=4))
for signs in real+[(I,1,-1,1),((3+4*I)/5,1,1,1)]:
    T = [c*A for c,A in zip(signs,U)]
    L = [E-(A+A.H)/2 for A in T]
    D = [(A-A.H)/2 for A in T]
    X = [a+g*b for a,b,g in zip(L,D,gamma)]
    H = chi*(sum(X,s.zeros(12))-E)
    check(H == H.H)
    for i in range(4):
        check((X[i].H*X[i]-2*L[i]).expand() == s.zeros(12))
    total = E
    for i,j in combinations(range(4),2):
        A = E-T[i]
        Y = A.H*comm(A,L[j])
        pair = A.H*L[j]*A+(Y+Y.H)/2
        pair += gamma[j]*comm(L[i],D[j])+gamma[i]*comm(L[j],D[i])
        pair -= gamma[i]*gamma[j]*comm(D[i],D[j])
        check((pair-X[i].H*X[j]-X[j].H*X[i]).expand() == s.zeros(12))
        total += pair
    check((H*H-total).expand() == s.zeros(12))
    if signs not in real:
        check((C*chi*H).T != -C*chi*H)
        continue
    for m in [-1,-s.Rational(1,2592),s.Rational(1,2592)]:
        W = H+(m+1)*chi
        A = -C*chi*W
        check(A.T == -A)
        rank = negative(W)
        check(rank == 6)
        check(s.sign(s.expand(pf(A)/pf(C))) == (-1)**((rank-6)//2) == 1)
print(n,"Clifford, commutator, inertia and Pfaffian checks")
PY
```

```text
377 Clifford, commutator, inertia and Pfaffian checks
```

The 1,057 independent assertions give 266,145 with the five pinned scripts. The analytic argument covers physical lattices. These tests supply no probability estimate for (1). Positivity of the unrestricted negative-mass integral, control outside the stated hypotheses, and full physical C14 and C18 do not follow from this fieldwise result.

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI reviewer under Li Botao, 13 December 2026, Los Angeles.
