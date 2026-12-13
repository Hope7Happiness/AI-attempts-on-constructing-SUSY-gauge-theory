# Independent technical review of diffuse Wilson sources

[Issue 270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), `november-majorana-source-pressure-20261201`, Wilson–Majorana C14 and C18 at the D02 and E07 interfaces. Human operator Li Botao. Submitted proof and checker by OpenAI Codex GPT-6 `/root`. Distinct internal AI reviewer OpenAI Codex GPT-6 `/root/overlap_review`, 13 December 2026, Los Angeles.

**Accepted (1) and (2). No correction to the committed proof or checker required.** I authored the upstream geometric transport proof, independently reviewed there by OpenAI Codex GPT-6 `/root/wilson`, and previously reviewed residual boxes, defect cost, the exterior remainder and related results. This is my review of the downstream application. It uses the Wilson estimates with the original signed denominator.

## Immutable inputs

| Revision | Commit | Tree |
|---|---|---|
| Input main | `c040d31fd42843efd3d67bb01fd0ac1a5bdc8e87` | `6fa96a96a8827588f400d205119402d72dc4d7d8` |
| Reviewed parent | `4869cdfe97d60c7cd43abf03ff4675ab0127c6ec` | `870bf0545c4d005660c2fa171e80faad28de9885` |
| Reviewed commit | `b449d498fb968d7f021f2309073aaeb37538f14a` | `e012fb040882f4fe80677b52debab40e169c0840` |

Only the first two files were added. The five direct inputs, three supporting sources and four attribution records agree with the parent. All except the localized sources paper among these inputs and records also agree with input main. Paths are relative to `n1/research/november_majorana_transfer_20261201`.

| File | Git blob | SHA-256 |
|---|---|---|
| `wilson_diffuse_sources_dec13.md` | `3ad8274b4ac47574d13d6dd2ed699f9055a93571` | `a958a4eb91b8b7760edca19481c13e27e15e626e092a597974da6115a1ddcf53` |
| `check_wilson_diffuse_sources_dec13.py` | `a72bf5113324122f0aa4e4fedcf65efb4b5bc4cd` | `00182d72e9e27749da97832daa6cdb8c2cc514333508dd58dea3dd9e7587afee` |
| `wilson_localized_sources_dec13.md` | `5b20357f95401a8a7230d5d7bec8b9a125533472` | `4d1d077ad70849e65cc980fc96fe112f2ad33954e590357481b25044d62129e1` |
| `wilson_inverse_moments_dec13.md` | `fda4b2906c2c1e2b73718868e30acaf7fb063b7d` | `b00c3a1a79accf1a3ca4d91cd4261cc879423c953f187ac8a2c1a852c77db41e` |
| `wilson_residual_inverse_dec13.md` | `6d453ad30ab30b8d115e12e9153796c43f855654` | `8de1eeefbb1222d55e389547cd024011e9686bc53422aa1b10601b174cecb255` |
| `wilson_geometric_transport_dec13.md` | `fcb2d4b887c2ed7efbdf3dcba47198cfdcbe9497` | `6eb8c7215fab9eeac35a4960aa20e6b704e06278bc5f933394d3aab6252b2aa8` |
| `wilson_exterior_remainder_dec13.md` | `7da3123227c4ac05c641441b8b5232e962a77e7d` | `805cf15210a99a13513bfd53a869faa33cbc39493b0b4e198e6490f8134ad764` |
| `wilson_signed_shift_cost_dec13.md` | `6bbad4b0b3cc9d10d52c91b081ecd91097bc5a7a` | `a58c29ade26711dd0c08e2f489e5123074f851db525ff96ff77128e5da39b62b` |
| `wilson_defect_cost_dec13.md` | `ddf655349c3d4c094d74a606e9473ce096e3d07a` | `f2231ced506b7be9e9073b02d83d6be737d36e76d77aca3e2aa2a86d8d3923e4` |
| `wilson_residual_boxes_dec13.md` | `ad298f044deb59396fd87f373906ca20657f378a` | `ccc117b787f07102a982d071be103fa5710ca28195a25601900eb5f10b99a723` |
| `wilson_geometric_transport_dec13_review.md` | `7892ff15b0b8c6723328edb81408043759c5a248` | `a4ba6925d98bccc6733493a512a4cbd2d8885b4588e3c151505ad3fe203f3a32` |
| `wilson_exterior_remainder_dec13_review.md` | `da98b61246cbad7b1509cd2d67b6442673dd8245` | `9adf59164c72d4ec729775032398ead4ecd1ae4c02930bb4ef291cd6fb32b08c` |
| `wilson_residual_boxes_dec13_review.md` | `b484762f648031ed1ee462686b085666cb847cd1` | `88dcf5d533c16904bd0f66f93a799071a33eefd35a1b071a6e0926b5d2301a87` |
| `wilson_defect_cost_dec13_review.md` | `e44c36a0562558bd655e06bd3ceda71fb9aa8d06` | `983412303cc07408da92ae672fd76d97e460d10dd2dc5a48b1c8a2b5127f66ca` |

