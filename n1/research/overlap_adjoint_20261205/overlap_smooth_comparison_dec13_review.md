# Independent technical review of smooth overlap comparison

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), `overlap-adjoint-20261205`, adjoint overlap C14 and C18 at D01. Human operator Li Botao. Proof and checker by OpenAI Codex GPT-6 `/root`. Distinct internal AI reviewer OpenAI Codex GPT-6 `/root/overlap_review`, 13 December 2026, Los Angeles.

**Accepted (1)–(4). No correction required.** The exceptional use of $D_h$ for the first rectangle at $2h$ is necessary. The quadratic bound is for the complete scalar trace, while the trace norm and the translated block estimate have a linear bound. I wrote the earlier geometric transport note and reviewed, among other inputs, momentum trace and the fourth moment of the resolved rows. This review checks the new band argument.

## Immutable inputs

| Revision | Commit | Tree |
|---|---|---|
| Input main | `4bad2d64ec7c281518b6a2f71ac36542a392dacb` | `40e856f8d260616623588eb10c8843161b63ab6c` |
| Sole direct parent | `c720f617939ffea9ca4d7cd21dee574395b60ed8` | `4d1b0b62d4de5b6a3b267e486de7c0b3076230d0` |
| Smooth comparison | `43cd1c74637ad6304a6805deca8f4ee22ca368a3` | `6639212bba0a80efa2ae9ee31ba30e111adaaeed` |

Only the first two files were added. The four direct and three supporting references agree with the parent. Paths are relative to `n1/research/overlap_adjoint_20261205`.

| File | Git blob | SHA-256 |
|---|---|---|
| `overlap_smooth_comparison_dec13.md` | `9b8bbe1a05da673b9970fdedb3d1eff6c04439f8` | `a144e9be16eec408c8587d9559de8202f85f98d59f65608dfb803acf55a40439` |
| `check_overlap_smooth_comparison_dec13.py` | `439264b8f46ad8e0ff8ca4c83a381ee8bec46d58` | `ea07e2640034e0ada0cd5441760889124c1e3266bc5d35d56b4a90731e423909` |
| `overlap_momentum_trace_dec13.md` | `91f4a6c1681606ccdc75c2fa8e0da525261d2b0c` | `4d52b602a520bf7b5f624a613e2675e5d90551157256c70f1cc7c8b65388adb8` |
| `overlap_all_rank_inverse_dec13.md` | `225d9ac643890565229223ee7e157bb6db3b8901` | `8b38b013407369c2dedf2c020a1fbd80bd1cc5c7147a63b5af2ef1678879e2ba` |
| `overlap_color_resolution_dec13.md` | `9e1b00a10c0d3b3d6d1eb0931b0969a01174264d` | `d30d90a9221cc888e77cbec10a41ac606e5a754d1ba664ed812f41e9429ea12b` |
| `overlap_kinetic_spectrum_dec13.md` | `dfae51d569e0885d108758286462073bf21f7a45` | `96e9e95d17fb26f2df0e7ba61e2f8907e4574dae283cc58f5f2feaa213416342` |
| `overlap_resolution_fourth_dec13.md` | `d5a7f2ac563c08e315a742af23c68bcad7e8d632` | `d4ace8aace354583a6c2399a586174cd89994f15d19ab2395c264c4ea2872de6` |
| `overlap_rectangle_moments_dec13.md` | `f4fdf8bd73c92870a4a1088abc7c4c8304ed86d8` | `8c274bc45ca92aa69351bcd904ad4470a7050229cde223c8636f5776e42cf823` |
| `free_anchor.md` | `a6630ce6ec7a0ac0f3a639699374b2165152c787` | `4917863916674420d9073e1cc5bf5e2c51c145a0661926a06cec1678e3c4f7f5` |

## The free inverse and the ranks actually used

