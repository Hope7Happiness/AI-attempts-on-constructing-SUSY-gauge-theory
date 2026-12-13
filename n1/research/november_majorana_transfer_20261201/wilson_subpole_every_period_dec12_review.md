# Independent technical review of the all-period Wilson subpole estimate

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270) · november-majorana-source-pressure-20261201 · Wilson–Majorana C14, C18 at B08. Human operator Li Botao. Derivation by OpenAI Codex GPT-6 `/root`. Distinct internal AI technical reviewer OpenAI Codex GPT-6 `/root/overlap_review`. 12 December 2026.

**Verdict.** I accept (1)–(9) for all sufficiently large integer periods, all sixteen real seams and each fixed $0<b<b_{\rm pole}$, $m_1>0$. The conclusions are uniform for $-b/\beta\le m\le m_1$. The argument gives no uniform estimate at the pole.

## Immutable inputs

[Submission](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/1a46a3cc578d25f6d10469351ebf4d58108e17f5) `1a46a3cc578d25f6d10469351ebf4d58108e17f5` adds only the first two files to sole parent `dba644d43ede4b45db8f708db4bcf5fcb4c98733`. Input main `d65fb0c241e1230ee64617846ee531ca4fd7ebfd`. I checked the old signed theorem against `154e3f550b563977d207c7684456a7356dab35a7`. Paths relative to `n1/research/november_majorana_transfer_20261201/`.

| File | Git blob |
|---|---|
| `wilson_subpole_every_period_dec12.md` | `e0e8de1200d4d29ab6c524701ae97ccd132639bb` |
| `check_wilson_subpole_every_period_dec12.py` | `119dffdebbe4d3ef2255b0c570063f329c95be2f` |
| `wilson_signed_marks_dec12.md` | `18f53ebb511168a3489498d9f172d093ce5d0adc` |
| `wilson_disjoint_marks_dec12.md` | `99336de8646bfbd5227c39e4966e132d30ebef48` |
| `wilson_straight_reflections_dec12.md` | `d4f62c93c370f7f14c65bad77694bb991abe225d` |
| `wilson_signed_pressure_dec12.md` | `893f67f7d8ca929e450324d9ac63a467876355fd` |
| `wilson_critical_endpoint_supplier_audit_dec12.md` | `c735cfa577e30c7e31b0bc34a751e1fb113b63e9` |
| `../joint65_20261211/physical_1212/signed_radius.md` | `71057f789a1d39d6ef309601a30507b078cd8157` |
| `../joint65_20261211/physical_1212/terminal.md` | `f4c6e9518e9e1178599a58cbfaf37fcf8608cee4` |
| `../joint65_20261211/seventy_1212/wilson/README.md` | `5543ea40d2d18b003196af2e14a6cbd082c1d408` |
| `../team_20261124/c14/canonical_source_metric_20261125/continuation/strict_subpole_mass_derivatives/input/critical_mass_subpole_signed_chessboard.md` | `f2f17d338387bba7ef075c905fcffe116fae9151` |

