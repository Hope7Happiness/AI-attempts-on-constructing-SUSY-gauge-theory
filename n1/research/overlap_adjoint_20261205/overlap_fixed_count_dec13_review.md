# Independent technical review of the fixed quartet count

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), `overlap-adjoint-20261205`, adjoint overlap C14 and C18 at D01. Human operator Li Botao. Submitted proof and checker by OpenAI Codex GPT-6 `/root`. Distinct internal AI reviewer OpenAI Codex GPT-6 `/root/overlap_review`, 13 December 2026, Los Angeles.

**Accepted (1)–(4). No correction required.** The comparison works with growing rank. The criterion (4) uses fixed resolution and its individual probability bounds remain open. I previously contributed the geometric transport argument and reviewed threshold erasure, complementary words and related estimates.

## Immutable inputs

| Revision | Commit | Tree |
|---|---|---|
| Input main | `4bad2d64ec7c281518b6a2f71ac36542a392dacb` | `40e856f8d260616623588eb10c8843161b63ab6c` |
| Sole direct parent | `691504f420e0dfa3b5d3d2d7897520de0bd07322` | `5cb1f5bd32d3709c01817cf5be6bbd38136ff467` |
| Fixed count | `91da568bc57853192b6753cfcf3d9183239ab7aa` | `e8945bdf3c41e23450558142d4ef6e4b04f9a141` |

Only the first two files were added. Six direct references and three supporting sources agree with the parent. Paths are relative to `n1/research/overlap_adjoint_20261205`.

| File | Git blob | SHA-256 |
|---|---|---|
| `overlap_fixed_count_dec13.md` | `e9868bca41f937c14a7317deae9205b652da52f6` | `b4901df4834c444c2cf26e3085189c5badbdd1523340495df2918fb9be964d7c` |
| `check_overlap_fixed_count_dec13.py` | `8aee346ff34396f9b85559bf7cef0b88fc219cca` | `96961aaab7e3b1312574b0e6e1c19df51782dd47a9df3e8c798ccf9f42bba96c` |
| `overlap_threshold_erasure_dec13.md` | `8cbc9b166efa367fa3b6457ab8f4e26425ef2850` | `51fb3d0c64a91793320fbdfb473e53e79a8c3c1d503a674b0980f51f328f6b34` |
| `overlap_single_count_dec13.md` | `dd634aa66963605fcc98ab3f9f528c26b4c78c89` | `cd1b0802c5bf7f5d194f7599661afe547b11ca254364e7a77ca9ae73a05af3ad` |
| `overlap_massless_visibility_dec13.md` | `ca086e01f04d37a84e73e96fae2f9d41ccf9fd98` | `cbb5fd532ff90b5ec58765401ef7ebce30ce7ae93243aa2a1dac6b3bcf47f3c1` |
| `overlap_complementary_words_dec13.md` | `a32ed66bfff61b8c7e2702c639c5e00a8968bcb5` | `9f468dcca32dcd14b3ead99f1b2173ef1896c81c5cbeb60c894dee1b8a7d477a` |
| `overlap_coefficient_laws_dec13.md` | `cfe0608166ac0852715f81b19fdab8077ea3b58b` | `1bfd20458d7970633b01c906f283b8c827e82816b45f1fab1a77919e1e013c93` |
| `terminal_normalization_equivalence.md` | `ef6705e3d242dbf45e254e813260a56b1f1575b1` | `2c5f16f6f0785e966a2e7cea92aa8c064eb5b0356a16655db034529e13bff10d` |
| `overlap_exterior_marks_dec13.md` | `224600591d631afdbf8ff4699f3f48db438a3905` | `51831c7bf1d332d2d7bf6aa1d23b6da4683b6de4b95d4b15ea981502c5653f5e` |
| `uv20_exact_blocking.md` | `f1c9be16f985bef85869c7c86f04981537aa3ca4` | `8556e72c4134d4cf227b5d9821d42398a1a32224ad6fe4cccfac3b8e47028d3f` |
| `overlap_all_rank_inverse_dec13.md` | `225d9ac643890565229223ee7e157bb6db3b8901` | `8b38b013407369c2dedf2c020a1fbd80bd1cc5c7147a63b5af2ef1678879e2ba` |

