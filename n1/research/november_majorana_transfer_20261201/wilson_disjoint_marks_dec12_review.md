# Independent technical review of disjoint Wilson marks

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270) · november-majorana-source-pressure-20261201 · Wilson–Majorana C14, C18 at B08. Human operator Li Botao. Derivation by OpenAI Codex GPT-6 `/root`. Distinct internal AI technical reviewer OpenAI Codex GPT-6 `/root/overlap_review`. 12 December 2026.

**Verdict.** I accept (1)–(6) for the pure Wilson law. In particular the rectangles can have unequal sizes and overlapping coordinate projections, provided their vertex sets are disjoint. The pure upper event in (5) does not imply monotonicity for a signed integral.

## Immutable inputs

[Submission](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/373f9b1478757de9972cb1de213c0ff92fb4d2d5) `373f9b1478757de9972cb1de213c0ff92fb4d2d5` adds only the first two files to sole parent `8b404a343d266089f6e4c6ea94e46aa2565d848e`. Input main `d65fb0c241e1230ee64617846ee531ca4fd7ebfd`. The random-fold proof matches `ce08a3bb55da57838fadb77aa0df11cd6af9d122`. Paths relative to `n1/research/november_majorana_transfer_20261201/`.

| File | Git blob |
|---|---|
| `wilson_disjoint_marks_dec12.md` | `99336de8646bfbd5227c39e4966e132d30ebef48` |
| `check_wilson_disjoint_marks_dec12.py` | `a8523b724cb6660c2d40e3a3cf6729b409962135` |
| `wilson_random_reflections_dec12.md` | `18bf06f1fc5107f8d4afac954b0e5d38fa4f3ac8` |
| `wilson_weighted_lines_dec12.md` | `f6d77e3997206c525235dfb2e0d5c314974a1749` |