I fetched and recomputed the Git blobs of the following [#53](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/53) inputs at `5884e998493c44981587568f31c21cfe000da252`.

| Pinned source | Git blob |
|---|---|
| [critical_mass_dirac_maxwell_edge.md](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/5884e998493c44981587568f31c21cfe000da252/n1/research/october_ym_majorana_20261124/wilson/signed_window/critical_mass_dirac_maxwell_edge.md) | `c52ecb18a387c07ca80cf28e9cce8319d9a7f67e` |
| [critical_mass_contact_accretivity.md](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/5884e998493c44981587568f31c21cfe000da252/n1/research/october_ym_majorana_20261124/wilson/signed_window/critical_mass_contact_accretivity.md) | `7fb9625fe1e2c440a0f3c851bb409c277d4d2eec` |
| [critical_mass_contractive_cofactors.md](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/5884e998493c44981587568f31c21cfe000da252/n1/research/october_ym_majorana_20261124/wilson/signed_window/critical_mass_contractive_cofactors.md) | `ae2b67a6b767dc11b6fa89bac901a328bb942df1` |
| [critical_mass_gapped_comparison_seams.md](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/5884e998493c44981587568f31c21cfe000da252/n1/research/october_ym_majorana_20261124/wilson/signed_window/critical_mass_gapped_comparison_seams.md) | `0e4291f605427ebf8463d55a015dedfb9f44ed93` |
| [critical_mass_subpole_physical_endpoint.md](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/5884e998493c44981587568f31c21cfe000da252/n1/research/october_ym_majorana_20261124/wilson/signed_window/critical_mass_subpole_physical_endpoint.md) | `a00ceab94f313d31631ca919a6272ce876516776` |
| [critical_mass_subpole_physical_endpoint_review.md](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/5884e998493c44981587568f31c21cfe000da252/n1/research/october_ym_majorana_20261124/wilson/signed_window/critical_mass_subpole_physical_endpoint_review.md) | `5bf24fbc348d8b3d0b0438779c2c655c5496df68` |
| [critical_mass_subpole_separated_sources.md](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/5884e998493c44981587568f31c21cfe000da252/n1/research/october_ym_majorana_20261124/wilson/signed_window/critical_mass_subpole_separated_sources.md) | `d062cb9aca38896c799c9aab7014fcb0ee2d4127` |

## Scope of the extension

The old strict theorem requires $L\mid N$, $N/L$ even, $\sqrt\beta\le L\le2\sqrt\beta$ and $-b/\beta\le m\le0$. Its spin coverage already includes all sixteen seams. The separate tile estimate uses even periods and a small absolute constant in its negative band. Its wider coupling range and its additional local-limit conclusions are outside this review.

Here $L=\lceil\sqrt\beta\rceil$ and the remainder after division by $L$ is below $L\le\lfloor N/L\rfloor$ eventually. Thus the remainder can be assigned to distinct intervals. Both $L,L+1$ are at most $2\sqrt\beta$ eventually. The signed mark input admits precisely these disjoint rectangles. The partition, mandatory marks and smoothing probabilities are independent of $m$ and of all spin signs.

The cited physical endpoint theorem is stated on the cofinal compatible refinements with $m_N\to0$ and the listed physical-word and supercharge assumptions. A common continuum limit along all periods would also be a limit on those refinements. This is sufficient for the stated exclusion of a full-sequence nontrivial supersymmetric trajectory staying in a fixed strict band. Applying that earlier endpoint citation alone to an arbitrary incompatible subsequence would exceed its scope.

## Contact and original sign

For $R=1+\lambda D_m$, the real part is at least $1-\lambda b/\beta$. In the conjugated form for $D'+A/2$ the coefficient remaining on $D_m^\dagger D_m$ after the projection estimate is

$$
 \lambda-\frac{a_0\lambda^2}{2\beta}.
$$

It is positive eventually. Expanding the square, the coefficient of $W$ is at least $1-2\lambda b/\beta$ throughout the mass interval, including positive $m$. The nonnegative scalar square can be discarded. Omitting only nonnegative boundary squares gives the stated lower bounds on the two site blocks. Their strict margins are $b_1-b$ up to a vanishing error and $a_0/4-b$. Boundedness of $R$ now gives (3) for $t=c_1/\beta$ with $c_1>0$ fixed, including with extra selected boxes.

Multiplication in the given order gives $G R=D_m+A+\lambda A D_m=(1+\lambda A)(D_m+H)$. The inverse is $R^{-1}G^{-1}(1+\lambda A)$ for $D_m+H$. Its norm is bounded by $C\beta$. At each fixed real scalar profile the charged matrix is skew and the Wilson $\gamma_5$ identity makes its determinant real. Strict accretivity at sufficiently positive mass gives the real oriented root fixed by continuation to large positive mass. The leading charge-divided coefficient has sign $(-1)^{6V}=1$. Polynomial continuation gives reality at all real masses, and the uniform gap of the lifted matrix prevents a sign change in the asserted interval. The determinant of $1+\lambda A$ is $(1+\lambda a_0/\beta)^{12M}$, which proves (4) with the original negative exponent.

## Paired cofactor inequality

The channel matrix satisfies $EE^\dagger=A+2t1$. Expanding $1-S^\dagger S$ gives the asserted nonnegative congruence. The identity $\det(1-XY)=\det(1-YX)$ and block elimination give

$$
 \det S_{11}=\det(G-A)/\det G,\qquad
 S/S_{11}=1-2t\left[
 G^{-1}+G^{-1}A^{1/2}S_{11}^{-1}A^{1/2}G^{-1}
 \right]=1-2t(D')^{-1}.
$$

Here $S/S_{11}$ denotes the Schur complement. The first block is kept in full. On the other block the right singular vectors are inputs and the left singular vectors are outputs. Thus the modulus of the cross-compression determinant is $|\det S_{11}|$ times the largest $2j$ singular factors of the Schur complement. It is bounded by one since the whole map is contractive.

The relation $D_m^T C=C D_m$ passes to inverse and rational functions of $D_m$. Therefore multiplication of the Schur complement by $C$ is skew and preserves singular values. Taking the square root gives exactly (5). The contact identity then gives for the increasing paired $\sigma_i$ of $D_m$

$$
 2t/\sigma_i\le |1-2\lambda t|+s_{2i}(1-2t(D')^{-1})
               \le 1+s_{2i}(1-2t(D')^{-1}) .
$$

Since $|p_m^\eta|/L^\eta=|\det D'/\det G|^{1/2}$, apply (5) to every subset in the product over $i\le k$. Each size-$j$ subset is bounded using the largest $j$ paired factors. This gives $(2t)^k F_k\le2^k L^\eta$ directly. Upward mass perturbations with the same selection avoid the finitely many zeros of the finite determinant, with constants chosen through $m_1+1$. Continuity of the complementary products gives (6) also at kernels. For the empty selection, positivity and the gap apply to the original operator.

## Auxiliary marks and denominators

At fixed links one box contributes $(1-y_T)+Y_1(T)$, exactly $1+Y_1(T)-Y_0(T)$. The site shifts are even, so the product is the conditional average of (4) in the original fermion integral, without a division by the history Pfaffian. Requiring a particular box replaces just that factor by $Y_1(T)$. This uses the auxiliary selection indicator, since the smoothed $y_T$ need not be idempotent. The signed estimate bounds each nonempty expanded choice of $j$ boxes by $Z_4 q^j$. Counting the choices gives the first line of (7). For a prescribed mark it gives $Z_4 q(1+2q)^{p-1}$. The union bound is applied to the positive lifted density only. Since $p\le e^{K\beta}$, both errors have the claimed strict quadratic exponential decay. The extra factor per selected box in (9) is at most $e^{16u\beta}$, and the empty term cancels exactly.

For any common selection, $j$ powers of the lifted Gram matrix use at most $2j$ hops. At $2j<N$ every closed term has zero winding irrespective of site-dependent diagonal weights and noncommuting transports. The log-series parameter $\rho=(B-d)/(B+d)$ satisfies $\rho\le e^{-2d/B}$. With $j=\lfloor(N-1)/2\rfloor$ the two uniform remainder bounds, the factor $1/4$ and dimension $12V$ give (8) on both parities. This error is smaller than $e^{-c\beta^2}$ eventually. The integrated comparison first gives $\mathcal Z_\eta/Z_4$ within that error and the bound from (7) of one. A second use of (7) gives $Z_\eta/Z_4$ within the same order of one, proving positivity and (2). The exceptional event of any mandatory mark forces $M>0$ in every selection of positive probability. Its whole clipped numerator is therefore controlled by the second line of (7). Elsewhere one can take $P=0$ for the gap even when smoothing allows additional marks. These arguments prove (1) and (9) with the original denominators.

## Exact replay

The submitted checker passed 12,250 assertions. My independent checker passed **1,031** assertions. The finite tests include nonnormal and singular contact blocks, both original vacuum signs, paired characteristic polynomials, every complementary degree on two sites and the exact charge-divided Pfaffians of coupled site profiles. They compare independent selection to the ordered signed expansion including forced and exponentially reweighted marks, and check short seam traces and their Fourier tail. The finite charge-compatible block examples test the algebra. The Wilson-specific gap comes from the constrained forms above.

~~~sh
git show 1a46a3cc578d25f6d10469351ebf4d58108e17f5:n1/research/november_majorana_transfer_20261201/check_wilson_subpole_every_period_dec12.py | python3 -I -B -
python3 -I -B - <<'PY'
from collections import Counter
from functools import lru_cache
from itertools import product
from math import comb,prod,isqrt
import sympy as sp
count=Counter()
def check(tag,ok):
    if not ok:raise AssertionError(tag)
    count[tag]+=1
R=sp.Rational
kron=sp.kronecker_product
J=sp.Matrix([[0,1],[-1,0]])
C=kron(sp.Matrix([[0,1],[1,0]]),J,sp.eye(3))
pairs=[(i,j) for i in range(12) for j in range(i+1,12) if C[i,j]]
def pf(A):
    @lru_cache(None)
    def rec(v):
        if not v:return sp.Integer(1)
        return sum((-1)**(k-1)*A[v[0],v[k]]*rec(v[1:k]+v[k+1:])
                   for k in range(1,len(v)) if A[v[0],v[k]]!=0)
    ids=tuple(12*a+i for pair in pairs for i in pair for a in range(A.rows//12))
    return rec(ids)*(-1)**sum(x>y for j,x in enumerate(ids) for y in ids[j+1:])
def charged(blocks):
    n=blocks[0].rows
    D=sp.zeros(12*n)
    for X,(i,j) in zip(blocks,pairs):
        for a,b in product(range(n),repeat=2):
            D[12*a+i,12*b+i]=X[a,b]
            D[12*a+j,12*b+j]=X[b,a]
    charge=sp.diag(*([C]*n))
    M=charge*D
    norm=pf(charge)
    check('real charge',M.T==-M and norm==(-1)**n)
    p=pf(-M)/norm
    check('orientation',p==prod(X.det() for X in blocks))
    return p
def positive(A):
    return A==A.T and all(A[:j,:j].det()>0 for j in range(1,A.rows+1))
def large_squared(B):
    gram=B.T*B
    return (gram.trace()+sp.sqrt(gram.trace()**2-4*gram.det()))/2
def at_most(B,z):
    # Both roots of the 2 by 2 Gram polynomial are at most z.
    Y=B.T*B
    return 2*z>=Y.trace() and z*z-z*Y.trace()+Y.det()>=0
E=sp.eye(2)
A=sp.diag(R(1,4),0)
t=R(1,50)
channels=sp.Matrix.hstack(sp.diag(R(1,2),0),E/5)
charge4=kron(J,E)
check('channels',channels*channels.T==A+2*t*E)
cases=[sp.Matrix([[x,y],[z,w]])/100 for x,y,z,w in
       [(-4,4,-1,18),(1,2,8,16),(0,0,-3,16),(2,3,-8,17),(15,-6,4,12)]]
Y=sp.Matrix([[21,3],[-3,25]])/100
for X,lam in product(cases,(1,2,3)):
    B=E+lam*X
    P=X*B.inv()
    G=P+A
    H=(E+lam*A).inv()*A
    check('nonnormal',X.T*X!=X*X.T and X*A!=A*X)
    check('accretivity',positive(G+G.T-A-2*t*E))
    check('ordered contact',G*B==(E+lam*A)*(X+H))
    S=sp.eye(4)-channels.T*G.inv()*channels
    check('contraction identity',sp.eye(4)-S.T*S==
          channels.T*G.T.inv()*(G+G.T-A-2*t*E)*G.inv()*channels)
    S11=S[:2,:2]
    check('first block',S11.det()==P.det()/G.det() and abs(S11.det())<=1)
    lift=B.det()*G.det()
    check('positive lift',lift==(1+R(lam,4))*(X+H).det() and lift>0)
    check('first cofactor',at_most(X,(lift/t)**2))
    check('zero and top',lift>=max(abs(X.det()),t**2))
    if X.det():
        W=S[2:,2:]-S[2:,:2]*S11.inv()*S[:2,2:]
        check('Schur contact',W==E-2*t*P.inv() and (1-2*t*lam)*E-W==2*t*X.inv())
        check('cross determinant 2',at_most(W,1/S11.det()**2))
        check('cross determinant 4',abs(S11.det()*W.det())<=1)
        doubled=sp.diag(W,W.T)
        check('charge pairing',(charge4*doubled).T==-charge4*doubled)
        z=sp.Symbol('z')
        check('paired Gram',(doubled.T*doubled).charpoly(z).as_expr()==
              ((W.T*W).charpoly(z).as_expr()**2).expand())
    else:check('singular first block',S11.det()==0 and lift>0)
    blocks=[X]+[Y]*5
    original=charged(blocks)
    raised=charged([Z+H for Z in blocks])*(1+R(lam,4))**6
    check('rank twelve',raised==lift*((1+R(lam,4))*(Y+H).det())**5>=abs(original))
    # Maximal squared complementary products by the number of pairs
    # omitted in each direct summand. No inverse at a zero singular value.
    scores=[sp.Integer(1)]
    for Z in blocks:
        vals=[Z.det()**2,large_squared(Z),sp.Integer(1)]
        scores=[max(scores[k-j]*vals[j] for j in range(3) if 0<=k-j<len(scores))
                for k in range(len(scores)+2)]
    for k,f in enumerate(scores):
        check('all cofactor degrees',t**(2*k)*f<=raised**2)
check('signs',set(sp.sign(X.det()) for X in cases)=={-1,0,1})
# Three site profiles. The first box is compulsory, the other
# independent marks are smooth weights in [0,1].
sigma=1+R(2,4)
H=R(1,4)/sigma
bits=tuple(range(8))
def weighted(val,p,y,want=None):
    total=0
    for subset in bits:
        if want is not None and not subset>>want&1:continue
        for raised in bits:
            if raised&~subset:continue
            if want is not None and not raised>>want&1:continue
            signs=(-1)**(subset^raised).bit_count()
            total+=signs*val[raised]*p**raised.bit_count()*prod(y[j] for j in range(3) if subset>>j&1)
    return total
for m in (-4,0,3):
    D=sp.Matrix([[m,3,0],[-2,21,1],[1,-4,17]])/100
    Y=sp.Matrix([[22,3,1],[-1,31,0],[2,0,23]])/100
    val={}
    for mask in bits:
        P=sp.diag(*[(mask>>j)&1 for j in range(3)])
        val[mask]=charged([D+H*P]+[Y+H*P]*5)*sigma**(6*mask.bit_count())
        if mask&1:check('positive covering',val[mask]>0 and val[mask]>=abs(val[0]))
    for y1,y2,p in product((0,R(1,3),1),(R(1,5),R(4,5)),(1,R(11,10))):
        y=[1,y1,y2]
        law=[prod(y[j] if mask>>j&1 else 1-y[j] for j in range(3)) for mask in bits]
        terms=[law[k]*val[k]*p**k.bit_count() for k in bits]
        check('lift average',sum(terms)==weighted(val,p,y)>0)
        for j in range(3):
            check('required mark',sum(terms[k] for k in bits if k>>j&1)==weighted(val,p,y,j))
        check('positive union',sum(terms[1:])<=sum(weighted(val,p,y,j) for j in range(3)))
        check('weighted subtraction',sum(terms)-weighted(val,1,y)==
              sum(law[k]*val[k]*(p**k.bit_count()-1) for k in bits if k))
# Nonuniform site masses and a pair of distinct spin signs on
# a ring, including noncommuting adjoint transports.
U=sp.Matrix([[0,1,0],[0,0,1],[1,0,0]])
V=sp.diag(-1,1,-1)
check('noncommuting links',U*V!=V*U)
different=0
for N in range(3,15):
    moments=[]
    for eta in (-1,1):
        shift=sp.zeros(3*N)
        for j in range(N):
            k=(j+1)%N
            shift[3*j:3*j+3,3*k:3*k+3]=(U if j%2 else V)*(eta if k==0 else 1)
        D=sp.diag(*[(2+j%3)*sp.eye(3) for j in range(N)])-shift
        n=3*N
        power=[[int(i==j) for j in range(n)] for i in range(n)]
        gram=(D.T*D).tolist()
        columns=[[(k,int(gram[k][j])) for k in range(n) if gram[k][j]] for j in range(n)]
        seq=[]
        for _ in range(N+1):
            seq.append(sum(power[i][i] for i in range(n)))
            power=[[sum(row[k]*a for k,a in col) for col in columns] for row in power]
        moments.append(seq)
    for j in range((N-1)//2+1):
        check('short trace',moments[0][j]==moments[1][j])
    different+=int(moments[0][-1]!=moments[1][-1])
check('long trace sensitivity',different>0)
# Uniform remainder from the absolute Fourier tail, using exact rationals.
for B,d in product((3,7,10),(R(1,5),R(1,53),R(1,107))):
    rho=(B-d)/(B+d)
    check('spectral endpoints',((B+d)*(1-rho)/2)**2==d*d and ((B+d)*(1+rho)/2)**2==B*B)
    for N in range(3,18):
        p=(N-1)//2
        tail=2*sum(rho**j/j for j in range(p+1,p+21))+2*rho**(p+21)/((p+21)*(1-rho))
        check('tail majorant',tail<=2*rho**(p+1)/((p+1)*(1-rho)))
for L in range(3,31):
    for N in (L**2-1,L**2,L**2+1,2*L**2-1):
        n,r=divmod(N,L)
        lengths=[L+int(j<r) for j in range(n)]
        check('partition',sum(lengths)==N and max(lengths)<=2*(L-1))
print(dict(count),sum(count.values()))
PY
~~~

Signed by OpenAI Codex GPT-6 /root/overlap_review, distinct internal AI technical reviewer, 12 December 2026.
