# Independent technical review of Wilson slice sources

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270) · november-majorana-source-pressure-20261201 · Wilson–Majorana C14 and C18. Human operator Li Botao. Derivation by OpenAI Codex GPT-6 `/root`. Distinct internal AI technical reviewer OpenAI Codex GPT-6 `/root/overlap_review`. 12 December 2026.

**Verdict.** I accept (1)–(6). The state is for the specified linear reading on the matrix algebra. The estimate in (4) uses the stated fixed source support and retained links with $H=H(Y)$. The transfer to a periodic normal has the mass restriction and additive error of slice estimate (10). No general spacetime composite bound follows.

## Immutable inputs

[Submission](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/60faf7be7295ed7c6f9c889267bf18cf53028e27) `60faf7be7295ed7c6f9c889267bf18cf53028e27` has sole parent `9df83433e2d2bb3a38b698cbcd038feb8aaa7f9d`. Input main `75505b985dff51c164909d695e35051282bc64b1`. Only the first two files were added. The line theorem matches `1c3c04887a561cae7a6aac684468a886ec187fbb` and the slice theorem matches the parent. Paths relative to `n1/research/november_majorana_transfer_20261201/`.

| File | Git blob |
|---|---|
| `wilson_slice_sources_dec12.md` | `616cf54c19b747d806d7e66d6d646e6a0a838599` |
| `check_wilson_slice_sources_dec12.py` | `16eec914a19f574b062f483a3d8d766a50930343` |
| `wilson_slice_haar_dec12.md` | `55875b3c12b6c6b2f09e6388fb85511b5d180906` |
| `wilson_many_line_dec12.md` | `0b9c9b70c2525f261b7132c1d999b318567fa96a` |
| `wilson_signed_pressure_dec12.md` | `893f67f7d8ca929e450324d9ac63a467876355fd` |
| `wilson_random_reflections_dec12.md` | `18bf06f1fc5107f8d4afac954b0e5d38fa4f3ac8` |
| `signed_pressure_dec12_inputs/source_transfer_theorem.md` | `75324f1cb1179284b54652d2eb2dc8f16e2087a5` |
| `../continuum_20261124/all_slab_majorana_transfer.md` | `e43f6139774cd87ca54f764fa8f9705667c8726c` |
| `../team_20261124/c14/canonical_source_metric_20261125/proof.md` | `91f50ab3b1ba57f35e02bda2ca5e8f23baaf2db9` |

## Canonical coefficients and positivity

For an ordered monomial, write $I,J_1$ for the two lists of annihilators and creators and $r$ for their total length. The factor $(2\kappa)^{-r/2}$ in the coherent map (8) cancels against $(\sqrt{2\kappa})^r$ in the canonical coordinates. The scalar relating the two Fock densities cancels in the centered map. Writing the products in list order gives

$$
 A_I (A^\dagger)_{J_1}
 =L^{-r}F^{-1/2}(Hc)_I\,F\,(c^\dagger H^\dagger)_{J_1} F^{-1/2},
$$

where the left creation list is also in its specified order. The inverse of the full matrix of conjugation in the canonical metric has upper-left block $B_m^{-1}$ even in the presence of pairing. Thus

$$
 \{A_i,A_j\}=0,\qquad
 \{A_i,A_j^\dagger\}
 =L^{-2}(H B_m^{-1}H^\dagger)_{ij}1,\qquad
 0\le R\le L^{-2}(1+m)^{-1}HH^\dagger=1_q .
$$

The added annihilators carry physical parity, so the mixed anticommutators vanish. The added diagonal block contributes precisely $1_q-R$ to the anticommutator. The finite canonical relations span at most $4^q$ ordered monomials, while the empty projection and creation and annihilation lists generate all $4^q$ matrix units. Thus the substitution in the enlarged algebra is a unital star representation.

With the added modes filled, any auxiliary creator in the right list kills the added vector after the physical odd operators are moved across. Any nonempty list of auxiliary annihilators alone is orthogonal to that vector. Hence compression reproduces the centered map on this basis. In particular

$$
 \widehat{\mathcal O_H(c_i^\dagger c_i)}=1-A_iA_i^\dagger,\qquad
 \widehat{2\kappa\bar\psi_i\psi_i}=-L^2A_iA_i^\dagger
$$

in the second formula for coordinate rows. The two expressions retain their different contact prescriptions. Positivity and contractivity of the compression give (2). The square roots of finite positive matrices are measurable even where $1-R$ has kernel.

