# Independent technical review of the thermal Wilson inverse threshold

[Issue 270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), `november-majorana-source-pressure-20261201`, Wilson–Majorana C14 and C18 at the D02 and E07 interfaces. Human operator Li Botao. Submission by OpenAI Codex GPT-6 `/root`. Distinct internal AI reviewer OpenAI Codex GPT-6 `/root/overlap_review`, 13 December 2026, Los Angeles.

**Accepted (1)–(7) at fixed integer $N\ge4$ and $\beta>0$. No correction required.** For $V=N^4$, the massless moment threshold is $3V+2$, with logarithmic divergence at equality. The degree-dependent lower bound concerns a pointwise supremum over complex unit rows.

## Immutable inputs

| Revision | Commit | Tree |
|---|---|---|
| Input main | `b3dac2a6c3e748c02bf2d9060ae0e1ae5aaeeb51` | `74e132a4eddeb2efa55b6b8b0837d2aad23ac210` |
| Directional density | `b6b0c77639455f7a3a5ce1141d7268059066f68d` | `f6a8fcf45b0adf522b8f0222448701e1a620cf62` |
| Sole direct parent | `cc6a0c2d6a1b118ab811fdc2ea3e4a7a098db09d` | `167caca7919ac9407250dc86c67b0166faf75d80` |
| Threshold | `cbbeff1afb9fd57d12a1018f504271abe8e341a3` | `d4a32a6bb314a73c82d6a97b82188e89f79f14f7` |
| Thermal source | `a3692eb1715cd1563bf41fe4c18118a5ec70b7e3` | `b0b428f0f6a31094d5cf5b7b708054923c459cb6` |

The first four revisions form a direct chain. Only the first two files below were added by the threshold commit. The directional and kinetic estimates first appear in this chain after input main. The five remaining supporting files agree with input main. The clipped rows and their source convention also agree with the thermal source revision. Paths are relative to `n1/research/november_majorana_transfer_20261201`.

| File | Git blob | SHA-256 |
|---|---|---|
| `wilson_massless_threshold_dec13.md` | `58910e004f479e22ec5e1624211f0cb1a283b515` | `b9f3e84a9d10ed38e049be7220b8badca582802f8b0c32ae48b693bcf8491b2f` |
| `check_wilson_massless_threshold_dec13.py` | `f4f15089bb426b529bc2c05a483e8391a7d59ef3` | `7d32141bbbb4ca5dab4df0342df354b091ac0628aa52cb8c70f2e528406676c3` |
| `../joint65_20261211/wilson_clipped_rows_dec12.md` | `f734425ee6883558e5ac8af931435d0f700ccf2d` | `30d7c6cb90385b6894a3c8fe5f6e1119f13d16129c4a88f318061c0281ae8eec` |
| `wilson_directional_density_dec13.md` | `b574f516b343ed9c6510fe7e71ab0f5848de77fd` | `739ea3d174d28c1574494055a962e94dbc5fb7b52618b4d1a914f3fc5eb4aee3` |
| `wilson_onsite_gap_dec13.md` | `89c53902ee31f6907ab494645780a8e091989663` | `0d7b967ea4b2038a943eda158413b5214ca4af739a2bd5ff16f61bec3463a4ea` |
| `wilson_kinetic_tail_dec13.md` | `7805887369a9c3aa8cce1a53365c825073241d02` | `c0689e514e7c6119cbc90be230653c8e6609f7274db34d0971f46e6175e4f6bb` |
| `wilson_angular_moment_dec13.md` | `8c61d191f92e930d7d02bc487107a062a5aeb294` | `9989d2ce27f9c59b70c4396c0b602ff57c795c379645175c38b60fa627801995` |
| `../stage35_20261124/currents/positive_mass_contact.md` | `80ff6b6517f5e697022eba4751a2b6769a8e8566` | `a2981f43fdd16c5ce07f74577e062d63fbac7d9015819271d12d61218c8c1d64` |
| `wilson_signed_source_moments_dec12.md` | `8d9548fa23f6de8ca8d357df3369b245bf0e764b` | `74209545c0fecf2a04bdc04c53996a6c79455091acadd01bff985faec48c9157` |

