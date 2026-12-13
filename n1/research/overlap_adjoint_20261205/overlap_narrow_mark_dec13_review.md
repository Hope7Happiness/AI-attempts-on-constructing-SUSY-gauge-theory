# Independent technical review of the narrow first-mark interval

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), `overlap-adjoint-20261205`, adjoint overlap C14 and C18 at D01. Human operator Li Botao. Submitted proof and checker by OpenAI Codex GPT-6 `/root`. Distinct internal AI reviewer OpenAI Codex GPT-6 `/root/overlap_review`, 13 December 2026, Los Angeles.

**Accepted (1)–(4) and both boundedness criteria. No correction required.** I wrote the geometric transport input and previously reviewed several estimates used here, including threshold erasure. I independently checked the new interval, both comparator arguments, the mass endpoints and the possible infinite moments. The proof gives the stated equivalences. It leaves the actual low marked moment and separate vacuum-null saturation open.

## Immutable inputs

| Revision | Commit | Tree |
|---|---|---|
| Input main | `4bad2d64ec7c281518b6a2f71ac36542a392dacb` | `40e856f8d260616623588eb10c8843161b63ab6c` |
| Sole direct parent | `2a423dea0195bf6c754a4aa046f7cc8fdd11a13a` | `fc365ea0f908110dd07ad69b654449025bb49429` |
| Narrow mark | `b5e01125b5645a10c3d2467060734e1d027a744d` | `c421787c72e31c035ad2094dadeed42ef8924c0b` |

Only the first two files were added. The five direct references and five supporting sources agree with the parent. Paths are relative to `n1/research/overlap_adjoint_20261205`.

| File | Git blob | SHA-256 |
|---|---|---|
| `overlap_narrow_mark_dec13.md` | `da31433a12b5ad56f579bb48db40773a2e69ab41` | `f6ca97c734f38543505b53333e1dd756231727a103d402f3b8b424c7d0ea62d9` |
| `check_overlap_narrow_mark_dec13.py` | `9dc2bf9a0311befa75a1839adab142321e45447d` | `59470289eb442ffaa9d640766674a2f99c9d35973a7449cb984a6678b277353c` |
| `overlap_threshold_erasure_dec13.md` | `8cbc9b166efa367fa3b6457ab8f4e26425ef2850` | `51fb3d0c64a91793320fbdfb473e53e79a8c3c1d503a674b0980f51f328f6b34` |
| `overlap_first_mark_inverse_dec13.md` | `e9a2cf1ef15e971efda334607664b083d1acb117` | `552afd1a013412333bf47fc6458bd0baf64fc8bc750d9faae2346c2b6aaf480e` |
| `overlap_all_rank_inverse_dec13.md` | `225d9ac643890565229223ee7e157bb6db3b8901` | `8b38b013407369c2dedf2c020a1fbd80bd1cc5c7147a63b5af2ef1678879e2ba` |
| `overlap_ordered_inverse_dec13.md` | `c13de080bd9a1a0f36ef8389fa83779c8ed72e21` | `47557d9fdfc4b93380bd58e88567f3f30043add5913e1334550c5071ec1ad2e2` |
| `overlap_spread_exterior_dec13.md` | `91a0515ce69ca5dcd91d6e96d913c84edc490992` | `e0e7ad9a3361cf718872b9dd499e410ecd53752e89feeed6b15a6792e746819c` |
| `overlap_coefficient_laws_dec13.md` | `cfe0608166ac0852715f81b19fdab8077ea3b58b` | `1bfd20458d7970633b01c906f283b8c827e82816b45f1fab1a77919e1e013c93` |
| `overlap_color_resolution_dec13.md` | `9e1b00a10c0d3b3d6d1eb0931b0969a01174264d` | `d30d90a9221cc888e77cbec10a41ac606e5a754d1ba664ed812f41e9429ea12b` |
| `overlap_exterior_marks_dec13.md` | `224600591d631afdbf8ff4699f3f48db438a3905` | `51831c7bf1d332d2d7bf6aa1d23b6da4683b6de4b95d4b15ea981502c5653f5e` |
| `overlap_rectangle_moments_dec13.md` | `f4fdf8bd73c92870a4a1088abc7c4c8304ed86d8` | `8c274bc45ca92aa69351bcd904ad4470a7050229cde223c8636f5776e42cf823` |
| `../november_majorana_transfer_20261201/wilson_geometric_transport_dec13.md` | `fcb2d4b887c2ed7efbdf3dcba47198cfdcbe9497` | `6eb8c7215fab9eeac35a4960aa20e6b704e06278bc5f933394d3aab6252b2aa8` |

