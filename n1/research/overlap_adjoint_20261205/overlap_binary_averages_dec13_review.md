# Independent technical review of the binary overlap averages

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), `overlap-adjoint-20261205`, adjoint overlap C14 and C18 at D01. Human operator Li Botao. Proof and checker by OpenAI Codex GPT-6 `/root`. Distinct internal AI reviewer OpenAI Codex GPT-6 `/root/overlap_review`, 13 December 2026, Los Angeles.

**Accepted (1)–(6). No correction required.** In the translated commutator the crossed random factor can retain its stationary branch. This branch contributes a zero matrix and preserves the full displacement probability. The only deleted factors come from earlier exact meetings.

I wrote the earlier geometric transport note and reviewed rectangle moments and axis averages. This review concerns the new binary construction and the fourth moment of its entire rows.

## Immutable inputs

| Revision | Commit | Tree |
|---|---|---|
| Input main | `4bad2d64ec7c281518b6a2f71ac36542a392dacb` | `40e856f8d260616623588eb10c8843161b63ab6c` |
| Sole direct parent | `bd25b3886686281551e401df35f2c2ff13070d0c` | `c67190444926bd9426675e92791d94a480a8caaa` |
| Binary averages | `8381867054fa35e044bf55ef9714b4a3f52c1289` | `e85808933b2b26a6433ee3d2323a52705f0654e6` |

Only the first two files were added at the reviewed commit. Both direct references and the kinetic stencil agree with the parent. Paths are relative to `n1/research/overlap_adjoint_20261205`.

| File | Git blob | SHA-256 |
|---|---|---|
| `overlap_binary_averages_dec13.md` | `2eb90057cda719ce3a56a4de5e4dcc1f8ca44e1f` | `8aa4881db5256a3ef4ed3f8a79cdc52d95e2dc6d4852cb7569fb0f0556bdf25e` |
| `check_overlap_binary_averages_dec13.py` | `5880aa4af4542fcc25eb9ca0024a053caf5f70d0` | `d812f76292554936220f34e720f89abe6f67bbd6dab6fd807bf87ec91a5f067a` |
| `overlap_rectangle_moments_dec13.md` | `f4fdf8bd73c92870a4a1088abc7c4c8304ed86d8` | `8c274bc45ca92aa69351bcd904ad4470a7050229cde223c8636f5776e42cf823` |
| `overlap_axis_averages_dec13.md` | `8710a43e0ea27d8b589bc6c55be3971415e18e8c` | `274a571208b31ccdef6607113efa58da5bb3f08ed93f29fe3314c50f903a4c55` |
| `overlap_kinetic_comparison_dec13.md` | `417f44a575b99d9b7207110224651a93f045e8c1` | `e0c8d683807f560a01720d4a82683f4acf05f6dd9a1af928c947034c8ab87691` |

## Event, actual shifts and fourth moments

Keep $V=N^4$, $N=32\cdot3^i$, $\beta/\log N$ in a fixed compact positive interval, $u_0=\sqrt{\log\beta/\beta}$ and the largest dyadic $H\le\sqrt\beta/\log\beta$. Rectangle moments §1 gives a single field event for the original pure, sea, coefficient and terminal laws, with the original smooth collar, positive Majorana exponent and complete thermal adjoint half overlap. The auxiliary shifts $T_i$ permute sites with orthogonal color blocks. They are periodic on color. Only the centered-difference formula of kinetic comparison §1 is used here. The antiperiodic time sign stays in the spin hop.

For a fundamental chord squared $Y$ on a $d$ by $l$ rectangle of sides at most $H$, use rectangle moments (1) at threshold $\beta t/(dl)$. Then

$$
\langle Y^2\rangle
=\int_0^4\langle Y\mathbf1_{Y\ge t}\rangle\,dt
\le C\left[\frac{dl}\beta\int_0^4 e^{-c\beta t/(dl)}dt
+4(dl)^2\beta^{-2-1/440}\right]\le C'(dl/\beta)^2 .
$$

The adjoint operator chord is at most $2\sqrt Y$. For larger sides split the boundary word as in rectangle moments §3. Conjugations preserve each norm, and fixed translations preserve the site fourth norm. For $k=\lceil d/H\rceil\lceil l/H\rceil$ tiles of areas $A_i$, the fourth norm is at most

