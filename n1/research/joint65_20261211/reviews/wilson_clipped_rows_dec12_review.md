# Independent AI technical review of Wilson clipped source minors

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270) · Wilson–Majorana · C14 and C18.

Human operator Li Botao. Derivation by OpenAI Codex GPT-6 `/root`. Distinct internal AI technical reviewer OpenAI Codex GPT-6 `/root/overlap_review`. 12 December 2026. No external human refereeing, formal verification or grade change.

**Verdict.** I accept (1)–(3) for the stated Wilson family on every configuration, including kernels. In (3) the rows are fixed during link differentiation. The fieldwise estimates leave the integrated clipped price in units of the original signed partition open. They impose no vacuum sign.

## Immutable inputs

[Submission](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/a3692eb1715cd1563bf41fe4c18118a5ec70b7e3) `a3692eb1715cd1563bf41fe4c18118a5ec70b7e3` adds only the first two files to its sole [parent and input main](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/9cc248044e78044d4f25d7c2b365d0b67b80a875) `9cc248044e78044d4f25d7c2b365d0b67b80a875`. The other files agree with that parent. I compared `git ls-tree`, the specified revisions and `git hash-object` on the full bytes relative to `n1/research/joint65_20261211/`.

| File | Git blob |
|---|---|
| `wilson_clipped_rows_dec12.md` | `f734425ee6883558e5ac8af931435d0f700ccf2d` |
| `check_wilson_clipped_rows_dec12.py` | `a6b21b74a7db3eed872fd097f47e1cad4f91a786` |
| `../november_majorana_transfer_20261201/wilson_signed_source_moments_dec12.md` | `8d9548fa23f6de8ca8d357df3369b245bf0e764b` |
| `physical_1212/signed_radius.md` | `71057f789a1d39d6ef309601a30507b078cd8157` |
| `seventy_1212/wilson/README.md` | `5543ea40d2d18b003196af2e14a6cbd082c1d408` |
| `../joint60_followup_20261209/wilson/full_source_negative_mass_bound.md` | `ae870a3329a7fc269c5150e58ca64b5317d3faac` |
| `../stage30_20261124/wilson/ward/current_and_ward.md` | `05529a8a27a14f7d99d927dc5f1daac5a51e85f5` |

## Skew-pair filling and saturation

The negative exponent and division by $\operatorname{Pf}(C)$ are the canonical ordered Wilson convention. The vacuum is $\operatorname{Pf}(-CD)/\operatorname{Pf}(C)=\operatorname{Pf}(CD)/\operatorname{Pf}(C)$ because there are $6V$ skew pairs. Its orientation factor has modulus one. Each row norm in (1) uses the Euclidean spin-color norm at a site, with counting over sites.

For a positive singular value, the stated $v,w$ obey $v^*w=\overline{v^T CDv}/\sigma=0$ and $CDw=-\sigma\bar v$ by $(CD)^*=-\overline{CD}$. Thus the columns in the given order give $+\sigma J$ in the unitary congruence. The orthogonal complement decouples by skewness. The remaining kernel has even dimension. In variables $\lambda=\bar U\eta$, each exponential factor is $1-\sigma_i\eta_{2i-1}\eta_{2i}$. The Berezin Jacobian $\det U$ and the ordered rows $H\bar U$ are independent of those amplitudes.

A zero or $u$ replacement with probabilities $1-\sigma_i/u$ and $\sigma_i/u$ has mean $\sigma_i$. Multilinearity across distinct blocks preserves the whole coefficient, including signs. With $M$ zero blocks the source must supply all $2M$ positions. If $M>k$ it cannot do so. On the remaining outcomes averaging independent $\pm u$ replacements of precisely the zero blocks preserves that coefficient again. Invertible Wick evaluation is therefore used only after saturation has removed the other outcomes. The cost is exactly the probability of $M\le k$ times the uniform absolute bound for filled blocks.

For $k=0$ the surviving probability is the product of $\sigma_i/u$ over the small pairs, giving $C(u)\Pr(M=0)=|P_m|$. For each pair with $\sigma_i\le u/2$, the factor in $\mathbb E 2^{-M}$ is $(1+\sigma_i/u)/2\le3/4$. Every other factor is at most one. Markov yields the stated suppression even for exact zero pairs.

## Weighted inverse and row estimate

The signed fills change each small block by at most $2u$ and leave every singular value at least $u$. Unitary congruence and the unitary charge give $\|D_*-D\|\le2u$ and $\|D_*^{-1}\|\le1/u$. As $\operatorname{Re}D=W+m$, the Hermitian part of each fill is at least $W-b-2u=B_1-(3+b/u)u$. This comparison requires no commutation of the fill with the Wilson form.

