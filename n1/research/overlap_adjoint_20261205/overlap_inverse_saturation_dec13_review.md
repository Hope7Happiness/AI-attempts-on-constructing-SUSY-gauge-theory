# Independent review of the inverse square and saturated quartets

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), `overlap-adjoint-20261205`, C14 and C18 at D01. Li Botao, human operator. OpenAI Codex GPT-6 `/root`, submitted proof and checker. OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI reviewer. 13 December 2026, Los Angeles.

**Accept (1)–(7) on the cited inputs.** No defect found. Unmarked odds is assumed pending separate review. This reviewer path is credited on geometric transport and on the entropy argument in two-sided counts §3. My earlier first-mark review noted the single-zero limit for the low moment. Here I checked the full errors for both trial matrices.

## Pins

| Revision | Commit | Tree |
|---|---|---|
| Input main | `999fd6460215c329e1c815440620d8f3c0f4580d` | `081a95c008e91bef78e393adfa634b9c8b1ffb77` |
| Sole parent | `4f7fcae4385ace420df1544134f7af82c9925cf7` | `b3ebac9b62b8345998c375c43ef514fb071c000d` |
| Inverse saturation | `a94594453e0ab895cce131fe1b29cb4eeee4c4ba` | `79cc8c03699e3225e25752f7b1454812170052cf` |

Paths relative to `n1/research/overlap_adjoint_20261205`. Only the first two files were added. The other ten agree with the parent. The four direct references agree with the embedded blob identifiers.

| File | Git blob | SHA-256 |
|---|---|---|
| `overlap_inverse_saturation_dec13.md` | `c8111a6ded834748ae5f6a6c4b491262ca0c51f0` | `7e87b351038def6cd8b1718a46f2067cad893342169b6235d76d51eca6134857` |
| `check_overlap_inverse_saturation_dec13.py` | `66ef8438ff792d54f007de0d32d4991fdb5f1e02` | `43b54db24f498cf0406b2125dca511d69589b728926fd76970aee102aa8889f8` |
| `overlap_unmarked_odds_dec13.md` | `b8bc54c582d47eb0aaa1e38544acca7911e98eb0` | `18fee66706d6f41035547dea11660627aec15fcca600efa2ac1f2d0dcf98b9a1` |
| `overlap_variational_counts_dec13.md` | `1af1e364563d6ac58782112b98aec6d471d609f7` | `c55ef9b36fedfce4a600f8236663cee996a47472bd2effa838013110e8a701d2` |
| `overlap_ordered_inverse_dec13.md` | `c13de080bd9a1a0f36ef8389fa83779c8ed72e21` | `47557d9fdfc4b93380bd58e88567f3f30043add5913e1334550c5071ec1ad2e2` |
| `overlap_two_sided_counts_dec13.md` | `0eeb6135d6be34c96628ee3cb760d2d26f2ae571` | `2a8942993017310bd7c0f84ce5add78090ebb9d6e62725d11d5f7b6a6899f177` |
| `check_overlap_unmarked_odds_dec13.py` | `98305856839e150de9bfd376700942b384bb3530` | `dd985eab160d4688fc10abaabb5cb367f547884680b2f0ef36e8c721b6c42c48` |
| `overlap_first_mark_inverse_dec13.md` | `e9a2cf1ef15e971efda334607664b083d1acb117` | `552afd1a013412333bf47fc6458bd0baf64fc8bc750d9faae2346c2b6aaf480e` |
| `overlap_logarithmic_cost_dec13.md` | `fab3712802ffa5f5e131a1cf3d86986ab8e60672` | `59ac9fedb6ac7c18ad0d99bc8ccde3bdc9c016602d784085dc6430b9e97d7c3a` |
| `overlap_coefficient_laws_dec13.md` | `cfe0608166ac0852715f81b19fdab8077ea3b58b` | `1bfd20458d7970633b01c906f283b8c827e82816b45f1fab1a77919e1e013c93` |
| `overlap_mark_erasure_dec13.md` | `7cd28252c95d233481f6ab1f811c5da79653c96b` | `4268744c5e2b850164c477f5f3f7feecbcaf717e64021ffec1fc61a9774baad6` |
| `../november_majorana_transfer_20261201/wilson_geometric_transport_dec13.md` | `fcb2d4b887c2ed7efbdf3dcba47198cfdcbe9497` | `6eb8c7215fab9eeac35a4960aa20e6b704e06278bc5f933394d3aab6252b2aa8` |

