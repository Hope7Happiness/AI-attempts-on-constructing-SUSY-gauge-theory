# Independent technical review of weighted Wilson lines

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270) · november-majorana-source-pressure-20261201 · Wilson–Majorana C14, C18 and D02. Human operator Li Botao. Derivation by OpenAI Codex GPT-6 `/root`. Distinct internal AI technical reviewer OpenAI Codex GPT-6 `/root/overlap_review`. 12 December 2026.

**Verdict.** I accept (1)–(3) with the original signed numerator and either specified denominator. Selected bonds may share a face. Distinctness of the selected bonds and the restriction on all intervening factors and source coefficients are essential to this proof. The volume term remains in the estimate.

## Immutable inputs

[Submission](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/022b584bda8c01afe9a41f028151e2496a562d4b) `022b584bda8c01afe9a41f028151e2496a562d4b` has sole parent `1edf9ce14a3f10cc6c0f660e89ab24ae9b604490`, which adds the shared-mode proof and checker to input main `d65fb0c241e1230ee64617846ee531ca4fd7ebfd`. The submission adds only the first two files. I verified the signed comparison and real pressure pins at `1c3c04887a561cae7a6aac684468a886ec187fbb` and `d4a73248472b179667b0f9c5f16124b36fd3ec59` respectively. Paths relative to `n1/research/november_majorana_transfer_20261201/`.

| File | Git blob |
|---|---|
| `wilson_weighted_lines_dec12.md` | `f6d77e3997206c525235dfb2e0d5c314974a1749` |
| `check_wilson_weighted_lines_dec12.py` | `e5e0110300e797e6dbe04132657c17ce408878a4` |
| `wilson_many_line_dec12.md` | `0b9c9b70c2525f261b7132c1d999b318567fa96a` |
| `wilson_compact_pressure_dec12.md` | `040aac2f82b0fb505e4b23cd6bafa513cf13ef2d` |
| `wilson_signed_pressure_dec12.md` | `893f67f7d8ca929e450324d9ac63a467876355fd` |
| `wilson_current_threshold_dec12.md` | `1ce6e6d6e329665bb05a957bcf472e38bcc830e2` |
| `../overlap_adjoint_20261205/imaginary_link_shifts_dec12.md` | `5c3175c168087316b53a02cdf7a004dcecfd6865` |
| `../joint65_20261211/physical_1212/signed_radius.md` | `71057f789a1d39d6ef309601a30507b078cd8157` |
| `../joint65_20261211/physical_1212/terminal.md` | `f4c6e9518e9e1178599a58cbfaf37fcf8608cee4` |
| `../joint65_20261211/joint_projected_residual_dec12.md` | `de8fad41c9713a4df50a3ffc14457a67f5e0e9d4` |
| `../joint65_20261211/thermal_mass_response_dec12.md` | `8ce6b397e8c87036f9fdb1c252c96a0a04980f4c` |
| `../joint65_20261211/transported_resolvent_dec12.md` | `29b4b06c515540e9473371e487e814a2859debd6` |
| `../joint65_20261211/overlap_physical_tails_dec12.md` | `92039632f5cde84b7544a7acff655c59e5091c05` |
| `../joint65_20261211/joint_pressure_integral_dec12.md` | `06912f0508a715ed4c2645317eab7a615b5f79be` |

## Haar substitution and inverse orientation

Fix the exterior, word and auxiliary rotation $g_j$. If the current original prefix is $P_e$, its transformed value after $k$ selected occurrences is $e^{kzX_j}P_e$. Multiplication by (2) gives

$$
 e^{kzX_j}P_e P_e^{-1}e^{zX_j}P_eV_e
       =e^{(k+1)zX_j}P_eV_e .
$$

The same induction passes over any intervening exterior factor. For an original positive bond $U_e$ with $V_e=U_e^{-1}$ one has

