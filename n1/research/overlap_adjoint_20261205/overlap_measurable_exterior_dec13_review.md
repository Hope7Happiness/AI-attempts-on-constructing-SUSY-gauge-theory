# Independent technical review of measurable overlap sources

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), `overlap-adjoint-20261205`, adjoint overlap C14 and C18 at D01. Li Botao, human operator. Proof and checker by OpenAI Codex GPT-6 `/root`. Distinct internal AI reviewer OpenAI Codex GPT-6 `/root/overlap_review`, 13 December 2026, Los Angeles.

**Accepted (1)–(4) and both proposals in their respective ranges. No correction required.** I authored geometric transport, contributed the loss observation credited in local spectral law §3 and previously reviewed weighted exterior, rectangle moments, binary averages, momentum trace, resolution fourth moment, terminal markings and related results. The terminal transfer below uses local spectral law §5. I check the new application and both proposals independently here.

## Immutable inputs

| Revision | Commit | Tree |
|---|---|---|
| Ordered proposal input | `4bad2d64ec7c281518b6a2f71ac36542a392dacb` | `40e856f8d260616623588eb10c8843161b63ab6c` |
| Resolution proposal input | `c040d31fd42843efd3d67bb01fd0ac1a5bdc8e87` | `6fa96a96a8827588f400d205119402d72dc4d7d8` |
| Input main and sole reviewed parent | `4d413d93ca41d08c62a32c84c171d4df2f80897e` | `9f77280ff27b92d54daa2fea7cfdf5cc1a3590d7` |
| Reviewed commit | `b7425a15bb1ff1d43991f21ae8f7d83ccaa68a18` | `9bba34f61fcc2b75d40cb51df1507951883fc909` |

The two proposals by Li Botao and ChatGPT GPT-6.2 were checked from the supplied snapshots including their final line feed.