With $a=3+b/u$ and $v=D_*^{-1}f$ the energy estimate gives $\|B_1^{1/2}v\|^2\le(1+a)\|f\|^2/u$. Applying it to the adjoint and then taking operator adjoints gives $\|D_*^{-1} B_1^{1/2}\|^2\le(1+a)/u$. Taking $f=B_1^{1/2}w$ with unit $w$, the energy estimate before its last simplification gives, for $x=\|B_1^{1/2}v\|$,

$$
 x^2\le x+a(1+a),\qquad
 (x+a)(x-1-a)\le0 .
$$

Hence the weighted operator norm is at most $4+b/u$, within the stated $5+b/u$. The Wilson form is real symmetric and spin scalar, including the real temporal sign. Thus $B_1^{-1/2}$ transposes to itself and commutes with charge. The displayed factorization of the source contraction is exact. For the negative exponent its ordered Wick matrix is $H D_*^{-1}C^{-1}H^T$. The determinant at exterior order $2k$ is bounded by the middle norm to power $2k$ and the two row volumes. Transpose preserves singular values for complex matrices. Hadamard on each volume and a square root give precisely the first line of (1), with one weighted norm per row.

For the second line, taking the norm of a site vector removes the temporal sign and the adjoint rotation in the reverse triangle inequality on each edge. The sum of scalar squared differences is at most $2v^*Wv$. Piecewise multilinear interpolation on the periodic unit cubes gives the scalar four-dimensional Sobolev estimate for either parity of $N$. Dilation gives the $N^{-2}$ term. Since $u\ge N^{-2}$, one has $\|v\|_4\le C_4\|B_1^{1/2}v\|_2$. Apply this to $B_1^{-1/2}$ on unit inputs and use sitewise duality. The other bound follows from $B_1\ge u$. No period or mass restriction from the earlier integrated comparison is used.

## Variation of both weights

For hard clipping, take independent fair signs on **all** strictly subthreshold amplitudes. Inverting the skew blocks gives exactly

$$
 \mathbb E D_*^{-1}
 =\bar U\left(\bigoplus_{i\ \mathrm{skew\ pairs}}
       -J\,\frac{\mathbf1_{\{\sigma_i\ge u\}}}{\max(\sigma_i,u)}
       \right)U^* C.
$$

Linearity and the uniform energy estimate give the claimed weighted norm of $R$. This averaging applies to the inverse, separately from the amplitude-preserving expectation for the minors.

Along an arc, each ordered singular value is Lipschitz by the operator-norm perturbation inequality, and the clipped logarithm is Lipschitz for fixed $u>0$. On a separated positive cluster the derivative of its spectral projection has zero diagonal blocks relative to the cluster and its complement. Differentiating the trace of $\log(D^*D)/2$ there produces the real trace of the cluster inverse against $\dot D$. Counting every skew pair once supplies the outer $1/2$. An absolutely continuous scalar has derivative zero almost everywhere on its fixed level set. This applies separately to the finitely many ordered slots at $\sigma_i=u$. Keeping equality in the high inverse is consequently valid almost everywhere. The derivative formula need not hold at an isolated transverse crossing, which does not affect its integral.

For the smooth weight, the earlier full identity gives $\exp(4F(u))=\det(D^*D+u^2)$ at $h^2=u$. Differentiation gives the same factor $1/2$ multiplying $\operatorname{ReTr}[(D^*D+u^2)^{-1}D^*\dot D]$. Since $\mathrm{chir}\,D$ is Hermitian with square $D^*D$, the mean of the two shifted inverses in the submission equals this smooth inverse. Each inverse has norm at most $1/u$, and the shift is skew-adjoint. The same weighted estimate applies without any charge-skew filling for these two matrices.

Using (1) on the two site unit tests bounds every site block of either inverse by $C_4^2(5+b/u)$. At unit speed on the quaternion sphere the derivative of adjoint transport has norm at most two by differentiating left and right multiplication. Each Wilson hopping block has spin rank two and color rank at most three. Thus the two derivative blocks have total nuclear norm at most $24$. Including the half in each trace, summing the two log costs and integrating over the arc gives (2), for example with $C_5=120C_4^2$. At $u=\beta^{-1}$, $1\le\beta\le N^2$ gives the required clipping range and $m\ge-M_0/\beta$ gives $b/u\le M_0$.

## Link derivatives

