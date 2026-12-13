# Independent technical review of the fourth moment after color resolution

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), `overlap-adjoint-20261205`, adjoint overlap C14 and C18 at D01. Human operator Li Botao. Proof and checker by OpenAI Codex GPT-6 `/root`. Distinct internal AI reviewer OpenAI Codex GPT-6 `/root/overlap_review`, 13 December 2026, Los Angeles.

**Accepted (1)–(7) and the second moment of the output multiplier. No correction required.** I wrote the earlier geometric transport note, reviewed rectangle moments, binary averages and momentum trace, and checked the color resolution used there. This review checks the new decomposition and its use after the choice of length varies with the site.

## Immutable inputs

| Revision | Commit | Tree |
|---|---|---|
| Input main | `4bad2d64ec7c281518b6a2f71ac36542a392dacb` | `40e856f8d260616623588eb10c8843161b63ab6c` |
| Sole direct parent | `9647cc9e9750dce12032b70c09b54101a56be60c` | `3b9a37e5033e60ae25355707557464c9da2b3375` |
| Resolution fourth | `aaf9072e95881a14d4fcecc373c4a749a0cd5b24` | `d814dba6e168e7442759994b86c91e1f70c83d8f` |

Only the first two files were added. All four direct references agree with the parent. Paths are relative to `n1/research/overlap_adjoint_20261205`.

| File | Git blob | SHA-256 |
|---|---|---|
| `overlap_resolution_fourth_dec13.md` | `d5a7f2ac563c08e315a742af23c68bcad7e8d632` | `d4ace8aace354583a6c2399a586174cd89994f15d19ab2395c264c4ea2872de6` |
| `check_overlap_resolution_fourth_dec13.py` | `d66c18bb77614bd77db3ff45c1389a06a2d12460` | `7c1915a25fecbedf66977fd4f2aaeef5401da0711f2c43b7c14e4dd4f9a91371` |
| `overlap_rectangle_moments_dec13.md` | `f4fdf8bd73c92870a4a1088abc7c4c8304ed86d8` | `8c274bc45ca92aa69351bcd904ad4470a7050229cde223c8636f5776e42cf823` |
| `overlap_color_resolution_dec13.md` | `9e1b00a10c0d3b3d6d1eb0931b0969a01174264d` | `d30d90a9221cc888e77cbec10a41ac606e5a754d1ba664ed812f41e9429ea12b` |
| `overlap_momentum_trace_dec13.md` | `91f4a6c1681606ccdc75c2fa8e0da525261d2b0c` | `4d52b602a520bf7b5f624a613e2675e5d90551157256c70f1cc7c8b65388adb8` |
| `overlap_binary_averages_dec13.md` | `2eb90057cda719ce3a56a4de5e4dcc1f8ca44e1f` | `8aa4881db5256a3ef4ed3f8a79cdc52d95e2dc6d4852cb7569fb0f0556bdf25e` |

## Tail transfer to two row moments

Use the original rectangle event at $N=32\cdot3^i$, $V=N^4$, $\beta/\log N$ in a compact positive interval. Keep the smooth collar, positive Majorana exponent, thermal adjoint half overlap, periodic gauge links and space spin and antiperiodic time spin. The row shifts act on periodic color alone. Put $u_0=\sqrt{\log\beta/\beta}$ and take $H$ the largest dyadic length through $\sqrt\beta/\log\beta$.

In (2), $|X|_p$ denotes the site $p$-mean norm of the Hilbert–Schmidt row norm, $\delta=1/1760$, and $\|X\|_*$ minimizes the Euclidean combination of $|Y|_8$ and $\beta^\delta |Z|_4$ over $X=Y+Z$. This is a norm. In fact

$$
|X|_4\le |Y|_8+|Z|_4\le\sqrt{1+\beta^{-2\delta}}\,
\big(|Y|_8^2+\beta^{2\delta}|Z|_4^2\big)^{1/2}.
$$

The objective is coercive, and adding minimizing pairs gives the triangle inequality. Any site permutation with pointwise orthogonal factors on either side is an isometry by applying it and its inverse to both components.

For sides through $H$, let $a=dl/\beta$, $Y=|1-U|^2$ and $T=C_0a\log\beta$ as in the proof. Using rectangle moments (1) at threshold $t/a$, then $cC_0\ge3$ and $a\ge1/\beta$, gives

