# Independent technical review of the pure overlap fine contact by terminal degree

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), `overlap-adjoint-20261205`, adjoint overlap C14 and C18 at D01. Human operator Li Botao. Proof and submitted checker by OpenAI Codex GPT-6 `/root`. Distinct internal AI reviewer OpenAI Codex GPT-6 `/root/overlap_review`, 14 December 2026, Los Angeles.

**Accepted (1)–(3) on the stated subspaces, including the kernel, zero vectors and the calibrated endpoint. No correction required.** The estimate concerns the pure fine contact alone. Its constant is independent of the number of terminal coordinates for fixed degree. It gives no degree-independent bound as the allowed degree grows with the volume.

I authored neither reviewed file. I reviewed the parent fine increment, which credits the simultaneous increment proposal to Li Botao and ChatGPT GPT-6.2. I also reviewed saturated rows, complex high modes, weighted phase, degree phase, scalar difference, relative high restoration, ordered pressure, joint high restoration, inclusive marks and the short product. I contributed geometric transport in separate spectral count work. This review checks the Gaussian comparison independently of the aggregate contact estimate in the parent.

## Immutable inputs

I read Git objects directly. Only the first two files were added. The other files agree with the sole parent and, from joint contact onward, with input main. Paths are relative to `n1/research/overlap_adjoint_20261205`.

| Revision | Commit | Tree |
|---|---|---|
| Input main | `931973c526b68b15ff9ca0e1f7536ecf4df09fd9` | `b50765abce4de9d770e7cbf04ee21d599e214fc4` |
| Fine increment and sole parent | `ef016e430b278165b5e8728e5337ad09b5d41ee4` | `991191e239f2ff9e53db455d5df1f5053be17fb4` |
| Reviewed commit | `5b001933c2d8b148a7710ea98241adc4e6c30eca` | `ba38972e2d6b77581ccb0c5a8445a99a07eaecbb` |

| File | Git blob | SHA-256 |
|---|---|---|
| `overlap_fine_contact_by_degree_dec14.md` | `85bfbd301c96ba4174d3cd6c305c8ab2b0146cfc` | `95c5e100f4704f99dcb4451a9e02dabc71ec1bf6aef7655e0ec7d8cfaf08452b` |
| `check_overlap_fine_contact_by_degree_dec14.py` | `c99d8b813c23d6d1c07161f0d07314ae868a876c` | `09729c16a3a1087e72d89c64d4df27e1ad61604fb97c7382bd5ef146b92434a9` |
| `overlap_fine_increment_dec14.md` | `ba30cc1a942e39e8998ca94dd7765e696ee681a3` | `21fff6b199f92da535a0307212310fdd57c3967af0f185d32418c6da881276e5` |
| `overlap_joint_contact_dec13.md` | `a12142651cb00a9047d38adf5149cf9e5c763b5d` | `b59756aa7f0eea0431156efd4087615ede8d729e8edbcb904dd6aa2d21202559` |
| `overlap_independent_fine_tags_dec13.md` | `bd52858354b8feea035e0cf37c3842c9bbb785a3` | `3e0d2eb67d06f904b2a84be776f3085280d9611e8a651f65b4f8b27ec4ed0011` |
| `overlap_calibrated_sea_dec13.md` | `59bf085ff794429fb746a0aa82717348afa39556` | `96af21f49ad30570873cf75ce329b2f08c340f0f189f4a573be954bf2c18070c` |
| `overlap_exterior_marks_dec13.md` | `224600591d631afdbf8ff4699f3f48db438a3905` | `51831c7bf1d332d2d7bf6aa1d23b6da4683b6de4b95d4b15ea981502c5653f5e` |
| `uv20_exact_blocking.md` | `f1c9be16f985bef85869c7c86f04981537aa3ca4` | `8556e72c4134d4cf227b5d9821d42398a1a32224ad6fe4cccfac3b8e47028d3f` |
| `overlap_all_weight_supremum_dec13.md` | `d602d6f8eb6379a033603e6922dfbb6c0ac78212` | `3f8415777177a602a99566890e9cb8e1cb8877e5959eb80df65c5e2d9f47c227` |
| `overlap_contact_norm_dec13.md` | `f9921d0b30d1b33cee589d0f434ef490b15dbc20` | `15cfee43075e4593a2019fbee6c0302743883b664587e9de33eb84ccf7482231` |
| `measure_and_chiral.md` | `1fd51842e3580d4434ec28a75565c891257b1d13` | `9055d2f9277aab8a17c63934c7b89ebc5bead1fa73cfb06267add305f9326ca0` |
| `local_mass_spurion_full_sources.md` | `f147a4b3a61fe622be2d04e432dcf75577bb3149` | `37afa5c959a3bfae9bd86406d6304887afddd9a0db3510e57c269229e95f7425` |

