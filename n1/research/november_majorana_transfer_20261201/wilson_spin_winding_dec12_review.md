# Independent technical review of Wilson spin winding

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270) · november-majorana-source-pressure-20261201 · Wilson–Majorana C14 and C18 at the B08 interface. Li Botao, human operator. Derivation by OpenAI Codex GPT-6 /root. Distinct internal AI reviewer OpenAI Codex GPT-6 /root/overlap_review. 12 December 2026.

**Verdict.** I accept (1)–(10) for the stated sufficiently large integer periods, compact positive range of $\beta/\log N$, fixed $0<b_0\le |m|\le1/2592$ and strictly subthreshold exponent $a=|\log(1+m)|-\delta$. The shift is removed in the original signed Wilson integral. This does not assert bounds uniform down to zero mass. No grade change or external verification.

## Inputs

[Submission](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/e706a1753f008ee693f661a6f9d6c4b2b38fd6b4) `e706a1753f008ee693f661a6f9d6c4b2b38fd6b4`, parent `ac0672d2f5356ee35085e386657633d7a243f080`, input main `8861e770d53d9e487c427b0f4b0f36a67a853e77`. I checked the source revisions, including the reflection proof `ce08a3bb55da57838fadb77aa0df11cd6af9d122`. Only the first two files were added. Paths relative to `n1/research/november_majorana_transfer_20261201/`.

| File | Git blob |
|---|---|
| `wilson_spin_winding_dec12.md` | `77c39ee6a5701bd7ec8ddbc682a0029ff592ea37` |
| `check_wilson_spin_winding_dec12.py` | `8e5012f62ddecf1767af669433384bc171ce2cd0` |
| `wilson_polynomial_inverse_dec12.md` | `2f33e096a6d3031bf47070b2ff0918e135553619` |
| `wilson_random_reflections_dec12.md` | `18bf06f1fc5107f8d4afac954b0e5d38fa4f3ac8` |
| `wilson_restricted_sign_dec12.md` | `14f86db51fda6831c02d9430ae7229d6d4124eb2` |
| `signed_pressure_dec12_inputs/source_transfer_theorem.md` | `75324f1cb1179284b54652d2eb2dc8f16e2087a5` |

## Phase, locality and winding

Use the same spin congruence for both seams and for the normalizing charge form. The ratio of the two shifted Pfaffians has leading ratio one at infinity, since their common leading coefficient is $(-i)^{6V}\operatorname{Pf}(J)/\operatorname{Pf}(C)$ in powers of $t$. Neither shifted Pfaffian vanishes on the ray. The ordinary logarithmic derivative from the determinant square is $\operatorname{Tr}[(B^\eta(t))^{-1}iJ]/2$ for each, with the two signs from differentiating $-B^\eta(t)$ and inverting it canceling. Integrating from infinity to zero gives the minus sign in (4). This solves for the complex ratio without choosing a real square root or ignoring its phase.

The same local row construction can be used for all four time choices. The free inverse coefficients are independent of the contour used to bound them. The site shift and polynomial approximations can be chosen once for the four bounds. Every closed lifted word with a sign difference winds oddly along at least one changed direction. Using its time weight costs $e^{-aN}$, and a union over four directions suffices. At large $t$ the zero-residual term is onsite and cancels before integration. Each remaining row has an integrable $C/(1+t)^2$ bound, with the factor two for every polynomial already included. Summing $12V$ rows proves (5), including the total absolute integral of the charged expansion. Powers of this expansion retain the ordinary exponential denominator factorial.

## Restoration and decomposition

For one ordered coordinate pair, a skew block with upper entry $b$ gives shifted coefficient $-b$ and inverse entry $-1/b$. Multiplication of the integrand by $1+i q\lambda_1\lambda_2$ changes the coefficient to $-b+i q$. This fixes the sign in (6). For all pairs the restoring words are even and square-zero beyond their first occurrence. Their normalized Gaussian expectations are Pfaffians of the ordered inverse submatrices. This recovers (6) for every subset without an inverse of any partially shifted matrix. Conversely (8) uses $-i q$ and includes the original two coordinates in that order.

The matching and internal pair edges produce disjoint alternating cycles. Gather the pairs of each component in a contiguous list without reversing either slot order within a pair. This is an even permutation, so the Pfaffian sign is the product of the component signs. Each reversed matching edge contributes a minus by skewness of the **full** inverse before choosing its row expansion. This order is essential because separate terms of a left Neumann expansion need not be skew. Starting each traversal at its least slot ensures that deleting other cycles leaves the orientation rule unchanged.

Take any subset $T$ initially shifted. Expansion of (6) at $\eta$ uses only pairs outside $T$. In each cycle the seam sign ratio $s_\gamma$ multiplies the weight at $\eta'$. Expanding every $s_\gamma=1+(s_\gamma-1)$ first and then recombining every unmarked cycle by (6) gives