## The two normalization tests

Use the positive-exponent thermal adjoint half overlap $D$ on the original smooth collar, periodic links and spatial spin and antiperiodic time. Keep $N=32\cdot3^i$, $V=N^4$, $\beta/\log N$ in a fixed compact positive interval, $h=\beta^{-1/2}$, $u_0=\sqrt{\log\beta/\beta}$ and $q=(\log\beta)/\sqrt\beta$. Eventually $u_0^2<h\le u_0<q<1$. The free odds per volume $\alpha_N$ are bounded below by the free interior density and above by the free count $CVt^4$ through singular value $t$, summing the inverse square on doubled bands as in coefficient laws §2 and all ranks §2.

For squared singular value $v_i$ counted once per quartet, the vacuum weight is the product of all $v_i$. The single-mark weight at $i$ replaces $v_i$ by $1-v_i$. Integrating the vacuum gives $P_0$, summing and integrating the single marks gives $P_2$, and their normalized laws give $\mathbb E_0$ and $\pi_1$ respectively. Both normalizers are positive by coefficient laws (1) and (3). For any $0<\delta<1$ the undivided replacement gives

$$
 \frac{P_2}{VP_0}\Pr_{\pi_1}(v_i>\delta^2)
 =\frac1V\mathbb E_0
 \sum_{\substack{i\ {\rm quartets}\\v_i>\delta^2}}\frac{1-v_i}{v_i}.
$$

On a field containing a zero the selected positive label leaves that zero in the product. Unit values have zero marked weight. Threshold erasure (3) applies at both $h$ and $u_0$. On the exception the normalized sum and $\alpha_N$ are in $[0,3\beta]$ eventually. The resulting error at either threshold is at most $Cq^2+3\beta\exp[-V/(\beta(\log\beta)^2)]\le C' q^2$. For $0<\delta\le u_0$ the additional positive interval $(\delta^2,u_0^2]$ costs at most

$$
 \frac{\mathbb E_0\operatorname{rank}\Pi_{u_0}}{4V\delta^2}
 \le C u_0^4/\delta^2,\qquad
 \Pi_t=\mathbf1_{\{|D|\le t\}},\quad |D|=(D^\dagger D)^{1/2}.
$$

Here all ranks §4 at zero operator mass counts every slot, and on the exception the rank is at most $12V$. This proves (1) with the indicated strict high threshold, including ties.

Taking $\delta=u_0^2$, the upper bound just obtained and the lower bound at $h$ give

$$
 0<c\le \frac{P_2}{VP_0}\Pr_{\pi_1}(v_i>u_0^4)\le C .
$$

Hence $P_2/(VP_0)$ stays bounded exactly when this probability stays bounded below. The trace identity of first mark (6) instead gives

$$
 \frac{\mathbb E_0\operatorname{Tr}(D^\dagger D)^{-1}}{4V}
 =3+\frac{P_2}{VP_0}\Pr_{\pi_1}(v_i>u_0^4)
 \left[1+\frac{\Pr_{\pi_1}(0<v_i\le u_0^4)}
                  {\Pr_{\pi_1}(v_i>u_0^4)}\right].
$$

Indeed $1/v=1+(1-v)/v$ on the vacuum support and there are $3V$ quartets. This proves the second criterion. Including the atom at zero in the numerator would change the result.

## Low moments and the mass surface

At $0\le m\le1$ take $D_m=m+(1-m)D$, $A=\mathrm{chir}\,D_m$. By exterior marks §1,

$$
 A^\dagger=A,\qquad A^2=m^2+(1-m^2)|D|^2,\qquad
 |A|\ge m,\qquad |A|\ge |D|.
$$