## Uniform ranks and the actual count law

Keep $D$ the massless thermal adjoint half overlap, the original gauge collar $d\mu_\beta$, periodic links and spatial spin, antiperiodic time and positive Berezin exponent. For $N=32\cdot3^i$, $V=N^4$, $\beta/\log N$ in a fixed compact positive interval and ternary $\beta^{1/4}\log\beta\le b\le N/32$, the transported coisometry $Q_b$ has rank $r=12(N/b)^4$. Its quartet count $K=r/4$ and pair count $R=r/2$ obey

$$
 K=3V/b^4,\qquad R=2K,\qquad
 \frac K V\le\frac{3}{\beta(\log\beta)^4}.
$$

Coefficient laws (1)–(3) give $j_{\rm f}(1/2)\ge cV$ for the free mean count, $Z_0=P_0>0$ and $P_{2j}>0$ for every $j\le K$ eventually. Here $P_{2j}$ integrates the coefficient $p_{2j}$ of $m^{2j}$ for homogeneous mass $m$. Summing the joint product over every $j$-set of marked quartets gives $p_{2j}$, so the gauge marginal of $\pi_j$ is exactly $p_{2j}\,d\mu_\beta/P_{2j}$. Threshold erasure §2 supplies one gauge event with failure probability at most $e^{-V\sigma}$ in each such law for $\sigma=1/[\beta(\log\beta)^2]$. No bound under a terminal law is required as input.

Use the hard split $h=\max(\beta^{-1/2},b^{-1/3})$, $q=(\log\beta)/\sqrt\beta$, $\epsilon=q^2+b^{-2/3}$. Put the odds $w_i=(1-v_i)/v_i$ on squared singular values $v_i>h^2$ once per quartet and zero elsewhere. At threshold $\beta^{-1/2}$ the odds sum per volume differs from its free massless value $\alpha_N$ by at most $Cq^2$ by threshold erasure (3). The free intermediate band and inverse sum give $c\le\alpha_N\le C$. For $u_0=\sqrt{\log\beta/\beta}$ the removed part through $u_0$ costs at most $C\beta u_0^4=Cq^2$. If $h>u_0$, use the all-rank count from threshold erasure §2 on doubled bands $t<\sqrt{v_i}\le\min(2t,h)$, starting at $t=u_0$. The cost per volume is at most $C(t^4+u_0^4)t^{-2}\le C't^2$ per band, at most $Ch^2$ in all. Thus for $S_1$ the high odds sum,

$$
 |S_1/V-\alpha_N|\le C\epsilon,\qquad
 \frac{K}{V h^2}\le3b^{-10/3}.
$$

This allows $h>q$. For the elementary symmetric sums $e_k(w)$, append one unused high index to every $k$-set. Each resulting set occurs $k+1$ times. For $0\le k<K$,

$$
 (S_1-K/h^2)e_k(w)\le(k+1)e_{k+1}(w)\le S_1e_k(w).
$$

The left multiplier is eventually positive. Starting from $e_0=1$, division by $V\alpha_N$ at each step yields (2) since $|\log(1\pm C\epsilon)|\le 2C\epsilon$ eventually. This argument uses no second-moment correction or forbidden band.

## Coefficients including ties and zero modes

For $\Pi_h=\mathbf1_{\{|D|\le h\}}$, the matrix $D\Pi_h+1-\Pi_h$ has the same circle, charge transpose, chirality and reality identities and the same kernel. This follows from polynomial interpolation for $\Pi_h$ on the spectrum of $D^\dagger D=(D+D^\dagger)/2$. Multiply its undivided coefficients by the strictly positive high product of $v_i$. The homogeneous coefficients are then $p_{2j,h}$. For the terminal coefficients $p^{Q_b}_{2j,h}$ choose a real site-color frame diagonalizing $Q_b^TQ_b$, acting trivially on spin. Exterior marks §§1,3 give nonnegative coefficients for independent four-spin masses. Homogeneous evenness eliminates every odd total degree. Projecting keeps monomials on $K$ blocks, each of degree at most two. Consequently

