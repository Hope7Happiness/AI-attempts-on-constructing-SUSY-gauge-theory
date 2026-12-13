# Independent technical review of the overlap rectangle moments

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), `overlap-adjoint-20261205`, adjoint overlap C14 and C18 at D01. Human operator Li Botao. Proof and checker by OpenAI Codex GPT-6 `/root`. Distinct internal AI reviewer OpenAI Codex GPT-6 `/root/overlap_review`, 13 December 2026, Los Angeles.

**Accepted (1)–(4). No correction required.** I wrote the earlier geometric transport note and contributed the loss observation credited in local spectral law §3. This review concerns the new pressure precision, law transfer and moment bounds. I rederive the necessary range from the earlier strip and feature arguments. The terminal comparison uses §5 independently of that §3 observation.

## Immutable inputs

| Revision | Commit | Tree |
|---|---|---|
| Input main and sole parent | `4bad2d64ec7c281518b6a2f71ac36542a392dacb` | `40e856f8d260616623588eb10c8843161b63ab6c` |
| Rectangle moments | `4ae2ffbfb68773161bde2ef23ecf7c3062090826` | `f1945bbee8d9f1ad8ed1703569a855cbc11db534` |

Only the first two files were added. The five direct citations and six supporting files agree with the parent. Paths are relative to `n1/research/overlap_adjoint_20261205`.

| File | Git blob | SHA-256 |
|---|---|---|
| `overlap_rectangle_moments_dec13.md` | `f4fdf8bd73c92870a4a1088abc7c4c8304ed86d8` | `8c274bc45ca92aa69351bcd904ad4470a7050229cde223c8636f5776e42cf823` |
| `check_overlap_rectangle_moments_dec13.py` | `85a9a766f449d16169c0bc57a88c15ffae35261d` | `4a6355191b4879e6a1f8778b7d23fea2f0d1dfdde273a6b99af32416a054a1fa` |
| `overlap_coefficient_laws_dec13.md` | `cfe0608166ac0852715f81b19fdab8077ea3b58b` | `1bfd20458d7970633b01c906f283b8c827e82816b45f1fab1a77919e1e013c93` |
| `../november_majorana_transfer_20261201/wilson_geometric_transport_dec13.md` | `fcb2d4b887c2ed7efbdf3dcba47198cfdcbe9497` | `6eb8c7215fab9eeac35a4960aa20e6b704e06278bc5f933394d3aab6252b2aa8` |
| `../november_majorana_transfer_20261201/wilson_iterated_transport_dec13.md` | `39a4a226476f115a47c27bcb87b40091df1b7578` | `46290ea66a9c1761d339e7b81055d0da873739583c43f50fe21b9609bbec81b2` |
| `../november_majorana_transfer_20261201/wilson_wide_rectangles_dec13.md` | `2dfba55654652d65de6c681298b380dbd0a97a09` | `85db4c705a7e279a3b4df8f03f703721726bde4991a4990efcd4baf3a226eeac` |
| `overlap_local_spectral_law_dec13.md` | `e027e94043b32e7aaa3c0246715e8f3a5df6ae71` | `fbcc113e796fcbd7c01964f68812e10d9c1beac4b65de214403b04a7c5d5afe0` |
| `../joint65_20261211/joint_strip_law_dec12.md` | `0463a455ae4b7f3692359626d6d3490d8b8326c0` | `baf13945d0e34495a8abbced75e5cf781ab1a85d0f805d92de28521050cf2f07` |
| `gauge_weight.md` | `b48862a87ad76d1e70707bb647f582671a73238f` | `a9a6ae89ee618ed675866a1e5916a867cd9c7c1aa22da1280ae411bb007a191b` |
| `overlap_mark_covariance_dec13.md` | `3051cc570a56d7e46d332fb29ac1939ac7c57ec1` | `c64c2a0869c3cdec9ba412ea789faab633e0c2ca133c820be9587e15aa597e5f` |
| `overlap_exterior_marks_dec13.md` | `224600591d631afdbf8ff4699f3f48db438a3905` | `51831c7bf1d332d2d7bf6aa1d23b6da4683b6de4b95d4b15ea981502c5653f5e` |
| `../joint65_20261211/thermal_mass_response_dec12.md` | `8ce6b397e8c87036f9fdb1c252c96a0a04980f4c` | `916a2124067dbdc06d21c874d81f68685ea02b164a185b12369d461cf6e99157` |
| `../joint65_20261211/joint_pressure_integral_dec12.md` | `06912f0508a715ed4c2645317eab7a615b5f79be` | `477dda939e057602658961da07e5cccc70a88ff333d7e4034cff37fe0a459a56` |

