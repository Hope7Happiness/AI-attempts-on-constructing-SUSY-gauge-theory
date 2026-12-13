# Independent technical review of the overlap axis averages

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), `overlap-adjoint-20261205`, adjoint overlap C14 and C18 at D01. Human operator Li Botao. Proof and checker by OpenAI Codex GPT-6 `/root`. Distinct internal AI reviewer OpenAI Codex GPT-6 `/root/overlap_review`, 13 December 2026, Los Angeles.

**Accepted (1)–(7). No correction required.** I wrote the earlier geometric transport note and reviewed rectangle moments. The new ordered averages, loss argument and two energy recurrences are the subject of this review.

## Immutable inputs

| Revision | Commit | Tree |
|---|---|---|
| Input main | `4bad2d64ec7c281518b6a2f71ac36542a392dacb` | `40e856f8d260616623588eb10c8843161b63ab6c` |
| Sole direct parent | `80b1323cda72bcb10f1ac1ca54e6193bc3fc29dd` | `d07f532d0df91ce26f0b56d88e7e4be9c5be6a89` |
| Axis averages | `1d48e88d4e139c1aa8dfb985153367a05aa2e431` | `d1d886e0194f2ce27690f188140dba90ec1ac2b5` |

Only the first two files were added at the reviewed commit. Both direct references agree with its parent. Localized columns also agrees with input main. Rectangle moments first appears between these revisions at `4ae2ffbfb68773161bde2ef23ecf7c3062090826`. Paths are relative to `n1/research/overlap_adjoint_20261205`.

| File | Git blob | SHA-256 |
|---|---|---|
| `overlap_axis_averages_dec13.md` | `8710a43e0ea27d8b589bc6c55be3971415e18e8c` | `274a571208b31ccdef6607113efa58da5bb3f08ed93f29fe3314c50f903a4c55` |
| `check_overlap_axis_averages_dec13.py` | `099c222381679ad8e759d75bb8d752b5665d6187` | `6cae38e3fca0b9c52fdb642ffc816f28fe73317c48a41987a927541760db0869` |
| `overlap_rectangle_moments_dec13.md` | `f4fdf8bd73c92870a4a1088abc7c4c8304ed86d8` | `8c274bc45ca92aa69351bcd904ad4470a7050229cde223c8636f5776e42cf823` |
| `overlap_localized_columns_dec13.md` | `5a98241b16507c1db99ee7a0ab65eb970a013eee` | `4d8f360f83a9f5b0d5d9b34d431dcd477f866cf661c2fb43df327c7d3dcb68ba` |

## Direction, seam and scalar normalization

Keep the thermal adjoint half overlap, positive Majorana exponent, smooth gauge collar, periodic gauge and spatial spin and antiperiodic time spin. The geometric input is rectangle moments (4) on its common event at $V=N^4$, $N=32\cdot3^i$ and $\beta/\log N$ in a compact positive interval. It permits every pair of integer run lengths. Localized columns §1 supplies the direction of the comparison. No bound from its older localization range is required.

For $u_0=\sqrt{\log\beta/\beta}\le u\le1$, choose $h_j=2^{j/2}$ and $\ell=h_J\le1/u<\sqrt2\ell$. Each $T_i$ transports periodic color. Since

$$
\frac{2+T_i+T_i^\dagger}{4}
=\frac{(1+T_i)^\dagger(1+T_i)}4,\qquad \|T_i\|=1,
$$

its $2^j$ power $P_{i,j}$ is a positive contraction. The product $A_j=P_{1,j}P_{2,j}P_{3,j}P_{4,j}$ need only be contractive. For a single axis the scalar coefficient at displacement $r$ after $n$ steps, denoted $p_n(r)$ here, follows by expanding $4^{-n}z^{-n}(1+z)^{2n}$. Thus

$$
p_n(r)=4^{-n}\binom{2n}{n+r},\qquad
\sum_{r\ {\rm displacements}}p_n(r)^2=p_{2n}(0),\qquad
\frac1{4n}\le p_n(0)^2\le\frac1{2n+1}\quad(n\ge1).
$$

The middle equality is convolution at zero. For the inequalities use induction from $n=1$ with ratio $p_{n+1}(0)/p_n(0)=(2n+1)/(2n+2)$. Its square lies between $n/(n+1)$ and $(2n+1)/(2n+3)$.