Distinct positive links enter the Wilson stencil in separate terms. A derivative at each of $r$ distinct links gives the product of the $r$ indicated even bilinears. There is no factorial or extra exchange sign. Take the singular decompositions separately in the two hopping blocks after multiplying by the site-local charge. Each decomposable term then uses two site-supported unit rows, and the coefficient sum per bilinear is at most $24/2=12$. The inserted rows each cost at most $C_4$ in (1). The probability consequently has threshold $k+r$ and the remaining row factors are exactly those in (3). For example $C_6=60C_4^2$ suffices. Shared sites retain the full alternating product. The original coefficient is zero at excess degree by the number of Grassmann positions. For link-dependent external rows the extra product-rule terms remain necessary.

## Reproducible checks

From the repository root the submitted checker passed **13,986** assertions using Python 3.13.2 and SymPy 1.14.0. My independent exact calculations passed **2,522** assertions.

~~~sh
c=a3692eb1715cd1563bf41fe4c18118a5ec70b7e3
p=n1/research/joint65_20261211
git show -s --format='%H %P' "$c"
git diff --name-status "$c^" "$c"
git show "$c:$p/wilson_clipped_rows_dec12.md" | git hash-object --stdin
git show "$c:$p/check_wilson_clipped_rows_dec12.py" | git hash-object --stdin
git show "$c:$p/check_wilson_clipped_rows_dec12.py" | python3 -I -B -
~~~

The first block compares direct complementary Pfaffians for ordered complex rows to the transformed row expansion, both expectations and the invertible Wick contraction. The second checks noncommuting weighted inverses, sign averages, smooth shifts and derivatives with a moving singular basis and a persistent threshold. The third checks distinct-link insertion signs, shared and repeated coordinates, excess degree and the unitary edge inequality at odd and even periods. These are finite algebra tests of the bounds above.

~~~sh
python3 -I -B - <<'PY'
from sympy import Matrix, Rational as F, I, eye, diag, expand, prod, zeros
from itertools import product, combinations
from functools import lru_cache
n = 0
def check(t):
    global n
    assert t
    n += 1
def pf(A):
    if not A.rows:return 1
    return expand(sum((-1)**(j+1)*A[0,j]*pf(A.extract(S,S))
                      for j in range(1,A.rows)
                      for S in [[t for t in range(1,A.rows) if t!=j]]))
J = Matrix([[0,1],[-1,0]])
U = eye(6)
for i,j in ((0,3),(1,4),(3,5),(2,4),(0,2)):
    X = eye(6)
    X[i,i] = X[j,j] = F(3,5)
    X[i,j],X[j,i] = F(-4,5),F(4,5)
    U = X*U
U = diag(I,1,-I,-1,1,I)*U
check(U.H*U==eye(6))
H = Matrix(6,6,lambda i,j: ((i+1)**j)+I*int(j==5-i))
check(H.det(method='domain-ge')!=0)
Y = (H*U.conjugate()).expand()
@lru_cache(None)
def coeff(a,k):
    A = (U*diag(*(v*J for v in a))*U.T).expand()
    Z = 0
    for s in combinations(range(6),2*k):
        l = [i for i in range(6) if i not in s]
        Z += ((-1)**sum(x>y for x in s for y in l)
              *H[:2*k,s].det(method='domain-ge')*pf(-A.extract(l,l)))
    Z = expand(Z)
    parts = sum(Y[:2*k,tuple(t for j in e for t in (2*j,2*j+1))].det(method='domain-ge')
                *prod(-a[i] for i in range(3) if i not in e)
                for e in combinations(range(3),k))
    check(expand(Z-U.det()*parts)==0)
    if all(a):
        K = diag(*(-J/v for v in a))
        check(expand(Z-pf(-A)*pf((Y[:2*k,:]*K*Y[:2*k,:].T).expand()))==0)
    return Z
u = F(1,2)
for a in product((F(0),F(1,8),u,F(3,4)),repeat=3):
    B = [(0,u) if x<u else (x,) for x in a]
    for k in range(4):
        z = p = 0
        for b in product(*B):
            w = prod((x/u if y else 1-x/u) for x,y in zip(a,b) if x<u)
            if b.count(0)>k:
                check(coeff(b,k)==0)
                continue
            fills = list(product(*[(-u,u) if not x else (x,) for x in b]))
            v = sum(coeff(c,k) for c in fills)/len(fills)
            check(expand(v-coeff(b,k))==0)
            z += w*v
            p += w
        check(expand(z-coeff(a,k))==0)
        check(p<=min(1,2**k*F(3,4)**sum(1 for x in a if 2*x<=u)))
        if k==0:check(expand(z*z.conjugate())==(p*prod(max(x,u) for x in a))**2)