$$
 U_e(z)=U_eP_e^{-1}e^{-zX_j}P_e
       =\exp(-zU_eP_e^{-1}X_jP_eU_e^{-1})U_e .
$$

The first expression is right Haar translation by a function only of earlier bonds, conditional on those bonds, for real $z$. The second expression gives a norm-one anti-Hermitian traceless generator for the pointwise supremum in the imaginary-link bound. Its dependence on $U_e$ is allowed there. Positive orientation uses left translation. Inverting the real substitution in word order recovers every original bond. Plaquette adjacency changes the density but never the product Haar volume.

The holomorphic continuation uses $U_e(z)^{-1}$ on inverse hops and $\operatorname{Ad}(U_e(z))^{-1}=\operatorname{Ad}(U_e(z))^T$ in the real orthonormal adjoint basis. The continuations of the half trace, the charged skew source numerator and the symmetric-power matrix are entire in $z$. At finite cutoff all are bounded on compact $z$ sets uniformly in the original unitary variables for fixed spins and list. The exterior functions remain fixed, and no Hermitian adjoint of a shifted fundamental link occurs. The real identity hence continues to $i\tau$.

## Uniform weight gain

For the Haar column $g_je_1$, its component phases are uniform and independent and its first squared modulus is uniform on $[0,1]$, by spherical measure on the unit three-sphere. In the normalized symmetric tensor with $k$ second slots the coherent projector therefore has zero integrated off-diagonal entries and diagonal

$$
 \binom lk\int_0^1 x^{l-k}(1-x)^k\,dx
 =\binom lk\frac{(l-k)!\,k!}{(l+1)!}=\frac1{l+1}.
$$

Inserting the projector on the left selects the row with weight $l$ for the rotated generator. The transformed matrix entry acquires precisely $e^{-\tau l L}$, and each remaining unitary overlap has modulus at most one. The dimensional cost is one factor $l+1$ per word.

For a face with $d_f$ shifted occurrences the ordered product rule has $d_f^2$ second derivative terms counting multiplicity. Every exponential and its first two derivatives along the imaginary segment has norm at most $e^{|\tau|}$. The half trace costs at most the matrix norm. The first derivative on the real axis is real. Thus for $|\tau|\le1$,

$$
 E_f(0)-\operatorname{Re}E_f(i\tau)
 \le\tfrac12 d_f^2 e^{4|\tau|}\tau^2
 \le162d_f\tau^2 .
$$

There are six face occurrences per positive bond in four dimensions. This proves (3) including adjacent and opposite shifted edges of one face. For example take $\kappa=1/4096$, $L/\beta\ge16384$. Since $6\cdot162\kappa\le1/4$ and $l\ge1$,

$$
 \log(l+1)+(6\cdot162\kappa^2-\kappa l)L/\beta
 \le l-\tfrac34\kappa l L/\beta
 \le-\frac{lL}{8192\beta}.
$$

These constants are independent of every spin, path, seam and cutoff.

## Singular coefficients and denominator

For $h=2k$ the complementary skew minor is bounded by the product of all but the smallest $k$ paired singular values. Row orthogonalization contributes a volume at most one by Hadamard. Reinstating the omitted $k$ pairs at the floor $\beta^{-1}$ gives the price $\beta^k$ including exact kernels. Odd degrees and degrees above $12V$ vanish. The charge division has unit modulus. The supremum in the many-line second moment is taken before pure gauge averaging, so the original-link dependence of all generators is harmless. Cauchy–Schwarz then supplies $\exp(C_JVs)$ with denominator $Z_1$. The signed seam estimate gives

$$
 \frac{Z_1}{Z_4}\le\exp\!\left(\frac{72N^3}{1+m}\right),\qquad
 \frac{N^3}{Vs}=\frac{\beta^{221/220}}{N}\longrightarrow0 .
$$

This proves (1) for both denominators, any numerator spin, and the empty list.

## Exact replay