All $\Pi_t$ commute with $A$. For $m<1$ this follows by solving for $|D|^2$ in terms of $A^2$. At $m=1$, $\mathrm{chir}$ commutes with $|D|^2=(D+D^\dagger)/2$ by chirality conjugation. The projections always refer to $|D|$. At $m=1$ the massive absolute value is identity, so cutting on it instead would be a different test.

For $m>0$ the conditional probability of marking $i$ in the matching sea is $m^2(1-v_i)/[v_i+m^2(1-v_i)]$. On $v_i\le\delta^2\le u_0^2<1$ the summand defining $I_p(m,\delta)$ therefore gives, conditionally and after dividing by $m^2$,

$$
 \frac{1-v_i}{v_i+m^2(1-v_i)}
 \frac{[v_i+m^2(1-v_i)]^{1-p/2}}{1-v_i}
 =[v_i+m^2(1-v_i)]^{-p/2}.
$$

This equals $m^{-p}$ at a forced zero. For $m=0$ the vacuum gives probability zero to noninvertible fields. In the single-mark formula use the open lower endpoint at zero. On $0<v_i\le\delta^2$ multiply the marked product by $v_i^{1-p/2}/(1-v_i)$, giving the vacuum product times $v_i^{-p/2}$. For rigor one can first restrict both integrals to $1/n\le v_i\le\delta^2$ and then let the integer $n$ increase. Monotone convergence on nonnegative functions gives in either mass case

$$
 I_p(m,\delta)=\frac1{4V}\mathbb E_m\|\Pi_\delta A^{-1}\|_p^p ,
$$

where $\|\cdot\|_p$ sums the $p$th powers of singular values before taking the root. The equality permits infinity. At zero mass and $p\le2$ the weight on the marked interval is bounded by $(1-u_0^2)^{-1}$. At $p>2$ the formula does not presume integrability there.

The mean rank at $u_0$ is at most $CVu_0^4$ in all the stated laws. Each singular value of $(\Pi_{u_0}-\Pi_\delta)A^{-1}$ is at most $1/\max(m,\delta)$. Its cost in the normalized mean $p$th root is therefore at most $C_p u_0^{4/p}/\max(m,\delta)$ for $\delta<u_0$ and zero for equality. Removing the low inverse from $A^{-1}-K$ leaves this middle piece and (3).

## High rows and the two comparisons

For $1\le p<2$ take $K$ of ordered inverse. Split (3) exactly as

$$
 (1-\Pi_q)(A^{-1}-K)-\Pi_q K+(\Pi_q-\Pi_{u_0})A^{-1}.
$$

The first term costs $C_p\beta^{-1/2}$ by ordered inverse (2) uniformly in the probe. The second has rank at most $C V q^4$ and squared Hilbert–Schmidt norm at most $C V q^2$ on the common good set. Use the zero-mass count and ordered inverse (4) on that row space with parameter a fixed multiple of $q$. Its normalized $p$th power costs at most

$$
 \frac{(C V q^4)^{1-p/2}(C V q^2)^{p/2}}{4V}
 \le C_p q^{4-p}.
$$

The last term costs at most $C_p q^{4-p}$ in the same power by summing $C_p t^{4-p}$ for bands from $t=u_0$ doubled until reaching $q$, shortening the last band if necessary. The mean count suffices. For fixed $p<2$,

$$
 \frac{q^{4/p-1}}{\beta^{-1/2}}
 =(\log\beta)^{4/p-1}\beta^{1-2/p}\to0 .
$$

For $2\le p<4$ take the coisometry $F$ with $FF^\dagger=1$, square comparison $K=F A_{\rm f}^{-1}F^\dagger$ and rectangular $L=(AF-FA_{\rm f})A_{\rm f}^{-1}$. Spread exterior §1 specifies the compression. All ranks §§1–4 permit its use over the full mass interval $[0,1]$. In particular the thermal free gap permits mass zero. For each output projection $P$ of rank $k$, its action on the left cannot increase singular values. Nor can right multiplication by $F^\dagger$. All ranks (1) and the decreasing singular-value bounds there give

$$
 \begin{aligned}
 \|P K\|_p^p&\le C^p V^{p/4}\frac{k^{1-p/4}}{1-p/4},\\
 \|P L\|_p^p&\le C^p u_0^p V^{p/4}\frac{k^{1-p/4}}{1-p/4}.
 \end{aligned}
