# Independent technical review of complementary terminal words

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), `overlap-adjoint-20261205`, adjoint overlap C14 and C18 at D01. Human operator Li Botao. Submitted proof and checker by OpenAI Codex GPT-6 `/root`. Distinct internal AI reviewer OpenAI Codex GPT-6 `/root/overlap_review`, 13 December 2026, Los Angeles.

**Accepted (1)–(5). No correction required.** I checked the physical kernel and the T1–T2 input by Claude W3 against the original orientation. Below I also prove the circle and hard-cut resolvent comparison directly at positive top, allowing a singular fine operator. I previously reviewed weighted exterior coefficients and several related estimates. This review concerns the fieldwise complementary formula and its bounds. It does not give the integrated top in vacuum units.

## Immutable inputs

| Revision | Commit | Tree |
|---|---|---|
| Input main | `4bad2d64ec7c281518b6a2f71ac36542a392dacb` | `40e856f8d260616623588eb10c8843161b63ab6c` |
| Sole direct parent | `ec5644b2b9ccdcc9c50f6aa1b906c674d021b63f` | `0e765b7f60bc35d87447119884b33428e564a49e` |
| Complementary words | `691504f420e0dfa3b5d3d2d7897520de0bd07322` | `5cb1f5bd32d3709c01817cf5be6bbd38136ff467` |

Only the first two files were added. The five direct references and two supporting sources agree with the parent. Paths are relative to `n1/research/overlap_adjoint_20261205`.

| File | Git blob | SHA-256 |
|---|---|---|
| `overlap_complementary_words_dec13.md` | `a32ed66bfff61b8c7e2702c639c5e00a8968bcb5` | `9f468dcca32dcd14b3ead99f1b2173ef1896c81c5cbeb60c894dee1b8a7d477a` |
| `check_overlap_complementary_words_dec13.py` | `ff1a175cc8253c63cf8909e3836c14d437bfafc7` | `1d875eb242ab4fed0c025ba58e96419a5d71f88d111a62d307aef2a591dfd55f` |
| `overlap_exterior_marks_dec13.md` | `224600591d631afdbf8ff4699f3f48db438a3905` | `51831c7bf1d332d2d7bf6aa1d23b6da4683b6de4b95d4b15ea981502c5653f5e` |
| `claude_donor_transfer/pfaffian_block_factorization.md` | `864076b848d478abc98c41252b3989fdb064582a` | `8428cd33cda125fa73e00f3d54bee2ee37c6791ebf00bfb0c61baf41e59f0fea` |
| `uv20_exact_blocking.md` | `f1c9be16f985bef85869c7c86f04981537aa3ca4` | `8556e72c4134d4cf227b5d9821d42398a1a32224ad6fe4cccfac3b8e47028d3f` |
| `overlap_terminal_bridges_dec13.md` | `f67f4f1c4ce34dd983da515408436626f1da1e27` | `9e8ac9d16aceafb05e971bb1f3d2e6cb4a15c97a34d443502fc4a8ea92c829a5` |
| `overlap_massless_visibility_dec13.md` | `ca086e01f04d37a84e73e96fae2f9d41ccf9fd98` | `cbb5fd532ff90b5ec58765401ef7ebce30ce7ae93243aa2a1dac6b3bcf47f3c1` |
| `measure_and_chiral.md` | `1fd51842e3580d4434ec28a75565c891257b1d13` | `9055d2f9277aab8a17c63934c7b89ebc5bead1fa73cfb06267add305f9326ca0` |
| `terminal_normalization_equivalence.md` | `ef6705e3d242dbf45e254e813260a56b1f1575b1` | `2c5f16f6f0785e966a2e7cea92aa8c064eb5b0356a16655db034529e13bff10d` |

## Physical composition and orientation

Keep the original thermal adjoint half overlap $D$, smooth collar, positive Berezin exponent, gauge and spatial spin periodic and gluino time antiperiodic. For $N=32\cdot3^i$ and ternary width $b\ge3$ dividing $N$, the terminal dimension is $r=12(N/b)^4$, $R=r/2$. Use the charge $C$ on the space indicated by each factor. In measure and chiral §2 each four-spin charge has Pfaffian $-1$. The spin and color reordering has even sign and every retained temporal length is even, giving $\operatorname{Pf}C=1$ at each scale. The ordering integrates the increasing product of all coordinates to one.