For the full product put $n=2^{J+1}-1$. For a suffix from $j$ to $J$ put $m=2^{J+1}-2^j$. There is no identification of different net displacements since $\ell^2\le m\le n<2\ell^2\le2\beta/\log\beta<N/2$ eventually. In the notation of (2),

$$
\kappa^2=p_{2n}(0)^4,\qquad
\frac{\max k}{\kappa^2}\le\frac{64n^2}{(2n+1)^2}\le16,\qquad
\sum_{y\ {\rm sites}}\|v_j(x,y)\|_{\rm HS}^2
\le\frac{3p_{2m}(0)^4}{\kappa^2}
\le\frac{192n^2}{(4m+1)^2}\le48 .
$$

Here $v_j=A_j\cdots A_J/\kappa$. Any left average is a convex combination of translated rows multiplied by orthogonal color blocks. Jensen preserves the bound 48 under any ordered prefix.

The input to $F$ has one whole free space per $y$. The output at $x$ sums the free values at $x$ multiplied by $F_y(x)=v_0(x,y)$ on color. Therefore $FF^\dagger$ is site diagonal, with block

$$
\left(\sum_{y\ {\rm copies}}F_y(x)F_y(x)^\dagger\right)\otimes1_{\rm spin}
\le\left(\sum_{y\ {\rm copies}} k(x-y)^2/\kappa^2\right)1=1 .
$$

The inequality follows from the path average of orthogonal blocks. This proves $0\le E=1-FF^\dagger\le1$ on the original $12V$ slots. The common temporal spin sign multiplies both hop terms by the same scalar, leaving the color defect norm unchanged.

## Sorting and trace loss

For a run of absolute length $d$ at level $j$, the signed displacement is a centered sum of $2^j$ independent increments of variance $1/2$. Thus $\mathbb E d^2=h_j^2/2$ and $\mathbb E d\le h_j/\sqrt2$. For fixed runs, swapping two distinct axes translates the base by the other displacements and multiplies the difference on both sides by orthogonal transports. The squared Hilbert–Schmidt norm is at most three times the squared operator chord. For a second length $l$ at level $a$ and the largest dyadic $H\le\sqrt\beta/\log\beta$, rectangle moments (4) and independent run sampling give the mean square bound

$$
\frac C\beta\mathbb E[d(1+d/H)]\mathbb E[l(1+l/H)]
\le\frac C\beta h_j(1+h_j/H)h_a(1+h_a/H).
$$

No conditioning on the endpoint precedes this use of independence. Sort by a fixed sequence of adjacent swaps crossing each pair at most once. Collinear factors combine by $T_i^rT_i^{r'}=T_i^{r+r'}$. The final transport $P(x,y)$ is fixed by the endpoint pair. By (3) and the triangle inequality the root mean square cost is bounded by

$$
\frac C{\sqrt\beta}
\left(\sum_{\substack{0\le j\le J\\{\rm levels}}}
\sqrt{h_j(1+h_j/H)}\right)^2
\le \frac{C\ell(1+\ell/H)}{\sqrt\beta(1-2^{-1/4})^2}.
$$

For an unsorted path matrix $W$ let $Q(x,y)$ be its mean conditional on the endpoints, wherever $k(x-y)>0$. Then

$$
\mathbb E[\|W-P\|_{\rm HS}^2\mid x,y]
=3-\operatorname{tr}(QQ^\dagger)+\|Q-P\|_{\rm HS}^2.
$$

In $V^{-1}\operatorname{Tr}E$ the fluctuation $3-\operatorname{tr}(QQ^\dagger)$ has weight $4k(x-y)^2/(V\kappa^2)\le64k(x-y)/V$. Summing returns to the unconditional mean square just bounded. Since $H>\sqrt\beta/(2\log\beta)$, $\ell^2/H^2\le4\log\beta$. This gives (4),

$$
V^{-1}\operatorname{Tr}E\le C\ell^2(1+\ell/H)^2/\beta
\le C'(u_0/u)^2 .
$$

## Ordered commutators and the two recurrences

