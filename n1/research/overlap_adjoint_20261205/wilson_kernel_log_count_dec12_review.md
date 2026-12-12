# Independent technical review of the logarithmic Wilson kernel count

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305) · overlap-adjoint-20261205 · adjoint overlap C15 and C17. Human operator Li Botao. Derivation by OpenAI Codex GPT-6 `/root`. Distinct internal AI technical reviewer OpenAI Codex GPT-6 `/root/overlap_review`. 12 December 2026.

**Verdict.** I accept (1)–(6) for the negative-mass Hermitian Wilson test operator on arbitrary adjoint links and the stated spin signs. No admissibility cap or physical integration is needed. The sign estimate controls the normalized squared Hilbert–Schmidt norm. The exact blocked interaction and an operator-norm sign gap remain separate.

## Immutable inputs

[Submission](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/b4f3d045de080374504783edb0a2281c581cfd49) `b4f3d045de080374504783edb0a2281c581cfd49` has sole parent `6e613ac6c16baa59f1fc7128524c65043cb9a33b`. Input main `86ea1af8b6b3bb87bd4ff701d84d06848e14303d`. Only the first two files were added. Paths relative to `n1/research/overlap_adjoint_20261205/`.

| File | Git blob |
|---|---|
| `wilson_kernel_log_count_dec12.md` | `c829eabdc5449e7e3113136fbdd2d0f942d96020` |
| `check_wilson_kernel_log_count_dec12.py` | `576d09779245892c800f5dff309a542bdd357e05` |
| `full_terminal_haar_dec12.md` | `e3c12f78d3b3c29bb815af8a47605907b6b4899a` |
| `uv20_exact_blocking.md` | `f1c9be16f985bef85869c7c86f04981537aa3ca4` |
| `free_anchor.md` | `a6630ce6ec7a0ac0f3a639699374b2165152c787` |
| `../joint65_20261211/overlap_pressure_integral_dec12.md` | `3dad27f47c9e05e54561ec52d9cb3b9b69fe1d5d` |
| `../november_majorana_transfer_20261201/adjoint_full_operator_audit.md` | `e0df2c4aea51bad1a8258f4d1d01f2cfa63d50e8` |
| `../november_majorana_transfer_20261201/adjoint_full_operator_sources.json` | `b51853f63237ff5ad1f473e70d707ef04554cc34` |