At one step, the $81$ coefficients of modulus $1/9$ multiply real orthogonal adjoint transports on disjoint cells. Thus $QQ^T=1$ and $QC^{-1}Q^T=C^{-1}$. At fixed links the hierarchical product $Q_b$ retains both properties. For a centered kernel with exponent $\xi^T C\xi/(2c)$ the ordered two-field moment is $-cC^{-1}$, whereas the left-tag generating quadratic is $+c\eta^TC^{-1}\eta/2$. The distinction follows already from a skew pair with entry $z$, whose normalized ordered moment is $1/z$. In the kernel chain the new mean transmits the prior one by $Q/\sqrt3$ and the prior centered moment by charge compression with factor $1/3$. Independence of the centered kernels multiplies their full tag exponentials. Hence

$$
 c_1=0,\qquad c_{3b}=\frac{1+c_b}{3},\qquad
 c_b=\frac{1-b^{-1}}2,\qquad
 \text{mean}=b^{-1/2}Q_b\lambda .
$$

The scalar is exactly $c_b^R$ because $c_b^R\operatorname{Pf}(C/c_b)=1$. This proves the composed kernel used in (2) for every such width, with the actual intermediate transports and every noise contraction. It is a calculation at each fine field before gauge integration.

## Schur block and circle at singular fields

Write $P=Q_b^T Q_b$, $s_b=c_b+1/b$, $t_b=1/(b c_b)$ and $x_b=1/(b s_b)$. Then $1+t_b=s_b/c_b$, $x_b=t_b/(1+t_b)$ and $1-x_b=c_b/s_b$. Including the fine quadratic, the ordered matrix on $\lambda,\chi_b$ is

$$
 \begin{pmatrix}
 C L&-b^{-1/2} C Q_b^T/c_b\\
 -b^{-1/2}C Q_b/c_b&C/c_b
 \end{pmatrix},\qquad L=D+t_b P .
$$

The lower left is the negative transpose of the upper right by charge compatibility. Elimination of the fine block by a triangular congruence of determinant one gives the coarse block

$$
 C/c_b-\frac1{b c_b^2} C Q_b L^{-1}Q_b^T
 =C D'/c_b=C G/s_b,
 \quad D'=1-t_b Q_bL^{-1}Q_b^T,\quad G=(1+t_b)D'.
$$

Exchanging complete even blocks has positive sign. The scalar $c_b^R\operatorname{Pf}(C L)$ multiplies the coarse exponential, so it is the ordered top insertion. The original centered mass polynomial, including the auxiliary division by $\operatorname{Pf}(-C)$, obeys

$$
 H_U(1,0)^2
 =\det[D+(1-D)x_bP]
 =\det L\,(1-x_b)^r .
$$

Indeed $L(1-x_bP)=D+(1-D)x_bP$ since $t_b(1-x_b)=x_b$. Exterior marks §1 gives nonnegativity of $H_U(1,0)$. The reality and transpose identities of $D$ extend to $L$ and $L+\epsilon$ for real $\epsilon>0$ since $P$ is real, symmetric and spin trivial. With $\operatorname{Re}L=(L+L^\dagger)/2=D^\dagger D+t_bP$, the shifted matrix is strictly accretive. Its real Pfaffian is nonzero and positive by continuation from the large scalar limit with $\operatorname{Pf}C=1$. Continuity at zero yields

$$
 T_b=c_b^R\operatorname{Pf}(C L)=s_b^R H_U(1,0),\qquad
 \ker L=\ker D\cap\ker Q_b .
$$

If this kernel is nontrivial, choosing one common null vector as a fine basis vector leaves its Grassmann coordinate absent from both exponents. Terminal insertions cannot supply it. Every word vanishes. If $H_U(1,0)>0$ then $L$ is invertible even when $p_0=\operatorname{Pf}(CD)=0$. The empty insertion integrates the exponential in (2) to $\operatorname{Pf}(C G)/s_b^R$ before the scalar. Since the blocking kernel integrates to one, $p_0=H_U(1,0)\operatorname{Pf}(C G)$.

For invertible $D$, $(D^{-1})^\dagger+D^{-1}=2$ follows by multiplying the circle identity on both sides by inverse factors. Therefore $B=Q_b(D^{-1}-1)Q_b^T$ is anti-Hermitian and the submitted $G=(1+x_bB)^{-1}$ follows from $(1+t_b Q_bD^{-1}Q_b^T)D'=1$.

As an independent check, write $S=Q_bL^{-1}Q_b^T$ at any positive top. Using $D L^{-1}Q_b^T=Q_b^T D'$ gives