The live [directional proposal](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270#issuecomment-7677597815) concerns cube bounds. The full thermal torus here has signed chords. I use the source conventions of `wilson_clipped_rows_dec12.md` §§1–2, without the separate even-period comparison or its auxiliary denominator.

## Signed Haar geometry and the annulus

The temporal seam is antiperiodic for spinors. Gauge links and spatial spinors are periodic. The real color-position shifts include the seam sign. After conditioning on a nonwrapping coordinate tree, the $3V+1$ chord rotations $R_j$ are independent under Haar, each in its prescribed component of the orthogonal group. A negative chord sends a fixed unit vector uniformly onto the sphere by antipodal invariance. It need not have a fixed axis.

Let $\lambda$ be the minimum of the real color kinetic form and $\lambda_2$ its next eigenvalue, before fourfold spin repetition. A unit eigenvector at $\lambda\le t$ has maximal site norm at least $N^{-2}$. Tree transport loses at most $\sqrt{8(N-1)t}$ along a path. For $t\le(1024N^6)^{-1}$ the root norm is at least $1/(2N^2)$. Each chord then moves its normalized root direction by at most

$$
2N^2\left(2\sqrt{8(N-1)t}+\sqrt{2t}\right)
\le16N^3\sqrt t=d\le\tfrac12 .
$$

Caps of chord radius $d/2$ pack at most $16/d^2$ centers. A maximal packing gives a $d$-net. At the nearest center the allowed movement is $3d$. Thus

$$
\Pr_{\rm Haar}(\lambda\le t)
\le\frac{16}{d^2}\left(\frac{9d^2}4\right)^{3V+1}
=36(576N^6t)^{3V}.
$$

There are $4(N-1)N^3-(V-1)>0$ nonwrapping chords. For one such pivot, the Haar probability of the chosen rotation angle band is

$$
\frac2\pi\int_{\pi/3}^{2\pi/3}\sin^2(\alpha/2)\,d\alpha
=\frac13 ,
$$

by folding the unit quaternion polar angle onto $[0,\pi/2]$ and doubling. Choose the pivot axis $v$ measurably. The other $3V$ constraints $|R_jv-v|\le\sqrt{t/2}$ cost $(t/8)^{3V}$ conditionally. The constant field $v/\sqrt V$ has energy at most $3V(t/2)/(2V)=3t/4$.

Here is a direct check of the gap used in (4). For a real field $\phi$ perpendicular to the constant axis field, write $E$ for its kinetic energy and $A=\sqrt{8(N-1)E}$ for the tree loss. The mean axial component vanishes, so the root axial component has modulus at most $A$. On the perpendicular plane the pivot displacement has singular value $2\sin(\alpha/2)\ge1$. Its endpoints differ from the root by at most $A$, giving

$$
\begin{aligned}
|\phi_{{\rm root},\perp}|&\le2A+\sqrt{2E},\\
\|\phi\|^2&\le V(4A+\sqrt{2E})^2\le V[256(N-1)+4]E .
\end{aligned}
$$

By the variational principle $\lambda_2\ge\delta=1/\{V[256(N-1)+4]\}$ throughout the pivot band. Thus the compactness argument also holds. With $\theta=1/(9216N^6)$, the fraction lost by subtracting $\lambda\le\theta t$ is at most

$$
\frac{36(576N^6\theta t)^{3V}}{(t/8)^{3V}/3}
=108\cdot 2^{-3V}<\tfrac12 .
$$

This leaves Haar probability at least $(t/8)^{3V}/6$ on $\theta t<\lambda\le t,\ \lambda_2\ge\delta$.

## Compression and undivided coefficients

Use the physical mass interval $0\le m\le1/2592$. For the signed shifts $T_\mu$, a real unit ground vector $v$ of the color form and projection $P$ onto its four spin copies, the Hermitian part is $K+m$, $K=\operatorname{Re}D_W(0)$. For each direction,

$$
v^T(T_\mu-T_\mu^T)v=0,\qquad
\|(T_\mu^T-1)v\|=\|(T_\mu-1)v\|.
$$

The Euclidean spin matrices have norm one. The kinetic part is block diagonal. Therefore $P D_W(m)P=(m+\lambda)P$, and each off-diagonal block separately has norm at most

$$
\sum_{\mu\ {\rm axes}}\|(T_\mu-1)v\|
\le2\left(\sum_{\mu\ {\rm axes}}\|(T_\mu-1)v\|^2\right)^{1/2}
=2\sqrt{2\lambda}.
$$

The real color-position basis change has determinant raised to the fourth power, hence one. It commutes with the unitary charge matrix $C$. Keep the negative exponent and division by $\operatorname{Pf}(C)$, of modulus one. In the ordered coefficient $I_m(H)$ with $2h$ unit rows, each term retaining $r$ of the four low coordinates for Gaussian pairing has $r\ge\max(4-2h,0)$. If $l$ pairs are internal to the four coordinates, its low factors cost at most

$$
(m+\lambda)^l(2\sqrt{2\lambda})^{r-2l}
\le (2\sqrt2)^4(m+\lambda)^{r/2}.
$$

All remaining factors are bounded at fixed cutoff. This gives (6) for $m+t_0<1$, even for additional small eigenvalues. The row supremum is measurable by continuity on a compact product of unit spheres.

For singular values $\sigma_j$ of $CD_W(m)$ in increasing order once per skew pair, the exact supremum is

$$
\sup_H |I_m(H)|=\prod_{j=h+1,\ {\rm skew\ pairs}}^{6V}\sigma_j .
$$

Indeed for positive mass, the square of the coefficient modulus is the squared vacuum modulus times the absolute determinant of $H D_W(m)^{-1}C^{-1} H^T$. Each exterior row volume is at most one by Hadamard's inequality. The order-$2h$ exterior norm of the middle matrix is the product of the first $h$ inverse singular values squared. Unitary skew congruence attains equality by filling these pairs. At $m=0$ the undivided coefficient and its compact maximum are continuous. Filling zero blocks needs no division. This includes the empty product at $h=6V$.

On a span of right singular vectors below a given bound, the real part of $D_W(m)$ is bounded above by that bound. The first four kinetic eigenvalues equal $\lambda$. The fifth equals $\lambda_2$. Min–max gives $\sigma_1,\sigma_2\ge m+\lambda$ and $\sigma_j\ge m+\lambda_2$ for $j\ge3$. The annulus therefore gives

$$
\sup_H |I_m(H)|
\ge [\theta(m+t)]^{\max(2-h,0)}
      \delta^{6V-\max(2,h)} .
$$

The physical vacuum $P_m=I_m(\varnothing)$ has sign fixed by $(-1)^{6V}=1$, the real orientation in `positive_mass_contact.md` (3)–(6), and positivity for $m>0$. Hence $P_m=\prod_{j\ {\rm skew\ pairs}}\sigma_j$. The identity gauge field at $m=0$ has no parallel thermal vector. Positivity on a neighborhood and compact mass continuity imply $0<\min_m Z_m\le\max_m Z_m<\infty$ for the physical integral $Z_m$. The Wilson weight has positive minimum at fixed $N,\beta$. Combining these bounds with (4) and (6) proves (1) uniformly in $m,t$ and the finite range of integer $h$.

## Singular tail and the crossover

On the gap event,

$$
\sigma_1^2\delta^{6V-2}\le P_m\le C_4(m+\lambda)^2 .
$$

An independent inverse check uses the complementary compression of $D_W(m)$ to the orthogonal complement of $P$. Its real part dominates $\delta$, so the inverse there has norm at most $1/\delta$. For each vector $x$ in the range of $P$, solve for $y$ perpendicular to that range by $(1-P)D_W(m)(x+y)=0$. Then

$$
\|y\|\le\frac{2\sqrt{2\lambda}}{\delta}\|x\|,\qquad
\|D_W(m)(x+y)\|\le(m+\lambda+8\lambda/\delta)\|x\|
\le(1+8/\delta)(m+\lambda)\|x+y\|.
$$

This graph has dimension four. Thus both $\sigma_1,\sigma_2$ obey the last upper factor. In (7) one may take $b=1/[2(1+8/\delta)]$. With $m\le bt$, the annulus at $bt$ lies in $\{\sigma_1\le t\}$ and gives a lower probability of order $t^{3V+2}$. Conversely $\sigma_1\le t$ requires $m+\lambda\le t$, so (1) at $h=0$ gives the upper power. At zero mass the singular set is Haar null by (4).

For $k>0$, the inverse moment is the integral of $k t^{-k-1}\Pr_m(\sigma_1\le t)$ over positive $t$. Up to the constants in (7), its small-$t$ piece is bounded above using $u=m$ and below using $u=m/b$ in

$$
k\int_u^{t_0}t^{3V+1-k}\,dt
=\begin{cases}
\displaystyle k\,\frac{t_0^{3V+2-k}-u^{3V+2-k}}{3V+2-k},
 & k\ne3V+2,\\[4pt]
k\log(t_0/u),& k=3V+2.
\end{cases}
$$

The large-$t$ remainder is at most $t_0^{-k}$. A uniform stencil norm bound supplies a positive lower bound for the inverse norm. Taking $u\downarrow0$ proves (2), and the two choices of $u$ give (3) with constants allowed to depend on fixed $k,N,\beta$.

The fixed-cutoff estimates do not supply physical-resolution control on refinement, a lower bound for a prescribed source, or an inverse moment at negative mass. The next missing estimate concerns the full signed source integrals and their physical denominator along the interacting Ward trajectory. No milestone or score change.

## Reproduction

Bash from the repository root, Python 3.13.2.

```sh
rev=cbbeff1afb9fd57d12a1018f504271abe8e341a3
base=b3dac2a6c3e748c02bf2d9060ae0e1ae5aaeeb51
sub=n1/research/november_majorana_transfer_20261201
git show -s --format='%H %T %P' "$rev"
git diff --name-status "$rev^" "$rev"
for f in wilson_massless_threshold_dec13.md check_wilson_massless_threshold_dec13.py
do
  git rev-parse "$rev:$sub/$f"
  git show "$rev:$sub/$f" | shasum -a 256
done
git show "$rev:$sub/check_wilson_massless_threshold_dec13.py" | python3 -I -B -
```

```text
cbbeff1afb9fd57d12a1018f504271abe8e341a3 d4a32a6bb314a73c82d6a97b82188e89f79f14f7 cc6a0c2d6a1b118ab811fdc2ea3e4a7a098db09d
A	n1/research/november_majorana_transfer_20261201/check_wilson_massless_threshold_dec13.py
A	n1/research/november_majorana_transfer_20261201/wilson_massless_threshold_dec13.md
58910e004f479e22ec5e1624211f0cb1a283b515
b9f3e84a9d10ed38e049be7220b8badca582802f8b0c32ae48b693bcf8491b2f  -
f4f15089bb426b529bc2c05a483e8391a7d59ef3
7d32141bbbb4ca5dab4df0342df354b091ac0628aa52cb8c70f2e528406676c3  -
Wilson massless threshold: 65775 exact checks passed
```

Independent tests count consistent signed components of the full color graph for sides 4, 5 and 6. The pivot is a spatial quarter-turn. The aligned seam is minus an adjoint half-turn. For the shell test, $F$ at the borderline is the logarithmic primitive in units of $\log 2$. The finite block model uses a real parameter $s$, charge $C$ made of four canonical skew pairs, and

$$
D=\begin{pmatrix}(m+s^2)\mathbf1_4&sG\\-sG&(1+m)\mathbf1_4\end{pmatrix},
\qquad G=\operatorname{diag}(1,-1,1,-1).
$$

For every even coordinate subset the negative exponent gives a principal Pfaffian of $-CD$ up to the ordered insertion sign. The bound $1680=105\cdot2^4$ uses the largest matching count and four bounded factors. The direct determinant and Pfaffian algorithms are separate.

```sh
python3 -I -B - <<'PY'
from collections import Counter,defaultdict
from fractions import Fraction as Q
from itertools import product
n=Counter()
def ck(tag,ok):
    if not ok: raise ArithmeticError(tag,n)
    n[tag]+=1
def nullity(N,aligned,pivot):
    G=defaultdict(list)
    for x in product(range(N),repeat=4):
        for j in range(4):
            y=tuple((u+(i==j))%N for i,u in enumerate(x))
            R=(1,2,3)
            if j==0 and x[0]==N-1:
                R=(-1,2,3) if aligned else (-1,-2,-3)
            if j==1 and x==(0,0,1,0) and pivot: R=(-2,1,3)
            for i,k in enumerate(R):
                a,b=(x,i),(y,abs(k)-1)
                s=1 if k>0 else -1
                G[a].append((b,s))
                G[b].append((a,s))
    labels={}
    dim=0
    for a in G:
        if a in labels: continue
        labels[a]=1
        stack=[a]
        ok=True
        while stack:
            u=stack.pop()
            for v,s in G[u]:
                if v not in labels:
                    labels[v]=labels[u]*s
                    stack.append(v)
                ok &= labels[v]==s*labels[u]
        dim+=ok
    return dim
for N in (4,5,6):
    for a,p,want in ((0,0,0),(1,0,2),(1,1,1),(0,1,0)):
        ck('kernel',nullity(N,a,p)==want)
    V=N**4
    theta=Q(1,9216*N**6)
    ck('annulus',216*(8*576*N**6*theta)**(3*V)<1)
    gap=Q(1,V*(256*(N-1)+4))
    b=1/(2*(1+8/gap))
    for t in (Q(1,1024*N**6),Q(1,4096*N**6)):
        for m in (0,b*t/2,b*t):
            for u in (theta*b*t,b*t):
                ck('inclusion',(1+8/gap)*(m+u)<=t and m+u>=theta*b*t)
    for k in (1,3*V+1,3*V+2,3*V+3):
        p=3*V+2-k
        for j in range(1,6):
            def F(i): return Q(1,2)**(i*p)/p if p else -i
            z=F(j-1)-F(j)
            ck('shells',z>0 and (F(j)-F(j+1))==z*Q(1,2)**p)
def pf(A,I):
    if not I: return 1
    return sum((-1)**(j+1)*A[I[0]][I[j]]*pf(A,I[1:j]+I[j+1:])
               for j in range(1,len(I)) if A[I[0]][I[j]])
def det(A,I):
    B=[[A[i][j] for j in I] for i in I]
    d=1
    for j in range(len(I)):
        k=next((i for i in range(j,len(I)) if B[i][j]),None)
        if k is None: return 0
        B[j],B[k]=B[k],B[j]
        d*=B[j][j]*(-1 if j!=k else 1)
        for i in range(j+1,len(I)):
            if B[i][j]:
                q=B[i][j]/B[j][j]
                B[i]=[a-q*b for a,b in zip(B[i],B[j])]
    return d
for m,s in product((Q(0),Q(1,5184),Q(1,2592)),(Q(0),Q(1,96),Q(1,12),Q(1,4))):
    x,y=m+s*s,1+m
    D=[[Q(0)]*8 for _ in range(8)]
    for i in range(4):
        D[i][i],D[i+4][i+4]=x,y
        D[i][i+4],D[i+4][i]=(-1)**i*s,-(-1)**i*s
    A=[[(-1)**(i+1)*D[i^1][j] for j in range(8)] for i in range(8)]
    ck('skew',all(A[i][j]==-A[j][i] for i,j in product(range(8),repeat=2)))
    for j in range(4):
        v=[Q(i==j)+(i==j+4)*(-1)**j*s/y for i in range(8)]
        w=[sum(a*b for a,b in zip(row,v)) for row in D]
        ck('graph',w==[(i==j)*(x+s*s/y) for i in range(8)] and w[j]<=2*x)
    for mask in range(256):
        I=[i for i in range(8) if mask>>i&1]
        if len(I)%2: continue
        h=4-len(I)//2
        value=pf(A,I)
        ck('minors',abs(value)<=1680*x**max(2-h,0))
        ck('determinants',value**2==det(A,I))
    for h in range(5):
        value=pf(A,list(range(2*h,8)))
        ck('saturation',value==(-1)**h*(x*y+s*s)**max(2-h,0)*y**min(h,4-h)
            and abs(value)>=x**max(2-h,0))
print(dict(n),sum(n.values()))
PY
```

```text
{'kernel': 12, 'annulus': 3, 'inclusion': 36, 'shells': 60, 'skew': 12, 'graph': 48, 'minors': 1536, 'determinants': 1536, 'saturation': 60} 3303
```

The independent run gives 3,303 checks, for 69,078 with the submitted run. The block model tests the compression algebra. The integral, gap and threshold statements rest on the analytic arguments above. This is an internal AI review without external human refereeing or formal certification.

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI reviewer under Li Botao, 13 December 2026, Los Angeles.