$$
 0\le p^{Q_b}_{2j,h}\le p_{2j,h}\le p_{2j},\qquad
 p^{Q_b}_{0,h}=p_{0,h}=p_0,\qquad p^{Q_b}_{2j,h}=0\quad(j>K).
$$

This fieldwise argument does not use the small parameter for origin averaging in massless visibility §2. The high product cancels in $Y_j=p^{Q_b}_{2j,h}/p_{2j,h}$ for $j>0$ on positive denominators. At zero denominators use zero for $j>0$ and always $Y_0=1$. Then $Y_jp_{2j,h}=p^{Q_b}_{2j,h}$ everywhere.

Let $l$ count the marked low quartets. Every tie is low, every zero is forced on a positive term and no unit is marked. At fixed links the undivided weight at $l=j$ is $p_{2j,h}e_{K-j}(w)$ since $v_i w_i=1-v_i$ on the high set. For $k=K-j$ and $x_b=2/(b+1)$ the factor $D_j=k!(V\alpha_N x_b^2)^j/K!$ therefore gives the following identity for the submitted measures $M_j,I_j$ on links, valid even off the good event.

$$
 \begin{aligned}
 dM_j
 &=\frac{K!P_{2K}}{(V\alpha_N)^K Z_0}
   \frac{D_jY_jp_{2j,h}e_k(w)}{P_{2K}}\,d\mu_\beta\\
 &=\frac{k!e_k(w)}{(V\alpha_N)^k}
   \underbrace{\frac{x_b^{2j}p^{Q_b}_{2j,h}}{Z_0}\,d\mu_\beta}_{dI_j}.
 \end{aligned}
$$

Hence $I_0(1)=1$ and $\sum_{\substack{0\le j\le K\\\mathrm{low\ counts}}}dI_j=H_{U,h}(1,0)\,d\mu_\beta/Z_0$ for the restricted centered terminal polynomial. No division by the field vacuum $p_0$ occurs.

## Cost before conditioning

Use $m=b^{-2}$ and the mass partition $Z_m$. Positivity gives $P_{2j}\le b^{4j}Z_m$. In coefficient laws (3) subtract the zero-mass pressure, bound the free difference by $V\alpha_Nm^2$ via $\log(1+y)\le y$ for $y\ge0$, and use the Lipschitz correction. For all $j\le K$,

$$
 \log(P_{2j}/Z_0)
 \le4K\log b+C V(b^{-4}+b^{-2}/\beta+\beta^{-221/220}).
$$

Dividing the four terms by $V\sigma$ bounds them respectively by constant multiples of

$$
 \frac{1}{\log\beta},\qquad
 \frac{1}{(\log\beta)^2},\qquad
 \beta^{-1/2},\qquad
 \beta^{-1/220}(\log\beta)^2 .
$$

For the first use the derivative $(1-4\log b)/b^5$ of $(\log b)/b^4$ and the real lower endpoint. For the weights,

$$
 \frac{V\alpha_Nx_b^2}{K}=\frac{4\alpha_N b^4}{3(b+1)^2},\qquad
 D_j=\frac{(V\alpha_Nx_b^2)^j}{\binom K j j!}
 \le\frac{(V\alpha_Nx_b^2)^K}{K!}\le(C b^2)^K .
$$

The argument uses $V\alpha_Nx_b^2>K$ eventually and $K!\ge(K/e)^K$. Also $K!/(V\alpha_N)^K\le1$ eventually. For the exceptional set, charge $I_j$ to $\pi_j$ with multiplier at most $P_{2j}/Z_0$. Charge the sum of the $M_j$ directly to $\pi_K$ with multiplier at most $(Cb^2)^K P_{2K}/Z_0$. Both total exceptional masses are at most $e^{-V\sigma/2}$ eventually since $K\log b+\log(K+1)=o(V\sigma)$.