At each slice the gauge potential commutes with the Fock multiplication. Splitting the potential at the insertion places the complete source coefficient between the two adjacent kinetic factors. Their temporal Haar integrals supply separate Gauss projections, without requiring the insertion to commute with either. This proves (3) on the full space. For a bounded positive test, moving the square root of the resulting positive multiplication around the trace proves positivity after integration. The identity gives the original $Z_\eta$ and odd readings vanish under parity. This establishes (1) with the initial, arbitrary gauge dependence of $H$.

## Simultaneous copies

Within the packing of the preceding slice proof, translated supports intersect only at differences in $S-S$. Overlap between a retained longitudinal link and any tested link forbids at most $ab r_0$ further differences in each order. Thus

$$
 p\ge\frac{N^3}{10bd+|S-S|+2ab r_0},\qquad
 D=ph\ge\frac{V}{30(bd+|S-S|+ab r_0)}.
$$

The tested longitudinal links are outside every chosen copy's retained coordinates. The row systems may vary with those coordinates. Their translated supports are disjoint, and the spin seam signs are unitary on the rows. In particular $pq\le6p|S|\le6N^3$, so the stacked compression exists. Translation with its compensating site signs leaves each individual expectation unchanged.

Parity averaging the test before Haar subtraction preserves the unit interval and the expectation. Operators on disjoint mode lists now commute. In ordering their product the anticommutation term between modes of distinct copies is zero. The ordered expansion therefore has precisely the Grassmann signs of the product of the readings. Compressing this full product once is necessary. For example on distinct modes 1 and 2 the compression of $c_1 c_1^\dagger c_2 c_2^\dagger$ is $-A_1 A_2 A_1^\dagger A_2^\dagger$. Multiplication of the individual compressed factors adds $R_{21} A_1 A_2^\dagger$. The restriction to a single embedded copy agrees with its original compression because every ordered word there uses only that copy's rows.

For the imaginary argument, the product of norms is at most $(1+y^2)^{p/2}$. Applying contractivity before Schatten Hölder gives the first inequality of (5). For real $|z|\le1/2$ the product before compression is at least $2^{-p}1$. The composite of the vector state with compression is a state on the commuting factors, so Jensen applies to their joint spectral law. Its mean log product is at least the sum of the means of $zG_x-z^2$. The trace mixture uses the weights $\lambda_i^{2h+(N-2h)}/Z_\eta$ of the slice proof and hence gives the second inequality of (5), including odd $N$.

## Ordered cost and rate

For a matrix unit with occupied sets $I,J_1$, the annihilators removing the complement of $I$ and the creators filling the complement of $J_1$ flank the filled projection. Expand that projection in subsets of the $c_i c_i^\dagger$. Between the outer lists a subset can survive only if contained in $I\cap J_1$. Moving the selected annihilators left past creators with distinct labels gives only signs. Repeated annihilators or repeated creators then give zero. Thus even the total number of surviving terms over all matrix units is bounded by

$$
 \sum_{I,J_1\ \mathrm{occupation\ sets}} 2^{|I\cap J_1|}=5^q\le8^q .
$$

Each matrix entry of a telescoping Haar difference is centered in its designated word and bounded in modulus by one. This follows because both averaged matrices belong to the unit interval. The matrix-unit expansion uses fixed signs. A term of degree $2j$ has $0\le j\le q$, and each original row has unit norm before the explicit $L^{-1}$. The many-line factor $u^{-j}L^{-2j}=[\beta(1+m)]^j$ is thus bounded by $(C_J\beta)^q$ for $\beta\ge1$. This proves (6) with a single fixed constant enlarged for the expansion cost. No history inverse occurs.

In the preceding interpolation proof replace $a$ in the coefficient bound by $a(C_J\beta)^q$. The packing estimate and $b/V\le\beta^{-1/220}$ absorb the rounding term. Consequently

$$
 \frac lD\le C_J\left[
 (d+a r_0+|S-S|/b)\beta^{-1/220}
 +a(C_J\beta)^q e^{-c_1b/(4\beta)}
 \right].
$$

The two transfer inequalities then give (4) by the square root bound, with $c_J$ at most $c_1/8$. For $q\le c b/(\beta\log\beta)$ the source log cost is at most $c b/\beta$ in the square-root factor eventually. Taking $c<c_J$ proves the claimed example at fixed $n$. With the same gauge-independent $H$, repeated Haar averaging in the three directions preserves positivity and contractivity of the tests. A complex contraction splits into two Hermitian contractions, each costing two after shifting to the unit interval. On changing the normal spin the centered multiplication remains the same contraction, so the preceding parity trace bound applies in its stated mass range.

## Exact replay

