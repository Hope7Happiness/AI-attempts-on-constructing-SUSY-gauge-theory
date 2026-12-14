# Independent technical review of joint high-mode restoration at arbitrary terminal weights

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), `overlap-adjoint-20261205`, adjoint overlap C14 and C18 at D01. Human operator Li Botao. Proof and submitted checker by OpenAI Codex GPT-6 `/root`. Distinct internal AI reviewer OpenAI Codex GPT-6 `/root/overlap_review`, 13 December 2026, Los Angeles.

**Accepted (1)–(4), the two width criteria and the integrated comparison. No correction required.** The terminal weights can be arbitrarily large and finite. The relative estimates leave the absolute massless comparison dependent on the stated positive insertion.

The [proposal by Li Botao and ChatGPT GPT-6.2](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305#issuecomment-7687360465) supplied the joint restoration, its fine fourth-power estimate, complex centering and Parseval argument. I read the supplied `work/github_7687360465.txt` copy, Git blob hash `169c4096688f9806b1058fbd834f51eebe39e825`, SHA-256 `139bc0896ea7644ad031d82210c675c46118f3db4ecb53c55aa06c9305033108`. The new weighted inverse removes the terminal maximum from the error cost. The retained fine block, reciprocal norm control and rank estimate also go beyond that proposal.

I previously reviewed saturated rows, complex high modes, weighted phase, degree phase, scalar difference, relative high restoration and ordered pressure. I authored geometric transport in the separate spectral count work. I did not author this proof or its checker. Joint contact has a separate review assignment to `/root/scope`. I checked the contact identity and use of its upper estimate in this proof.

## Immutable inputs

| Revision | Commit | Tree |
|---|---|---|
| Input main | `f073dbaf3f3caefe03f11efa0e5420c6e93fbf92` | `5d066e7dceb3146381c68422f3ec23013ee2b049` |
| Ordered pressure | `64fae23b953cc64a4cfc7d59499c5731b89ce11a` | `b83ef87c735fb770f8f4213d787e98d7b6a44d7a` |
| Low selections | `9342949887bd7d488ab01ae6cd12c304dfa5499b` | `aa4dbc53c59eabd57e3a5fb8fdc9f7bfbd77f191` |
| Joint contact and sole parent | `a68cf9be146ad52144e02600a0fba500ed9b07ed` | `d96477b8718adc8174fe639603dca3907ac30a83` |
| Reviewed commit | `bad5c63a202cbd1572f9fa960139d3379b45e6d2` | `cce7b9bb2cc3ebcde2404b6f47dfc62efd826118` |

These revisions form a consecutive chain. Only the first two files below were added in the reviewed commit. The others agree with its parent and, from independent fine tags onward, with input main. Paths are relative to `n1/research/overlap_adjoint_20261205`.

| File | Git blob | SHA-256 |
|---|---|---|
| `overlap_joint_high_dec13.md` | `742808ca060c27177223fd7ffa3184691f66f911` | `c214393ee5fcd50f58eb7e957680e8f51550f6cf09ce63381f3ec8f0de425a24` |
| `check_overlap_joint_high_dec13.py` | `83d673b957c571072f9fe912fa8bb9fac46cb3a1` | `6e98eb062e9fc375efeaf356cfba7d7c38d6de4b02bc620634aee171937b22ed` |
| `overlap_joint_contact_dec13.md` | `a12142651cb00a9047d38adf5149cf9e5c763b5d` | `b59756aa7f0eea0431156efd4087615ede8d729e8edbcb904dd6aa2d21202559` |
| `overlap_independent_fine_tags_dec13.md` | `bd52858354b8feea035e0cf37c3842c9bbb785a3` | `3e0d2eb67d06f904b2a84be776f3085280d9611e8a651f65b4f8b27ec4ed0011` |
| `uv20_exact_blocking.md` | `f1c9be16f985bef85869c7c86f04981537aa3ca4` | `8556e72c4134d4cf227b5d9821d42398a1a32224ad6fe4cccfac3b8e47028d3f` |
| `overlap_relative_high_restoration_dec13.md` | `ca7313a6b2160d5936196c3b457aaf3ebc0aa319` | `ba8ab66f1b5e2cced088c2165b043605daa0fa3e00a32d5caf8c759ddb44fe60` |
| `overlap_calibrated_sea_dec13.md` | `59bf085ff794429fb746a0aa82717348afa39556` | `96af21f49ad30570873cf75ce329b2f08c340f0f189f4a573be954bf2c18070c` |
| `overlap_contact_norm_dec13.md` | `f9921d0b30d1b33cee589d0f434ef490b15dbc20` | `15cfee43075e4593a2019fbee6c0302743883b664587e9de33eb84ccf7482231` |
| `overlap_exterior_marks_dec13.md` | `224600591d631afdbf8ff4699f3f48db438a3905` | `51831c7bf1d332d2d7bf6aa1d23b6da4683b6de4b95d4b15ea981502c5653f5e` |
| `overlap_all_weight_supremum_dec13.md` | `d602d6f8eb6379a033603e6922dfbb6c0ac78212` | `3f8415777177a602a99566890e9cb8e1cb8877e5959eb80df65c5e2d9f47c227` |
| `overlap_saturated_rows_dec13.md` | `f3908e5c8912b28f3e2cba70c52d6b438a9e5ba1` | `47ab87e25fd7575d4f94d284ae2b358f1684fe6999b81c78bd138d8152d4dc77` |
| `measure_and_chiral.md` | `1fd51842e3580d4434ec28a75565c891257b1d13` | `9055d2f9277aab8a17c63934c7b89ebc5bead1fa73cfb06267add305f9326ca0` |
| `spectral_mass.md` | `a810a09999f758d7e4cd4db668409fff03e6bf27` | `5e675e5ff11d177a23dff6f4f418949cb137157bdc3899e77d9729dd9e6da2b7` |
| `local_mass_spurion_full_sources.md` | `f147a4b3a61fe622be2d04e432dcf75577bb3149` | `37afa5c959a3bfae9bd86406d6304887afddd9a0db3510e57c269229e95f7425` |
| `onsite_axial_sources.md` | `39d638ac8608e7137b3beb9999f097246f63d3ce` | `1651163646a9004c0aa3f19a8eb456526a2d076461f925b6b65f055aa04bd6b5` |
| `../november_majorana_transfer_20261201/adjoint_full_operator_audit.md` | `e0df2c4aea51bad1a8258f4d1d01f2cfa63d50e8` | `f3f3083e3c1dae7fdd2c97caa3fbded1a2df86d9d7e702b6ff6883f947bafa03` |
| `../november_majorana_transfer_20261201/adjoint_full_operator_sources.json` | `b51853f63237ff5ad1f473e70d707ef04554cc34` | `518cadf7bc967fab0662dc79e7fab6f2ba6f2deef2b59ba6268f3ffb75e3dd96` |
| `../joint65_20261211/overlap_current_hierarchy_dec12_second.md` | `8cc959ebc71872fcc55fdd74da7bb434ae5a2b4a` | `735d09fa3caedfb9e79a33a42dcd8404c384b78c31d09933f346b359e91646a0` |
| `massive_vacuum_bulk.md` | `4edc8e693b09c4f71a071c1a8e5c1aa959319a42` | `e306b92933d7cbd8c7bc1cef1bbb40a953bd6531b35c9a81a0084f001ed5dcb5` |
| `overlap_complex_profiles_dec13.md` | `b8801bf3fe7797648958d08e70afbd4595ad6c47` | `125c48fe83cfedad2d110238bca79b05640f5cefe9603638c78164afd9429e47` |
| `overlap_massless_visibility_dec13.md` | `ca086e01f04d37a84e73e96fae2f9d41ccf9fd98` | `cbb5fd532ff90b5ec58765401ef7ebce30ce7ae93243aa2a1dac6b3bcf47f3c1` |

KaTeX 0.16.21 parsed 11 displayed and 97 inline manuscript expressions in strict mode.

## Restored blocks and the weighted inverse

Keep the thermal half overlap $D$ on $N=32\cdot3^i$, $V=N^4$, with periodic links and spatial spin, antiperiodic time spin, smooth gauge collar $d\mu_\beta$, positive Majorana exponent and auxiliary divisor $\operatorname{Pf}(-C)$ for charge $C$. At zero mass the tags on $\lambda,\chi,\chi_b$ are independent. The fine auxiliary $\chi$ contributes its original Gaussian with quadratic $-W_{\rm aux}^2 C^{-1}$ for nonnegative site weights $W_{\rm aux}$. It has no mixed contraction with the terminal noise. Let $W,W_t$ be the corresponding weights on $\lambda,\chi_b$ and let $Q$ retain $2R$ prescribed terminal rows.

For ternary $3\le b\le N/32$, exact blocking §3 gives $QQ^T=1$, spin compatibility, mean $b^{-1/2}Q\lambda$ and noise covariance $-c_b C^{-1}$ with $c_b=(1-b^{-1})/2$. For left tags the noise quadratic has the positive sign. With $s_b=(1+b^{-1})/2$, $x=2/(b+1)$ and $H=s_b W_t^2$,

$$
 \sqrt{x}\,H^{1/2}=b^{-1/2}W_t,\qquad
 (1-x)H=c_b W_t^2 .
$$

Thus for invertible $D$ the full quadratic before right multiplication by $C^{-1}$ is

$$
 A D^{-1}A^\dagger+\operatorname{diag}(0,(1-x)H),
 \qquad A=\binom{W}{\sqrt{x}\,H^{1/2}Q}.
$$

This follows from the two independent Berezin integrals without requiring a common fine weight. In the Hermitian part $U=AA^\dagger+\operatorname{diag}(0,(1-x)H)$ the mixed contact $W Q^T\sqrt{x}\,H^{1/2}$ survives. Only the integrated scalar comparison below will use a common fine weight.

The circle gives $(D^{-1}-1)^\dagger=-(D^{-1}-1)$ and squared modulus $(D^\dagger D)^{-1}-1$. Restricting to singular values above $0<h\le1$ therefore gives $\|K_{\rm hi}\|_{\rm op}\le h^{-1}$ and keeps the charge transpose. For $L=\operatorname{diag}(1,H^{1/2})$, the high increment before charge is $LEL$ of (1), with the fine block omitted from the increment at $\delta=0$. Then $E^\dagger=-E$ for either choice. For $s=\|W\|_{\rm op}^2$,

$$
 \begin{aligned}
 \|W K_{\rm hi} W\|_{\rm HS}^2
 &\le\tfrac12\sum_{i,j\ \mathrm{fine\ slots}}
  (W_i^4+W_j^4)|(K_{\rm hi})_{ij}|^2
 \le h^{-2}\sum_{i\ \mathrm{fine\ slots}}W_i^4 ,\\
 \|W K_{\rm hi}Q^T\|_{\rm HS}^2
 &=\|Q K_{\rm hi}W\|_{\rm HS}^2\le 2Rs/h^2,\\
 \|Q K_{\rm hi}Q^T\|_{\rm HS}^2&\le 2R/h^2 .
 \end{aligned}
$$

This verifies (1). For $\delta=0$ the image in the fine output has dimension at most $2R$, and the entire terminal output has dimension $2R$. Hence $\operatorname{rank}E\le4R$ even at zero weights.

Let $T$ denote the quadratic at zero before charge. For any real interpolation $T+tLEL$ has Hermitian part $U$. At zero put

$$
 B=\begin{pmatrix}1&T\\-T^\dagger&1\end{pmatrix},
 \quad J=\begin{pmatrix}0&1\\-1&0\end{pmatrix},
 \quad L_2=\operatorname{diag}(L,L).
$$

The Hermitian part of $B$ is one. The product $(1+J)^\dagger B$ has diagonal $1+T^\dagger,1+T$ and off-diagonals $T-1,1-T^\dagger$. Its Hermitian part consists of two copies of $1+U$, where

$$
 1+U-(1-x)L^2=\operatorname{diag}(x1,1)+AA^\dagger\ge0 .
$$

With $y=B^{-1}L_2v$, commute $L_2$ with $J$ and use $(1+J)^\dagger(1+J)=2$ to obtain

$$
 (1-x)\|L_2y\|^2
 \le \operatorname{Re}\langle(1+J)y,L_2v\rangle
 \le\sqrt2\,\|L_2y\|\,\|v\|.
$$

This proves (3), including $L_2y=0$. It holds along the entire real interpolation. The width assumption ensures $1-x\ge1/2$. No inverse of a weight has entered.

## Complex coefficient, saturation and tail

For the two nonauxiliary tag lists $\eta$, the definition
$F(z)=\exp[(z-1)\eta^TLELC^{-1}\eta/2]F$
changes only the selected high quadratic. The full vacuum and all contacts are fixed. The coefficient norm is the Hilbert norm with orthonormal ordered tag monomials. Each skew pair of size $a$ contributes $1+|a|^2$ to the squared norm of its Gaussian. By unitary charge and the skew congruence, the fourth power of the norm ratio is

$$
 \frac{\det[1+(T+zLEL)^\dagger(T+zLEL)]}{\det(1+T^\dagger T)}
 =\det(1+Y),\qquad
 Y=L_2 B^{-1} L_2\begin{pmatrix}0&zE\\-\bar zE^\dagger&0\end{pmatrix}.
$$

The rectangular determinant exchange moves one $L_2$ to the left. For $d=\|E\|_{\rm HS}^2/[2(1-x)^2]$, (3) gives $\|Y\|_{\rm HS}^2\le8d|z|^2$. The determinant is positive. Applying the scalar log inequality to the eigenvalues of $(1+Y)^\dagger(1+Y)$ gives

$$
 \log\frac{\|F(z)\|_1}{\|F(0)\|_1}
 \le\tfrac14\operatorname{Re}\operatorname{Tr}Y+\tfrac18\|Y\|_{\rm HS}^2 .
$$

For each complex direction $z$ differentiate at real $t=0$ along $tz$. With the first argument conjugate linear,

$$
 \tfrac14\operatorname{Re}\operatorname{Tr}Y
 =\left.\frac{d}{dt}\log\|F(tz)\|_1\right|_{t=0}
 =\operatorname{Re}(\gamma z),\qquad
 \gamma=\frac{\langle F(0),F'(0)\rangle}{\|F(0)\|_1^2}.
$$

This identifies both components, including the sign of the imaginary part at $z=i$. At $\delta=0$, $\operatorname{rank}Y\le8R$. At unit $z$ maximizing the real part, $|\gamma|\le\sqrt{8R}\sqrt{8d}/4=2\sqrt{Rd}$. For real $t$ the dependence of the two-copy matrix is affine. Write $Y_t$ for the same matrix $Y$ at step one based at $t$. Then

$$
 \left|\frac{d^2}{dt^2}\log\|F(t)\|_1\right|
 =\tfrac14|\operatorname{Re}\operatorname{Tr}(Y_t^2)|
 \le\tfrac14\|Y_t\|_{\rm HS}^2\le2d .
$$

Integration against $1-t$ on $[0,1]$ gives the two-sided log estimate in (2).

For singular $D$ use $D_\theta=(1+e^{i\theta}(2D-1))/2$ along invertible angles. The original high projection is held fixed even for a threshold eigenvalue. It commutes with $D_\theta$ by normality. The charge transpose fixes $D,D^\dagger$ and reverses multiplication, hence fixes $D^\dagger D$ and its finite spectral projections. On the chosen high space the inverse converges. The deformed circle still gives anti-Hermiticity, which suffices without chiral oddness. At nonzero angle use the actual deformed high norm in $d$ before passing to the limit. Undivided Berezin coefficients converge, including the kernel terms. The exterior multiplication has inverse given by negating its exponent. Therefore $F=0$ implies $F(z)=0$ identically, and $F\ne0$ ensures $F(0)\ne0$ even after saturation. This justifies passing the normalized quantities to the limit on precisely the nonzero fields.

For $G_k=[z^k]e^{-\gamma z}F(z)$, Parseval at $r>1$ gives

$$
 \sum_{\substack{k\ge1\\\mathrm{Taylor\ orders}}}
 r^{2k}\|G_k\|_1^2
 \le(e^{2dr^2}-1)\|F(0)\|_1^2 .
$$

The constant coefficient was subtracted. Cauchy on $k\ge j$ costs $r^{-j}/\sqrt{1-r^{-2}}$. The scalar prefactor relative to $\|F\|_1$ is at most $e^d$ by (2). This proves (4). At $\delta=0$ dropping the scalar adds at most

$$
 \frac{|e^\gamma-1|\|F(0)\|_1}{\|F\|_1}
 \le e^d |1-e^{-\gamma}|\le e^d(e^{2\sqrt{Rd}}-1).
$$

At $r=\sqrt2$ the geometric tail prefactor is $2^{-(j-1)/2}$, agreeing with the proposal's truncation through order $j-1$ in its centered norm units.

## Widths and the physical integral

For $\beta/\log N$ in a fixed compact positive interval use $W=\sqrt{s}\,1$, $0\le s\le m_0$. The calibration uses the physical homogeneous mass law. Its mean degree one and the massive vacuum bulk derivative lower bound $3V/256$ in squared mass give $1\ge3V m_0^2/128$. Thus $s\le C/N^2$. The width in the terminal test can vary after this calibration. Since $R\le6N^4/b^4$ and $x\le2/b$,

$$
 h^2 d\le 24\delta V s^2+96(N^4s/b^5+N^4/b^6).
$$

At fixed $h>0$, $\delta=1$ gives bounded $d$ for $b\ge cN^{2/3}$, so increasing the Taylor order gives uniformly small relative error. This includes $s=m_0/2$ from the independent fine tags. At $\delta=0$ the pure fine high Gaussian remains and

$$
 d\le C_h(N^2/b^5+N^4/b^6),\qquad
 Rd\le C_h(N^6/b^9+N^8/b^{10}).
$$

The centered order-zero term suffices for $b/N^{2/3}\to\infty$. The uncorrected value at zero suffices for $b/N^{4/5}\to\infty$. At $b=N/32$ both $d$ and $Rd$ are bounded by $C_h/N^2$, so the two square-root costs are at most $C_h/N$. These are sufficient conditions.

Let $P=Q^TQ$, $p(M)$ the doubled insertion on $\lambda+\chi$ and $Z_0=\int p(0)\,d\mu_\beta$. The joint-contact upper bound uses the common fine weight. Its contact determinant costs at most $\exp(12Vs^2+2Rs x)$ before taking the fourth root. Thus any uniform relative error bound from above multiplies at most

$$
 \frac{e^{3Vs^2+Rs x/2}}{Z_0}
      \int p(s1+xP)\,d\mu_\beta
$$

after division by the two contact norms, terminal supremum and integration. Both contact norms are at least one. For any fixed field the error is continuous in finite terminal weights away from zeros of $F$. At a zero the relative bound times $\|F\|_1$ tends to zero, so its absolute extension is continuous there as well. A countable rational supremum suffices for measurability. A gauge spectator bounded by one does not increase the absolute error. A uniform bound on the physical integral is still needed for the stated absolute convergence argument. The result gives no susceptibility, low-sector visibility or continuum conclusion.

## Reproduction

Run this block at the repository root under Python 3.13.2.

```sh
rev=bad5c63a202cbd1572f9fa960139d3379b45e6d2
sub=n1/research/overlap_adjoint_20261205
git show -s --format='%H %T %P' "$rev^" "$rev"
git diff-tree --no-commit-id --name-status -r "$rev" | tr '\t' ' '
for f in overlap_joint_high_dec13.md check_overlap_joint_high_dec13.py overlap_joint_contact_dec13.md
do
    git rev-parse "$rev:$sub/$f"
    git show "$rev:$sub/$f" | shasum -a 256
done
git show "$rev:$sub/check_overlap_joint_high_dec13.py" | python3 -I -B -
```

```text
a68cf9be146ad52144e02600a0fba500ed9b07ed d96477b8718adc8174fe639603dca3907ac30a83 9342949887bd7d488ab01ae6cd12c304dfa5499b
bad5c63a202cbd1572f9fa960139d3379b45e6d2 cce7b9bb2cc3ebcde2404b6f47dfc62efd826118 a68cf9be146ad52144e02600a0fba500ed9b07ed
A n1/research/overlap_adjoint_20261205/check_overlap_joint_high_dec13.py
A n1/research/overlap_adjoint_20261205/overlap_joint_high_dec13.md
742808ca060c27177223fd7ffa3184691f66f911
c214393ee5fcd50f58eb7e957680e8f51550f6cf09ce63381f3ec8f0de425a24  -
83d673b957c571072f9fe912fa8bb9fac46cb3a1
6e98eb062e9fc375efeaf356cfba7d7c38d6de4b02bc620634aee171937b22ed  -
a12142651cb00a9047d38adf5149cf9e5c763b5d
b59756aa7f0eea0431156efd4087615ede8d729e8edbcb904dd6aa2d21202559  -
{'contact': 72, 'row cost': 72, 'rank': 72, 'coercivity identity': 72, 'contact remainder': 72, 'weighted inverse': 432, 'ratio': 144, 'quadratic cost': 144, 'parallel': 144, 'second': 144, 'real curvature': 144, 'rank trace': 144, 'anti-Hermitian': 1, 'saturated pair limit': 54}
Overlap joint high: 1711 exact checks passed
```

I ran the following independent block under Python 3.13.2 with SymPy 1.14.0. Two conjugate sectors have charge pairs at each eigenvalue. At zero angle the low eigenvalues are $(1\pm3i)^{-1}$ or zero, the high ones $(1\pm i)^{-1}$ at $h=1/2$. Applying the same phase $(1+i\theta)/(1-i\theta)$ to $2D-1$ tests nonreal $\gamma$ while keeping the selected space fixed. The two values $x=1/2,1/5$ give widths $3,9$. The code uses $t$ for the diagonal of $\sqrt x H^{1/2}$, including zero, unequal entries and $10^6$, and tests auxiliary weights through $10^8$.

For each sector I compute undivided coefficients by bordered minors of $\left(\begin{smallmatrix}D&A^T\\-A&P\end{smallmatrix}\right)$ with $P$ the terminal noise extended by zero, then apply ordered exterior multiplication separately. The degree sign is for all first charge partners preceding all second partners. This tests both choices of $\delta$, including mixed contacts, forced kernel pairs, norm, quadratic cost, drift, rank and curvature. Eleven examples have nonreal drift. The degree-13 Taylor polynomial bounds a real exponential from below. At real $|\gamma|\le1$ I enclose $e^\gamma$ by its degree-16 polynomial with radius $2|\gamma|^{17}/17!$ using the geometric bound on the remaining series. The squared error is convex in that scalar, so testing both endpoints suffices for $j=1,2,3$ at $r=\sqrt2$. For the singular test, multiplication by $(1-i\theta)^2(1\pm\theta)^3$ clears denominators in every bordered minor, with resulting degree at most five. Six invertible angles then determine the zero-angle value.

```python
from collections import Counter
from itertools import combinations,product
from math import prod,comb,factorial
from sympy import Matrix,diag,eye,zeros,I,Rational as Q,expand,sqrt,conjugate
from sympy.polys.matrices import DomainMatrix

hits=Counter()
def check(key,ok):
    if not ok:
        raise ArithmeticError((key,hits))
    hits[key]+=1
def det(A):
    a=DomainMatrix.from_Matrix(A.applyfunc(expand))
    return expand(a.domain.to_sympy(a.det()))
def block(A,B,C,D):
    return A.row_join(B).col_join(C.row_join(D))
def norm(a):
    return expand(a*conjugate(a))
def hs(A):
    return sum(norm(x) for x in A)
def combine(items):
    ans=Counter()
    for f,c in items:
        for i,v in f.items():
            ans[i]+=v*c
    return {i:expand(v) for i,v in ans.items() if expand(v)!=0}
def wedge(h,f):
    a=Counter()
    for (i,j),u in h.items():
        mask=(1<<i)+(1<<j)
        for s,v in f.items():
            if mask&s==0:
                power=(s%(1<<i)).bit_count()+(s%(1<<j)).bit_count()
                a[mask+s]+=(-1)**power*u*v
    return combine([(a,1)])
def gram(f,g):
    return expand(sum(conjugate(a)*g.get(s,0) for s,a in f.items()))

# For a sector in the charge-pair basis, the exponential has skew
# blocks [0,T] and [-T^T,0]. Border by the fine matrix before division.
def exterior(D,A,P):
    n=A.rows
    big=block(D,A.T,-A,P)
    F={}
    for j in range(n+1):
        pairs=list(combinations(range(n),j))
        for u,v in product(pairs,repeat=2):
            rows=[0,1]+[2+i for i in u]
            cols=[0,1]+[2+i for i in v]
            s=sum(1<<i for i in u)+sum(1<<(n+i) for i in v)
            F[s]=(-1)**(j*(j-1)//2)*det(big.extract(rows,cols))
    return combine([(F,1)])

def sector(sign,pole,theta,delta,x,w,t):
    # Both conjugate sectors receive the same phase on the overlap circle.
    d0=0 if pole else 1/(1+3*sign*I)
    phase=(1+I*theta)/(1-I*theta)
    values=[expand((1+phase*(2*a-1))/2) for a in (d0,1/(1+sign*I))]
    D=diag(*values)
    k=expand(1/values[1]-1)
    n=2+len(t)
    q=Matrix([[3,4],[-4,3]])[:len(t),:]/5
    A=diag(*w).col_join(diag(*t)*q)
    H=diag(*(a*a/x for a in t))
    noise=diag(zeros(2),(1-x)*H)
    L=diag(eye(2),*(a/sqrt(x) for a in t))
    a=diag(*w).col_join(sqrt(x)*q)
    E=a*diag(0,k)*a.T
    E[:2,:2]=delta*E[:2,:2]
    M=(L*E*L).applyfunc(expand)
    high={(i,n+j):M[i,j] for i,j in product(range(n),repeat=2) if M[i,j]}
    full=exterior(D,A,noise)
    F=[full]
    for r in range(1,n+2):
        F.append(combine([(wedge(high,F[-1]),Q(1,r))]))
    check("nilpotent",not F[-1])
    F=[combine([(F[r],comb(r,i)*(-1)**(r-i)) for r in range(i,len(F))]) for i in range(n+1)]
    check("contact sign",F[0]==exterior(D,A,noise-M))
    check("full",combine([(f,1) for f in F])==full)
    check("low drift",F[1]==wedge(high,F[0]))
    check("rank",delta or E.rank()<=2*len(t))
    check("row budget",hs(E)<=norm(k)*(delta*sum(v**4 for v in w)
          +len(t)*(2*x*max(w)**2+x*x)))
    if not values[0]:
        check("kernel image",bool(full)==bool(w[0] or any(t)))
        if full:
            check("forced",min(i.bit_count() for i in F[0])>=2)
    else:
        T=(A*D.inv()*A.T+noise-M).applyfunc(expand)
        U=A*A.T+noise
        check("real contact",T+T.H==2*U)
        B=block(eye(n),T,-T.H,eye(n))
        L2=diag(L,L)
        inv=(L2*B.inv()*L2).applyfunc(expand)
        for z in (1,I,1+2*I):
            S=T+z*M
            f=combine([(v,z**r) for r,v in enumerate(F)])
            check("norm",gram(f,f)==norm(D.det())*det(eye(n)+S.H*S))
            Y=(inv*block(zeros(n),z*E,-conjugate(z)*E.H,zeros(n))).applyfunc(expand)
            check("two copy",hs(Y)*(1-x)**2<=4*norm(z)*hs(E))
            gamma=expand(gram(F[0],F[1])/gram(F[0],F[0]))
            check("parallel",expand(Y.trace())==expand(gamma*z+conjugate(gamma*z)))
    return F,hs(E)/(1-x)**2

def exp_lower(u):
    # Odd Taylor order gives a rigorous lower bound at either real sign.
    return sum(u**k/factorial(k) for k in range(14))
def experiment(pole,theta,delta,x,w,t):
    plus,d1=sector(1,pole,theta,delta,x,w,t)
    minus,d2=sector(-1,pole,theta,delta,x,w,t)
    d=d1+d2
    G=Counter()
    for seq in (plus,minus):
        entries={(i,j):gram(f,g) for i,f in enumerate(seq) for j,g in enumerate(seq)}
        if seq is plus:
            G=entries
        else:
            c=Counter()
            for (i,j),a in G.items():
                for (k,l),b in entries.items():
                    c[i+k,j+l]+=a*b
            G={k:expand(a) for k,a in c.items()}
    f0=G[0,0]
    total=expand(sum(G.values()))
    if f0==0:
        check("zero polynomial",all(a==0 for a in G.values()))
        return
    gamma=expand(G[0,1]/f0)
    if not theta:
        check("paired",gamma.is_real)
    elif gamma.is_real==False:
        check("complex example",True)
    check("orthogonality",G[0,1]-gamma*f0==0)
    R=2*len(t)
    check("rank drift",delta or norm(gamma)<=4*R*d)
    for z in (1,I,-I,1+I,Q(1,7)):
        value=expand(sum(conjugate(z)**i*z**j*a for (i,j),a in G.items()))
        exponent=expand(2*d*norm(z)+z*gamma+conjugate(z*gamma))
        check("centered",value<=f0*exp_lower(exponent))
    check("reverse",f0<=total*exp_lower(expand(2*d-gamma-conjugate(gamma))))
    for t0 in (0,Q(1,2),1):
        c=[expand(sum(comb(i+j,k)*t0**(i+j-k)*a for (i,j),a in G.items()
                 if i+j>=k)) for k in (0,1,2)]
        check("curvature",abs(2*c[0]*c[2]-c[1]**2)<=4*d*c[0]**2)
    for aux in (Q(0),Q(3,7),Q(10**8)):
        def attach(v):
            return {4*i+k:a*b for i,a in v.items() for k,b in ((0,1),(3,-aux**2))}
        a,b,c,e=[attach(v) for v in (plus[0],minus[0],plus[1],minus[1])]
        f=gram(a,a)*gram(b,b)
        check("auxiliary",f==f0*(1+aux**4)**2 and
              expand(gram(a,c)*gram(b,b)+gram(a,a)*gram(b,e)-gamma*f)==0)
    if theta or abs(gamma)>1:
        return
    lo=sum(gamma**i/factorial(i) for i in range(17))
    radius=2*abs(gamma)**17/factorial(17)
    for j in (1,2,3):
        for a in (lo-radius,lo+radius):
            weights=[1-a*sum((-gamma)**p/factorial(p) for p in range(j-k))
                     for k in range(2*len(plus)-1)]
            err=expand(sum(weights[i]*weights[k]*v for (i,k),v in G.items()))
            check("Taylor error",0<=err<=total*exp_lower(2*d)*(exp_lower(4*d)-1)*Q(2,2**j))

cases=[
    ((0,0),(0,)),((0,Q(1,3)),(0,)),((Q(1,3),0),(0,)),
    ((0,0),(Q(1,5),)),((Q(1,3),Q(1,3)),(Q(1,2),)),
    ((Q(1,2),Q(2,3)),(10**6,)),((0,Q(1,7)),(0,Q(3,5))),
    ((Q(1,5),Q(2,3)),(Q(1,4),10**6))]
for delta,(pole,phase) in product((0,1),((False,0),(True,0),(True,Q(1,9)))):
    for i,(w,t) in enumerate(cases):
        experiment(pole,phase,delta,Q(1,2) if i%2 else Q(1,5),w,t)
check("nonreal drift tested",hits["complex example"]>0)

# Clear two fine row denominators and three tag row denominators.
# Degree <=5, so six nonsingular angles determine the zero-angle value.
def at(u,sign,delta,t,z):
    D=diag(-I*u/(1-I*u),(1+sign*u)/((1-I*u)*(1+I*sign)))
    A=Matrix([[0,0],[0,Q(1,2)],[3*t/5,4*t/5]])
    M=A*diag(0,I*(sign-u)/(1+sign*u))*A.T
    M[:2,:2]=delta*M[:2,:2]
    return exterior(D,A,diag(0,0,t**2)+(z-1)*M)

nodes=[Q(1,i) for i in range(3,9)]
for sign,delta,t,z in product((-1,1),(0,1),(Q(0),Q(1,3)),(0,I)):
    pieces=[]
    for u in nodes:
        c=prod(-v/(u-v) for v in nodes if u!=v)
        pieces.append((at(u,sign,delta,t,z),c*(1-I*u)**2*(1+sign*u)**3))
    check("singular interpolation",combine(pieces)==at(Q(0),sign,delta,t,z))

for i in range(1,17):
    N=32*3**i
    s=Q(1,N**2)
    for j in range(1,i+1):
        b=3**j
        x=Q(2,b+1)
        R=6*(N//b)**4
        # Maximum of h^2 d allowed by the displayed data bound.
        mixed=R*(2*s*x+x*x)/(1-x)**2
        check("mixed width",mixed<=96*(Q(N**2,b**5)+Q(N**4,b**6)))
        check("all width",mixed+6*N**4*s*s/(1-x)**2<=mixed+24)
        check("uncorrected",R*mixed<=576*(Q(N**6,b**9)+Q(N**8,b**10)))
        if b*32==N:
            check("terminal period",mixed*N*N<=96*(32**5+32**6))
print(dict(hits))
print("Independent exact checks",sum(hits.values()))
```

```text
{'nilpotent': 96, 'contact sign': 96, 'full': 96, 'low drift': 96, 'rank': 96, 'row budget': 96, 'real contact': 64, 'norm': 192, 'two copy': 192, 'parallel': 192, 'paired': 28, 'orthogonality': 44, 'rank drift': 44, 'centered': 220, 'reverse': 44, 'curvature': 132, 'auxiliary': 132, 'Taylor error': 168, 'kernel image': 32, 'zero polynomial': 4, 'forced': 24, 'complex example': 11, 'nonreal drift tested': 1, 'singular interpolation': 16, 'mixed width': 136, 'all width': 136, 'uncorrected': 136, 'terminal period': 16}
Independent exact checks 2540
```

The 1,711 submitted and 2,540 independent exact checks total 4,251. These calculations supplement the analytic review. No physical gauge simulation, formal verification, external human refereeing, milestone or score change is claimed.

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI reviewer under Li Botao, 13 December 2026, Los Angeles.