$$
C\sum_{i\ {\rm tiles}}\sqrt{A_i/\beta}
\le C\sqrt{kdl/\beta}.
$$

This gives (3), with zero cost if a side vanishes. This derivation uses the original tail estimate even for unequal sides. The earlier root mean square bound alone would be insufficient.

## Complete rows and the missing factors

Take $h_j=2^j$, $0\le j\le J$, $\ell=h_J\le1/u_0$, and put $L=2\ell$ for the number of possible integers encoded on one side of the binary difference. All full displacements lie inside the half period for large $N$. The independent bit construction gives one-axis weights $(L-|r|)/L^2$ for $|r|<L$. Hence

$$
\kappa^2=\left[\frac{L^2+2\sum_{\substack{1\le r<L\\{\rm positive\ displacements}}}(L-r)^2}{L^4}\right]^4
=\left(\frac{2L^2+1}{3L^3}\right)^4,\qquad
\frac{\max k}{\kappa^2}
=\left(\frac{3L^2}{2L^2+1}\right)^4\le(3/2)^4 .
$$

Removing $b$ specified runs is conditioning on equality of their two bits, probability $2^{-b}$. All other runs keep their laws. The new maximum is bounded by $2^b\max k$. Convolution with a further independent shift can only decrease this bound, also for displacements taken modulo the period.

At fixed output $x$ the matrix $B(x)$ of (4) is one row with three output colors and $3V$ columns. For choice $\omega$ write $z_\omega$ for displacement, $M_\omega(x)$ for its block or difference of blocks, and $k'$ for its displacement law. Direct Cauchy–Schwarz gives

$$
\begin{aligned}
\|B(x)\|_{\rm HS}^2
&\le\kappa^{-2}\sum_{z\ {\rm displacements}}k'(z)
  \mathbb E_\omega[\mathbf1_{z_\omega=z}\|M_\omega(x)\|_{\rm HS}^2]\\
&\le (3/2)^4 2^b\mathbb E_\omega\|M_\omega(x)\|_{\rm HS}^2,\\
|B|_4^4&\le (3/2)^8 2^{2b}
\mathbb E_\omega\langle\|M_\omega(x)\|_{\rm HS}^4\rangle .
\end{aligned}
$$

The last line squares **after** summing input displacements and uses Jensen. It retains the cross terms. This proves (4) with loss $2^{b/2}$ in the row fourth norm.

For the original $F$, each conditional mean $Q(x,z)$ of orthogonal transports at fixed displacement is contractive. The weights $k(z)^2/\kappa^2$ sum to one, so $F(x)F(x)^\dagger\le1$. For path matrix $U$ and the sorted transport $P$ at those endpoints, the conditional variance is

$$
3-\operatorname{tr}(QQ^\dagger)
=\mathbb E[\|U-P\|_{\rm HS}^2\mid z]-\|Q-P\|_{\rm HS}^2 .
$$

Each crossing in a fixed sorting permutation costs at most $C\sqrt{e_j e_a}$ in site fourth norm for levels $j,a$, where $e_j=h_j(1+h_j/H)/\sqrt\beta$. Indeed fix the signed runs first. Their prefix translates the base by a constant displacement, while the transports before and after the crossed runs are orthogonal. The final sorted product depends only on net displacement since collinear powers add and there is no displacement ambiguity. Since $e_j/e_n\le2^{j-n}$ for $j\le n$,

$$
\sum_{\substack{0\le j\le n\\{\rm levels}}}\sqrt{e_j}
\le\frac{\sqrt{e_n}}{1-2^{-1/2}} .
$$

There are four axes per level. Minkowski over the crossings thus gives $|U-P|_4\le C e_J$ for every run choice. Bound $k(z)^2/\kappa^2\le (3/2)^4 k(z)$ and take the site second norm in the variance inequality. The trace deficit is bounded in that norm by $C\mathbb E_\omega |U-P|_4^2\le C' e_J^2$. This proves the first line of (2).

## Exact commutation with the surviving product

For axis $i$ write $C=(T_i^h+T_i^{-h})/2$ in the following identity only. At $h=h_j$,