Use $|B|_2=\|B\|_{\rm HS}/\sqrt V$ on periodic color matrices. For $j<J$, write $e_j=h_j(1+h_j/H)/\sqrt\beta$. The quantities $d_j$ and $E_j$ are the axis maxima of $|D_{i,j}v_j|_2$ and $V^{-1}\operatorname{Tr}(v_j^\dagger D_{i,j}v_j)$ respectively, with $D_{i,j}=1-P_{i,j}$. At $j=J$ the row bound gives $d_J^2,E_J\le48$.

For two fixed signed lengths $r,s$ and distinct axes $i,l$, each row of $[T_i^r,T_l^s]$ has at most one nonzero block. Denote it by $B(x)$ at column $z(x)$, setting $B(x)=0$ on a zero row. For any product $w$ of level-$j$ averages on $v_{j+1}$,

$$
\begin{aligned}
|[T_i^r,T_l^s]w|_2^2
&\le V^{-1}\sum_{x\ {\rm sites}}\|B(x)\|^2
\sum_{y\ {\rm sites}}\|w(z(x),y)\|_{\rm HS}^2\\
&\le 48 V^{-1}\sum_{x\ {\rm sites}}\|B(x)\|^2 .
\end{aligned}
$$

Jensen in the two runs and (3) now give $|[P_{i,j},P_{l,j}]w|_2\le C e_j$. This argument allows $w$ to depend on the same field. At fixed $j$ suppress the level on $P_i,D_i$. The commutator needed after reaching the matching axis is

$$
[D_iP_i,P_l]=D_i[P_i,P_l]-[P_i,P_l]P_i .
$$

The extra $P_i$ on the right is covered by the row estimate. Moving $D_i$ past the first $i-1$ factors, then $D_iP_i$ through the remaining $4-i$, costs at most $(i-1+2(4-i))Ce_j$. The principal term retains the three other factors in their original order on the left of $D_iP_i v_{j+1}$. Functional calculus for $P_i$ uses $2p(1-p)\le1-p^2$ on $[0,1]$, giving (5),

$$
d_j\le \tfrac12 d_{j+1}+C e_j .
$$

For an independent check of (6), square using $(a+b)^2\le3a^2/2+3b^2$ and $h_{j+1}^2=2h_j^2$. Then

$$
\begin{aligned}
\frac{d_j^2}{h_j^2}
&\le \frac34\frac{d_{j+1}^2}{h_{j+1}^2}
+3 C^2 \frac{e_j^2}{h_j^2},\\
\sum_{\substack{0\le j\le J\\{\rm levels}}}\frac{d_j^2}{h_j^2}
&\le 4\frac{d_J^2}{\ell^2}
+12 C^2\sum_{\substack{0\le j<J\\{\rm levels}}}\frac{e_j^2}{h_j^2},\\
\sum_{\substack{0\le j<J\\{\rm levels}}}\frac{e_j^2}{h_j^2}
&\le \frac2\beta\left(J+\frac{\ell^2-1}{H^2}\right).
\end{aligned}
$$

Here $\ell^{-2}<2u^2$, $J\le\log_2(\beta/\log\beta)$ and $\ell^2/H^2\le4\log\beta$. The total is at most $C'u^2$.

For any suffix $w$ including $v_{j+1}$ alone, pushing $D_i$ through it and using $1-p\le1-p^2$ gives $|D_i w|_2\le d_{j+1}+C e_j$. Each prefix step changes the energy by exactly

$$
\begin{aligned}
V^{-1}\operatorname{Tr} w^\dagger(P_l D_i P_l-D_i)w
&=-2V^{-1}\operatorname{Re}\operatorname{Tr}[(D_lw)^\dagger D_iw]\\
&\quad+V^{-1}\operatorname{Tr}[(D_lw)^\dagger D_i D_lw].
\end{aligned}
$$

Since $0\le D_i\le1$, the absolute change is at most $C(d_{j+1}^2+e_j^2)$. After removing four factors use $2D_i=D_{i,j+1}+D_i^2$ on $v_{j+1}$. Thus $E_j\le E_{j+1}/2+C(d_{j+1}^2+e_j^2)$ and

$$
E_0\le E_J/\ell^2+C\sum_{\substack{0\le j<J\\{\rm levels}}}
\left(2\frac{d_{j+1}^2}{h_{j+1}^2}+\frac{e_j^2}{h_j^2}\right)
\le C' u^2 .
$$