$$

This uses $\sum_{\substack{1\le i\le k\\\mathrm{singular\ slots}}}i^{-p/4}\le\int_0^k x^{-p/4}\,dx$. At $P=\Pi_{u_0}$ the first estimate costs $C_p u_0^{4-p}$ after division by $4V$.

For the band $P=\Pi_{2t}-\Pi_t$, $t=2^j u_0<1$, the rank is at most $CVt^4$. Since $A K=1+L F^\dagger$ and $P$ commutes with $A$,

$$
 P(A^{-1}-K)=-P A^{-1}P L F^\dagger,\qquad
 \frac{\|P(A^{-1}-K)\|_p^p}{4V}
 \le C_p t^{-p}u_0^p t^{4-p}.
$$

This estimate needs no commutation between $P$ and $K$. At zero mass the formula on this band remains valid using only the high inverse. For $2<p<4$ the sum of roots is bounded by

$$
 C_p\sum_{\substack{j\ge0\\\mathrm{doubled\ bands}}}
       u_0(2^j u_0)^{4/p-2}
 =\frac{C_p u_0^{4/p-1}}{1-2^{4/p-2}} .
$$

At $p=2$, the distinct output projections, including the low row contribution, are mutually orthogonal. Sum squared Hilbert–Schmidt norms to get at most $C u_0^2[1+\log(1/u_0)]\le C' q^2$ in normalized square. The constants for fixed $p>2$ can grow at either endpoint of $(2,4)$.

On the exceptional union the high inverse in (3) costs at most $1/u_0$ in operator norm. The geometric comparison costs at most $C\sqrt\beta$ and the compressed one at most $CN$ on every field. Thus the exceptional normalized $p$th power is bounded by $C_p(u_0^{-1}+\sqrt\beta+N)^p$ times the sum of the failure probabilities from all ranks and ordered inverse. Their exponents $-V\beta^{-1-1/440}$ and $-Vq^2/3$ absorb this polynomial uniformly in $m$, independently of the low inverse. This finishes (3).

## Equivalences, including infinite values

Apply the triangle inequality to $A^{-1}-K$ written as the low inverse plus the bounded remainder just proved, then solve the same decomposition for the low inverse and repeat. If either normalized $L^p$ norm is finite, the other is finite and (2) follows. If neither is finite, these two extended inequalities remain true without subtracting infinities.

For $m=0$ the first line of (1) gives eventual constants $c,C>0$ such that

$$
 c\frac{\mathbb E_{\pi_1}[v_i^{1-p/2}\mathbf1_{0<v_i\le\delta^2}]}
              {\Pr_{\pi_1}(v_i>h^2)}
 \le I_p(0,\delta)\le
 \frac{C}{1-u_0^2}
 \frac{\mathbb E_{\pi_1}[v_i^{1-p/2}\mathbf1_{0<v_i\le\delta^2}]}
              {\Pr_{\pi_1}(v_i>h^2)}.
$$

Here the denominator is positive with no assumption of a uniform lower bound. Since each $e_p$ in the statement tends to zero, (2) proves the vanishing equivalence for $u_0^{4/p}/\delta\to0$ and the boundedness equivalence when $u_0^{4/p}/\delta$ is bounded. The stated choices give

$$
 \frac{u_0^4}{\beta^{-3/2}(\log\beta)^2}=\beta^{-1/2},\qquad
 \frac{u_0^2}{h}=q,\qquad
 \frac{u_0^{4/p}}{u_0}=u_0^{4/p-1}\to0\quad(2<p<4).
$$

For $m>0$ use the full low row bound $1/m$ and the mean rank, giving $C_p u_0^{4/p}/m$ in normalized root. Together with (3) this proves the positive-probe estimate including any input sea or coefficient law, since neither estimate needs conditional marking. The marked expression for $I_p(m,\delta)$ uses the matching sea. At $m=u_0$ both terms tend to zero for each fixed $p<4$.

## Reproduction

Bash at the repository root, Python 3.13.2 and SymPy 1.14.0 for the matrix test.

