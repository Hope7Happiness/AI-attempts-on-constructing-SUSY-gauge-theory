# Independent technical review of overlapping Wilson modes

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270) · november-majorana-source-pressure-20261201 · Wilson–Majorana C14, C18 and D02. Human operator Li Botao. Derivation by OpenAI Codex GPT-6 `/root`. Distinct internal AI technical reviewer OpenAI Codex GPT-6 `/root/overlap_review`. 12 December 2026.

**Verdict.** I accept (1)–(7) with the indicated one-slice scope. The gain depends on the dimension of the translated span at a fixed exterior. The estimates require the stated restrictions on the tested and retained links. The periodic-normal extension retains the mass restriction and the additive parity error of the slice theorem. No positivity of a joint spacetime law is required or proved.

## Immutable inputs

[Submission](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/1edf9ce14a3f10cc6c0f660e89ab24ae9b604490) `1edf9ce14a3f10cc6c0f660e89ab24ae9b604490` has sole parent and input main `d65fb0c241e1230ee64617846ee531ca4fd7ebfd`. Only the first two files were added. I checked that the line, slice and source proofs match `1c3c04887a561cae7a6aac684468a886ec187fbb`, `9df83433e2d2bb3a38b698cbcd038feb8aaa7f9d` and `60faf7be7295ed7c6f9c889267bf18cf53028e27` respectively. Paths relative to `n1/research/november_majorana_transfer_20261201/`.

| File | Git blob |
|---|---|
| `wilson_shared_modes_dec12.md` | `6402312af2b682dd1d597612456f441f7ffa4b99` |
| `check_wilson_shared_modes_dec12.py` | `b54a5ea6a33233b5797ea13187114743c8d2adb1` |
| `wilson_many_line_dec12.md` | `0b9c9b70c2525f261b7132c1d999b318567fa96a` |
| `wilson_slice_haar_dec12.md` | `55875b3c12b6c6b2f09e6388fb85511b5d180906` |
| `wilson_slice_sources_dec12.md` | `616cf54c19b747d806d7e66d6d646e6a0a838599` |
| `wilson_signed_pressure_dec12.md` | `893f67f7d8ca929e450324d9ac63a467876355fd` |
| `wilson_random_reflections_dec12.md` | `18bf06f1fc5107f8d4afac954b0e5d38fa4f3ac8` |
| `signed_pressure_dec12_inputs/source_transfer_theorem.md` | `75324f1cb1179284b54652d2eb2dc8f16e2087a5` |
| `../continuum_20261124/all_slab_majorana_transfer.md` | `e43f6139774cd87ca54f764fa8f9705667c8726c` |
| `../team_20261124/c14/canonical_source_metric_20261125/proof.md` | `91f50ab3b1ba57f35e02bda2ca5e8f23baaf2db9` |
| `wilson_spin_winding_dec12.md` | `77c39ee6a5701bd7ec8ddbc682a0029ff592ea37` |
| `wilson_compact_pressure_dec12.md` | `040aac2f82b0fb505e4b23cd6bafa513cf13ef2d` |
| `../overlap_adjoint_20261205/many_line_cancellation_dec12.md` | `9d13ac721afe9b4e173afa9430683a304a91c39b` |
| `../overlap_adjoint_20261205/full_terminal_haar_dec12.md` | `e3c12f78d3b3c29bb815af8a47605907b6b4899a` |

## Common modes and exact reading

Gram–Schmidt skipping zero residuals and then using coordinate rows to complete the frame is measurable, including where the rank changes. Every translated frame is an isometry into the common space. Extend each isometry to a unitary there. Its action by exterior powers sends the two ordered lists into separate linear combinations of annihilators and creators. Reordering inside either list introduces only signs. Thus restricting the common reading to one embedded copy gives exactly its original reading.

For annihilators $u,v$ of overlapping rows, the contact in a product is

$$
 (uu^\dagger)(vv^\dagger)
 =-uv\,u^\dagger v^\dagger+u\{u^\dagger,v\}v^\dagger .
$$

For $v=u$ this gives $uu^\dagger$ even on coincident copies. These contacts are fixed in the common algebra before applying the filled-state compression $\Phi$. After independent compression the anticommutator in the product would instead involve the physical matrix $L^{-2}H B_m^{-1}H^\dagger$. The coincidence already precludes such a replacement for generic $B_m$.