Keep $N=32\cdot3^i$, $V=N^4$, $\beta/\log N$ in a fixed compact positive interval, $u_0=\sqrt{\log\beta/\beta}$ and the full adjoint half overlap with the original smooth collar, positive Majorana exponent, periodic links and spatial spin and antiperiodic time. Take zero operator mass. Thus $A=\mathrm{chir}\,D$ is Hermitian, $B=A^2=D^\dagger D$, and $A_{\rm f}$ acts on every free copy. For the real color multiplication $F$ tensored by spin identity, $FF^\dagger=1$ on the original $12V$ coordinates. Put $R=AF-FA_{\rm f}$.

The scalar free singular value $s(p)=\sqrt{v(p)}$ is bounded below by $c|p|$ on the principal cube by free anchor §1. Indeed when the Wilson scalar is negative, $v(p)\ge\frac12\sum_{\mu\ {\rm axes}}(1-\cos p_\mu)$ using the polar denominator at least one. Otherwise $v(p)\ge1/2$. The shifted grid misses zero by at least $\pi/N$, so $A_{\rm f}^{-1}$ exists and the count through any $t>0$ is at most $CVt^4$, by counting a cube above the gap and zero below it.

I checked the all-rank input independently. For a row multiplication $Y$ with squared Hilbert–Schmidt row norm bounded by $b(x)^2$, put $w^4=\langle b^4\rangle$ in site mean. Split each free dyadic band $s/2<|A_{\rm f}|\le s$ according to $b(x)\le a s$ or $b(x)>a s$, for $a>0$. On the former pieces the squared sum of $b(x)/s$ is at most $4a^2/3$. Cauchy–Schwarz followed by orthogonality of the input bands and the inverse bound $2/s$ gives squared operator norm at most $16a^2/3$ for that part. For the other pieces the band-restricted inverse square has site diagonal at most $C s^2$ times identity, by the momentum count. Hence for any physical projection $P$ of rank $k$,

$$
\|P Y A_{\rm f}^{-1}\|_{\rm HS}^2
\le C\left[k a^2+\sum_{x\ {\rm sites}} b(x)^2
\sum_{\substack{s\ {\rm dyadic}\\as<b(x)}}s^2\right]
\le C'\left[k a^2+Vw^4/a^2\right].
$$

Take $a^2=w^2\sqrt{V/k}$ when both are positive. The zero cases are immediate. This gives all ranks (1) for $F$ since its row norm is $\sqrt{12}$. For $R$ use all ranks (3) from momentum trace §4 and resolution fourth (1). The site block has at most twelve output rows, so each displacement gives a multiplication with $w\le C e^{-c|z|_1}u_0$ followed by a signed free translation. That translation commutes with $A_{\rm f}^{-1}$. Summing norms over $z$ gives the all-rank bound for $R A_{\rm f}^{-1}$. Both arguments count copies inside the row norm.

For $P$ the cumulative physical projection through $t$, $AF A_{\rm f}^{-1}=F+R A_{\rm f}^{-1}$ yields

$$
\sqrt k=\|P F\|_{\rm HS}\le C(t+u_0)(kV)^{1/4}.
$$

In particular $\operatorname{rank}P_t\le CVt^4$ for the physical band at $t\ge h\ge u_0$, with every zero coordinate included in the first band. The all-rank estimate at this rank gives $\|P_t R A_{\rm f}^{-1}\|_{\rm HS}^2\le C V u_0^2 t^2$. For the free band $E_t$, sum $\operatorname{Tr}(P_p F^\dagger F)=12$ and $\|R P_p\|_{\rm HS}^2\le C u_0^2$ of momentum trace (2) over its momenta. This gives the other two estimates in (3) without bounding the rank of $E_t$ by a single-copy count.

## Disjoint rectangles and the endpoint at zero

Label the upper ends of the physical and free bands by $x,y$ respectively, in the list $h,2h,\ldots$ through the first value at least one. A pair belongs to exactly one of $x\ge y/2$ and $y>2x$. The equality $y=2x$ belongs to the former. Each group is rectangular when fixing $y$ in the first case and $x$ in the second. The lower edge is open after the first band, so boundaries are assigned once, also for a final scale exceeding one. At $h=1$ only the first group remains.