| Issue 305 proposal | Git hash of text | SHA-256 |
|---|---|---|
| [7681356100](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305#issuecomment-7681356100) | `46184ba4909063f9a70af6e64748e56530f81bbe` | `13c86171f04551d40c96e32b8d45a7cdd5b32dbc9e3825efeba935ca51256a3c` |
| [7681369417](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305#issuecomment-7681369417) | `95d7d6e7394c4535fe51f1c8c488887e5587a1af` | `7d81c37c90388e847555e2446ef4b4a756279222e9a95d9dc4b7e9276ba882d7` |

Only these two files were added under `n1/research/overlap_adjoint_20261205`.

| File | Git blob | SHA-256 |
|---|---|---|
| `overlap_measurable_exterior_dec13.md` | `a48be565eda82008cd00cd611aff22964a121280` | `0f894873b16b7c79d30fdc86a64526988f657b3467c19a997128c06f54e38805` |
| `check_overlap_measurable_exterior_dec13.py` | `4618fedfafc2005c8911a4dee01f1e534491aa76` | `7ca0ed00d258060017f9968269550364aa6323ee1d5f7ec7101226333524a98e` |

| Unchanged supplier relative to that directory | Git blob |
|---|---|
| `overlap_spread_exterior_dec13.md` | `91a0515ce69ca5dcd91d6e96d913c84edc490992` |
| `overlap_weighted_exterior_dec13.md` | `ff9787938832dd1b5bed0802442d55030bd38ad9` |
| `overlap_ordered_inverse_dec13.md` | `c13de080bd9a1a0f36ef8389fa83779c8ed72e21` |
| `overlap_all_rank_inverse_dec13.md` | `225d9ac643890565229223ee7e157bb6db3b8901` |
| `overlap_rectangle_moments_dec13.md` | `f4fdf8bd73c92870a4a1088abc7c4c8304ed86d8` |
| `local_mass_spurion_full_sources.md` | `f147a4b3a61fe622be2d04e432dcf75577bb3149` |
| `overlap_color_resolution_dec13.md` | `9e1b00a10c0d3b3d6d1eb0931b0969a01174264d` |
| `overlap_coefficient_laws_dec13.md` | `cfe0608166ac0852715f81b19fdab8077ea3b58b` |
| `overlap_local_spectral_law_dec13.md` | `e027e94043b32e7aaa3c0246715e8f3a5df6ae71` |
| `overlap_mark_covariance_dec13.md` | `3051cc570a56d7e46d332fb29ac1939ac7c57ec1` |
| `../november_majorana_transfer_20261201/wilson_geometric_transport_dec13.md` | `fcb2d4b887c2ed7efbdf3dcba47198cfdcbe9497` |
| `overlap_resolution_fourth_dec13.md` | `d5a7f2ac563c08e315a742af23c68bcad7e8d632` |
| `overlap_momentum_trace_dec13.md` | `91f4a6c1681606ccdc75c2fa8e0da525261d2b0c` |

## Original mixed contact

Keep the thermal adjoint half overlap $D$ on $N=32\cdot3^i$, $V=N^4$, $\beta/\log N$ in a compact positive interval, smooth collar, periodic gauge and spatial spin, antiperiodic time and positive Majorana exponent. At $0<m\le1/2$ let $D_m=D+m(1-D)$, $A=\mathrm{chir}\,D_m$. By momentum trace (1), $A^2=m^2+(1-m^2)D^\dagger D$, including exact zero quartets of $D$.

With charge $C$ and fields $\lambda,\chi$ in that order, factor $\operatorname{diag}(C,C)$ on the left. The two-sided inverse identity is

$$
 \begin{pmatrix}D+m&m\\m&m-1\end{pmatrix}
 \begin{pmatrix}1-m&m\\m&-(D+m)\end{pmatrix}
 =\operatorname{diag}(D_m,D_m).
$$

Thus the inverse has $\operatorname{diag}(C^{-1},C^{-1})$ on the right and lower diagonal block $(m^2D_m^{-1}-1)C^{-1}/(1-m)$. Spurion (1)–(4) cancels the auxiliary factor after division by $\operatorname{Pf}(-C)$, leaving $p_m=\operatorname{Pf}(CD_m)$ and the positive left-tag exponential. The raw $(1-m)^{-1/2}\lambda$ block is $D_m^{-1}C^{-1}$. Summing all four blocks for $\lambda+\chi$ gives $(D_m^{-1}-1)C^{-1}/(1-m)$. Bounded sitewise readouts multiply substitution singular values by at most their operator norm.

Replacing $D_m^{-1}$ by $K\,\mathrm{chir}$ leaves the contact of squared Hilbert–Schmidt norm $12V/(1-m)^2\le48V$. Only in the difference does it cancel, leaving

$$
 \frac{(1-m,m)^T(1-m,m)}{1-m}
       \otimes (A^{-1}-K)\mathrm{chir}\,C^{-1}.
$$

## Two fieldwise estimates

Use the sea at any mass in $[0,1]$ or the coefficient law $\pi_j$ through the free mean $j_{\rm f}(1/2)$. The probe is independent of this choice. Put $q=(\log\beta)/\sqrt\beta$, $u_0=\sqrt{\log\beta/\beta}$.

**7681356100.** Ordered inverse (5) gives $\|K\|\le C/m$ everywhere. Its $Cr^{-3}$ bound at distance plus one $r$ gives $\|K\|_{\rm HS}^2\le CV$ by summing squared entries with $O(r^3)$ sites per shell. On the geometric event, the first $O(Vq^4)$ singular slots of the error cost $CVq^4/m^2$ by the gap. In (6)–(7) at power two a dyadic scale $v\ge q$ costs per volume

$$
 C\beta^{-1}\min(1,v^2/m^2)\log^2(2+1/v).
$$

Above $u=\max(q,m)$ there are at most $C\log(2+1/u)$ scales. Below $m$ the backward sum has geometric factor $4^{-j}$ against a quadratic in the level $j$. Hence before exceptional integration the squared error per volume is at most $CE^2$ with $E^2=q^4/m^2+\beta^{-1}\log^3(2+1/u)$. Coefficient laws (2)–(3) and Cauchy–Schwarz cost $e^{CV\beta^{-221/220}}$ against the square root of the pure failure bound, giving failure at most $e^{-Vq^2/3}$.

**7681369417.** The color rows $F$ satisfy $FF^\dagger=1$ on every field by color resolution §3. For the free Hermitian operator $A_{\rm f}$ on the copies, the square comparison $K=FA_{\rm f}^{-1}F^\dagger$ obeys

$$
 \|K\|\le1/m,\qquad K K^\dagger\le F A_{\rm f}^{-2}F^\dagger,\qquad
 A^{-1}-K=(A^{-1}F-F A_{\rm f}^{-1})F^\dagger.
$$

The middle majorant has bounded site diagonal everywhere by spread §2 and the free dyadic count $CVt^4$ through $t$, since a band costs $Ct^2$. The row identity removes the copy multiplicity. On the rectangle event, all ranks (1),(4) give cost per volume at most $Cu_0^2 v^2/m^2$ through $v=\max(u_0,m)$ and $Cu_0^2$ per higher band. This yields $CE^2$ with $E^2=u_0^4/m^2+u_0^2\log(2/v)$.

Rectangle moments §1 gives failure at most $e^{-V\beta^{-1-1/440}}$, including the massless terminal top in its own normalization at $b=N/32$. Indeed for $x_b=2/(b+1)$, mark covariance §1 gives $p_0\le H_U(1,0)\le p_{x_b}$ for the centered top. Local spectral law §5 bounds the log transfer loss by $\log(Z_{x_b}/Z_0)\le CV(x_b^2+x_b/\beta+\beta^{-221/220})=o(V\beta^{-1-1/440})$. No translation average of the fixed terminal origin is used.

## Adaptive substitutions and exceptional costs

For complex $T=USH^\dagger$ acting on tags, $T^TYT=\overline H S^T U^T Y U S H^\dagger$. Both outside factors are unitary. In the rotated matrix $U^T Y U$ bound $2s_i^2s_j^2\le s_i^4+s_j^4$ for singular values $s_i$. Each squared row and column norm costs at most $\|Y\|^2$. Splitting $s_i^4$ at $\tau^4$ therefore gives

$$
 \|T^TYT\|_{\rm HS}^2
 \le\tau^4\|Y\|_{\rm HS}^2+
 \|Y\|^2\sum_{i\ \mathrm{singular\ slots}}(s_i^4-\tau^4)_+
 \le\tau^4\|Y\|_{\rm HS}^2+m^2d^2\|Y\|^2.
$$

This is (3) with the submitted excess parameter $d$. Unitary tag changes preserve each exterior degree. Delete null columns after rotation or pad with zeros to $24V$ columns. The resulting feasible set is closed and bounded. Continuity in $T$ permits a countable dense supremum, giving measurability even with repeated singular values.

Write $a=\sqrt V\tau^2$ and assume $a(1+E)+d\le L$ for fixed $L$. For the true and comparison forms $B,B'$ the radius-one coefficient norm of a form with numerical matrix $M$ and factor $1/2$ has square $\|M-M^T\|_{\rm HS}^2/8$. Thus $\|B'\|_1\le C(a+d)$ everywhere and $\|B-B'\|_1\le C(aE+d)$ on the respective event. Apply spread (6), obtained by integrating the commuting two-form exponential along its segment using $\|GH\|_1\le\|G\|_2\|H\|_2$. This costs $Ce^{CL^2}(aE+d)$ there.

Off the event the dimension and gap give $\|B-B'\|_1\le C(a/m+d)$. Since $mE\ge u_0^2$, the exceptional cost is bounded by

$$
 C(aE+d)u_0^{-2}
 \exp\!\left(CL^2u_0^{-4}-V\beta^{-1-1/440}\right)\le C(aE+d).
$$

Here $u_0^{-4}=\beta^2/(\log\beta)^2$, $\beta=O(\log N)$ and $q^2/3\ge\beta^{-1-1/440}$ eventually. This works for arbitrarily small positive $m$ under the envelope. The comparison exponential is bounded by $e^{CL^2}$ everywhere. The triangle inequality yields (1) including the pointwise supremum.

For the two proposals separately, diagonal $W$ with $\sqrt V\max_i w_i^2\le L_0$ gives $a=L_0,d=0$. Each weighted numerical matrix has trace norm at most $CL_0\sqrt V/m$. For skew pair sizes $s_j$,

$$
 \log\|\exp(\eta^TM\eta/2)\|_1
 =\tfrac12\sum_{j\ \mathrm{skew\ pairs}}\log(1+s_j^2)
 \le\tfrac12\|(M-M^T)/2\|_{\rm tr}\le\tfrac12\|M\|_{\rm tr}.
$$

At $m\ge q^2$ the first exceptional cost is at most $2e^{-cVq^2}$ since $\sqrt V q^4\to\infty$. At $m\ge u_0^2$ the second is at most $2e^{-cV\beta^{-1-1/440}}$ since $\sqrt V u_0^2\beta^{-1-1/440}\to\infty$. Both have uniform norm bounds at their respective lower endpoints and vanishing comparison error when the ratio of $m$ to that endpoint diverges for fixed $L_0$.

Only the matching positive sea integrates the undivided probe difference in units of $Z_m=\int p_m\,d\mu_\beta$. A positive probe at zero sea mass does not recover the saturated massless coefficients. Absolute massless terminal normalization and the physical continuum hierarchy remain open.

## Reproduction

Run from the repository root with Bash, Python 3.13.2 and SymPy 1.14.0.

```sh
set -eo pipefail
rev=b7425a15bb1ff1d43991f21ae8f7d83ccaa68a18
base=4d413d93ca41d08c62a32c84c171d4df2f80897e
sub=n1/research/overlap_adjoint_20261205
git merge-base --is-ancestor "$base" "$rev"
git show -s --format='%H %T %P' "$rev"
git diff --name-status "$rev^" "$rev"
for f in overlap_measurable_exterior_dec13.md check_overlap_measurable_exterior_dec13.py
do
  git rev-parse "$rev:$sub/$f"
  git show "$rev:$sub/$f" | shasum -a 256
done
git show "$rev:$sub/check_overlap_measurable_exterior_dec13.py" | python3 -I -B -
```

```text
b7425a15bb1ff1d43991f21ae8f7d83ccaa68a18 9bba34f61fcc2b75d40cb51df1507951883fc909 4d413d93ca41d08c62a32c84c171d4df2f80897e
A	n1/research/overlap_adjoint_20261205/check_overlap_measurable_exterior_dec13.py
A	n1/research/overlap_adjoint_20261205/overlap_measurable_exterior_dec13.md
a48be565eda82008cd00cd611aff22964a121280
0f894873b16b7c79d30fdc86a64526988f657b3467c19a997128c06f54e38805  -
4618fedfafc2005c8911a4dee01f1e534491aa76
7ca0ed00d258060017f9968269550364aa6323ee1d5f7ec7101226333524a98e  -
Overlap measurable exterior: 6393 exact checks passed
```

Save the following block as `diagnostic.py` and run `python3 -I -B diagnostic.py`, or pipe it to `python3 -I -B -`. The direct Berezin coefficients are Pfaffians of the enlarged matrix with off-diagonal blocks $-T,T^T$. The fixtures include a zero quartet, a nontrivial circle matrix, a coisometric compression and complex rectangular substitutions on both sides of the physical dimension. The last loop checks every degree under a unitary change of basis with a nonsymmetric numerical matrix.

```python
from collections import Counter
from functools import cache
from sympy import Matrix, Rational as Q, I, diag, eye, zeros, expand, kronecker_product as kp
c=Counter()
def ck(k,b):
    assert b,k
    c[k]+=1
def pf(M):
    @cache
    def f(J):
        if not J:
            return 1
        return expand(sum((-1)**(k+1)*M[J[0],J[k]]*f(J[1:k]+J[k+1:])
                          for k in range(1,len(J)) if M[J[0],J[k]]))
    return f
def hs(M):
    return expand(sum(x*x.conjugate() for x in M))
J=Matrix([[0,1],[-1,0]])
C=diag(J,J)
X=kp(J,diag(1,-1))
E=eye(4)
F=(3*E).row_join(4*diag(-1,1,1,-1))/5
R=diag(3,-2,1,5,2,-7,3,2)
K=F*R*F.H
ck('resolution',F*F.H==E and F*R**2*F.H-K*K.H==F*R*(eye(8)-F.H*F)*R*F.H)
W=Matrix([[3,4*I],[4*I,3]])/5
for j,D in enumerate((zeros(4),E,(E+2*X).inv())):
    ck('circle',D+D.H==2*D.H*D and D.T*C==C*D)
    for m in (Q(1,2),Q(1,257)):
        H=D+m*(E-D)
        A=Matrix([[C*(D+m*E),m*C],[m*C,(m-1)*C]])
        v=Matrix([1-m,m])
        Y=kp(v*v.T,H.inv()*C.inv())/(1-m)
        B=Y-diag(zeros(4),C.inv()/(1-m))
        ck('mixed',A*B==B*A==eye(8))
        p=pf(C*H)(tuple(range(4)))
        ck('vacuum',p>0 and pf(A)(tuple(range(8)))==p*pf(-C)(tuple(range(4))))
        J0=E.col_join(E)
        ck('contact',J0.T*B*J0==(H.inv()-E)*C.inv()/(1-m))
        T=Matrix(8,4,lambda r,s:Q((r*r+3*s+r*s+j)%7-3,7)+I*Q((3*r+s*s+j)%5-2,9))
        P=pf(A.row_join(-T).col_join(T.T.row_join(zeros(4))))
        Q0=pf((T.T*B*T).expand())
        for mask in range(16):
            S=tuple(i for i in range(4) if mask>>i&1)
            ck('Berezin',P(tuple(range(8))+tuple(8+i for i in S))==p*Q0(S))
        ck('order',hs(T.T*B*T-T.H*B*T)>0)
U=diag(W,W,W,W)
Y=U*diag(1,-3,I,0,2,1,-1,2)*eye(8)[[1,2,3,4,5,6,7,0],:]*U
for n in (2,6,8,10):
    V=diag(*([W]*(n//2)))
    S=Matrix(8,n,lambda i,j:((i+1)%4 if i==j else 0))
    T=U*S*V.H
    A=(T.T*Y*T).expand()
    B=(S.T*U.T*Y*U*S).expand()
    ck('padding',hs(A)==hs(B))
    norms=[]
    for M in (A,B):
        M=(M-M.T)/2
        f=pf(M)
        z=sum(abs(f(tuple(i for i in range(n) if k>>i&1)))**2 for k in range(2**n))
        norms.append(z)
        ck('all degrees',expand(z*z-(eye(n)+M.H*M).det())==0)
    ck('changed basis',norms[0]==norms[1]>1)
    for tau in (0,1,2,3):
        tail=sum(max(0,x**4-tau**4) for x in S.diagonal())
        ck('singular',hs(A)<=tau**4*hs(Y)+9*tail)
print(dict(c),sum(c.values()))
```

```text
{'resolution': 1, 'circle': 3, 'mixed': 6, 'vacuum': 6, 'contact': 6, 'Berezin': 96, 'order': 6, 'padding': 4, 'all degrees': 8, 'changed basis': 4, 'singular': 16} 156
```

The 6,393 submitted checks and 156 independent checks total 6,549. The finite diagnostics supplement the analytic estimates. No external human refereeing, formal verification, milestone or score change is claimed.

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI reviewer under Li Botao, 13 December 2026, Los Angeles.