$$
\langle Y^2\mathbf1_{Y\ge T}\rangle
\le4C(a\beta^{-3}+a^2\beta^{-1/440})
\le C'a^2\beta^{-1/440}.
$$

The other integral is exactly $\langle Y\min(Y,T)^3\rangle$ before bounding it. Thus

$$
\langle Y^4\mathbf1_{Y<T}\rangle
\le 3C\int_0^T t^2(a e^{-ct/a}+a^2\beta^{-1/440})\,dt
\le C' a^4[1+a\beta^{-1/440}(\log\beta)^3]\le C''a^4 .
$$

The Hilbert–Schmidt chord costs at most $2\sqrt{3Y}$. On the high tail, taking a fourth root spends exactly $\beta^{-\delta}$. On the other part taking an eighth root gives $C\sqrt a$. Together these prove (3) for short sides. For long sides telescope the conjugated tile products in the original order. For at most $k\le(1+d/H)(1+l/H)$ tiles of areas $A_i$, the sum of costs is bounded by $C\sum_{i\ {\rm tiles}}\sqrt{A_i/\beta}\le C\sqrt{kdl/\beta}$. Translated bases are permutations for fixed displacements. Degenerate rectangles cost zero.

## Assembly for every dyadic product

Take any final level $J$ with $\ell=h_J=2^J\le1/u_0$, where $h_j=2^j$. Keep the normalization $\kappa$ and the binary row $B$ before the final color normalization of §3. For a word with $b$ missing factors condition on equality of the corresponding pairs of bits. The maximum displacement probability is at most $2^b(2\ell)^{-4}$. Any additional independent shift preserves this upper bound. Since $\kappa^2\ge c\ell^{-4}$, the first inequality of binary averages (4), raised to power $p/2$ and followed by Jensen, gives for assembled rows $B_M$ from path blocks $M_\omega$,

$$
|B_M|_p^p\le C^{p/2}2^{bp/2}
\mathbb E_\omega |M_\omega|_p^p,\qquad p=4,8 .
$$

This uses the squared norm of the row after summing input displacements. For each fixed choice $\omega$ choose its minimizing split in (2). Both pieces are assembled with the original displacement and weight, even if one vanishes. A uniform bound $A$ on the path norms gives assembled component bounds $C2^{b/2}A$ and $C2^{b/2}\beta^{-\delta}A$, respectively. No common exceptional set over the paths is needed.

At level $n$ the crossed $P_{l,a}$ keeps the stationary branch, with zero commutator contribution. The two other shifts in $W_i(h_n)$ supply an independent sign after cancellation of its identity term. The two paths have the same displacement and the prefix translates the base by a fixed amount for each choice. Formula (3) costs $C\sqrt{e_n e_a}$ with $e_n=h_n(1+h_n/H)/\sqrt\beta$. Each earlier meeting removed one factor by $W_i(h)P_{i,j}=W_i(2h)/4$ at $h=h_j$. This leaves $b=n-j$ deletions and net cost multiplier $4^{-b}2^{b/2}=2^{-3b/2}$. The sum of the crossed $\sqrt{e_a}$ is at most $C\sqrt{e_n}$ since $e_a/e_n\le2^{a-n}$ for $a\le n$. The terminal word has $J+1-j$ deletions, bounded path norm pointwise and remaining absolute coefficient sum two. Applying the **pointwise** row bound to it gives precisely the separate term $Y_j$ of (4).

Dividing by $h_j$ yields weights $2^{-(n-j)/2}$ on $e_n/h_n$ in $r_j$. Their sum is at most four. Therefore

$$
\begin{aligned}
\sum_{\substack{0\le j\le J\\{\rm levels}}}r_j^2
&\le\frac C\beta\left[J+1+\frac{4\ell^2-1}{3H^2}\right]\le C'u_0^2,\\
t_j&=\frac C{2^{3/2}\ell}\,2^{-(J-j)/2},\qquad
\sum_{\substack{0\le j\le J\\{\rm levels}}}t_j\le C'/\ell .
\end{aligned}
$$

Here $J\le (\log\beta)/(2\log 2)$ and $\ell^2/H^2\le4\log\beta$. This proves (5) even for $J=0$. The $\ell^{-1}$ cost is kept out of the mixed square sum.

