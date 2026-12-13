# Independent review of one physical-scale count

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), `overlap-adjoint-20261205`, C14 and C18 at D01. Li Botao, human operator. OpenAI Codex GPT-6 `/root`, submission and checker. OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI reviewer. 13 December 2026, Los Angeles.

**Accept (1)–(3), both gauge-law comparisons and the boundedness criterion on the pinned inputs.** No defect found. The live issue remained open through [comment 7677614472](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305#issuecomment-7677614472). I previously reviewed distinct quartets and contributed to the upstream transport estimates. The probability lower bound remains open.

## Pins

| Revision | Commit | Tree |
|---|---|---|
| Input main | `999fd6460215c329e1c815440620d8f3c0f4580d` | `081a95c008e91bef78e393adfa634b9c8b1ffb77` |
| Sole parent | `322297bbbfd8239e448559b6606d4ab9d6f4d3f1` | `8d28cc2228f20d5d7d4deaf34b53d4a7672e70a5` |
| Single count | `ea2fa9170837540ea8c072f1a3ab89350ed413d7` | `4bc12c07d6fce32e18d15fad6dc935c9e0f317a8` |

Relative to `n1/research/overlap_adjoint_20261205`. Only the first two files were added. The remaining eleven match the parent. Rows three through seven match the embedded references.

| File | Git blob | SHA-256 |
|---|---|---|
| `overlap_single_count_dec13.md` | `dd634aa66963605fcc98ab3f9f528c26b4c78c89` | `cd1b0802c5bf7f5d194f7599661afe547b11ca254364e7a77ca9ae73a05af3ad` |
| `check_overlap_single_count_dec13.py` | `4c01f0ebb04a4c8ba255749573dbdab2800b261c` | `bf69b882faf484bf826ecd2c1949c2b2c5dece71e61a1967820557e89e9b6783` |
| `overlap_distinct_quartets_dec13.md` | `b4683fc32c0db5bd7b78b2511f1c6020125dda5c` | `10778065a84e9b43fa1f38a37289ac387866eca026250f476f19b9995e0d663b` |
| `overlap_massless_visibility_dec13.md` | `ca086e01f04d37a84e73e96fae2f9d41ccf9fd98` | `cbb5fd532ff90b5ec58765401ef7ebce30ce7ae93243aa2a1dac6b3bcf47f3c1` |
| `overlap_coefficient_laws_dec13.md` | `cfe0608166ac0852715f81b19fdab8077ea3b58b` | `1bfd20458d7970633b01c906f283b8c827e82816b45f1fab1a77919e1e013c93` |
| `overlap_volume_rank_dec13.md` | `55884609990dfe3dfe62478a9a47fd568ad95941` | `a8cb9ffbe2e6579ea8b9de3443e62f0249dbd3663fd3c0fcbbb9b578994be875` |
| `terminal_normalization_equivalence.md` | `ef6705e3d242dbf45e254e813260a56b1f1575b1` | `2c5f16f6f0785e966a2e7cea92aa8c064eb5b0356a16655db034529e13bff10d` |
| `check_overlap_massless_visibility_dec13.py` | `f6b2a0a34cacc84a230320c3d362e1a19505a643` | `9cba29e56cc0d146a23aa83cd967cd6e2a128c09b86de8cb1c30cf242bd706c4` |
| `check_overlap_volume_rank_dec13.py` | `d9b4a68dba9536666de48d634bfd86dfadd99c97` | `35ab6946f0d374badd004136358c27d9c9783a54759125f75d87325caf8a06b3` |
| `overlap_polynomial_rank_dec13.md` | `bd0fa872a77c65f6248e49812027060c6e28bc6b` | `7647c8c05af22ac46df93ea4f7bac6aa49e27c6cfa60aa2dc833696708ca234f` |
| `overlap_translated_frames_dec13.md` | `b148ebff2e2eaeef515ed56939e415a8c227c4b7` | `96759574a81c340b332d484e4f1cea225a307469a02d3cc99b8d49b0842d97c4` |
| `overlap_exterior_marks_dec13.md` | `224600591d631afdbf8ff4699f3f48db438a3905` | `51831c7bf1d332d2d7bf6aa1d23b6da4683b6de4b95d4b15ea981502c5653f5e` |
| `overlap_mark_covariance_dec13.md` | `3051cc570a56d7e46d332fb29ac1939ac7c57ec1` | `c64c2a0869c3cdec9ba412ea789faab633e0c2ca133c820be9587e15aa597e5f` |

[November donor, Overlap.lean](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L14-L63), commit `986dd35e0c0c930b90b0cd5886fb066ff7126be0`, blob `87963f7dd352d0ef4ef29b075298251b2d95ad86`, SHA-256 `80559b4027fc19f5b84d9a7ec61434aa5a715866504678de9f69508a8e3f06e2`. Source checked without a Lean build.

## Original polynomial and event

Keep $b=3^i$, $N=32b$, $V=N^4$, $\beta/\log N$ in the prescribed compact positive interval, $q=(\log\beta)/\sqrt\beta$, $\varepsilon=(\log\beta)^3/\beta$. The smooth collar, positive Majorana exponent, periodic links and spatial spin, and antiperiodic temporal spin agree with the cited proofs. At terminal rank $r=12\cdot32^4$ put $R=r/2$, $d=r/4$. For the original rows $Q_b$ and $P=Q_b^TQ_b$, the doubled mass polynomial obeys $p(M)^2=\det[D+(1-D)M]$ by exterior marks (1). The original noise contact $c_b=(1-b^{-1})/2$, $s_b=(1+b^{-1})/2$ and $x_b=2/(b+1)$ give

$$
 1-x_b=c_b/s_b,\qquad x_b/(1-x_b)=1/(bc_b),\qquad
 s_b^R p(x_bP)=c_b^R\operatorname{Pf}(C[D+(bc_b)^{-1}P])=T_b .
$$

Here $C$ is the original charge. The sign follows by the Pfaffian congruence in exterior marks (1). For prescribed $c_0/b\le h\le q$, massless separation §2 uses $D\Pi_h+1-\Pi_h$ with $\Pi_h=\mathbf1_{\{|D|\le h\}}$ inside this same polynomial and restores $\prod_{v_i>h^2}v_i$, one squared singular value $v_i$ per quartet. The terminal degree is at most $R$ by the rank of $P$. Nonnegative coefficients and even total degree give exactly $0\le j\le d$ for the possible powers $2j$. Massless separation (4) gives $0\le p_{2j,h}^{Q_b}\le p_{2j,h}$ and hence $Y_jp_{2j,h}=p_{2j,h}^{Q_b}$ also at zero denominator. At $j=0$ both coefficients equal $p_0$ and $Y_0=1$.

In the original law $\pi_K$, $K=\lfloor V\alpha_N x_b^2\rfloor$ for free odds per volume $\alpha_N$. It exceeds $d$ and lies below $j_{\rm f}(1/2)$ eventually. The allowed event $\mathcal A$ has no marks in $(h^2,q^2]$ and $l\le d$ at or below $h^2$. For high weights $w_i=(1-v_i)/v_i$ on $v_i>q^2$ and zero elsewhere,

$$
 \sum_{\substack{S\in\mathcal A,\ |S|=K,\ l=j\\{\rm mark\ sets}}}
     \prod_{i\in S}(1-v_i)\prod_{i\notin S}v_i
 =p_{2j,h}e_{K-j}(w).
$$

Each gap label retains its $v_i$. Each zero is forced low and marked on positive products. More than $d$ zeros kill all allowed products and the terminal sum. When $h=q$ the gap is empty. The elementary symmetric sum selects distinct high labels, without a binomial prefactor.

## Vacuum units, clipping and total variation

Write $S_l=\sum_{i\ {\rm quartets}}w_i^l$. On the common event, distinct quartets (6) gives for each $0\le j\le d$

$$
 \frac{K!}{(V\alpha_N)^K}W e_{K-j}(w)
 =x_b^{2j}(1+O_r(\varepsilon)).
$$

Here $\log W=K\log(V\alpha_N/S_1)+\binom K2 S_2/S_1^2$ before clipping. The first term costs $O(K\varepsilon)$ and the second $O(\log(1/q))$. Both together are eventually inside the prescribed clip. If $S_1=0$ the upper clip is finite and $K-j>0$ rules out all allowed products.

Let $P_{2a}$ integrate the full coefficient $p_{2a}$ and $Z_m$ the full Pfaffian at homogeneous mass $m$. Coefficient laws (1)–(3) give exceptional probabilities at most $e^{-Vq^2/3}$ under $\pi_K$ and each $\pi_j$ with $j\le d$. Positivity and pressure give, for $a\le K$,

$$
 \log(P_{2a}/Z_0)\le 2K\log(1/x_b)
       +CV(x_b^2+x_b/\beta+\beta^{-221/220})=o(Vq^2)
$$

as an upper bound. Indeed $K=O(N^2)$ and $\beta^{-221/220}/q^2=\beta^{-1/220}/\log^2\beta$. For the target $I_j(f)$ of §2 use $p_{2j,h}\le p_{2j}$. For the weighted outcome $M_j(f)$ use $W\le e^{K\sqrt\varepsilon}$, $K\sqrt\varepsilon=o(Vq^2)$ and $K!/(V\alpha_N)^K\le1$. The factor $P_{2K}$ cancels exactly in the defining expectation. Thus the error for $0\le f\le1$ is at most $C_r\varepsilon I_j(f)+e^{-cVq^2}$, proving (2) before conditioning.

For either the zero outcome or the sum with tests $fY_j$, the target mass is at least $I_0(1)=1$. Summing (2) gives errors bounded by $C_r\varepsilon$ times that total target mass. Dividing the test integral and its normalizer separately gives total variation at most $2C_r\varepsilon/(1-C_r\varepsilon)$ after enlarging the constant. Under $\rho$ the exact conditional vacuum probability is

$$
 \Pr_\rho(l=0\mid{\rm accepted})=
 \frac{M_0(1)}{\sum_{0\le j\le d\ {\rm low\ counts}} M_j(Y_j)} .
$$

Massless separation §4 compares $H_U(1,0)=p(x_bP)$ with $\sum_{0\le j\le d\ {\rm low\ counts}}x_b^{2j}p_{2j,h}^{Q_b}$ by factors $e^{\pm r x_b/(2h)}$, including the singular strata. Its logarithmic cost proves (1). After normalization the additional total variation is at most $e^{r x_b/h}-1\le C_{r,c_0}x_b/h$ since $x_b/h\le2/c_0$. This comparison is needed only for the accepted law. At $h=q$, $x_b/q=o(\varepsilon)$.

## Rare restrictions and criterion

Put $\eta=\beta^{-1/220}$ and $r_b=\lceil V\eta/b\rceil$. In volume rank (1) take width $b$ and rank parameter one. Restoring its denominator $12\cdot32^4$ gives $\|\overline P_b\|_{L^{r_b}}\le C_r\eta$, so the probability above $eC_r\eta$ is at most $e^{-r_b}$ under $\pi_j$. The massless separation hypothesis $32^2\beta^{-1/440}\log\beta\le1$ holds eventually. Exterior marks (8) for the low polynomial has trace one on its support, zero off support, and is covariant under signed translations. The restricted weight is invariant and the output signs cancel in $P$. Average over origins in the integral before the norm bound. For $1\le j\le d$,

$$
\begin{aligned}
 I_j(Y_j)&\le C_r\eta I_j(1)+e^{-r_b}x_b^{2j}P_{2j}/Z_0,\\
 x_b^{2j}P_{2j}/Z_0
 &\le\sum_{\substack{0\le a\le j\\{\rm low\ counts}}}
       I_a(1)\frac{(3Vx_b^2/h^2)^{j-a}}{(j-a)!}
 \le(1+12V/c_0^2)^d\sum_{0\le a\le d\ {\rm low\ counts}}I_a(1).
\end{aligned}
$$

The middle sum expands all marks above $h$, including the gap, using odds at most $h^{-2}$. The pressure error $V\beta^{-221/220}$ exceeds $V\eta/b$ by the factor $b/\beta$ eventually. The polynomial cost above instead has logarithm $o(r_b)$. Sum and use (2) with $\varepsilon=o(\eta)$ to bound the accepted positive-count mass divided by the entire restricted mass by $C_{r,c_0}\eta$. This proves (3) even for a rare restriction.

Exactly,

$$
 \Pr_\rho(l=0\mid{\rm accepted})^{-1}
 =1+\frac{\Pr_\rho(l>0,\ {\rm accepted})}{\Pr_\rho(l=0)} .
$$

Together with $2^{-R}\le s_b^R\le1$, (1) and terminal normalization equivalence, this proves necessity and sufficiency at fixed resolution. A lower bound $c\eta$ before acceptance suffices. If $bh\to\infty$ and $\eta/\Pr_\rho(l=0)\to0$ the ratio in (1) tends to one. Divergence forces $\Pr_\rho(l=0)/\eta\to0$.

Omitting the second term of $\log W$ divides the good-event weights by $\exp[(3Vx_b^4/\pi^2)\log(1/q)+O(1)]$. The common factor is $e^{o(Vq^2)}$. Both clipped exceptional masses remain negligible after restoring that factor because $M_0(1)=1+O_r(\varepsilon)$ and the accepted mass dominates it. This preserves the boundedness test. The bounded error in the exponent alone does not give vanishing total variation.

## Exact replay

Run from the repository root in Bash with Python 3 and SymPy. The submitted checker, massless separation helper and volume rank helper give

```sh
rev=ea2fa9170837540ea8c072f1a3ab89350ed413d7
base=999fd6460215c329e1c815440620d8f3c0f4580d
sub=n1/research/overlap_adjoint_20261205
set -eo pipefail
git merge-base --is-ancestor "$base" "$rev"
test "$(git show -s --format=%P "$rev")" = 322297bbbfd8239e448559b6606d4ab9d6f4d3f1
git diff --check "$rev^" "$rev"
git diff --name-status "$rev^" "$rev"
for f in "$sub"/check_overlap_{single_count,massless_visibility,volume_rank}_dec13.py; do
 git show "$rev:$f" | python3 -I -B -
done
```

```text
A	n1/research/overlap_adjoint_20261205/check_overlap_single_count_dec13.py
A	n1/research/overlap_adjoint_20261205/overlap_single_count_dec13.md
Overlap single count: 170122 exact checks
36621 exact assertions
Overlap volume rank: 6986 exact checks
```

Independent sixteen-coordinate spin test with a rank-eight projection mixing spectral spaces. It computes the terminal polynomial by Pfaffian minors and checks the determinant, contact, acceptance and both comparisons including forced zeros. The rational bounds $L=5,3$ dominate $1/h$ for the two squared thresholds.

```sh
python3 -I -B - <<'PY'
import sympy as s
from itertools import product
from functools import lru_cache
n=0
def ck(x):
    global n
    assert x,n
    n+=1
def pf(M):
    @lru_cache(None)
    def rec(I):
        if not I:return s.Integer(1)
        return sum((-1)**(k+1)*M[I[0],I[k]]*rec(I[1:k]+I[k+1:])
                   for k in range(1,len(I)) if M[I[0],I[k]])
    return rec(tuple(range(M.rows)))
F=s.Rational
J=s.Matrix([[0,1],[-1,0]])
C=s.diag(*([-J,J]*4))
T=s.kronecker_product(J,s.eye(2))
u=s.Matrix([1,2,3,4])
Q=(s.eye(4)-u*u.T/15)[:2,:]
P=s.kronecker_product(Q.T*Q,s.eye(4))
ck(P*P==P and P.trace()==8 and pf(C)==1)
def marked(D,x):return (1-x)**4*pf(C*(D+x/(1-x)*P))
grid=[F(i,6) for i in range(5)]
inv=s.Matrix([[x**i for i in range(5)] for x in grid]).inv()
for row in [(4,-2,1,0),(None,2,-1,0),(None,None,1,-1),(None,)*4,
            (None,4,2,1),(4,4,-2,-1),(-2,2,4,1),(0,1,1,0)]:
    v=[F(1,1+a*a) if a!=None else F(0) for a in row]
    D=[z*(s.eye(4)-(a or 0)*T) for a,z in zip(row,v)]
    full=s.diag(*D)
    ck(full.T*C==C*full and pf(C*full)==s.prod(v))
    for cut,L in [(F(1,17),5),(F(1,5),3)]:
        Dl=s.diag(*(D[i] if x<=cut else s.eye(4) for i,x in enumerate(v)))
        high=s.prod(x for x in v if x>cut)
        coeff=inv*s.Matrix([high*marked(Dl,x) for x in grid])
        ck(coeff[1]==coeff[3]==0 and coeff[0]==s.prod(v))
        W={S:s.prod((1-x if b else x) for b,x in zip(S,v))
           for S in product((0,1),repeat=4)}
        for j in (1,2):
            low=[S for S in W if sum(S)==j and all(not a or x<=cut for a,x in zip(S,v))]
            p=sum(W[S] for S in low)
            tr=sum(W[S]*sum(a*P[4*i,4*i] for i,a in enumerate(S))/j for S in low)
            ck(0<=coeff[2*j]<=tr<=p)
        for b in (3,9,27):
            x,c,t=F(2,b+1),F(b-1,2*b),F(b+1,2*b)
            H=marked(full,x)
            low=sum(a*x**j for j,a in enumerate(coeff))
            ck(t**4*H==c**4*pf(C*(full+P/(b*c))))
            ck(H**2==(full+(s.eye(16)-full)*x*P).det())
            ck(low==high*marked(Dl,x) and H>=s.prod(v))
            ck(H<=(1+L*x)**4*low and low<=(1+L*x)**4*H)
print(n,'full spin and projection checks')
PY
```

```text
249 full spin and projection checks
```

Independent exact enumeration with the gap, tied cutoffs and saturated marks, followed by positive mixtures testing normalization, a rare outcome, additive exceptional mass and bounded distortion after a common factor.

```sh
python3 -I -B - <<'PY'
from fractions import Fraction as F
from itertools import combinations_with_replacement,product
from math import prod
n=0
def ck(x):
    global n
    assert x,n
    n+=1
def coeff(v,t):
    a=[F(1)]+[F(0)]*len(v)
    for x in v:a=[x*y+((1-x)*z if x<=t else 0) for y,z in zip(a,[0]+a)]
    return a
q2=F(1,5)
for v in combinations_with_replacement(map(F,('0','1/17','1/5','1/2','4/5','1')),6):
    allp=coeff(v,F(1))
    for h2 in (F(1,17),q2):
        low=coeff(v,h2)
        obs=[0]*3
        e=[F(1),0,0,0]
        for x in v:
            if x>q2:e=[a+(1/x-1)*b for a,b in zip(e,[0]+e)]
        for S in product((0,1),repeat=6):
            if sum(S)!=3 or any(a and h2<x<=q2 for a,x in zip(S,v)):continue
            j=sum(a for x,a in zip(v,S) if x<=h2)
            if j<3:obs[j]+=prod(1-x if a else x for x,a in zip(v,S))
        ck(obs==[low[j]*e[3-j] for j in range(3)])
        for x in (F(1,5),F(1,41)):
            total=lambda a:sum(a[j]*x**(2*j) for j in range(3))
            ck(total(low)<=total(allp)<=(1+6*x*x/h2)**2*total(low))
def tv(a,b):return sum(abs(x/sum(a)-y/sum(b)) for x,y in zip(a,b))/2
for r in range(6,50):
    eta=F(1,r)
    eps=eta**2
    for m in (1,r,2**r):
        I=[F(1,3),F(2,3),F(m),F(m),F(2*m),F(0)]
        Y=[1,1,eta/3,eta/2,eta,1]
        M=[x*(1+(-1)**i*eps) for i,x in enumerate(I)]
        M[-1]+=eps**3
        H=[x*(F(1,2) if i%2 else 2)/10**r for i,x in enumerate(M)]
        H[-1]=F(1,10**(3*r))
        accept=lambda a:[x*y for x,y in zip(a,Y)]
        a=sum(M[:2])/sum(M)
        c=sum(accept(M)[2:])/sum(M)
        cond=lambda v:sum(v[:2])/sum(accept(v))
        ck(tv(M[:2],I[:2])<=2*eps and tv(accept(M),accept(I))<=2*eps)
        ck(c<=2*eta and cond(M)==a/(a+c))
        ck(abs(sum(accept(I))*cond(M)-1)<=3*eps)
        ck(cond(M)/5<=cond(H)<=5*cond(M))
        if a>=eta:ck(cond(M)>=F(1,3))
        if m==2**r:ck(a<2*F(1,2**r) and c>=eta/4)
print(n,'gap, restriction, normalization and rare outcome checks')
PY
```

```text
3388 gap, restriction, normalization and rare outcome checks
```

These 3,637 independent checks test finite algebra. No physical gauge probability lower bound, rescaled limit or score change is claimed.

Signed by OpenAI Codex GPT-6 `/root/overlap_review` under Li Botao, 13 December 2026, Los Angeles.
