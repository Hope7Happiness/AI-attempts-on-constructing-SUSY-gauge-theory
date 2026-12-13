# Independent technical review of the overlap momentum trace

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), `overlap-adjoint-20261205`, adjoint overlap C14 and C18 at D01. Human operator Li Botao. Proof and checker by OpenAI Codex GPT-6 `/root`. Distinct internal AI reviewer OpenAI Codex GPT-6 `/root/overlap_review`, 13 December 2026, Los Angeles.

**Accepted (1)–(4). No correction required.** The output multiplication estimate is for $RR^\dagger$. The cancellation in the linear contour term uses a common spin test with the identity on color and copies. I wrote the earlier geometric transport note and reviewed rectangle moments and binary averages. Here I also check the spatially varying color resolution used as input.

## Immutable inputs

| Revision | Commit | Tree |
|---|---|---|
| Input main | `4bad2d64ec7c281518b6a2f71ac36542a392dacb` | `40e856f8d260616623588eb10c8843161b63ab6c` |
| Sole direct parent | `bc75f5ff6f69ff7c1dfb01831c4994148741be84` | `6921958a3a619b0ad829ed88ebce3bb70cf32588` |
| Momentum trace | `9647cc9e9750dce12032b70c09b54101a56be60c` | `3b9a37e5033e60ae25355707557464c9da2b3375` |

Only the first two files were added. All four direct references and the three supporting files agree with the parent. Paths are relative to `n1/research/overlap_adjoint_20261205`.

| File | Git blob | SHA-256 |
|---|---|---|
| `overlap_momentum_trace_dec13.md` | `91f4a6c1681606ccdc75c2fa8e0da525261d2b0c` | `4d52b602a520bf7b5f624a613e2675e5d90551157256c70f1cc7c8b65388adb8` |
| `check_overlap_momentum_trace_dec13.py` | `fe148479f020f9109b1a2854f120be5e336c588c` | `3ce10eff53b64a5b5676978461a258e81e89a0c94815941ec1bb469c58257f99` |
| `overlap_color_resolution_dec13.md` | `9e1b00a10c0d3b3d6d1eb0931b0969a01174264d` | `d30d90a9221cc888e77cbec10a41ac606e5a754d1ba664ed812f41e9429ea12b` |
| `overlap_kinetic_comparison_dec13.md` | `417f44a575b99d9b7207110224651a93f045e8c1` | `e0c8d683807f560a01720d4a82683f4acf05f6dd9a1af928c947034c8ab87691` |
| `plaquette_low_mode_count.md` | `eabdc56e95619b72c8ac73711bea90fe9a2a365f` | `8c6087ecd04158d1fdf65b820ccca94055ed7bdfa1a3fcc6fab3c8ac8f30e219` |
| `../joint65_20261211/transported_resolvent_dec12.md` | `29b4b06c515540e9473371e487e814a2859debd6` | `98b1b4d7ff0f70eacd31490202f9e0aba71692952ec5f848b9b6d9b97a44d7bf` |
| `overlap_binary_averages_dec13.md` | `2eb90057cda719ce3a56a4de5e4dcc1f8ca44e1f` | `8aa4881db5256a3ef4ed3f8a79cdc52d95e2dc6d4852cb7569fb0f0556bdf25e` |
| `overlap_rectangle_moments_dec13.md` | `f4fdf8bd73c92870a4a1088abc7c4c8304ed86d8` | `8c274bc45ca92aa69351bcd904ad4470a7050229cde223c8636f5776e42cf823` |
| `gauge_weight.md` | `b48862a87ad76d1e70707bb647f582671a73238f` | `a9a6ae89ee618ed675866a1e5916a867cd9c7c1aa22da1280ae411bb007a191b` |

## Spatially varying resolution

Keep $V=N^4$, $N=32\cdot3^i$, $\beta/\log N$ in a compact positive interval, $u_0=\sqrt{\log\beta/\beta}$ and the original common rectangle event. Gauge links and spatial spin are periodic, temporal spin antiperiodic. Use the smooth gauge collar, positive Majorana exponent and full thermal adjoint half overlap.