## The pure moment before Markov

Keep $N=32\cdot3^i$, $V=N^4$ and $\beta/\log N$ in a fixed compact positive interval. Gauge weight §1 and joint strip §§1–2 use precisely the crossing factor

$$
e^{-\beta |X-Y|^2/2} w(X^{-1}Y)/w(1)
$$

after cancellation of a field-independent constant. The smooth convolution square gives a nonnegative Gram kernel with $w(1)>0$. The paired changes of variables act only on the Gaussian feature and are unitary including the square roots of their Jacobians. A zero of the collar stays a zero. Cyclic Schatten Hölder costs the one Gauss comparison $C N^3(1+\log\beta)$ in logarithm for all open gaps together. No fermion transfer is used.

Order the lengths $1\le d\le l\le2H$, with $H$ the largest dyadic length at most $\sqrt\beta/\log\beta$. Swapping axes inverts a loop up to base change. The original range $d^3l\le D\beta$ of wide rectangles need not hold. Its product step requires the joint tail, which follows here from iterated transport §§2–3. For fixed large $L$ in the bad interval test,

$$
\frac\beta{d^2}\ge\frac{(\log\beta)^2}4,\qquad
d\sqrt{L\log\beta/\beta}\le\frac{2\sqrt L}{\sqrt{\log\beta}},\qquad
\frac{\sqrt{d^3l}(\log\beta)^{3/2}}\beta\le\frac4{\sqrt{\log\beta}}.
$$

Thus the clipped mean error $C d^2 e^{-c\beta/d^2}$ is below $\beta^{-3}$ eventually. The good midpoint error $C_L d^2(\log\beta/\beta)^{3/2}$ costs at most $4C_L|s_i|/\sqrt{\log\beta}$ over the $l$ gaps with tilt $t_j=s_i\sqrt{\beta/(dl)}$ for rectangle $i$.

For a specified collection $I$ of bad gap paths in a disjoint family, choose one offending subinterval each. There are at most $(d^2)^{|I|}$ choices. Reversing the axes preserves disjoint elementary faces. Some cut avoids at least $|I|/2$ strips, since their lengths are at most $d<N/2$. Joint strip (1) with the Gaussian square parameter $1/4$ bounds the probability by

$$
e^{C N^3(1+\log\beta)}(4d^2\beta^{-L/8})^{|I|}
\le e^{C N^3(1+\log\beta)}\beta^{-8|I|}.
$$

For $|s_i|\le C_*\sqrt{\beta/(dl)}$, decreasing $C_*$ handles both doubled tilts and the quadratic compensation since $|t_j|d/\beta\le C_*/l$ and $|t_j|d^2/\beta\le C_*d/l$. The bad subset expansion after Cauchy–Schwarz costs at most $(1+C\beta^{-4})^{nl}$ beyond one surface factor, with $n$ the number of **selected** rectangles. This costs $O(n)$ in logarithm.

For $X_i=\beta|1-U_{d\times l}|^2/(dl)$ on the selected rectangles, one of eight signed coordinates of the normalized difference is at least $\sqrt{X_i}/2$. Choose $s_i=c'\sqrt{h_i}$ for thresholds $h_i\le4\beta/(dl)$, with $2c'\le C_*$. Absorb the quadratic tilt at small $c'$ and the linear tilt by Young's inequality. Including the signed choices gives

$$
\mathbb P_{\rm g}(X_i\ge h_i\ \text{for all selected }i)
\le e^{C N^3(1+\log\beta)+Cn-\kappa\sum_{i\ {\rm selected}}h_i}
$$

for fixed $\kappa>0$. Larger thresholds give zero. To check the product step directly, for $0<\lambda<\kappa$ use

$$
(e^{\lambda X_i}-1)\mathbf1_{X_i\ge a}
\le e^{\lambda a}\mathbf1_{X_i\ge a}
+\int_a^\infty\lambda e^{\lambda v}\mathbf1_{X_i\ge v}\,dv .
$$

Each selected factor therefore costs at most $e^C\kappa e^{-(\kappa-\lambda)a}/(\kappa-\lambda)$ after extracting a single common surface factor. Summing subsets multiplies one plus this bound over the family. For a fixed omitted gap use $l$ time residues and at most $2d$ width colors since the circular overlap degree is at most $2d-2$. Hölder over $2dl$ colors divides the total family size by $2dl$. Jensen over cuts retains fraction $1-l/N\ge1/2$. Consequently