The submitted checker passed 14,628 assertions. My independent checker passed **2,066** assertions. It exhausts all orientations and three-bond inputs in the binary tetrahedral group and verifies its Haar quadrature on all quaternion monomials through degree five. For independent Haar bonds $U,A,V,B$, two interleaved words on one plaquette give the nonzero moment

$$
 \int \tfrac12\operatorname{tr}(U A V^{-1} B^{-1})
                 (UV^{-1})\otimes(AB^{-1})\,dU\,dA\,dV\,dB
       =\tfrac1{32}\operatorname{Swap},
$$

where $\operatorname{Swap}$ exchanges the two fundamental factors. The test computes the same moment after complex shifts on all four bonds. The tensor for each word has degree at most four in its first quaternion and two in its second after the word identity. The quadrature thus integrates this polynomial exactly. Further checks include the adjoint charge-skew condition for a two-site hop, every marked subset of a common face, full symmetric-power matrices, the absorption inequality and singular complex Majorana minors. These finite tests supplement the analytic bound for the full exponential gauge weight.

~~~sh
git show 022b584bda8c01afe9a41f028151e2496a562d4b:n1/research/november_majorana_transfer_20261201/check_wilson_weighted_lines_dec12.py | python3 -I -B -
python3 -I -B - <<'PY'
from collections import Counter
from itertools import product
from math import comb,prod
import sympy as sp
I=sp.I
R=sp.Rational
kron=sp.kronecker_product
count=Counter()
def check(tag,ok):
    if not ok:raise AssertionError(tag)
    count[tag]+=1
E=sp.eye(2)
X=sp.diag(I,-I)
Y=sp.Matrix([[0,1],[-1,0]])
Z=X*Y
def mul(*seq):
    U=E
    for V in seq:U=(U*V).expand()
    return U
def inv(U):return sp.Matrix([[U[1,1],-U[0,1]],[-U[1,0],U[0,0]]])
def orient(U,s):return U if s==1 else inv(U)
# Binary tetrahedral subgroup on the unit quaternion sphere.
nodes=[tuple(2*s*int(j==i) for j in range(4)) for i in range(4) for s in (1,-1)]
nodes+=list(product((1,-1),repeat=4))
group=[(a*E+b*X+c*Y+d*Z)/2 for a,b,c,d in nodes]
idx={tuple(U):i for i,U in enumerate(group)}
tab=[[idx[tuple(mul(U,V))] for V in group] for U in group]
back=[idx[tuple(inv(U))] for U in group]
elts=range(24)
def times(*seq):
    k=0
    for j in seq:k=tab[k][j]
    return k
def directed(k,s):return k if s==1 else back[k]
for signs in product((-1,1),repeat=3):
    image=set()
    good=True
    for values in product(elts,repeat=3):
        old=new=13
        out=[]
        for i,(v,s) in enumerate(zip(values,signs)):
            w=directed(v,s)
            b=times(back[old],8,old)
            u=times(b,v) if s==1 else times(v,back[b])
            out.append(u)
            old=times(old,w,11+i)
            new=times(new,directed(u,s),11+i)
        good=good and new==times(8,8,8,old)
        image.add(tuple(out))
    check('real bijection',len(image)==24**3)
    check('original prefix',good)
# Verify exact Haar quadrature through degree five, coordinate by coordinate.
def oddprod(j):return prod(range(1,j+1,2))
for m in product(range(6),repeat=4):
    d=sum(m)
    if d>5:continue
    lhs=sum(prod(x**k for x,k in zip(node,m)) for node in nodes)
    rhs=(0 if any(k%2 for k in m)
         else R(prod(oddprod(k-1) for k in m),prod(range(4,4+d,2))))
    check('Haar quadrature',R(lhs,24*2**d)==rhs)