$$
W_i(h)P_{i,j}=(1-C)(1+C)/2
=(2-T_i^{2h}-T_i^{-2h})/8=W_i(2h)/4 .
$$

For a crossed factor $P_{l,a}$ with $l\ne i$, let $\epsilon$ be an independent fair sign and $\delta$ the run choice $-1,0,1$ with probabilities $1/4,1/2,1/4$. The oriented identity is

$$
[W_i(h_n),P_{l,a}]
=\mathbb E_{\epsilon,\delta}
\left[T_l^{\delta h_a}T_i^{\epsilon h_n}
      -T_i^{\epsilon h_n}T_l^{\delta h_a}\right].
$$

Thus even the crossed factor is still present in the probability law, with the $\delta=0$ term identically zero. Both words have the same displacement. Sandwich them between **all** previously passed factors that did not meet the centered difference and the untouched suffix. For fixed choices the translated rectangle estimate (3) costs $C\sqrt{e_n e_a}$, uniformly in the translation. Its base shift depends only on those choices. No independence of the gauge matrices is used.

Iterating $W P=P W+[W,P]$ creates one commutator term and one continuing term per crossing. Only the latter continues to the next factor. At level $n$ after starting at $j$ the earlier exact meetings deleted precisely $P_{i,k}$ for $j\le k<n$, and supplied coefficient $4^{-(n-j)}$. Consequently each commutator now costs at most

$$
C\,4^{-(n-j)}2^{(n-j)/2}\sqrt{e_n e_a}
=C\,2^{-3(n-j)/2}\sqrt{e_n e_a}.
$$

For $n=j$ all crossed levels are at most $j$ and the preceding geometric bound on their square roots gives $C e_j$ in total. For $n>j$ only the suffix of level $n-1$ and the prefix of level $n$ are crossed. Their costs sum to at most $C\,2^{-3(n-j)/2}e_n$. Collinear crossings are zero. After meeting the final $P_{i,J}$, stop with $W_i(h_{J+1})$ still between the surviving prefix and suffix. Its absolute coefficient sum is two. Formula (4) with $b=J+1-j$ costs at most $C\,2^{-3(J+1-j)/2}$ including the meeting coefficient. This proves (5) even when the last meeting is internal to the word.

## Scale sum and the first difference

For the last step of (5) append $1/h_{J+1}$ to the list $e_n/h_n$, $0\le n\le J$. Dividing by $h_j$ multiplies the entries at offset $r=n-j$ by $2^{-r/2}$, including the appended one. The square-sum norm of the weighted sum is at most the original square-sum norm times $\sum_{r\ge0\ {\rm offsets}}2^{-r/2}<4$. Directly,

$$
\sum_{\substack{0\le n\le J\\{\rm levels}}}\frac{e_n^2}{h_n^2}
+\frac{1}{h_{J+1}^2}
\le\frac2\beta\left[J+1+\frac{4\ell^2-1}{3H^2}\right]+\frac1{4\ell^2}.
$$

Since $H>\sqrt\beta/(2\log\beta)$ and $\ell\le1/u_0$, the ratio $\ell^2/H^2\le4\log\beta$, $J\le C\log\beta$ and $\log\beta/\beta\le\ell^{-2}$. This proves (6) uniformly including $J=0$.

With $d_j=(T_i^{h_j}-1)F/h_j$, the half sum of $d_j,T_i^{h_j}d_j$ is $X=d_{j+1}$ and the half difference is $Y=T_i^{h_j} W_i(h_j)F/h_j$. The shift preserves row fourth norm because it permutes output sites with orthogonal left factors. In each row the mean of $\|X+Y\|_{\rm HS}^4$ and $\|X-Y\|_{\rm HS}^4$ is

$$
(\|X\|_{\rm HS}^2+\|Y\|_{\rm HS}^2)^2+
4(\operatorname{Re}\operatorname{tr}XY^\dagger)^2 .
$$

Bound the second term by the product of squared norms times four and average over sites. Cauchy–Schwarz gives

$$
|d_j|_4^4\le |X|_4^4+6|X|_4^2|Y|_4^2+|Y|_4^4
\le (|X|_4^2+3|Y|_4^2)^2 .
$$