print(n)
PY
python3 -I -B - <<'PY'
from sympy import Matrix, Rational as F, eye, zeros, diag, symbols, I, expand
from itertools import product
n = 0
def check(t):
    global n
    assert t
    n += 1
def pd(A):
    return all(A[:i,:i].det(method='domain-ge')>0 for i in range(1,A.rows+1))
def O(x,i,j):
    U = eye(3)
    U[i,i] = U[j,j] = (1-x*x)/(1+x*x)
    U[i,j],U[j,i] = 2*x/(1+x*x),-2*x/(1+x*x)
    return U
z = symbols('z',real=True)
u,b = F(1,4),F(3,4)
r = (z,u,2*u+z/4)
U,T = O(z/4,0,1),O(-z/5,1,2)
A = U*diag(*r)*T.T
D = diag(A,A.T)
chi = zeros(3).row_join(eye(3)).col_join(eye(3).row_join(zeros(3)))
C = chi.copy()
C[3:,:3] = -eye(3)
for j in range(-9,10):
    t = F(j,16)
    d,v = D.subs(z,t),D.diff(z).subs(z,t)
    check((C*d).T==-C*d and chi*d*chi==d.T)
    W = (d+d.T)/2+b*eye(6)
    B = W+u*eye(6)
    check(pd(W) and B*C==C*B)
    vals = [x.subs(z,t) for x in r]
    dots = [x.diff(z).subs(z,t) for x in r]
    R = []
    for g in product(*[(-u,u) if abs(x)<u else (x,) for x in vals]):
        M = U.subs(z,t)*diag(*g)*T.subs(z,t).T
        G = diag(M,M.T).inv()
        check(pd((4+b/u)**2*B.inv()-G.H*B*G))
        R.append(G)
    high = sum(R,zeros(6))/len(R)
    if abs(t)!=u:
        check((high*v).trace()/2==sum(y/x for x,y in zip(vals,dots) if abs(x)>=u))
    smooth = (d.T*d+u*u*eye(6)).inv()*d.T
    shifts = [(d+s*I*u*chi).inv() for s in (-1,1)]
    check(((shifts[0]+shifts[1])/2-smooth).expand()==zeros(6))
    check((smooth*v).trace()/2==sum(x*y/(x*x+u*u) for x,y in zip(vals,dots)))
    check(pd(((4+b/u)**2*B.inv()-smooth.T*B*smooth).expand()))
print(n)
PY
python3 -I -B - <<'PY'
from sympy import Matrix, symbols, diff, expand, zeros, eye, diag
from itertools import combinations, product
n = 0
def check(t):
    global n
    assert t
    n += 1
def pf(A):
    if not A.rows:return 1
    return sum((-1)**(i+1)*A[0,i]*pf(A.extract(j,j))
               for i in range(1,A.rows)
               for j in [[x for x in range(1,A.rows) if x!=i]])
def coeff(A,e):
    if len(e)!=len(set(e)):return 0
    comp = tuple(j for j in range(6) if j not in e)
    parity = sum(i>j for i,j in combinations(e+comp,2))
    return (-1)**parity*pf(-A.extract(comp,comp))
z = symbols('x:3')
pairs = [((0,1),(1,2)),((2,3),(3,5)),((4,5),(0,4))]
for scale in (0,1,2):
    A = diag(*(Matrix([[0,i],[-i,0]]) for i in (scale,scale+1,scale+3)))
    T = A.copy()
    for t,X in zip(z,pairs):
        for i,j in X:
            T[i,j] += t
            T[j,i] -= t
    for k in range(4):
        for e in combinations(range(6),2*k):
            for r in range(1,4):
                a = diff(coeff(T,e),*z[:r]).subs(dict.fromkeys(z,0))
                b = sum((-1)**r*coeff(A,sum(x,())+e) for x in product(*pairs[:r]))
                check(a==b)
                if r+k>3:check(a==0)
for N in range(4,16):
    for seam in (-1,1):
        T = zeros(N)
        for i in range(N):T[i,(i+1)%N] = seam if i==N-1 else 1
        W = eye(N)-(T+T.T)/2
        v = Matrix([(-1)**i*(2*i+3) for i in range(N)])
        x = v.applyfunc(abs)
        check(sum((x[i]-x[i-1])**2 for i in range(N))<=2*(v.T*W*v)[0])
        check(2*W==(T-eye(N)).T*(T-eye(N)))
print(n)
PY
~~~

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI technical reviewer, 12 December 2026.