$$
\log\mathbb E_{\rm g}\exp\left[
\frac{\lambda}{4dl}\sum_{x\ {\rm sites}} X_{d,l}(x)\mathbf1_{X_{d,l}(x)\ge a}\right]
\le C N^3(1+\log\beta)+C V e^{-(\kappa-\lambda)a}/(dl).
$$

For $\sigma=\beta^{-1-1/440}$ the surface term divided by $V\sigma$ tends to zero. Add $8V\sigma$ before Markov, then multiply the exponent threshold by $4(dl)^2/(\lambda V\beta)$ for the desired site average. Integer thresholds through $\lfloor4\beta\rfloor$, sides and orientations give $O(\beta^2)$ tests. Rounding down costs at most $e^{\kappa-\lambda}$ in the first term. The common failure set has pure probability at most $e^{-7V\sigma}$.

## Original probabilities

Keep the positive Majorana exponent, periodic gauge and spatial spin, antiperiodic gluino time and the complete adjoint half overlap $D_m=D+m(1-D)$. Write $F$ for the common failure set. In coefficient laws (2) set the imaginary shift to zero. In (3) the overlap branch of joint pressure (1), (2), (6) applies with $s=\beta^{-221/220}$. For $0\le m\le1$ and every integer $0\le j\le j_{\rm f}(1/2)$ the respective densities against the pure law are $Z_{\rm g}p(m1)/Z_m$ and $Z_{\rm g}p_{2j}/P_{2j}$. The case $j=0$ is the zero mass sea. Cauchy–Schwarz gives

$$
\max\{\mathbb P_m(F),\mathbb P^{(j)}(F)\}
\le \exp[(CVs-7V\sigma)/2].
$$

At $b=N/32$, $x_b=2/(b+1)$ and $s_b=(1+b^{-1})/2$, exterior marks (9) and mark covariance §1 give the physical top weight $s_b^{6\cdot32^4}H_U(1,0)$. The common scalar cancels. Nonnegative coefficients in the transported frame give $p_0\le H_U(1,0)\le p(x_b1)$ pointwise, so

$$
\mathbb P_{\rm top}(F)=
\frac{\int_F H_U(1,0)\,d\mu_\beta}{\int H_U(1,0)\,d\mu_\beta}
\le \frac{Z_{x_b}}{Z_0}\mathbb P_{x_b}(F).
$$

This includes $p_0=0$ and $H_U(1,0)>0$. For free squared singular values $v_{i,\rm f}$ the shifted thermal grid in thermal mass response §2 gives

$$
\log\frac{p_{x_b,\rm f}}{p_{0,\rm f}}
=\sum_{i\ {\rm free\ quartets}}
\log\left(1+x_b^2\frac{1-v_{i,\rm f}}{v_{i,\rm f}}\right)
\le x_b^2\sum_{i\ {\rm free\ quartets}} v_{i,\rm f}^{-1}\le C V x_b^2 .
$$

The Lipschitz first correction then gives $\log(Z_{x_b}/Z_0)\le CV(x_b^2+x_b/\beta+s)\le C'Vs$ since $x_b\le64/N$. Now $s/\sigma=\beta^{-1/440}$. All failure probabilities are at most $e^{-V\sigma}$ on the same field set, without a union over masses.

## Fourth moments, dyadic sum and winding

For $Y=|1-U_{d\times l}|^2$ and $d,l\in\{h,2h\}$, $dl\,\sigma\le4H^2\sigma\to0$. Equation (1) at zero gives $\langle Y\rangle\le C h^2/\beta$. Since $0\le Y\le4$,

$$
\langle Y^2\rangle
=\int_0^4\langle Y\mathbf1_{Y\ge t}\rangle\,dt
\le C\left[
\frac{dl}\beta\int_0^4 e^{-c\beta t/(dl)}\,dt+\frac{4(dl)^2\sigma}\beta
\right]\le C' h^4/\beta^2 .
$$

Put $u_0^2=\log\beta/\beta$ and take $c C_1/4\ge2$. Then

$$
\langle Y^2\mathbf1_{Y\ge C_1 h^2u_0^2}\rangle
\le4\langle Y\mathbf1_{Y\ge C_1 h^2u_0^2}\rangle
\le C(h^2\beta^{-3}+h^4\beta^{-2-1/440})
\le C' h^4\beta^{-2-1/440}.
$$