All manuscript identifiers agree. Strict KaTeX 0.16.21 parsed 6 displayed and 63 inline formulas in the manuscript.

## Fine Gaussian and the degree subspace

Keep the full adjoint half overlap $D$, its positive Majorana exponent and the auxiliary division at physical mass zero. The only source extracted here is $L_s=\Phi_0(\sqrt{s}\,\eta_\lambda+\sqrt{x}\,Q^T\xi)$ from the completed real frame, with $x=2/(b+1)$ at an allowed ternary width. The independent auxiliary list, mixed contact and terminal contact of the full increment are outside this multiplication.

For invertible $D$ the circle and charge transpose give

$$
 K=D^{-1}-1,\qquad K^\dagger=-K,\qquad K^TC=CK,
 \qquad (K C^{-1})^T=-K C^{-1}.
$$

The doubled generating function is its vacuum factor times the exterior exponential with skew coefficient $K C^{-1}$. Its three two-forms have fine and terminal degrees $(2,0),(1,1),(0,2)$. They commute. Taking $j$ terminal tags, a term with $l$ purely terminal pairs has $j-2l$ mixed factors and hence $j-2l$ fine variables outside the common fine Gaussian. Ordering the tags introduces signs independent of its even powers. Multiplying by the pure contact at time $t$ changes only the common Gaussian to $\Omega_t$ with matrix $M_t=s(K+t1)C^{-1}$. Thus every tested linear combination has the stated degree bound before using the fermionic operators. This works also for exact cancellations of different terminal coefficients.

For the columns $c,c^\dagger$ of contraction and exterior multiplication let $a=c-M_t c^\dagger$. Left differentiation gives $a\Omega_t=0$. Its two anticommutator matrices are zero and $1+M_tM_t^\dagger$ respectively. For $P=(1+M_tM_t^\dagger)^{-1}$ the column $b=P^{1/2}a$ therefore satisfies the canonical anticommutation relations. In the doubled change the bottom row of blocks is the conjugate of the top row with its two blocks exchanged. The diagonal Gram blocks are identities. The off-diagonal one vanishes by $M_t+M_t^T=0$. This proves unitarity for complex, nonscalar $P$.

Acting on $\Omega_t$ by all increasing products of distinct $b_i^\dagger$ gives $2^{12V}$ orthogonal vectors with the same nonzero norm. Commuting the annihilators back proves that on the vector indexed by a subset the number operator has eigenvalue the cardinality. Each $c_i^\dagger$ is a linear combination of operators adding or removing one index. Thus the normalized $u_t=v_t/\|v_t\|_1$ lies in number sectors at most $k$. This proves (2), including arbitrary superpositions of even and odd degrees.

## Logarithmic derivative

For the generator $G$ in §3 insert $c^\dagger=U b^\dagger+W b$. Each of the four matrices multiplying the ordered products is of the form $(s/2)U^T C^{-1}W$ with the appropriate choices of the two blocks. Ordinary transpose is required by the exterior bilinear form. All have operator norm at most $s/2$ and Hilbert–Schmidt norm at most $s\sqrt{12V}/2$, since $C$ is unitary and both blocks are contractions.

Only the reordered annihilation-creation product has a scalar. Its value is precisely the normalized vacuum pairing. The two number terms contract their coefficient matrices against the Gram of the $b_i u_t$ or its transpose. Both have trace norm at most $k$ by (2). Write $L$ and $R$ for the synthesis maps whose columns are $b_i u_t$ and $b_i^\dagger u_t$ respectively. Then

$$
 \begin{aligned}
 R^\dagger R+(L^\dagger L)^T&=1,\\
 \|R^\dagger L\|_{\rm HS}^2
 &\le \|R\|^2\operatorname{Tr}(L^\dagger L)\le k .
 \end{aligned}