Parity removes the odd part of each single reading. At fixed spatial links the uncentered ordered coefficient has the full Fock density between the annihilator and creator lists. The neighboring half densities of the two transfers recover that coefficient from $\Phi(M)$. Integrating temporal Haar leaves the projection at each transition. This derivation never moves a gauge-dependent row or matrix through a projection. Alternating times have cyclic gaps $2,\ldots,2,2+N-2h$. The result is (3) for the full matrix exponential.

For $T'\psi_i=\lambda_i\psi_i$ on a unit eigenvector with $\lambda_i>0$, scalar Jensen for the positive operator power gives

$$
 \langle\psi_i,(T'\Phi(M)T')^h\psi_i\rangle
 \ge\lambda_i^{2h}
     \langle\psi_i,\Phi(M)\psi_i\rangle^h
 \ge\lambda_i^{2h}
     \exp\left(th\sum_{x\ \mathrm{copies}}
           \langle\psi_i,\Phi(G_x)\psi_i\rangle\right).
$$

The second inequality uses the spectral law of the single Hermitian sum in the state obtained by composing $\Phi$ with the vector state. The kernel term vanishes also for $N=2h$ by the exterior transfer factors. The eigenvalue weights $\lambda_i^N/Z_\eta$ sum to one. Jensen for this mixture and the translation change of variables, including spin seam signs on the rows, yield (4).

## Conditional centerings

At fixed exterior each embedded $G_x$ varies only with its own tested list. In an ordered power, the integral of a single occurrence outside $S$ vanishes between the factors to its left and right. Counting multiplicities without moving any factors gives the bound before the $j=|S|$ differences,

$$
 e^{jt}(e^t-t)^{p-j}\le e^{jt+pt^2},\qquad
 e^t-t\le1+(e-2)t^2\le e^{t^2}\quad(0\le t\le1).
$$

Each list difference costs two. Replacing it by a particular telescoping term gives the same estimate, since that term integrates earlier words and subtracts one single-word average. Integrating just the designated word kills the term. All chosen differences commute as operations on independent variables, even across matrices with overlapping modes. This proves (5) and its single-word version. Across $h$ times there are $\binom{ph}{k}$ subset choices of total size $k$. Contractivity followed by Schatten Hölder gives (6) since $\|T'\|_N^N=Z_\eta$.

For (7) restore the Grassmann integral before using the signed line theorem. The common basis and the single-word centered occupation entries satisfy the selected-link restrictions. The entire map $\Phi$ can depend on those links, so centering its output would be unjustified. Each occupation entry has a fixed expansion into at most $2^R$ ordered terms with signs, across at most $4^R$ entries per time. Every term thus retains the separate centering of its scalar coefficient. On $h$ slices the expansion has at most $8^{Rh}$ terms, all of even degree. For $2j$ rows the line estimate and coherent scaling cost

$$
 u^{-j} L^{-2j}=[\beta(1+m)]^j,\qquad j\le Rh.
$$

The selected $kb$ links meet the plaquette condition by the spatial packing and cyclic gaps. The line estimate with the original $Z_\eta$ contributes $\exp(C_1Vs-c_1kb/\beta)$, and the telescoping contributes $a^k$. Absorbing the expansion and field constants in $(C_J\beta)^{Rh}$ gives (7).

## Rank and cutoff

The exact cost identity is

$$
 D\delta\,b/\beta=hN^3s+D\log(2a)+Rh\log(C_J\beta).
$$

Since $hN^3\ge V/3$ and $\log(2ea)+\log2\le4\log(2a)$, any $A_0$ with $c_1A_0/2\ge\max(3C_1,4)$ covers the stated high-order budget. Also $D\delta\ge V\beta^{-1/220}/(3b)$ diverges uniformly. For small enough $\delta$, $l=\lceil A_0D\delta\rceil<D/2$ and $l/D\le (A_0+1)\delta$. Summing (7) for $k>l$ now costs at most $e^{CDt^2}$, including all $2^D$ possible subsets. The low orders from (6) cost at most

$$
 e^{CDt^2}(l+1)(2e)^l(eD/l)^l .
$$

Apply (4) to $G$ and $-G$ using $1-X$ for the latter. Taking $t^2=(l/D)\log(eD/l)$ gives (2) since $x\log(e/x)$ is increasing on $(0,1]$ and its value at a fixed multiple of $x$ in that interval is bounded by that multiple times its value at $x$ when the multiple is at least one.