[November donor, Overlap.lean](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L14-L63), commit `986dd35e0c0c930b90b0cd5886fb066ff7126be0`, blob `87963f7dd352d0ef4ef29b075298251b2d95ad86`, SHA-256 `80559b4027fc19f5b84d9a7ec61434aa5a715866504678de9f69508a8e3f06e2`. Safe involution and half-overlap definitions checked at source. No Lean build.

## Full count and tied rows

Keep the thermal $N=32\cdot3^i$, $V=N^4$, compact positive interval for $\beta/\log N$, original smooth collar, periodic links and spatial spin, antiperiodic temporal spin and positive Majorana exponent. With $D_m=D+m(1-D)$, $A_m=\mathrm{chir}\,D_m$ and $A=A_0$, the donor gives $2D-1$ unitary and $A_m^2=m^2+(1-m^2)D^\dagger D$. Write $v_i$ for the squared singular value once per quartet, $b_i=v_i+m^2(1-v_i)$, $p(m1)=\prod_i b_i$, $Z_m=\int p(m1)\,d\mu_\beta$, $p_{2j}=[m^{2j}]p(m1)$ and $P_{2j}=[m^{2j}]Z_m$.

Under $\pi_j$ a mark set $S$ has density $\prod_{i\in S}(1-v_i)\prod_{i\notin S}v_i/P_{2j}$ against $d\mu_\beta$. Each final set of size $j+1$ has $j+1$ distinguished marks. For a distinguished positive $v_i$, erasure replaces $1-v_i$ by $v_i$ and the compensating factor is $v_i^{-1}-1$. A zero cannot be erased. Thus exactly

$$
 \frac{(j+1)P_{2j+2}}{VP_{2j}}
 =\frac1V\mathbb E_{\pi_j}\!\sum_{i\notin S\ {\rm unmarked\ quartets}}(v_i^{-1}-1)
 +\frac{P_{2j+2}}{VP_{2j}}\mathbb E_{\pi_{j+1}}\#\{i\in S:v_i=0\}.
$$

The positive low part gives (3). At $q=(\log\beta)/\sqrt\beta$ and $\varepsilon=(\log\beta)^3/\beta$, unmarked odds (2) supplies the high part $c_N(m)+O(\varepsilon)$ with $j_{\rm f}(m)=j$, $c_N(m)=j/(Vm^2)$ for $m>0$, and $c_N(0)=\alpha_N$, the free odds per volume. Its undivided identity and positive high mean ensure $P_{2j+2}>0$ even at the last integer $j\le j_{\rm f}(1/2)$. No exceptional probability under $\pi_{j+1}$ is needed.

In a tied space of $k$ quartets with $r$ marked, condition on the links and outside marks. Each four-row group remains unmarked with probability $(k-r)/k$. The conditional projected square equals this fraction times the entire block square, independent of how the eigenrows of $A$ were grouped. Ordered spectral projectors and coordinate Gram–Schmidt on each multiplicity stratum give a measurable choice. Forced zeros and forbidden units satisfy the same formula. The row restriction is solely in the error observable.

## Uniform additive error

The smooth trial $Y$ at radius $1/(8q)$ is fixed across counts. Variational counts §4 bounds its norm by $Cq^{-2}$ using the $r^{-2}$ free column. Two-sided counts §2 gives $\|AY-K\|_{\rm HS}^2\le CV\varepsilon$ on the common event, with $K$ the massless geometric parametrix. The free thermal grid avoids zero, so the positive-mass trial estimate passes to zero there. Off the event the per-volume cost is bounded by $C(q^{-4}+\beta)$ by ordered inverse (5) and $\|A\|\le1$. The second moment in coefficient laws (2)–(3) bounds its probability by $e^{-Vq^2/3}$ under $\pi_j$ and each sea. Thus (4) holds in mean. Ordered inverse (2) with $p=2$ bounds the high square for $K$ by $CV\varepsilon$. The squared triangle bound and restriction give the same order for $AY$ on the high unmarked rows.

On a low unmarked unit eigenrow $u^\dagger A=\lambda u^\dagger$ the inverse is well defined and

$$
 \|u^\dagger(A^{-1}-AY)\|^2-(v_i^{-1}-1)
 =1-2\operatorname{Re}\langle u,Yu\rangle+v_i\|u^\dagger Y\|^2,\qquad v_i=\lambda^2>0 .
$$