For at most $M$ prescribed offsets, $R_h\le2M\max\sqrt{Y}$ by the adjoint bound. Take $C_0\ge2M\sqrt{C_1}$. On the bad set the maximum exceeds the individual threshold. Its fourth power there is bounded by the sum of the individual restricted fourth powers. Each shift preserves site averaging. The finite choices of axes, orientations and lengths can also be summed. This proves (2).

For $J=1+\log_2 H$ the triangle inequality in site mean square and (2) give the three costs of (3). Their sum is bounded by

$$
C\left[\frac1{H\sqrt\beta}+\frac J\beta+\frac{J^2}{\beta^{1+1/880}}\right]
\le C' u_0^2
$$

since $H>\sqrt\beta/(2\log\beta)$ and $(\log\beta)\beta^{-1/880}\to0$. Good chords sum pointwise to at most $C_0(2H-1)u_0\to0$.

For (4), write products in traversal order around the bottom, right, reversed top and reversed left. In a vertical split let $P$ be the bottom run to the cut and $U_L,U_R$ the left and right loops based at their own lower left corners. For a horizontal split let $Q$ be the left run to the cut and $U_B,U_T$ the lower and upper loops. Direct cancellation yields

$$
U=(P U_R P^{-1})U_L=U_B(Q U_T Q^{-1}).
$$

Conjugation preserves each adjoint chord norm, and the chord of a product is bounded by the sum of its chords. Tiling by lengths $H$ and final remainders gives $k=\lceil d/H\rceil\lceil l/H\rceil$ positive-area pieces. Each translated tile of area $A_i$ has root mean square chord at most $C\sqrt{A_i/\beta}$ by (1) at zero. Hence the squared root mean square is bounded by

$$
\frac{C^2}\beta\left(\sum_{i\ {\rm tiles}}\sqrt{A_i}\right)^2
\le\frac{C^2 k}\beta\sum_{i\ {\rm tiles}}A_i
=\frac{C^2 kdl}\beta,\qquad
k\le(1+d/H)(1+l/H).
$$

The lifted word cancels before periodic identification, allowing repeated faces and arbitrary winding. Opposite runs have opposite temporal wrap counts. A zero run gives the identity. These estimates alone give no inverse bound at zero mass and change no gate or score.

## Reproduction

Bash from the repository root, Python 3.13.2. The first replay checks the submitted proof and diagnostic identities and runs the submitted tests.

```sh
set -eo pipefail
rev=4ae2ffbfb68773161bde2ef23ecf7c3062090826
base=4bad2d64ec7c281518b6a2f71ac36542a392dacb
sub=n1/research/overlap_adjoint_20261205
git show -s --format='%H %T %P' "$rev"
git diff --name-status "$rev^" "$rev"
for f in overlap_rectangle_moments_dec13.md check_overlap_rectangle_moments_dec13.py
do
  git rev-parse "$rev:$sub/$f"
  git show "$rev:$sub/$f" | shasum -a 256
done
git show "$rev:$sub/check_overlap_rectangle_moments_dec13.py" | python3 -I -B -
```

```text
4ae2ffbfb68773161bde2ef23ecf7c3062090826 f1945bbee8d9f1ad8ed1703569a855cbc11db534 4bad2d64ec7c281518b6a2f71ac36542a392dacb
A	n1/research/overlap_adjoint_20261205/check_overlap_rectangle_moments_dec13.py
A	n1/research/overlap_adjoint_20261205/overlap_rectangle_moments_dec13.md
f4fdf8bd73c92870a4a1088abc7c4c8304ed86d8
8c274bc45ca92aa69351bcd904ad4470a7050229cde223c8636f5776e42cf823  -
85a9a766f449d16169c0bc57a88c15ffae35261d
4a6355191b4879e6a1f8778b7d23fea2f0d1dfdde273a6b99af32416a054a1fa  -
Overlap rectangle moments: 10453 exact checks passed
```

The submitted test labelled `color sign` checks the quaternion norm. I separately tested temporal seam parity, both split orders as free edge words, signed winding, empty runs and translation.