$$
 P^\eta_T=e^L
 \sum_{\substack{\Gamma\ \mathrm{pair\text{-}disjoint\ marked\ cycles}\\
                  S(\Gamma)\cap T=\varnothing}}
 P^{\eta'}_{T\cup S(\Gamma)}
 \prod_{\gamma\in\Gamma}(s_\gamma-1)w_{\eta'}(\gamma).
$$

The complementary sum includes unmarked winding cycles. At $T=\varnothing$ this is (7). A single self-matched pair counts as one cycle. The identity is also valid at zero original Pfaffian because its only division is by the nonzero full auxiliary coefficient.

## Original units and cycle count

A marked pair provides the distinguished normalized polynomial $q_x/T_0$ times a numerical factor $T_0$. By (8) its optional insertion costs at most $2T_0 C_{b_0}^2$ in addition to the identity. The normalized polynomial is allowed among the ordinary factors there. Thus the cost is $2T_0\beta^{-1/4}(1+2T_0 C_{b_0}^2)$ per pair. At most six distinguished occurrences per site are added to the external list. This statement applies before any dropping of disjointness and after returning the remaining Pfaffian to the unshifted signed integral. The expansion of $e^L$ introduces only ordinary factors.

A rooted alternating traversal specifies every matching edge of its cycle. Each inverse edge has total weighted row cost at most $C_1$ and each next internal partner is unique. A row sum can include all possible closing slots. For a nonzero $s_\gamma-1$ the gain on the winding is $e^{-aN}$, and the absolute difference factor is two. Four axes and $12V$ starting labels give (10), with no further ordering factor. An unordered collection of $r$ disjoint cycles is counted in $r!$ orders before dropping restrictions. Because all remaining weights are numerical and nonnegative, the exponential bound follows.

Multiplying the external word by (7) and subtracting the unshifted comparison leaves the empty contribution with $e^L-1$ and the nonempty contribution with $e^L$. In units of $Z_4 e^{\epsilon k}\beta^{-l/4}$ their total cost is at most $\exp(C V e^{-aN})-1\le C' V e^{-aN}$ eventually. At each fixed cutoff absolute convergence of the auxiliary series and finiteness of the original Grassmann polynomial justify the integrations. The real endpoint charge identity and the empty reflection bound give $Z_\eta\le Z_4$ even when individual field coefficients are negative. For large $N$, (2) gives $Z_1\ge Z_4/2$. The difference of the ordinary physical trace and the trace with parity is twice the odd-sector trace, proving (3).

## Exact replay

The submitted checker passed 96,404 tests. My independent checker passed **36,617** assertions. It computes the connected cycle weights by subset subtraction from full Pfaffian minors and assembles the difference of those weights by set partitions. The comparison restores every initially excluded subset on reduced Wilson chains at both mass signs and on singular periodic chains at mass zero. It also enumerates traversal signs through six pairs and tests the rational phase derivative and large-$t$ cancellation. The zero-mass fixtures test finite algebra only.

~~~sh
git show e706a1753f008ee693f661a6f9d6c4b2b38fd6b4:n1/research/november_majorana_transfer_20261201/check_wilson_spin_winding_dec12.py | python3 -I -B -
python3 -I -B - <<'PY'
from collections import Counter
from functools import lru_cache
from fractions import Fraction as F
from itertools import product
from math import factorial
import sympy as s
counts=Counter()
def ck(k,q):
    assert q,k
    counts[k]+=1
K=s.QQ_I
z,o,i=K.zero,K.one,K.from_sympy(s.I)
def mat(M):
    return [[K.from_sympy(s.expand(b)) for b in row] for row in M.tolist()]
def sub(m):
    j=m
    while j:
        yield j
        j=(j-1)&m
    yield 0
def spread(m):
    return sum(3<<(2*j) for j in range(m.bit_length()) if (m>>j)&1)
def pfaff(M):
    @lru_cache(None)
    def pf(mask):
        if not mask:return o
        r=mask&-mask
        j=r.bit_length()-1
        m=mask^r
        remain=m
        sign=1
        a=z
        while remain:
            b=remain&-remain
            u=M[j][b.bit_length()-1]
            if u:a+=sign*u*pf(m^b)
            sign=-sign
            remain^=b
        return a
    return pf
def subset_sum(m,f):
    return sum((f(j) for j in sub(m)),z)
def connected(D):
    C=[z]*len(D)
    for m in range(1,len(D)):
        r=m&-m
        C[m]=D[m]-sum((C[j]*D[m^j] for j in sub(m) if j!=m and j&r),z)
    return C
def assemble(C):
    M=[o]+[z]*(len(C)-1)
    for m in range(1,len(C)):
        r=m&-m
        M[m]=sum((C[j]*M[m^j] for j in sub(m) if j&r),z)
    return M
def check(A,J,qs):
    n=len(qs)
    m=(1<<n)-1
    allslots=spread(m)
    delta=s.diag(*(q*s.I for q in qs for _ in range(2)))*J
    B=A+delta
    G=B.inv(method='DM')
    F0=pfaff(mat(-B))(allslots)
    ck('skew',G.T==-G and J.T==-J and F0!=z)
    bare=pfaff(mat(-A))
    g=pfaff(mat(G))
    W=[o]
    for q in qs:W+=[i*q*w for w in W]
    D=[W[j]*g(spread(j)) for j in range(m+1)]
    C=connected(D)
    ck('connected',assemble(C)==D)
    P=[]
    for T in range(m+1):
        M=[int(T>>j&1) for j in range(n) for _ in range(2)]
        direct=pfaff(mat(-A-s.diag(*M)*delta))(allslots)
        a=F0*subset_sum(m^T,lambda j:D[j])
        b=subset_sum(T,lambda j:(-1)**j.bit_count()*W[j]*bare(allslots^spread(j)))
        ck('restore',a==direct)
        ck('insert',b==direct)
        P.append(direct)
    return C,P,F0
X=s.Matrix([[0,1],[1,0]])
E=s.Matrix([[0,1],[-1,0]])
Y=s.diag(1,-1)
k=s.kronecker_product
for N,mass in product((2,3,4),(s.Rational(-1,2592),0,s.Rational(1,2592))):
    J=k(s.eye(2*N),E)
    q=[1+j//2 for j in range(2*N)]
    out=[]
    for spin in (-1,1):
        S=s.zeros(N)
        for j in range(N):S[j,(j+1)%N]=1 if j<N-1 else spin
        H=k(s.eye(N),X,s.eye(2))*((1+mass)*s.eye(4*N)
          -k(S,(s.eye(2)-Y)/2,s.eye(2))-k(S.T,(s.eye(2)+Y)/2,s.eye(2)))
        A=J*H
        ck('Wilson',A.T==-A and H.H==H)
        C,P0,F0=check(A,J,q)
        ck('zero',(P0[0]==z)==(mass==0 and spin==1))
        out.append((C,P0,F0))
    for (C,P0,F0),(C1,P1,F1) in (out,out[::-1]):
        M=assemble([a-b for a,b in zip(C,C1)])
        m=len(M)-1
        for T in range(m+1):
            corr=subset_sum(m^T,lambda j:M[j]*P1[j|T])
            ck('marked',P0[T]*F1==corr*F0)
# Enumeration of directed matchings with reversed row entries.
def match(labels):
    if not labels:
        yield ()
    else:
        for j in range(1,len(labels)):
            for rest in match(labels[1:j]+labels[j+1:]):
                yield ((labels[0],labels[j]),)+rest
def parity(seq):
    return (-1)**sum(i>j for l,i in enumerate(seq) for j in seq[l+1:])
for n in range(1,7):
    single=0
    for edges in match(tuple(range(2*n))):
        nxt={u:v for a,b in edges for u,v in ((a,b),(b,a))}
        unseen=set(nxt)
        orient=1
        perm=[]
        roots=0
        while unseen:
            x=min(unseen)
            roots+=1
            while x in unseen:
                y=nxt[x]
                perm.extend((x,y))
                unseen.remove(x);unseen.remove(y)
                orient*=1 if x<y else -1
                x=y^1
        ck('orientation',parity(perm)*orient==parity(sum(edges,())))
        single+=int(roots==1)
    ck('count',single==2**(n-1)*factorial(n-1))
# A two-edge lattice cycle, with all four choices of the two spin signs.
for N in (5,6,11):
    for j in range(-6,7):
        for p,q in product(range(N),repeat=2):
            for eta,theta in product((-1,1),repeat=2):
                d=q-p+j*N
                v=p-q-(j%3)*N
                wind=(d+v)//N
                s0=eta**abs((p+d)//N)*eta**abs((q+v)//N)
                s1=theta**abs((p+d)//N)*theta**abs((q+v)//N)
                ck('cycle',s0*s1==(eta*theta)**abs(wind))
                ck('lift',s0==s1 or abs(d)+abs(v)>=N)
# Polynomial identity for the phase, independently clearing denominators.
t=s.symbols('t',real=True)
for n in (2,3,4):
    for h in range(3):
        J=k(s.eye(n),E)
        qq=s.diag(*[t+1+(j%2) for j in range(n)])
        terms=[]
        for sign in (-1,1):
            S=s.zeros(n)
            for j in range(n):S[j,(j+1)%n]=1 if j<n-1 else sign
            H=s.diag(*[2+h+j%2 for j in range(n)])-S-S.T
            T=H+s.I*qq
            B=J*k(T,s.eye(2))
            P=s.expand((-1)**n*T.det())
            logpart=s.I*s.trace(T.adjugate())*(-1)**n
            ck('curve',s.Poly(P,t).LC()==(-s.I)**n and s.expand(P.diff(t)-logpart)==0)
            for u in range(4):
                v=pfaff(mat(-B.subs(t,u)))((1<<(2*n))-1)
                ck('curve pf',v==K.from_sympy(s.expand(P.subs(t,u))))
            terms.append(P)
        P,R=terms
        ck('tail',s.degree(s.expand(P.diff(t)*R-R.diff(t)*P),t)<=2*n-2)
print(dict(counts),sum(counts.values()))
PY
~~~

Signed by OpenAI Codex GPT-6 /root/overlap_review, distinct internal AI technical reviewer, 12 December 2026.