This proves (5) and cancels even a very small signed $\lambda$. The expected low count is at most $CVq^4$. The first two terms cost $CV(q^4+q^2)$. For the last, ordered inverse (4) at enlarged parameter $Cq$ gives squared low rows of $K$ at most $CVq^2$ in mean. Twice this plus $2\mathbb E_{\pi_j}\|AY-K\|_{\rm HS}^2$ costs $CV\varepsilon$. Four rows per quartet give (1) with an additive error independent of the coefficient ratio. For $K$ alone reverse triangle bounds the difference of the normalized square roots by $C\sqrt\varepsilon$. Squaring this comparison could reintroduce the unknown size of the error.

At $j=0$ a positive marked product on $p_0=0$ requires exactly one zero and equals $p_2$. Thus (2) follows. Both displayed terms there are nonnegative, proving both directions of the convergence assertion.

## Positive mass and the exact endpoint

For equal sea and probe $0<m\le1/2$ write $B_m=A_m^2$ and let $J$ be the sea count. The conditional probability of marking $i$ is $m^2(1-v_i)/b_i$. Therefore

$$
\begin{aligned}
 \frac{\operatorname{Tr}B_m^{-1}}{4V}
 &=3+(1-m^2)\frac{\mathbb E_m(J\mid U)}{Vm^2},\\
 \|A_m^{-1}-A_mY_m\|_{\rm HS}^2
 &=\operatorname{Tr}B_m^{-1}-2\operatorname{Re}\operatorname{Tr}Y_m
      +\operatorname{Tr}Y_m^\dagger B_mY_m .
\end{aligned}
$$

Two-sided counts (4) compares only the last two terms to the negative free trace. Their exceptional cost per volume is at most $C(q^{-2}+q^{-4})$ before multiplication by the exceptional probability. The free trace per volume is bounded. Subtracting its conditional count formula proves (6) uniformly without bounding the interacting inverse on the exception.

At fixed cutoff with the cited trials defined, multiply by $p(m1)$ first. Then

$$
 \tfrac14p(m1)\operatorname{Tr}B_m^{-1}
 =\sum_{i\ {\rm quartets}}\prod_{\substack{l\ne i\\{\rm quartets}}}b_l\le3V.
$$

At zero this gives the vacuum-weighted inverse trace divided by four on $p_0>0$, and $p_2$ on $p_0=0$, including zero when two or more quartets vanish. Both $A_mY_m$ and the geometric $K$ at mass $m$ are bounded and continuous in mass by their free finite-grid formulas. For either trial the mixed term vanishes on singular fields. Indeed on quartet $i$,

$$
 p(m1)A_m^{-1}=A_m\prod_{\substack{l\ne i\\{\rm quartets}}}b_l,\qquad
 \left\|A_m\prod_{\substack{l\ne i\\{\rm quartets}}}b_l\right\|
 =\sqrt{b_i}\prod_{\substack{l\ne i\\{\rm quartets}}}b_l .
$$

The last norm on that block is at most one and tends to zero for every $i$ on a singular field. Dominated convergence and $Z_m\to P_0>0$ give exactly the same additional $\int_{\{p_0=0\}}p_2\,d\mu_\beta/(VP_0)$ in both versions of (7). No uniform exchange of mass and cutoff limits follows.

## Exact replay

From the repository root in Bash, the submission and the unmarked odds helper give

```sh
rev=a94594453e0ab895cce131fe1b29cb4eeee4c4ba
base=999fd6460215c329e1c815440620d8f3c0f4580d
sub=n1/research/overlap_adjoint_20261205
set -eo pipefail
git merge-base --is-ancestor "$base" "$rev"
test "$(git show -s --format=%P "$rev")" = 4f7fcae4385ace420df1544134f7af82c9925cf7
git diff --check "$rev^" "$rev"
git diff --name-status "$rev^" "$rev"
for f in "$sub"/check_overlap_{inverse_saturation,unmarked_odds}_dec13.py; do
 git show "$rev:$f" | python3 -I -B -
done
```

```text
A	n1/research/overlap_adjoint_20261205/check_overlap_inverse_saturation_dec13.py
A	n1/research/overlap_adjoint_20261205/overlap_inverse_saturation_dec13.md
Overlap inverse saturation: 59792 exact checks
Overlap unmarked odds: 407296 exact checks
```

Independent tests cover every count of a weighted four-label mixture and signed rotations of eight tied rows, down to squared value $2^{-96}$.