## Distance to pointwise bounded rows

For $p=4,8$ let $w=U+tV'$ and $f(t)=\langle\|w\|_{\rm HS}^p\rangle$. At each site use the real part of the row inner product. Differentiating twice gives

$$
\begin{aligned}
f''(t)&=p\left\langle
\|w\|_{\rm HS}^{p-2}\|V'\|_{\rm HS}^2
+(p-2)\|w\|_{\rm HS}^{p-4}
(\operatorname{Re}\operatorname{tr}wV'^\dagger)^2\right\rangle\\
&\le p(p-1) f(t)^{1-2/p}|V'|_p^2 .
\end{aligned}
$$

In the second derivative of $f^{2/p}$ the coefficient of $(f')^2$ is nonpositive. This gives the bound $2(p-1)|V'|_p^2$. If the whole array vanishes at one parameter, the squared norm is exactly quadratic along that line. Integration with weight $1-|t|$ on $[-1,1]$ gives the two-sign mean bound. Apply it to the separate minimizing components of $U,V'$ and use those sums and differences as competitors. The larger constant is seven, proving (6).

For any row array the distance to the ball $|L|_\infty\le c$ in (2) equals the norm of the residual obtained by clipping each row radially to length $c$. Indeed this minimizes each residual length. Passing from any other residual to the clipped one can be done at each site by a Hilbert-space contraction of the row coordinates. Applying these contractions to both splitting components cannot increase (2). In particular the distance is invariant under each covariant shift, which maps the entire ball onto itself.

For $d_j=(T_i^{h_j}-1)B/h_j$ write $T=T_i^{h_j}$. Directly,

$$
\frac{d_j+Td_j}2=d_{j+1},\qquad
\frac{d_j-Td_j}2=\frac{2T-1-T^2}{2h_j}B=T(X_j+Y_j).
$$

Use $c_{J+1}=\sqrt3/\ell$ by the row contraction and $c_j=c_{j+1}+t_j$. If $L$ minimizes the distance $D_{j+1}$ at the next level, take $L+TY_j$ for $d_j$ and $L-TY_j$ for $Td_j$. Their sup norms are at most $c_j$. Both corresponding minimal distances are $D_j$. Hence

$$
D_j^2\le\tfrac12\left[
\|(d_{j+1}-L)+TX_j\|_*^2+
\|(d_{j+1}-L)-TX_j\|_*^2\right]\le D_{j+1}^2+7r_j^2 .
$$

Starting from $D_{J+1}=0$ gives $D_0\le C u_0$ and $c_0\le C/\ell$ by (5). Splitting the residual optimally proves (7). The reverse bond uses $T_i^{-1}-1=-T_i^{-1}(T_i-1)$ and preserves all three costs.

## Adaptive weights and the output multiplier

Now take maximal $J$, so $h_J>1/(2u_0)$. Write $a_j$ for the squared error after concatenation, $b_j$ for the bond norm before color normalization at length $h_j$ and $E_j$ for that row's trace deficit. For $j<J$, let $\rho_j$ be the site fraction of $S_j=\{E_{j+1}>1/4\}$. Binary averages (2) gives $\rho_j\le16\langle E_{j+1}^2\rangle\le C e_{j+1}^4$. Applying (7) at length $h_j$ gives

$$
|\mathbf1_{S_j} b_j^2|_2\le
3\left[\rho_j^{1/2}|L|_\infty^2+
\rho_j^{1/4}|Y|_8^2+|Z|_4^2\right]
\le C\left[h_j^{-2}e_{j+1}^2+u_0^2 e_{j+1}
+u_0^2\beta^{-2\delta}\right].
$$

The middle term uses Cauchy–Schwarz on $\mathbf1_{S_j}\|Y\|_{\rm HS}^4$ before the square root. The three sums are controlled by

$$
\begin{aligned}
\sum_{\substack{0\le j<J\\{\rm levels}}}h_j^{-2} e_{j+1}^2
&\le\frac8\beta\left[J+\frac{4(h_J^2-1)}{3H^2}\right]\le C u_0^2,\\
\sum_{\substack{0\le j<J\\{\rm levels}}}e_{j+1}
&\le2e_J\le2\left[(\log\beta)^{-1/2}+2\right],\\
J\beta^{-2\delta}&\le(4\delta\exp(1)\log 2)^{-1}.
\end{aligned}
$$

The lower-row coefficient in color resolution (4) is the product of two sines, bounded by one. On iteration the weight of $b_j^2$ is at most $\mathbf1_{S_j}$ and the initial bounded row carries at most $\mathbf1_{\{E_0>1/4\}}$. Their site second norms cost at most $C u_0^2$ in total, including $C e_0^2$ for the initial row. The top term costs $C|b_J|_4^2\le C h_J^{-2}\le C' u_0^2$. Thus $|a_J|_2\le C u_0^2$ and squaring proves (1). The exact row square remains the identity by disjoint concatenation and $c^2+s^2=1$.

In momentum trace §4 the output scalar $M$ is a constant times an exponentially summable convolution of the eight orientation errors $a_J$. Its site second norm is bounded by the kernel sum times the sum of their second norms. Hence $\langle M^2\rangle\le C u_0^4$. No neighboring-site or interlevel independence is needed.

## Reproduction

Bash from the repository root, Python 3.13.2.

```sh
set -eo pipefail
rev=aaf9072e95881a14d4fcecc373c4a749a0cd5b24
base=4bad2d64ec7c281518b6a2f71ac36542a392dacb
sub=n1/research/overlap_adjoint_20261205
git merge-base --is-ancestor "$base" "$rev"
git show -s --format='%H %T %P' "$rev"
git diff --name-status "$rev^" "$rev"
for f in overlap_resolution_fourth_dec13.md check_overlap_resolution_fourth_dec13.py
do
  git rev-parse "$rev:$sub/$f"
  git show "$rev:$sub/$f" | shasum -a 256
done
git show "$rev:$sub/check_overlap_resolution_fourth_dec13.py" | python3 -I -B -
```

```text
aaf9072e95881a14d4fcecc373c4a749a0cd5b24 d814dba6e168e7442759994b86c91e1f70c83d8f 9647cc9e9750dce12032b70c09b54101a56be60c
A	n1/research/overlap_adjoint_20261205/check_overlap_resolution_fourth_dec13.py
A	n1/research/overlap_adjoint_20261205/overlap_resolution_fourth_dec13.md
d5a7f2ac563c08e315a742af23c68bcad7e8d632
d4ace8aace354583a6c2399a586174cd89994f15d19ab2395c264c4ea2872de6  -
d66c18bb77614bd77db3ff45c1389a06a2d12460
7c1915a25fecbedf66977fd4f2aaeef5401da0711f2c43b7c14e4dd4f9a91371  -
Overlap resolution fourth: 20344 exact checks passed
```

The first independent test certifies both sides of the distance recursion on scalar arrays. For weight $w=\beta^{2\delta}$ the proportional split of a residual $v$ gives the upper bound $AB/(A+B)$ on the squared norm, where $A=|v|_8^2$ and $B=w|v|_4^2$. Both factors are rounded outward by integer roots. For any test array $g$, Hölder on the two components gives the lower bound

$$
\frac{|\langle vg\rangle|^2}{|g|_{8/7}^2+w^{-1}|g|_{4/3}^2}\le\|v\|_*^2 .
$$

I used the sign on all sites and on a single maximizing site. The test requires the upper bound at the current level to be below the sum of the two lower bounds with the factor seven. It also checks both comparison rows explicitly.

```sh
python3 -I -B - <<'PY'
from collections import Counter
from fractions import Fraction as Q
from math import isqrt
c=Counter()
def ck(k,b):
    assert b,k
    c[k]+=1
n=16
def up(a,r):
    b=(a<< (24*r))//n
    x=isqrt(b)
    if r==4:
        x=isqrt(x)
    return Q(x+(x**r*n < (a<<(24*r))),2**24)
def upper(v):
    A=up(sum(x**8 for x in v),4)
    B=weight*up(sum(x**4 for x in v),2)
    return A*B/(A+B) if A else Q(0)
def lower(v):
    v=sorted(map(abs,v),reverse=True)
    return max(Q(max(v)**2,n*n)/(Q(1,128)+Q(1,64*weight)),
               Q(sum(v)**2,n*n)/(1+Q(1,weight)))
def clip(v,b):
    return [max(-b,min(b,x)) for x in v]
def diff(a,b):
    return [x-y for x,y in zip(a,b)]
def dist(v,b):
    return diff(v,clip(v,b))
for weight in (2,4,8,32):
    for profile in range(33):
        a=[16*((7*i*i+profile*i+profile+5*i**3)%33-16) for i in range(n)]
        d=[0]*n
        radius=0
        for j in (3,2,1,0):
            h=2**j
            u=[(a[(i+h)%n]-a[i])//h for i in range(n)]
            v=u[h:]+u[:h]
            w=[(2*a[i]-a[(i+h)%n]-a[i-h])//(2*h) for i in range(n)]
            x=dist(w,h)
            y=clip(w,h)
            ck('sum',[p+q for p,q in zip(u,v)]==[2*p for p in d])
            ck('sign',diff(u,v)==[2*p for p in w[h:]+w[:h]])
            L=clip(d,radius)
            for s,b in ((1,u),(-1,v)):
                pick=[p+s*q for p,q in zip(L,y[h:]+y[:h])]
                ck('bounded',max(map(abs,pick))<=radius+h)
                ck('residual',diff(b,pick)==[p+s*q for p,q in
                   zip(dist(d,radius),x[h:]+x[:h])])
            ck('distance',upper(dist(u,radius+h))<=lower(dist(d,radius))+7*lower(x))
            d=u
            radius+=h
print(dict(c),sum(c.values()))
PY
```

```text
{'sum': 528, 'sign': 528, 'bounded': 1056, 'residual': 1056, 'distance': 528} 3696
```

The second test assembles two components of path differences with stationary branches, signed additional shifts and missing factors. It also checks propagation of dependent cutoffs for an explicit scalar recurrence.

```sh
python3 -I -B - <<'PY'
from collections import Counter
from fractions import Fraction as Q
from itertools import product
c=Counter()
def ck(k,b):
    assert b,k
    c[k]+=1
N=16
for depth in range(1,5):
    for mask in range(2**depth-1):
        h=[2**i for i in range(depth) if not mask>>i&1]
        law=Counter()
        paths=[]
        for e in (-1,1):
            for runs in product((-1,0,1),repeat=len(h)):
                z=(e*2**(depth-1)+sum(a*b for a,b in zip(h,runs)))%N
                w=2**runs.count(0)
                paths.append((z,w,e,runs))
                law[z]+=w
        mass=sum(law.values())
        peak=max(law.values())
        ck('conditioning',peak*2**depth<=mass*2**mask.bit_count())
        for p in (4,8):
            left=right=0
            for x in range(N):
                row=Counter()
                for z,w,e,runs in paths:
                    y=(x+sum(runs))%N
                    a=e*runs[0]*((x+3*y+z)%9-4)
                    b=e*runs[0]*((y*y+x+2*z)%7-3)
                    if (a*a+b*b>=16)!=(p==4):
                        continue
                    row[z,0]+=w*a
                    row[z,1]+=w*b
                    right+=w*(a*a+b*b)**(p//2)
                left+=sum(a*a for a in row.values())**(p//2)
            ck('assembled',left<=peak**(p//2)*mass**(p//2-1)*right)
for depth,k in product(range(1,15),range(17)):
    a=[Q(6)]*N
    bnd=[0]*N
    for j in range(depth):
        E=[Q((x*x+7*k*x+2*j+1)%9,8) for x in range(N)]
        s=[0 if v<=Q(1,4) else Q(3,5) if v<Q(1,2) else 1 for v in E]
        b=[(3*x+k+j)%11 for x in range(N)]
        keep=[v>Q(1,4) for v in E]
        for x in range(N):
            a[x]=b[x]**2+s[x]*s[(x+1)%N]*a[x]
            bnd[x]=b[x]**2+keep[x]*bnd[x]+(6 if j==0 and keep[x] else 0)
            ck('carried',a[x]<=bnd[x])
        ck('eighth',sum(z**4 for z,r in zip(b,keep) if r)**2<=
           sum(keep)*sum(z**8 for z in b))
print(dict(c),sum(c.values()))
PY
```

```text
{'conditioning': 26, 'assembled': 52, 'carried': 28560, 'eighth': 1785} 30423
```

The independent tests give 34,119 checks, for 54,463 including the submitted checker. These finite models supplement the analytic proof. This is an internal AI review without external human refereeing or formal certification. No milestone or score changes.

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI reviewer under Li Botao, 13 December 2026, Los Angeles.