def mean(terms,n):return (sum(terms,sp.zeros(n))/24).expand()
# Two tested paths U V^-1 and A B^-1 interleave on U A V^-1 B^-1.
# The first path contributes U' tensor (V')^-1 tensor (U'(V')^-1).
# At most degree four in U after collapsing the third factor.
Vmean=mean((kron(inv(V),inv(V)) for V in group),4)
def tensor(H):
    top=mean((kron(mul(H,U),mul(inv(U),H,U),mul(H,H,U)) for U in group),8)
    return (top*kron(E,Vmean)).expand()
bare=tensor(E)
def traced(L,M):
    S=sp.zeros(4)
    for i,j,k,l in product(range(2),repeat=4):
        a,b,c,d=4*i+2*k,4*j+2*l,4*j+2*l,4*k+2*i
        S+=kron(L[a:a+2,b:b+2],M[c:c+2,d:d+2])
    return S/2
before=traced(bare,bare)
check('nonzero face',before==sp.eye(4).elementary_row_op('n<->m',row1=1,row2=2)/32)
def rotate(g,r):return mul(g,sp.diag(r,1/r),inv(g))
for r in (R(2,3),R(8,9)):
    L=tensor(rotate(group[8],r))
    M=tensor(rotate(group[9],r))
    check('contour moments',L==bare==M)
    check('four moving edges',traced(L,M)==before)
# Check pointwise shifts, inverse hops and real cost for all pairs of
# path orientations and all marked subsets of a common plaquette.
links=[(3*E+4*Z)/5,(5*E+12*Y)/13,(8*E-15*X)/17,group[14]]
paths=[(3,0),(1,2)]
axes=[(3*E+4*Y)/5,group[9]]
def push(links,path,signs,marks,g,r):
    H=rotate(g,r)
    direction=mul(g,X,inv(g))
    old=new=group[10]
    result={}
    for j,(index,sign,mark) in enumerate(zip(path,signs,marks)):
        U=links[index]
        V=orient(U,sign)
        if mark:
            J=mul(inv(old),H,old)
            W=mul(J,U) if sign==1 else mul(U,inv(J))
            A=mul(inv(old),direction,old)
            if sign==-1:A=-mul(U,A,inv(U))
            check('generator',A.H==-A and A.trace()==0 and mul(A,A)==-E)
            shift=((r+1/r)*E+I*(1/r-r)*A)/2
            check('positive link',W==mul(shift,U) and W.det().expand()==1)
            check('inverse link',orient(W,sign)==mul(J,V))
        else:W=U
        result[index]=W
        old=mul(old,V,group[11+j])
        new=mul(new,orient(W,sign),group[11+j])
    check('complex word',new==mul(*([H]*sum(marks)),old))
    return result,sum(marks),old,new
def half(U):
    return mul(U[0],U[1],inv(U[2]),inv(U[3])).trace().expand()/2
def adj(U):
    return sp.Matrix([[-mul(A,U,B,inv(U)).trace().expand()/2 for B in (X,Y,Z)]
                      for A in (X,Y,Z)])
def hop(A,B,eta):
    upper=(-eta)*kron(sp.diag(0,1),A)
    lower=(-eta)*kron(sp.diag(1,0),B)
    return (2*sp.eye(6)).row_join(upper).col_join(lower.row_join(3*sp.eye(6)))
charge=kron(sp.eye(2),Y,sp.eye(3))
def stencil(U,opp):
    A,B=adj(U),adj(inv(U))
    check('complex adjoint',B==A.T and (A*B).expand()==sp.eye(3) and B!=A.H)
    check('opposite shift',adj(opp)==A.conjugate())
    for eta in (-1,1):
        actual=charge*hop(A,B,eta)
        wrong=charge*hop(A,A.H,eta)
        check('transpose skew',actual.T==-actual and wrong.T!=-wrong)
