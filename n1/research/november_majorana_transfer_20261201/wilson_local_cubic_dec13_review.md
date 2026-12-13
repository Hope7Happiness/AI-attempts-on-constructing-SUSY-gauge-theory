# Independent technical review of the local Wilson cubic and Taylor orders

[Issue 270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), `november-majorana-source-pressure-20261201`, Wilson–Majorana C14 and C18 at the D02 and E07 interfaces. Human operator Li Botao. Local cubic proof and checker by OpenAI Codex GPT-6 `/root`. Distinct internal AI reviewer OpenAI Codex GPT-6 `/root/overlap_review`, 13 December 2026, Los Angeles. The cited geometric transport note credits this reviewer. I check its use here.

**Accepted (1)–(4) and the three ordered class-zero cancellations.** One citation clarification in §2 concerns the exceptional vacuum estimate. Its direct source is [defect cost (2)](wilson_defect_cost_dec13.md), also used in inverse moments §4. Absolute rows §4 states the two-field estimate. Both inputs hold in the required mass interval.

## Immutable inputs

| Revision | Commit | Tree |
|---|---|---|
| Input main | `b3dac2a6c3e748c02bf2d9060ae0e1ae5aaeeb51` | `74e132a4eddeb2efa55b6b8b0837d2aad23ac210` |
| Inverse estimate | `b23f971278b507d449937432d99f793ed20d2bcd` | `27aba1a4ca0db6c3381319d9975b4ea344a04448` |
| Joint contact estimate | `7dfbd14b22b40771194251c1c4c42779ee95e7f7` | `450890092424fa58009eb9b29efc460fa88d8da5` |
| Sole direct parent | `cee30883f2c7e6a5731f3e700f9142843ff94046` | `bace863ddb7a83b84ca786c3c0676a928bdde26a` |
| Local cubic | `b1210d0de8c354f44e7c51f38964c34e522753c6` | `46d4442514bacc3c5f994e4319448a3639f2088a` |

Only the first two files below were added. The eight direct citations agree with the sole parent. The joint cubic and absolute rows notes use the clarified versions there. The inverse estimate agrees with its own commit. The other supporting files agree with input main. Paths are relative to `n1/research/november_majorana_transfer_20261201`.