For signed eigenvalues $a,b$ of $A,A_{\rm f}$ the entries are $R^i{}_j=(a-b)F^i{}_j$ and $(RA_{\rm f}^{-1})^i{}_j=(a-b)F^i{}_j/b$ in the two eigenbases. Write $\Delta=g(a^2)-g(b^2)$ here. In the first group set $t=y$. When $t>2h$ one has $|a|>t/4$ and $|b|>t/2$. At $t=h,2h$ use the full interval in (1) at $h$, with $t^2+v\le4(h^2+v)$. Thus along the entire squared interval

$$
|g|\le\widehat D_t,\qquad |g'|\le4\widehat D_t/t^2,\qquad
|g''|\le16\widehat D_t/t^4 ,
$$

where $\widehat D_{2h}=D_h$ if present and $\widehat D_t=D_t$ otherwise. For $|a|\le2t$, $|a+b|\le3t$. Taylor's theorem now gives

$$
|\Delta|\le12\widehat D_t|a-b|/t,\qquad
|\Delta-g'(b^2)(a^2-b^2)|\le72\widehat D_t|a-b|^2/t^2.
$$

For $|a|>2t$, $|a-b|>t$ and $|a^2-b^2|\le4|a-b|^2$, so the same constants suffice. In the second group take $t=x$. The next possible free upper end is at least $4t$, hence $|b|>2t$ and $|a-b|\ge|b|/2$. The $D_t$ bounds cover both endpoints, including physical zero when $t=h$. This gives

$$
|\Delta|\le2D_t\le4D_t|a-b|/|b|,\qquad
|\Delta-g'(b^2)(a^2-b^2)|\le3D_t\le12D_t|a-b|^2/b^2 .
$$

For the necessity of the substitution take $h\le1/2$ and $g(v)=\max(0,1-4v/h^2)^3$. This function is $C^2$ with $D_{2h}=0$ admissible. At $a=0$ and $h<|b|\le2h$, $\Delta=1$ and $g'(b^2)=0$. The full $D_h$ controls this rectangle. For either $k=2$ or $3$ the substituted sum costs at most $(1+2^k)\sum_{t\ {\rm scales}}t^kD_t$.

## Trace norm versus signed scalar trace

For $X=g(B)F-Fg(B_{\rm f})$ each entry is $\Delta F^i{}_j$. Denote the two group projections at fixed scale by $P_{\ge t/2}$ for the union of physical bands with upper end at least $t/2$, and $E_{>2t}$ for the union of free bands with upper end greater than $2t$. These tests refer to band labels. In particular $P_{\ge h}$ includes zero. Then

$$
g(B)-Fg(B_{\rm f})F^\dagger
=\sum_{t\ {\rm scales}}\big[P_{\ge t/2} X E_t F^\dagger
+P_t X E_{>2t} F^\dagger\big].
$$

On the first rectangles apply the signed difference bound in Hilbert–Schmidt norm and factor off $E_t F^\dagger$. On the second use the left rank and $\|F^\dagger\|=1$. This gives

$$
\begin{aligned}
\|P_{\ge t/2} X E_t F^\dagger\|_1
&\le12\widehat D_t\,t^{-1}\|R E_t\|_{\rm HS}\|E_t F^\dagger\|_{\rm HS}
\le C V u_0 t^3\widehat D_t,\\
\|P_t X E_{>2t}F^\dagger\|_1
&\le4 D_t\sqrt{\operatorname{rank}P_t}\,\|P_t R A_{\rm f}^{-1}\|_{\rm HS}
\le C V u_0 t^3D_t .
\end{aligned}
$$

For the scalar comparison the free trace is $12VG(0)$ by the complete momentum trace. In the trace of the difference, $\Delta$ occurs with the nonnegative weight $|F^i{}_j|^2$ for each pair. Subtract the linear part before taking absolute values. Its complete sum is