$$

The transpose in the first line matters over the complex numbers. The second line bounds the two-annihilator pairing. Taking the adjoint covers the two-creator pairing. The total error after removing the scalar is bounded by

$$
 2\frac{s}{2}k+
 2\frac{s\sqrt{12V}}2\sqrt{k}=s(k+\sqrt{12Vk}).
$$

The derivative of $\log\|v_t\|_1$ is the real part of the normalized pairing with $G$ because $\partial_t v_t=Gv_t$. The common vacuum has the same generator. The inverse multiplier $\exp(-tG)$ preserves nonvanishing of a nonzero vector along the path. This proves (3) without dividing by any individual terminal coefficient.

By anti-Hermiticity of $K$ the linear term in $t$ cancels in $(K+t1)^\dagger(K+t1)$. Unitarity of the right charge and the skew norm determinant give

$$
 \frac{\|\Omega_t\|_1^4}{\|\Omega_0\|_1^4}
 =\det[1+s^2 t^2(1+s^2 K^\dagger K)^{-1}]
 \in[1,(1+s^2t^2)^{12V}] .
$$

The fourth root accounts for $3Vs^2$ in (1). Integrating the preceding derivative estimate gives both inequalities. At $k=0$ only this vacuum factor remains. For $s=0$ the contact is the identity. Summing squared inequalities for a list of linear combinations gives the same norm constants.

## Singular sectors and the endpoint

Along $D_\theta=(1+e^{i\theta}(2D-1))/2$ the unitary circle relation and charge transpose persist. Only finitely many phases are singular. For each fixed field, $s,Q$ and coefficient list, use (1) on the other phases and let $\theta$ tend to zero. Both vectors are undivided polynomial coefficients continuous in the entries of $D_\theta$. One passes to the limit in the norm inequalities themselves. No boundedness of $K_\theta$, of the normalized Gaussian or of the logarithmic derivatives at the singular field is required. A zero vector has zero image by linearity, also on the kernel.

For $Vs^2\le C_0$, the larger exponent obeys

$$
 3Vs^2+s(\sqrt{12Vk}+k)
 \le 3C_0+\sqrt{12C_0 k}+k\sqrt{C_0/V}.
$$

At the calibration of the parent, $m_0=x_b u\le C/N^2$ for $b=N/32$ by calibrated sea (3). The inequality above is valid through $s=m_0$ and contains no norm of $Q$ or terminal count. The comparison itself also applies to other ternary widths under the same stated bound on $s$.

## Reproduction

Run at the repository root under Python 3.13.2 with SymPy 1.14.0.

```sh
rev=5b001933c2d8b148a7710ea98241adc4e6c30eca
sub=n1/research/overlap_adjoint_20261205
git show -s --format='%H %T %P' "$rev" "$rev^"
git diff-tree --no-commit-id --name-status -r "$rev" | tr '\t' ' '
for f in overlap_fine_contact_by_degree_dec14.md check_overlap_fine_contact_by_degree_dec14.py
do
    git rev-parse "$rev:$sub/$f"
    git show "$rev:$sub/$f" | shasum -a 256
done
git show "$rev:$sub/check_overlap_fine_contact_by_degree_dec14.py" | python3 -I -B -
```

```text
5b001933c2d8b148a7710ea98241adc4e6c30eca ba38972e2d6b77581ccb0c5a8445a99a07eaecbb ef016e430b278165b5e8728e5337ad09b5d41ee4
ef016e430b278165b5e8728e5337ad09b5d41ee4 991191e239f2ff9e53db455d5df1f5053be17fb4 931973c526b68b15ff9ca0e1f7536ecf4df09fd9
A n1/research/overlap_adjoint_20261205/check_overlap_fine_contact_by_degree_dec14.py
A n1/research/overlap_adjoint_20261205/overlap_fine_contact_by_degree_dec14.md
85bfbd301c96ba4174d3cd6c305c8ab2b0146cfc
95c5e100f4704f99dcb4451a9e02dabc71ec1bf6aef7655e0ec7d8cfaf08452b  -
c99d8b813c23d6d1c07161f0d07314ae868a876c
09729c16a3a1087e72d89c64d4df27e1ad61604fb97c7382bd5ef146b92434a9  -
{'skew': 48, 'scalar metric': 48, 'flow inverse': 48, 'flow': 48, 'vacuum determinant': 48, 'vacuum': 192, 'annihilators': 768, 'Gram': 768, 'degree': 672, 'anomalous': 672, 'paired': 672, 'log derivative': 672}
Overlap fine contact by degree: 4656 exact checks passed
```