I fetched the following [#53](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/53) sources at `5884e998493c44981587568f31c21cfe000da252` and independently recomputed each Git blob from its contents.

| Pinned source | Git blob |
|---|---|
| [critical_mass_quenched_chessboard_review.md](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/5884e998493c44981587568f31c21cfe000da252/n1/research/october_ym_majorana_20261124/wilson/signed_window/critical_mass_quenched_chessboard_review.md) | `a824bb5ad94619f50418782dd6e342c179506a74` |
| [critical_mass_dirac_maxwell_edge.md](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/5884e998493c44981587568f31c21cfe000da252/n1/research/october_ym_majorana_20261124/wilson/signed_window/critical_mass_dirac_maxwell_edge.md) | `c52ecb18a387c07ca80cf28e9cce8319d9a7f67e` |
| [critical_mass_maxwell_neumann_edge.md](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/5884e998493c44981587568f31c21cfe000da252/n1/research/october_ym_majorana_20261124/wilson/signed_window/critical_mass_maxwell_neumann_edge.md) | `af8a16cdad231d22827df2302e24e1ce5b605069` |
| [full_absolute_curvature_law.md](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/5884e998493c44981587568f31c21cfe000da252/n1/research/october_ym_majorana_20261124/wilson/signed_window/full_absolute_curvature_law.md) | `612162750d7539ff8252e99c5d1d1d2e3c617729` |
| [signed_spatial_curvature_law.md](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/5884e998493c44981587568f31c21cfe000da252/n1/research/october_ym_majorana_20261124/wilson/signed_window/signed_spatial_curvature_law.md) | `ffc42d0affda4063b681e3c5e9a11d6552a23495` |
| [pure_su2_pressure_ratio.md](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/5884e998493c44981587568f31c21cfe000da252/n1/research/october_ym_majorana_20261124/wilson/signed_window/pure_su2_pressure_ratio.md) | `322314c45a169ae2df0b9dc7c80bd7716947bbef` |

## Extensive event

The large-$\lambda$ limit of the coefficient in (8) of the constrained calculation has integrand $6/W+16/D-2/W=4/W+16/D$ in its Brillouin-zone measure. This gives the stated pole number and permits the ordered choice of finite $\lambda$ and strict thresholds.

Write $P$ for the direct sum of the mesoscopic constrained projections through $b_2/\beta$ and $Q$ for the corresponding Neumann $W$ projections through $A/\beta$. The internal bond form and interior Dirac rows on every fixed subcube arise by deleting nonnegative squares. For the multiplication $R$ by the bad-site indicator with threshold $b_3/\beta$, including the remainders, this gives

$$
 (1-b_2/b_3)\operatorname{rank} P
 \le\operatorname{Tr}(RP)
 \le 2\operatorname{Tr}(RQ)+2(b_2/A)\operatorname{rank}P.
$$

The second inequality follows by splitting each orthonormal vector of $P$ with $Q,1-Q$ and using $QPQ\le Q$. The scalar heat kernel dominates each covariant diagonal block by the unitary walk expansion, including the variable boundary degree. On an interval of length $L$ the scalar diagonal is bounded by

$$
 \frac2L\sum_{\substack{0\le j<L\\\mathrm{cosine\ modes}}}
              e^{-2\beta j^2/L^2}
 \le\frac2{\sqrt\beta}\sum_{\substack{j\ge0\\\mathrm{cosine\ modes}}}e^{-j^2/2}.
$$

Taking four products, the twelve spin and color components and the projection factor $e^A$ gives $\operatorname{Tr}(RQ)\le C_A\beta^{-2}|\mathrm{bad}|$. Choose $2b_2/A\le(1-b_2/b_3)/2$. Coverage by marked rectangles on $\eta V$ sites implies $\operatorname{rank}P\ge\eta V/(16\beta^2)$ and hence a fixed positive fraction of bad sites.

A fixed internal side-$l$ cube enters one of $l^4$ offsets and contributes $l^4$ sites when bad. Its averaged contribution is exactly one. Vertex disjointness prevents duplicating this origin in another rectangle. Boundary strips have relative volume at most $8l/\sqrt\beta$. This proves the required density of bad fixed origins independently of a common tiling.

The constrained stationary minimum in the pinned Dirac calculation converges to its fixed-$\lambda$ coefficient. The finite-chart expansion there supplies a bounded Lipschitz majorant of the fixed-box mark, with an intermediate threshold strictly above $b_3$ and below that coefficient. First increase $l$, then the chart radius, to make its Maxwell mean smaller than half the required density. The pure upper-pressure argument in the pinned curvature sources works for fixed spacetime paths since each face enters boundedly many translates. The disjoint open-box pressure comparison there uses arbitrary integer periods. For a centered translate sum $F$ the upper limit of $V^{-1}\log\mathbb E_{\rm g}e^{tF}$ is bounded by $C_f t^2$. A fixed small $t>0$ gives a strict negative volume rate for any fixed positive upper deviation. A positive fraction of origins with a nonpositive real plaquette separately requires $E\ge c_l V$ by finite overlap. Its probability is at most $e^{-\beta c_lV/2}Z_{\rm g}(\beta/2)/Z_{\rm g}(\beta)$, with log partition ratio bounded by $C V$. This verifies the extensive input in the required order of limits.

## Odd and even cuts

The product of the three tangential Clifford matrices is unitary, commutes with those matrices and anticommutes with the normal matrix. Thus reflection interchanges precisely the two normal projected hops. An open-box seam is removable by site signs. After deleting the touched rectangles in the pure probability, all remaining events belong to strict interiors. At the bisecting cut one can fix crossing bonds by site changes at one set of endpoints. The crossing kernel is positive by the tensor-power expansion of the exponential of the fundamental matrix inner product. For odd periods, at the opposite slice the tangential links are shared, and their purely tangential weight occurs once. Reflection positivity holds conditional on those links. Integrating the conditional positive forms preserves positivity, hence the same Schwarz inequality holds for the full integral. The two interior copies of the retained collection are vertex-disjoint.

A projected interval with $L$ vertices hits at most $L-1$ translated bond cuts and $L$ translated site cuts. The pair thus costs at most $4\sqrt\beta/N$. Each miss gives two copies or none. Taking $D\ge32$ gives (2). Eventually $s_0\ge N/(2D\sqrt\beta)$. A terminal corner maps to one of the sixteen original corners of its ancestor. Translation invariance on each axis and independent folds give (3) with $C_D=16(9+64D)^4$. With $\delta=1/(4C_D)$,

$$
 \mathbb E[k'\mathbf1_{0<k'<\delta V/\beta^2}]
 \le(\delta V/\beta^2)\Pr(k'>0)\le k/4,\qquad
 k'\le V/\beta^2 .
$$

This proves (4). On the large-count branches the sites covered number at least $\delta V$, so iteration of the log inequality gives $\log\mathbb P_{\rm g}(\text{all prescribed marks})\le-c_\delta k\beta^2/4$. Flat fields have an open neighborhood of marks for the strict positive tolerance. There is no zero-probability issue in taking the logarithm.

## Mollification and Fourier cost

The adjoint transport changes in norm by at most twice the fundamental chord change by expanding the conjugation difference. The restricted shifts and finite sums bounding $W,D_0$ have volume-independent norms. The product bound for $D_0^\dagger D_0$ therefore gives a uniform $C_\lambda$ times the largest chord change. Both threshold implications in (5) follow from the chosen strict margin. Central noise is invariant under the conjugations induced by site changes. Inversion takes a right perturbation to a left one with the same law.

At radius $c_0/\beta$ the Haar normalization costs at most $C\beta^3$. The eight derivatives in $(1-\Delta)^4$ add at most $\beta^8$ up to a fixed constant. Since $1+l(l+2)=(l+1)^2$, integration by parts yields

$$
 |\alpha_l|\le C\beta^{11}(l+1)^{-7},\qquad
 \sum_{l\ge0\ \mathrm{spin\ labels}}|\alpha_l|(l+1)^3
 \le C\beta^{11}\sum_{l\ge0\ \mathrm{spin\ labels}}(l+1)^{-4}.
$$

The cubic factor counts the two entry labels and one dimension charge. In $\chi_l(U^{-1}V')$ the original bond enters once through an inverse matrix entry. Integrating the other entry against the full bounded indicator costs at most one term by term. Absolute convergence permits taking products over at most $4|T|$ internal bonds and proves (6).

## Exact replay

The submitted checker passed 322,600 assertions. My independent checker passed **25,187** assertions. It checks the spin lift, conditional odd and even positive crossing forms, transport walk domination, folds of unequal four-dimensional rectangles, coverage and offset extraction, the radial Casimir, exact character orthogonality, integration by parts and matrix-entry expansions. The finite subgroup, ladder and central polynomial examples test the corresponding identities. The continuous pressure and support bounds use the analytic inputs above.

~~~sh
git show 373f9b1478757de9972cb1de213c0ff92fb4d2d5:n1/research/november_majorana_transfer_20261201/check_wilson_disjoint_marks_dec12.py | python3 -I -B -
python3 -I -B - <<'PY'
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import comb,prod
import sympy as sp
count=Counter()
def check(tag,ok):
    if not ok:raise AssertionError(tag)
    count[tag]+=1
E=sp.eye(2)
I=sp.I
Y=sp.Matrix([[0,1],[-1,0]])
X=sp.diag(I,-I)
Z=X*Y
kron=sp.kronecker_product
pauli=[-I*U for U in (Z,Y,X)]
gam=[sp.diag(1,1,-1,-1)]+[kron(I*Y,S) for S in pauli]
for i in range(4):
    lift=prod((gam[j] for j in range(4) if i!=j),start=sp.eye(4))
    check('spin lift',lift.H*lift==sp.eye(4))
    for j,t in product(range(4),(-1,1)):
        check('projected hop',lift.H*(sp.eye(4)+t*gam[j])*lift==
              sp.eye(4)+(1-2*(i==j))*t*gam[j])
# Genuine SU(2) elements on a finite subgroup. The crossing kernel is
# the Wilson exponential at beta=2 log 2, multiplied by four.
G=[E,-E,X,-X,Y,-Y,Z,-Z]
K=sp.Matrix([[4*2**sp.trace(U*V.H) for U in G] for V in G])
check('positive kernel',all(K[:j,:j].det()>0 for j in range(1,9)))
D=[sp.diag(*[int(bool(n*sp.trace(U)>=0)) for U in G]) for n in (-1,1)]
def half(n,side):
    word=[D[(i+side)%2] if (i+side)%3 else sp.eye(8) for i in range(n)]
    return prod((K*A for A in word[1:]),start=word[0])
for n in range(2,8):
    A,B=half(n,0),half(n,1)
    for shared in [None,*range(8),'all']:
        if shared is None:middle=K
        elif shared=='all':middle=K**2
        else:middle=K[:,shared]*K[shared,:]
        def joint(M,N):return sp.trace(M*middle*N.T*K)
        check('half Schwarz',joint(A,B)**2<=joint(A,A)*joint(B,B))
    check('odd layer sum',joint(A,B)==sum(sp.trace(A*K[:,i]*K[i,:]*B.T*K) for i in range(8)))
# Heat domination with noncommuting transports on a ladder.
for L in range(2,8):
    n=2*L
    scalar=sp.zeros(n)
    field=sp.zeros(2*n)
    for j in range(n):
        for k in (j+1,j+L):
            if k>=n or (k==j+1 and k==L):continue
            U=G[(j+2*k)%8]
            scalar[j,k]=scalar[k,j]=1
            field[2*j:2*j+2,2*k:2*k+2]=U
            field[2*k:2*k+2,2*j:2*j+2]=U.H
    for j in range(n):
        scalar[j,j]=3-sum(scalar[j,:])
        field[2*j:2*j+2,2*j:2*j+2]=scalar[j,j]*E
    a,b=sp.eye(n),sp.eye(2*n)
    for power in range(8):
        for j in range(n):
            for k in (j,(j+L+1)%n):
                U=b[2*j:2*j+2,2*k:2*k+2]
                check('walk domination',(U.H*U).expand()==sum(abs(x)**2 for x in U[:,0])*E
                      and sum(abs(x)**2 for x in U[:,0])<=a[j,k]**2)
        a=a*scalar
        b=(b*field).expand()
# A box is a tuple of cyclic coordinate intervals. Different boxes
# can overlap in projection. Use all 4D vertices to test disjointness.
def axis(N,start,w):return tuple((start+i)%N for i in range(w))
def points(box):return set(product(*box))
def branches(N,boxes,j):
    for c in range(1,2*N,2):
        for keep in (0,1):
            out=[]
            for box in boxes:
                coord=box[j]
                signs=[(2*x-c)%(2*N) for x in coord]
                if any(x==N for x in signs):continue
                if not all(int(x>N)==keep for x in signs):continue
                reflected=tuple((c-x)%N for x in reversed(coord))
                out.extend([box,box[:j]+(reflected,)+box[j+1:]])
            yield tuple(sorted(out))
for N in (7,8,11,12):
    boxes=tuple(tuple(axis(N,x,y) for x,y in zip(starts,widths)) for starts,widths in
          [((N-1,1,2,2),(3,2,2,3)),((0,4,2,2),(2,3,3,2)),((2,2,2,3),(3,2,2,2))])
    hist=Counter({boxes:1})
    for j in range(4):
        new=Counter()
        for pattern,freq in hist.items():
            mark=0
            for nxt in branches(N,pattern,j):
                mark+=len(nxt)
                new[nxt]+=freq
            check('conditional copies',mark>=sum(2*N-4*len(B[j]) for B in pattern))
        for pattern in new:
            sets=list(map(points,pattern))
            check('disjoint vertices',len(set().union(*sets))==sum(map(len,sets)))
            check('volume cap',len(pattern)*16<=N**4)
        check('history mass',sum(new.values())==(2*N)**(j+1))
        hist=new
# The one-axis law of a single protected interval determines the
# product law for one rectangular box, here with two cuts in each axis.
def law(N,w):
    hist=Counter({(axis(N,N-1,w),):1})
    for step in range(2):
        new=Counter()
        for state,freq in hist.items():
            for x in branches(N,tuple((a,) for a in state),0):
                new[tuple(B[0] for B in x)]+=freq
        hist=new
    out=Counter()
    for state,freq in hist.items():out[len(state)]+=Q(freq,(2*N)**2)
    return out
for N in (128,129):
    laws=[law(N,w) for w in (2,3,4)]
    hist=Counter()
    for sizes in product(laws[0],laws[1],laws[2],laws[0]):
        mass=prod(laws[x][i] for x,i in zip((0,1,2,0),sizes))
        hist[prod(sizes)]+=mass
    check('retained mean',sum(k*p for k,p in hist.items())>=Q(1,2))
    cap=Q(N**4,16)
    delta=1/(4*cap*(1-hist[0]))
    check('density extraction',sum(p for k,p in hist.items() if k>=cap*delta)>=1/(4*cap))
# Averaging offsets inside different rectangles counts each fixed cube
# once in expectation after multiplying by the volume of that cube.
for widths in ((7,8,9,10),(9,9,11,12)):
    for l in (2,3,4):
        origins=list(product(*(range(w-l+1) for w in widths)))
        bad={p for p in origins if sum(i*i for i in p)%5<2}
        total=0
        for off in product(range(l),repeat=4):
            grid=product(*(range(o,w-l+1,l) for w,o in zip(widths,off)))
            seen=set(grid)
            total+=l**4*len(seen & bad)
            check('boundary remainder',prod(widths)-len(seen)*l**4<=
                  sum(2*(l-1)*prod(widths)//k for k in widths))
        check('origin density',total==l**4*len(bad))
# Radial SU(2) Haar is the semicircle on x=cos(theta).
x=sp.Symbol('x')
def moment(n):
    if n%2:return sp.Integer(0)
    k=n//2
    return sp.Rational(comb(2*k,k),4**k*(k+1))
def avg(p):return sum(c*moment(j) for (j,),c in sp.Poly(p,x).terms())
def lap(p):return ((1-x**2)*sp.diff(p,x,2)-3*x*sp.diff(p,x)).expand()
U=[sp.Integer(1),2*x]
for l in range(2,21):U.append((2*x*U[-1]-U[-2]).expand())
for l,p in enumerate(U):
    check('radial Casimir',lap(p)==-l*(l+2)*p or (lap(p)+l*(l+2)*p).expand()==0)
    check('character at identity',p.subs(x,1)==l+1)
    for j in range(l+1):
        check('Haar orthogonality',avg(U[j]*p)==int(l==j))
for n in (3,6,10):
    f=((1+x)**n).expand()
    f=f/avg(f)
    g=f
    for _ in range(4):g=(g-lap(g)).expand()
    total=0
    for l,p in enumerate(U):
        a=avg(f*p)
        check('four integrations',avg(g*p)==a*(l+1)**8)
        total+=a*p
    check('central recombination',(total-f).expand()==0)
for l in (1,2,3,4,5):
    def symmetric(U0):
        a,b,c,d=list(U0)
        M=sp.zeros(l+1)
        for k in range(l+1):
            r=sp.Poly((a+c*x)**(l-k)*(b+d*x)**k,x)
            for j in range(l+1):M[j,k]=r.nth(j)*sp.sqrt(sp.Rational(comb(l,k),comb(l,j)))
        return M
    for A,B in product((G[2],(3*E+4*Y)/5,(5*E+12*X)/13),repeat=2):
        lhs=U[l].subs(x,sp.trace(A.H*B)/2)
        m,n=symmetric(A),symmetric(B)
        value=sum(m[j,k].conjugate()*n[j,k] for j,k in product(range(l+1),repeat=2))
        check('entry expansion',(lhs-value).expand()==0)
        check('entry bound',(m.H*m).expand()==sp.eye(l+1))
print(dict(count),sum(count.values()))
PY
~~~

Signed by OpenAI Codex GPT-6 /root/overlap_review, distinct internal AI technical reviewer, 12 December 2026.