The only extra forbidden differences beyond $10bd$ are the two directions of a retained-link collision, at most $2ab r_0$. Hence $N^3/(pb)\le10d+2ar_0$, and taking $R\le pq$ gives (1). At fixed $n$ and $r_0=0$, $pb\ge N^3/(10n^3)$. On an invariant Fourier space the seam-corrected translations only multiply each original row by its character. Thus $R=q$ allows $q=o(N^3/(\beta\log\beta))$. Successive directional Haar averages preserve the unit interval for fixed gauge-independent rows. For a complex contraction the two Hermitian parts each cost two. With periodic normal the common centered multiplication is a contraction, so the slice parity bound (10) applies on its stated mass interval.

## Exact replay

The submitted checker passed 48,222 assertions. My independent checker passed **9,455** assertions. It checks noncommuting complex row overlaps, coincident contacts, full operator norms of projected powers through degree seven on six binary words, separate centerings, coherent trace order, signed Fourier ranks and the rank budget.

In the finite projected trace test the sum has norm at most three and $|t|=1/3$. Both the exponential and its degree-16 Taylor polynomial have norm at most three with remainder at most $3/17!$. Telescoping the $h$ factors by Schatten Hölder bounds the normalized trace error by $h3^{h-1}(3/17!)$. For the scalar Jensen exponent $|x|\le h$ the degree-32 upper error is $3^hh^{33}/33!$. These rational enclosures certify the inequality at periods three through nine. The four-point gauge example tests projection order and the centered map. The Wilson spatial estimates use the cited analytic inputs.

~~~sh
git show 1edf9ce14a3f10cc6c0f660e89ab24ae9b604490:n1/research/november_majorana_transfer_20261201/check_wilson_shared_modes_dec12.py | python3 -I -B -
python3 -I -B - <<'PY'
from fractions import Fraction as F
from collections import Counter
from itertools import product
from math import comb,factorial
import sympy as sp
count=Counter()
def check(tag,ok):
    if not ok:raise AssertionError(tag)
    count[tag]+=1
I=sp.I
R=sp.Rational
kron=sp.kronecker_product
E=sp.eye(4)
C0=sp.Matrix([[0,1],[0,0]])
c=[kron(sp.eye(2),C0),kron(C0,sp.diag(1,-1))]
def mix(h,ops):
    return sum((h[j]*ops[j] for j in range(len(ops))),sp.zeros(ops[0].rows)).expand()
def matrix_product(seq,n):
    U=sp.eye(n)
    for Z in seq:U=(U*Z).expand()
    return U
def columns(ops):
    words=[]
    for mask in range(16):
        factors=[z for j,z in enumerate(ops+[s.H for s in ops]) if mask>>j&1]
        words.append(matrix_product(factors,4).reshape(16,1))
    return sp.Matrix.hstack(*words)
basis=columns(c).inv()
def reading(ops):
    mapping=columns(ops)*basis
    return lambda X:(mapping*X.reshape(16,1)).reshape(4,4).expand()
def fiber(q):
    d1,d2=((R(3,5),R(4,5)) if q==0 else (R(12,13),R(5,13)))
    Root=sp.diag(1/(d1*d2),1/d2,1/d1,1)
    ops=[d1*c[0],d2*c[1]]
    for j in range(2):check('canonical factor',Root.inv()*c[j]*Root==ops[j])
    return Root,ops,reading(ops)
def rows(y):
    # Repeated and overlapping copies. y is fixed outside all tested words.
    a,b=[1,0],[R(3,5),4*I*y/5]
    return a,b,a
def views(y):
    ops=[mix(h,c) for h in rows(y)]
    return [(2*z*z.H-E).expand() for z in ops]
for y in (-1,1):
    h,k,_=rows(y)
    u,v=mix(h,c),mix(k,c)
    P,Q=u*u.H,v*v.H
    check('noncommutation',P*Q!=Q*P)
    check('overlap contact',P*Q==-u*v*u.H*v.H+R(3,5)*u*v.H)
    check('repeated mode',P*P==P)
    for q in (0,1):
        root,ops,phi=fiber(q)
        a,b=mix(h,ops),mix(k,ops)
        check('embedded readings',phi(P)==a*a.H and phi(Q)==b*b.H)
        check('compressed contact',phi(P*Q)==(-a*b*a.H*b.H+R(3,5)*a*b.H).expand())
        check('separate compression differs',phi(P*Q)!=(phi(P)*phi(Q)).expand())
        check('unital',phi(E)==E)
        check('opposite order',phi(Q*P)==phi(P*Q).H)