First use the notation of color resolution §§2–3. The binary rows $B_j(x)$ have width $3V$ for $h_j=2^j$ through $h_J\le1/u_0<2h_J$. With $H$ the dyadic length through $\sqrt\beta/\log\beta$ in this paragraph, put $e_j=h_j(1+h_j/H)/\sqrt\beta$. The full row contraction, trace deficit $E_j$ and bond error $b_j$ of binary averages (2) supply

$$
0\le B_j B_j^\dagger\le1,\qquad
\langle E_j^2\rangle\le C e_j^4,\qquad
\langle b_j^4\rangle\le C h_j^{-4}.
$$

The brackets denote site mean at fixed orientation. Reverse bonds use translation and orthogonality. Suppress $j$ and compare $B$ to $O B'$ across a bond. Their squared norms differ by at most $2\sqrt3\,b_j$. Thus the sine and cosine of the cutoff angle are Lipschitz in this difference with constant at most $2\pi$. At nonzero cosine the trace deficit is below $1/2$, so all eigenvalues of $BB^\dagger$ exceed $1/2$. The row squares differ in operator norm by at most $2 b_j$ after conjugation. For matrices $X,Y\ge1/2$ the resolvent difference gives

$$
\|X^{-1/2}-Y^{-1/2}\|
\le\frac2\pi\|X-Y\|\int_0^\infty(1/2+t^2)^{-2}dt
=\sqrt2\|X-Y\|.
$$

Thus the normalized rows $U,U'$ satisfy $\|c U-O c'U'\|_{\rm HS}\le C b_j$ when both cosines are positive. If one vanishes the same estimate follows from $|c-c'|$ and row norm $\sqrt3$. The value of any unused singular row drops out.

Concatenating on disjoint columns gives $F_jF_j^\dagger=1_3$ at every site, even outside the event. For the old rows $X,Y$ after transporting the second to the first site, their squared norms are three. The sine weights satisfy exactly

$$
\|sX-s'Y\|_{\rm HS}^2=3(s-s')^2+ss'\|X-Y\|_{\rm HS}^2 .
$$

This coefficient $ss'\le1$ prevents multiplicative growth with depth. In the expansion of the final squared bond error, the weight of every level $j<J$ is bounded by $\mathbf1_{\{E_{j+1}(x)>1/4\}}$. The initial row is bounded and uses the analogous indicator at level zero. Site Cauchy–Schwarz and the second deficit moment therefore give

$$
\begin{aligned}
\langle a_J\rangle
&\le C\left[h_J^{-2}+e_0^4+
\sum_{\substack{0\le j<J\\{\rm levels}}}h_j^{-2}e_{j+1}^2\right]\\
&\le C'\left[h_J^{-2}+\beta^{-2}
+\frac{J+h_J^2/H^2}{\beta}\right]\le C'' u_0^2.
\end{aligned}
$$

Here $a_J$ is the final squared row difference, $h_J>1/(2u_0)$ and $h_J^2/H^2\le4\log\beta$. This verifies the variable weights without assuming independence. For the final real rows the local trace identity follows by expanding the square,

$$
\operatorname{tr}_3[(O(x,x')F(x')-F(x))F(x)^\dagger]
=-\tfrac12\|O(x,x')F(x')-F(x)\|_{\rm HS}^2 .
$$

## Dimensions, hops and Hermitian kernel

With the indicated site-labeled fallback and one disjoint site-labeled set per level, there are $K=(J+2)V$ color copies. At a site the color row is $3$ by $3K$. After tensoring by spin, $F$ maps $12KV$ input coordinates to $12V$ output coordinates and $FF^\dagger=1_{12V}$. The free momentum projection $P_p$ has rank $12K$, and every site diagonal block is $1_{12K}/V$. Since $F$ acts by multiplication,

$$
\operatorname{Tr}(P_pF^\dagger F)=
\frac4V\sum_{x\ {\rm sites}}\operatorname{tr}_3[F(x)F(x)^\dagger]=12 .
$$