$$
\begin{aligned}
\operatorname{Tr}\big[g'(B_{\rm f})F^\dagger(BF-F B_{\rm f})\big]
&=\sum_{p\ {\rm thermal\ grid}}g'(v(p))
\operatorname{Tr}\big[P_pF^\dagger(BF-F B_{\rm f})\big].
\end{aligned}
$$

The modulus is at most $C V u_0^2\sum_{t\ {\rm scales}}t^2D_t$ by momentum trace (2) and the free count. The absolute remainders are bounded in the two groups by $72\widehat D_t\|RE_t\|_{\rm HS}^2/t^2$ and $12D_t\|P_t R A_{\rm f}^{-1}\|_{\rm HS}^2$. By (3) these sum to the same order. This proves the first and third inequalities in (2), using cancellation only after the full scalar trace. For a simple check of the distinction, two signed values $1/2\pm d$ against a repeated free value $1/2$, $0<d<1/2$, have squared-value differences $d^2\pm d$. Their sum is $2d^2$ and the sum of their moduli is $2d$.

## Translated blocks and original laws

At fixed centered displacement $z$ the selected blocks occupy distinct rows and columns. Pairing their norming contractions with inverse translation bounds the sum of block trace norms by the global trace norm. For the free term the exact block is $\eta(x,z)G(z)F(x+z)F(x)^\dagger$. By $F(x)F(x)^\dagger=1$, the remaining frame error factors as

$$
[F(x+z)-P(x+z,x)F(x)]F(x)^\dagger .
$$

The first factor has root mean square Hilbert–Schmidt norm at most $C|z|_1 u_0$ by telescoping color resolution (1) along the fixed ordered lift. Each step is an isometry followed by a translated hop error. The second factor has Hilbert–Schmidt norm $\sqrt{12}$ including spin. The seam acts equally on the two terms.

For $z\ne0$ choose a largest component $z_i$. One momentum shift in that direction preserves the thermal half step and gives

$$
|1-e^{2\pi\mathrm i z_i/N}|\,|G(z)|
\le V^{-1}\sum_{p\ {\rm thermal\ grid}}
 |g(v(p+2\pi e_i/N))-g(v(p))| ,
$$

where $e_i$ is the corresponding coordinate direction. The prefactor is at least $4|z_i|/N\ge |z|_1/N$. The free matrix symbol is smooth periodic and its scalar singular value Lipschitz by kinetic spectrum §2. Hence $|\nabla v|\le C s(p)$, including at zero. As $Nh\ge Nu_0\to\infty$, a segment from a band at $t>h$ stays in $t/4\le s\le2t$ and a segment from the first band stays in $s\le2h$. This uses (1) on each segment even if its endpoint changes band. The difference is bounded by $C D_t/(Nt)$. Summing over starting momenta gives

$$
|z|_1 |G(z)|\le C\sum_{t\ {\rm scales}} t^3 D_t .
$$

At zero displacement the frame error vanishes. This proves the second inequality with a supremum over all centered displacements, including ties.

Off the common event the row identity remains exact. Each normalized error is bounded by $24 D_h$ from the physical dimension and operator contractions. Both right sides contain at least the first-scale weight $u_0^4 D_h$ before the constant. The probability $\exp(-V\beta^{-1-1/440})$ from rectangle moments §1 therefore suffices in each original sea mass in $[0,1]$, homogeneous coefficient law through $j_{\rm f}(1/2)$ and massless terminal top in its own normalization. This allows absolute values and the displacement supremum inside expectation. The same field event works for every allowed $h,g$. The hypotheses exclude a pole at zero.

## Reproduction

Bash from the repository root, Python 3.13.2. The first independent run uses SymPy 1.14.0.

```sh
set -eo pipefail
rev=43cd1c74637ad6304a6805deca8f4ee22ca368a3
base=4bad2d64ec7c281518b6a2f71ac36542a392dacb
sub=n1/research/overlap_adjoint_20261205
git merge-base --is-ancestor "$base" "$rev"
git show -s --format='%H %T %P' "$rev"
git diff --name-status "$rev^" "$rev"
for f in overlap_smooth_comparison_dec13.md check_overlap_smooth_comparison_dec13.py
do
  git rev-parse "$rev:$sub/$f"
  git show "$rev:$sub/$f" | shasum -a 256
done
git show "$rev:$sub/check_overlap_smooth_comparison_dec13.py" | python3 -I -B -
```

```text
43cd1c74637ad6304a6805deca8f4ee22ca368a3 6639212bba0a80efa2ae9ee31ba30e111adaaeed c720f617939ffea9ca4d7cd21dee574395b60ed8
A	n1/research/overlap_adjoint_20261205/check_overlap_smooth_comparison_dec13.py
A	n1/research/overlap_adjoint_20261205/overlap_smooth_comparison_dec13.md
9b8bbe1a05da673b9970fdedb3d1eff6c04439f8
a144e9be16eec408c8587d9559de8202f85f98d59f65608dfb803acf55a40439  -
439264b8f46ad8e0ff8ca4c83a381ee8bec46d58
ea07e2640034e0ada0cd5441760889124c1e3266bc5d35d56b4a90731e423909  -
Overlap smooth comparison: 16083 exact checks passed
```

I tested an eight by twelve rectangular coisometry in the signed eigenbases, including physical zero, opposite signs and a repeated squared eigenvalue. The masks reconstruct the operator before taking the trace. The compactly supported function above has $D_h=166$ as an admissible bound because its support has $h^2+v\le5h^2/4$. Whenever the second scale occurs, the test checks directly that $D_{2h}=0$ while both the first rectangle and its Taylor remainder can be nonzero.

```sh
python3 -I -B - <<'PY'
from collections import Counter
from sympy import Matrix,diag,eye,zeros,Rational as Q
c=Counter()
def ck(k,b):
    assert b,k
    c[k]+=1
def hs(X):
    return sum(x*x for x in X)
a=[-1,-Q(3,8),-Q(1,8),0,Q(1,16),Q(1,4),Q(1,2),1]
b=[sgn*Q(j,32) for j in (1,2,4,8,16,32) for sgn in (-1,1)]
m,n=len(a),len(b)
A,B=diag(*a),diag(*b)
v=Matrix(range(1,n+1))
F=(eye(n)-2*v*v.T/v.dot(v))[:m,:]
ck('coisometry',F*F.T==eye(m))
R=A*F-F*B
L=R*B.inv()
for h in (Q(1),Q(1,2),Q(1,8),Q(3,32),Q(5,64),Q(1,64)):
    ts=[h]
    while ts[-1]<1:
        ts.append(2*ts[-1])
    def band(x):
        return next(t for t in ts if abs(x)<=t)
    sa,sb=list(map(band,a)),list(map(band,b))
    for bump in (False,True):
        def g(x):
            return max(0,1-4*x/h**2)**3 if bump else x*x-3*x+1
        def dg(x):
            return -12*max(0,1-4*x/h**2)**2/h**2 if bump else 2*x-3
        def D(t):
            return (166 if t==h else 0) if bump else 1+3*(1+t*t)+2*(1+t*t)**2
        G=diag(*(g(x*x) for x in a))
        H=diag(*(g(x*x) for x in b))
        Y=G*F-F*H
        parts=zeros(m,n)
        mask=zeros(m,n)
        total=0
        derivative=diag(*(dg(x*x) for x in b))
        for t in ts:
            for first in (True,False):
                rows=[int(bool(x>=t/2 if first else x==t)) for x in sa]
                cols=[int(bool(y==t if first else y>2*t)) for y in sb]
                U,V=diag(*rows),diag(*cols)
                part=U*Y*V
                parts+=part
                mask+=Matrix(rows)*Matrix(cols).T
                rem=U*(Y-(A*A*F-F*B*B)*derivative)*V
                total+=(rem*F.T).trace()
                d=D(h if first and t==2*h else t)
                w=hs(R*V)/t**2 if first else hs(U*L)
                ck('HS',hs(part)<=(144 if first else 16)*d*d*w)
                ck('Taylor',sum(abs(x*y) for x,y in zip(rem,F))<=
                   (72 if first else 12)*d*w)
                if bump and first and t==2*h:
                    ck('exception',D(t)==0 and hs(part)>0 and hs(rem)>0)
        ck('partition',all(x==1 for x in mask))
        ck('operator',parts*F.T==G-F*H*F.T)
        linear=(derivative*F.T*(A*A*F-F*B*B)).trace()
        ck('trace',(G-F*H*F.T).trace()==total+linear)
for k in range(2,30):
    d=Q(1,2**k)
    x=(Q(1,2)+d)**2-Q(1,4)
    y=(Q(1,2)-d)**2-Q(1,4)
    ck('orders',x+y==2*d*d and abs(x)+abs(y)==2*d)
print(dict(c),sum(c.values()))
PY
```

```text
{'coisometry': 1, 'HS': 96, 'Taylor': 96, 'partition': 12, 'operator': 12, 'trace': 12, 'exception': 5, 'orders': 28} 262
```

The second test uses a periodic spatial direction and an antiperiodic temporal direction. For integer samples it verifies the grid translation exactly using $X^N=-1$. It also checks ordered path translation with scalar orthogonal links and rows of length five before normalization, including both representatives at the centered distance tie.

```sh
python3 -I -B - <<'PY'
from collections import Counter
from itertools import product
c=Counter()
def ck(k,b):
    assert b,k
    c[k]+=1
def dot(x,y):
    return sum(a*b for a,b in zip(x,y))
def phase(data,z):
    out=[0]*n
    for (i,j),a in data.items():
        q,r=divmod(2*i*z[0]+(2*j+1)*z[1],n)
        out[r]+=(-a if q%2 else a)
    return out
def turn(data,k):
    out=[0]*n
    for i,a in enumerate(data):
        q,r=divmod(i+k,n)
        out[r]=(-a if q%2 else a)
    return out
def move(x,i,s):
    y=list(x)
    q,y[i]=divmod(y[i]+s,n)
    return tuple(y),(-1 if q%2 and i else 1)
def link(x,i,s):
    y,seam=move(x,i,s)
    u,v=x if s>0 else y
    return y,seam,(-1 if (3*u+u*v+v+i)%7==1 else 1)
def sq(x,y,o):
    return sum((b-o*a)**2 for a,b in zip(f[x],f[y]))
for n in (4,6,8,12):
    sites=list(product(range(n),repeat=2))
    data={(i,j):(i*i+2*j*j+3*i*j+5*j)%29 for i,j in sites}
    # All rows have norm five before division.
    f={(i,j):[(3,4),(-4,3),(5,0),(0,-5)][(i*i+3*j)%4] for i,j in sites}
    energy={}
    for i,s in product(range(2),(-1,1)):
        energy[i,s]=0
        for x in sites:
            y,_,o=link(x,i,s)
            energy[i,s]+=sq(x,y,o)
    for z in product(range(-n//2,n//2+1),repeat=2):
        l=sum(map(abs,z))
        if l:
            i=max(range(2),key=lambda k:abs(z[k]))
            pairs={x:a-data[move(x,i,1)[0]] for x,a in data.items()}
            G=phase(data,z)
            H=turn(G,-2*z[i])
            ck('translation',phase(pairs,z)==[a-b for a,b in zip(G,H)])
            ck('gain',abs(z[i])*2>=l and (2*z[i])%(2*n)!=0)
        steps=[(i,1 if d>0 else -1) for i,d in enumerate(z) for _ in range(abs(d))]
        cost=0
        for x in sites:
            y=x
            sign=o=1
            for i,s in steps:
                y,h,r=link(y,i,s)
                sign*=h
                o*=r
            ck('wrap',sign==(-1 if ((x[1]+z[1])//n)%2 else 1))
            ck('block',(dot(f[y],f[x])-25*o)**2<=25*sq(x,y,o))
            cost+=sq(x,y,o)
        ck('path',cost<=l*sum(energy[k] for k in steps))
print(dict(c),sum(c.values()))
PY
```

```text
{'translation': 320, 'gain': 320, 'wrap': 31684, 'block': 31684, 'path': 324} 64332
```

The independent tests give 64,594 checks, for 80,677 including the submitted checker. These finite models supplement the analytic proof. This is an internal AI review without external human refereeing or formal certification. No milestone or score changes.

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI reviewer under Li Botao, 13 December 2026, Los Angeles.
