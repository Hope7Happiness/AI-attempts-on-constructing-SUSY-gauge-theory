# Independent technical review of phase stability in each overlap degree

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), `overlap-adjoint-20261205`, adjoint overlap C14 and C18 at D01. Human operator Li Botao. Proof and submitted checker by OpenAI Codex GPT-6 `/root`. Distinct internal AI reviewer OpenAI Codex GPT-6 `/root/overlap_review`, 13 December 2026, Los Angeles.

**Accepted (1)–(4), including the endpoint phases and conditional integrated equivalence. No correction required.** The arbitrary complex skew tangent in the submitted checker tests the component orthogonal to the vector. Its equality to the actual unit-vector speed on the physical path uses the reality argument checked below.

I previously authored the geometric transport estimate for the Wilson and overlap count and reviewed the saturated rows, complex high modes and weighted phase. I checked the actual degreewise phase, the two kinds of exterior derivative coefficients, the real-root calculation and the conversion to an integrated absolute difference independently.

## Immutable inputs

| Revision | Commit | Tree |
|---|---|---|
| Input main | `96d601d6f07390f0d1c848af32c4023ecf9e216e` | `ee2e83ccb2cb7daef58253aab5e55b4b92505dce` |
| Saturated rows | `4184fc8d8dab3e51dde1201efa76e87450bbc7fc` | `9299ba914d3fb237608a70804f1255421af9009f` |
| Quadratic scalar restoration | `3d0c9a7fc37cb5ae55e8211f659baa0de040c0f4` | `f96fe740195c08132628ba031840a94502fb7e6e` |
| Complex high modes | `4ddf360bb9818ac302ef5bd71086872edf52b286` | `8e07f8430a651983ac835b2c0add5837bffbf81e` |
| Degree comparison | `64f4ce9767286042e7615fd73658cb36eda2b22c` | `80958af18e0c0c6d07e7123339a139166bcd22eb` |
| Weighted phase | `2ff6288984423f8d84a760f33e7499acd6667c48` | `0a58a9df5fba4c49acc62a9eae8def58b2109c6b` |
| Weight supremum and sole parent | `ffafc9b9f1c1f65c18b2ce1417acd45dfb602ce5` | `3b1cef999b94d3b02232c752323976f1a6d51e91` |
| Reviewed commit | `8a05ef5e119595288d75be637266d2c619ef0b14` | `f80f1b3af866c1ccf413fdeddb5b962282630b22` |

These revisions form the consecutive chain from input main to the reviewed commit. Only the first two files below were added at that commit. All paths are relative to `n1/research/overlap_adjoint_20261205`. All prior files agree with the parent. From ordinary degrees onward they also agree with input main.

