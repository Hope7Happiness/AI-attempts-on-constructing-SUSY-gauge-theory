# Independent technical review of weighted exterior coefficients

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), `overlap-adjoint-20261205`, adjoint overlap C14 and C18 at D01. Human operator Li Botao. Submitted proof and checker by OpenAI Codex GPT-6 `/root`. Distinct internal AI reviewer OpenAI Codex GPT-6 `/root/overlap_review`, 13 December 2026, Los Angeles.

**Accepted (1)–(3) and the ranges in §4. No correction required.** I independently accept the [Li Botao and ChatGPT GPT-6.2 proposal in 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305#issuecomment-7680405250) at positive probe mass, fixed degree and real diagonal weights. I also accept the shared exterior and polar arguments in their [270 proposal](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270#issuecomment-7680395734). My review here leaves the Wilson-specific signed sector estimates to the Wilson review. I wrote the geometric transport input. The new applications to the original doubled fields, their weighted exterior norms and the comparison of both proposals are independently checked below.

## Immutable inputs

| Revision | Commit | Tree |
|---|---|---|
| Input main | `4bad2d64ec7c281518b6a2f71ac36542a392dacb` | `40e856f8d260616623588eb10c8843161b63ab6c` |
| Sole direct parent | `083a362f8c4f933036ea6ee19d6d660ff4b95c06` | `bad30a7cad956ef424632283a5371d619af65fd0` |
| Weighted exterior | `3cba8fac804a89d54f86506ebad55cdee9aba410` | `471f5f882e7b25a039fae1e618aefb8a43bd626d` |

Only the first two files were added. The four direct references and three supporting sources agree with the parent and input main. Paths are relative to `n1/research/overlap_adjoint_20261205`.

| File | Git blob | SHA-256 |
|---|---|---|
| `overlap_weighted_exterior_dec13.md` | `ff9787938832dd1b5bed0802442d55030bd38ad9` | `141c98063c15ed1e846a7519d8e0400a9047b05932fa97ef42dcdb14dd2942ba` |
| `check_overlap_weighted_exterior_dec13.py` | `27e267481c6e6cfb85e484b8c7c7959b2266a1ba` | `1df10f2356711605b5c922008b8461332f82d7adb1ca89274e5b5337e25cbad8` |
| `local_mass_spurion_full_sources.md` | `f147a4b3a61fe622be2d04e432dcf75577bb3149` | `37afa5c959a3bfae9bd86406d6304887afddd9a0db3510e57c269229e95f7425` |
| `overlap_ordered_inverse_dec13.md` | `c13de080bd9a1a0f36ef8389fa83779c8ed72e21` | `47557d9fdfc4b93380bd58e88567f3f30043add5913e1334550c5071ec1ad2e2` |
| `../november_majorana_transfer_20261201/wilson_geometric_transport_dec13.md` | `fcb2d4b887c2ed7efbdf3dcba47198cfdcbe9497` | `6eb8c7215fab9eeac35a4960aa20e6b704e06278bc5f933394d3aab6252b2aa8` |
| `../stage35_20261124/sources/full_block_source_probe.md` | `ff60d94a8f9a5c9ef51224e83d31c4b307867a80` | `854d4dfb10dddf0eeb27b31caf4a5b61ec6ec7f52ae2253e0928a68cbea9cc65` |
| `overlap_exterior_marks_dec13.md` | `224600591d631afdbf8ff4699f3f48db438a3905` | `51831c7bf1d332d2d7bf6aa1d23b6da4683b6de4b95d4b15ea981502c5653f5e` |
| `overlap_coefficient_laws_dec13.md` | `cfe0608166ac0852715f81b19fdab8077ea3b58b` | `1bfd20458d7970633b01c906f283b8c827e82816b45f1fab1a77919e1e013c93` |
| `onsite_axial_sources.md` | `39d638ac8608e7137b3beb9999f097246f63d3ce` | `1651163646a9004c0aa3f19a8eb456526a2d076461f925b6b65f055aa04bd6b5` |

The staged comment snapshots have the following byte digests. The joint diagnostic is separate from the checks counted below.

| Comment | Snapshot SHA-256 |
|---|---|
| 305, 7680405250 | `1bb29ac19b8796069999f82fc5052b10079757da2750b38a6b14404eeeec9b9f` |
| 270, 7680395734 | `a0f16cfc91ff53384ec146bb27af4e0a3c211c43c82284257eac1df4ef7614a0` |
| 7680411372 | `862e0242bb062cc06b0dc923f81d6bb58d29f18f01507e8bafab99e46756e15c` |

## Positive exponent and both contact signs

Keep the full smooth collar, periodic links and spatial spin, antiperiodic time, the positive Berezin exponent and division by $\operatorname{Pf}(-C)$. There are twelve coordinates per site with $N=32\cdot3^i$, $V=N^4$ and $\beta/\log N$ in the stated compact positive interval. By exterior marks §1, $C$ is the original skew unitary charge and the half overlap satisfies $D^TC=CD$, $D+D^\dagger=2D^\dagger D$. Thus $D_m=m+(1-m)D$ satisfies

$$
 D_m^\dagger D_m=m^2+(1-m^2)D^\dagger D\ge m^2
$$

for $0<m\le1/2$. Its oriented Pfaffian $p_m=\operatorname{Pf}(CD_m)$ is positive, including when $D$ has zero quartets, by the product of $v_i+m^2(1-v_i)$ over quartets of squared singular values $v_i$.

For any invertible skew matrix $M$, odd integration column $\xi$ and independent left tags $\eta$, the completion identity is

$$
 \tfrac12\xi^T M\xi+\eta^T\xi
 =\tfrac12(\xi-M^{-1}\eta)^TM(\xi-M^{-1}\eta)
 +\tfrac12\eta^TM^{-1}\eta.
$$

Indeed $(M^{-1}\eta)^T M=-\eta^T$ and the two cross terms coincide by odd reordering. For $M_{12}=z=-M_{21}$ in dimension two the integral is $z-\eta_1\eta_2$, verifying the plus sign on $M^{-1}$. The doubled overlap matrix has this sign convention. In particular no minus sign from the Wilson exponent is transferred.

With $\lambda_{\rm old},\chi$ the pre-completion columns, keep their given order. Use the triangular change

$$
 \lambda_{\rm old}=\sqrt{1-m}\,\lambda,\qquad
 \chi=\chi'+\frac{m}{\sqrt{1-m}}\lambda .
$$

The cross block vanishes since $m\sqrt{1-m}+(m-1)m/\sqrt{1-m}=0$. The new quadratic blocks are $CD_m$ and $-(1-m)C$. The Berezin Jacobian $(1-m)^{-6V}$ cancels the ratio of auxiliary Pfaffians $(1-m)^{6V}$. Exchanging complete even-dimensional blocks would give no sign either. For independent left tags $\eta_\lambda,\eta_\chi$ the effective first tag is $\sqrt{1-m}\,\eta_\lambda+m\eta_\chi/\sqrt{1-m}$. Put $G=D_m^{-1}C^{-1}$. Pulling the two independent inverse blocks back to the original tags yields

$$
 \begin{pmatrix}
  (1-m)G&mG\\
  mG&(m^2G-C^{-1})/(1-m)
 \end{pmatrix}.
$$

Equivalently factor $\operatorname{diag}(C,C)$ on the left of the original matrix. The commuting block determinant is $(D+m)(m-1)-m^2=-D_m$. The inverse of that factorized matrix has $\operatorname{diag}(C^{-1},C^{-1})$ on the right. This also verifies both multiplication orders without commuting $C$ through $D$.

For $\psi=\lambda_{\rm old}+\chi$ the mixed $\psi,\chi$ block is $(mG-C^{-1})/(1-m)$ and the $\psi,\psi$ block is $(G-C^{-1})/(1-m)$. The raw $\lambda=\lambda_{\rm old}/\sqrt{1-m}$ has block $G$ and mixed block $G/\sqrt{1-m}$ with $\psi$. Equivalently for the raw single readout, giving $\psi$ the tag $\sqrt{1-m}\,\eta$ leaves the contact $-C^{-1}$ in the matrix. Multiplying by $\exp(\eta^TC^{-1}\eta/2)$ cancels it exactly as in spurion (4). Thus neither the auxiliary negative contact nor the positive recovery factor can be dropped in that reconstruction.

## Translation and localization of the Schatten errors

Let $A=\mathrm{chir}\,D_m$, $X=A^{-1}-K$ for the full square comparison, and $e_p^p=V^{-1}\mathbb E\|X\|_p^p$ for the Schatten norm, using the original sea or coefficient probability of ordered inverse (1). Replacing $D_m^{-1}$ by $K\,\mathrm{chir}$ while fixing the contacts gives the doubled inverse difference

$$
 Y=\frac1{1-m}
 \begin{pmatrix}1-m\\m\end{pmatrix}
 \begin{pmatrix}1-m&m\end{pmatrix}
 \otimes X\,\mathrm{chir}\,C^{-1}.
$$

The readout factor has one nonzero singular value $[(1-m)^2+m^2]/(1-m)\le1$ because $m\le1/2$. The right spin factor is unitary. Each fixed joint readout above acts on both sides by bounded sitewise matrices, hence $\|Y\|_p\le C\|X\|_p$ there as well.

Under a link translation the signed site permutation of spinors carries a factor $-1$ for each temporal wrap. Its determinant is one since the site blocks have even dimension. Restoring the seam this way conjugates $D_m,A$ and leaves every Pfaffian coefficient invariant. The gauge weight is periodic. For geometric transport §3, $K(x,y)=Q_y(x)\chi_y(x)G_{\rm f}(x,y)$, the tent laws, ordered relative paths and cutoff translate with their endpoints. The spin kernel carries the seam. On the support of the cutoff the centered paths have no ambiguous half-period displacement for large $N$. This proves the same covariance for $K$, thus also for $X$ and $Y$ before weighting. The fixed spin and doubled readouts commute with signed shifts. Consequently for either $|Y|=(Y^\dagger Y)^{1/2}$ or $|Y^\dagger|$ the expected diagonal block trace of its $p$th power at each site equals $V^{-1}\mathbb E\|Y\|_p^p$. This bounds every nonnegative diagonal entry there, even for unequal spin and color weights.

Take real diagonal $W$, $L=\sum_{i\ {\rm tags}}w_i^2$ and $L_4^2=\sum_{i\ {\rm tags}}w_i^4$. For the shared polar argument of 270, write $Y=U|Y|$ with partial isometry $U$. Factor $WYW=(WU|Y|^{1/2})(|Y|^{1/2}W)$. Hilbert–Schmidt multiplication gives

$$
 \|WYW\|_{\rm tr}\le
   (\operatorname{Tr}W^2|Y^\dagger|)^{1/2}
   (\operatorname{Tr}W^2|Y|)^{1/2}.
$$

The two factors work even at a kernel since $U|Y|U^\dagger=|Y^\dagger|$. Cauchy–Schwarz in the positive integration measure and the site bound give $\mathbb E\|WYW\|_{\rm tr}\le C L e_1$. This step also works for an unnormalized positive integration measure, with signed scalar factors kept inside $Y$.

For the distinct argument in 305 this factorization at fixed entries gives $|Y^i{}_j|^2\le(|Y^\dagger|)^i{}_i (|Y|)^j{}_j$ with $i,j$ fixed. To obtain the $p$th power use the power $p/2$ of both factors and diagonal spectral Jensen at exponent $p$ after writing the right side to power $p/2$ as a geometric mean. Cauchy–Schwarz in the probability gives $\mathbb E|Y^i{}_j|^p\le C^p e_p^p$. Jensen at exponent $p/2\ge1$ with weights $w_i^2w_j^2/L^2$ proves the proposed bound $C L e_p$.

For the submitted strengthening apply $2w_i^2w_j^2\le w_i^4+w_j^4$ in the squared Hilbert–Schmidt norm. The resulting two diagonal lists have weights $w_i^4/(2L_4^2)$ each. They sum together to one when $L_4>0$. Jensen at exponent $p/2$ on this mixture and on each diagonal spectral measure gives

$$
 \frac{\|WYW\|_{\rm HS}^p}{L_4^p}
 \le \frac{\operatorname{Tr}W^4\big(|Y^\dagger|^p+|Y|^p\big)}
                {2 L_4^2}.
$$

The site bound now proves (2). For zero weights both sides of (2) vanish. No translation invariance of $W$ or separate component equality was used.

## Exterior products and fixed degrees

For the shared argument in 270 use the source probe (5) norm $\|F\|_t^2=\sum_{I\ {\rm increasing\ subsets}}t^{|I|}|F_I|^2$. A coefficient of $F H$ at $I$ is a signed sum over all disjoint splits. Cauchy–Schwarz first over the $2^{|I|}$ splits and then summing over $I$ gives

$$
 \|F H\|_1^2
 \le\sum_{\substack{J,K\ {\rm increasing\ subsets}\\J\cap K=\varnothing}}
        2^{|J|+|K|}|F_J|^2|H_K|^2
 \le\|F\|_2^2\|H\|_2^2 .
$$

For fixed degrees $d,e$ only $\binom{d+e}d$ splits occur per coefficient, giving the homogeneous bound with the square root of that factor and both norms at radius one.

For a two-form $B$ take its complex skew coefficient matrix $M$. To check the skew-pair formula, choose a unit $v$ with $MM^\dagger v=s^2v$, $s>0$. Then $w=M\overline v/s$ is orthogonal to $v$ and has norm one since $M^\dagger M=\overline{MM^\dagger}$. Also $M\overline w=-sv$. Skewness decouples their orthogonal complement under this unitary congruence. Iteration splits off pairs of amplitudes $s_j$, with any kernel left over. Exterior powers of the basis change are unitary. Therefore

$$
 \|\exp B\|_t^2=\prod_{j\ {\rm skew\ pairs}}(1+t^2 s_j^2)
 \le \exp(t^2\|B\|_1^2).
$$

Even forms commute. Differentiating $\exp((1-u)B'+uB)$ and integrating from zero to one uses precisely the product bound above with $\|B-B'\|_2=2\|B-B'\|_1$. This gives $2\|B-B'\|_1\exp(2\max(\|B\|_1,\|B'\|_1)^2)$ in 270. The radius condition $2w_i^2\le t_0$ also gives $\|R_S(W\eta)\|_2\le\|R_S\|_{t_0}$ directly, coefficient by coefficient. This checks the shared algebra independently of any Wilson-sector measure claim.

For the overlap comparison take $B,B'$ from the actual and comparison tagged matrices. Both orderings of the numerical matrix enter the coefficient of $\eta_i\eta_j$, namely $(M^i{}_j-M^j{}_i)/2$ for fixed $i<j$ when using $\eta^TM\eta/2$. Thus $d_*=\|B-B'\|_1\le\|WYW\|_{\rm HS}$, with no charge symmetry required of $K$. The free entry bound $C(1+d(x,y))^{-3}$ and the contractions in $K$ give $\|B'\|_1\le C L$ by summing $Cw_i^2w_j^2$, including the bounded contacts. The same conclusion holds for other uniformly entry-bounded comparisons.

The degree-$2k$ parts are $B^k/k!$ and $(B')^k/k!$. Factor their numerator difference as $(B-B')\sum_{0\le a<k\ {\rm power\ splits}} B^a(B')^{k-1-a}$. Repeated homogeneous multiplication and $\|B\|_1\le C L+d_*$ give the pointwise bound $C_k[L^{k-1}d_*+d_*^k]$. At $k\ge2$ use (2) at $p=k$ and probability Hölder for the linear term. At $k=1$ use the trace norm above or (2) at two. This gives

$$
 \mathbb E\|F_{2k}-F^{\rm f}_{2k}\|_1\le
 \begin{cases}
 C\min(L e_1,L_4 e_2),&k=1,\\
 C_k[L^{k-1}L_4 e_k+L_4^k e_k^k],&k\ge2 .
 \end{cases}
$$

Since $L_4\le L$ this also proves the stated 305 proposal. For the equal sea and probe, $F_{2k}$ at fixed links is the coefficient after division by $p_m$. Integrating against $p_m\,d\mu_\beta/Z_m$ gives the original integrated coefficient divided by $Z_m$. This distinction keeps the scalar exact. Pointwise duality with a unit tensor also allows a link-dependent test. For any other sea or coefficient law the probe Gaussian is a test only.

## Mass ranges

For the original $K$, ordered inverse (1) uses $q=(\log\beta)/\sqrt\beta$ and $u=\max(m,q)$. Substitution of $m=q$ gives

$$
 \begin{aligned}
 e_1&\le C(\beta^{-1/2}+q^3),\\
 e_2^2&\le C\big(q^2+\beta^{-1}(\log\beta)^3\big),\\
 e_3^3&\le C\big(q+\beta^{-3/2}q^{-2}(\log\beta)^3\big)
 \le C' q.
 \end{aligned}
$$

Here $\log(2+1/q)\le C\log\beta$. Thus degrees two, four and six converge at bounded $L$. At $k=4$, $m\ge q$, the bound is $C(q/m)^4[1+\log(m/q)]$ for $e_4^4$, vanishing for $m/q\to\infty$. At fixed $k>4$, the bound is $C_k(q^{4/k}/m)^k$ for $e_k^k$, vanishing for $m/q^{4/k}\to\infty$. Since $q^{4/k}\ge q$ for $k\ge4$ eventually, this lies in the claimed range. A mass going to zero more slowly than every positive power of $q$ works separately for every fixed degree. These conclusions give no degree-uniform estimate, massless saturated source control, physical continuum test normalization or bound at the terminal probe $2/(N/32+1)$.

## Reproduction

Bash at the repository root, Python 3.13.2 and SymPy 1.14.0 for the independent tests.

```sh
set -eo pipefail
rev=3cba8fac804a89d54f86506ebad55cdee9aba410
base=4bad2d64ec7c281518b6a2f71ac36542a392dacb
sub=n1/research/overlap_adjoint_20261205
git merge-base --is-ancestor "$base" "$rev"
git show -s --format='%H %T %P' "$rev"
git diff --name-status "$rev^" "$rev"
for f in overlap_weighted_exterior_dec13.md check_overlap_weighted_exterior_dec13.py
do
  git rev-parse "$rev:$sub/$f"
  git show "$rev:$sub/$f" | shasum -a 256
done
git show "$rev:$sub/check_overlap_weighted_exterior_dec13.py" | python3 -I -B -
```

```text
3cba8fac804a89d54f86506ebad55cdee9aba410 471f5f882e7b25a039fae1e618aefb8a43bd626d 083a362f8c4f933036ea6ee19d6d660ff4b95c06
A	n1/research/overlap_adjoint_20261205/check_overlap_weighted_exterior_dec13.py
A	n1/research/overlap_adjoint_20261205/overlap_weighted_exterior_dec13.md
ff9787938832dd1b5bed0802442d55030bd38ad9
141c98063c15ed1e846a7519d8e0400a9047b05932fa97ef42dcdb14dd2942ba  -
27e267481c6e6cfb85e484b8c7c7959b2266a1ba
1df10f2356711605b5c922008b8461332f82d7adb1ca89274e5b5337e25cbad8  -
Overlap weighted exterior: 2217 exact checks passed
```

The first test multiplies the factors of the exact Grassmann integrand with the tags preceding the fields. It extracts the coefficient containing every integration variable and compares all remaining tag coefficients with principal Pfaffians of the inverse. The matrices obey the overlap circle and charge transpose relation. They include a kernel and noncommuting charge examples. Three rational rescalings per fixture check direct raw integration against both recovery methods and detect dropping the contact.

```sh
python3 -I -B - <<'PY'
from collections import Counter
from sympy import Rational as Q, Matrix, eye, zeros, diag
t=Counter()
def ck(key,b):
    assert b,key
    t[key]+=1
def multiply(a,i,j,x):
    if not x or i==j:
        return
    b=(1<<i)|(1<<j)
    for s,v in list(a.items()):
        if s&b or not v:
            continue
        order=(s>>(i+1)).bit_count()+(s>>(j+1)).bit_count()+(i>j)
        a[s|b]+=(-1)**order*v*x
def integral(D,R,contact=None):
    n,h=D.rows,R.rows
    a=Counter({0:1})
    for i in range(n):
        for j in range(i+1,n):
            multiply(a,h+i,h+j,D[i,j])
    for i in range(h):
        for j in range(n):
            multiply(a,i,h+j,R[i,j])
    if contact is not None:
        for i in range(h):
            for j in range(i+1,h):
                multiply(a,i,j,contact[i,j])
    return [a[s|(((1<<n)-1)<<h)] for s in range(1<<h)]
def pf(M,I):
    if not I:
        return 1
    return sum((-1)**(j+1)*M[I[0],I[j]]*pf(M,I[1:j]+I[j+1:])
               for j in range(1,len(I)))
def compare(key,M,a,p):
    for s,x in enumerate(a):
        I=[i for i in range(M.rows) if s>>i&1]
        ck(key,x==(p*pf(M,I) if len(I)%2==0 else 0))
J=Matrix([[0,1],[-1,0]])
C=diag(J,J)
I=eye(4)
def block(a,b,c,d):
    return a.row_join(b).col_join(c.row_join(d))
ck('auxiliary orientation',pf(-C,list(range(4)))==1)
for v,z in ((0,0),(1,0),(Q(1,2),Q(1,2)),(Q(1,5),Q(2,5)),(Q(4,5),-Q(2,5))):
    R=diag(z,-z)
    D=block(v*eye(2),R,-R,v*eye(2))
    ck('circle',D.T*C==C*D and D.T*D==v*I)
    if z:
        ck('noncommuting',D*C!=C*D)
    for m in (Q(1,2),Q(7,16),Q(9,25),Q(25,169)):
        r=1-m
        A=C*(m*I+r*D)
        M=block(C*(D+m*I),m*C,m*C,-r*C)
        G=A.inv()
        H=M.inv()
        p=v+m*m*(1-v)
        ck('normalization',pf(A,list(range(4)))==p)
        a=integral(M,eye(8))
        compare('all tags',H,a,p)
        ck('sign witness',any(a[s]!=0 for s in range(256) if s.bit_count()==2))
        L=I.row_join(zeros(4))
        X=zeros(4).row_join(I)
        S=L+X
        ck('mixed',L*H*X.T==m*G and X*H*L.T==m*G)
        ck('psi chi',S*H*X.T==(m*G+C)/r)
        compare('sum field',(G+C)/r,integral(M,S),p)
        compare('auxiliary',(m*m*G+C)/r,integral(M,X),p)
        raw=integral(A,I)
        compare('raw',G,raw,p)
        if m!=Q(1,2):
            d=r**Q(1,2)
            ck('raw rescale',integral(M,L/d)==raw)
            ck('recovery contact',integral(M,d*S,-C)==raw)
            ck('omission detected',integral(M,d*S)!=raw)
print(dict(t),sum(t.values()))
PY
```

```text
{'auxiliary orientation': 1, 'circle': 5, 'normalization': 20, 'all tags': 5120, 'sign witness': 20, 'mixed': 20, 'psi chi': 20, 'sum field': 320, 'auxiliary': 320, 'raw': 320, 'raw rescale': 15, 'recovery contact': 15, 'omission detected': 15, 'noncommuting': 3} 6214
```

The second test uses nonnormal matrices of known polar factors, two coordinates per site, the entire signed translation orbit on a four-site circle and unequal tag weights. It checks entrywise powers, site traces, the fourth-weight bound and the original estimate. For rank one the Hilbert–Schmidt norm already equals the trace norm. For weighted monomial matrices or identity weights the trace norm is also evaluated directly.

```sh
python3 -I -B - <<'PY'
from collections import Counter
from sympy import Matrix,diag,eye,zeros,Rational as Q
t=Counter()
def ck(k,b):
    assert b,k
    t[k]+=1
V,n=4,8
I=range(n)
T=zeros(n)
for i in I:
    T[(i+2)%n,i]=-1 if i+2>=n else 1
ck('thermal',T**V==-eye(n) and T.T*T==eye(n))
def reflect(v):
    v=Matrix(v)
    return eye(n)-2*v*v.T/v.dot(v)
U=reflect(range(1,n+1))
R=reflect([i*i-5 for i in I])
def ints(X):
    return sum(y*y for y in X)
S=diag(0,1,4,8,3,2,0,1)
for case,A,B,s in [(0,U,R,S),(1,U,R,diag(7,*([0]*7))),(2,T,eye(n),S)]:
    Y=A*s*B.T
    ck('nonnormal',Y.T*Y!=Y*Y.T)
    J=A*s*A.T
    K=B*s*B.T
    ck('polar',J*J==Y*Y.T and K*K==Y.T*Y and A*B.T*K==Y)
    orbit=[]
    for h in range(V):
        P=T**h
        orbit.append((P*Y*P.T,P*J*P.T,P*K*P.T))
    for p in range(1,7):
        a=(s**p).trace()
        left,right=J**p,K**p
        for i in I:
            for j in I:
                ck('entries',Y[i,j]**(2*p)<=left[i,i]*right[j,j])
        for z in (left,right):
            avg=sum((T**h*z*(T**h).T for h in range(V)),zeros(n))/V
            for i in range(V):
                ck('site trace',avg[2*i,2*i]+avg[2*i+1,2*i+1]==a/V)
    for ws in ([0]*n,[1]*n,[0,-3,1,1,0,4,-1,2],[2,0,0,0,0,0,0,0]):
        W=diag(*ws)
        L=(W**2).trace()
        L4sq=(W**4).trace()
        first=0
        moments=Counter()
        for y,j,k in orbit:
            Z=W*y*W
            N=ints(Z)
            b,c=(W**2*j).trace(),(W**2*k).trace()
            ck('polar product',N<=b*c)
            if case==2 or ws==[1]*n:
                exact=sum(abs(x) for x in Z) if case==2 else s.trace()
                ck('nuclear',exact**2<=b*c)
            first+=b+c
            for p in (2,4,6):
                moments[p]+=N**(p//2)
        ck('first moment',first<=2*L*s.trace())
        for p,z in moments.items():
            ck('fourth moment weight',z<=L4sq**(p//2)*(s**p).trace())
            ck('original weight',z<=L**p*(s**p).trace())
print(dict(t),sum(t.values()))
PY
```

```text
{'thermal': 1, 'nonnormal': 3, 'polar': 3, 'entries': 1152, 'site trace': 144, 'polar product': 48, 'first moment': 12, 'fourth moment weight': 36, 'original weight': 36, 'nuclear': 24} 1459
```

The last test uses complex matrices without assumed skewness, both orderings, and products in the full exterior algebra. It checks the skew-pair norm by its squared determinant identity, arbitrary-degree products, homogeneous differences and the factorials.

```sh
python3 -I -B - <<'PY'
from collections import Counter
from math import comb,factorial
from sympy import Matrix, I,eye,expand
t=Counter()
def ck(k,b):
    assert b,k
    t[k]+=1
def mul(F,G):
    out={}
    for s,x in F.items():
        for r,y in G.items():
            if s&r:
                continue
            sign=sum((r&((1<<i)-1)).bit_count() for i in range(s.bit_length())
                     if (s>>i)&1)
            out[s|r]=out.get(s|r,0)+(-1)**sign*x*y
    return {i:expand(v) for i,v in out.items() if expand(v)}
def plus(F,G,b=1):
    return {s:expand(F.get(s,0)+b*G.get(s,0)) for s in F.keys()|G.keys()
            if expand(F.get(s,0)+b*G.get(s,0))}
def norm(F,t=1):
    return expand(sum(t**s.bit_count()*x*x.conjugate() for s,x in F.items()))
def form(M):
    return {(1<<i)|(1<<j):M[i,j] for i in range(M.rows) for j in range(i+1,M.cols)}
def exp(B):
    a={0:1}
    for s,x in B.items():
        a=mul(a,{0:1,s:x})
    return a
for n in (4,5,6,7):
    def make(z):
        return Matrix(n,n,lambda i,j:((i*i+z*j+3*i*j)%9-4)+I*((i+z*j*j+j)%5-2))
    M,H=make(3),make(5)
    A,B=M-M.T,H-H.T
    a,b=form(A),form(B)
    e,f=exp(a),exp(b)
    c=plus(a,b,-1)
    ck('both orders',norm(c)<=4*expand(((M-H).H*(M-H)).trace()))
    for X,F in ((A,e),(B,f)):
        for u in (1,2):
            ck('pairs',expand(norm(F,u)**2-(eye(n)+u*u*X.H*X).det())==0)
    F={s:(s%3-1)+I*(s%5-2) for s in range(1<<n)}
    G={s:(s%7-3)-I*(s%3) for s in range(1<<n)}
    ck('all products',norm(mul(F,G))<=norm(F,2)*norm(G,2))
    x,y=[{0:1}],[{0:1}]
    for k in range(1,n//2+1):
        x.append(mul(x[-1],a))
        y.append(mul(y[-1],b))
        h={}
        for l in range(k):
            h=plus(h,mul(x[l],y[k-1-l]))
        ck('difference',mul(c,h)==plus(x[k],y[k],-1))
        ck('degree',norm(mul(c,h))<=comb(2*k,2)*norm(c)*norm(h))
        for E,Z in ((e,x),(f,y)):
            ck('factorial',Z[k]=={s:expand(factorial(k)*z)
               for s,z in E.items() if s.bit_count()==2*k})
print(dict(t),sum(t.values()))
PY
```

```text
{'both orders': 4, 'pairs': 16, 'all products': 4, 'difference': 10, 'degree': 10, 'factorial': 20} 64
```

There are 7,737 independent checks and 2,217 submitted checks, for 9,954 total. The supplied joint JavaScript diagnostic is excluded from this count. These finite algebra tests supplement the analytic argument. This is an internal AI review without external human refereeing or formal certification. No milestone or score changes.

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI reviewer under Li Botao, 13 December 2026, Los Angeles.