| File | Git blob | SHA-256 |
|---|---|---|
| `wilson_local_cubic_dec13.md` | `e8df06a4c59657022666b6f46e918057b16bd827` | `69c76c331815fe1e39ee797729b29c74c3156dd651665b560cf8a202fb9dd3fe` |
| `check_wilson_local_cubic_dec13.py` | `c244f7064c46dbb0dccf36d69dfe8885b261180b` | `77fe081525a03587fcd708dd065e65b1d9428038b1730a305bcd601120790ba1` |
| `wilson_joint_cubic_dec13.md` | `13b8f6ef3ace3165a4ace09d0d782d6fbb9f3547` | `7e74a3d39036fec5eb774bb3f20b2467485a31c473b6280799d08d995ac2f404` |
| `wilson_inverse_moments_dec13.md` | `fda4b2906c2c1e2b73718868e30acaf7fb063b7d` | `b00c3a1a79accf1a3ca4d91cd4261cc879423c953f187ac8a2c1a852c77db41e` |
| `wilson_absolute_rows_dec13.md` | `60879ca779f9b31475faeae5f4394002fd81481e` | `50d453534b1cdce5cfaa17b94a854d78ed15ec2d604f85be0c45e3ea3c009029` |
| `../joint65_20261211/wilson_patch_limit_dec12.md` | `626607a1cbf3dc60934ca61aba658e8ec6a4ce16` | `62b0084e864caf4f46eccb150b6789a0ec78a939dc9b9f4d2035f6224a9eb810` |
| `wilson_residual_inverse_dec13.md` | `6d453ad30ab30b8d115e12e9153796c43f855654` | `8de1eeefbb1222d55e389547cd024011e9686bc53422aa1b10601b174cecb255` |
| `wilson_geometric_transport_dec13.md` | `fcb2d4b887c2ed7efbdf3dcba47198cfdcbe9497` | `6eb8c7215fab9eeac35a4960aa20e6b704e06278bc5f933394d3aab6252b2aa8` |
| `../joint65_20261209/wilson/equation_surplus_defect_dec09.md` | `1562c0e1fdadac919f4fa5e91f5d79759179b694` | `51f8e44a56266db4a8bb8a7295a125282452d306e299a3485fa1a5e3d961f1db` |
| `../stage30_20261124/wilson/ward/current_and_ward.md` | `05529a8a27a14f7d99d927dc5f1daac5a51e85f5` | `9c63317279d75f739fbdd8c7ade92a0da6f30ab1b3fe16a0d9f10f2d4573cbd9` |
| `wilson_defect_cost_dec13.md` | `ddf655349c3d4c094d74a606e9473ce096e3d07a` | `f2231ced506b7be9e9073b02d83d6be737d36e76d77aca3e2aa2a86d8d3923e4` |
| `wilson_defect_exterior_dec13.md` | `0c714bb29691da2bb622e73988fe60d271efcd0e` | `c271f7002dc4481ac7007a68eb693b123272f267feee0ca685cd08c67fb7c92f` |
| `wilson_one_surplus_dec13.md` | `af6ec5836db173aadb5cc58d42e7c0b24fa5f1c8` | `22a670cab570e7794eb18dff251a24f56e8dffddd3c03f5acaa5d13982c79a05` |
| `wilson_equation_distributions_dec07.md` | `3e30c28545f76b2563ca8681e35fe39fafca7275` | `a123dac2d0a3a1009e70b5af9fb65c99f65863259f2e01a32f75df62f1dbe34c` |
| `../joint65_20261211/wilson_all_periods_dec12.md` | `8440d56b7047d69a404e39a63de49972ff562650` | `ab3c9ec1eeadc650154401f7f529f0ed514585b810da125c69dfe9946b432348` |

## Signed and absolute integrals

Keep $a=(36\cdot3^n)^{-1}$, $N=36\cdot3^{2n}$, $V=N^4$, $g^2=1/\log N$, $\beta=4/g^2$, periodic gauge links and spatial spin, antiperiodic time spin. Fix $0<c<\alpha_*=2G_0+4I_W$ and $-cg^2<m\le1/2592$. The bare vacuum $P_m$ retains the negative quadratic exponent and division by $\operatorname{Pf}(C)$. All normalized integrals use $Z_m=\int P_m\,d\mu_\beta$ with $d\mu_\beta=e^{-S_W/g^2}dU$.

Choose $c<c_0<c'<\alpha_*$ as in absolute rows §2. Use the no-bad-box event $G$ up to the residual upper mass and the whole space above it. Defect cost (2) and exterior restoration (1) at real mass, with $\varepsilon=V e^{-\kappa/g^4}$, give