This includes $J=0$ with the empty sums zero. Since $(T_i-1)^\dagger(T_i-1)=4D_{i,0}$ and $T_i^\dagger-1=-T_i^\dagger(T_i-1)$, both orientations over four axes give at most $32 E_0$ for color and $128 E_0$ including spin. This proves (7) and the remaining line of (1). No physical blocking map, probability, gate or score changes.

## Reproduction

Bash from the repository root, Python 3.13.2. The last run uses SymPy 1.14.0.

```sh
set -eo pipefail
rev=1d48e88d4e139c1aa8dfb985153367a05aa2e431
base=4bad2d64ec7c281518b6a2f71ac36542a392dacb
sub=n1/research/overlap_adjoint_20261205
git rev-list --ancestry-path --parents "$base..$rev"
git show -s --format='%H %T %P' "$rev"
git diff --name-status "$rev^" "$rev"
for f in overlap_axis_averages_dec13.md check_overlap_axis_averages_dec13.py
do
  git rev-parse "$rev:$sub/$f"
  git show "$rev:$sub/$f" | shasum -a 256
done
git show "$rev:$sub/check_overlap_axis_averages_dec13.py" | python3 -I -B -
```

```text
1d48e88d4e139c1aa8dfb985153367a05aa2e431 80b1323cda72bcb10f1ac1ca54e6193bc3fc29dd
80b1323cda72bcb10f1ac1ca54e6193bc3fc29dd 4ae2ffbfb68773161bde2ef23ecf7c3062090826
4ae2ffbfb68773161bde2ef23ecf7c3062090826 4bad2d64ec7c281518b6a2f71ac36542a392dacb
1d48e88d4e139c1aa8dfb985153367a05aa2e431 d1d886e0194f2ce27690f188140dba90ec1ac2b5 80b1323cda72bcb10f1ac1ca54e6193bc3fc29dd
A	n1/research/overlap_adjoint_20261205/check_overlap_axis_averages_dec13.py
A	n1/research/overlap_adjoint_20261205/overlap_axis_averages_dec13.md
8710a43e0ea27d8b589bc6c55be3971415e18e8c
274a571208b31ccdef6607113efa58da5bb3f08ed93f29fe3314c50f903a4c55  -
099c222381679ad8e759d75bb8d752b5665d6187
6cae38e3fca0b9c52fdb642ffc816f28fe73317c48a41987a927541760db0869  -
Overlap axis averages: 14846 exact checks passed
```

I enumerated all 50,625 run choices of levels zero and one with four fixed noncommuting signed color rotations. The integer weights count lazy walks before division by their common mass. The pairwise fluctuation test uses two independent samples at fixed displacement. This tests finite path algebra without a gauge probability assumption.

```sh
python3 -I -B - <<'PY'
from collections import Counter,defaultdict
from functools import cache,reduce
from itertools import product
from math import comb,prod
c=Counter()
def ck(k,b):
    assert b,k
    c[k]+=1
# Row i has its signed unit at column abs(r[i])-1.
I=(1,2,3)
axes=((2,-1,3),(2,3,1),(1,3,-2),(-3,2,1))
@cache
def mul(a,b):
    return tuple(b[j-1] if j>0 else -b[-j-1] for j in a)
@cache
def power(r,d):
    return reduce(mul,[r]*(d%12),I)
@cache
def entries(r):
    return tuple(int(j==i)-int(j==-i) for j in r for i in I)
@cache
def dist(a,b):
    return sum((x-y)**2 for x,y in zip(entries(a),entries(b)))
for r in axes:
    ck('period',reduce(mul,[r]*12,I)==I)
q=defaultdict(Counter)
for d in product(*([range(-1,2)]*4+[range(-2,3)]*4)):
    w=prod(comb(2*n,n+x) for n,x in zip((1,)*4+(2,)*4,d))
    z=tuple(x+y for x,y in zip(d,d[4:]))
    runs=[power(r,x) for r,x in zip(axes*2,d)]
    before=reduce(mul,runs,I)
    cost=0
    for i in range(4):
        for k in range(4+i,2*i+1,-1):
            a,b=runs[k-1:k+1]
            cost+=dist(mul(a,b),mul(b,a))
            runs[k-1:k+1]=[b,a]
    target=reduce(mul,(power(r,x) for r,x in zip(axes,z)),I)
    ck('sorted',reduce(mul,runs,I)==target)
    ck('six_swaps',dist(before,target)<=6*cost)
    q[z][before]+=w
loss=0
for z,counts in q.items():
    mass=sum(counts.values())
    ck('kernel',mass==prod(comb(6,3+x) for x in z))
    mean=[sum(w*entries(r)[i] for r,w in counts.items()) for i in range(9)]
    delta=3*mass**2-sum(x*x for x in mean)
    pair=sum(v*w*dist(a,b) for a,v in counts.items() for b,w in counts.items())
    target=reduce(mul,(power(r,x) for r,x in zip(axes,z)),I)
    ck('variance',2*delta==pair)
    ck('comparison',0<=delta<=mass*sum(w*dist(r,target) for r,w in counts.items()))
    loss+=delta
ck('nonflat',loss>0 and len(q)==7**4)
for n in range(1,257):
    a=comb(2*n,n)**2
    ck('central',4*n*a>=16**n>=(2*n+1)*a)
print(dict(c),sum(c.values()))
PY
```