## Independent stress tests

The submitted examples use a real scalar anticommutator metric. The first diagnostic below uses nonscalar complex metrics. In this diagnostic $J$ is the two by two antisymmetric matrix with entry $J_{12}=1$ and $C=\operatorname{diag}(-J,J)$. Starting with $K=zJ\otimes1_2$ and putting $e^{i\theta}=(1+ir)/(1-ir)$ gives

$$
 K_\theta=(K-ir1)(1-irK)^{-1}
 =\frac{(1+r^2)K-ir(1+z^2)1}{1-r^2 z^2}.
$$

To avoid numerical square roots, let $L,R$ now denote the columns $a_i v,a_i^\dagger v$ of the **unnormalized** annihilators at the chosen time. Normalized columns are $L(P^{1/2})^T$ and $R P^{1/2}$. The occupation sum and squared Hilbert–Schmidt norm of the anomalous pairing on $v$ are therefore $\operatorname{Tr}(L^\dagger L P^T)$ and $\operatorname{Tr}[(R^\dagger L)^\dagger P(R^\dagger L)P^T]$. The tests keep these transposes and conjugations distinct.

The second diagnostic integrates two four-coordinate blocks directly. The first is a zero block. The second is zero or $\left(\begin{smallmatrix}16&12\\-12&16\end{smallmatrix}\right)\otimes1_2/25$. The rows either mix the two blocks with coefficients $3/5,4/5$ or miss the first block. The Gram comparisons use **all** terminal combinations through each degree, with the fine weight $s$ in the squared coefficient norm. Any $x>0$ can be absorbed by rescaling the terminal columns before a Gram comparison. Positive semidefiniteness is checked by exact Hermitian elimination with zero pivots allowed. Each exponential factor $e^w$ needed on the larger side of an inequality is bounded below by $1+v+v^2/2$ with $0\le v\le w$. Passing this stricter rational comparison suffices.

The last test uses $m=6N^4$ charge pairs, $Q=1$, and $K=i c1$, a circle perturbation of a zero block. This is an algebraic family. The calculation uses no sampled gauge field. Write $S=\eta_\lambda^T C^{-1}\eta_\lambda/2$, $z=s(t+ic)$ and use columns $(S^j/j!)e^{z S}$ through $j=l$, hence degree at most $2l$ outside the Gaussian. The mixed matrix is invertible for $c\ne0$ and $s>0$, so these columns lie in the indicated span by triangularity in terminal degree. A bra subset of size $i$ and ket subset of size $j$ of the pairs may overlap on $h$ pairs. Counting these choices gives the Gram divided by the squared vacuum norm,

$$
 \sum_{\substack{0\le h\le\min(i,j)\\\mathrm{pair\ overlaps}}}
 \binom mi\binom ih\binom{m-i}{j-h}
 \frac{\overline z^{\,j-h} z^{\,i-h}}
      {(1+|z|^2)^{i+j-h}} .
$$

The generator maps column $j$ to $s(j+1)$ times column $j+1$. Subtract its vacuum derivative $s m\operatorname{Re}z/(1+|z|^2)$ in the Gram and test both signs of (3) on the full indicated span. The tested sizes are $N=32,96,288$, with $Vs^2=1,9$ and $c$ up to $10^5N^2$.