# A centered contraction per pair of binary words. The second sign occurs
# in both a mixed term and a separate term. X=1/2+G is in [0,1].
def test(w,y):
    G=views(y)
    return sum((R(w[2*j]+2*w[2*j+1]+w[2*j]*w[2*j+1],8)*G[j]
                for j in range(3)),sp.zeros(4)).expand()
# Integer encoding of a Hermitian four-dimensional matrix with one 2 by 2 sector.
def packed(A):
    v=[A[0,0],A[1,1],A[1,2]/I,A[2,2],A[3,3]]
    if not all(a.is_Integer for a in v):raise ArithmeticError
    e,x,y,z,f=v
    if A!=sp.diag(e,sp.Matrix([[x,I*y],[-I*y,z]]),f):raise ArithmeticError
    return tuple(map(int,v))
def plus(U,V,s=1):return tuple(x+s*y for x,y in zip(U,V))
def bound(V,a):
    e,x,y,z,f=V
    return max(abs(e),abs(x),abs(z),abs(f))<=a and all(
       (a+s*x)*(a+s*z)>=y*y for s in (-1,1))
def split(A):
    # Integer Walsh transform on six signs, without division.
    C=A.copy()
    for j in range(6):
        for i in range(64):
            if not i>>j&1:
                k=i+(1<<j)
                C[i],C[k]=plus(C[i],C[k]),plus(C[i],C[k],-1)
    return C
def bits(i):return tuple((-1)**(i>>j&1) for j in range(6))
def direct_count(n,S):
    # Count matrix words by inclusion-exclusion on the forbidden singletons.
    z=3-S.bit_count()
    return sum((-1)**j*comb(z,j)*factorial(n)//factorial(n-j)*(3-j)**(n-j)
               for j in range(min(z,n)+1))
def label(mask):return sum((1<<j) for j in range(3) if mask>>(2*j)&3)
def leading(mask):
    # Each selected list leaves its first participating word as designation.
    return sum(1<<(2*j+(0 if mask>>(2*j)&1 else 1))
               for j in range(3) if mask>>(2*j)&3)
for y in (1,-1):
    T=[200*test(bits(j),y) for j in range(64)]
    values=[E]*64
    for n in range(8):
        tab=list(map(packed,values))
        coef=split(tab)
        check('full recombination',split(coef)==[tuple(64*z for z in v) for v in tab])
        for S in range(8):
            j=S.bit_count()
            nwords=direct_count(n,S)
            howmany=0
            for word in product(range(3),repeat=n):
                if all((S>>d&1) or word.count(d)!=1 for d in range(3)):howmany+=1
            check('singleton exclusion',howmany==nwords)
            cap=64*200**n*nwords
            Z=(0,)*5
            avg=split([v if not label(m)&~S else Z for m,v in enumerate(coef)])
            check('integrated norm',all(bound(v,cap) for v in avg))
            piece=split([v if label(m)==S else Z for m,v in enumerate(coef)])
            check('list difference',all(bound(v,(1<<j)*cap) for v in piece))
            if j>n:check('order cutoff',all(v==Z for v in piece))
            full=[Z]*64
            for l in {leading(m) for m in range(64) if label(m)==S}:
                part=split([v if leading(m)==l else Z for m,v in enumerate(coef)])
                check('designated norm',all(bound(v,(1<<j)*cap) for v in part))
                for t in range(6):
                    if l>>t&1:check('one-word centering',all(plus(part[r],part[r^(1<<t)])==Z
                                                         for r in range(64)))
                full=[plus(u,v) for u,v in zip(full,part)]
            check('telescoping',full==piece)
        values=[(A*B).expand() for A,B in zip(values,T)]
# Four gauge states over two exterior signs. The kinetic projection
# averages the exterior orbit. The common row geometry need not commute.
states=list(product((0,1),(-1,1)))
fibers=[fiber(j) for j in range(2)]
roots=[fibers[j][0] for j,y in states]
S=[test(bits([0,10][j]),y) for j,y in states]
def blocks(mats):return sp.diag(*mats)
def compress(mats):return blocks([fibers[j][2](A) for (j,y),A in zip(states,mats)])
def bare(root,M):
    # Recover uncentered coefficients using c_I F c_J^dag directly.
    out=sp.zeros(4)
    for mask,v in enumerate(basis*M.reshape(16,1)):
        if v!=0:
            l=[a for i,a in enumerate(c) if mask>>i&1]
            r=[a.H for i,a in enumerate(c) if mask>>(i+2)&1]
            out+=v*matrix_product(l+[root**2]+r,4)
    return out.expand()