| File | Git blob | SHA-256 |
|---|---|---|
| `overlap_degree_phase_dec13.md` | `e3cac9f9a499c07975781883066a28904b7003ec` | `33401fbbd71aca48712792f983d2709308da5ffa93e703bc4d2f64ee2c68d77e` |
| `check_overlap_degree_phase_dec13.py` | `8987b585ae3b76e18850ff8cad04746dd4dfd5a2` | `4b0cb6c6ebc9e12e300209d89984eb6edc447d571af922d96ee34438210beb96` |
| `overlap_weighted_phase_dec13.md` | `ffd95467b92ed25d5cc8d2b91951e63679ef0f14` | `23bc576fa68d26fda611a4cf3daeab89c1b61306dab2ca52423d89fdd3494879` |
| `overlap_quadratic_restoration_dec13.md` | `3884d7539f9c773d7aea2d245f5d59cf9ec483e9` | `db842f617acf45ebdd14caae1dae06a16936fc2df565aa040c54e5b68f69a5e7` |
| `overlap_saturated_rows_dec13.md` | `f3908e5c8912b28f3e2cba70c52d6b438a9e5ba1` | `47ab87e25fd7575d4f94d284ae2b358f1684fe6999b81c78bd138d8152d4dc77` |
| `overlap_ordinary_degrees_dec13.md` | `267cf8fcbc8ae51faf3076381eb5244caede2cf7` | `ebf2abec58f9151efb7584d449a74868c64a95126dccdd3ee06908295ec7a80a` |
| `overlap_massless_visibility_dec13.md` | `ca086e01f04d37a84e73e96fae2f9d41ccf9fd98` | `cbb5fd532ff90b5ec58765401ef7ebce30ce7ae93243aa2a1dac6b3bcf47f3c1` |
| `measure_and_chiral.md` | `1fd51842e3580d4434ec28a75565c891257b1d13` | `9055d2f9277aab8a17c63934c7b89ebc5bead1fa73cfb06267add305f9326ca0` |
| `overlap_exterior_marks_dec13.md` | `224600591d631afdbf8ff4699f3f48db438a3905` | `51831c7bf1d332d2d7bf6aa1d23b6da4683b6de4b95d4b15ea981502c5653f5e` |
| `spectral_mass.md` | `a810a09999f758d7e4cd4db668409fff03e6bf27` | `5e675e5ff11d177a23dff6f4f418949cb137157bdc3899e77d9729dd9e6da2b7` |
| `overlap_contact_norm_dec13.md` | `f9921d0b30d1b33cee589d0f434ef490b15dbc20` | `15cfee43075e4593a2019fbee6c0302743883b664587e9de33eb84ccf7482231` |
| `local_mass_spurion_full_sources.md` | `f147a4b3a61fe622be2d04e432dcf75577bb3149` | `37afa5c959a3bfae9bd86406d6304887afddd9a0db3510e57c269229e95f7425` |
| `onsite_axial_sources.md` | `39d638ac8608e7137b3beb9999f097246f63d3ce` | `1651163646a9004c0aa3f19a8eb456526a2d076461f925b6b65f055aa04bd6b5` |
| `uv20_exact_blocking.md` | `f1c9be16f985bef85869c7c86f04981537aa3ca4` | `8556e72c4134d4cf227b5d9821d42398a1a32224ad6fe4cccfac3b8e47028d3f` |
| `overlap_complex_profiles_dec13.md` | `b8801bf3fe7797648958d08e70afbd4595ad6c47` | `125c48fe83cfedad2d110238bca79b05640f5cefe9603638c78164afd9429e47` |
| `nonabelian_center_index.md` | `2d17682fdcb527df320e3797973cdd1b4a13802c` | `f9006f4364c8042322b34c7e2c1625b6094b1d622faf66d7c3068d61c013cdde` |
| `gauge_weight.md` | `b48862a87ad76d1e70707bb647f582671a73238f` | `a9a6ae89ee618ed675866a1e5916a867cd9c7c1aa22da1280ae411bb007a191b` |
| `../joint65_20261211/overlap_current_hierarchy_dec12_second.md` | `8cc959ebc71872fcc55fdd74da7bb434ae5a2b4a` | `735d09fa3caedfb9e79a33a42dcd8404c384b78c31d09933f346b359e91646a0` |
| `../november_majorana_transfer_20261201/adjoint_full_operator_audit.md` | `e0df2c4aea51bad1a8258f4d1d01f2cfa63d50e8` | `f3f3083e3c1dae7fdd2c97caa3fbded1a2df86d9d7e702b6ff6883f947bafa03` |

KaTeX 0.16.21 parsed all 8 displayed and 85 inline manuscript expressions in strict mode.

## Nonvanishing and physical phase

Keep the thermal adjoint half overlap $D$ at $N=32\cdot3^i$, periodic gauge links and spatial spin, antiperiodic time spin, smooth collar $d\mu_\beta$ with $\beta/\log N$ in a fixed compact positive interval, positive Majorana exponent and auxiliary division by $\operatorname{Pf}(-C)$ for charge $C$. At ternary width $1\le b\le N/32$ use the $2R$ prescribed rows $Q$, unit weights, contact $s_b=(1+b^{-1})/2$ and $x_b=2/(b+1)$. In $F(t)$ the high quadratic above cutoff $0<h\le1$ has a real multiplier $0\le t\le1$. Both endpoints retain every high vacuum factor.