```text
{'period': 4, 'sorted': 50625, 'six_swaps': 50625, 'kernel': 2401, 'variance': 2401, 'comparison': 2401, 'nonflat': 1, 'central': 256} 108714
```

I also tested all 24 axis orders over four levels on rational rotations. In this finite matrix test `d` denotes the squared second-difference norm, and `e` bounds the squared cost of a single commutator by the squared Hilbert–Schmidt commutator norm times the squared norm of the right input. At most six commutators give $108=3\cdot6^2$ after squaring. At most three for a suffix give $18=2\cdot3^2$. Four energy changes give $216=4\cdot3\cdot18$ and $4\cdot3\cdot2+1/2\le25$.

```sh
python3 -I -B - <<'PY'
from collections import Counter
from itertools import permutations
from math import prod
from sympy import Matrix,eye,Rational
c=Counter()
def ck(k,b):
    assert b,k
    c[k]+=1
I=eye(3)
def hs(a):
    return sum(x*x for x in a)
def rot(x,y,z):
    s=Matrix([[0,-z,y],[z,0,-x],[-y,x,0]])
    return (I+s)*(I-s).inv()
t=[rot(*xyz) for xyz in [(1,0,0),(1,1,0),(0,1,1),(1,0,2)]]
for r in t:
    ck('SO3',r.T*r==I and r.det()==1)
for order in permutations(range(4)):
    p=[(2*I+t[i]+t[i].T)/4 for i in order]
    ck('order',prod(p)!=prod(p).T)
    v=I
    sd=se=0
    J=3
    for j in range(J,-1,-1):
        a=[b**(2**j) for b in p]
        D=[I-b for b in a]
        vw=prod(a)*v
        d=max(hs(b*vw) for b in D)
        E=max((vw.T*b*vw).trace() for b in D)
        if j<J:
            e=max(hs(x*y-y*x) for x in a for y in a)*hs(v)
            se+=e/2**j
            for i in range(4):
                main=prod(a[:i]+a[i+1:])*D[i]*a[i]*v
                ck('move',hs(D[i]*vw-main)<=(6-i)**2*e)
                ck('half',4*hs(main)<=dn)
            ck('second',d<=Rational(3,8)*dn+108*e)
            for k in range(5):
                w=prod(a[k:],start=I)*v
                ck('suffix',max(hs(b*w) for b in D)<=2*dn+18*e)
            ck('first',E<=En/2+25*dn+216*e)
        else:
            top=d/2**J
            energy=E/2**J
        sd+=d/2**j
        dn,En,v=d,E,vw
    ck('square_sum',sd<=4*top+432*se)
    ck('energy_sum',E<=energy+50*sd+216*se)
    ck('orientations',sum(hs((r-I)*v)+hs((r.T-I)*v) for r in t)<=32*E)
print(dict(c),sum(c.values()))
PY
```

```text
{'SO3': 4, 'order': 24, 'move': 288, 'half': 288, 'second': 72, 'suffix': 360, 'first': 72, 'square_sum': 24, 'energy_sum': 24, 'orientations': 24} 1180
```

The independent runs give 109,894 checks, for 124,740 including the submitted checker. These finite models test ordering, contraction and the recurrence algebra. The uniform gauge estimates rely on the analytic argument. This is an internal AI review without external human refereeing or formal certification.

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI reviewer under Li Botao, 13 December 2026, Los Angeles.