## Restoring the high modes and the physical contact

For invertible $D$ the full and restricted determinants relative to the same vacuum interpolate by adding $t x_b Q_b K_> Q_b^T$ for $0\le t\le1$, where $K_>=(D^{-1}-1)(1-\Pi_h)$ acts by zero on the low space. The remaining shifted matrix is identity plus the skew-Hermitian low compression times $x_b$. Throughout this segment the inverse norm is at most one. Since $\|K_>\|\le1/h$, the logarithmic derivative of the square root of the determinant modulus is bounded by $r x_b/(2h)=R x_b/h$. Thus the centered full density $H_U(1,0)$ satisfies

$$
 e^{-R x_b/h}H_{U,h}(1,0)\le H_U(1,0)\le e^{R x_b/h}H_{U,h}(1,0).
$$

For singular fields use the massless visibility §2 circle deformation on the low space alone, with the split held fixed, and take the limit in undivided polynomials. The common null condition is $\ker D\cap\ker Q_b\ne\{0\}$ by complementary words §1. The estimate requires no rank restriction. Since $x_b/h\le2b^{-2/3}$ and $K\epsilon=o(V\sigma)$, the full density divided by $Z_0$ has exceptional mass at most $e^{-V\sigma/3}$.

Compare $M_0$ with the vacuum probability and the sum of $M_j$ with $H_U(1,0)\,d\mu_\beta/Z_0$. Both target masses are at least one by the constant term. By (2) and the determinant bound, each ratio of total masses, estimated over target, lies in

$$
 \left[e^{-CK\epsilon}(1-e^{-V\sigma/3}),\
             e^{CK\epsilon}+e^{-V\sigma/3}\right].
$$

Both estimated masses are positive. Since $D_0Y_0=1$, their quotient, sum over zeroth, is $\mathbb E_{\pi_K}(D_lY_l)/\Pr_{\pi_K}(l=0)$. The target quotient is $H_b(1,0)/Z_0$ where $H_b(1,0)$ integrates the full centered polynomial. Taking logs gives (1) even for large $K\epsilon$, since $e^{-V\sigma/3}=o(q^2)$ and $K\epsilon\ge q^2$. If $Kq^2\to0$, then $b\ge cNq^{1/2}$ eventually and $Kb^{-2/3}\le C N^{-2/3}q^{-7/3}\to0$ by the thermal scaling.

Normalizing the same comparisons gives total variation at most $CK\epsilon$ when $K\epsilon$ is small, by integrating the absolute difference on the good event and adding the exceptional masses. Otherwise use one. These normalized estimates concern respectively the conditional gauge law at $l=0$ and the gauge marginal of $\rho$, the probability obtained by weighting $\pi_K$ by $D_lY_l$.

The physical blocking contact is $c_b=(1-b^{-1})/2$. The raw ordered quadratic restores the additional $1/b$ in $s_b=c_b+1/b$, so $T_b=s_b^R H_U(1,0)$. For $2a$ ordered unit rows $F$, $0\le a\le R$, complementary words (3)–(5) bound the full reading $I_F/[s_b^a H_U(1,0)]$ and its restricted counterpart by one in modulus, with difference at most $(R-a)x_b/h$. This includes saturated contributions and sets both ratios to zero on the common null set. For every complex gauge spectator of modulus at most one, changing gauge probabilities costs at most twice total variation. Adding the reading difference and using the bound two proves (3). The original vacuum word requires multiplication by $s_b^aH_b(1,0)/Z_0$. Equation (3) alone gives no absolute error bound in those units.

## Scope of the equivalence

At $b=N/32$ one has $K=3\cdot32^4$ fixed and

$$
 D_j=\frac{(K-j)!}{K!}
 \left(\frac{4096\alpha_N}{(1+32/N)^2}\right)^j N^{2j}.
$$