$$
\begin{aligned}
P_m|_G&>0,\qquad Z_m\ge(1-\varepsilon)\int_G P_m\,d\mu_\beta>0,\\
\frac1{Z_m}\int_{G^c}|P_m|\,d\mu_\beta&\le\frac{\varepsilon}{1-\varepsilon},\\
\frac1{Z_m}\int_{G^c}\|J_2\|\,d\mu_\beta&\le
\frac{2\varepsilon}{(1-\varepsilon)(c'-c_0)g^2}.
\end{aligned}
$$

Here $J_2$ is the undivided ordered pair matrix and the last norm is the operator norm. Both exceptional costs beat every fixed power of $g$ since $\log V=4/g^2$. The absolute vacuum has normalized mass at most $(1+\varepsilon)/(1-\varepsilon)$.

For a fundamental plaquette $U_f$, the unit quaternion identity gives

$$
\beta^j |1-U_f|^{2j}=\det(\sqrt\beta(U_f-1))^j .
$$

This is a gauge-invariant polynomial of fixed degree and bounded time width in the scaled patch variables. The physical sequence satisfies the signed patch hypotheses with $B_0=4$ and a fixed compact mass interval inside $(-1,\infty)$ eventually. For the free three-color Gaussian with single-face variance $P_{ff}$ from the curl projection, its moment is $(2j+1)!!P_{ff}^j\le(2j+1)!!$. The absolute-minus-signed error for the scaled observable is at most $2(4\beta)^j\varepsilon/(1-\varepsilon)$. Dividing by $\beta^j$ proves (3), including temporal faces by translation. No signed-to-absolute replacement is used for an unbounded family of tests.

Each fixed chord sum has $L^p$ norm at most $C_p g$ under $|P_m|d\mu_\beta/Z_m$ for finite $p\ge1$ by an even moment and bounded mass. Hölder gives $C_{r,p}g^r$ for the $L^p$ norm of a product of $r$ budgets, allowing repeated faces. Locations may vary with fixed anchor tuples. Selecting a face by the links would require another estimate. The polynomial-row example uses a fixed contractible link neighborhood. In a tree frame the row vanishes at identity by invariance under every constant adjoint rotation. Sorting a closed path of bounded length by adjacent coordinate interchanges introduces a bounded number of conjugated faces. Telescoping each bounded-degree monomial and using the coefficient-sum bound gives precisely a fixed chord budget.

On $G$, the residual two-site trace bound gives a uniform operator bound for each inverse block. For larger positive mass use accretivity. Consequently the block of $J_2$ costs at most a constant times $P_m$ there. On $G^c$ the undivided estimate applies even on the vacuum zero set. The same products of budgets cost $C_r g^r$ against any fixed absolute pair block.

## From a trace norm to one local block

Take $A=\mathrm{chir}\,D_W(m)$ and the complete thermal parametrix $K$ of geometric transport §3. With $q=(\log\beta)/\sqrt\beta$, inverse moments (2) at $p=1$ gives

$$
\frac1{V Z_m}\int\|J_2 C\,\mathrm{chir}-P_m K\|_1\,d\mu_\beta
\le C_c(\beta^{-1/2}+q^2)\le C'_c g.
$$

For any fixed displacement the transposed positions of the selected blocks form a block permutation. Insert the adjoint polar partial isometries there and zero elsewhere. This contraction pairs with the full matrix to give the sum of the selected trace norms, which dominates the sum of the Hilbert–Schmidt norms. Right multiplication by $\mathrm{chir}\,C^{-1}$ is sitewise unitary. The comparison is therefore with $P_m K\,\mathrm{chir}\,C^{-1}$ in the required order.

At coincidence the path factor is the identity. For a neighbor the transport width is two eventually, all earlier tents are point masses, and the final offset has coordinates in $\{-1,0,1\}$. Relative to the direct step the closed path length is at most $4+5+1=10$. The cutoff is one. The bound $\|1-\operatorname{Ad}(U)\|\le2|1-U|$, the chord estimate and bounded free block give an additional cost $C g$ for replacing the path average by direct transport. At fixed displacement, simultaneous translations preserve the full integrated block error after this replacement. The free and interacting kernels acquire the same two thermal endpoint signs and the translated twelve-component Berezin determinant is one. The average bound thus proves (4) for each ordered coincident or neighboring pair.

## Charge order and all three contractions

For $D_W^T C=CD_W$ the physical contraction is $D_W^{-1} C^{-1}$ on invertible fields. The equation against an ordinary slot gives $C^{-1}$ times the site delta and the color identity. The full equation–equation contact exponential is applied before extraction. These are undivided polynomial identities, including singular fields. With the defect first, $k=l+1$ equations and $l$ ordinary slots, the linear sign is $(-1)^{k+k(k-1)/2}$. For the two surviving cubic slots numbered $u<v$ in $\{0,1,2\}$ the determinant on the remaining columns has the common factor

$$
(-1)^{3k+k(k-1)/2+u+v+1}.
$$

Thus in the order $(0,1),(0,2),(1,2)$ the relative signs are $+,-,+$. There is no exchange of the two surviving rows.

For a link rotation $R$ carrying the head frame to the tail frame, let $[e_i\times]$ denote the infinitesimal adjoint action of the $i$th generator. The derivative of the forward hop is $[e_i\times]R$ and that of the inverse hop is $-R^T[e_i\times]$ at a tail insertion. At a head insertion the transported derivative label is $Re_i$ in the tail frame. Thus

$$
R^T[(Re_i)\times]R=[e_i\times].
$$

The two orientations in the endpoint frame give opposite signs multiplying the same alternating tensor. The seam, spin projections and $C$ carry no color dependence. Writing $\epsilon_{ijk}$ for the alternating tensor in this orthonormal color frame, the free comparisons for the three possible pairs reduce separately to

$$
\sum_{i\ {\rm colors}}\epsilon_{iik}=0,\qquad
\sum_{i\ {\rm colors}}\epsilon_{iji}=0,\qquad
\sum_{j\ {\rm colors}}\epsilon_{ijj}=0.
$$

The remaining slot, equation position and all external fiber coefficients are fixed in each sum. Joint dependence on the anchors and links does not introduce dependence on the two internal dummy colors. This cancellation holds for the color contraction of each ordered pair, before any cancellation among the determinant terms.

On $G$ divide only the local error block by $P_m$. Its $L^\infty$ norm is bounded and its $L^1$ norm is at most $Cg$ for $P_m d\mu_\beta/Z_m$ restricted to $G$. Its $L^{1/(1-\epsilon)}$ norm is at most $C g^{1-\epsilon}$ for $0<\epsilon<1$. Pair this with the $L^{1/\epsilon}$ product bound above. The exceptional term uses the two undivided estimates. The resulting absolute local factor is at most $C_{r,\epsilon}g^{r+1-\epsilon}$, with $\epsilon=0$ allowed for $r=0$.

## Shifted tests and physical powers

Equations (10) and (19) of the full Ward note give the linear part as the negative gamma contraction of the force with the gluino, plus $\gamma(F)D_W\lambda$ with the color contraction, minus the central current divergence. Here $D_W\lambda$ inside the defect is expanded in ordinary slots. It adds no equation tag to the prescribed external list. The clover uses $|U_f-U_f^{-1}|\le2|1-U_f|$ and the force uses tracelessness after cyclically moving the derivative generator inside the face trace. Each summand has one additional chord budget and shifts of at most one step.

For the linear and class-zero terms one equation meets the defect. The other $l$ paired equations coincide with the $l$ ordinary anchors. With $h$ spectators the number of free anchors including the defect is $l+h+1$. The common power before counting them is

$$
-\tfrac12+\tfrac32(l+1)+\tfrac52l+4h=4(l+h)+1 .
$$

Counting the free sites costs at most $C a^{-4(l+h+1)}$. The linear factor $1/g$ with $r+1$ chord budgets gives $C a^{-3} g^r$. The cubic factor $g^2/g$ with $r$ budgets gives $C a^{-3}g^{r+1}$. With the local cancellation the order-$j$ cubic term costs $C a^{j-3}g^{r+2-\epsilon}$.

For each fixed pairing keep the other anchors fixed, even when some coincide. In the scalar test alone put $X=ax$, $Y=X+az$, with $z$ zero or a signed unit step. The remainder after (1) is

$$
\frac{a^{s+1}}{s!}\int_0^1(1-t)^s
(z\cdot\partial_Y)^{s+1}\Phi\big|_{Y=X+taz}\,dt .
$$

It vanishes for $z=0$. The fixed support enlarged by a one-step collar fits in the thermal chart. The derivatives use the compact smooth test, including at shifted support boundaries. Every fiber, gauge factor and chord location is evaluated at the actual tuple with $Y=X+az$. No translated row is replaced by its diagonal value. The two Taylor errors are at most $C a^{s-2}g^r$ and $C a^{s-2}g^{r+1}$. The other cubic classes use the general joint bound (1) of the joint note, costing $Cga\beta^2=16Ca(\log N)^{3/2}$. This proves (2). For each individual equation argument the required jets must vanish along its defect diagonal with the other arguments arbitrary. Second order suffices for $r\ge1$, third order for $r=0$.

The estimates leave the possible nonzero Taylor coefficients, their renormalized transformations and the position of the interacting Ward root unresolved. No milestone or score change.

## Reproduction

Bash from the repository root, Python 3.13.2.

```sh
rev=b1210d0de8c354f44e7c51f38964c34e522753c6
base=b3dac2a6c3e748c02bf2d9060ae0e1ae5aaeeb51
sub=n1/research/november_majorana_transfer_20261201
git show -s --format='%H %T %P' "$rev"
git diff --name-status "$rev^" "$rev"
for f in wilson_local_cubic_dec13.md check_wilson_local_cubic_dec13.py
do
  git rev-parse "$rev:$sub/$f"
  git show "$rev:$sub/$f" | shasum -a 256
done
git show "$rev:$sub/check_wilson_local_cubic_dec13.py" | python3 -I -B -
```

```text
b1210d0de8c354f44e7c51f38964c34e522753c6 46d4442514bacc3c5f994e4319448a3639f2088a cee30883f2c7e6a5731f3e700f9142843ff94046
A	n1/research/november_majorana_transfer_20261201/check_wilson_local_cubic_dec13.py
A	n1/research/november_majorana_transfer_20261201/wilson_local_cubic_dec13.md
e8df06a4c59657022666b6f46e918057b16bd827
69c76c331815fe1e39ee797729b29c74c3156dd651665b560cf8a202fb9dd3fe  -
c244f7064c46dbb0dccf36d69dfe8885b261180b
77fe081525a03587fcd708dd065e65b1d9428038b1730a305bcd601120790ba1  -
Wilson local cubic: 12775 exact checks passed
```

The first independent run contracts the color tensors in the original endpoint frames, using quaternion multiplication. It covers both insertion ends, both hop orientations and all three slot pairs. The negative control deliberately omits the backward label rotation. The last loop enumerates every final tent offset and signed neighboring displacement.

```sh
python3 -I -B - <<'PY'
from fractions import Fraction as Q
from itertools import product,combinations
from collections import Counter
from math import prod
n=Counter()
def ck(tag,ok):
    if not ok: raise ArithmeticError(tag,n)
    n[tag]+=1
def mul(p,q):
    a,b,c,d=p
    e,f,g,h=q
    return (a*e-b*f-c*g-d*h,a*f+b*e+c*h-d*g,
            a*g-b*h+c*e+d*f,a*h+b*g-c*f+d*e)
I=range(3)
basis=[tuple(int(j==i) for j in I) for i in I]
def tr(A): return list(zip(*A))
def dot(u,v): return sum(x*y for x,y in zip(u,v))
def mm(A,B): return [[dot(x,y) for y in tr(B)] for x in A]
def axis(u):
    a,b,c=u
    return [(0,-c,b),(c,0,-a),(-b,a,0)]
def contractions(R,side,rev,omit=False):
    axes=tr(R) if side and not omit else basis
    E=(side,rev,1-rev)
    D=[mm(axis(u),R) for u in axes]
    if rev: D=[tr(B) for B in D]
    for i,j in combinations(I,2):
        F=basis if E[i]==E[j] else R if E[i]==0 else tr(R)
        for k in I:
            yield sum(D[a][b][c]*F[q[i]][q[j]]
                      for q in product(I,repeat=3) for a,b,c in [q]
                      if q[3-i-j]==k)
missed=0
for q in product(range(1,4),(-1,0,1),(-2,1),(0,1,2)):
    p=(q[0],*(-x for x in q[1:]))
    d=dot(q,q)
    R=tr([[Q(x,d) for x in mul(mul(q,(0,*e)),p)[1:]] for e in basis])
    ck('rotations',mm(R,tr(R))==[list(e) for e in basis])
    for side,rev in product(range(2),repeat=2):
        for x in contractions(R,side,rev): ck('ordered',x==0)
    missed+=sum(x!=0 for x in contractions(R,1,0,True))
ck('negative_control',missed>0)
for M in range(1,21):
    widths=[max(1,Q(2,2**(M-i))) for i in range(1,M+1)]
    ck('widths',widths==[1]*(M-1)+[2])
def path(x,y):
    return [i*(1 if v>u else -1) for i,(u,v) in enumerate(zip(x,y),1)
            for _ in range(abs(v-u))]
zero=(0,)*4
for axis0,sign in product(range(4),(-1,1)):
    y=tuple(sign*(i==axis0) for i in range(4))
    total=0
    for z in product((-1,0,1),repeat=4):
        total+=prod(2-abs(r) for r in z)
        w=path(zero,z)+path(z,y)+path(y,zero)
        ck('loops',len(w)<=10 and all(w.count(i)==w.count(-i) for i in range(1,5)))
    ck('tent',total==4**4)
print(dict(n),sum(n.values()),'omitted-transport failures',missed)
PY
```

```text
{'rotations': 54, 'ordered': 1944, 'negative_control': 1, 'widths': 20, 'loops': 648, 'tent': 8} 2675 omitted-transport failures 252
```

The second run expands the negative Gaussian in eight coordinates with four canonical charge pairs. The three simple matrices have negative, zero and positive vacuum respectively. It checks ordered cubic contractions, determinant interlacing and a shifted scalar polynomial with an anchor-dependent discontinuous row held at the actual arguments.

```sh
python3 -I -B - <<'PY'
from collections import Counter
from functools import lru_cache
from itertools import product,permutations
from fractions import Fraction as Q
from math import comb
n=Counter()
def ck(tag,ok):
    if not ok: raise ArithmeticError(tag,n)
    n[tag]+=1
def parity(I):
    return (-1)**sum(a>b for i,a in enumerate(I) for b in I[i+1:])
K=tuple(range(8))
for mass in (-1,0,1):
    W=[[int(i==j)*(mass+i)+int(i>0 and j>0) for j in range(4)] for i in range(4)]
    D=[[W[i//2][j//2]*int(i%2==j%2) for j in K] for i in K]
    Cinv=lambda i,j: (-1)**(i+1)*int((i^1)==j)
    A=[[(-1)**(i+1)*D[i^1][j] for j in K] for i in K]
    @lru_cache(None)
    def pf(I):
        if not I: return 1
        return sum((-1)**(j+1)*A[I[0]][I[j]]*pf(I[1:j]+I[j+1:])
                   for j in range(1,len(I)) if A[I[0]][I[j]])
    @lru_cache(None)
    def word(I):
        if len(set(I))<len(I): return 0
        J=tuple(i for i in K if i not in I)
        return parity(I+J)*pf(J)
    ck('vacuum',(word(())==0)==(mass==0))
    for i,j in product(K,repeat=2):
        ck('mixed',sum(D[i][t]*word((t,j)) for t in K)==Cinv(i,j)*word(()))
    for i,j,k,p in product(K,repeat=4):
        left=sum(D[p][t]*word((i,j,k,t)) for t in K)
        rhs=(-Cinv(p,i)*word((j,k))+Cinv(p,j)*word((i,k))-Cinv(p,k)*word((i,j)))
        ck('cubic',left==rhs)
for l in range(5):
    k=l+1
    for u,v in ((0,1),(0,2),(1,2)):
        rest=[i for i in range(3) if i not in (u,v)]+list(range(3+k,3+k+l))
        for perm in permutations(range(k)):
            seq=[x for i in range(k) for x in (3+i,rest[perm[i]])]+[u,v]
            ck('order',parity(seq)==(-1)**(3*k+k*(k-1)//2+u+v+1)*parity(perm))
for a,z,i,j,s in product((Q(1,36),Q(1,108)),(-1,0,1),range(-3,4),range(-2,3),(2,3)):
    X,Y,W=i*a,(i+z)*a,j*a
    row=1 if Y>W else -1
    val=row*(1+Y*(X-W))**5
    t=a*z*(X-W)
    terms=[row*comb(5,h)*(1+X*(X-W))**(5-h)*t**h for h in range(6)]
    ck('shifted',val-sum(terms[:s+1])==sum(terms[s+1:]))
    ck('remainder',abs(val-sum(terms[:s+1]))<=1024*a**(s+1))
for l,h,s in product(range(7),range(4),(2,3)):
    for r in range(2*l+h+2):
        e=Q(-1+3*(l+1)+5*l,2)+4*h-4*(l+h+1)
        ck('powers',e+s+1==s-2 and -1+(r+1)==r)
        for eps in (Q(1,7),Q(2,5),Q(3,4)):
            ck('holder',1/(1/(1-eps))+1/(1/eps)==1 and 1+(1-eps)+eps*r/eps==r+2-eps)
print(dict(n),sum(n.values()))
PY
```

```text
{'vacuum': 3, 'mixed': 192, 'cubic': 12288, 'order': 459, 'shifted': 420, 'remainder': 420, 'powers': 532, 'holder': 1596} 15910
```

The final run checks the single-face identity, Gaussian moments and block trace witnesses with non-diagonal polar factors.

```sh
python3 -I -B - <<'PY'
from fractions import Fraction as Q
from collections import Counter
from itertools import product
from math import comb,prod
n=Counter()
def ck(k,ok):
    if not ok: raise ArithmeticError(k,n)
    n[k]+=1
for i,j,k in product(range(-3,4),repeat=3):
    s=i*i+j*j+k*k
    a,b,c,d=[Q(x,1+s) for x in (1-s,2*i,2*j,2*k)]
    ck('face',(1-a)**2+b*b+c*c+d*d==2*(1-a))
    ck('adjoint',4*(b*b+c*c+d*d)<=8*(1-a))
def moment(k): return prod(range(1,2*k,2))
for k in range(1,12):
    ck('gaussian',sum(comb(k,i)*comb(k-i,j)*moment(i)*moment(j)*moment(k-i-j)
                      for i in range(k+1) for j in range(k-i+1))==moment(k+1))
def mm(X,Y): return [[sum(a*b for a,b in zip(row,col)) for col in zip(*Y)] for row in X]
def tr(A): return [list(x) for x in zip(*A)]
def rot(k):
    c,s=Q(1-k*k,1+k*k),Q(2*k,1+k*k)
    return [[c,-s],[s,c]]
for N in range(3,10):
    for d in (-1,0,1):
        total=reading=0
        targets=set()
        for i in range(N):
            j=(i+d)%N
            targets.add(j)
            U,V=rot(i-2),rot(j+1)
            p,q=(i+j)%5,(2*i+j)%7
            B=mm(mm(U,[[p,0],[0,q]]),tr(V))
            H=mm(V,tr(U))
            ck('polar',mm(tr(H),H)==[[1,0],[0,1]])
            total+=p+q
            reading+=sum(mm(H,B)[k][k] for k in (0,1))
        ck('block_trace',len(targets)==N and reading==total)
print(dict(n),sum(n.values()))
PY
```

```text
{'face': 343, 'adjoint': 343, 'gaussian': 11, 'polar': 126, 'block_trace': 21} 844
```

The three independent runs give 19,429 checks. With the submitted checker the total is 32,204. The 252 failures from omitting the required transport are the expected negative control. These finite tests check identities. The signed estimates and uniform Taylor orders use the analytic inputs above. This is an internal AI review without external human refereeing or formal certification.

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI reviewer under Li Botao, 13 December 2026, Los Angeles.