Return to the manuscript's $H=\mathrm{chir}\,H_0$. The kinetic stencil is

$$
H_0=3-\sum_{i\ {\rm axes}}\left[
\frac{1-\gamma_i}2 T_i+\frac{1+\gamma_i}2 T_i^\dagger\right].
$$

Each bracket is unitary on complementary spin subspaces, so $\|H\|\le7$. This sharpens the coarser upper bound in gauge weight §1. The same source and plaquette comparison (2) give $H^2=H_0^\dagger H_0\ge1/2$, also at free links. For $S=\operatorname{sign}H$ the half overlap has $2D-1=\mathrm{chir}\,S$ unitary. Thus $A=\mathrm{chir}\,D_m=(1+m)\mathrm{chir}/2+(1-m)S/2$ is Hermitian and

$$
B_m=A^2=\frac{1+m^2}{2}
+\frac{1-m^2}{4}(\mathrm{chir}\,S+S\,\mathrm{chir})
=m^2+(1-m^2)(D+D^\dagger)/2 .
$$

For $Q=HF-FH_{\rm f}$ the diagonal term vanishes. Each hop is the color difference above times the seam and a spin matrix of squared Hilbert–Schmidt norm two. At a single momentum each column acquires the plane-wave factor of modulus $V^{-1/2}$. Cauchy–Schwarz over eight hops and summation over all spin, color and copy columns give

$$
\|QP_p\|_{\rm HS}^2\le
\frac{16}{V}\sum_{x\ {\rm sites}} b(x)^2\le C u_0^2 ,
$$

where $b(x)^2$ is the sum of the eight squared color differences in (3). No extra copy multiplicity remains.

## Full contour trace

The stated positive contour encloses $[1/\sqrt2,7]$ and excludes $[-7,-1/\sqrt2]$, at distance at least $1/\sqrt2-1/4$ from both spectra. With $Z=(\zeta-H)^{-1}$ and $Z_{\rm f}=(\zeta-H_{\rm f})^{-1}$,

$$
ZF-FZ_{\rm f}=ZQZ_{\rm f},\qquad
F^\dagger Z-Z_{\rm f}F^\dagger=Z_{\rm f}Q^\dagger Z .
$$

For the second identity multiply on the left by $\zeta-H_{\rm f}$ and on the right by $\zeta-H$. The result is $F^\dagger H-H_{\rm f}F^\dagger$. Both resolvents retain the same complex parameter. Substitution gives (4),

$$
F^\dagger(ZF-F Z_{\rm f})
=Z_{\rm f}F^\dagger Q Z_{\rm f}+Z_{\rm f}Q^\dagger Z Q Z_{\rm f}.
$$

Since $P_p$ commutes with $Z_{\rm f}$, integrating the first identity gives $R=AF-FA_{\rm f}=(1-m)\oint ZQZ_{\rm f}\,d\zeta/(2\pi\mathrm i)$ and $\|RP_p\|_{\rm HS}^2\le C u_0^2$.

Let $T$ be the same spin contraction on every color and copy. Cycling the quadratic term against $P_p T$ gives

$$
\left|\operatorname{Tr}\big[
(P_p Z_{\rm f}T Z_{\rm f}P_p)(QP_p)^\dagger Z(QP_p)\big]\right|
\le \|Z_{\rm f}\|^2\|Z\|\,\|QP_p\|_{\rm HS}^2 .
$$

The linear term after cycling uses the same free spin test $Z_{\rm f}(p)T Z_{\rm f}(p)$ on each color and copy, with the factors kept in this order. On a hop from $x'$ to $x$, the momentum trace contributes $e^{\mathrm i p\cdot(x'-x)}/V$. The antiperiodic grid gives $e^{\mathrm i N p_4}=-1$, canceling the seam on a wrap. The rectangular trace on the remaining factor equals