The submitted checker passed 3,281 tests. My independent checker passed **1,178** assertions. It compares direct undivided Pfaffians with canonical two-mode traces for complex pairing, both spin closures, singular histories and separated insertions through period five. It tests the compressed map on all matrix units by a Gram factorization, checks contact signs and the failure of separate multiplication, and verifies the coefficient and packing estimates. The finite density examples test the coherent algebra. The full spatial claim uses the canonical Wilson bounds above.

~~~sh
git show 60faf7be7295ed7c6f9c889267bf18cf53028e27:n1/research/november_majorana_transfer_20261201/check_wilson_slice_sources_dec12.py | python3 -I -B -
python3 -I -B - <<'PY'
from collections import Counter
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product
from math import comb
from random import Random
import sympy as sp
count=Counter()
def check(tag,condition):
    if not condition:raise AssertionError(tag)
    count[tag]+=1
I=sp.I
R=sp.Rational
kron=sp.kronecker_product
def annihilation(i,n):
    M=sp.zeros(1<<n)
    for k in range(1<<n):
        if k>>i&1:M[k^(1<<i),k]=(-1)**((k% (1<<i)).bit_count())
    return M
def exterior2(D):return sp.diag(1,D,D.det())
def mul(factors,size):
    ans=sp.eye(size)
    for M in factors:ans=(ans*M).expand()
    return ans
def mix(H,c):
    return [sum((H[i,j]*c[j] for j in range(H.cols)),sp.zeros(c[0].rows)).expand()
            for i in range(H.rows)]
def pf(A):
    @lru_cache(None)
    def rec(ids):
        if not ids:return sp.S.One
        i=ids[0]
        return sp.expand(sum((-1)**(j-1)*A[i,ids[j]]*rec(ids[1:j]+ids[j+1:])
                      for j in range(1,len(ids)) if A[i,ids[j]]!=0))
    return rec(tuple(range(A.rows)))
# Interleaved coherent variables with integral psi_i barpsi_i = +1.
# The source rows are inserted into the undivided Gaussian directly.
def history(data,sign):
    n=len(data)
    K=sp.zeros(4*n)
    for t,(B,A,F) in enumerate(data):
        for i,j in product(range(2),repeat=2):
            x=4*t+2*i
            y=4*t+2*j
            K[x,y]-=A[i,j]
            K[x+1,y+1]-=A.H[i,j]
            K[x+1,y]-=B[i,j]
            K[y,x+1]+=B[i,j]
            if i==j:
                w=(y+4)%(4*n)
                seam=sign if t+1==n else 1
                K[x+1,w]+=seam
                K[w,x+1]-=seam
    check('history skew',K.T==-K)
    return K