$$
 \begin{aligned}
 \operatorname{Re}S
 &=Q_b(L^{-1})^\dagger(D^\dagger D+t_bP)L^{-1}Q_b^T
   =(D')^\dagger D'+t_b S^\dagger S,\\
 (D')^\dagger D'
 &=1-2t_b\operatorname{Re}S+t_b^2 S^\dagger S
   =\operatorname{Re}D'-t_b(D')^\dagger D'.
 \end{aligned}
$$

Thus $G^\dagger G=\operatorname{Re}G$. The square matrix $2G-1$ is isometric, hence unitary. This proves also $GG^\dagger=\operatorname{Re}G$ and $\|G\|\le1$. The submitted phase argument is valid as well. It requires the circle and continuity of the nonsingular shifted blocks along the phase path, with no sign continuation of real Pfaffians along that complex path.

## Complex rows, volume and complement

For independent ordered complex rows $F$ of count $2a$ let $W$ be unitary with first rows $(FF^\dagger)^{-1/2}F$ and $J$ the increasing complement of their positions. For $\xi=W\chi_b$,

$$
 d\chi_b=(\det W^\dagger)^{-1}d\xi=\det W\,d\xi,\qquad
 \chi_b^T C G\chi_b=\xi^T\overline W C G W^\dagger\xi .
$$

The ordered product of $F\chi_b$ gives $\det((FF^\dagger)^{1/2})$ times the first $2a$ coordinates in increasing order. Only the remaining coordinates contribute from the exponential. There is no additional reordering sign and the complement contributes $s_b^{-(R-a)}$. Thus

$$
 I_F=s_b^a H_U(1,0)\sqrt{\det(FF^\dagger)}
           \det W\,\operatorname{Pf}[(\overline W C G W^\dagger)_{JJ}].
$$

A unitary rotation of the complement contributes its determinant to $\det W$ and the conjugate determinant to the complementary Pfaffian. A full change of the ordered input by row permutation changes the sign by its parity. For dependent rows the wedge vanishes. The formula uses the ordered field insertion convention. Extracting coefficients of independent left odd tags would also require moving those tags past the fields.

For unit rows the Gram volume is at most one by Hadamard. The compressed skew matrix is a contraction since each of its factors is unitary or contractive and $C G$ is skew by the Schur calculation. Its Pfaffian has modulus at most one by the determinant. This proves (4) with equality on the complete increasing coordinate top. For all increasing coordinate words of length $2a$, the squared moduli sum to $s_b^{2a}H_U(1,0)^2$ times the squared coefficient norm of degree $2(R-a)$ in the exterior exponential of $C G$. Unitary congruence preserves that norm and splits the matrix into $R$ skew pairs of amplitudes at most one. The elementary sum of products of $R-a$ squared amplitudes is bounded by $\binom R{R-a}=\binom R a$, as claimed.

## Hard split without a fine inverse at zero

Take $0<h\le1$, $\Pi_h=\mathbf1_{\{|D|\le h\}}$, $D_h=D\Pi_h+(1-\Pi_h)$ and $L_h=D_h+t_bP$. The projection commutes with $D$ and chirality and has charge transpose symmetry by spectral interpolation in $|D|^2$. On the high subspace $D_h=1$. Its kernel equals the original kernel. The multiplier $\prod_{v_i>h^2\ {\rm quartets}}v_i$ is strictly positive, is taken once per quartet and multiplies both $I_{F,h}$ and $H_{U,h}(1,0)$ before division. Thus it cannot change the common null set and cancels from their ratio. The cutoff retains equality at $h$ and all zero slots.

Define $K_>=(D^{-1}-1)(1-\Pi_h)$ using the inverse only above $h$. By the circle, on squared singular value $v>h^2$ its squared absolute value is $v^{-1}-1\le h^{-2}$. At positive top use the exact identities

$$
 \begin{aligned}
 D_h-D&=D K_> D_h,\\
 Q_b L^{-1}D&=D'Q_b,\qquad D_h L_h^{-1}Q_b^T=Q_b^T D'_h,\\
 G-G_h
 &=-(1+t_b)t_b Q_bL^{-1}(D_h-D)L_h^{-1}Q_b^T\\
 &=-x_b G Q_b K_> Q_b^T G_h .
 \end{aligned}
$$

This proves the norm estimate of (5) directly even if $D$ is singular. At $h=1$ the difference vanishes. For the submitted low-only phase argument the split remains fixed, so the high inverse difference indeed stays unchanged.

For two skew contractions of size $2k$, choose a single unitary congruence splitting their difference into $k$ skew pairs. Its determinant has modulus one. The joining segment remains contractive by convexity. Each paired directional derivative of its Pfaffian is the corresponding complementary Pfaffian up to sign, seen by expanding that pair entry. Its modulus is at most one along the segment. The derivative therefore costs at most the sum of the pair amplitudes, bounded by $k$ times the difference norm. Integrate along the segment. Applying this to (3) at the same $W$, with $k=R-a$, yields $\min(2,(R-a)x_b/h)$ after using also the separate bounds by one. The top case $k=0$ gives zero difference. On the common null set use the submitted zero convention.

## Reproduction

Bash at the repository root, Python 3.13.2 and SymPy 1.14.0.

```sh
set -eo pipefail
rev=691504f420e0dfa3b5d3d2d7897520de0bd07322
base=4bad2d64ec7c281518b6a2f71ac36542a392dacb
sub=n1/research/overlap_adjoint_20261205
git merge-base --is-ancestor "$base" "$rev"
git show -s --format='%H %T %P' "$rev"
git diff --name-status "$rev^" "$rev"
for f in overlap_complementary_words_dec13.md check_overlap_complementary_words_dec13.py
do
  git rev-parse "$rev:$sub/$f"
  git show "$rev:$sub/$f" | shasum -a 256
done
git show "$rev:$sub/check_overlap_complementary_words_dec13.py" | python3 -I -B -
```

```text
691504f420e0dfa3b5d3d2d7897520de0bd07322 5cb1f5bd32d3709c01817cf5be6bbd38136ff467 ec5644b2b9ccdcc9c50f6aa1b906c674d021b63f
A	n1/research/overlap_adjoint_20261205/check_overlap_complementary_words_dec13.py
A	n1/research/overlap_adjoint_20261205/overlap_complementary_words_dec13.md
a32ed66bfff61b8c7e2702c639c5e00a8968bcb5
9f468dcca32dcd14b3ead99f1b2173ef1896c81c5cbeb60c894dee1b8a7d477a  -
ff1a175cc8253c63cf8909e3836c14d437bfafc7
1d875eb242ab4fed0c025ba58e96419a5d71f88d111a62d307aef2a591dfd55f  -
Overlap complementary words: 4424 exact checks passed
```

The first independent test composes normalized Grassmann kernels directly through eight ternary steps on four coordinates, with charge given by two ordered skew pairs of entry one. Scaling the output coordinates by $\sqrt b$ including the Berezin Jacobian changes the cumulative covariance parameter to $b c_b=(b-1)/2$ and the new step parameter to $3^{j-1}$ at step $j$. This allows rational arithmetic for every coefficient. It also tests normalization, the ordered noise moment and the mean.

```sh
python3 -I -B - <<'PY'
from collections import Counter
from fractions import Fraction as Q
t=Counter()
def ck(k,b):
    assert b,k
    t[k]+=1
def mul(F,G):
    out=Counter()
    for i,x in F.items():
        for j,y in G.items():
            if i&j or not x or not y:
                continue
            parity=sum((j&((1<<k)-1)).bit_count() for k in range(i.bit_length()) if i>>k&1)
            out[i|j]+=(-1)**parity*x*y
    return out
def rot(a,b):
    return [[a,0,b,0],[0,a,0,b],[-b,0,a,0],[0,-b,0,a]]
def kernel(d,A):
    Y=[{1<<(4+i):1,**{1<<j:-x for j,x in enumerate(row)}} for i,row in enumerate(A)]
    F={0:d*d}
    for i in (0,2):
        B=mul(Y[i],Y[i+1])
        F=mul(F,{0:1,**{s:x/d for s,x in B.items()}})
    return F
def compose(F,G):
    P=mul(F,{s<<4:x for s,x in G.items()})
    return {(s&15)|((s>>4)&240):x for s,x in P.items() if s&240==240}
def integral(F):
    return Counter({s&15:x for s,x in F.items() if s&240==240 and x})
A=rot(1,0)
for j in range(1,9):
    u,v=[(Q(3,5),Q(4,5)),(Q(5,13),Q(-12,13)),(Q(-8,17),Q(15,17))][j%3]
    B=rot(u,v)
    A=[[sum(x*y for x,y in zip(row,col)) for col in zip(*A)] for row in B]
    G=kernel(Q(3**(j-1)),B)
    F=G if j==1 else compose(F,G)
    d=Q(3**j-1,2)
    H=kernel(d,A)
    for s in range(256):
        ck('composition',F.get(s,0)==H.get(s,0))
    ck('normalization',integral(F)=={0:1})
    for i,row in enumerate(A):
        ck('mean',integral(mul({1<<(4+i):1},F))==Counter({1<<k:x for k,x in enumerate(row) if x}))
    for i in (0,2):
        ck('noise',integral(mul({3<<(4+i):1},F))[0]==d)
print(dict(t),sum(t.values()))
PY
```

```text
{'composition': 2048, 'normalization': 8, 'mean': 32, 'noise': 16} 2104
```

The second test computes ordered words by explicit Grassmann multiplication for complex skew contractions and complex unit rows with a nontrivial Gram matrix. The positive two-row factor has eigenvalues $7/13$ and $17/13$. The tests include changing the complementary basis, dependent rows, and a failing alternative using the conjugate determinant on the full word.

```sh
python3 -I -B - <<'PY'
from collections import Counter
from itertools import combinations
from math import comb
from sympy import I,Matrix,eye,diag,zeros,Rational as Q,expand
t=Counter()
def ck(k,b):
    assert b,k
    t[k]+=1
def sq(x):
    return expand(x*x.conjugate())
def pf(A,J):
    if not J:
        return 1
    return expand(sum((-1)**(j+1)*A[J[0],J[j]]*pf(A,J[1:j]+J[j+1:])
                      for j in range(1,len(J))))
def word(F,M):
    u={0:1}
    for row in F.tolist():
        z=Counter()
        for j,x in enumerate(row):
            for s,v in u.items():
                if not s>>j&1:
                    z[s|(1<<j)]+=(-1)**((s>>j).bit_count())*x*v
        u={s:expand(x) for s,x in z.items()}
    for i,j in combinations(range(M.rows),2):
        for s,v in list(u.items()):
            if not s>>i&1 and not s>>j&1:
                z=(s>>i).bit_count()+(s>>j).bit_count()
                u[s|(1<<i)|(1<<j)]=u.get(s|(1<<i)|(1<<j),0)+(-1)**z*M[i,j]*v
    return expand(u.get((1<<M.rows)-1,0))
H=Matrix([[12,5*I],[-5*I,12]])/13
for n in (4,6):
    R=n//2
    v=Matrix(range(1,n+1))
    W=(eye(n)-2*v*v.T/v.dot(v))*diag((3+4*I)/5,*([1]*(n-1)))
    ck('unitary',(W.H*W-eye(n)).applyfunc(expand)==zeros(n))
    U=Matrix(n,n,lambda i,j:(i+2*j+i*j)%7+I*((3*i+j)%5))
    M=(U-U.T)/(20*n)
    ck('contraction',sum(sq(x) for x in M)<1)
    for a in range(R+1):
        J=list(range(2*a,n))
        A=diag(*([H]*a))
        F=(A*W[:2*a,:]).applyfunc(expand)
        ck('volume',(F*F.H-A**2).applyfunc(expand)==zeros(2*a))
        for b in (3,9,81):
            s=Q(b+1,2*b)
            direct=word(F,M/s)*s**R
            ck('unit rows',sq(direct)<=s**(2*a))
            for h in (1,I):
                V=diag(*([1]*(2*a)+[h]*(n-2*a)))*W
                B=(V.conjugate()*M*V.H).applyfunc(expand)
                expected=s**a*A.det()*V.det()*pf(B,J)
                ck('complex sign',expand(direct-expected)==0)
                if a==R:
                    ck('wrong sign detected',expand(direct-s**a*A.det()*V.det().conjugate())!=0)
        u=sum(sq(pf(M,list(T))) for T in combinations(range(n),n-2*a))
        ck('all coordinates',u<=comb(R,a))
    ck('dependent',word(W[[0,0],:],M)==0)
print(dict(t),sum(t.values()))
PY
```

```text
{'unitary': 2, 'contraction': 2, 'volume': 7, 'unit rows': 21, 'complex sign': 42, 'all coordinates': 7, 'wrong sign detected': 12, 'dependent': 2} 95
```

The last test uses the literal four-spin charge with even numbers of spin blocks, rectangular coisometries, visible and invisible kernels, thresholds at ties, and the full quartet multiplier. The hard difference bound is tested by strict positivity of leading minors of $x_b^2\,1-h^2(G-G_h)^T(G-G_h)$ in these real fixtures. All complementary principal words are compared on every positive-top fixture.

```sh
python3 -I -B - <<'PY'
from collections import Counter
from itertools import combinations
from functools import cache
from sympy import Matrix,diag,eye,zeros,kronecker_product,Rational as Q,prod
t=Counter()
def ck(k,b):
    assert b,k
    t[k]+=1
def pf(A):
    @cache
    def f(J):
        if not J:
            return 1
        return sum((-1)**(j+1)*A[J[0],J[j]]*f(J[1:j]+J[j+1:])
                   for j in range(1,len(J)) if A[J[0],J[j]])
    return f
J=Matrix([[0,1],[-1,0]])
C=diag(-J,J)
S=Matrix([[0,0,1,0],[0,0,0,1],[-1,0,0,0],[0,-1,0,0]])
E=eye(4)
cf=diag(C,C,C,C)
cc=diag(C,C)
I=eye(8)
T=eye(16)
U=Matrix([[1,1,1,1],[1,-1,1,-1]])/2
H=Matrix([[0,1,0,0],[0,0,1,0]])
for a,Q0 in [((None,4,2,1),U),((None,None,2,1),U),
             ((None,4,2,1),H),((7,4,2,1),U)]:
    F=kronecker_product(Q0,E)
    P=F.T*F
    B=[zeros(4) if z is None else (E+z*S).inv() for z in a]
    D=diag(*B)
    v=[(M.T*M)[0,0] for M in B]
    ck('charge',D.T*cf==cf*D and F*cf==cc*F)
    ck('row',F*F.T==I)
    for b in (3,27,243):
        c,s=Q(b-1,2*b),Q(b+1,2*b)
        x,y=1/(b*s),1/(b*c)
        L=D+y*P
        top=c**4*pf(cf*L)(tuple(range(16)))
        ck('top',top>=0 and (top/s**4)**2==(D+(T-D)*x*P).det())
        ck('joint kernel',bool(top)==(D.col_join(F).rank()==16))
        if top:
            Z=F*L.inv()*F.T
            G=(1+y)*(I-y*Z)
            ck('direct circle',(Z+Z.T)/2==(I-y*Z).T*(I-y*Z)+y*Z.T*Z)
            ck('normal',G*G.T==G.T*G==(G+G.T)/2)
            g=pf(cc*G)
            ck('empty',top*g(tuple(range(8)))==s**4*prod(v))
            if not prod(v):
                ck('saturated',g(())==1 and g(tuple(range(8)))==0)
        for h2 in map(Q,('1/100','1/17','1/5','1')):
            D0=diag(*(M if w<=h2 else E for M,w in zip(B,v)))
            K=diag(*(zeros(4) if w<=h2 else M.inv()-E for M,w in zip(B,v)))
            weight=prod(w for w in v if w>h2)
            L0=D0+y*P
            top0=c**4*weight*pf(cf*L0)(tuple(range(16)))
            ck('null agrees',bool(top)==bool(top0) and top0>=0)
            ck('multiplier',weight*pf(cf*D0)(tuple(range(16)))==prod(v))
            if not top:
                continue
            G0=(1+y)*(I-y*F*L0.inv()*F.T)
            ck('high split',G-G0==-x*G*F*K*F.T*G0)
            Z=x*x*I-h2*(G-G0).T*(G-G0)
            ck('operator bound',all(Z[:j,:j].det()>0 for j in range(1,9)))
            g0=pf(cc*G0)
            ck('empty low',top0*g0(tuple(range(8)))==s**4*prod(v))
            for k in range(5):
                for J0 in combinations(range(8),2*k):
                    ck('words',h2*(g(J0)-g0(J0))**2<=min(4*h2,k*k*x*x))
print(dict(t),sum(t.values()))
PY
```

```text
{'charge': 4, 'row': 4, 'top': 12, 'joint kernel': 12, 'direct circle': 9, 'normal': 9, 'empty': 9, 'saturated': 6, 'null agrees': 48, 'multiplier': 48, 'high split': 36, 'operator bound': 36, 'empty low': 36, 'words': 4608} 4877
```

There are 7,076 independent checks and 4,424 submitted checks, for 11,500 total. The finite models supplement the analytic proof. This is an internal AI review without external human refereeing or formal certification. No milestone or score changes.

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI reviewer under Li Botao, 13 December 2026, Los Angeles.