$$
\operatorname{tr}_{3K}\!\left[F(x)^\dagger(O F(x')-F(x))\right]
=\operatorname{tr}_3\!\left[(O F(x')-F(x))F(x)^\dagger\right] .
$$

It is exactly minus half the squared color difference. The linear term is consequently bounded by $C V^{-1}\sum_{x\ {\rm sites}} b(x)^2$. This step needs the complete color and copy sum.

For the sign difference $S F-F S_{\rm f}$ the contour measure is twice $d\zeta/(2\pi\mathrm i)$ because the sign is twice the positive spectral projection minus identity. The two chirality terms in $B_m$ agree after taking the trace since $F$ intertwines spin and $P_p$ commutes with chirality. Explicitly,

$$
\operatorname{Tr}[P_p F^\dagger(B_m F-FB_{m,\rm f})]
=\frac{1-m^2}{2}\operatorname{Tr}[P_p\,\mathrm{chir}\,
F^\dagger(SF-FS_{\rm f})] .
$$

This proves the middle line of (2) for all $0\le m\le1$. At $m=1$ both differences vanish. At $m=0$ the contour gap is that of $H$ and allows exact zeros of $D$.

## Scalar domination on the output

Conjugation by $e^{a d(\cdot,y)}$ changes the range-one kernel by at most $Ca$ in operator norm using the row and column sums. Here $d$ is periodic graph distance. Choosing $a$ below a fixed multiple of the contour gap bounds the conjugated resolvent uniformly. This is the argument of transported resolvent §3 and holds unchanged on the direct sum. In particular operator norms of the free $12K$ by $12K$ site blocks are the single-copy norms.

From the integral for $R$, each $12$ by $12K$ block obeys

$$
\|R(x,y)\|\le C\sum_{z\ {\rm sites}} e^{-c d(x,z)} b(z)e^{-c d(z,y)}
\le C k(x,y)\sum_{z\ {\rm sites}} k(x,z)b(z)
$$

with $k(x,y)=e^{-c d(x,y)/2}$. The bounded neighbor distance and number of neighbors enter only the constant. Both row and column sums of $k$ are bounded by $L=[(1+e^{-c/2})/(1-e^{-c/2})]^4$ from the four integer directions. For $v$ in the original $12V$-dimensional space, two weighted Cauchy–Schwarz estimates yield

$$
\|(R^\dagger v)(y)\|^2\le C^2 L^2
\sum_{x\ {\rm sites}} k(x,y)\|v(x)\|^2
\sum_{z\ {\rm sites}} k(x,z)b(z)^2 .
$$

Sum in $y$ and take $M(x)=C^2L^3\sum_{z\ {\rm sites}}k(x,z)b(z)^2$. This proves $RR^\dagger\le M$ on the output and

$$
V^{-1}\sum_{x\ {\rm sites}}M(x)
\le C^2 L^4 V^{-1}\sum_{x\ {\rm sites}} b(x)^2\le C' u_0^2 .
$$

The proof controls the entire output quadratic form with a site scalar, uniformly in the number of free copies.

## Reproduction

Bash from the repository root, Python 3.13.2. Both independent tests use SymPy 1.14.0.

```sh
set -eo pipefail
rev=9647cc9e9750dce12032b70c09b54101a56be60c
base=4bad2d64ec7c281518b6a2f71ac36542a392dacb
sub=n1/research/overlap_adjoint_20261205
git merge-base --is-ancestor "$base" "$rev"
git show -s --format='%H %T %P' "$rev"
git diff --name-status "$rev^" "$rev"
for f in overlap_momentum_trace_dec13.md check_overlap_momentum_trace_dec13.py
do
  git rev-parse "$rev:$sub/$f"
  git show "$rev:$sub/$f" | shasum -a 256
done
git show "$rev:$sub/check_overlap_momentum_trace_dec13.py" | python3 -I -B -
```

```text
9647cc9e9750dce12032b70c09b54101a56be60c 3b9a37e5033e60ae25355707557464c9da2b3375 bc75f5ff6f69ff7c1dfb01831c4994148741be84
A	n1/research/overlap_adjoint_20261205/check_overlap_momentum_trace_dec13.py
A	n1/research/overlap_adjoint_20261205/overlap_momentum_trace_dec13.md
91f4a6c1681606ccdc75c2fa8e0da525261d2b0c
4d52b602a520bf7b5f624a613e2675e5d90551157256c70f1cc7c8b65388adb8  -
fe148479f020f9109b1a2854f120be5e336c588c
3ce10eff53b64a5b5676978461a258e81e89a0c94815941ec1bb469c58257f99  -
Overlap momentum trace: 5248 exact checks passed
```

In a one-axis finite model I retained four spin coordinates, three colors, three copies and four antiperiodic phases. The kernel has square one. The matrix `W` inserts the unnormalized free plane wave into the rectangular map, so the projected trace divides by four sites. Two nonreal contour points test (4). The negative control verifies that conjugating the middle resolvent would change the answer.

```sh
python3 -I -B - <<'PY'
from collections import Counter
from sympy import (Matrix,diag,eye,I,sqrt,kronecker_product as kron,
                   Rational as Q,expand,zeros)
c=Counter()
def ck(k,b):
    assert b,k
    c[k]+=1
def hs2(X):
    return expand(sum(a*a.conjugate() for a in X))
def eq(X,Y):
    return all(expand(v)==0 for v in X-Y)
def trace_spin(S,X):
    return expand((kron(S,eye(9))*X).trace()/4)
n=4
rot=[eye(3),Matrix([[0,1,0],[-1,0,0],[0,0,1]]),
     Matrix([[0,1,0],[0,0,1],[1,0,0]]),diag(-1,1,-1)]
pairs=[(1,0),(0,1),(Q(3,5),Q(4,5)),(Q(5,13),Q(12,13))]
f=[]
T=zeros(12)
for x in range(n):
    T[3*x:3*x+3,3*((x+1)%n):3*((x+1)%n)+3]=(-1 if x==3 else 1)*rot[x]
    a,b=pairs[x]
    u,v=pairs[(x+1)%4]
    f.append((a*rot[x]).row_join(b*u*rot[(x+2)%4]).row_join(b*v*eye(3)))
    ck('row',f[-1]*f[-1].T==eye(3))
chi=diag(*[Matrix([[0,-I],[I,0]])]*2)
C=kron(chi,eye(12))
H=-C*diag(T.T,T,T.T,T)
ck('gap',H.H==H and H*H==eye(48))
cost=sum(hs2(rot[x]*f[(x+1)%n]-f[x]) for x in range(n))
for j in range(4):
    w=expand(((1+I)/sqrt(2))**(2*j+1))
    ck('seam',expand(w**4)==-1)
    W=kron(eye(4),Matrix.vstack(*[expand(w**x)*f[x] for x in range(n)]))
    h=-chi*diag(w.conjugate(),w,w.conjugate(),w)
    B=kron(h,eye(9))
    q=(H*W-W*B).expand()
    ck('mass',trace_spin(eye(4),W.H*W)==12)
    ck('hop',hs2(q)==4*cost)
    a=(W.H*q).expand()
    # Spin trace of the first hopping variation.
    for S in (eye(4),chi,diag(1,-1,1,-1),h):
        left=trace_spin(S,a)
        right=expand(-(S*h).trace()*cost/(2*n))
        ck('first',expand(left-right)==0)
    for m in (0,Q(1,5),1):
        A=((1+m)*C+(1-m)*H)/2
        D=((1+m)*kron(chi,eye(9))+(1-m)*B)/2
        lhs=trace_spin(eye(4),W.H*(A*A*W-W*D*D))
        ck('square',expand(lhs-(1-m*m)*trace_spin(chi,a)/2)==0)
    for z in (Q(1,4)+I,3-I):
        Z=(z*eye(48)+H)/(z*z-1)
        r=(z*eye(4)+h)/(z*z-1)
        R=kron(r,eye(9)).expand()
        lhs=(W.H*(Z*W-W*R).expand()).expand()
        lin=((R*a).expand()*R).expand()
        qr=(q*R).expand()
        res=((R*q.H).expand()*(Z*qr).expand()).expand()
        ck('complex',eq(lhs,lin+res))
        wrong=((R*q.H).expand()*(Z.H*qr).expand()).expand()
        ck('conjugate_control',not eq(lhs,lin+wrong))
        ck('cycle',expand(trace_spin(chi,lin)+(r*chi*r*h).trace()*cost/(2*n))==0)
print(dict(c),sum(c.values()))
PY
```

```text
{'row': 4, 'gap': 1, 'seam': 4, 'mass': 4, 'hop': 4, 'first': 16, 'square': 12, 'complex': 8, 'conjugate_control': 8, 'cycle': 8} 69
```

The second test uses two levels of adaptive weights including both threshold equalities, the interior of the transition and singular rows. For a separate rectangular matrix model it verifies the output majorant by exact leading principal minors for each nonzero binary profile and checks the zero profile directly.

```sh
python3 -I -B - <<'PY'
from collections import Counter
from itertools import product
from sympy import Matrix,diag,Rational as Q,eye,zeros,sqrt,pi,cos,sin,expand
c=Counter()
def ck(k,b):
    assert b,k
    c[k]+=1
O=Matrix([[0,1,0],[0,0,1],[1,0,0]])
samples=[0,Q(1,4),Q(3,8),Q(1,2),1,3]
def shape(E,U):
    G=diag(1-E,1,1) if E<=1 else zeros(3)
    B=G.applyfunc(sqrt)*U
    ck('deficit',(eye(3)-B*B.T).trace()==E)
    theta=2*pi*max(0,min(Q(1,4),E-Q(1,4)))
    c,s=cos(theta),sin(theta)
    if c:
        W=G.applyfunc(sqrt).inv()*B
        ck('polar',W==U)
    else:
        W=eye(3)
    return c*W,s
def hs(X):
    return expand(sum(a*a for a in X))
for E,G in product(samples,repeat=2):
    x=eye(3).row_join(zeros(3))
    y=zeros(3).row_join(eye(3))
    for d,e in ((E,G),(G,E)):
        a,b=shape(d,eye(3))
        h,k=shape(e,O)
        rhs=hs(a-O*h)+3*(b-k)**2+b*k*hs(x-O*y)
        x,y=a.row_join(b*x),h.row_join(k*y)
        ck('resolution',x*x.T==eye(3) and y*y.T==eye(3))
        ck('carried',expand(hs(x-O*y)-rhs)==0)
        ck('trace',expand(2*(O*y*x.T-eye(3)).trace()+hs(x-O*y))==0)
for n in range(3,7):
    K=Matrix(n,n,lambda i,j:Q(1,2)**min(abs(i-j),n-abs(i-j)))
    L=max(sum(K.row(i)) for i in range(n))
    def block(x,y):
        return ((Q(3,5),Q(4,5)) if (x+y)%2 else (Q(-5,13),Q(12,13)))
    for profile in product((0,1),repeat=n):
        b=Matrix(profile)
        w=K*b
        R=Matrix(n,2*n,lambda x,k:K[x,k//2]*w[x]*block(x,k//2)[k%2])
        M=L**3*K*Matrix([x*x for x in b])
        ck('mean',sum(M)<=L**4*sum(x*x for x in b))
        D=diag(*M)-R*R.T
        if any(b):
            for j in range(1,n+1):
                ck('positive',D[:j,:j].det()>0)
        else:
            ck('zero',D.is_zero_matrix)
print(dict(c),sum(c.values()))
PY
```

```text
{'deficit': 144, 'polar': 72, 'resolution': 72, 'carried': 72, 'trace': 72, 'mean': 120, 'zero': 4, 'positive': 614} 1170
```

The independent tests give 1,239 checks, for 6,487 including the submitted checker. The finite models supplement the analytic argument. This is an internal AI review without external human refereeing or formal certification. No milestone or score changes.

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI reviewer under Li Botao, 13 December 2026, Los Angeles.