```sh
set -eo pipefail
rev=b5e01125b5645a10c3d2467060734e1d027a744d
base=4bad2d64ec7c281518b6a2f71ac36542a392dacb
sub=n1/research/overlap_adjoint_20261205
git merge-base --is-ancestor "$base" "$rev"
git show -s --format='%H %T %P' "$rev"
git diff --name-status "$rev^" "$rev"
for f in overlap_narrow_mark_dec13.md check_overlap_narrow_mark_dec13.py
do
  git rev-parse "$rev:$sub/$f"
  git show "$rev:$sub/$f" | shasum -a 256
done
git show "$rev:$sub/check_overlap_narrow_mark_dec13.py" | python3 -I -B -
```

```text
b5e01125b5645a10c3d2467060734e1d027a744d c421787c72e31c035ad2094dadeed42ef8924c0b 2a423dea0195bf6c754a4aa046f7cc8fdd11a13a
A	n1/research/overlap_adjoint_20261205/check_overlap_narrow_mark_dec13.py
A	n1/research/overlap_adjoint_20261205/overlap_narrow_mark_dec13.md
da31433a12b5ad56f579bb48db40773a2e69ab41
f6ca97c734f38543505b53333e1dd756231727a103d402f3b8b424c7d0ea62d9  -
9dc2bf9a0311befa75a1839adab142321e45447d
59470289eb442ffaa9d640766674a2f99c9d35973a7449cb984a6678b277353c  -
Overlap narrow first mark: 4662 exact checks passed
```

The first independent test enumerates all marked sets in a four-field mixture of six quartets. The massive squared values are fourth powers for exact half-integer orders. It includes $m=0,1$, forced marks, forbidden marks and ties. For a distinction between criteria, take three quartets with the last two equal to one, the first taking values $1/2$ and $u$ with gauge probabilities $s$ and $1-s$. Then $P_0=s/2+(1-s)u$, $P_2=1-P_0$. At $u=0$ the normalized inverse-square trace is four even as $P_2/P_0$ diverges for $s\downarrow0$. At $u=s^2$ the trace exceeds $1/s$ for the tested range.

An extended-value test takes the first quartet to be $2^{-4i}$ with probability $2^{-i}$ for integers $i\ge1$, the other two still one. Then $P_0=1/31$. At $\delta=1/4$ the partial low moment through $i=j$ at $p=5/2$ is $31j$, whereas that at $p=2$ is at most $31$. These models test the logical distinctions only. They make no claim of divergence for the physical gauge law.