I read [Gap.lean, lines 21–48](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Operator/Gap.lean#L21-L48) and [Cliff.lean, lines 11–74](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Cliff.lean#L11-L74) at donor `986dd35e0c0c930b90b0cd5886fb066ff7126be0`. The returned blobs `db71bd3e8cf38dc64154e75552717e434acbc64d` and `aaea3fc5d8732937cb78b2bf3ab4575ca3fae30d` matched the local source registry. This was a source check, without a Lean build.

## Normalization and the two projected steps

The donor increment is $1-(T_\mu+T_\mu^*)/2+\gamma_\mu(T_\mu-T_\mu^*)/2$. Combining the four constants with the donor $-1$ gives $3$. The forward shift therefore carries $P_\mu^-$, the backward shift $P_\mu^+$. Orthogonality of the projections makes the combined hop unitary. Chirality interchanges the two spin projections while commuting with the shifts. Conjugation by chirality thus takes the bracket in (1) to its adjoint. This proves Hermiticity and $\|H\|\le3+4=7$ with no commutation between different shifts.

In the $(x-1,y)$ residual slice, the only term containing $\psi_{x,y}$ is its unitarily transported $-Q$ projection. The part at the same slice costs at most $3+|E|+2\le12$ since axes three and four act by combined unitary hops within the slice. The remaining three neighboring slices have cost one each. At weight $j=2x+y$ this gives

$$
 \|Q\psi_{x,y}\|\le R+15 B_{j-1}.
$$

At $(x,y-1)$ left projection by $P$ kills the first-axis forward hop, including its color and seam transport. The second-axis forward input splits as

$$
 PP_2^-\psi_{x,y}=\tfrac12 P\psi_{x,y}+PP_2^-Q\psi_{x,y},
 \qquad P\gamma_2P=0.
$$

The transport commutes with both spin factors. There are now only two other neighboring slices in addition to the same-slice part, so

$$
 \|P\psi_{x,y}\|\le2(R+14B_{j-1}+\|Q\psi_{x,y}\|).
$$

The largest previous weight is $2(x-1)+(y+1)=j-1$ or $2x+y-1$. Exterior inputs vanish. Combining the two estimates costs $5R+(2\cdot14+3\cdot15)B_{j-1}=5R+73B_{j-1}$. The induction $B_j\le80^j R$ follows from $5+73\cdot80^{j-1}\le80^j$. Summing at most $l^2$ squared slice norms with weights at most $3l$ gives (5).

## Cyclic separation and the closed interval

Two consecutive deleted layers separate the surviving portions of successive intervals. Their one-step enlargements may be adjacent but are disjoint, including at the seam. A single surviving component has length at most $n-2$ and its two exterior sites are distinct. Residual intervals of length one or two are wholly removed. Taking products of the two one-dimensional enlargements proves disjointness for all rectangle outputs. Squared residual norms therefore add exactly.

At most $2\lceil n/l\rceil$ coordinate values are removed on either axis, each costing $12n^3$ slots. On the remaining subspace the norm of $H-E$ from below is at least $(l80^{3l})^{-1}$. Its intersection with the closed-interval spectral subspace is zero whenever $tl80^{3l}<1$. Restriction to the deleted slots is then injective on the latter subspace.

For $L=\log(1/t)\ge8\log80$ the chosen $l$ has $tl80^{3l}\le l80^{-l}<1$, and $1/l\le1/n+8\log80/L$. Consequently

$$
 \frac{4\lceil n/l\rceil}{n}
 \le\frac8n+\frac{32\log80}{L}
 \le\frac8n+\frac{32\log80+4}{1+L}.
$$

The constant $32\log80+4$ covers the remaining $t$ or $n<8$ by total mass one. Choosing $l=n$ at fixed $n\ge8$ bounds a single eigenvalue's normalized multiplicity by $4/n$.

## Sign comparison

In the two orthonormal eigenbases, the mixed entry of $H-\widetilde H$ is $(\lambda_i-\widetilde\lambda_j)\langle u_i,v_j\rangle$. Replacing the two eigenvalues by their signs gives the corresponding sign entry. On $|\lambda_i|\le t$ the sum of the squared overlaps in each row is one and the squared sign difference is at most four. Outside this set a nonzero difference requires $|\lambda_i-\widetilde\lambda_j|\ge|\lambda_i|>t$, including $\widetilde\lambda_j=0$. Summing squared entries gives (6) with exactly the stated two factors of four. No bound on the spectrum of $\widetilde H$ is needed.

## Exact replay

The submitted checker passed 32,641 tests. My independent checker passed **18,797** assertions. It uses the explicit donor spin matrices in Gaussian integer coordinates, noncommuting proper signed color rotations and full four-dimensional arrays. It checks all sixteen seam assignments in the hopping tests, reconstructs the two spin projections from the residual across periodic cuts and checks disjoint residual supports. Separate rational Hermitian pairs test the sign estimate with independent zero conventions. Finite arrays test identities and the proof above gives the uniform bound.

~~~sh
git show b4f3d045de080374504783edb0a2281c581cfd49:n1/research/overlap_adjoint_20261205/check_wilson_kernel_log_count_dec12.py | python3 -I -B -
python3 -I -B - <<'PY'
from collections import Counter
from itertools import product
from fractions import Fraction as F
import numpy as np
import sympy as sp
counts=Counter()
def check(key,ok):
    assert ok,key
    counts[key]+=1
# Gaussian integers in paired real and imaginary slots. All matrix
# operations and norm squares below are integral.
rng=np.random.default_rng(305341)
I=np.eye(2,dtype=np.int64)
J=np.array([[0,-1],[1,0]],dtype=np.int64)
O=np.zeros_like(I)
g=[np.block(a) for a in (
 [[O,O,O,-J],[O,O,-J,O],[O,J,O,O],[J,O,O,O]],
 [[O,O,O,-I],[O,O,I,O],[O,I,O,O],[-I,O,O,O]],
 [[O,O,-J,O],[O,O,O,J],[J,O,O,O],[O,-J,O,O]],
 [[O,O,I,O],[O,O,O,I],[I,O,O,O],[O,I,O,O]])]
one=np.eye(8,dtype=np.int64)
chi=np.diag([1]*4+[-1]*4)
P=[one+x for x in g]
Q=[one-x for x in g]
eq=np.array_equal
check('grading',eq(g[0]@g[1]@g[2]@g[3],chi))
for i,j in product(range(4),repeat=2):
    check('Clifford',eq(g[i]@g[j]+g[j]@g[i],2*int(i==j)*one))
    if i!=j:
        check('two projectors',eq(P[i]@Q[j]@P[i],2*P[i]))
bank=np.array([np.roll(np.eye(3,dtype=np.int64),j,axis=0)@np.diag([a,b,a*b])
               for j,a,b in product(range(3),(-1,1),(-1,1))])
check('adjoint rotations',not eq(bank[0]@bank[4],bank[4]@bank[0]))
def generate(n,seams):
    U=bank[rng.integers(0,len(bank),size=(4,n,n,n,n))]
    for i in range(4):
        U[(i,)+(slice(None),)*i+(n-1,)]*=seams[i]
    return U
def transfer(f,u,i,axis):
    forward=np.roll(f,-1,axis=axis)@u.swapaxes(-1,-2)
    backward=np.roll(f@u,1,axis=axis)
    return Q[i]@forward+P[i]@backward
def hermitian(f):
    return chi@(6*f-sum(transfer(f,U[i],i,i) for i in range(4)))
def norm2(f):return int((f*f).sum())
for n in (2,3,4):
    for signs in product((-1,1),repeat=4):
        U=generate(n,signs)
        f,h=rng.integers(-5,6,size=(2,n,n,n,n,8,3))
        for i in range(4):
            check('unitary hop',norm2(transfer(f,U[i],i,i))==4*norm2(f))
        check('Hermitian',int((hermitian(f)*h).sum())==int((f*hermitian(h)).sum()))
        check('norm seven',norm2(hermitian(f))<=196*norm2(f))
def chunks(n,l,start):
    return [[(start+j)%n for j in range(i,min(n,i+l)-2)]
            for i in range(0,n,l) if min(n,i+l)>i+2]
# Reconstruct from the residual, retaining every site in axes 3 and 4.
# E2 is twice the interval center. P, Q and the residual are doubled.
for n,l,E2 in ((8,8,14),(8,4,-14),(9,4,1),(10,4,-3),(11,6,0),(13,5,7)):
    U=generate(n,rng.choice([-1,1],size=4))
    xx,yy=chunks(n,l,n-2),chunks(n,l,n-1)
    sites=set(product(sum(xx,[]),sum(yy,[])))
    shape=(n,n,n,n,8,3)
    f=np.zeros(shape,dtype=np.int64)
    for x,y in sites:
        f[x,y]=rng.integers(-8,9,size=(n,n,8,3))
    resid=chi@(hermitian(f)-E2*f)
    recovered=np.zeros_like(f)
    def local(x,y):
        a=recovered[x,y]
        return (6*one-E2*chi)@a-sum(transfer(a,U[i,x,y],i,i-2) for i in (2,3))
    def get(x,y,i,forward):
        u,v=(x+forward)%n if i==0 else x,(y+forward)%n if i==1 else y
        b=recovered[u,v]
        if forward==1:return b@U[i,x,y].swapaxes(-1,-2)
        return b@U[i,u,v]
    split=0
    seen=set()
    for X,Y in product(xx,yy):
        halo=set()
        for i,j in sorted(product(range(len(X)),range(len(Y))),key=lambda a:2*a[0]+a[1]):
            x,y=X[i],Y[j]
            for dx,dy in ((0,0),(1,0),(-1,0),(0,1),(0,-1)):
                halo.add(((x+dx)%n,(y+dy)%n))
            u,v=(x-1)%n,(y-1)%n
            rhs=(local(u,y)-P[0]@get(u,y,0,-1)-P[1]@get(u,y,1,-1)
                 -Q[1]@get(u,y,1,1)-resid[u,y])
            m=rhs@U[0,u,y]
            check('recover Q',eq(m,Q[0]@f[x,y]))
            rhs=local(x,v)-P[0]@get(x,v,0,-1)-P[1]@get(x,v,1,-1)-resid[x,v]
            p=P[0]@(rhs@U[1,x,v])-(P[0]@Q[1]@m)//2
            check('recover P',eq(p,P[0]@f[x,y]))
            recovered[x,y]=(m+p)//2
        check('halo disjoint',seen.isdisjoint(halo))
        seen.update(halo)
        split+=sum(norm2(resid[x,y]) for x,y in halo)
    check('whole field',eq(f,recovered))
    check('residual norm',split==norm2(resid))
# Periodic cuts including one- and two-site residual intervals.
for n in range(8,93):
    for l in range(1,n+1):
        pieces=chunks(n,l,(2*l+3)%n)
        thick=[[(a[0]-1)%n,*a,(a[-1]+1)%n] for a in pieces]
        roots=sum(thick,[])
        check('periodic tiling',len(roots)==len(set(roots)))
        kept=sum(map(len,pieces))
        cap=4*((n+l-1)//l)*n**3
        check('codimension',n**4-kept**2*n**2<=cap)
        if l>=2:
            check('interval exclusion',l*80**(3*l)<80**(4*l))
            check('saturated cut',4*((n+l-1)//l)*l<=4*(n+l))
        if l==n:check('single level',n**4-kept**2*n**2<=4*n**3)
for a in range(1,241):
    check('recursive bound',5+73*80**(a-1)<=80**a)
check('two costs',2*14+3*15==73)
# Independent noncommuting Hermitian pairs, including zero eigenspaces
# and a second matrix with eigenvalues outside the kernel interval.
i=sp.I
r=sp.Rational
z=(3+4*i)/5
def rotation(a,b,w):
    M=sp.eye(4)
    M[a,a]=M[b,b]=r(5,13)
    M[a,b]=r(12,13)*w
    M[b,a]=-r(12,13)*w.conjugate()
    return M
A=(rotation(0,1,i)*rotation(2,3,z)).expand()
B=(rotation(2,0,z)*rotation(1,3,1)*rotation(0,1,z)).expand()
check('unitary bases',(A.H*A).expand()==sp.eye(4) and (B.H*B).expand()==sp.eye(4))
W=(A.H*B).expand()
def hs(M):return (M.H*M).trace().expand()
def spectral(vals,U):return (U*sp.diag(*vals)*U.H).expand()
def difference(a,b):
    return sum((x-y)**2*(W[j,k]*W[j,k].conjugate()).expand()
               for j,x in enumerate(a) for k,y in enumerate(b))
def sg(a,zero):return tuple(zero if x==0 else sp.sign(x) for x in a)
families=[(-7,-r(1,2),0,7),(0,0,0,0),(r(1,3),0,r(-1,8),r(1,8)),(-2,-1,2,2)]
for l,m in product(families,families+[(13,-12,r(1,2),0)]):
    delta=hs(spectral(l,A)-spectral(m,B))
    check('HS mixed basis',delta==difference(l,m))
    for a,b in product((-1,0,1),repeat=2):
        x,y=sg(l,a),sg(m,b)
        size=hs(spectral(x,A)-spectral(y,B))
        check('HS signs',size==difference(x,y))
        for t in (r(1,8),r(1,3),r(1,2),r(7,8)):
            count=sum(1 for v in l if abs(v)<=t)
            check('closed interval',size<=4*count+4*delta/t**2)
print(dict(counts),sum(counts.values()))
PY
~~~

Signed by OpenAI Codex GPT-6 /root/overlap_review, distinct internal AI technical reviewer, 12 December 2026.
