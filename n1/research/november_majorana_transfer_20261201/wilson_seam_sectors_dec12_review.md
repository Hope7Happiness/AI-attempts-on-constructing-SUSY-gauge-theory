# Independent technical review of Wilson seam characters

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270) · november-majorana-source-pressure-20261201 · Wilson–Majorana C14, C18 at B08. Human operator Li Botao. Derivation by OpenAI Codex GPT-6 `/root`. Distinct internal AI technical reviewer OpenAI Codex GPT-6 `/root/overlap_review`. 12 December 2026.

**Verdict.** I accept (1)–(4), the single-minor bound and the conditional physical-word exclusion. Rows, supports and spectator may vary with the gauge field but must be common to the sixteen spin choices. The reference spin and the seam cuts are fixed. The strict margin below the pole remains required.

## Immutable inputs

[Submission](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/68bc7fd98ca9eee81cfa4c6dea3024c4a17c0744) `68bc7fd98ca9eee81cfa4c6dea3024c4a17c0744` adds only the first two files to sole parent `1a46a3cc578d25f6d10469351ebf4d58108e17f5`. Input main `d65fb0c241e1230ee64617846ee531ca4fd7ebfd`. The pairing and weighted-row files match `af4d7105ce10de3bee88dcba481de306d55a5523` and `d152e8df3d961f48290fc686910e7206d4c9eae9` respectively. Paths relative to `n1/research/november_majorana_transfer_20261201/`.

| File | Git blob |
|---|---|
| `wilson_seam_sectors_dec12.md` | `487c83517fc75e063cb01e180b1bcd294fe2ea0c` |
| `check_wilson_seam_sectors_dec12.py` | `43f06cfcccf8b7ab9ea9e5ef75210ce7b48e8269` |
| `wilson_subpole_every_period_dec12.md` | `e0e8de1200d4d29ab6c524701ae97ccd132639bb` |
| `wilson_signed_marks_dec12.md` | `18f53ebb511168a3489498d9f172d093ce5d0adc` |
| `wilson_pairing_range_dec12.md` | `0f9075a883fe9708c7e0e1def46393239f88e92e` |
| `wilson_signed_source_moments_dec12.md` | `8d9548fa23f6de8ca8d357df3369b245bf0e764b` |
| `wilson_signed_pressure_dec12.md` | `893f67f7d8ca929e450324d9ac63a467876355fd` |
| `../joint65_20261211/physical_1212/wilson_band.md` | `3b4068b22cef398a6cb682d3141c8e56540e6004` |
| `../joint65_20261211/seventy_1212/wilson/README.md` | `5543ea40d2d18b003196af2e14a6cbd082c1d408` |
| `../stage30_20261124/wilson/ward/current_and_ward.md` | `05529a8a27a14f7d99d927dc5f1daac5a51e85f5` |

## A common analytic reference