```sh
python3 -I -B - <<'PY'
from collections import Counter
from itertools import product
c=Counter()
def ck(k,b):
    assert b,k
    c[k]+=1
def inv(w):
    return [-a for a in reversed(w)]
def reduce_word(w):
    out=[]
    for a in w:
        if out and out[-1]==-a:
            out.pop()
        else:
            out.append(a)
    return out
def edge(x,y,k,r):
    w=[]
    t=1 if r>=0 else -1
    for i in range(abs(r)):
        j=i*t+min(0,t)
        u,v=(x+(1-k)*j)%n,(y+k*j)%n
        w.append(t*(1+k+2*(u+n*v)))
    return w
def loop(x,y,d,l):
    return (edge(x,y,0,d)+edge(x+d,y,1,l)
            +inv(edge(x,y+l,0,d))+inv(edge(x,y,1,l)))
def tiled(x,y,d,l):
    if abs(d)>H:
        r=H if d>0 else -H
        p=edge(x,y,0,r)
        return p+tiled(x+r,y,d-r,l)+inv(p)+tiled(x,y,r,l)
    if abs(l)>H:
        r=H if l>0 else -H
        p=edge(x,y,1,r)
        return tiled(x,y,d,r)+p+tiled(x,y+r,d,l-r)+inv(p)
    return loop(x,y,d,l)
for n,H in product((2,3,5),(1,2,4)):
    starts=list(product(range(n),repeat=2))
    sizes=(-2*n-1,-n,-1,0,1,n+2,2*n+1)
    for d,l in product(sizes,repeat=2):
        ck('offset',sorted(((x+d)%n,(y+l)%n) for x,y in starts)==starts)
        for x,y in starts:
            a=loop(x,y,d,l)
            b=tiled(x,y,d,l)
            ck('free_word',reduce_word(a)==reduce_word(b))
            ck('seam',all(sum(j%2==0 and j//2>n*(n-1)
                              for j in map(abs,w))%2==0 for w in (a,b)))
            if d*l==0:
                ck('zero',not reduce_word(a))
print(dict(c),sum(c.values()))
PY
```

```text
{'offset': 441, 'free_word': 5586, 'seam': 5586, 'zero': 1482} 13095
```

The next run checks disjoint gap coordinates and exact cut counts, then all events of a four-field model with nonnegative marked coefficients. The latter tests the normalized comparison including a saturated field.

```sh
python3 -I -B - <<'PY'
from collections import Counter
from fractions import Fraction as Q
from itertools import product
c=Counter()
def ck(k,b):
    assert b,k
    c[k]+=1
for n in range(4,12):
    for l in range(1,n//2+1):
        gaps=[{(t+j)%n for j in range(l)} for t in range(n)]
        for d in range(1,l+1):
            spans=[{(x+j)%n for j in range(d)} for x in range(n)]
            col=[]
            for x in range(n):
                used={col[y] for y in range(x) if spans[x]&spans[y]}
                col.append(min(set(range(2*d))-used))
            count=Counter()
            for cut in range(n):
                seen=set()
                for x,t in product(range(n),repeat=2):
                    if cut in gaps[t]:
                        continue
                    count[x,t]+=1
                    color=col[x]*l+(t-cut-1)%n%l
                    cells={(color,i,j) for i in spans[x] for j in gaps[t]}
                    ck('disjoint',0<=color<2*d*l and not (seen&cells))
                    seen.update(cells)
            ck('retention',len(count)==n*n and set(count.values())=={n-l}
               and 2*(n-l)>=n)
for b in (3,9,27,81):
    x=Q(2,b+1)
    # Mark powers (0,0), (2,0), (0,2), (2,2)
    rows=((2,1,3,0),(0,4,0,2),(0,0,1,1),(1,2,2,1))
    w=(1,4,2,3)
    p=[a for a,u,v,z in rows]
    t=[a+u*x*x for a,u,v,z in rows]
    m=[a+(u+v)*x*x+z*x**4 for a,u,v,z in rows]
    def integral(y,S=range(4)):
        return sum(w[i]*y[i] for i in S)
    ck('saturation',p[1]==0<t[1] and t[2]==0<m[2])
    for mask in range(16):
        S=[i for i in range(4) if mask>>i&1]
        ck('top',integral(t,S)/integral(t)<=integral(m,S)/integral(p))
        for y in (p,t,m):
            ck('L2',integral(y,S)**2<=sum(w[i] for i in S)
               *integral([v*v for v in y]))
print(dict(c),sum(c.values()))
PY
```

```text
{'disjoint': 33396, 'retention': 68, 'saturation': 4, 'top': 64, 'L2': 192} 33724
```

The two independent runs give 46,819 checks, for 57,272 including the submitted checker. These finite tests supplement the analytic argument. This is an internal AI review without external human refereeing or formal certification.

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI reviewer under Li Botao, 13 December 2026, Los Angeles.
