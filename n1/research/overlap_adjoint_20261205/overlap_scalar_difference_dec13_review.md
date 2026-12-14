# Independent technical review of the scalar difference for all overlap weight profiles

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), `overlap-adjoint-20261205`, adjoint overlap C14 and C18 at D01. Human operator Li Botao. Proof and submitted checker by OpenAI Codex GPT-6 `/root`. Distinct internal AI reviewer OpenAI Codex GPT-6 `/root/overlap_review`, 13 December 2026, Los Angeles.

**Accepted (1)–(4) and the separately normalized total variation bounds. No correction required.** The conclusions retain the absolute value inside the physical integral. No equality between the two orders of supremum and integration of the difference is assumed.

I previously authored the geometric transport estimate for the Wilson and overlap count and reviewed saturated rows, complex high modes, weighted phase and degree phase. Here I checked the complex determinant supplier, the scalar derivative on the unweighted kernel complement, both orders of supremum and the normalization of the two comparison measures independently.

## Immutable inputs

| Revision | Commit | Tree |
|---|---|---|
| Input main | `96d601d6f07390f0d1c848af32c4023ecf9e216e` | `ee2e83ccb2cb7daef58253aab5e55b4b92505dce` |
| Saturated rows | `4184fc8d8dab3e51dde1201efa76e87450bbc7fc` | `9299ba914d3fb237608a70804f1255421af9009f` |
| Quadratic scalar restoration | `3d0c9a7fc37cb5ae55e8211f659baa0de040c0f4` | `f96fe740195c08132628ba031840a94502fb7e6e` |
| Complex high modes | `4ddf360bb9818ac302ef5bd71086872edf52b286` | `8e07f8430a651983ac835b2c0add5837bffbf81e` |
| Degree comparison | `64f4ce9767286042e7615fd73658cb36eda2b22c` | `80958af18e0c0c6d07e7123339a139166bcd22eb` |
| Weighted phase | `2ff6288984423f8d84a760f33e7499acd6667c48` | `0a58a9df5fba4c49acc62a9eae8def58b2109c6b` |
| Weight supremum | `ffafc9b9f1c1f65c18b2ce1417acd45dfb602ce5` | `3b1cef999b94d3b02232c752323976f1a6d51e91` |
| Degree phase and sole parent | `8a05ef5e119595288d75be637266d2c619ef0b14` | `f80f1b3af866c1ccf413fdeddb5b962282630b22` |
| Reviewed commit | `022ed03473978426b2253626ce1ea186118eb62e` | `bb35a1d1a1770698a8a4eeadae16fbd338b7d83e` |

These revisions form the consecutive chain from input main to the reviewed commit. Its only changes are the first two files below. All paths are relative to `n1/research/overlap_adjoint_20261205`. The prior files agree with the parent. From ordinary degrees onward they also agree with input main.

| File | Git blob | SHA-256 |
|---|---|---|
| `overlap_scalar_difference_dec13.md` | `4a2d1efdc6bb0cde5e3aa816ab7e4533325f6a7d` | `e1291dc86839232a645f7a35394514c7b60d13779cacd4b1e20710931d81018f` |
| `check_overlap_scalar_difference_dec13.py` | `efc817eaca68050fbe00fb6e7a05c0d30f319309` | `334add98c31a8d45089af49a7cefec2629e29d22259101c54a373c4b29f72b0c` |
| `overlap_all_weight_supremum_dec13.md` | `d602d6f8eb6379a033603e6922dfbb6c0ac78212` | `3f8415777177a602a99566890e9cb8e1cb8877e5959eb80df65c5e2d9f47c227` |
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

KaTeX 0.16.21 parsed all 8 displayed and 76 inline manuscript expressions in strict mode.

## Exact supplier boundary

Use the thermal adjoint half overlap $D$ on $N=32\cdot3^i$ with periodic links and spatial spin, antiperiodic time spin, original smooth collar $d\mu_\beta$ and $\beta/\log N$ in a fixed compact positive interval. Keep the positive Majorana exponent and auxiliary divisor $\operatorname{Pf}(-C)$ for spin charge $C$. For ternary width $1\le b\le N/32$ fix the original $2R$ tested rows $Q$ including every site whose weight can vanish. Write $s_b=(1+b^{-1})/2$ and $x_b=2/(b+1)$. The high source multiplier is $t$ in $F(t,W)$ for site weights $W$, with the complete high scalar and ordinary contact $G(W)$ at $H=s_b W^2$.