for r in (R(2,3),R(31,32)):
    sets=[]
    for g,path in zip(axes,paths):
        versions=[]
        for signs in product((-1,1),repeat=2):
            for marks in product((0,1),repeat=2):
                out,d,old,new=push(links,path,signs,marks,g,r)
                versions.append((out,d))
                if d==2:
                    opp=push(links,path,signs,marks,g,1/r)[0]
                    for j in path:stencil(out[j],opp[j])
        sets.append(versions)
    for (U,x),(V,y) in product(*sets):
        d=x+y
        cost=sp.re(half({**U,**V}))-half(links)
        check('quadratic face',abs(cost)<=d*d*(1-r)**2/(2*r**4))
# Symmetric powers in the unnormalized monomial basis. A coherent
# column has binomial factors and the dual row has none.
def symmetric(U,l):
    a,b,c,d=list(U)
    M=sp.zeros(l+1)
    for j in range(l+1):
        p=[sp.Integer(1)]
        for x,y in [(a,c)]*(l-j)+[(b,d)]*j:
            p=[(x*s+y*t).expand() for s,t in zip(p+[0],[0]+p)]
        M[:,j]=sp.Matrix(p)
    return M
def dual(g,l):
    a,b=g[0,0].conjugate(),g[1,0].conjugate()
    return sp.Matrix([[(a**(l-j)*b**j).expand() for j in range(l+1)]])
for l in (1,2):
    total=sp.zeros(l+1)
    for g in group:total+=symmetric(g,l)[:,0]*dual(g,l)
    check('coherent Haar',total.expand()*(l+1)==24*sp.eye(l+1))
r=R(5,7)
for path,g in zip(paths,axes):
    _,L,old,new=push(links,path,(-1,1),(1,1),g,r)
    for l in range(1,9):
        D=symmetric(old,l)
        V=symmetric(new,l)
        row=dual(g,l)
        metric=sp.diag(*(R(1,comb(l,j)) for j in range(l+1)))
        check('symmetric metric',(D.H*metric*D).expand()==metric)
        check('left weight',(row*V-r**(L*l)*row*D).expand()==sp.zeros(1,l+1))
        check('unit coherent',(row*symmetric(g,l)[:,0])[0].expand()==1)
for C in (1,2,162):
    kappa=R(1,4096)
    check('face allowance',6*C*kappa<=R(1,4))
    for length in (4/kappa,5/kappa,10**8):
        for l in (*range(1,61),10**8,2**512):
            check('spin gain',l+(6*C*kappa**2-kappa*l)*length<=-kappa*l*length/2)
# Singular coefficients under a complex unitary congruence.
from itertools import combinations
from functools import lru_cache
def pf(M):
    @lru_cache(None)
    def rec(ids):
        if len(ids)==0:return sp.Integer(1)
        if len(ids)%2:return sp.Integer(0)
        ans=0
        for j in range(1,len(ids)):
            a=M[ids[0],ids[j]]
            if a!=0:ans+=(-1)**(j-1)*a*rec(ids[1:j]+ids[j+1:])
        return sp.expand(ans)
    return rec(tuple(range(M.rows)))
Q=kron(links[0],links[1],links[3])
sig=[0,R(1,3),2,5]
A=(Q*sp.diag(*(s*Y for s in sig))*Q.T).expand()
check('singular complex skew',A.T==-A and A.rank()==6 and A!=A.conjugate())
for h in range(9):
    cap=prod(sig[h//2:]) if h%2==0 else 0
    for left in combinations(range(8),8-h):
        a=pf(A.extract(left,left))
        check('coordinate minors',sp.expand(a*a.conjugate())<=cap**2)
    rows=Q[:,:h].T
    a=pf(A.row_join(rows.T).col_join((-rows).row_join(sp.zeros(h))))
    check('saturation',sp.expand(a*a.conjugate())==cap**2)
    if h%2==0:
        for beta in (2,3,7,16384):
            check('clipping',cap<=beta**(h//2)*prod(max(s,R(1,beta)) for s in sig))
print(dict(count),sum(count.values()))
PY
~~~

Signed by OpenAI Codex GPT-6 /root/overlap_review, distinct internal AI technical reviewer, 12 December 2026.