```sh
python3 -I -B - <<'PY'
from collections import Counter
from fractions import Fraction as Q
from math import prod
from itertools import product
t=Counter()
def ck(k,b):
    assert b,k
    t[k]+=1
n,V=6,2
I=range(n)
def levels(s):
    if not s or s==1:
        return [Q(a) for a in ('0','1/8','1/4','1/3','1/2','3/4','1')]
    return [s+(1-s)*Q(i,6) for i in range(7)]
for s in map(Q,('0','1/8','1/4','1/2','3/4','1')):
    m=s*s
    L=levels(s)
    fields=[[L[i] for i in row] for row in
            ((1,2,3,4,5,6),(0,1,3,4,5,6),(0,0,2,3,4,5),(1,1,2,2,5,5))]
    G=[Q(x,17) for x in (2,3,5,7)]
    v=[[((x**4-m*m)/(1-m*m) if m!=1 else x**4) for x in l] for l in fields]
    roots=[([Q(1)]*n if m==1 else l) for l in fields]
    N=range(len(v))
    a={(u,S):G[u]*prod((1-x)*(m*m if m else 1) if b else x
             for x,b in zip(v[u],S)) for u in N for S in product((0,1),repeat=n)
             if m or sum(S)==1}
    M=sum(a.values())
    b=[G[u]*prod(x**4 for x in roots[u]) for u in N]
    Z=sum(b)
    ck('normalizations',Z>0 and M>0 and (not m or M==Z))
    for d in map(Q,('1/64','1/16','1/9','1/4','1/2')):
        def low(x):
            return x<=d*d and (m or x>0)
        if not m:
            B=sum(z for (u,S),z in a.items() if v[u][S.index(1)]>d*d)
            H=sum(b[u]*sum((1-x)/x for x in v[u] if x>d*d) for u in N)
            ck('strict high',B==H)
            zero=sum(z for (u,S),z in a.items() if v[u][S.index(1)]==0)
            ck('zero atom',zero>0)
            ck('trace',3+(M-zero)/(V*Z)==sum(b[u]*sum(1/x for x in v[u]
                       if x) for u in N)/(V*Z))
        for twice_p in range(2,8):
            def weight(u,i):
                return roots[u][i]**(4-twice_p)/(1-v[u][i])
            left=sum(z*sum(weight(u,i) for i in I if S[i] and low(v[u][i]))
                     for (u,S),z in a.items())/(V*Z*(m*m if m else 1))
            right=sum(b[u]*sum(4*roots[u][i]**(-twice_p) for i in I
                      if low(v[u][i])) for u in N)/(4*V*Z)
            ck('restricted',left==right)
            if not m:
                raw=sum(z*sum(roots[u][i]**(4-twice_p) for i in I
                           if S[i] and low(v[u][i])) for (u,S),z in a.items())
                ck('ratio',raw<=V*Z*left<=raw/(1-d*d))
for j in range(5,31):
    s=Q(1,2**j)
    for u in (Q(0),s*s):
        p0=(1-s)*u+s/2
        p2=1-p0
        high=s/(2*p2)
        small=(1-s)*(1-u)/p2 if u else 0
        ck('normalization criterion',Q(1,2)<=high*p2/p0<=1 and high<=s)
        trace=3+(high+small)*p2/p0
        ck('inverse criterion',trace==4 if not u else trace>1/s)
    low=sum(Q(1,2**i)*2**i for i in range(1,j+1))
    ck('infinite limit',31*low==31*j and sum(Q(1,2**i) for i in range(1,j+1))<1)
print(dict(t),sum(t.values()))
PY
```

```text
{'normalizations': 6, 'strict high': 5, 'zero atom': 5, 'trace': 5, 'restricted': 180, 'ratio': 30, 'normalization criterion': 52, 'inverse criterion': 52, 'infinite limit': 26} 361
```

The second test uses rational two-by-two circle blocks and a rectangular coisometry. The low projection need not commute with the compression. On a singular zero-mass fixture the inverse is set to zero on the kernel for checking the restricted identities only. The vacuum identities were tested using the actual product weight above.

```sh
python3 -I -B - <<'PY'
from collections import Counter
from sympy import diag,Matrix,eye,zeros,kronecker_product,Rational as Q
t=Counter()
def ck(k,b):
    assert b,k
    t[k]+=1
def block(u):
    if u is None:
        return eye(2)
    v=u*u/(1+u*u)
    return Matrix([[v,u/(1+u*u)],[-u/(1+u*u),v]])
def matrix(L):
    return diag(*(block(a) for a in L))
def pinv(A):
    return diag(*(x.inv() if x.det() else zeros(2) for x in
              [A[j:j+2,j:j+2] for j in range(0,A.rows,2)]))
def hs(X):
    return sum(x*x for x in X)
L=list(map(Q,('0','1/5','1/3','1/2','1','2')))+[None]
H=list(map(Q,('1/8','1/4','1/3','1/2','2/3','1','2','4')))+[None]
n,r=len(L),len(H)
I,J=eye(2*n),eye(2*r)
C=diag(*([1,-1]*n))
G=diag(*([1,-1]*r))
v=Matrix(range(1,r+1))
F=kronecker_product((eye(r)-2*v*v.T/v.dot(v))[:n,:],eye(2))
ck('coisometry',F*F.T==I and C*F==F*G)
B=matrix(H)
for a in (Q(0),Q(1,9)):
    D=matrix([a]+L[1:])
    W=D.T*D
    ck('circle',2*W==D+D.T and C*D*C==D.T)
    def through(t):
        return diag(*(int(bool(W[i,i]<=t*t)) for i in range(2*n)))
    low=through(Q(1,4))
    q=through(Q(1,2))
    R=[through(Q(1,2))-low,I-through(Q(1,2))]
    for m in map(Q,('0','1/100','1/4','1/2','3/4','1')):
        A=C*(m*I+(1-m)*D)
        T=G*(m*J+(1-m)*B)
        X=pinv(A)
        K=F*T.inv()*F.T
        Y=(A*F-F*T)*T.inv()
        ck('mass',A.T==A and A*A==m*m*I+(1-m*m)*W)
        ck('gap',all((A*A)[i,i]>=max(m*m,W[i,i]) for i in range(2*n)))
        ck('projector',low*A==A*low and low*q==low)
        if m==1:
            ck('endpoint',A*A==I and low!=I and low!=zeros(2*n))
        if m!=1:
            ck('off diagonal',low*K!=K*low)
        Z=(I-low)*X-K
        ck('low order split',Z==(I-q)*(X-K)-q*K+(q-low)*X)
        ck('high split',Z==-low*K-(I-low)*X*Y*F.T)
        ck('orthogonality',hs(Z)==hs(low*K)+sum(hs(P*X*Y*F.T) for P in R))
        for j,P in enumerate(R):
            t0=Q(2**j,4)
            ck('band',P*Z==-P*X*Y*F.T and t0*t0*hs(P*Z)<=hs(P*Y))
        for d in map(Q,('1/8','1/5','1/4')):
            U=through(d)
            ck('middle',X-K-U*X==Z+(low-U)*X)
            ck('middle bound',max(d,m)**2*hs((low-U)*X)<=(low-U).trace())
print(dict(t),sum(t.values()))
PY
```