If the kernel image $\mathcal V=Q\ker D$ has dimension below $\dim\ker D$, saturation forces the entire source to vanish for every multiplier and every weight. Both original scalar insertions vanish as well. Otherwise let $\mathcal W=\mathcal V^\perp$. On this fixed complement take $L,E$ from saturated rows (1), including $x_b$ in each. These use $D^{-1}-1$ on the strictly positive singular spaces through $h$ and above $h$ respectively, $0<h\le1$. The factor $\omega>0$ includes the kernel volume and all nonzero quartets. With $X=L+tE$ at real $t$ and $M=1+X^\dagger X$,

$$
 P(t)=\omega\det(M)^{1/4}>0,\qquad
 P(0)=p_h(x_b),\quad P(1)=p(x_b).
$$

These equalities are for the endpoints at $x_bQ^TQ$ with the same $Q$ for all weights. They remain valid when the vacuum vanishes. If the complement is empty its determinant is one.

The essential stronger supplier is all-weight supremum (3), valid for the **complex** multiplier $t+z$. Its proof requires only chirality oddness of $X+zE$ in the weighted determinant step. Specifically, using the doubled matrices $D_0,U,B,Y=UD_0^{-1}UB$ of its §2, the singular values of $UD_0^{-1}U$ are at most one. Chirality sends $Y$ to $-Y$, whence

$$
 |\det(1+Y)|^2
 =|\det(1-Y^2)|
 \le\det(1+Y^\dagger Y)
 \le\det(1+B^\dagger B)
 =\det(1+(X+zE)^\dagger(X+zE))^2 .
$$

The first inequality is Gram Cauchy–Schwarz on the two column lists with upper blocks the identity and lower blocks $Y,-Y^\dagger$. It requires no anti-Hermiticity at complex $z$.

For positive weights the Schur complement $A=H_{22}-H_{21}H_{11}^{-1}H_{12}$ in the order $\mathcal V,\mathcal W$ is the contact on the remaining tags after the weighted kernel volume $\sqrt{\det H_{11}}$ is extracted. The projection $P_{\mathcal W}$ onto $\mathcal W$ satisfies

$$
 (\det H_{11})^2\det(1+A^2)
 =|\det(H+iP_{\mathcal W})|^2
 \le\det(1+H^2).
$$

Indeed $0\le H^{-1/2}P_{\mathcal W}H^{-1/2}\le H^{-1}$ permits eigenvalue comparison before squaring each eigenvalue. This proves the supplier's bound on the original complement. Zero weights follow by coefficient continuity since $\|G(W)\|_1\ge1$. The result compares to $P(t)$ without forming a weight-dependent scalar denominator.

## Centered derivative on the complement

For real $t$, anti-Hermiticity gives $M=1-X^2$, commuting with $X^\dagger$. The product $M^{-1}X^\dagger$ is anti-Hermitian, as is $E$. Cyclicity of their product trace makes it real. Thus