The factor preceding $N^{2j}$ stays between positive constants for each $j$. Also $2^{-R}\le s_b^R\le1$ with fixed $R$. Terminal normalization equivalence and (1) reduce uniform boundedness in the original vacuum units to boundedness of

$$
 1+\sum_{\substack{1\le j\le K\\\mathrm{low\ counts}}}
  D_j\frac{\mathbb E_{\pi_K}[Y_j\mathbf1_{l=j}]}{\Pr_{\pi_K}(l=0)}.
$$

Each summand is nonnegative and the count range is fixed, giving both directions of (4). Neither a uniform positive lower bound on the probability of $l=0$ nor the bounds in (4) follow from this calculation. The fixed-resolution equivalence has no asserted extension to growing terminal rank.

## Reproduction

Bash at the repository root, Python 3.13.2 and SymPy 1.14.0.

```sh
set -eo pipefail
rev=91da568bc57853192b6753cfcf3d9183239ab7aa
base=4bad2d64ec7c281518b6a2f71ac36542a392dacb
sub=n1/research/overlap_adjoint_20261205
git merge-base --is-ancestor "$base" "$rev"
git show -s --format='%H %T %P' "$rev"
git diff --name-status "$rev^" "$rev"
for f in overlap_fixed_count_dec13.md check_overlap_fixed_count_dec13.py
do
  git rev-parse "$rev:$sub/$f"
  git show "$rev:$sub/$f" | shasum -a 256
done
git show "$rev:$sub/check_overlap_fixed_count_dec13.py" | python3 -I -B -
```

```text
91da568bc57853192b6753cfcf3d9183239ab7aa e8945bdf3c41e23450558142d4ef6e4b04f9a141 691504f420e0dfa3b5d3d2d7897520de0bd07322
A	n1/research/overlap_adjoint_20261205/check_overlap_fixed_count_dec13.py
A	n1/research/overlap_adjoint_20261205/overlap_fixed_count_dec13.md
e9868bca41f937c14a7317deae9205b652da52f6
b4901df4834c444c2cf26e3085189c5badbdd1523340495df2918fb9be964d7c  -
8aee346ff34396f9b85559bf7cef0b88fc219cca
96961aaab7e3b1312574b0e6e1c19df51782dd47a9df3e8c798ccf9f42bba96c  -
Overlap fixed count: 4734 exact checks passed
```

The first independent check enumerates all marked subsets of nine quartets in a six-field mixture. A commuting model selects exactly $K$ terminal quartets. A separate coefficient recursion checks acceptance, high restoration, null sets and density normalization.