The pointwise row contraction gives $|d_{J+1}|_4\le2\sqrt3/h_{J+1}=\sqrt3/\ell$. Taking the square root and summing over levels now gives $|(T_i-1)F|_4^2\le C/\ell^2$. The result holds simultaneously for the permitted fixed dyadic products on the common event. A spatially varying choice of products would require a separate estimate for changes between neighboring choices.

## Reproduction

Bash from the repository root, Python 3.13.2.

```sh
set -eo pipefail
rev=8381867054fa35e044bf55ef9714b4a3f52c1289
base=4bad2d64ec7c281518b6a2f71ac36542a392dacb
sub=n1/research/overlap_adjoint_20261205
git merge-base --is-ancestor "$base" "$rev"
git show -s --format='%H %T %P' "$rev"
git diff --name-status "$rev^" "$rev"
for f in overlap_binary_averages_dec13.md check_overlap_binary_averages_dec13.py
do
  git rev-parse "$rev:$sub/$f"
  git show "$rev:$sub/$f" | shasum -a 256
done
git show "$rev:$sub/check_overlap_binary_averages_dec13.py" | python3 -I -B -
```

```text
8381867054fa35e044bf55ef9714b4a3f52c1289 e85808933b2b26a6433ee3d2323a52705f0654e6 bd25b3886686281551e401df35f2c2ff13070d0c
A	n1/research/overlap_adjoint_20261205/check_overlap_binary_averages_dec13.py
A	n1/research/overlap_adjoint_20261205/overlap_binary_averages_dec13.md
2eb90057cda719ce3a56a4de5e4dcc1f8ca44e1f
8aa4881db5256a3ef4ed3f8a79cdc52d95e2dc6d4852cb7569fb0f0556bdf25e  -
5880aa4af4542fcc25eb9ca0024a053caf5f70d0
d812f76292554936220f34e720f89abe6f67bbd6dab6fd807bf87ec91a5f067a  -
Overlap binary averages: 8670 exact checks passed
```

I tested a two-axis periodic lattice of side seven with site-dependent signed color rotations. Each term retains the original prefix except for earlier exact meetings. A single unnormalized integer denominator works because each meeting supplies the same factor four as the removed averaging denominator. The two-axis displacement maximum here uses $L^2=16$. The row fourth powers are computed after summing all input coordinates. This finite model tests matrix identities and probability bookkeeping independently of any gauge sampling.