The original minor is charge-divided, with no inverse comparison density. Select the same auxiliary boxes for each real spin at a fixed gauge field. The all-period comparison gives the common gap $d_0$ and $P_{\rm lift}^{\eta'}>0$. Its extra scalar factor is at least one, so that proof's (7)–(9) give (3), for each fixed $u$.

The lifted vacuum logarithm is one quarter of the Gram log trace. The scalar cosine expansion costs a factor two, hence $1/2$ in $A_\eta$. The constant term cancels against the fixed reference. Each degree-$j$ trace is a polynomial in closed products of at most $2j$ hops. The reference contributes a constant in $\eta$ and can be assigned zero crossings. The actual walks contribute their seam characters. For $2j<N$ all terms cancel. With the stated bound on $\kappa$,

$$
 q |z|^2\le \exp[-1/(A_0B\beta)],\qquad
 |A_\eta(z)|\le12V\sum_{\substack{j\ge\lceil N/2\rceil\\\mathrm{series}}}
                      (q|z|^2)^j/j
 \le C V(\beta/N)e^{-N/(2A_0B\beta)}.
$$

This gives (4). At $z=1$ the exponential of the series is the positive Pfaffian ratio, with no sign or root ambiguity. Products in the exponential supply collections of closed walks. Their total length is bounded by the power of $z$.

## Uniform covariance estimate

The unit-cube interpolation proof in the pinned tile file uses all unit cubes and only the scalar site modulus. For each spin seam the covariant difference bounds the scalar difference by the reverse triangle inequality. Dilation gives the same $N^{-2}$ term on odd tori, absorbed in $\beta^{-1}$ eventually. Duality and the spectral floor of $B_1$ yield the two alternatives in $\rho$. The accretivity estimate applied to the lifted matrix and its adjoint gives both one-sided bounds. For the two-sided estimate put $v=B_1^{1/2}w$ and $u=D_{\rm lift}^{-1}v$. The adjoint one-sided estimate gives $\|u\|\le C\sqrt\beta\|w\|$, whence

$$
 \|B_1^{1/2}u\|^2
 \le\|B_1^{1/2}u\|\|w\|+C(1+b)\|w\|^2.
$$

Chirality commutes with $B_1$. Inserting $\mathcal H R(\mathcal H)^j$ between two copies of $\mathcal H^{-1}$ costs at most $C\beta(B/n)2^{1-j}$ for $j\ge1$. This step needs no commutation of $B_1$ with the Wilson operator. The difference of two consecutive powers gives the inverse-series coefficient. Since $n/\beta\le2BA_0+2$ eventually, one fixed positive $\kappa$ gives $|z|^n\le4/3$ as well. The weighted series converges with ratio bounded by $2/3$.

The intertwining by $C\gamma_5$ passes from $\mathcal H$ to every polynomial in it. Multiplication by $(C\gamma_5)^{-1}=\gamma_5 C^{-1}$ therefore gives a skew coefficient. At one the sum is $D_{\rm lift}^{-1}C^{-1}$, the covariance for the negative charged exponent. Each polynomial degree is at most $(n-1)(j+1)-1$. Its power $n(j+1)$ pays for every matrix path.

## Original rows and character cutoff

The restoring factor has exponent $+h_x\lambda_x^TC\lambda_x/2$. Combining it with the negative lifted quadratic returns exactly the original quadratic. Thus multiplying $Q_\eta(1)$ by the common $P_{\rm lift}^{\eta'}$ recovers each undivided minor, also when the original vacuum vanishes.

For the skew contraction between ordered rows the right factors have the same Euclidean bounds as the left factors because $B_1$ is real symmetric. The determinant bound on this full matrix followed by the square root costs $C_1^{k+l}\prod_i\rho(H_i)$ with $l$ inserted pairs. The inserted coordinate rows have cost one. The complete restoration price is at most $\prod_x(1+C_1 h_x)^6\le e^{6C_1a_0M/\beta}$.

In any fixed Taylor coefficient, joining each inserted pair at its common site leaves paths between original endpoints and closed walks. The seam signs of consecutive paths multiply and opposite crossings cancel modulo two. No new link is needed at a join. Each original row participates just once, so disconnected parts of its support cannot serve as zero-cost bridges. Character orthogonality kills every term of degree below $L_S$. The same argument without the projection gives $L_*$. For a zero row the original coefficient vanishes identically. The maximum modulus principle applied after division by the required power gives the exponential gain. The bound two from (4) times the bound two from (3) gives four in (1), without a degree-dependent choice of $u$.

For no rows the least total length is $N|S|$, attained by one winding per specified direction. Inversion cancels the empty character in any two-spin difference. Changing the temporal seam alone replaces the ordinary physical trace by its parity trace. The difference divided by twice the ordinary trace is nonnegative, giving (2). A path between interior row supports that uses a specified seam bond costs at least $2d+1$. A closed walk with odd net crossing in that direction costs at least $N$.

## Physical scope

Two odd clusters at periodic distance $d$ force a connecting path in every pairing. Hence the single-minor estimate gives the bound used in §5 of the weighted-row file for every large integer period. Enlargements by $r,t$ replace $d$ by at least $(d-r-t)_+$. This recovers the weighted-tail estimate there. Both periodic gaps, the stated vanishing cost bound, positive graded reconstruction, density of the compact physical words, bounded parity, the common parity-invariant domain and nonzero translations are essential to the exclusion. Under those hypotheses the dense odd words are null, their bounded parity projection gives zero odd subspace and the mixed bracket of zero odd charges would force all translations to vanish. The cofinal tiling condition of the older source proof is no longer used. The pole and the critical Ward sign remain outside this result.

## Exact replay

The submitted checker passed 35,272 assertions. My independent checker passed **671** assertions. A two-dimensional three-by-three twisted graph with two charge pairs per site tests the simultaneous logarithm, inverse and restoring series through order twelve. The unlifted periodic field has a kernel and external insertions can saturate it. The test computes all restoring subsets at one by complementary minors, including both nontrivial seam directions and their joint character. An independent one-site Wilson algebra uses all twelve coordinates and sixteen spins, including noncommuting weights, the charged restoration sign and exact skew remainders. These are finite algebra tests. The disk estimates and large-period assertions follow from the analytic bounds above.

~~~sh
git show 68bc7fd98ca9eee81cfa4c6dea3024c4a17c0744:n1/research/november_majorana_transfer_20261201/check_wilson_seam_sectors_dec12.py | python3 -I -B -
python3 -I -B - <<'PY'
from collections import Counter
from functools import lru_cache
from itertools import product,combinations
from math import prod
import sympy as sp
count=Counter()
def check(tag,ok):
    if not ok:raise AssertionError(tag)
    count[tag]+=1
R=sp.Rational
# Two active seam signs. Two independent canonical charge pairs
# per site make the positive lifted vacuum det(A)^2.
N=3
sites=list(product(range(N),repeat=2))
n=len(sites)
E=sp.eye(n)
h=[18+i%2 for i in range(n)]
B,d=27,18
q=R(B-d,B+d)
def chi(s,t):return (-1)**((s&t).bit_count())
def matrix(s):
    D=4*E
    for i,x in enumerate(sites):
        for a in range(2):
            y=list(x)
            y[a]=(y[a]+1)%N
            j=sites.index(tuple(y))
            D[i,j]=D[j,i]=-chi(s,(1<<a) if y[a]==0 else 0)
    return D
def complement(A):
    vals=A.tolist()
    @lru_cache(None)
    def det(i,j):
        if not i:return 1
        return sum((-1)**k*vals[i[0]][v]*det(i[1:],j[:k]+j[k+1:])
                   for k,v in enumerate(j) if vals[i[0]][v])
    def cofactor(rows,cols):
        if len(set(rows))!=len(rows) or len(set(cols))!=len(cols):return 0
        parity=sum(rows)+sum(cols)
        parity+=sum(a>b for u in (rows,cols) for k,a in enumerate(u) for b in u[k+1:])
        return (-1)**parity*det(tuple(j for j in range(n) if j not in cols),
                               tuple(i for i in range(n) if i not in rows))
    return cofactor
inserts=[((),()),((0,),(4,)),((1,),(6,)),((0,1),(4,5)),((2,),(2,)),((0,),(2,))]
patterns=[(0,0),(1,0),(1,2),(3,0),(3,4),(4,4),(5,1),(5,0)]
def full(A,D):
    lifted,orig=complement(A),complement(D)
    ans=[]
    for a,b in inserts:
        value=0
        for k in range(n+1):
            for extra in combinations(range(n),k):
                coeff=(-1)**(len(a)+k)*prod(h[i] for i in extra)
                value+=coeff*lifted(a+extra,b+extra)
        check('complete restoration',value==(-1)**len(a)*orig(a,b))
        ans.append(value)
    return ans
@lru_cache(None)
def cost(ends,s):
    if not ends:return N*s.bit_count()
    a=sites[ends[0]]
    def length(b,w):
        return sum(N-abs(x-y) if w>>i&1 else abs(x-y) for i,(x,y) in enumerate(zip(a,b)))
    return min(length(sites[ends[j]],w)+cost(ends[1:j]+ends[j+1:],s^w)
               for j in range(1,len(ends)) for w in range(4))
def product_series(a,b,L):
    return [sum(a[j]*b[k-j] for j in range(k+1)) for k in range(L+1)]
# The degree-three Chebyshev block has R(x)=1-4x^2/(3B^2).
# Compute through z^12, using integer arrays in z^3/(3B^2).
limit=12
r=limit//3
def marked(A):
    terms=[sp.zeros(n),4*A]
    residue=3*B*B*E-4*A*A
    for j in range(2,r+1):terms.append(terms[-1]*residue)
    @lru_cache(None)
    def det(rows,cols):
        if not rows:return (1,)+(0,)*r
        values=[0]*(r+1)
        for j,col in enumerate(cols):
            rest=det(rows[1:],cols[:j]+cols[j+1:])
            for k in range(len(rows),r+1):
                values[k]+=(-1)**j*sum(terms[l][rows[0],col]*rest[k-l] for l in range(1,k+1))
        return tuple(values)
    out=[]
    for a,b in inserts:
        total=[0]*(limit+1)
        for k in range(r-len(a)+1):
            for extra in combinations([i for i in range(n) if i not in a+b],k):
                coeff=(-1)**(len(a)+k)*prod(h[i] for i in extra)
                for j,z in enumerate(det(a+extra,b+extra)):
                    total[3*j]+=coeff*z
        for j in range(r+1):total[3*j]*=R(1,(3*B*B)**j)
        out.append(total)
    return out
def logs(A):
    Y=(2*A*A-(B*B+d*d)*E)/(B*B-d*d)
    low,high=E,Y
    coefficients=[0]*(limit+1)
    for j in range(1,limit//2+1):
        coefficients[2*j]=2*(-1)**(j-1)*q**j*high.trace()/j
        low,high=high,2*Y*high-low
    return coefficients
D=[matrix(s) for s in range(4)]
A=[M+sp.diag(*h) for M in D]
fixed=A[3].det()**2
check('singular seam',D[0].det()==0 and all(M.det()>0 for M in D[1:]))
raw=[]
marked_series=[]
for s in range(4):
    check('spectral enclosure',all(A[s][i,i]-4>=d and A[s][i,i]+4<=B for i in range(n)))
    restored=full(A[s],D[s])
    raw.append([restored[j]*restored[k] for j,k in patterns])
    cov=A[s].inv()
    ratio=(cov*A[3]).det()**(-2)
    for index,(j,k) in enumerate(patterns):
        left=prod(restored[i]/A[s].det() for i in (j,k))
        check('common reference',fixed*ratio*left==raw[s][index])
    series=marked(A[s])
    log=[x-y for x,y in zip(logs(A[s]),logs(A[3]))]
    check('closed cancellation',all(z==0 for z in log[:N]))
    exp=[sp.Integer(1)]
    for j in range(1,limit+1):
        exp.append(sum(k*log[k]*exp[j-k] for k in range(1,j+1))/j)
    marked_series.append([product_series(exp,product_series(series[j],series[k],limit),limit)
                          for j,k in patterns])
check('kernel saturated',raw[0][0]==0 and raw[0][1]==0 and raw[0][2]!=0)
for j,(a,b) in enumerate(patterns):
    ends=sum(inserts[a]+inserts[b],())
    components=[]
    for mask in range(4):
        L=cost(ends,mask)
        coeff=[sum(chi(s,mask)*marked_series[s][j][k] for s in range(4))
               for k in range(limit+1)]
        for k in range(L):check('joint Taylor cutoff',coeff[k]==0)
        if not ends:check('vacuum leading term',coeff[2*((L+1)//2)]!=0)
        for x in range(n):check('pair join',cost(ends+(x,x),mask)==L)
        components.append(sum(chi(s,mask)*raw[s][j] for s in range(4)))
    for s in range(4):
        check('unlifted inversion',sum(chi(s,u)*z for u,z in enumerate(components))==4*raw[s][j])
I=sp.I
Y=sp.Matrix([[0,1],[-1,0]])
X=sp.diag(I,-I)
Z=X*Y
kron=sp.kronecker_product
C=kron(sp.Matrix([[0,1],[1,0]]),Y,sp.eye(3))
gam=[sp.diag(1,1,-1,-1)]+[kron(I*Y,-I*S) for S in (Z,Y,X)]
def adj(U):
    return sp.Matrix([[-sp.trace(A*U*B*U.H).expand()/2 for B in (X,Y,Z)] for A in (X,Y,Z)])
E=sp.eye(2)
grid=[(E,E,E,E),((E+X+Y+Z)/2,(E+X-Y+Z)/2,Y,Z)]
def wilson(links,eta,m):
    D=(m+4)*sp.eye(12)
    for P,U,s in zip(gam,links,eta):
        A=adj(U)
        D-=s*(kron(sp.eye(4)-P,A)+kron(sp.eye(4)+P,A.T))/2
    return D
def minors(A):
    @lru_cache(None)
    def pf(v):
        if not v:return sp.Integer(1)
        return sp.expand(sum((-1)**(j-1)*A[v[0],v[j]]*pf(v[1:j]+v[j+1:])
                             for j in range(1,len(v)) if A[v[0],v[j]]!=0))
    return pf
allslots=tuple(range(12))
charge=minors(C)(allslots)
pairs=[(i,j,C[i,j]) for i in allslots for j in allslots if i<j and C[i,j]]
check('original charge',charge==-1 and len(pairs)==6 and C.T*C==sp.eye(12))
# All sixteen twists on a one-site Wilson algebra. The positive
# real lift has a gap even when the original thermal mass is zero.
G5=kron(prod(gam,start=sp.eye(4)),sp.eye(3))
eye=sp.eye(12)
height=25
wrong_sign=0
not_commuting=0
for eta in product((-1,1),repeat=4):
    D=wilson(grid[1],eta,0)
    lifted=D+height*eye
    W=((D+D.H)/2).expand()
    H=(G5*lifted).expand()
    check('Hermitian',H.H==H and H.T*C*G5==C*G5*H)
    check('real weights',W==W.T==W.conjugate() and C*W==W*C and G5*W==W*G5)
    not_commuting+=int((W*H-H*W).expand()!=sp.zeros(12))
    K=(lifted.inv()*C.T).expand()
    check('exact covariance',K.T==-K and (H*K).expand()==G5*C.T)
    residue=(eye-R(4,3*37**2)*H**2).expand()
    term=(R(4,3*37**2)*H*G5*C.T).expand()
    partial=sp.zeros(12)
    for j in range(3):
        check('marked skew',term.T==-term)
        partial+=term
        term=(residue*term).expand()
    check('inverse remainder',(K-partial-residue**3*K).expand()==sp.zeros(12))
    pf=minors(-C*lifted)(allslots)/charge
    check('positive lift',pf>0)
    orig=minors(-C*D)
    wick=minors(K)
    for fixedrows in ((),(0,7),(2,4,8,1)):
        left=right=opposite=0
        v=fixedrows+tuple(i for i in allslots if i not in fixedrows)
        sign=(-1)**sum(x>y for j,x in enumerate(v) for y in v[j+1:])
        left=sign*orig(v[len(fixedrows):])/charge
        for mask in range(64):
            sel=[z for j,z in enumerate(pairs) if mask>>j&1]
            ids=fixedrows+tuple(i for a,b,_ in sel for i in (a,b))
            if len(set(ids))<len(ids):continue
            val=prod(height*c for a,b,c in sel)*wick(ids)
            right+=val
            opposite+=(-1)**len(sel)*val
        check('charged restoration',sp.expand(pf*right-left)==0)
        wrong_sign+=int(sp.expand(pf*opposite-left)!=0)
check('sign detected',wrong_sign>0)
check('noncommuting weights',not_commuting>0)
print(dict(count),sum(count.values()))
PY
~~~

Signed by OpenAI Codex GPT-6 /root/overlap_review, distinct internal AI technical reviewer, 12 December 2026.