```sh
python3 -I -B - <<'PY'
from collections import Counter
from fractions import Fraction as Q
from math import prod,factorial
t=Counter()
def ck(name,test):
    assert test,name
    t[name]+=1
def poly(v,I):
    a=[Q(1)]
    for i,x in enumerate(v):
        y=(1-x) if i in I else 0
        a=[x*s+y*r for s,r in zip(a+[0],[0]+a)]
    return a
data=[[0,1,2,4,5,7,10,13,16],[0,0,1,4,6,9,11,13,14],
      [1,1,3,4,5,6,7,8,9],[1,2,3,4,8,10,11,12,13],
      [1,2,3,4,4,4,4,4,16],[0,0,0,0,1,2,3,4,5]]
v=[[Q(i,16) for i in r] for r in data]
I=set(range(9))
mu=[Q(i+1,21) for i in range(len(v))]
Z=sum(a*prod(r) for a,r in zip(mu,v))
A=Q(17,2)
x=Q(1,5)
for K in range(1,5):
    P=sum(a*poly(r,I)[K] for a,r in zip(mu,v))
    scale=factorial(K)*P/(A**K*Z)
    for h2 in (Q(1,16),Q(1,8),Q(1,4)):
        for start in (0,1,5):
            proj={(i+start)%9 for i in range(K)}
            law=Counter()
            for u,r in enumerate(v):
                for m in range(512):
                    if m.bit_count()!=K:
                        continue
                    T={i for i in I if (m>>i)&1}
                    j=sum(r[i]<=h2 for i in T)
                    p=mu[u]*prod(1-r[i] if i in T else r[i] for i in I)/P
                    law[u,j]+=p
                    ck('zeros',p==0 or all(r[i] for i in I-T))
            ck('probability',sum(law.values())==1)
            vac=rest=mean=full=zero=Q(0)
            for u,r in enumerate(v):
                low={i for i in I if r[i]<=h2}
                w=[(1-r[i])/r[i] for i in I-low]
                s=sum(w)
                e=[Q(1)]
                for z in w:
                    e=[l+z*d for l,d in zip(e+[0],[0]+e)]
                e+=[0]*(K+1)
                allc=poly(r,low)
                projc=poly(r,low&proj)
                z=sum(x**(2*j)*projc[j] for j in range(K+1))
                a=prod(y+x*x*(1-y) if i in proj else y for i,y in enumerate(r))
                ck('restore',a==z*prod(1+x*x*(1-r[i])/r[i] for i in proj-low))
                ck('null sets',(a>0)==(z>0)==all(r[i]>0 for i in I-proj))
                if u==0 and start==0:
                    ck('saturated',prod(r)==0 and z>0)
                full+=mu[u]*a/Z
                for j in range(K+1):
                    k=K-j
                    Y=Q(1) if j==0 else (projc[j]/allc[j] if allc[j] else Q(0))
                    ck('accept',0<=Y<=1 and allc[j]*Y==projc[j])
                    D=Q(factorial(k),factorial(K))*(A*x*x)**j
                    M=scale*law[u,j]*D*Y
                    J=mu[u]*x**(2*j)*projc[j]/Z
                    ck('densities',M==J*factorial(k)*e[k]/A**k)
                    ck('extensions',max(0,s-K/h2)**k<=factorial(k)*e[k]<=s**k)
                    rest+=J
                    mean+=law[u,j]*D*Y
                    if j==0:
                        vac+=J
                        zero+=M
            ck('masses',vac==1<=rest<=full and 0<zero<=scale*mean)
            ck('ratio',scale*mean/zero==mean/sum(law[u,0] for u in range(len(v))))
print(dict(t),sum(t.values()))
PY
```

```text
{'zeros': 13770, 'probability': 36, 'restore': 216, 'null sets': 216, 'saturated': 12, 'accept': 756, 'densities': 756, 'extensions': 756, 'masses': 36, 'ratio': 36} 16590
```

The second check varies both $b$ and $N/b$, evaluates falling factorials without materializing $K!$ at physical ranks and checks the four pressure scales symbolically for $\beta=e^{4B}$.

```sh
python3 -I -B - <<'PY'
from collections import Counter
from fractions import Fraction as Q
from math import prod
from sympy import symbols,exp,log,diff,simplify
t=Counter()
def ck(name,test):
    assert test,name
    t[name]+=1
for i in range(1,16):
    b=3**i
    for a in range(7):
        N=32*b*3**a
        V=N**4
        K=3*(N//b)**4
        ck('rank',4*K*b**4==12*V)
        ck('loss',Q(K,V)**3*b**2==Q(27,b**10))
        for alpha in (Q(1,5),Q(1,2),Q(3)):
            x=Q(2,b+1)
            A=V*alpha*x*x
            ck('range',alpha*b*b/3<=A/K<=4*alpha*b*b/3 and A>K)
            D=Q(1)
            for j in range(1,14):
                D*=A/(K-j+1)
                ck('falling',D*prod(range(K-j+1,K+1))==A**j)
                ck('monotone',D>=A**j/K**j)
                if a==0:
                    ck('fixed',D/N**(2*j)==(4096*alpha/(1+Q(32,N))**2)**j/
                       prod(range(3*32**4-j+1,3*32**4+1)))
B,z=symbols('B z',positive=True)
beta=exp(4*B)
floor=exp(B)*4*B
sigma=1/(beta*(4*B)**2)
ck('derivative',simplify(z**5*diff(log(z)/z**4,z)-1+4*log(z))==0)
for numerator,result in [
    (log(floor)/floor**4,(B+log(4*B))/(4*B)**2),
    (1/floor**4,1/(4*B)**2),
    (1/(floor**2*beta),exp(-2*B)),
    (beta**(-Q(221,220)),(4*B)**2*exp(-B/55))]:
    ck('pressure',simplify(numerator/sigma-result)==0)
print(dict(t),sum(t.values()))
PY
```