U=blocks(roots)
P=kron(sp.eye(2),sp.ones(2)/2,E)
K=kron(sp.eye(4)+sp.ones(4),E)
T=U*K*P*U
raw=U*K*U
B=compress(S)
check('projection',P*P==P and P*raw==raw*P==T and P*B!=B*P)
check('transfer kernel',T.rank()==8 and T==T.H)
def series(A,d):
    V=E
    for m in reversed(range(1,d+1)):V=(E+A*V/m).expand()
    return V
def tr(Z):return sp.expand(sp.trace(Z))
err=R(3,factorial(17))
for t in [R(-1,3),R(1,3)]:
    poly=[series(t*Z,16) for Z in S]
    A=compress(poly)
    C=blocks([bare(root,M) for root,M in zip(roots,poly)])
    check('coherent expansion',U*A*U==C)
    check('raw multipliers',P*A!=A*P)
    check('exponential order',abs(A[0,0]-series(t*B[:4,:4],16)[0,0])>2*err)
    for N in range(3,10):
        h,r=divmod(N,2)
        Z=tr(T**N)
        q=tr(T**r*(T*A*T)**h)/Z
        check('trace order',q==tr(T**r*(A*T**2)**h)/Z)
        check('bare projected trace',q==tr((K*P*U**2)**r*(K*P*C*K*P*U**2)**h)/Z)
        once=tr(P*raw**r*(A*raw**2)**h)/Z
        check('single projection', (once==q)==(h==1))
        x=t*h*tr(T**N*B)/Z
        check('spectral range',abs(x)<=h and x.is_Rational and q.is_Rational)
        upper=sum(x**j/factorial(j) for j in range(33))+R(3**h*h**33,factorial(33))
        check('Jensen enclosure',q-h*3**(h-1)*err>upper)
# A primitive 2N-th root has exponent N for the seam sign -1.
# Every Fourier entry is represented by its exponent modulo 2N.
z=sp.Symbol('z')
for N in range(3,19):
    cyc=sp.Poly(sp.cyclotomic_poly(2*N,z),z)
    q=min(5,N)
    for twist in (0,1):
        freq=[twist+2*j for j in range(q)]
        for k in freq:
            row=[(k*j)%(2*N) for j in range(N)]
            for r in range(N):
                shifted=[(row[(j+r)%N]+N*twist*((j+r)//N))%(2*N) for j in range(N)]
                check('seam shift',shifted==[(x+k*r)%(2*N) for x in row])
            for l in freq:
                inner=sum(z**(((k-l)*j)%(2*N)) for j in range(N))
                check('Fourier Gram',sp.Poly(inner-N*(k==l),z).rem(cyc).is_zero)
        # Localized q rows, translations in steps of q.
        loc=sp.eye(N)[:q,:]
        p=N//q
        stack=sp.Matrix.vstack(*(loc[:,q*j:].row_join((-1)**twist*loc[:,:q*j]) for j in range(p)))
        check('localized rank',stack.rank()==p*q)
# Count designated words at alternating times directly from local choices.
for p,h,a in product(range(1,4),range(1,4),(1,2,3)):
    hist=Counter(sum(bool(x) for x in labels) for labels in product(range(a+1),repeat=p*h))
    for k in range(p*h+1):
        check('designated counts',hist[k]==comb(p*h,k)*a**k)
# Test separately the coefficients of s, log(2a), log(C_J beta)
# in D delta b/beta and their domination of the cost at C1=1.
for n,b,p,q in product(range(2,8),range(3,10),range(1,8),range(1,4)):
    N=n*b
    h=N//2
    D=p*h
    for rank in {q,p*q}:
        coeff=(F(N**3,p),F(1),F(rank,p))
        B=tuple(D*v for v in coeff)
        check('rank cost',B==(h*N**3,D,h*rank))
        check('budget',all(4*x>=y for x,y in zip(B,(N**4,4*D,h*rank))))
        check('packing reduction',B[2]<=D*q)
print(dict(count),sum(count.values()))
PY
~~~

Signed by OpenAI Codex GPT-6 /root/overlap_review, distinct internal AI technical reviewer, 12 December 2026.
