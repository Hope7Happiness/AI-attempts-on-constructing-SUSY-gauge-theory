# Independent technical review of the absolute Wilson two-row sum

[Issue 270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), `november-majorana-source-pressure-20261201`, Wilson–Majorana C14 and C18 at the D02 and E07 interfaces. Human operator Li Botao. Proof and checker by OpenAI Codex GPT-6 `/root`. Distinct internal AI reviewer OpenAI Codex GPT-6 `/root/overlap_review`, 13 December 2026, Los Angeles.

**Accepted (1)–(5) after the support clarification.** The two bounded spin-color rows act at $x$ and $y$, respectively. Their coefficients and the gauge multiplier may depend jointly on both sites and all links. No unresolved issue remains in the reviewed scope.

## Immutable inputs

| Revision | Commit | Tree |
|---|---|---|
| Input main | `b3dac2a6c3e748c02bf2d9060ae0e1ae5aaeeb51` | `74e132a4eddeb2efa55b6b8b0837d2aad23ac210` |
| Parent of initial version | `b23f971278b507d449937432d99f793ed20d2bcd` | `27aba1a4ca0db6c3381319d9975b4ea344a04448` |
| Initial version | `5044c9c53f0b610c33ba02e1701025df22add088` | `df346a7e7f9a128abbe91f77fada5d1be7d17a46` |
| Sole direct parent | `7dfbd14b22b40771194251c1c4c42779ee95e7f7` | `450890092424fa58009eb9b29efc460fa88d8da5` |
| Clarified submission | `cee30883f2c7e6a5731f3e700f9142843ff94046` | `bace863ddb7a83b84ca786c3c0676a928bdde26a` |

This review covers only the first two files below. In the initial version and the clarified submission's sole parent, the proof had blob `a03f66771ef603c8a20273ec8dd570aae4dea954`, SHA-256 `800b33a477c0991f8a3fb4f87243555c29f1e9c7373dedffc3f7d4399084cfcd`. The revision specifies endpoint supports in lines 39–41. All formulas and the checker are unchanged. The five direct citations agree with the sole parent. All supporting files except the inverse estimate also agree with input main. Paths are relative to `n1/research/november_majorana_transfer_20261201`.

| File | Git blob | SHA-256 |
|---|---|---|
| `wilson_absolute_rows_dec13.md` | `60879ca779f9b31475faeae5f4394002fd81481e` | `50d453534b1cdce5cfaa17b94a854d78ed15ec2d604f85be0c45e3ea3c009029` |
| `check_wilson_absolute_rows_dec13.py` | `4c4a2dfd0feb50e63aaf9b40ab49a88a66b8e3c3` | `f330b5cd8b0971f3f9f41c66a4343bd7fe8663841eb16aece4b016b9a90a9b3b` |
| `wilson_inverse_moments_dec13.md` | `fda4b2906c2c1e2b73718868e30acaf7fb063b7d` | `b00c3a1a79accf1a3ca4d91cd4261cc879423c953f187ac8a2c1a852c77db41e` |
| `wilson_one_loop_exclusion_dec13.md` | `8356333b95a52ba2c8135ff5ea0c855ca514ebca` | `c0ef6d174b97e0924f8c9ac3367371ab7f8f7337533d00670562ef2184832340` |
| `wilson_residual_inverse_dec13.md` | `6d453ad30ab30b8d115e12e9153796c43f855654` | `8de1eeefbb1222d55e389547cd024011e9686bc53422aa1b10601b174cecb255` |
| `wilson_defect_cost_dec13.md` | `ddf655349c3d4c094d74a606e9473ce096e3d07a` | `f2231ced506b7be9e9073b02d83d6be737d36e76d77aca3e2aa2a86d8d3923e4` |
| `wilson_defect_exterior_dec13.md` | `0c714bb29691da2bb622e73988fe60d271efcd0e` | `c271f7002dc4481ac7007a68eb693b123272f267feee0ca685cd08c67fb7c92f` |
| `wilson_typical_disks_dec13.md` | `a12a594219b1012da0853143f69559edc1854712` | `d294704ee47ebb1fd47da33de2559e7d75b22a48f51624adef640adfa62c86ec` |
| `wilson_exterior_edge_dec13.md` | `f3d78af4382a42ef9dcbe48d0dbc83b989024a2d` | `1f7fa844f5a9c76d80b2d2bce7ea4601540ee6edb0a57b5c42990e74c029d2f0` |
| `../joint65_20261211/wilson_patch_limit_dec12.md` | `626607a1cbf3dc60934ca61aba658e8ec6a4ce16` | `62b0084e864caf4f46eccb150b6789a0ec78a939dc9b9f4d2035f6224a9eb810` |
| `../stage35_20261124/currents/positive_mass_contact.md` | `80ff6b6517f5e697022eba4751a2b6769a8e8566` | `a2981f43fdd16c5ce07f74577e062d63fbac7d9015819271d12d61218c8c1d64` |
| `wilson_residual_boxes_dec13.md` | `ad298f044deb59396fd87f373906ca20657f378a` | `ccc117b787f07102a982d071be103fa5710ca28195a25601900eb5f10b99a723` |