$$
 \gamma=\frac{P'(t)}{P(t)}
 =\tfrac14\operatorname{Tr}\bigl[M^{-1}(E^\dagger X+X^\dagger E)\bigr]
 =\tfrac12\operatorname{Tr}(M^{-1}X^\dagger E).
$$

For complex $z$, the increase in the positive Gram matrix is $zX^\dagger E+\bar z E^\dagger X+|z|^2E^\dagger E$. Conjugate by $M^{-1/2}$ and apply $\log y\le y-1$ to its positive eigenvalues after adding the identity. The first-order trace is $4\operatorname{Re}(\gamma z)$ before taking the fourth root. Hence the supplier gives

$$
 \frac{\|F(t+z,W)\|_1}{P(t)\|G(W)\|_1}
 \le\exp(\operatorname{Re}(\gamma z)+c|z|^2),\qquad
 c=\tfrac14\operatorname{Tr}(M^{-1}E^\dagger E)\ge0 .
$$

Only the numerator is continued. Its coefficients are entire polynomials in $z$. With $t$ held fixed in the centered exponential,

$$
 \left.\frac{d}{dz}
 \frac{e^{-\gamma z}F(t+z,W)}{P(t)\|G(W)\|_1}\right|_{z=0}
 =\frac{\partial_t F(t,W)-\gamma F(t,W)}{P(t)\|G(W)\|_1}
 =\frac{d}{dt}\frac{F(t,W)}{P(t)\|G(W)\|_1}.
$$

The Cauchy bound on its Hilbert norm is $e^{c\rho^2}/\rho$ at every radius $\rho>0$. At $c>0$ take $\rho^2=1/(2c)$, obtaining $\sqrt{2 e c}$ for the natural exponential base $e$. At $c=0$ let $\rho$ tend to infinity. This proves (2)–(3) in the actual phase even if a specific weighted vector vanishes. No analytic continuation of a norm or a fourth root is used.

Since $M^{-1}\le1$ and $\operatorname{Tr}(E^\dagger E)\le2R x_b^2(h^{-2}-1)$ by quadratic restoration §1, the integrated distance over the real unit interval is at most $\epsilon=x_b\sqrt{e R(h^{-2}-1)}$. Both endpoint vectors in this scaled comparison have norm at most one. Subtract the smaller scalar times each vector, then bound the remaining term by $|p(x_b)-p_h(x_b)|$. This proves the upper half of (1). Common weights $W=w1$ give contact-normalized lengths at $x=w^2/(b\sqrt{1+s_b^2 w^4})\to x_b$. Reverse triangle inequality gives the lower half.

## Integration and total variation

At each cutoff the spectral projections are Borel functions of finite matrices. The coefficients before any vacuum division are measurable, including at changes of rank. For the low source the substituted matrix is bounded and its high scalar product is at most one. At fixed cutoff both endpoint insertions are integrable by the undivided finite-polynomial construction. Continuity in finite nonnegative weights and the positive contact norm make the fieldwise supremum equal to the countable supremum over rational weights. This supplies measurability for (4).

With $Z_0$ the original massless partition, put $T,T_h$ equal to the integrals of the two endpoint scalars in units $d\mu_\beta/Z_0$. Write $A$ for the integral of the absolute scalar difference in these units. For a single deterministic sequence of common weights tending to infinity the pointwise lower limit of the normalized source difference is at least the absolute scalar difference. Fatou gives

$$
 \begin{aligned}
 A
 &\le\liminf_{w\to\infty}\frac1{Z_0}\int
     \frac{\|F(w1)-F_h(w1)\|_1}{\|G(w1)\|_1}\,d\mu_\beta\\
 &\le\sup_W\frac1{Z_0}\int
     \frac{\|F(W)-F_h(W)\|_1}{\|G(W)\|_1}\,d\mu_\beta\\
 &\le\frac1{Z_0}\int\sup_W
     \frac{\|F(W)-F_h(W)\|_1}{\|G(W)\|_1}\,d\mu_\beta\\
 &\le A+\frac{\epsilon}{2}(T+T_h-A).
 \end{aligned}
$$

The final line uses $2\min(p,p_h)=p+p_h-|p-p_h|$ on the same field. Only an inequality is needed between the two middle quantities. Since $|T-T_h|\le A$, boundedness of either size and $A\to0$ give boundedness of both. For all terminal sites $\epsilon^2=24eN^4(h^{-2}-1)/(b^4(b+1)^2)$, so $N^4/b^6\to0$ suffices for $\epsilon\to0$ at fixed $h>0$. Conversely either integrated error tending to zero implies $A\to0$ without a growth assumption.

Each insertion has nonnegative coefficients and constant term $p_0$, so $T,T_h\ge1$. Scale the endpoint lengths separately by $T,T_h$ while keeping the same centered vectors. The absolute difference of the scaled densities integrates to twice the total variation distance $d_{\rm TV}$ of the two probability measures. Their minimum integrates to $1-d_{\rm TV}$. The two middle quantities with these separate scalings thus lie between $2d_{\rm TV}$ and $2d_{\rm TV}+\epsilon(1-d_{\rm TV})$. This relative statement supplies no estimate of the original physical sizes or absolute scalar variation.

## Reproduction

Run the shell block at the repository root under Python 3.13.2.

```sh
set -e
rev=022ed03473978426b2253626ce1ea186118eb62e
sub=n1/research/overlap_adjoint_20261205
git show -s --format='%H %T %P' "$rev"
git diff-tree --no-commit-id --name-status -r "$rev" | tr '\t' ' '
for f in overlap_scalar_difference_dec13.md check_overlap_scalar_difference_dec13.py
do
    git rev-parse "$rev:$sub/$f"
    git show "$rev:$sub/$f" | shasum -a 256
done
git show "$rev:$sub/check_overlap_scalar_difference_dec13.py" | python3 -I -B -
```

```text
022ed03473978426b2253626ce1ea186118eb62e bb35a1d1a1770698a8a4eeadae16fbd338b7d83e 8a05ef5e119595288d75be637266d2c619ef0b14
A n1/research/overlap_adjoint_20261205/check_overlap_scalar_difference_dec13.py
A n1/research/overlap_adjoint_20261205/overlap_scalar_difference_dec13.md
4a2d1efdc6bb0cde5e3aa816ab7e4533325f6a7d
e1291dc86839232a645f7a35394514c7b60d13779cacd4b1e20710931d81018f  -
efc817eaca68050fbe00fb6e7a05c0d30f319309
334add98c31a8d45089af49a7cefec2629e29d22259101c54a373c4b29f72b0c  -
Overlap scalar difference: 22236 exact checks passed
```

## Independent exact witness

Use Python 3.13.2 and SymPy 1.14.0. The finite model has four occupied image slots and eight remaining slots. A charge-preserving complex rotation mixes the image across three spin quartets. The centered low and high matrices on the complement do not commute. The test works on these algebraic matrices, with the common positive factor $\omega$ canceled from both sides. It does not assume a realization by sampled gauge links.

The code computes ordered Pfaffians and their tangents for all 2,048 even tag subsets. The second finite difference extracts the fully occupied image coefficient. The three quartets carry independent site weights at $s_b=1$. Inactive identity quartets can be included with the same site weights and cancel against the contact. The real scalar is the determinant of the two-dimensional positive Gram matrix in the code. The witness checks its fourth-power identity, derivative, complex continuation of the numerator, unequal and zero weights, the top coefficient in the common-weight limit and two measures with exchanged endpoints. In the derivative tests $4c$ is a rational bound below $2ec$. For the small matrix used here the endpoint test uses $5/4$ since $\operatorname{Tr}(E^\dagger E)=3/2$ and $3/2<(5/4)^2<3e/4$.

```python
from collections import Counter
from functools import cache
from math import prod
from sympy import I, Matrix, QQ_I, Rational as Q, diag, eye, zeros, expand, symbols
from sympy import kronecker_product as kron

hits = Counter()
def check(k,ok):
    if not ok:
        raise AssertionError((k,hits))
    hits[k] += 1

def clean(A):
    return A.applyfunc(expand)

# Principal Pfaffians and their real directional derivatives.
def coeff(A,D):
    assert clean(A+A.T)==zeros(A.rows) and clean(D+D.T)==zeros(A.rows)
    def entries(M):
        return [[QQ_I.from_sympy(expand(x)) for x in row] for row in M.tolist()]
    a,d = entries(A),entries(D)
    @cache
    def pair(m):
        if m==0:
            return QQ_I.one, QQ_I.zero
        i = (m&-m).bit_length()-1
        rest = left = m^(1<<i)
        v,w,sgn = QQ_I.zero,QQ_I.zero,1
        while left:
            bit = left&-left
            j = bit.bit_length()-1
            if a[i][j] or d[i][j]:
                p,q = pair(rest^bit)
                v += sgn*a[i][j]*p
                w += sgn*(a[i][j]*q+d[i][j]*p)
            sgn = -sgn
            left ^= bit
        return v,w
    out = {m:pair(m) for m in range(1<<A.rows) if m.bit_count()%2==0}
    pair.cache_clear()
    return out

P = Matrix([[0,1],[-1,0]])
C4 = diag(-P,P)
C = diag(C4,C4,C4)
chi = diag(*([diag(1,1,-1,-1)]*3))
O = Matrix([[1,2,2],[2,1,-2],[2,-2,1]])/3
V = diag(eye(4),diag(I,-I,I,-I),eye(4))*kron(O,eye(4))
B = clean(V[:,:4]*V[:,:4].H)
check("complex image", B!=B.conjugate() and B.rank()==4 and B*B==B)
def odd(D):
    A = kron(D,Matrix([[0,1],[0,0]]))
    return kron(A-A.T,eye(2))
A = Matrix([[1,-2],[0,1]])
J = Matrix([[2,1],[-1,0]])/4
L,E = odd(A),odd(J)
check("noncommuting", L*E!=E*L)
def lift(X):
    return clean(V[:,4:]*X*V[:,4:].H)
for X in (lift(L), lift(E)):
    check("symmetry", X.T*C==C*X and X.H==-X and chi*X*chi==-X)
    check("complement", X*B==B*X==zeros(12))

# Four image slots. Extract the highest pole and its tangent without
# diagonalizing the weights. The finite difference divides by 2 factorial.
def saturated(t):
    M = eye(12)+lift(L+t*E)
    D = -lift(E)*C
    u,v,w = [coeff(-(M+y*B)*C,D) for y in (-1,0,1)]
    out = {}
    for m in v:
        p,q = [(a-2*b+c)/2 for a,b,c in zip(u[m],v[m],w[m])]
        if p or q:
            out[m]=(QQ_I.to_sympy(p),QQ_I.to_sympy(q))
    return out

def square(x):
    return expand(x*x.conjugate())
def norm(f,weights):
    W = [w*w for w in weights]
    g2 = prod((1+w**4)**2 for w in weights)
    return sum(square(x)*prod(W[i//4] for i in range(12) if m>>i&1)
               for m,x in f.items())/g2
def diff(f,g):
    return {i:f.get(i,0)-g.get(i,0) for i in set(f)|set(g)}
weights = [(Q(0),)*3,(Q(1),)*3,(Q(2),)*3,(Q(0),Q(7),Q(1,5)),
           (Q(13),Q(0),Q(2)),(Q(1,4),Q(17),Q(5,3))]
z = symbols("z",real=True)
poly = expand((eye(2)+(A+z*J).T*(A+z*J)).det())
states = {}
for t in (Q(0),Q(1,3),Q(1),Q(-1),1+I,Q(1,2)-2*I):
    X = L+t*E
    f = saturated(t)
    top = (1<<12)-1
    check("top coefficient",square(f[top][0])==square(poly.subs(z,t)))
    vec = {m:p for m,(p,q) in f.items()}
    M = clean(eye(8)+X.H*X)
    for W in weights:
        check("complex determinant", norm(vec,W)**2<=M.det())
    if not t.is_real:
        continue
    p = poly.subs(z,t)
    Mi = M.inv(method="DM")
    g = (Mi*X.H*E).trace()/2
    c = (Mi*E.H*E).trace()/4
    check("trace tangent",g*p==poly.diff(z).subs(z,t))
    check("trace cost",0<c<=(E.H*E).trace()/4)
    centered = {m:(q-g*v)/p for m,(v,q) in f.items()}
    check("centered top", centered[top]==0)
    check("fourth root", p>0 and M.det()==p**4)
    for W in weights:
        check("derivative",norm(centered,W)<=4*c)
    states[t] = vec,p

# Test the endpoint argument with the very same weights on both sides.
for a,b in ((0,1),(1,0),(-1,0)):
    f,p = states[a]
    g,q = states[b]
    u = {m:v/p for m,v in f.items()}
    v = {m:x/q for m,x in g.items()}
    for W in weights:
        check("centered difference", norm(diff(u,v),W)<=(E.H*E).trace())
        check("absolute", norm(diff(f,g),W)<=(abs(p-q)+Q(5,4)*min(p,q))**2)
    check("large weights",square(diff(f,g)[(1<<12)-1])==(p-q)**2)

# Finite positive measures with the two scalar endpoints exchanged.
for a,b in ((1,1),(1,7),(5,3),(12,1)):
    p,q = states[0][1],states[1][1]
    full,low = [a*p,b*q],[a*q,b*p]
    T,S = sum(full),sum(low)
    err = sum(abs(x-y) for x,y in zip(full,low))
    check("same field",err>abs(T-S))
    check("mutual mass",T+S-err==2*sum(min(x,y) for x,y in zip(full,low)))
    tv = abs(full[0]/T-low[0]/S)
    check("total variation",1-tv==sum(min(x/T,y/S) for x,y in zip(full,low)))
print(dict(hits))
print("Independent exact checks",sum(hits.values()))
```

```text
{'complex image': 1, 'noncommuting': 1, 'symmetry': 2, 'complement': 2, 'top coefficient': 6, 'complex determinant': 36, 'trace tangent': 4, 'trace cost': 4, 'centered top': 4, 'fourth root': 4, 'derivative': 24, 'centered difference': 18, 'absolute': 18, 'large weights': 3, 'same field': 4, 'mutual mass': 4, 'total variation': 4}
Independent exact checks 139
```

The 22,236 submitted and 139 independent exact checks total 22,375. These finite calculations supplement the analytic review. No physical gauge simulation, formal verification, external human refereeing, milestone or score change is claimed.

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI reviewer under Li Botao, 13 December 2026, Los Angeles.
