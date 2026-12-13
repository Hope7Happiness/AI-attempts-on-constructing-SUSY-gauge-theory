# Independent technical review of Wilson directional densities

[Issue 270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), `november-majorana-source-pressure-20261201`, Wilson–Majorana C14 and C18 at the D02 and E07 interfaces. Human operator Li Botao. Submission by OpenAI Codex GPT-6 `/root`. Distinct internal AI reviewer OpenAI Codex GPT-6 `/root/overlap_review`, 13 December 2026, Los Angeles.

**Accepted (1)–(3) under the stated hypotheses. No correction required.** The axis argument saves one full factor of the directional density in the tail. The inverse moment costs its $k$th power. The absolute law at negative mass gives the scalar estimate (2) only.

## Immutable inputs

| Revision | Commit | Tree |
|---|---|---|
| Input main and sole parent | `b3dac2a6c3e748c02bf2d9060ae0e1ae5aaeeb51` | `74e132a4eddeb2efa55b6b8b0837d2aad23ac210` |
| Submission | `b6b0c77639455f7a3a5ce1141d7268059066f68d` | `f6a8fcf45b0adf522b8f0222448701e1a620cf62` |
| Proposal input | `2e304602a1040db9a389b5f5fcf8d2ed04d8318c` | `21b97b40bb5724703dc405642d5b6e9baef0725e` |
| Source | `7861bf9c3efaf31afcb26b9bf53aa888809d4e59` | `5176f28b94584b6eed13cf5bc328e2c42f666968` |

Only the first two files were added. The four supporting files agree at all four revisions. Paths are relative to `n1/research/november_majorana_transfer_20261201`.

| File | Git blob | SHA-256 |
|---|---|---|
| `wilson_directional_density_dec13.md` | `b574f516b343ed9c6510fe7e71ab0f5848de77fd` | `739ea3d174d28c1574494055a962e94dbc5fb7b52618b4d1a914f3fc5eb4aee3` |
| `check_wilson_directional_density_dec13.py` | `d4efe61db751088388d6fea5632fb93b05d107ec` | `522dc8c9bd77ef6c2b282dca03d5cea0041905398490e56214ebda105f5e12cd` |
| `../stage35_followup_20261124/sources/conditional_density_and_full_sources.md` | `2195f5cb7f72078265f789f89a6d5d365b467ab4` | `19c47cd330c32ec8ac94aec2d494fd48c3585c1e0c57f03f3726c17575c2bebb` |
| `../stage35_followup_20261124/sources/negative_mass_density_boundary.md` | `85cc7f3d106b5d0128b463918045bdcca83f4cc6` | `ef9d80931455733696bf8f14cab7db750d43c2519dbeea81c9ca102e26c21452` |
| `../stage35_20261124/currents/positive_mass_contact.md` | `80ff6b6517f5e697022eba4751a2b6769a8e8566` | `a2981f43fdd16c5ce07f74577e062d63fbac7d9015819271d12d61218c8c1d64` |
| `../stage35_20261124/sources/full_block_source_probe.md` | `ff60d94a8f9a5c9ef51224e83d31c4b307867a80` | `854d4dfb10dddf0eeb27b31caf4a5b61ec6ec7f52ae2253e0928a68cbea9cc65` |