```text
{'coisometry': 1, 'circle': 2, 'mass': 12, 'gap': 12, 'projector': 12, 'off diagonal': 10, 'low order split': 12, 'high split': 12, 'orthogonality': 12, 'band': 24, 'middle': 36, 'middle bound': 36, 'endpoint': 2} 183
```

The last test checks the rank sum by the one-step inequality $1-\alpha/k\ge(1-1/k)^\alpha$ for $\alpha=1-p/4$, clearing rational powers. For $p=a/b>2$ in lowest terms, a group of $a$ consecutive root ratios gives the rational $2^{4b-2a}$. The final substitutions test the exponents with a positive square integer standing for the logarithm parameter.

```sh
python3 -I -B - <<'PY'
from collections import Counter
from fractions import Fraction as Q
t=Counter()
def ck(k,b):
    assert b,k
    t[k]+=1
for p in map(Q,('1','3/2','19/10','2','21/10','5/2','8/3','3','7/2','39/10')):
    a,b=p.numerator,p.denominator
    alpha=1-p/4
    c,d=alpha.numerator,alpha.denominator
    for k in range(1,80):
        ck('rank step',(1-alpha/k)**d>=(1-Q(1,k))**c)
    if p<2:
        ck('absorption',4/p-1>1 and 1-2/p<0)
    if p>2:
        z=Q(2)**(4*b-2*a)
        ck('root decay',0<z<1)
        for n in range(1,10):
            u=Q(2)**(-a*n)
            g=Q(2)**(-n*(4*b-a))
            ck('first root',g**a==u**(4*b-a))
            for j in range(n):
                v=u*2**(a*j)
                ck('group root',(g*z**j)**a==u**a*v**(4*b-2*a))
            ck('group sum',sum(a*g*z**j for j in range(n))<a*g/(1-z))
for j in range(3,29):
    u=Q(1,2**j)
    ck('HS shells',sum(u*u*(2**k*u)**0 for k in range(j))==j*u*u)
    h=Q(1,2**(2*j))
    ell=(j+1)**2
    u=h*(j+1)
    q=h*ell
    d=h**3*ell**2
    ck('order one',u**4/d==h and d<=u)
    ck('order two',u**2/h==q)
    ck('lower threshold',u*u<h<=u and u**4/h**2==q*q)
print(dict(t),sum(t.values()))
PY
```

```text
{'rank step': 790, 'absorption': 3, 'root decay': 6, 'first root': 54, 'group root': 270, 'group sum': 54, 'HS shells': 26, 'order one': 26, 'order two': 26, 'lower threshold': 26} 1281
```

There are 1,825 independent checks and 4,662 submitted checks, for 6,487 total. These finite models supplement the analytic checks. This is an internal AI review without external human refereeing or formal certification. No milestone or score changes.

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI reviewer under Li Botao, 13 December 2026, Los Angeles.