Write $2r=\dim\ker D$. Deficient image in the tested slots annihilates the entire source by saturated rows (1). Otherwise the kernel occupies a fixed $2r$-tag factor. The degree $2a$ vector vanishes for $a<r$. For $a\ge r$ write $n=R-r$ and $m=a-r$. On the complement of $Q\ker D$, the low and high compressions $L,E$ include $x_b$. Since $L+tE$ is anti-Hermitian,

$$
 (1+L+tE)^\dagger(1+L+tE)
 =1+(L+tE)^\dagger(L+tE)\ge1 .
$$

The residual skew matrix $(1+L+tE)C^{-1}$ has $n$ positive paired singular values, each at least one. Every admissible degree is therefore nonzero. Its positive contact factor $s_b^m$ and fixed occupied-kernel factor cancel in the speed of the unit vector $u_a(t)$.

For the unnormalized coefficient vector $f$ in this degree, differentiation of its unit normalization gives

$$
 \|u_a'(t)\|_1^2
 =\frac{\|f'\|_1^2}{\|f\|_1^2}
  -\frac{(\operatorname{Re}\langle f,f'\rangle)^2}{\|f\|_1^4}.
$$

The inner product is conjugate linear on the left. In weighted phase §§2–4 the product of chirality and the antiunitary charge operation fixes $1+L+tE$, $E$ and their adjoints. The trace computing the Gaussian parallel component is real at every common real rescaling of the quadratic and its tangent. Multiplication by the positive squared norm gives a real polynomial in that rescaling. Its separate coefficients are the inner products in each degree, with the occupied kernel only shifting the degrees. Hence the real-part square equals $|\langle f,f'\rangle|^2$ on this path. An arbitrary complex tangent would retain a possible imaginary parallel motion.

## Fixed-coordinate derivative in (2)

At the evaluation point use one fixed unitary congruence giving positive skew pairs of sizes $d_i\ge1$. No derivative of the basis is taken. Let $B$ be $EC^{-1}$ in that congruence, $b_i$ its upper entry on pair $i$ and $B_{ij}$ its block from pair $j$ to pair $i$. Set $w_i=d_i^2$. The degree $2m$ Gaussian coefficient supported on a set $S$ of $m$ complete pairs and its derivative are

$$
 \prod_{i\in S}d_i,\qquad
 \left(\prod_{i\in S}d_i\right)\sum_{i\in S\ {\rm pairs}}\frac{b_i}{d_i}.
$$

Let $e_m(w)$ be the elementary symmetric polynomial of degree $m$, zero for indices outside the available range. The squared norm before differentiation is $e_m(w)$. Under probabilities $\prod_{i\in S}w_i/e_m(w)$, the parallel term is the mean of the indicated sum. Subtracting its squared modulus leaves the variance, meaning the expected squared modulus after centering.

All other nonzero derivatives occupy two single slots in different pairs and $m-1$ further complete pairs. The derivative chooses the unique entry joining the singles. Any exterior reordering changes only its sign. Thus the other contribution to the squared speed is exactly

$$
 \sum_{i<j\ {\rm pairs}}\|B_{ij}\|_{\rm HS}^2
      \frac{e_{m-1}(w_{\widehat i,\widehat j})}{e_m(w)} ,
$$

where hats omit those two pairs. Each unordered pair is counted once. At $m=0$ or $m=n$ the subset is deterministic and the other term vanishes. For $n=0$ the surviving vector consists solely of the fixed occupied image. In each endpoint case the actual phase stays fixed.

## Real roots and the inclusion bound

Take a real list $y$ and strictly positive $w$. For $\operatorname{Im}z>0$ the roots in $u$ of $\prod_{i\ {\rm pairs}}(u+y_i+zw_i)$ are strictly below the real axis. Each summand of its logarithmic derivative has strictly negative imaginary part when $\operatorname{Im}u\ge0$. Thus the derivative has no root in that half plane. Iteration through order $n-m$ at $u=0$ gives $(n-m)!e_m(y+zw)\ne0$. Conjugation excludes the lower half plane as well. Reciprocation gives

$$
 e_m(w+t y)=t^m e_m(y+t^{-1}w).
$$

Zeros at the origin before reciprocation can lower the degree. The constant term after reciprocation is $e_m(w)>0$. All finite roots are real and nonzero. The second logarithmic derivative at zero is minus the sum of their inverse squares with multiplicities, including the empty sum for a constant.

For real $v_i$ put $y_i=w_i v_i$. Under the preceding subset law with inclusion probabilities $p_i$,

$$
 \begin{aligned}
 \frac{e_m(w+t y)}{e_m(w)}&=
 \mathbb E\prod_{i\in S}(1+t v_i),\\
 \left.\frac{d^2}{dt^2}\log e_m(w+t y)\right|_{t=0}
 &=\operatorname{Var}\left(\sum_{i\in S\ {\rm pairs}}v_i\right)
      -\sum_{i\ {\rm pairs}}p_i v_i^2\le0 .
 \end{aligned}
$$

Adding the two inequalities for real and imaginary parts proves (3) for complex coefficients. For $1\le m<n$ expand $m e_m(w_{\widehat i})$ by deleting one member of each size-$m$ subset. Each size-$(m-1)$ product then has $n-m$ possible extensions of weight at least one, giving

$$
 m e_m(w_{\widehat i})\ge(n-m)e_{m-1}(w_{\widehat i}),\qquad
 \frac{e_{m-1}(w_{\widehat i,\widehat j})}{e_m(w)}
 \le\frac{p_i}{w_i}\le\frac1{w_i+(n-m)/m}\le\frac mn .
$$

Apply this to the off-diagonal term and (3) with $v_i=b_i/d_i$. Skewness and unitarity give

$$
 \|u_a'(t)\|_1^2
 \le\frac mn\left(
    \sum_{i\ {\rm pairs}}|b_i|^2+
    \sum_{i<j\ {\rm pairs}}\|B_{ij}\|_{\rm HS}^2\right)
 =\frac{m}{2n}\|E\|_{\rm HS}^2 .
$$

Integrating over the unit interval proves (1) since $m/n\le a/R$ and $\|E\|_{\rm HS}^2\le2R x_b^2(h^{-2}-1)$ by quadratic restoration §1. Any common positive site weight multiplies a degree $2a$ vector by the same positive power and cancels in its unit normalization.

## Absolute differences in (4)

Use $F=F(1)$, $F_h=F(0)$ and $N_a$ with divisor $s_b^a\sqrt{\binom R a}$. The expansion of the squared difference in their actual phases gives (4), also on the common zero locus. Since $\sqrt{x^2+y^2}-|x|\le |y|$,

$$
 \begin{aligned}
 0&\le N_a(F-F_h)-|N_a(F)-N_a(F_h)|\\
 &\le \sqrt{N_a(F)N_a(F_h)}
           \,\|u_a(1)-u_a(0)\|_1 .
 \end{aligned}
$$

With $Z_0$ the physical massless partition, integrate in units $d\mu_\beta/Z_0$ and apply Cauchy–Schwarz to the product of square roots. Bounded integrated lengths and $a x_b^2(h^{-2}-1)\to0$ give the claimed equivalence. The absolute value on the size difference must remain inside the integral. At the top degree the angular term vanishes and the two lengths are the original scalar mass insertions by saturated rows (1). No bound on the unpaid low integral or on additional test rescalings is inferred.

## Reproduction

Run the shell block at the repository root under Python 3.13.2.

```sh
set -e
rev=8a05ef5e119595288d75be637266d2c619ef0b14
sub=n1/research/overlap_adjoint_20261205
git show -s --format='%H %T %P' "$rev"
git diff-tree --no-commit-id --name-status -r "$rev" | tr '\t' ' '
for f in overlap_degree_phase_dec13.md check_overlap_degree_phase_dec13.py
do
    git rev-parse "$rev:$sub/$f"
    git show "$rev:$sub/$f" | shasum -a 256
done
git show "$rev:$sub/check_overlap_degree_phase_dec13.py" | python3 -I -B -
```

```text
8a05ef5e119595288d75be637266d2c619ef0b14 f80f1b3af866c1ccf413fdeddb5b962282630b22 ffafc9b9f1c1f65c18b2ce1417acd45dfb602ce5
A n1/research/overlap_adjoint_20261205/check_overlap_degree_phase_dec13.py
A n1/research/overlap_adjoint_20261205/overlap_degree_phase_dec13.md
e3cac9f9a499c07975781883066a28904b7003ec
33401fbbd71aca48712792f983d2709308da5ffa93e703bc4d2f64ee2c68d77e  -
8987b585ae3b76e18850ff8cad04746dd4dfd5a2
4b0cb6c6ebc9e12e300209d89984eb6edc447d571af922d96ee34438210beb96  -
Overlap degree phase: 8058 exact checks passed
```

## Independent exact witness

Use Python 3.13.2 and SymPy 1.14.0. Exact real-root isolation counts multiplicities and includes polynomials with reduced degree. The charge-compatible path is tested by all principal Pfaffians of a noncommuting eight-slot model, with a fixed explicit congruence at the initial point. It checks the actual speed at four interpolation parameters and the endpoint chord in each degree. The final control inserts the nonphysical tangent $i m f$, whose orthogonal component is zero while its squared unit-vector speed is $m^2$. This distinguishes the physical phase statement from the projected calculation in the arbitrary-tangent checker.

```python
from collections import Counter
from functools import cache
from itertools import combinations
from math import prod
from sympy import I, Matrix, Poly, Rational as Q, diag, eye, zeros
from sympy import expand, re, simplify, sqrt, symbols
hits = Counter()
def check(k,ok):
    if not ok:
        raise AssertionError((k,hits))
    hits[k] += 1

def elementary(vec,m):
    c = [1]
    for v in vec:
        c = [x+v*y for x,y in zip(c+[0],[0]+c)]
    return c[m] if 0<=m<len(c) else 0

def sq(x):
    return expand(x*x.conjugate())

t = symbols("t",real=True)
for n in range(1,10):
    for m in range(1,n+1):
        for k in range(5):
            w = [1+(i*i+2*k*i)%7 for i in range(n)]
            v = [[0, 1, (i%2)*3-1, (i+1)*(i-2), (3*i+k)%7-3][k]
                 for i in range(n)]
            f = Poly(elementary([x*(1+t*y) for x,y in zip(w,v)],m),t)
            check("all roots real",sum(q for interval,q in f.intervals())==f.degree())
            check("constant positive",f.nth(0)>0)
            data = [(prod(w[i] for i in S),sum(v[i] for i in S),
                     sum(v[i]**2 for i in S)) for S in combinations(range(n),m)]
            Z = f.nth(0)
            mean = sum(q*x for q,x,y in data)/Z
            var = sum(q*(x-mean)**2 for q,x,y in data)/Z
            cost = sum(q*y for q,x,y in data)/Z
            check("log derivative",var-cost==2*f.nth(2)/Z-(f.nth(1)/Z)**2<=0)

P = Matrix([[0,1],[-1,0]])
C = diag(-P,-P,P,P)
chir = diag(eye(4),-eye(4))
def odd(B):
    return zeros(4).row_join(B).col_join((-B.H).row_join(zeros(4)))
def quat(a,b):
    return Matrix([[a,b],[-b.conjugate(),a.conjugate()]])
def clean(A):
    return A.applyfunc(expand)
def ip(f,g):
    return expand(sum(x.conjugate()*y for x,y in zip(f,g)))
def coeff(A):
    @cache
    def pf(idx):
        if not idx:
            return Q(1)
        return expand(sum((-1)**(j+1)*A[idx[0],idx[j]]*
                      pf(idx[1:j]+idx[j+1:]) for j in range(1,len(idx))))
    return [[pf(idx) for idx in combinations(range(8),2*m)] for m in range(5)]

L = odd(diag(Q(3,4)*eye(2),Q(4,3)*diag(I,-I)))
E = odd(quat(1+I,2).row_join(quat(1,I)).col_join(
        quat(-I,2-I).row_join(quat(1-2*I,-1))))/5
for A in (L,E):
    check("physical tangent",A.H==-A and A.T*C==C*A and chir*A*chir==-A)
check("noncommuting",L*E!=E*L)
A,D = -(eye(8)+L)*C,-E*C
d = [Q(5,4),Q(5,4),Q(5,3),Q(5,3)]
cols = []
for i,x in zip([0,4,2,6],d):
    u = eye(8)[:,i]
    cols.extend([u,-A*u/x])
U = Matrix.hstack(*cols)
check("unitary",U.H*U==eye(8))
check("paired",U.H*A*U.conjugate()==diag(*(x*P for x in d)))
B = clean(U.H*D*U.conjugate())
w = [x*x for x in d]
hs = expand((E.H*E).trace())
for m,polys in enumerate(coeff(A+t*D)):
    def value(z):
        return [p.subs(t,z) for p in polys]
    f0,f1 = value(0),value(1)
    q0,q1 = ip(f0,f0),ip(f1,f1)
    check("norm",q0==elementary(w,m) and q1>0)
    for z in [Q(0),Q(1,3),Q(1,2),Q(1)]:
        f,g = value(z),[p.diff(t).subs(t,z) for p in polys]
        h,p = ip(f,f),ip(f,g)
        check("phase",p.is_real)
        speed = ip(g,g)/h-(re(p)/h)**2
        check("speed",0<=speed<=Q(m,8)*hs)
        if m in (0,4):
            check("end speed",speed==0)
        if z==0:
            a = [B[2*i,2*i+1]/d[i] for i in range(4)]
            law = [(prod(w[i] for i in S)/q0,sum(a[i] for i in S))
                   for S in combinations(range(4),m)]
            mu = expand(sum(q*x for q,x in law))
            var = sum(q*sq(x-mu) for q,x in law)
            cross = 0
            for i,j in combinations(range(4),2):
                H = B[2*i:2*i+2,2*j:2*j+2]
                v = [x for k,x in enumerate(w) if k not in (i,j)]
                cross += expand((H.H*H).trace())*elementary(v,m-1)/q0
            check("tangent",mu==p/h and speed==var+cross)
    chord = 2-2*re(ip(f0,f1))/sqrt(q0*q1)
    check("chord",chord<=Q(m,8)*hs)
    check("absolute identity",simplify((sqrt(q0)-sqrt(q1))**2+sqrt(q0*q1)*chord
           -sum(sq(x-y) for x,y in zip(f0,f1)))==0)
    if m in (0,4):
        check("end phase",chord==0)
    # Nonphysical imaginary parallel motion. It cannot be dropped in general.
    g = [I*m*x for x in f0]
    par = ip(f0,g)/q0
    check("phase control",ip(g,g)/q0-re(par)**2==m*m and ip(g,g)/q0-sq(par)==0)
print(dict(hits))
print("Independent exact checks",sum(hits.values()))
```

```text
{'all roots real': 225, 'constant positive': 225, 'log derivative': 225, 'physical tangent': 2, 'noncommuting': 1, 'unitary': 1, 'paired': 1, 'norm': 5, 'phase': 20, 'speed': 20, 'end speed': 8, 'tangent': 5, 'chord': 5, 'absolute identity': 5, 'end phase': 2, 'phase control': 5}
Independent exact checks 755
```

The 8,058 submitted and 755 independent exact checks total 8,813. These finite calculations supplement the analytic review. No physical gauge simulation, formal verification, external human refereeing, milestone or score change is claimed.

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI reviewer under Li Botao, 13 December 2026, Los Angeles.