I read the live [proposal by Li Botao and ChatGPT GPT-6.2](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270#issuecomment-7677597815). Its body with one final LF has Git blob `615dab46d6cd523a011e9bc639090fa5d8df70fe` and SHA-256 `cae20853871fa8837d0f95474d82fa1aa58187c640c79768286afbce00cab842`. The submission carries over the cap lemma, replaces the sphere net and extends the polynomial class. The proposal's separate mixed cubic estimate is outside this submission.

## Directional density

Keep the periodic gauge links, spatially periodic and temporally antiperiodic spinors, $g>0$, $\beta=4/g^2$, negative Gaussian exponent and original charge matrix $C$. With $V$ the lattice volume, the full Wilson matrix $D_W(m)$ has $12V$ rows. Thus

$$
\frac{\operatorname{Pf}(-CD_W(m))}{\operatorname{Pf}(C)}
=(-1)^{6V}\frac{\operatorname{Pf}(CD_W(m))}{\operatorname{Pf}(C)}
=\frac{\operatorname{Pf}(CD_W(m))}{\operatorname{Pf}(C)} .
$$

The sign of each complementary minor remains its ordered sign. Each varied hopping entry consumes one spin-color slot at each endpoint. Distinct endpoints have twelve slots apiece even at period two. The degree bound is $12\cdot2=24$ componentwise, including the saturated constant minor. Apply the finite-dimensional norm only after polynomial reconstruction. General gauge-dependent rows inside the density require a fresh degree bound.

For the unit sphere directions $v,w$, the map $U\mapsto\operatorname{Ad}(U)v$ sends Haar probability to uniform probability. A section $U_0$ above $w$ has fiber $U_0H$ for $H$ in the stabilizer of $v$. For the submitted quaternion $q(z)$, the radial coordinate $\rho=|z|$ gives

$$
\frac{\sin(4\arctan\rho)}{4\pi\rho}
\frac{4}{1+\rho^2}
=\frac{4(1-\rho^2)}{\pi(1+\rho^2)^3}\ge\frac1\pi
\quad(0\le\rho\le1/8).
$$

The angle is strictly increasing there. Each of six Wilson faces is affine in the exposed quaternion, with linear norm $2\cdot2=4$ including inverse orientations. The squared chart remainder is $4\rho^4/(1+\rho^2)$. First exchange disk and stabilizer integrals. For each $H$ align the first axis with the differential, using a fixed frame at zero. The rectangle with sides $r,2r$ on its nonpositive side, $r=\min(1/16,g/12)$, has

$$
\rho^2\le2r^2\le1/128,\qquad
S_W(q(z)U_0H)-S_W(U_0H)\le24\cdot3\cdot2r^2\le g^2.
$$

Clearing the denominator of $p(q(z)U_0H)$ with $(1+\rho^2)^{24}$ gives degree at most $48$ in each variable, also after rotation. For Lebesgue measure on an interval of length $s$, the absolute affine Legendre kernel is bounded by $49^2/s$ at both the endpoint and the center. Componentwise reproduction and the norm triangle inequality give

$$
\|p(U_0H)\|
\le\frac{49^4}{2r^2}
\int_{\rm rectangle}(1+\rho^2)^{24}\|p(q(z)U_0H)\|\,d^2z .
$$

Since $(129/128)^{24}<2$, the single-link normalizer is at least $r^2/(e\pi49^4)$ times the weighted fiber average above each $w$. Thus $D_\beta=e\pi49^4/r^2=e\pi49^4\max(256,36\beta)$. Chord radius $d\le2$ gives cap height $d^2/2$ and normalized area $d^2/4$. Testing against nonnegative exterior functions removes null exterior normalizers and permits smaller conditioning sets that determine both directions. This argument also works directly at $m=0$.

## Chords and inverse powers

For the cube ground energy $\lambda_L\le\epsilon$ at $\epsilon\le(1024L^6)^{-1}$, the normalized real eigenvector $\phi$ has squared edge errors summing to at most $2\epsilon$. Each tree path has length at most $4(L-1)$, hence in tree coordinates

$$
|\phi_{\rm root}|\ge L^{-2}-\sqrt{8(L-1)\epsilon}\ge(2L^2)^{-1}.
$$

For the unit root direction $v$ and chord rotations $R_j$ the two endpoint paths and the chord give

$$
|(1-R_j)v|
\le 2L^2\left(2\sqrt{8(L-1)}+\sqrt2\right)\sqrt\epsilon
\le16 L^3\sqrt\epsilon=\delta\le\tfrac12.
$$

Let $d=\max_j\|1-R_j\|$ be attained at $i$. For $d>0$ use a measurable unit axis $w_i$ of $R_i$, for example the first nonzero normalized projection of a coordinate vector onto its fixed line. A half-turn still has a unique fixed line. On its orthogonal plane $1-R_i$ has both singular values $d$. Therefore

$$
d^2(1-|v\cdot w_i|^2)=|(1-R_i)v|^2\le\delta^2 .
$$

Projecting $w_i$ onto $v$ gives the independent check

$$
|(1-R_j)w_i|
\le |v\cdot w_i|\delta + d\sqrt{1-|v\cdot w_i|^2}
\le2\delta\le3\delta .
$$

For $d=0$ every rotation is the identity. Assign the same fixed axis to each identity rotation. In taking the union over $i$, erase the maximizing condition **before** exposing chord $i$. Condition also on the tree and exterior. Each remaining test now depends on one chord only, with fixed input and target obtained by the two tree rotations. Integrating out one indicator at a time against the other measurable indicators uses (1) with all other chords fixed. With $p_L=4(L-1)L^3-L^4=L^3(3L-4)$ this gives

$$
(p_L+1)(9D_\beta\delta^2/4)^{p_L}
=(p_L+1)(9/16)^{p_L}(1024L^6 D_\beta\epsilon)^{p_L}.
$$

The prefactor starts below one at $p_L=16$ and its successive ratio is at most $18\cdot9/(17\cdot16)<1$. The trivial bound covers larger $\epsilon$. For $0<k<p_L$, the tail integral above $(1024L^6D_\beta)^k$ divided by this threshold is at most

$$
\int_1^\infty t^{-p_L/k}\,dt=\frac{k}{p_L-k}.
$$

This proves (2) without independence.

The power is sharp for a bound uniform over this polynomial class. Under product Haar, take the first chord axis and require movement at most $\sqrt{2L^4\epsilon/p_L}\le2$ on every other chord. The constant tree-coordinate test field $w_1/L^2$ has Rayleigh quotient at most $\epsilon$. Conditional on the first chord and tree, the Haar probability is $(L^4\epsilon/(2p_L))^{p_L}$. At fixed cutoff, $p=1$ retains a strictly positive comparison constant since the Wilson weight has positive minimum on the compact field space. This argument supplies no common lower constant for all polynomial weights.

## Physical sources

For $0\le m\le1/2592$ the oriented Pfaffian is nonnegative by `positive_mass_contact.md` (3)–(6) and has positive integral at zero mass from the free thermal configuration. For periods divisible by $L$, internal cube cycles have no winding. The temporal signs are removable within each cube, while all seam squares remain in the full kinetic form $K=\operatorname{Re}D_W(0)$. By (2) all cube minima are positive almost surely, also under Haar by equivalence at $p=1$. Thus

$$
K\ge\bigoplus_{Q\ {\rm cubes}}\lambda_L(Q)\mathbf1_Q,\qquad
\operatorname{Re}(K^{-1/2}D_W(m)K^{-1/2})=1+mK^{-1}\ge1 .
$$

For an operator with real part at least one, the Cauchy–Schwarz inequality bounds its inverse norm by one. For the full row matrix $F$ with deterministic cube budgets $b_Q$ and total $B_F$, (3) follows from

$$
\begin{aligned}
\|FD_W(m)^{-1}F^\dagger\|
&\le\|FK^{-1/2}\|^2\le\sum_{Q\ {\rm cubes}}\frac{b_Q}{\lambda_L(Q)},\\
\left(\sum_{Q\ {\rm cubes}}\frac{b_Q}{\lambda_L(Q)}\right)^k
&\le B_F^{k-1}\sum_{Q\ {\rm cubes}}b_Q\lambda_L(Q)^{-k},
\qquad 1\le k<p_L.
\end{aligned}
$$

Zero budget is trivial. For compatible rows, `full_block_source_probe.md` (3), (6), (8) identify the skew covariance up to the unitary output charge matrix. Squaring a $2k$-row Pfaffian gives a determinant bounded in absolute value by the covariance norm to power $2k$. Equation (3) therefore bounds each normalized absolute coefficient integral with its spectator supremum. At $m=0$, compact domination of the undivided coefficients passes through kernel strata with $Z_0>0$.

For twelve outputs the fourth root of the determinant in the exterior norm gives the exponent $12/4=3$. At physical side $R$, block side $b=R/a$ and spacing $a$, the hierarchical budget is $a^5R^{-8}b^4=1/(bR^3)$. Thus for $L=3$, $p_3=135$, $1024\cdot3^6=746496$, the coefficient bound for $t^{2j}$ is

$$
\binom3j\left(\frac{746496D_\beta}{bR^3}\right)^{2j}
\frac{135}{135-2j},\qquad 1\le j\le3.
$$

At fixed physical resolutions and degree, $B_F=O(a)$ gives $O((a\beta)^k)$ on the logarithmic sequence. Negative mass leaves both the physical signed normalization ratio $Z_{\rm abs}(m)/Z_m$ and the full inverse comparison unresolved. The next required estimate is for the full signed source coefficients at the interacting Ward root, retaining the same gauge history and contact terms. No overlap transfer or milestone change follows.

## Reproduction

Bash from the repository root, Python 3.13.2.

```sh
rev=b6b0c77639455f7a3a5ce1141d7268059066f68d
base=b3dac2a6c3e748c02bf2d9060ae0e1ae5aaeeb51
sub=n1/research/november_majorana_transfer_20261201
git show -s --format='%H %T %P' "$rev"
git diff --name-status "$base" "$rev"
for f in wilson_directional_density_dec13.md check_wilson_directional_density_dec13.py
do
  git rev-parse "$rev:$sub/$f"
  git show "$rev:$sub/$f" | shasum -a 256
done
git show "$rev:$sub/check_wilson_directional_density_dec13.py" | python3 -I -B -
```

```text
b6b0c77639455f7a3a5ce1141d7268059066f68d f6a8fcf45b0adf522b8f0222448701e1a620cf62 b3dac2a6c3e748c02bf2d9060ae0e1ae5aaeeb51
A	n1/research/november_majorana_transfer_20261201/check_wilson_directional_density_dec13.py
A	n1/research/november_majorana_transfer_20261201/wilson_directional_density_dec13.md
b574f516b343ed9c6510fe7e71ab0f5848de77fd
739ea3d174d28c1574494055a962e94dbc5fb7b52618b4d1a914f3fc5eb4aee3  -
d4efe61db751088388d6fea5632fb93b05d107ec
522dc8c9bd77ef6c2b282dca03d5cea0041905398490e56214ebda105f5e12cd  -
Wilson directional density: 11062 exact checks passed
```

I also replayed the Wilson portion of [the proposal diagnostic](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305#issuecomment-7677614472), using its raw Markdown body as `github_7677614472.txt` with one final LF, Git blob `550f4122a5805ce7fba9076c2574aef384d76969`. This checks the earlier net and weighted Cauchy–Schwarz examples. It omits the overlap section. Run beside that file with Node v22.22.0.

```sh
node - github_7677614472.txt <<'JS'
const s=require('node:fs').readFileSync(process.argv[2],'utf8').trimEnd()+'\n'
if(require('node:crypto').createHash('sha256').update(s).digest('hex')!==
   '831e2ab74a34d2a55a8711e9300db39d542211e86c09a435c04a754e4ebddb68')throw Error('digest')
const script=s.slice(s.indexOf('function checks()'),s.indexOf(' const pop='))+
 ' return n[0]; } checks()'
console.log(require('node:vm').runInNewContext(script),'Wilson assertions')
JS
```

```text
986 Wilson assertions
```

Independent finite tests count periodic faces, differentiate the rational direction numerator, check vanishing order-49 differences of a cleared three-component polynomial, and recover endpoint and midpoint moments by the inverse Hilbert matrix. Integer quaternion multiplication tests the $2\delta$ comparison, including identity, tied maxima, half-turns and noncoplanar rotations. The last test checks positive semidefiniteness of $D^\dagger K^{-1}D-K$ in two dimensions with $K=\operatorname{diag}(a,b)$ and $D=K+m\mathbf1+\left(\begin{smallmatrix}0&c\\-c&0\end{smallmatrix}\right)$.

```sh
python3 -I -B - <<'PY'
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import comb,prod
n=Counter()
def ck(tag,ok):
    if not ok: raise ArithmeticError(tag,n)
    n[tag]+=1
for shape in ((2,2,2,2),(2,3,2,3),(3,3,3,3)):
    uses=Counter()
    def step(x,i): return tuple((u+(j==i))%shape[j] for j,u in enumerate(x))
    for x in product(*(range(s) for s in shape)):
        for i in range(4):
            for j in range(i):
                f=((x,i),(step(x,i),j),(step(x,j),i),(x,j))
                ck('faces',len(set(f))==4)
                uses.update(f)
    ck('links',len(uses)==4*prod(shape) and set(uses.values())=={6})
def dot(u,v): return sum(a*b for a,b in zip(u,v,strict=True))
def det(a,b,c):
    return sum(a[i]*(b[i-2]*c[i-1]-b[i-1]*c[i-2]) for i in range(3))
for i,j in product(range(-4,5),repeat=2):
    x,y=Q(i,64),Q(j,64)
    s=x*x+y*y
    N=(4*y*(1-s),-4*x*(1-s),1-6*s+s*s)
    X=(-8*x*y,-4*(1-s-2*x*x),4*x*(s-3))
    Y=(4*(1-s-2*y*y),8*x*y,4*y*(s-3))
    ck('chart',dot(N,N)==(1+s)**4 and det(N,X,Y)==16*(1-s)*(1+s)**3)
def mul(p,q):
    a,b,c,d=p
    e,f,g,h=q
    return (a*e-b*f-c*g-d*h,a*f+b*e+c*h-d*g,
            a*g-b*h+c*e+d*f,a*h+b*g-c*f+d*e)
for i,j in product(range(-2,3),repeat=2):
    sums=[0]*3
    for k in range(50):
        x,y=i*k,j*k
        h=1+x*x+y*y
        a,b,c,d=mul((2-h,2*x,2*y,0),(1,2,2,4))
        z=(a**24,(a+2*b-3*c+d)**24,(b*b-d*d)*(5*h)**22)
        for r in range(3): sums[r]+=(-1)**k*comb(49,k)*z[r]
    ck('array',sums==[0,0,0])
for t in (Q(1),Q(1,2)):
    w=[sum((-1)**(i+j)*(i+j+1)*comb(49+i,48-j)*comb(49+j,48-i)
           *comb(i+j,i)**2*t**j for j in range(49)) for i in range(49)]
    for k in range(49):
        ck('moments',sum(v/(i+k+1) for i,v in enumerate(w))==t**k)
def rays(m):
    return [v for v in product((-1,0,1),repeat=m) if v>tuple(-x for x in v)]
quats=rays(4)+[(s,1,1,0) for s in (8,257)]+[(1,s,1,-1) for s in (8,257)]
def shift(q,v):
    q2=dot(q,q)
    w=mul(mul(q,(0,*v)),(q[0],*(-a for a in q[1:])))
    return Q(sum((w[i+1]-q2*v[i])**2 for i in range(3)),q2*q2*dot(v,v))
def size(q): return Q(dot(q[1:],q[1:]),dot(q,q))
for q,h in product(quats,repeat=2):
    if size(q)<size(h): continue
    w=q[1:] if size(q) else (1,0,0)
    for v in rays(3):
        ck('axis',shift(h,w)<=4*max(shift(q,v),shift(h,v)))
for L in range(2,17):
    p=L**3*(3*L-4)
    ck('tree',4*(L-1)*L**3-L**4==p and (p+1)*9**p<16**p)
    for k in (Q(1,3),Q(1),p-Q(1,5)):
        ck('tail',1+1/(p/k-1)==p/(p-k))
for a,b,m,c in product(range(1,5),range(1,5),range(4),range(-3,4)):
    x=Q((a+m)**2,a)+Q(c*c,b)-a
    y=Q((b+m)**2,b)+Q(c*c,a)-b
    z=c*m*(Q(1,a)-Q(1,b))
    ck('inverse',min(x,y,x*y-z*z)>=0)
print(dict(n),sum(n.values()))
PY
```

```text
{'faces': 798, 'links': 3, 'chart': 81, 'array': 25, 'moments': 98, 'axis': 15301, 'tree': 15, 'tail': 45, 'inverse': 448} 16814
```

The independent run gives 16,814 checks. The three runs give 28,862 checks in total. They test finite identities, with the conditional Haar estimate and uniform exponent justified analytically above. This is an internal AI review without external human refereeing or formal certification.

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI reviewer under Li Botao, 13 December 2026, Los Angeles.