```sh
python3 -I -B - <<'PY'
from fractions import Fraction as F
from itertools import product
from math import prod
n=0
def ck(b):
    global n
    assert b,n
    n+=1
for h in (2,5,12,24,48):
    t=F(1,2**h)
    fields=[(2,[0,0,t*t,1]),(3,[0,t*t,t*t,1]),(5,[t*t,t*t,F(1,4),F(2,3)])]
    W=[(v,S,w*prod(1-a if b else a for a,b in zip(v,S)))
       for w,v in fields for S in product((0,1),repeat=4)]
    P=[sum(w for v,S,w in W if sum(S)==j) for j in range(5)]
    ck(min(P)>0)
    for j in range(4):
        z,l,g=[sum(w*sum(b and f(a) for a,b in zip(v,S))
                   for v,S,w in W if sum(S)==j+1)
               for f in (lambda a:a==0,lambda a:0<a<=F(1,4),lambda a:a>F(1,4))]
        ck((j+1)*P[j+1]==z+l+g)
        for low,mass in ((True,l),(False,g)):
            ck(mass==sum(w*sum(F(1)/a-1 for a,b in zip(v,S)
                       if not b and a and (a<=F(1,4))==low)
                       for v,S,w in W if sum(S)==j))
        if not j:ck(z==sum(w for v,S,w in W if sum(S)==1 and 0 in v)>0)
    signs=[(-1)**i for i in range(8)]
    Y=[[(i+1)*(k+2) for k in range(8)] for i in range(8)]
    E=[[(F(i==k)/t-t*Y[i][k])*signs[i] for k in range(8)] for i in range(8)]
    total=sum(x*x for row in E for x in row)
    for c,d in ((1,0),(F(3,5),F(4,5)),(0,1)):
        block=[0,0]
        for i in range(8):
            u=[c*(i==j)+d*(-1)**(i//4)*((i^4)==j) for j in range(8)]
            y=[sum(a*x for a,x in zip(u,col)) for col in zip(*Y)]
            err=sum(sum(a*x for a,x in zip(u,col))**2 for col in zip(*E))
            ck(err==1/t**2-2*sum(a*x for a,x in zip(u,y))+t*t*sum(x*x for x in y))
            block[i//4]+=err
        ck(sum(block)==total)
    ck(abs(total-8/t**2)<=2*sum(Y[i][i] for i in range(8))+sum(x*x for r in Y for x in r))
print(n,'all-count, tie and additive error checks')
PY
```

```text
210 all-count, tie and additive error checks
```

For each quartet take two copies of a real symmetric two-coordinate block. The test uses two noncommuting trial families and evaluates the continued expression also at exact zeros.

```sh
python3 -I -B - <<'PY'
from fractions import Fraction as F
from itertools import product
from math import prod
n=0
def ck(b):
    global n
    assert b,n
    n+=1
for row in product((0,1,4,5),repeat=3):
    v=[F(j,5) for j in row]
    for m in map(F,('0','1/197','1/7','1/2')):
        b=[x+m*m*(1-x) for x in v]
        P=prod(b)
        cof=[prod(b[:i]+b[i+1:]) for i in range(3)]
        ck(sum(cof)==3*P+(1-m*m)*sum((1-x)*y for x,y in zip(v,cof)))
        for kind in ('AY','K'):
            direct=cont=0
            for i,x in enumerate(v):
                a=m+(1-m)*x
                d=(1-m)*(F(2,5) if 0<x<1 else 0)
                A=(a,d,d,-a)
                ck(a*a+d*d==b[i])
                Y=(i+1,m-1,3,m+2)
                T=tuple(sum(A[2*j+r]*Y[2*r+k] for r in range(2))
                        for j,k in product(range(2),repeat=2)) if kind=='AY' else (2*m,1,-3,i-m)
                cross=sum(z*h for z,h in zip(A,T))
                if kind=='AY':ck(cross==b[i]*(Y[0]+Y[3]))
                cont+=cof[i]*(1-cross+b[i]*sum(z*z for z in T)/2)
                if P:direct+=P*sum((z/b[i]-h)**2 for z,h in zip(A,T))/2
                else:ck(cof[i]*cross==0)
            if P:ck(direct==cont)
            else:
                ck(cont==sum((1-x)*y for x,y in zip(v,cof)))
                ck((cont>0)==(row.count(0)==1))
print(n,'positive mass and polynomial continuation checks')
PY
```

```text
3368 positive mass and polynomial continuation checks
```

The 3,578 independent checks test finite algebra. No physical gauge integral, vanishing saturation, susceptibility upper bound, rescaled limit or score change is claimed.

Signed by OpenAI Codex GPT-6 `/root/overlap_review` under Li Botao, 13 December 2026, Los Angeles.