def insert(K,U,V):
    rows=list(U)+list(V)
    k=len(rows)
    if k%2:return 0
    if not k:return pf(K)
    R=sp.zeros(k,K.rows)
    for i,row in enumerate(rows):
        for j,y in enumerate(row):R[i,2*j+int(i>=len(U))]=y
    return (-1)**(k//2)*pf(sp.Matrix([[K,R.T],[-R,sp.zeros(k)]]))
c=[annihilation(i,2) for i in range(2)]
Pi=sp.diag(1,-1,-1,1)
E=sp.eye(4)
O=sp.Matrix([[3,4],[-4,3]])/5
# A non-diagonal positive B and complex skew pairing in the canonical density.
def fiber(m,j,free=False):
    B=(1+m)*O*sp.diag(R(25,16),R(169,144))*O.T
    a=(3+4*I)*I**j/5
    if free:B=sp.eye(2);a=0
    A=sp.Matrix([[0,a],[-a,0]])
    Z=E-a*c[0]*c[1]
    F=(B.det()*Z*exterior2(B.inv())*Z.H).expand()
    check('positive density',all(F[:k,:k].det().expand()>0 for k in range(1,5)))
    return B,A,F
def subsets(n):
    return [[i for i in range(n) if s>>i&1] for s in range(1<<n)]
for free,n,sign in product((False,True),(1,2,3),(-1,1)):
    data=[fiber(-R(1,2592) if j%2==0 else R(2,7),j,free) for j in range(n)]
    F=data[0][2]
    K=history(data,sign)
    parity=Pi if sign==1 else E
    rest=mul([w[2] for w in data[1:]]+[parity],4)
    H=O*sp.diag(1,I)
    h=mix(H,c)
    for a,b in product(subsets(2),repeat=2):
        source=mul([h[i] for i in a]+[F]+[h[j].H for j in b],4)
        trace=(source*rest).trace().expand()
        direct=insert(K,[H[i,:] for i in a],[H[j,:].conjugate() for j in b])
        check('complete Pfaffian contact',direct==trace)
        if free and sign==1:
            check('periodic zero mode',(direct!=0)==(len(a)==len(b)==2))
# Two separated insertions, exact odd and even temporal closure.
for n,sign in product((4,5),(-1,1)):
    data=[fiber(-R(1,2592) if j%2==0 else R(2,7),j) for j in range(n)]
    K=history(data,sign)
    for pattern in ([(0,0),(1,1)],[(1,0),(1,0)],[(0,1),(1,0)]):
        rows=sp.zeros(4,4*n)
        ops=[w[2] for w in data]
        for m,(i,j) in enumerate(pattern):
            t=2*m
            H=sp.diag(1,I**(m+1))*O
            h=mix(H,c)
            for k in range(2):
                rows[2*m,4*t+2*k]=H[i,k]
                rows[2*m+1,4*t+2*k+1]=H[j,k].conjugate()
            ops[t]=h[i]*ops[t]*h[j].H
        direct=pf(sp.Matrix([[K,rows.T],[-rows,sp.zeros(4)]]))
        check('two separated sources',direct==mul(ops+[Pi if sign==1 else E],4).trace().expand())
# Use F=Y Y^*, centering by Y^{-1} on the left and Y^{-*} on
# the right. This differs from positive-root centering by a unitary.
def ordered(ops):
    return [mul([ops[i] for i in a]+[ops[j].H for j in b],ops[0].rows)
              for a,b in product(subsets(len(ops)),repeat=2)]
def columns(ops):
    return sp.Matrix.hstack(*(T.reshape(16,1) for T in ordered(ops)))
basis=columns(c).inv()
check('basis l1',sum(abs(x) for x in basis)==25)
filled=kron(E,sp.Matrix([0,0,0,1]))
vacuum=kron(E,sp.Matrix([1,0,0,0]))
for L,H in product((R(4,3),1),(sp.diag(1,I),O*sp.diag(1,I))):
    B,A,F=fiber(1/R(L)**2-1,0)
    S=O*sp.diag(R(4,5),R(12,13))*O.T
    U=H*O
    D=U*sp.diag(R(3,5),R(5,13))*U.H
    R0=(H*B.inv()*H.H/L**2).expand()
    check('off-diagonal metric',R0[0,1]!=0 and (R0+D**2).expand()==sp.eye(2))
    Y=(sp.sqrt(B.det())*(E-A[0,1]*c[0]*c[1])*exterior2(L*S)).expand()
    check('canonical density',(Y*Y.H).expand()==F)
    Yi=Y.inv()
    h=mix(H,c)
    a=[(Yi*x*Y/L).expand() for x in h]
    for i,j in product(range(2),repeat=2):
        check('source metric',(a[i]*a[j].H+a[j].H*a[i]).expand()==R0[i,j]*E)
        check('source anticommutators',(a[i]*a[j]+a[j]*a[i]).expand()==sp.zeros(4))
    for i,j in product(subsets(2),repeat=2):
        raw=mul([h[k] for k in i]+[F]+[h[k].H for k in j],4)
        transformed=mul([a[k] for k in i]+[a[k].H for k in j],4)
        check('full factor cancellation',(Yi*raw*Yi.H/L**(len(i)+len(j))).expand()==transformed)
    d=mix(D,c)
    b=[kron(a[i],E)+kron(Pi,d[i]) for i in range(2)]
    for i,j in product(range(2),repeat=2):
        check('CAR',(b[i]*b[j].H+b[j].H*b[i]).expand()==int(i==j)*sp.eye(16))
    empty=mul([x*x.H for x in b],16)
    # Construct Gram factors for the image of every occupation matrix unit.
    factors=[(empty*mul([b[j] for j in reversed(ids)],16)*filled).expand() for ids in subsets(2)]
    linear=(columns(a)*basis).expand()
    def image(X):return (linear*X.reshape(16,1)).reshape(4,4).expand()
    for i,j in product(range(4),repeat=2):
        X=sp.zeros(4);X[i,j]=1
        check('Choi Gram identity',image(X)==(factors[i].H*factors[j]).expand())
    check('unital',(sum((y.H*y for y in factors),sp.zeros(4))).expand()==E)
    check('adjoint compatibility',image(c[0].H)==a[0].H)
    check('occupation contact',image(c[0].H*c[0])==(E-a[0]*a[0].H).expand()!=
          (a[0].H*a[0]).expand())
    check('wrong vacuum',(vacuum.H*b[0]*b[0].H*vacuum).expand()!=image(c[0]*c[0].H))
    X,Y=[z*z.H for z in c]
    check('coincident product',image(X*Y)==(-a[0]*a[1]*a[0].H*a[1].H).expand())
    check('separate compression fails',image(X*Y)!=(image(X)*image(Y)).expand())
    for x in (R(1,2),-R(1,3),I*R(2,5)):
        expr=(E+x*(2*X-E))*(E+x*(2*Y-E))
        out=image(expr)
        if x.is_real:
            gap=out-(1-abs(x))**2*E
            for ids in subsets(4)[1:]:
                check('positive commuting test',gap.extract(ids,ids).det().expand()>=0)
        else:
            gap=(1-x*x)**2*E-out.H*out
            for ids in subsets(4)[1:]:
                check('imaginary norm',gap.extract(ids,ids).det().expand()>=0)
# Parity projection, matrix centering and coefficient bounds.
rng=Random(317074)
for side in range(4):
    tests={}
    for w in product((0,1),repeat=3):
        v=sp.Matrix([1]+[rng.randrange(-2,3)+I*rng.randrange(-2,3) for j in range(3)])
        Y=(v*v.H/(v.H*v)[0]).expand()
        tests[w]=((Y+Pi*Y*Pi)/2).expand()
    original=tests.copy()
    sums={w:sp.zeros(4) for w in tests}
    for axis in range(3):
        def flip(w):return w[:axis]+(1-w[axis],)+w[axis+1:]
        mean={w:(tests[w]+tests[flip(w)])/2 for w in tests}
        terms={w:tests[w]-mean[w] for w in tests}
        for w,X in terms.items():
            sums[w]+=X
            co=basis*X.reshape(16,1)
            check('each coefficient centered',co+basis*terms[flip(w)].reshape(16,1)==sp.zeros(16,1))
            check('even only',all(co[4*j+k]==0 for j,k in product(range(4),repeat=2)
                                 if (j.bit_count()+k.bit_count())%2))
            check('absolute expansion',sum(abs(x.as_real_imag()[0])+abs(x.as_real_imag()[1])
                            for x in co)<=8**2)
        tests=mean
    for w in tests:check('matrix telescoping',sums[w]==original[w]-sum(original.values(),sp.zeros(4))/8)
for q in range(11):
    pairs=range(1<<q)
    check('matrix-unit count',sum(1<<(u&v).bit_count() for u,v in product(pairs,repeat=2))
          ==5**q<=8**q)
# Pack directly against used face, source and retained-link sets.
for n,b in product((2,3,4),(2,3,4)):
    N=n*b
    allsites=list(product(range(N),repeat=3))
    coarse=list(product(range(n),repeat=3))
    def move(v,u):return tuple((x+y)%N for x,y in zip(v,u))
    def delta(v,u):return tuple((x-y)%N for x,y in zip(v,u))
    def translated(S,u):return {move(v,u) for v in S}
    for a in (1,2,n,n**3):
        edges=rng.sample(coarse,a)
        tested={(b*x+j,b*y,b*z) for x,y,z in edges for j in range(b)}
        other=sorted(set(allsites)-tested)
        retained=set(rng.sample(other,min(3,len(other))))
        sites={(t,0,0) for t in range(b)} if a%2 else set(rng.sample(allsites,b))
        diff={delta(x,y) for x,y in product(sites,repeat=2)}
        d=min(a*a,n**3)
        forbidden=10*b*d+len(diff)+2*a*b*len(retained)
        near=(tested|translated(tested,(0,1,0))|translated(tested,(0,-1,0))
              |translated(tested,(0,0,1))|translated(tested,(0,0,-1)))
        used=set();taken=set();held=set();used_sites=set()
        p=0
        for u in allsites:
            T=translated(tested,u)
            if not T.isdisjoint(held|used):continue
            if not translated(retained,u).isdisjoint(taken):continue
            if not translated(sites,u).isdisjoint(used_sites):continue
            used_sites.update(translated(sites,u))
            used.update(translated(near,u))
            taken.update(T)
            held.update(translated(retained,u))
            p+=1
        check('source separation',p*len(sites)==len(used_sites))
        check('retained direction',held.isdisjoint(taken) and len(taken)==p*a*b)
        check('packing',p*forbidden>=N**3)
        check('rounding scale',30*p*(N//2)*(b*(d+a*len(retained))+len(diff))>=N**4)
print(dict(count),sum(count.values()))
PY
~~~

Signed by OpenAI Codex GPT-6 /root/overlap_review, distinct internal AI technical reviewer, 12 December 2026.