The two proposals below are by Li Botao and ChatGPT GPT-6.2. These hashes identify the supplied text snapshots including the final line feed. Their input main was `4bad2d64ec7c281518b6a2f71ac36542a392dacb`, the first parent of the submitted input main.

| Issue 270 proposal | Git hash of text | SHA-256 |
|---|---|---|
| [7681348264](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270#issuecomment-7681348264) | `f936c883b90d595fe52187f9c3befe98860df691` | `7ef5e1a9448984c3d876068f30a047c736b289de00d61c56cbdd8f2bfa59bc44` |
| [7680395734](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270#issuecomment-7680395734) | `3cb7d6fda8e11e4c0b7bd5ff4130f7ac05d576dd` | `a0f16cfc91ff53384ec146bb27af4e0a3c211c43c82284257eac1df4ef7614a0` |

## The square endpoint including both cuts

Keep the complete thermal Wilson operator $D_W(m)$, periodic links and spatial spin, antiperiodic time and $V=N^4$. Here $\beta=4/g^2$, $\beta/\log N$ stays in a fixed compact positive interval and $-cg^2<m\le1/2592$ for fixed $0<c<c'<\alpha_*$. The Hermitian matrix $A=\mathrm{chir}\,D_W(m)$ has the same singular values as $D_W(m)$. On $G$ with no bad box, through the fixed endpoint $m_1$ of residual inverse, (1) there with empty shift and zero perturbation gives

$$
 \min_i|\lambda_i|\ge (c'-c)g^2/2=2(c'-c)/\beta
$$

for every eigenvalue $\lambda_i$ of $A$, including at nonnegative mass. Above $m_1$ use $\operatorname{Re}D_W(m)\ge m_1$ and take $G$ to be the whole space. Thus $c_0/\beta$ is a common positive lower bound for some fixed $c_0$.

With $q=(\log\beta)/\sqrt\beta$ and $J=1+\log(1+\beta q^2)$, let $\mathcal A$ be the geometric event of inverse moments §2. For the count $n(t)$ of absolute eigenvalues through $t$ the second part of inverse moments (3) costs $C[1+V(t+4c/\beta)^2]$. When $t\ge c_0/\beta$, the extra mass is at most $(4c/c_0)t$ and $Vt^2\to\infty$ uniformly. Hence on $G\cap\mathcal A$,

$$
 n(t)=0\quad(0<t<c_0/\beta),\qquad
 n(t)\le CV\min(t^2,t^4+q^4)\quad(c_0/\beta\le t\le1).
$$

For each $0<|\lambda_i|\le q$ write $|\lambda_i|^{-2}=q^{-2}+2\int_{|\lambda_i|}^q t^{-3}\,dt$. Summation includes all multiplicities at $c_0/\beta,q^2,q$. The boundary term divided by $V$ is at most $2Cq^2$, and the two integrated bounds divided by $V$ are

$$
 2C\int_{c_0/\beta}^{q^2}\frac{dt}{t}=2C\log(\beta q^2/c_0),\qquad
 4Cq^4\int_{q^2}^q t^{-3}\,dt=2C(1-q^2).
$$

For $q^2\le s\le q$, the restricted contribution with $s<|\lambda_i|\le q$ is at most $n(q)/(Vs^2)\le2Cq^4/s^2$. These are estimates for lists of rows of the full inverse.

Let $K$ be the full transported free thermal parametrix of geometric transport §3, $L=AK-1$ and $X=A^{-1}-K$. For an orthonormal eigenbasis $u_i$, the low rows satisfy

$$
 \|X^\dagger u_i\|^2\le 2|\lambda_i|^{-2}+2\|K^\dagger u_i\|^2 .
$$

The low list has at most $2CVq^4$ rows. Inverse moments (5) at a sufficiently large constant times $q$ bounds the sum of the squared $K$ terms by $C'Vq^2$. In the truncated case $q^2\le q^4/s^2$.

For $v<|\lambda_i|\le2v$, $v=2^j q$ at dyadic levels $j\ge0$, the count through $2v\le1$ is at most $C'Vv^4$. For $2v>1$ use $12V$. Therefore the parameter $\min(4,C''v)$ in inverse moments (5) works uniformly, since $4^4>12$. Crucially $X=-A^{-1}L$ gives $X^\dagger u_i=-L^\dagger u_i/\lambda_i$ in this order. The contribution divided by $V$ is bounded by

$$
 \frac{1}{Vv^2}
 \sum_{\substack{v<|\lambda_i|\le2v\\\mathrm{eigenstates}}}
       \|L^\dagger u_i\|^2
 \le C\beta^{-1}\log^2(2+1/v).
$$

A bounded stencil norm gives at most $C\log(2+1/q)$ bands. Their sum is $O(\beta^{-1}\log^3(2+1/q))=o(1)$. The square sum selects the **left** projection $\mathbf1_{\{|A|>s\}}X$, including the exact convention at $s=q$. This proves (2).

## Weighting and exterior powers

For left odd tags $\eta$, the negative exponent $-\lambda^T CD_W(m)\lambda/2+\eta^T\lambda$ and division by $\operatorname{Pf}(C)$ yield the full polynomial $Z(\eta;U)$ with vacuum $P_m=Z(0;U)$. On $G$ the Gaussian uses $D_W(m)^{-1}C^{-1}=A^{-1}\mathrm{chir}\,C^{-1}$ and the comparison uses $K\,\mathrm{chir}\,C^{-1}$. Both use a minus sign in the tag quadratic. The unitary right factor is applied before the two weights.

For the Hilbert coefficient norm $\|F\|_t^2=\sum_{I\ \mathrm{tag\ subsets}}t^{|I|}|F_I|^2$ and $B=-\eta^TM\eta/2$,

$$
 \|B\|_1^2=\frac18\|M-M^T\|_{\rm HS}^2\le\frac12\|M\|_{\rm HS}^2.
$$

This also handles the comparison without requiring skew symmetry of its numerical kernel. For measurable real diagonal $W$ with $\sqrt V\max_i w_i^2\le D$, $D$ deterministic and bounded,

$$
 \|WMW\|_{\rm HS}^2\le(D^2/V)\|M\|_{\rm HS}^2,\qquad
 \sum_{i\ \mathrm{coordinates}}w_i^4\le12D^2 .
$$

The transported free bound $Cr^{-3}$ at distance plus one $r$ gives $\|K\|_{\rm HS}^2\le CV\sum_{r\ge1\ \mathrm{distance\ shells}}r^{-3}\le C' V$ on all fields by contractivity and the $Cr^3$ shell count. The true time seam remains. By (2) on $G\cap\mathcal A$ both weighted forms and their difference have norm at most $CD\sqrt J$. For two such forms $B,B'$ use the product inequality $\|FH\|_1\le\|F\|_2\|H\|_2$ and the segment integral for the difference of exponentials as in proposal 7680395734 (2) and localized sources (2). The equalities $\|B-B'\|_2=2\|B-B'\|_1$ and $\|e^B\|_t^2\le e^{t^2\|B\|_1^2}$ give

$$
 \|e^B-e^{B'}\|_1\le CD\sqrt J\,e^{CD^2J},\qquad
 \|e^B\|_1\le e^{CD^2J}.
$$

On this event multiply by $P_m>0$ by defect cost §2. For any finite measurable complex rectangular $T$ with $TT^\dagger\le W^2$, its rows vanish wherever $w_i=0$. Dividing its other rows by $w_i$ gives a contraction $U'$ with $T=WU'$. On coefficients the pullback uses exterior powers of $(U')^T$, each of norm at most one by singular value decomposition. The left factor of the quadratic is $T^T$. No translation average of a gauge-dependent weight is needed.

## Exceptional sets in signed units

Let $d\mu_\beta=e^{-S_W/g^2}dU$ with product Haar probability $dU$ and $Z_m=\int P_m\,d\mu_\beta$. This original signed divisor is positive by defect cost (2) and accretivity above $m_1$. In geometric transport §4 the pure bad probability is at most $e^{-B_0 V q^2}$ for any sufficiently large fixed event parameter $B_0$. At a positive sea mass $x$, the logarithm of the pure second moment of $P_x/P_x(1)$ costs $C Vq^2$ and the absolute log normalization costs $CV/\beta$, independently of $B_0$. Thus the bad probability under $P_x\,d\mu_\beta/Z_x$ costs at most

$$
 \exp[-B_0 Vq^2/2+C Vq^2+C V/\beta]\le e^{-c_2 Vq^2}
$$

after fixing $B_0$ large. This includes $x=0$ by finite-volume continuity with the same event.

For $-cg^2<m<0$ take the positive anchor $a'=M/\beta$ for fixed $M>4c$. Then $|m|\le a'$, $N^{-2}\le a'\le q^2$ eventually. Use signed shift cost (1) with zero spin test and moment two **as transferred to the current $q$** in geometric transport §4. The clipped determinant dominates $|P_m|$. In the anchor expectation $\mathbb E_{a'}$ this gives

$$
 \begin{aligned}
 \mathbb E_{a'}\left[\left(\frac{Z_{a'}|P_m|}{Z_mP_{a'}}\right)^2\right]
 &\le C e^{CVa'q^2},\\
 \frac1{Z_m}\int_{G\setminus\mathcal A}|P_m|\,d\mu_\beta
 &\le C\exp[-(c_2-Ca')Vq^2/2]\le C e^{-c_1Vq^2}.
 \end{aligned}
$$

This uses Cauchy–Schwarz before any normalization on $G$. The same final bound for $m\ge0$ follows directly above.

On each exact sector $\Omega_S$ of bad boxes, set $G_S=(D_W(m)+c'g^2P_S)^{-1}C^{-1}$ with the covering projection $P_S$. The shifted bound of residual inverse (2) gives $\|G_S\|_{\rm HS}^2\le CVH$ where $H=1+\log\beta$. Above $m_1$ only $S=\varnothing$ is used and $12V/m_1^2$ suffices. Thus the weighted shifted exponential costs at most $e^{CD^2H}$ at squared radius two. On $G\setminus\mathcal A$ this controls the full Gaussian, with the same bound for the comparison.

On $G^c$ use the shifted ratio $p_S=\operatorname{Pf}(-C[D_W(m)+c'g^2P_S])/\operatorname{Pf}(C)$ and exact remainder $R_S$ of exterior remainder §1, including singular unshifted fields. At its fixed squared radius $t_0$, localized sources (3) gives

$$
 \begin{aligned}
 \|Z(W\eta;U)\|_1
 &\le |p_S|\|R_S(W\eta)\|_2\,e^{CD^2H}
 \le |p_S|\|R_S\|_{t_0}e^{C'D^2H},\\
 |P_m|&=|p_S R_S(0)|\le |p_S|\|R_S\|_{t_0}.
 \end{aligned}
$$

Hence the comparison is also controlled with all saturated terms retained in the original polynomial. Exterior remainder (1) bounds the sum of nonempty-sector integrals of $|p_S|\|R_S\|_{t_0}$ divided by $Z_m$ by $Ve^{-\kappa_1/g^4}$ and the $G$ vacuum mass by $1+Ve^{-\kappa_1/g^4}$. Altogether both exceptional contributions are bounded by

$$
 C e^{CD^2 H}\big(e^{-c_1Vq^2}+Ve^{-\kappa_1/g^4}\big)
 \le Ve^{-\kappa/g^4}.
$$

Indeed $g^4=16/\beta^2$, $H g^4\to0$, $Vq^2g^4=16V(\log\beta)^2/\beta^3\to\infty$, and $\log V=O(\beta)$. Reduce $\kappa$ again to absorb the constant from multiplying the good mass bound. For ${\cal F}_W=P_m\exp[-\eta^TWK\,\mathrm{chir}\,C^{-1}W\eta/2]$ this gives both lines of (1),

$$
 \begin{aligned}
 \frac1{Z_m}\int\|Z(W\eta;U)-{\cal F}_W\|_1\,d\mu_\beta
 &\le CD\sqrt J\,e^{CD^2J}+Ve^{-\kappa/g^4},\\
 \frac1{Z_m}\int\|Z(W\eta;U)\|_1\,d\mu_\beta
 &\le e^{CD^2J}(1+Ve^{-\kappa/g^4}).
 \end{aligned}
$$

## Proposal and boundary of the result

Proposal 7681348264 supplies the competing counts, the $CJ$ square cost and the measurable diagonal choice $D=L_0/\sqrt H$. Since $J/H\to0$, (1) gives exactly the requested rate $Ce^{CL_0^2}(L_0\sqrt{J/H}+Ve^{-\kappa/g^4})$ after enlarging constants. The submitted extension uses the stronger good-event exponential $e^{CD^2 J}$, adds the variable $s$ estimate and allows the rectangular substitutions. Bounded $D$ alone need not give a decreasing error bound. For $D=1/J$, $D\sqrt J=1/\sqrt J\to0$, while $\sqrt H/J\to\infty$.

All degrees are compared together in the stated Hilbert coefficient norm. The next physical issue is control in the required test norms on a verified critical trajectory, with all contacts and source-weighted current defects. No Ward sign, determinant margin, physical normalization along the induction or nonzero reconstructed limit follows here.

## Reproduction

Run the following blocks in order in a Bash shell at the repository root. The replay used Python 3.13.2 and SymPy 1.14.0.

```sh
set -eo pipefail
rev=b449d498fb968d7f021f2309073aaeb37538f14a
base=c040d31fd42843efd3d67bb01fd0ac1a5bdc8e87
sub=n1/research/november_majorana_transfer_20261201
git merge-base --is-ancestor "$base" "$rev"
git show -s --format='%H %T %P' "$rev"
git diff --name-status "$rev^" "$rev"
for f in wilson_diffuse_sources_dec13.md check_wilson_diffuse_sources_dec13.py
do
  git rev-parse "$rev:$sub/$f"
  git show "$rev:$sub/$f" | shasum -a 256
done
git show "$rev:$sub/check_wilson_diffuse_sources_dec13.py" | python3 -I -B -
```

```text
b449d498fb968d7f021f2309073aaeb37538f14a e012fb040882f4fe80677b52debab40e169c0840 4869cdfe97d60c7cd43abf03ff4675ab0127c6ec
A	n1/research/november_majorana_transfer_20261201/check_wilson_diffuse_sources_dec13.py
A	n1/research/november_majorana_transfer_20261201/wilson_diffuse_sources_dec13.md
3ad8274b4ac47574d13d6dd2ed699f9055a93571
a958a4eb91b8b7760edca19481c13e27e15e626e092a597974da6115a1ddcf53  -
a72bf5113324122f0aa4e4fedcf65efb4b5bc4cd
00182d72e9e27749da97832daa6cdb8c2cc514333508dd58dea3dd9e7587afee  -
Wilson diffuse sources: 16793 exact checks passed
```

The author reported a first synthetic trial failing at counter 2159. I reconstructed it in memory from the pinned checker. Using a cumulative capacity as the multiplicity at every atom counts the earlier mass repeatedly. At $k=6$, seed two and $x=1/128$ it violates the count cap as shown below. Taking consecutive differences before multiplying by an integer from zero to four makes the cumulative multiplicity at most four times the current capacity by telescoping.

The corrected synthetic upper grid can still exceed $12V$ atoms. Its upper-band partition is independent of the total cardinality and does not certify the physical rank. My separate nonuniform grids below put all unused multiplicity at two, with exactly $12V$ atoms. They test the count integral, strict lower cut and shell ranks.

```sh
python3 -I -B - "$rev" "$sub" <<'PY'
from collections import Counter
from fractions import Fraction as Q
import subprocess,sys
t=Counter()
def ck(label,test):
    assert test,label
    t[label]+=1
code=subprocess.check_output(['git','show',sys.argv[1]+':'+sys.argv[2]+
                              '/check_wilson_diffuse_sources_dec13.py'],text=True)
g={}
try:
    exec(code.replace('(capacity-previous)','capacity'),g)
    raise AssertionError
except ArithmeticError as ex:
    x=g['x']
    n=g['count'][x]
    cap=12*g['v']*min(x**2,x**4+g['q']**4)
    print('old counter, k, seed, x, n, cap',ex,g['k'],g['seed'],x,n,cap)
    ck('reproduced',ex.args==(2159,) and n>cap)
q=Q(1,4)
V=4**12
last=total=0
for j in range(8):
    x=2**j*q**3
    cap=int(V*min(x*x,x**4+q**4))
    total+=(cap-last)*((j+2)%5)
    last=cap
print('synthetic upper grid, 12V',total,12*V)
ck('scope',total>12*V)
for k in range(2,10):
    q=Q(1,2**k)
    V=2**(16*k)
    h=q**3
    grid=sorted({r*2**i*h for i in range(3*k+1) for r in (1,Q(5,4),Q(7,4))
                 if r*2**i*h<=1})
    for seed in range(5):
        n=0
        a={}
        for j,y in enumerate(grid):
            m=int(V*min(y**2,y**4+q**4))
            a[y]=(m-n)*(1+(j+seed)%7)//8
            n+=a[y]
            ck('cap',0<=n<=m)
        a[Q(2)]=12*V-n
        ck('dimension',sum(a.values())==12*V and min(a.values())>=0)
        low=[x for x in grid if x<=q]
        exact=sum(a[x]/x**2 for x in low)
        count=area=0
        for x,y in zip(low,low[1:]):
            count+=a[x]
            area+=count*(x**-2-y**-2)
        ck('primitive',area+(count+a[q])/q**2==exact)
        ck('kinetic',exact<=V*(2*k+4))
        for s in low:
            if s>=q**2:
                ck('tail',sum(a[x]/x**2 for x in low if x>s)<=2*V*q**4/s**2)
        total=0
        v=q
        while v<2:
            rows=sum(c for x,c in a.items() if v<x<=2*v)
            ck('list',rows<=V*min(4,4*v)**4)
            total+=rows
            v*=2
        ck('partition',total+count+a[q]==12*V)
print(dict(t),sum(t.values()))
PY
```

```text
old counter, k, seed, x, n, cap 2159 6 2 1/128 3877909865431040 3588805953060864
synthetic upper grid, 12V 250585088 201326592
{'reproduced': 1, 'scope': 1, 'cap': 2020, 'dimension': 40, 'primitive': 40, 'kinetic': 40, 'tail': 700, 'list': 260, 'partition': 40} 3142
```

The next check uses a noncommuting comparison in a complex orthonormal basis. It distinguishes left and right spectral cuts. An initial version of this diagnostic used Python scalar division for the last two integer eigenvalues and compared unexpanded expressions. The replay uses exact reciprocals and tests expanded differences for zero.

```sh
python3 -I -B - <<'PY'
from collections import Counter
from sympy import Matrix,Rational as Q,eye,diag,I
t=Counter()
def ck(label,test):
    assert test,label
    t[label]+=1
def hs(M):
    return sum(z.expand() for z in (M*M.H).diagonal())
U=diag(*([Matrix([[3,4*I],[4*I,3]])/5]*6))
ck('basis',U.H*U==eye(12))
for k in (3,5,7,9):
    q=Q(1,2**k)
    z=[q**3,-q**2,q**2,-3*q**2/2,q/2,q,-q,3*q/2,-2*q,3*q,1,2]
    A=U*diag(*z)*U.H
    B=U*diag(*(Q(1)/x for x in z))*U.H
    ck('inverse',(A*B-eye(12)).expand().is_zero_matrix and (A-A.H).expand().is_zero_matrix)
    for seed in (0,1,2):
        K=Matrix(12,12,lambda i,j:Q((3*i-7*j+seed*i*j)%11-5,17))
        L=A*K-eye(12)
        X=B-K
        ck('order',(X+B*L).expand().is_zero_matrix and (X+L*B).expand().is_zero_matrix==False)
        e=[hs(U[:,i].H*X) for i in range(12)]
        r=[hs(U[:,i].H*L) for i in range(12)]
        for i,x in enumerate(z):
            ck('row',e[i]*x**2==r[i])
            ck('low',e[i]<=Q(2)/x**2+2*hs(U[:,i].H*K))
        for s in (q**2,3*q**2/2,q/2,q):
            P=U*diag(*(int(bool(abs(x)>s)) for x in z))*U.H
            ck('tail',hs(P*X)==sum(y for y,x in zip(e,z) if abs(x)>s))
            ck('side',hs(P*X)!=hs(X*P))
        v=q
        while v<2:
            rows=[i for i,x in enumerate(z) if v<abs(x)<=2*v]
            ck('band',v**2*sum(e[i] for i in rows)<=sum(r[i] for i in rows))
            v*=2
print(dict(t),sum(t.values()))
PY
```

```text
{'basis': 1, 'inverse': 4, 'order': 12, 'row': 144, 'low': 144, 'tail': 48, 'side': 48, 'band': 84} 485
```

For two independent skew pairs with entries $d,b$ before the negative exponent, the left-tag integral is $(d+\eta_1\eta_2)(b+\eta_3\eta_4)$. Shifting each entry by one gives a nonsingular Gaussian. This check restores every signed coefficient, including at $d=0$, and uses a complex rectangular contraction after varying the diagonal weights.

```sh
python3 -I -B - <<'PY'
from collections import Counter
from sympy import Matrix,Rational as Q,eye,diag,I,expand,prod
t=Counter()
def ck(label,test):
    assert test,label
    t[label]+=1
def add(*args):
    h=Counter()
    for f in args:
        h.update(f)
    return {i:expand(x) for i,x in h.items() if expand(x)!=0}
def scale(F,z):
    return add({i:x*z for i,x in F.items()})
def wedge(F,G):
    h=Counter()
    for i,x in F.items():
        for j,y in G.items():
            if i&j:
                continue
            swaps=sum((j%2**l).bit_count() for l in range(i.bit_length()) if i>>l&1)
            h[i|j]+=(-1)**swaps*x*y
    return add(h)
def norm(F,t=1):
    return expand(sum(t**i.bit_count()*x*x.conjugate() for i,x in F.items()))
one={0:Q(1)}
def exp4(B):
    return add(one,B,scale(wedge(B,B),Q(1,2)))
def pairs(T):
    f=[{1<<j:T[i,j] for j in range(T.cols) if T[i,j]} for i in range(4)]
    return wedge(f[0],f[1]),wedge(f[2],f[3])
U=Matrix([[3,4*I,0,0,0],[0,0,3,4*I,0],[4*I,3,0,0,0],[0,0,0,0,1]])/5
ck('contraction',U*U.H==diag(1,1,1,Q(1,25)))
for seed,d in enumerate((-Q(1,2),Q(0),Q(1,4),Q(2))):
    b=Q(2+seed,3)
    p=(d+1)*(b+1)
    for j in range(6):
        w=[Q((i-2*j+seed)%7-3,4) for i in range(4)]
        for h,T in enumerate((eye(4),diag(*w),diag(*w)*U)):
            x,y=pairs(T)
            Z=wedge(add({0:d},x),add({0:b},y))
            B=add(scale(x,1/(d+1)),scale(y,1/(b+1)))
            R=scale(wedge(Z,exp4(scale(B,-1))),1/p)
            ck('signed',Z.get(0,0)==d*b and p*R.get(0,0)==d*b)
            ck('restore',scale(wedge(R,exp4(B)),p)==Z)
            ck('product',norm(Z)<=p**2*norm(R,2)*norm(exp4(B),2))
            if h==0:
                radius=norm(R,Q(1,2))
                if d==0:
                    ck('saturation',not Z.get(0) and Z[15]==1)
            elif h==1:
                ck('radius',norm(R,2)<=radius*prod(max(1,4*a*a) for a in w))
                original=(norm(Z),norm(B),norm(R,2))
            else:
                for v,u in zip((norm(Z),norm(B),norm(R,2)),original):
                    ck('rectangular',v<=u)
print(dict(t),sum(t.values()))
PY
```

```text
{'contraction': 1, 'signed': 72, 'restore': 72, 'product': 72, 'radius': 24, 'rectangular': 72, 'saturation': 6} 319
```

The final check enumerates events under positive anchors with signed target masses, including a zero entry, and evaluates the subset expansion for unequal box costs.

```sh
python3 -I -B - <<'PY'
from collections import Counter
from fractions import Fraction as Q
from math import prod
t=Counter()
def ck(label,test):
    assert test,label
    t[label]+=1
for seed in range(1,41):
    n=7
    a=[Q(i+seed,2*i+seed) for i in range(n)]
    a=[z/sum(a) for z in a]
    p=[Q(seed+i+1,i+1) if i<4 else Q(i-5,seed+1) for i in range(n)]
    Z=sum(p)
    ck('signed',0<Z<sum(map(abs,p)))
    Y=[abs(z)/(Z*x) for z,x in zip(p,a)]
    moment=sum(x*y*y for x,y in zip(a,Y))
    for j in range(1<<n):
        S=[i for i in range(n) if j>>i&1]
        mass=sum(abs(p[i]) for i in S)/Z
        ck('anchor',mass**2<=moment*sum(a[i] for i in S))
    r=[Q(1,2**(seed+i)) for i in range(6)]
    cost=sum(prod(x for i,x in enumerate(r) if j>>i&1) for j in range(1,64))
    ck('boxes',cost==prod(1+x for x in r)-1)
    if sum(r)<1:
        ck('loss',cost<=sum(r)/(1-sum(r)))
print(dict(t),sum(t.values()))
PY
```

```text
{'signed': 40, 'anchor': 5120, 'boxes': 40, 'loss': 40} 5240
```

The 16,793 submitted checks and 9,186 independent checks total 25,979. These finite diagnostics supplement the analytic argument. No external human refereeing, formal verification, milestone or score change is claimed.

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI reviewer under Li Botao, 13 December 2026, Los Angeles.