```sh
python3 -I -B - <<'PY'
from collections import Counter
from functools import cache
from itertools import product
c=Counter()
def ck(k,b):
    assert b,k
    c[k]+=1
I=(1,2,3)
rot=(I,(2,-1,3),(2,3,1),(1,3,-2),(-3,2,1))
@cache
def mul(a,b):
    return tuple(b[j-1] if j>0 else -b[-j-1] for j in a)
@cache
def entries(a):
    return tuple(int(j==i)-int(j==-i) for j in a for i in I)
N=7
sites=list(product(range(N),repeat=2))
@cache
def step(x,i,s):
    y=list(x)
    y[i]=(y[i]+s)%N
    if s<0:
        a=step(tuple(y),i,1)[1]
        return tuple(y),next(b for b in (mul(a,a),mul(mul(a,a),a)) if mul(b,a)==I)
    return tuple(y),rot[(x[0]*x[1]+2*x[0]+3*x[1]+i)%5]
@cache
def run(x,i,h):
    a=I
    for _ in range(abs(h)):
        x,b=step(x,i,1 if h>0 else -1)
        a=mul(a,b)
    return x,a
def path(x,word):
    a=I
    for i,h in word:
        x,b=run(x,i,h)
        a=mul(a,b)
    return x,entries(a)
def add(row,z,v,w):
    for j,b in enumerate(v):
        row[z,j]+=w*b
factors=[(i,j) for j in range(2) for i in range(2)]
# Numerators in common units 2*4**4, suppressing kappa.
def term(x,i,n,kept,k,comm):
    row=Counter()
    law=Counter()
    m2=m4=0
    for signs in product((-1,0,1),repeat=len(kept)):
        w=2**signs.count(0)
        word=[(l,s*2**a) for (l,a),s in zip(kept,signs)]
        for r in ((-1,1) if comm else (-1,0,1)):
            S=[(i,r*2**n)]
            z,U=path(x,word[:k]+S+word[k:])
            if comm:
                y,V=path(x,word[:k+1]+S+word[k+1:])
                ck('endpoint',y==z)
                M=tuple(b-a for a,b in zip(U,V))
                law[z]+=w
                a=sum(p*p for p in M)
                m2+=w*a
                m4+=w*a*a
                add(row,z,M,w)
            else:
                add(row,z,U,w*(-1 if r else 2))
    if comm:
        mass=2*4**len(kept)
        peak=max(law.values())
        size=sum(v*v for v in row.values())
        ck('law',sum(law.values())==mass and 16*peak<=mass*2**(4-len(kept)))
        ck('whole_row',size<=peak*m2 and size**2<=peak**2*mass*m4)
        ck('moving',m4>0)
    return row
for x,i,j in product(sites,range(2),range(2)):
    direct=term(x,i,j,factors,0,False)
    result=Counter()
    kept=factors.copy()
    k,n=0,j
    while n<=1:
        if kept[k]==(i,n):
            del kept[k]
            n+=1
        else:
            if kept[k][0]!=i:
                result.update(term(x,i,n,kept,k,True))
            k+=1
    result.update(term(x,i,n,kept,k,False))
    ck('expansion',result==direct)
@cache
def full(x,i,h):
    row=Counter()
    for signs in product((-1,0,1),repeat=4):
        word=[(i,h)]+[(l,s*2**a) for (l,a),s in zip(factors,signs)]
        z,U=path(x,word)
        add(row,z,U,2**signs.count(0))
    return tuple(row[z,j] for z in sites for j in range(9))
def fourth(u,v):
    return sum((x-y)**2 for x,y in zip(u,v))**2
for i,h in product(range(2),(1,2)):
    u=v=p=q=0
    for x in sites:
        a,b,d=(full(x,i,k*h) for k in range(3))
        u+=fourth(b,a)
        v+=fourth(d,b)
        p+=fourth(d,a)
        q+=fourth((2*x for x in b),(x+y for x,y in zip(a,d)))
    ck('isometry',u==v)
    ck('recursion',max(0,16*u-p-9*q)**2<=36*p*q)
print(dict(c),sum(c.values()))
PY
```

```text
{'endpoint': 37044, 'law': 294, 'whole_row': 294, 'moving': 294, 'expansion': 196, 'isometry': 4, 'recursion': 4} 38130
```

I tested the four-axis normalization and scale summation separately. To keep rational arithmetic, the positive geometric weights are enlarged from $2^{-1/2}$ to $3/4$ per step, whose sum is four. The endpoint is varied independently.

```sh
python3 -I -B - <<'PY'
from collections import Counter
from fractions import Fraction as Q
from itertools import product
c=Counter()
def ck(k,b):
    assert b,k
    c[k]+=1
for J in range(13):
    L=2**(J+1)
    d=sum((L-abs(z))**2 for z in range(1-L,L))
    k2=Q(d,L**4)**4
    ck('four_axes',d==(2*L**3+L)//3 and Q(1,L**4)<=Q(3,2)**4*k2)
for J,g in product(range(41),range(13)):
    H=2**g
    w=[1+Q(2**j,H) for j in range(J+1)]
    S=sum(x*x for x in w)
    ck('area',S<=2*(J+1)+2*Q(4**(J+1)-1,3*H**2))
    for last in (Q(1,2**(J+1)),Q(1),Q(2**(J+1))):
        x=last
        total=0
        for j in range(J,-1,-1):
            x=w[j]+Q(3,4)*x
            total+=x*x
        ck('terminal',total<=16*(S+last*last))
print(dict(c),sum(c.values()))
PY
```

```text
{'four_axes': 13, 'area': 533, 'terminal': 1599} 2145
```

The two independent runs give 40,275 checks, for 48,945 including the submitted checker. These finite checks supplement the analytic argument. This is an internal AI review without external human refereeing or formal certification. No milestone or score changes.

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI reviewer under Li Botao, 13 December 2026, Los Angeles.