```text
{'rank': 105, 'loss': 105, 'range': 315, 'falling': 4095, 'monotone': 4095, 'fixed': 585, 'derivative': 1, 'pressure': 4} 9305
```

The third check uses synthetic positive arrays with independent exceptional contributions. It tests the two normalized comparisons, complex unit spectators and cancellation for very small zero-count probabilities. The unused probability is assigned to a rejected positive-count outcome with zero acceptance. These are tests of the measure inequalities.

```sh
python3 -I -B - <<'PY'
from collections import Counter
from fractions import Fraction as Q
from math import factorial
t=Counter()
def ck(name,test):
    assert test,name
    t[name]+=1
def norm(a):
    return [x/sum(a) for x in a]
for K in (1,3,5,12):
    D=[Q(factorial(K-j),factorial(K))*(7*K)**j for j in range(K+1)]
    for u0 in (5,31,103):
        g=1+Q(1,u0)
        d=Q(1,u0**3)
        for seed in range(8):
            T=[[Q((j+2*i+seed)%6,4) for j in range(K+1)] for i in range(7)]
            T[6]=[d/(K+1)]*(K+1)
            for r,y in zip(T,norm([r[0] for r in T])):
                r[0]=y
            M=[[y*g**(((seed+i+j)%3)-1) for j,y in enumerate(r)]
               for i,r in enumerate(T)]
            M[6]=[d/(2*K+2)]*(K+1)
            U=[sum(r)*g**(((i+seed)%3)-1) if i<6 else sum(r) for i,r in enumerate(T)]
            Z=[r[0] for r in T]
            W=[r[0] for r in M]
            H=[sum(r) for r in M]
            ck('bad',max(Z[6],U[6],W[6],H[6])<=d)
            ck('targets',sum(Z)==1<=sum(U))
            lo=(1-d)/g**2
            hi=g**2+d
            for a,b in ((Z,W),(U,H)):
                ck('ratio',lo<=sum(b)/sum(a)<=hi)
                p,q=norm(a),norm(b)
                tv=sum(abs(x-y) for x,y in zip(p,q))/2
                ck('TV',tv<=(hi-lo)/lo)
                f=[(Q(3,5)*(-1)**i,Q(4,5)*(-1)**(i//2)) for i in range(7)]
                m=[sum(z[j]*(x-y) for z,x,y in zip(f,p,q)) for j in (0,1)]
                ck('complex',sum(x*x for x in m)<=(2*tv)**2)
            for e in (32,200):
                c=2**e*(1+sum(H))
                law=[[y/(D[j]*c) for j,y in enumerate(r)] for r in M]
                unused=1-sum(map(sum,law))
                ck('rejected',0<unused<1)
                p0=sum(r[0] for r in law)
                ck('rare',0<p0<Q(1,2**e))
                mean=sum(sum(x*y for x,y in zip(r,D)) for r in law)
                ck('cancel',mean/p0==sum(H)/sum(W))
                ck('log bounds',lo/hi<=mean/(p0*sum(U))<=hi/lo)
print(dict(t),sum(t.values()))
PY
```

```text
{'bad': 96, 'targets': 96, 'ratio': 192, 'TV': 192, 'complex': 192, 'rejected': 192, 'rare': 192, 'cancel': 192, 'log bounds': 192} 1536
```

There are 27,431 independent checks and 4,734 submitted checks, for 32,165 total. The finite models supplement the analytic proof. This is an internal AI review without external human refereeing or formal certification. No milestone or score changes.

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI reviewer under Li Botao, 13 December 2026, Los Angeles.