## Signed law and spectral count

Keep $V=N^4$, $\beta=4/g^2$ with $\beta/\log N$ in a fixed compact positive interval, periodic gauge links and spatial spin, antiperiodic time spin. The mass interval is $-cg^2<m\le1/2592$ with $0<c<\alpha_*=2G_0+4I_W$. Choose $c<c_0<c'<\alpha_*$. These constants stay fixed. The lower endpoint lies inside the common mass cap eventually.

Use the residual boxes at $c'$, the residual inverse at $(c_0,c')$ with empty covering and zero perturbation, and the exact-sector comparison at real mass. The box side $\lfloor a_0/g\rfloor$ satisfies the source's size condition eventually. Up to the fixed upper mass $m_1$ of the residual inverse note, on its no-bad-box event $G$,

$$
\begin{aligned}
m+c_0g^2&>4(c_0-c)/\beta,\\
\sigma_{\min}(A)&\ge(c'-c_0)g^2/2=2(c'-c_0)/\beta,
\qquad A=\mathrm{chir}\,D_W(m),\\
P_m&>0,\qquad
0<(1-V e^{-\kappa\beta^2/16})\int_G P_m\,d\mu_\beta\le Z_m .
\end{aligned}
$$

Here $P_m$ is the original oriented vacuum with negative exponent and $\operatorname{Pf}(C)$ division, $d\mu_\beta=e^{-S_W/g^2}dU$ and $Z_m=\int P_m\,d\mu_\beta$. The last line uses defect cost (2). Its prefactor exceeds $1/2$ eventually. For $m>m_1$ take $G$ to be the whole space. Accretivity gives the fixed gap $m_1$ and `positive_mass_contact.md` (3)–(6) gives positivity. Thus (2) holds with $\kappa_0=2(c'-c_0)$ and $u=\kappa_0/\beta$ for sufficiently large $N$. Chirality is unitary, $A$ is Hermitian and the Wilson projection stencil gives $\|A\|\le4+|m|+8<16$.

For the count $n(t)$ of absolute eigenvalues through $t$, $\|D_W(m)v\|\le t\|v\|$ on the counted span. The form of $\operatorname{Re}D_W(0)$ there is at most $(t+\max(0,-m))\|v\|^2$. The returning-walk heat bound in `wilson_typical_disks_dec13.md` (3) holds on every field by unitarity, including the seam. At time $1/(t+\max(0,-m))$, each of the first $n(t)$ kinetic modes contributes at least $e^{-1}$. Hence for $u\le t\le1$,

$$
n(t)\le C[1+V(t+\max(0,-m))^2]
\le C[1+Vt^2(1+4c/\kappa_0)^2]\le C_2 Vt^2 .
$$

Here $Vu^2\ge1$ eventually. Below $u$ the count vanishes on $G$ and above one use $12V$. The separate geometric good event and the first count in the inverse estimate are unnecessary.

## Polynomial range and shell sums

For real $|z|\le16$ put $\theta=\arcsin(z/16)$. The squared sine quotient of the submission has the identity

$$
r_L(z)=\frac{1-\cos(2L\theta)}{2L^2(z/16)^2}
=\frac{1-T_L(1-2(z/16)^2)}{2L^2(z/16)^2},
$$

where $T_L(\cos v)=\cos(Lv)$ is the Chebyshev polynomial. For $L>0$ the numerator has a double zero at the origin with leading coefficient $2L^2$ in $z/16$. Thus $r_L(0)=1$ and the degree is $2L-2$. For $L>1$, $(1-r_L^j)/z$ has degree $2j(L-1)-1<2Lj$. For $L=1$ it vanishes. The geometric phase sum has modulus at most $L$, giving $|r_L|\le1$ and the numerator sine additionally gives $|r_L|\le(16/(L|z|))^2$ for $z\ne0$.

Powers of the stencil through degree $s$ cannot reach beyond periodic graph distance $s$. Thus for $d(x,y)\ge2Lj$, $A^{-1}(x,y)$ equals the corresponding block of $A^{-1}r_L(A)^j$. The sum of squared Hilbert–Schmidt block norms there is bounded by the full squared Hilbert–Schmidt norm of this remainder. The spectral theorem proves (4). For $2^k u\le|\lambda_i|<2^{k+1}u$ the contribution after division by $V$ is at most

$$
\frac{C_2(2^{k+1}u)^2}{(2^ku)^2}
\min\left(1,\left(\frac{16}{2^kuL}\right)^{4j}\right).
$$

The exponent $4j$ includes both squarings. Let $L_*$ be the least dyadic integer at least $32/u$. Then $32/u\le L_*<64/u$. For $L=L_*/2^h$ and $j=1$, the sum of the minima is at most $h+1/15$ by summing the terms from $k=h$ onward geometrically. Rounding $h$ up suffices for nondyadic $L$. For $L=L_*$ and arbitrary $j\ge1$ the sum is at most $2^{-4j}/(1-2^{-4j})$. Without a polynomial there are at most $1+\lfloor\log_2(16/u)\rfloor$ occupied bands.

Choose

$$
0<\rho\le\min\{(c_0-c)/4,\ \kappa_0\log(2)/128\}.
$$

For distance zero or one, there are at most $9V$ ordered pairs. The unrestricted squared estimate costs at most a constant times $\sqrt{1+\log L_*}$ after Cauchy–Schwarz and division by $V$. For $2L\le d<4L$ with dyadic $L<L_*$, the count is at most $V(8L)^4$ and the weight at most two. The sum over these shells costs at most

$$
C L_*^2\sum_{h\ge1,\ {\rm dyadic\ levels}}4^{-h}\sqrt{1+h}
\le \frac79 C L_*^2 .
$$

For $2L_*j\le d<2L_*(j+1)$ the pair count is at most $V[4L_*(j+1)]^4$. The weight is at most $2^{j+1}$. The square root of the spectral bound contributes $C 2^{-2j}$. Thus the sum costs at most

$$
2C L_*^2\sum_{j\ge1,\ {\rm distance\ shells}}(j+1)^2 2^{-j}
=22 C L_*^2 .
$$

These shells exhaust the torus without overlap. Since $L_*<64\beta/\kappa_0$, this gives (5) with no logarithmic loss.

## Restoring the original integral and translating the seam

On $G$, the ordered negative-exponent Wick identity gives the undivided coefficient $J_2=P_m A^{-1}\mathrm{chir}\,C^{-1}$. The last two factors are sitewise unitary, so integration of (5) costs at most $2C_8\beta^2$ by (2). This step averages over the initial site.

On $G^c$ use exterior restoration (1) at $z=m$ with two singleton lists and the parameters $(c_0,c')$. In that source the factor per pair is $2/[(c'-c_0)g^2]=\beta/[2(c'-c_0)]$. The largest axial cyclic separation $s$ satisfies $s\ge d(x,y)/4$. At coincidence use the unrestricted bound. For large $\beta$,

$$
\log(1+m+c_0g^2)\ge\log(1+4(c_0-c)/\beta)\ge 2(c_0-c)/\beta .
$$

The Hilbert–Schmidt norm of a $12$ by $12$ block is at most twelve times its largest absolute entry. Taking the supremum in the cited estimate inside the integral and using (2) gives

$$
\frac1{Z_m}\int_{G^c}\|J_2(x,y)\|_{\rm HS}\,d\mu_\beta
\le \frac{12\beta V}{c'-c_0}
 e^{-\kappa\beta^2/16}e^{-(c_0-c)d(x,y)/(2\beta)} .
$$

This retains the undivided coefficients on singular fields. After weighting, the spatial sum at each initial site costs at most

$$
\left(1+2\sum_{l\ge1,\ {\rm cyclic\ distance\ majorant}}
e^{-l(c_0-c)/(4\beta)}\right)^4
\le [1+8\beta/(c_0-c)]^4 .
$$

The total exceptional contribution divided by $\beta^2$ tends to zero since $\log V=O(\beta)$. The denominator is the signed $Z_m$ throughout.

For a translation by $r$ time steps, $0\le r<N$, a site at time $x_0$ picks up $(-1)^{\lfloor(x_0+r)/N\rfloor}$. The endpoint product converts every old edge sign to the translated one, including a wrap edge. The site permutation determinant and the site sign determinant are each raised to the twelfth power. Both equal one. This real orthogonal transformation commutes with $C$, preserving the oriented Berezin volume. Substitution in the integral multiplies each two-row block by its endpoint product, even at singular fields. Spatial translations use no signs. Haar, gauge action and distance are translation invariant. Consequently the unrestricted integrated weighted sum for each $x$ equals its average. No translation property of $G$ is required.

The endpoint support is essential. At a fixed $0<m\le1/2592$ let $e$ be one real coordinate vector at $x$. If the labels allowed the same two rows $e^T,(Ce)^T$ for every $y$, the contraction would be $P_m e^TD_W(m)^{-1}e$. Yet

$$
\operatorname{Re}D_W(m)^{-1}
=D_W(m)^{-\dagger}(\operatorname{Re}D_W(m))D_W(m)^{-1}
\ge(m/256)\mathbf1 .
$$

Even the unweighted sum would be at least $Vm/256$. For rows supported at their respective endpoints, the block bound applies immediately by their Euclidean norms.

The proof relies on the cited residual, sector and exterior theorems in their stated domains. No extension to $c=\alpha_*$ or identification of the interacting Ward root is supplied. Control of the signed source integrals on that trajectory remains open. No milestone or score change.

## Reproduction

Bash from the repository root, Python 3.13.2.

```sh
rev=cee30883f2c7e6a5731f3e700f9142843ff94046
base=b3dac2a6c3e748c02bf2d9060ae0e1ae5aaeeb51
sub=n1/research/november_majorana_transfer_20261201
git show -s --format='%H %T %P' "$rev"
git diff --name-status "$rev^" "$rev" -- "$sub/wilson_absolute_rows_dec13.md" "$sub/check_wilson_absolute_rows_dec13.py"
for f in wilson_absolute_rows_dec13.md check_wilson_absolute_rows_dec13.py
do
  git rev-parse "$rev:$sub/$f"
  git show "$rev:$sub/$f" | shasum -a 256
done
git show "$rev:$sub/check_wilson_absolute_rows_dec13.py" | python3 -I -B -
```

```text
cee30883f2c7e6a5731f3e700f9142843ff94046 bace863ddb7a83b84ca786c3c0676a928bdde26a 7dfbd14b22b40771194251c1c4c42779ee95e7f7
M	n1/research/november_majorana_transfer_20261201/wilson_absolute_rows_dec13.md
60879ca779f9b31475faeae5f4394002fd81481e
50d453534b1cdce5cfaa17b94a854d78ed15ec2d604f85be0c45e3ea3c009029  -
4c4a2dfd0feb50e63aaf9b40ab49a88a66b8e3c3
f330b5cd8b0971f3f9f41c66a4343bd7fe8663841eb16aece4b016b9a90a9b3b  -
Wilson absolute rows: 3074 exact checks passed
```

The first independent run uses binomial coefficients for the filter in $(z/16)^2$, checks it by rational unit phases, inverts nonuniform symmetric cyclic stencils of both spectral signs by elimination, and tests the actual remainder on the distant entries. Both seam signs are included. The last loop checks spectral band sums.

```sh
python3 -I -B - <<'PY'
from collections import Counter
from fractions import Fraction as Q
from math import comb
n=Counter()
def ck(k,ok):
    if not ok: raise ArithmeticError(k,n)
    n[k]+=1
def filt(L):
    return [Q((-4)**i*comb(L+i,2*i+1),(i+1)*L) for i in range(L)]
for L in range(1,33):
    f=filt(L)
    ck('degrees',f[0]==1 and f[-1]!=0 and len(f)==L)
    for k in range(-9,10):
        c,s=Q(81-k*k,81+k*k),Q(18*k,81+k*k)
        x,y=1,0
        for _ in range(L): x,y=c*x-s*y,s*x+c*y
        t=sum(a*s**(2*i) for i,a in enumerate(f))
        ck('phase',0<=t<=1 and t*(L*s)**2==y*y<=1)
def cyclic(d,w,sign):
    N=len(d)
    A=[[Q(x*(i==j)) for i in range(N)] for j,x in enumerate(d)]
    for i,x in enumerate(w):
        j=(i+1)%N
        A[i][j]=A[j][i]=Q(x*(sign if j==0 else 1))
    return A
def inverse(A):
    N=len(A)
    B=[r+[Q(i==j) for j in range(N)] for i,r in enumerate(A)]
    for i in range(N):
        B[i]=[x/B[i][i] for x in B[i]]
        for j in range(N):
            if j!=i: B[j]=[x-B[j][i]*y for x,y in zip(B[j],B[i])]
    return [r[N:] for r in B]
for N in (9,12,17):
    for sign in (-1,1):
        A=cyclic([(-1)**i*(5+i%3) for i in range(N)],[1+i%2 for i in range(N)],sign)
        B=inverse(A)
        def op(v):
            return [sum(a*x for a,x in zip(r,v) if a) for r in A]
        for L in (1,2,3,4):
            for x,w in enumerate(B):
                v=w
                for j in range(1,4):
                    z=[0]*N
                    for a in reversed(filt(L)):
                        z=[t/256+a*y for t,y in zip(op(op(z)),v)]
                    v=z
                    far=[i for i in range(N) if min((i-x)%N,(x-i)%N)>=2*L*j]
                    if far:
                        ck('propagation',all(w[i]==v[i] for i in far))
                        ck('tail',sum(w[i]**2 for i in far)<=sum(u*u for u in v))
for m in range(3,10):
    for u in (Q(32,2**m),Q(47,2**m),Q(63,2**m)):
        for h in range(m+1):
            for j in ([1] if h<m else range(1,9)):
                total=sum(min(1,(16/(2**(i+h)*u))**(4*j)) for i in range(31))
                ck('bands',total<=(m-h+1 if h<m else Q(16,15*2**(4*j))))
print(dict(n),sum(n.values()))
PY
```

```text
{'degrees': 32, 'phase': 608, 'propagation': 412, 'tail': 412, 'bands': 294} 1758
```

The second run uses two components per site and an undivided skew Gaussian on a cycle. A link sign cancels the thermal holonomy at zero mass, producing singular examples with nonzero complementary minors. Direct Pfaffian expansion tracks both insertion order and seam restoration for every translation. The four-dimensional shell counts are computed by convolution of cyclic distances.

```sh
python3 -I -B - <<'PY'
from collections import Counter
from functools import lru_cache
from itertools import product
n=Counter()
def ck(k,ok):
    if not ok: raise ArithmeticError(k,n)
    n[k]+=1
def exterior(w,hol,m):
    N=len(w)
    S=[[0]*N for i in range(N)]
    for i,x in enumerate(w):
        j=(i+1)%N
        S[i][i]+=m+x
        S[j][j]+=x
        S[i][j]=S[j][i]=x*hol[i]*(1 if j==0 else -1)
    K=tuple(range(2*N))
    A=[[S[i//2][j//2]*((i%2)-(j%2)) for j in K] for i in K]
    @lru_cache(None)
    def pf(I):
        if not I: return 1
        return sum((-1)**(j+1)*A[I[0]][I[j]]*pf(I[1:j]+I[j+1:])
                   for j in range(1,len(I)) if A[I[0]][I[j]])
    J=[[0]*len(K) for i in K]
    for i,j in product(K,repeat=2):
        if i<j:
            J[i][j]=(-1)**(i+j-1)*pf(tuple(k for k in K if k not in (i,j)))
            J[j][i]=-J[i][j]
    return pf(K),J
for N in (3,4,5,6):
    for m in (0,1):
        w=list(range(1,N+1))
        hol=[1]*(N-1)+[-1]
        P,J=exterior(w,hol,m)
        ck('vacuum',(P==0)==(m==0) and any(map(any,J)))
        for r in range(N):
            R=lambda a:a[-r:]+a[:-r]
            p,B=exterior(R(w),R(hol),m)
            ck('translated',p==P)
            for i,j in product(range(2*N),repeat=2):
                x,y=i+2*r,j+2*r
                e=(-1)**(x//(2*N)+y//(2*N))
                ck('entries',B[x%(2*N)][y%(2*N)]==e*J[i][j])
for N in (5,6,13,26,59):
    counts=Counter({0:1})
    for _ in range(4):
        out=Counter()
        for k,x in product(counts,range(N)): out[k+min(x,N-x)]+=counts[k]
        counts=out
    ck('volume',sum(counts.values())==N**4)
    for h in range(6):
        L=2**h
        seen=Counter({d:1 for d in counts if d<2})
        for i in range(h):
            l=2**i
            shell=[d for d in counts if 2*l<=d<4*l]
            seen.update(shell)
            ck('near',sum(counts[d] for d in shell)<=(8*l)**4)
        for j in range(1,max(counts)//(2*L)+1):
            shell=[d for d in counts if 2*L*j<=d<2*L*(j+1)]
            seen.update(shell)
            ck('far',sum(counts[d] for d in shell)<=(4*L*(j+1))**4)
        ck('partition',seen==Counter(counts.keys()))
print(dict(n),sum(n.values()))
PY
```

```text
{'vacuum': 8, 'translated': 36, 'entries': 3456, 'volume': 5, 'far': 200, 'partition': 30, 'near': 75} 3810
```

The independent runs give 5,568 checks, for 8,642 including the submitted checker. The finite stencils and skew matrices test identities. The uniform estimate rests on the analytic proof and the cited inputs. This is an internal AI review without external human refereeing or formal certification.

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI reviewer under Li Botao, 13 December 2026, Los Angeles.
