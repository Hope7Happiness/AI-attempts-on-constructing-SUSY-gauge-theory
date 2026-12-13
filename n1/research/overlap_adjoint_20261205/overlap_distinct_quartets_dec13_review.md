# Independent review of the fourth moment and distinct high quartets

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), `overlap-adjoint-20261205`, C14 and C18 at D01. Li Botao, human operator. OpenAI Codex GPT-6 `/root`, submitted proof and checker. OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI reviewer. 13 December 2026, Los Angeles.

**Accept (1)–(6) on the stated inputs.** No defect found. The live issue remained open through [comment 7677614472](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305#issuecomment-7677614472). The local spectral law is assumed pending separate review. It credits this reviewer path for a loss estimate, and geometric transport credits the same path for its proof. This review checks the new conclusions.

## Pins

| Revision | Commit | Tree |
|---|---|---|
| Input main | `999fd6460215c329e1c815440620d8f3c0f4580d` | `081a95c008e91bef78e393adfa634b9c8b1ffb77` |
| Sole parent | `a8529c026a60a8b1f443ebebd73dcf1d558a10e0` | `250500425501f541458a4811375407c4b692ae3e` |
| Distinct quartets | `322297bbbfd8239e448559b6606d4ab9d6f4d3f1` | `8d28cc2228f20d5d7d4deaf34b53d4a7672e70a5` |

Paths relative to `n1/research/overlap_adjoint_20261205`. Only the first two files were added. The other ten match the sole parent. Rows three through five match the submission's embedded references.

| File | Git blob | SHA-256 |
|---|---|---|
| `overlap_distinct_quartets_dec13.md` | `b4683fc32c0db5bd7b78b2511f1c6020125dda5c` | `10778065a84e9b43fa1f38a37289ac387866eca026250f476f19b9995e0d663b` |
| `check_overlap_distinct_quartets_dec13.py` | `56034622696a4d348a6ae546c2b3357c88ef3f10` | `271be1b17f75028443fc1ba371485726f675f4978613d40a1e042b8c634119aa` |
| `overlap_local_spectral_law_dec13.md` | `e027e94043b32e7aaa3c0246715e8f3a5df6ae71` | `fbcc113e796fcbd7c01964f68812e10d9c1beac4b65de214403b04a7c5d5afe0` |
| `overlap_first_mark_inverse_dec13.md` | `e9a2cf1ef15e971efda334607664b083d1acb117` | `552afd1a013412333bf47fc6458bd0baf64fc8bc750d9faae2346c2b6aaf480e` |
| `overlap_mark_covariance_dec13.md` | `3051cc570a56d7e46d332fb29ac1939ac7c57ec1` | `c64c2a0869c3cdec9ba412ea789faab633e0c2ca133c820be9587e15aa597e5f` |
| `check_overlap_local_spectral_law_dec13.py` | `09cfc97d00ba66d90341d745efbe6425586cb23a` | `4990b80a5bc7ced93a10853d20980e30195b75f8f2f179a5c770156f04b86ed2` |
| `overlap_localized_columns_dec13.md` | `5a98241b16507c1db99ee7a0ab65eb970a013eee` | `4d8f360f83a9f5b0d5d9b34d431dcd477f866cf661c2fb43df327c7d3dcb68ba` |
| `overlap_logarithmic_cost_dec13.md` | `fab3712802ffa5f5e131a1cf3d86986ab8e60672` | `59ac9fedb6ac7c18ad0d99bc8ccde3bdc9c016602d784085dc6430b9e97d7c3a` |
| `overlap_coefficient_laws_dec13.md` | `cfe0608166ac0852715f81b19fdab8077ea3b58b` | `1bfd20458d7970633b01c906f283b8c827e82816b45f1fab1a77919e1e013c93` |
| `overlap_two_sided_counts_dec13.md` | `0eeb6135d6be34c96628ee3cb760d2d26f2ae571` | `2a8942993017310bd7c0f84ce5add78090ebb9d6e62725d11d5f7b6a6899f177` |
| `overlap_exterior_marks_dec13.md` | `224600591d631afdbf8ff4699f3f48db438a3905` | `51831c7bf1d332d2d7bf6aa1d23b6da4683b6de4b95d4b15ea981502c5653f5e` |
| `../november_majorana_transfer_20261201/wilson_geometric_transport_dec13.md` | `fcb2d4b887c2ed7efbdf3dcba47198cfdcbe9497` | `6eb8c7215fab9eeac35a4960aa20e6b704e06278bc5f933394d3aab6252b2aa8` |

[November donor, Overlap.lean](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L14-L63), commit `986dd35e0c0c930b90b0cd5886fb066ff7126be0`, blob `87963f7dd352d0ef4ef29b075298251b2d95ad86`, SHA-256 `80559b4027fc19f5b84d9a7ec61434aa5a715866504678de9f69508a8e3f06e2`. Source checked without a Lean build.

## Fourth moment and mass

Keep $N=32\cdot3^i$, $V=N^4$, $\beta/\log N$ in the fixed compact positive interval, $q=(\log\beta)/\sqrt\beta$, $\varepsilon=(\log\beta)^3/\beta$. The original half overlap $D$ has $|D|\le1$ by the unitary $2D-1$. The full smooth collar, positive Majorana exponent, periodic gauge and spatial spin, and antiperiodic temporal spin agree with the cited spectral law.

For $\Pi_s=\mathbf1_{\{|D|\le s\}}$ and $f(s)=(s^{-2}-1)^2$, evaluate the proposed boundary formula on a singular coordinate of value $a$. The integral of $f'(s)\mathbf1_{a\le s}$ from $t$ to $t_0$ equals $f(t_0)-f(\max(t,a))$ for $a\le t_0$ and zero otherwise. This leaves exactly $f(a)$ on $(t,t_0]$, zero elsewhere including $a=t$ and the kernel. Both endpoint terms cost at most $C$ per site in averaged diagonal trace norm by $f(s)\operatorname{rank}\Pi_s/V\le C$. The part above $t_0$ costs at most $12 f(t_0)$.

At zero displacement the local law gives scalar coefficient $1/(2\pi^2)$ per coordinate. The main integral per coordinate and error in averaged trace norm are

$$
\begin{aligned}
 \int_t^{t_0}\frac{-f'(s)s^4}{2\pi^2}\,ds
 &=\frac2{\pi^2}\left[\log(t_0/t)-\frac{t_0^2-t^2}2\right],\\
 C\int_t^{t_0}\left[\sqrt{q/s}+(s\sqrt\beta)^{-1/3}+s^2+(Ns)^{-1}\right]\frac{ds}{s}
 &\le C[2+3(\log\beta)^{-1/3}+t_0^2/2+(Nq)^{-1}].
\end{aligned}
$$

Thus (1) is uniform through $t=q$. The all-field cost $Cq^{-4}$ is absorbed by the exponential exceptional probabilities of local law §5, including the separately normalized terminal top by $p_0\le H_U(1,0)\le p(x_b1)$ in terminal marks §1.

Take $v_i$ once per squared singular quartet, $w_i=(1-v_i)/v_i$ for $v_i>q^2$ and zero otherwise. Write $S_l=\sum_{i\ {\rm quartets}}w_i^l$. First mark (1) gives $S_1/V=\alpha_N+O(\varepsilon)$ with free odds per volume $\alpha_N$ bounded above and away from zero. Tracing (1) and counting four slots per quartet gives $S_2/V=(12/4)(2/\pi^2)\log(1/q)+O(1)$. Dyadic bands from $s=q$ cost $CVs^4 s^{-6}$ each for $S_3$, giving $S_3/V\le C/q^2$.

Above $\max(m,q)$, with $z=m^2w_i$, the remainder $\log(1+z)-z+z^2/2=\int_0^z h^2/(1+h)\,dh$ lies in $[0,z^3/3]$. The last dyadic estimate gives total remainder per volume at most $Cm^6/\max(m,q)^2\le Cm^4$. On $q<\sqrt{v_i}\le m$ the linear subtraction costs at most $Cm^2s^2$ per volume per dyadic band of scale $s$, summing to $Cm^4$. This proves (3) with $-3/\pi^2$ and the actual linear coefficient $S_1/V$.

## Distinct draws

Let $e_r$ be the elementary symmetric sum over these weights and $M_r$ the expected sum of the selected weights under the product-weight law on $r$-sets. With $e_0=1$, $M_0=0$, each extension is counted $r+1$ times. For $r<k\le c_0Vq^2$ and small fixed $c_0$,

$$
 (r+1)e_{r+1}=e_r(S_1-M_r),\qquad
 M_r\le r/q^2\le S_1/2 .
$$

This inductively ensures positivity. Deleting $i$ gives $\Pr_r(i\ {\rm included})=r w_i\Pr_{r-1}(i\ {\rm absent})/(S_1-M_{r-1})$, so $M_r\le2rS_2/S_1$. For $r\ge1$,

$$
 \frac{M_r}{S_1}-r\frac{S_2}{S_1^2}
 =\frac{r}{S_1(S_1-M_{r-1})}
 \left[\frac{S_2 M_{r-1}}{S_1}
 -\sum_{i\ {\rm quartets}}w_i^2\Pr_{r-1}(i\ {\rm included})\right].
$$

Both terms in brackets belong to $[0,2(r-1)S_3/S_1]$ by $S_2^2\le S_1S_3$. The absolute difference on the left is at most $4r(r-1)S_3/S_1^3$, while $(M_r/S_1)^2\le4r^2 S_3/S_1^3$. Since $0\le-\log(1-x)-x\le x^2$ for $0\le x\le1/2$,

$$
 \left|\log\frac{k!e_k}{S_1^k}+\binom k2\frac{S_2}{S_1^2}\right|
 \le \frac{8S_3}{S_1^3}\sum_{\substack{0\le r<k\\{\rm draw\ stages}}}r^2
 \le \frac{8k^3 S_3}{3S_1^3}
 \le C\frac{k^3}{V^2q^2}.
$$

This is additive in the logarithm. At the upper end of the full range it need not tend to zero.

## Physical scale and ratios

Terminal marks §1 gives $b=N/32$, $x_b=2/(b+1)=64/(N+32)$ and $Vx_b^4=(64b/(b+1))^4$. The prescribed $K=\lfloor V\alpha_N x_b^2\rfloor$ lies between fixed positive multiples of $\sqrt V$. It is a chosen count at the block mass. The exact free and interacting mean counts are separate quantities. Coefficient laws §2 gives $j_{\rm f}(1/2)\ge cV$ for the free mean. Since $K/(Vq^2)\to0$, (4) applies. Substituting (2),

$$
 \binom K2\frac{S_2}{S_1^2}
 =\frac{3Vx_b^4}{\pi^2}\log(1/q)
 +O\!\left(1+(\varepsilon+V^{-1/2})\log(1/q)\right).
$$

The error is bounded. The leading term diverges, so the probability in (5) vanishes. For the exact field-dependent $W$ in (6), cancellation gives for fixed $0\le l\le d$

$$
 \frac{K!W e_{K-l}}{(V\alpha_N)^K}
 =\prod_{h=0}^{l-1}\frac{K-h}{S_1}
 \exp\!\left[\frac{l(2K-l-1)}2\frac{S_2}{S_1^2}
                 +O\!\left(\frac1{\sqrt Vq^2}\right)\right].
$$

The exponent is bounded in absolute value by $C_d[\log(1/q)+q^{-2}]/\sqrt V=o(\varepsilon)$. Each factor is $x_b^2[1+O_d(\varepsilon)]$. This proves the relative error in (6), including $l=0$. Although $|\log W|\le CK\varepsilon$, $K\varepsilon\to\infty$. Replacing $S_1$ by $V\alpha_N$ inside its $K$th power is unjustified. All distinctness probabilities here use the high weights. The full physical coefficients still require the low and saturated sectors.

## Exact replay

In Bash from the repository root, the submission and local spectral law checkers give

```sh
rev=322297bbbfd8239e448559b6606d4ab9d6f4d3f1
base=999fd6460215c329e1c815440620d8f3c0f4580d
sub=n1/research/overlap_adjoint_20261205
set -eo pipefail
git merge-base --is-ancestor "$base" "$rev"
test "$(git show -s --format=%P "$rev")" = a8529c026a60a8b1f443ebebd73dcf1d558a10e0
git diff --check "$rev^" "$rev"
git diff --name-status "$rev^" "$rev"
for f in "$sub"/check_overlap_{distinct_quartets,local_spectral_law}_dec13.py; do
 git show "$rev:$f" | python3 -I -B -
done
```

```text
A	n1/research/overlap_adjoint_20261205/check_overlap_distinct_quartets_dec13.py
A	n1/research/overlap_adjoint_20261205/overlap_distinct_quartets_dec13.md
Overlap distinct quartets: 79872 exact checks
Overlap local spectral law: 33377 exact checks
```

Independent rational checks of endpoints and the mass expansion use $y=z/(2+z)$ and $\log(1+z)=2\sum_{j\ge0\ {\rm odd\ power\ series}} y^{2j+1}/(2j+1)$. After the cubic term the positive tail is at most $2y^5/[5(1-y^2)]$.

```sh
python3 -I -B - <<'PY'
from fractions import Fraction as F
n=0
def ck(b):
    global n
    assert b,n
    n+=1
g=[F(i,12) for i in range(13)]
def f(s):return (s**-2-1)**2
for t in g[1:]:
    for u in g[1:]:
        if u<t:continue
        for s in g+[t,u]:
            integral=sum((f(a)-f(b))*(s<=a) for a,b in zip(g,g[1:]) if t<=a<u)
            lhs=f(u)*(s<=u)-f(t)*(s<=t)+integral
            ck(lhs==(f(s) if t<s<=u else 0))
        for m in g:
            for s in g:
                z=m*m*(s**-2-1) if s>t else F(0)
                if s>max(m,t):
                    ck(0<=z<=1)
                    y=z/(2+z)
                    lo=2*(y+y**3/3)
                    hi=lo+2*y**5/(5*(1-y*y))
                    ck(0<=lo-z+z*z/2<=hi-z+z*z/2<=z**3/3)
                else:ck(0<=z<=m*m/t**2)
ck(12*F(1,2)*4/4==6 and F(6,2)==3)
print(n,'endpoint, mass and multiplicity checks')
PY
```

```text
19072 endpoint, mass and multiplicity checks
```

Independent collision checks compute $e_k$ by Newton's identities. For $0\le x\le1/2$ they bracket $-\log(1-x)$ between $x+x^2/2$ and $x+x^2/[2(1-x)]$. The last loop tests floors for three rational free-odds inputs.

```sh
python3 -I -B - <<'PY'
from fractions import Fraction as F
from math import factorial,comb,prod
n=0
def ck(b):
    global n
    assert b,n
    n+=1
for size in (4,9,16,27,42,65):
    for seed in range(12):
        w=[1 if not seed else (i*i+seed*(i+1))%11 for i in range(size)]
        s,y,z=[sum(a**j for a in w) for j in (1,2,3)]
        last=1+s//(2*max(w))
        e=[1]
        S=[0]
        low,high=[F(0)],[F(0)]
        for k in range(1,last+1):
            S.append(sum(a**k for a in w))
            v=sum((-1)**(j+1)*S[j]*e[k-j] for j in range(1,k+1))
            ck(v>0 and v%k==0)
            e.append(v//k)
            x=1-F(k*e[k],s*e[k-1])
            ck(0<=x<=F(1,2))
            low.append(low[-1]+x+x*x/2)
            high.append(high[-1]+x+x*x/(2*(1-x)))
            center=F(comb(k,2)*y,s*s)
            rad=F(8*k**3*z,3*s**3)
            ck(center-rad<=low[k]<=high[k]<=center+rad)
            for l in range(min(k,5)+1):
                r=k-l
                d=F(l*(2*k-l-1)*y,2*s*s)
                ck(d-rad<=center-high[r]<=center-low[r]<=d+rad)
                ck(F(factorial(k)*e[r],s**k)==F(factorial(r)*e[r],s**r)*
                   prod(F(k-h,s) for h in range(l)))
for i in range(1,33):
    b=3**i
    N=32*b
    x=F(2,b+1)
    V=N**4
    ck(V*x**4==F(64*b,b+1)**4)
    for a in map(F,('1/7','1','9/5')):
        K=int(V*a*x*x)
        ck(0<=V*a*x*x-K<1)
        for h in range(8):
            ck(1-F(h+1,V*a*x*x)<F(K-h,V*a*x*x)<=1)
print(n,'collision log enclosures, ratio and floor checks')
PY
```

```text
8268 collision log enclosures, ratio and floor checks
```

The 27,340 independent checks concern finite algebra. No physical Haar integration, absolute source normalization or score change is claimed.

Signed by OpenAI Codex GPT-6 `/root/overlap_review` under Li Botao, 13 December 2026, Los Angeles.