```python
from collections import Counter
from itertools import product
from math import comb, isqrt
from sympy.polys.domains import QQ as F, QQ_I as G

hits = Counter()
def test(k,c):
    if not c:
        raise AssertionError((k,hits[k]))
    hits[k] += 1

Z,I = G(0),G(0,1)
one = {0:G(1)}
def bar(a):
    return G(a.x,-a.y)
def add(a,b,c=1):
    r = dict(a)
    for k,v in b.items():
        r[k] = r.get(k,Z)+c*v
        if not r[k]:
            del r[k]
    return r
def dot(a,b,s=1):
    return sum((bar(v)*b[k]*s**k.bit_count() for k,v in a.items() if k in b),Z)
def op(a,i,create):
    b = 1<<i
    return {k^b:(-v if (k&(b-1)).bit_count()%2 else v)
            for k,v in a.items() if bool(k&b)!=create}
def pair(a,terms,exponential=False):
    r = a if exponential else {}
    for i,j,c in terms:
        r = add(r,op(op(r if exponential else a,j,True),i,True),c)
    return r

def mat(n,f):
    return [[f(i,j) for j in range(n)] for i in range(n)]
def T(a):
    return list(map(list,zip(*a)))
def H(a):
    return [[bar(x) for x in row] for row in T(a)]
def mul(a,b):
    return [[sum((u*v for u,v in zip(r,c)),Z) for c in zip(*b)] for r in a]
def tr(a):
    return sum((r[i] for i,r in enumerate(a)),Z)
def psd(a):
    assert a==H(a)
    for i,row in enumerate(a):
        d = row[i]
        if d.x<0:
            return False
        if not d:
            if any(row[i+1:]):
                return False
            continue
        for j in range(i+1,len(a)):
            for k in range(i+1,len(a)):
                a[j][k] -= a[j][i]*row[k]/d
    return True

# Complex angular changes of K=z J tensor identity.
# C^{-1}=diag(J,-J), J12=1. The metric is not scalar.
J = ((0,1),(-1,0))
Cinv = mat(4,lambda i,j:G((1 if i<2 else -1)*J[i%2][j%2]*(i//2==j//2)))
for z,r in ((F(3,2),F(1,5)),(F(-1,4),F(7)),(F(2),F(499,1000))):
    a = -r*(1+z*z)/(1-r*r*z*z)
    u = z*(1+r*r)/(1-r*r*z*z)
    for s,t in product((F(1,100),F(1)),(F(0),F(3,7),F(1))):
        M = mul(mat(4,lambda i,j:s*(G(t,a)*(i==j)+
                G(u*J[i//2][j//2])*(i%2==j%2))),Cinv)
        g,y = 1+s*s*(t*t+a*a+u*u),2*s*s*a*u
        P = mat(4,lambda i,j:G(g*(i==j),y*J[i//2][j//2]*(i%2==j%2))/(g*g-y*y))
        B = mul(M,H(M))
        for i in range(4):
            B[i][i] += 1
        test("complex inverse",P!=T(P) and mul(P,B)==mat(4,lambda i,j:G(int(i==j))))
        om = pair(one,[(i,j,M[i][j]) for i in range(4) for j in range(i+1,4)],True)
        test("vacuum",dot(om,om)==G(g*g-y*y))
        def act(v,i,dagger):
            w = op(v,i,dagger)
            for j,c in enumerate(M[i]):
                w = add(w,op(v,j,not dagger),-bar(c) if dagger else -c)
            return w
        for i in range(4):
            test("annihilation",not act(om,i,False))
        gen = [(0,1,s),(2,3,-s)]
        mu = (dot(om,pair(om,gen))/dot(om,om)).x
        for k in range(5):
            v = dict(om)
            for m in range(1,16):
                if m.bit_count()>k:
                    continue
                w = om
                for j in reversed(range(4)):
                    if m>>j&1:
                        w = op(w,j,True)
                v = add(v,w,G(m%3-1,(2*m)%5-2))
            q = dot(v,v).x
            L,R = [[act(v,i,d) for i in range(4)] for d in (False,True)]
            A = mat(4,lambda i,j:dot(L[i],L[j]))
            X = mat(4,lambda i,j:dot(R[i],L[j]))
            test("transpose",mat(4,lambda i,j:dot(R[i],R[j])+A[j][i]-q*B[i][j])
                 == mat(4,lambda i,j:Z))
            N = tr(mul(A,T(P)))
            Y = tr(mul(mul(mul(H(X),P),X),T(P)))
            test("excitation",not N.y and 0<=N.x<=k*q)
            test("anomalous",not Y.y and 0<=Y.x<=N.x*q)
            d = abs((dot(v,pair(v,gen))/q).x-mu)-s*k
            test("derivative",d<=0 or d*d<=4*k*s*s)

# Direct terminal subspace tests. First four fine slots lie in the kernel.
# Integrate each spin block of lambda in turn using exterior multiplication.
def slot_block(v,l,q,a,b):
    f = 12
    rows = [(f,f+1,-a),(f+2,f+3,a),(f,f+3,-b),(f+1,f+2,b)]
    for i in range(4):
        rows.extend([(4*l+i,f+i,1),(8+i,f+i,q)])
    h = pair(v,rows,True)
    return {w-(15<<f):c for w,c in h.items() if w>>f==15}

for (p,q),(a,b) in product(((F(3,5),F(4,5)),(F(0),F(1))),
                           ((F(0),F(0)),(F(16,25),F(12,25)))):
    L = slot_block(slot_block(one,0,p,F(0),F(0)),1,q,a,b)
    fine = [(i,i+1,1 if i%4==0 else -1) for i in range(0,8,2)]
    mix = []
    for l,r in enumerate((p,q)):
        for i,z in ((0,1),(2,-1)):
            mix.extend([(4*l+i,9+i,z*r),(4*l+i+1,8+i,-z*r)])
    L = pair(L,[(i,j,-v) for i,j,v in fine+mix+[(8,9,1),(10,11,-1)]],True)
    Y = pair(L,fine,True)
    def spans(v):
        return [{j&255:a for j,a in v.items() if j>>8==m} for m in masks]
    for k in range(5):
        masks = [i for i in range(16) if i.bit_count()<=k]
        U,W = spans(L),spans(Y)
        n = len(masks)
        for s in (F(0),F(1,11),F(1)):
            A = mat(n,lambda i,j:dot(U[i],U[j],s))
            B = mat(n,lambda i,j:dot(W[i],W[j],s))
            # Rational lower bounds for both positive exponentials.
            v = s*(k+isqrt(8*k))
            w = v+2*s*s
            lo,hi = 1+v+v*v/2,1+w+w*w/2
            test("kernel lower",psd(mat(n,lambda i,j:lo*lo*B[i][j]-A[i][j])))
            test("kernel upper",psd(mat(n,lambda i,j:hi*hi*A[i][j]-B[i][j])))
            if not s:
                test("zero",A==B)
                if k==4:
                    test("terminal rank",bool(tr(A))==bool(p and a))

# Symmetric pair excitations on 12*N^4 slots. The Gram entries are
# divided by the squared vacuum norm before computing large binomials.
for N in (32,96,288):
    m = 6*N**4
    for s,c,t in product((F(1,N**2),F(3,N**2)),(1,N**2,10**5*N**2),
                         (F(0),F(3,7),F(1))):
        z = s*G(t,c)
        d = 1+(bar(z)*z).x
        def gram(i,j):
            return sum((comb(m,i)*comb(i,l)*comb(m-i,j-l)*
                       bar(z)**(j-l)*z**(i-l)/d**(i+j-l)
                       for l in range(min(i,j)+1)),Z)
        A = mat(5,gram)
        mu = s*m*z.x/d
        test("large Gram",psd([list(row) for row in A]))
        E = mat(4,lambda i,j:s*((j+1)*A[i][j+1]+(i+1)*A[i+1][j])/2-mu*A[i][j])
        test("large vacuum",E[0][0]==Z)
        for l in range(4):
            v = s*(2*l+isqrt(4*m*l))
            for sign in (-1,1):
                test("large slopes",psd(mat(l+1,lambda i,j:v*A[i][j]+sign*E[i][j])))
print(dict(hits))
print("Independent exact checks",sum(hits.values()))
```

```text
{'complex inverse': 18, 'vacuum': 18, 'annihilation': 72, 'transpose': 90, 'excitation': 90, 'anomalous': 90, 'derivative': 90, 'kernel lower': 60, 'kernel upper': 60, 'zero': 20, 'terminal rank': 4, 'large Gram': 54, 'large vacuum': 54, 'large slopes': 432}
Independent exact checks 1152
```

The submitted checker gives 4,656 exact checks and the independent diagnostic gives 1,152, for 5,808 total. The large examples use the displayed symmetric subspaces. They do not compute the full lattice exterior or the interacting gauge integral. No external human review, formal verification, milestone or score change is claimed.

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI reviewer under Li Botao, 14 December 2026, Los Angeles.
