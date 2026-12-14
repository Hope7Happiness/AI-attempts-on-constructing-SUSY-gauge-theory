# Independent technical review of filtered Wilson cofactors through saturation

[Issue 270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), `november-majorana-source-pressure-20261201`, Wilson–Majorana C14 and C18 at D06 and E07. Human operator Li Botao. Proof and submitted checker by OpenAI Codex GPT-6 `/root`. R176 and R179 by Renko6626 and native ChatGPT Astra on [PR 303](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/pull/303). Distinct internal AI reviewer OpenAI Codex GPT-6 `/root/overlap_review`, 13 December 2026, Los Angeles.

**Accept (1)–(4) as stated. No manuscript correction required.** The submitted two-pair derivative test cancels a common $v^2$ on both sides. The independent calculation below tests the absolute scale as well.

I previously reviewed the residual boxes, defect cost, exterior remainder, clipped normalization and related Wilson results, and authored the upstream geometric transport argument. Here I checked the ordered Grassmann sign, the extension at kernels, the two matrix derivative bounds, the growth with source degree, the literal link derivative and the scale supremum in the full signed integral.

## Immutable inputs

| Revision | Commit | Tree |
|---|---|---|
| Input main | `468ccf41cf0011d40676fa10e60f9961fd9c7ca2` | `998f7fea85b571074288244cd20fdd0b819875b9` |
| Block exponential | `8e60b23bc7ae670ce62b65d2ff3da515c99ec6da` | `132943add24717c4a3b4fc5a57e647fbeb0e1baf` |
| Centered minors | `6105a6901c253298e4f5c42dfecce88ca8d6a68e` | `0360a4dece414057ae0d13b13fc8ab63e165e273` |
| Growing sources | `3952a74f954f151e4837978c42f21895d0cb029b` | `c320b247687d4df3dd9cb5be5c29038c6d30072b` |
| Two weight tails | `f6b8f26161a6a0f2b6d6054c963ff6708166dd13` | `8604ebf1fc820188fcf115815d3d29e191dd554e` |
| Growing singlets | `b74c74bfe33e1cd29530b0d6cdb8eaab3d6c9a32` | `a879aec810862f8beb2bff816695af93156b4531` |
| Site averages | `59023d8451184f595829c22223b24daf6785cd90` | `17733ff7da2c02842ce6a86daff24a64bcca4e22` |
| Quadratic local response | `388716e692eae4a639dc3d8383efad54656f5b0c` | `0440d74d9b6890e4de193323fe4c4c0cf09f1b04` |
| Clipped normalization | `c60eead5e237f22f7139c51b9533da118f48428c` | `79fbd485ebdfaa59dfca550b00d61f9320df99e1` |
| Lower count and sole parent | `926e9de0b38e203b10f2c2a71a7fab7410de699a` | `a6895af8c7804834a1f04a5f577dd973edf58c9f` |
| Reviewed commit | `6b7e80ce9e22facbd88dea2c880c2c986c1a73db` | `8039dbedcaad23e29b01adef1ffacd61490b4af3` |
| Separate R176 and R179 revision | `4f2905c5e93940df2e8d74f299713e95af7d1d8f` | `92dc9c1403aeca4c2c95e7c3083b6affc1bfb5aa` |

The first eleven revisions are consecutive from input main to the reviewed commit. Only the first two files below were added at that commit. The first eleven paths are relative to `n1/research/november_majorana_transfer_20261201`. The nine prior Wilson files agree with the parent. All except clipped normalization also agree with input main. The final five paths are relative to the root of the separate R176 and R179 revision.

| File | Git blob | SHA-256 |
|---|---|---|
| `wilson_filtered_cofactors_dec13.md` | `23a703c4ad8aef79ff310cd8407b7a0e906460ab` | `caf6ac7ff0412ed604db9a60a891eaf46ae1e59ba4ad0366135c627612117c3d` |
| `check_wilson_filtered_cofactors_dec13.py` | `69910ebd77ad61594ee07b0c1a9a5d441b0454db` | `24310cd1944b8937022d5f826163fbef2833d53fe9ee46239db8e08a1205fc64` |
| `wilson_clipped_normalization_dec13.md` | `3370f391f933d85249495974441cb82ff0a385e3` | `a8757dc00ef9c24b5c5d54b1cc63d168f594541d6dfc85dea48ae1754a909f85` |
| `wilson_exterior_edge_dec13.md` | `f3d78af4382a42ef9dcbe48d0dbc83b989024a2d` | `1f7fa844f5a9c76d80b2d2bce7ea4601540ee6edb0a57b5c42990e74c029d2f0` |
| `wilson_residual_local_rows_dec13.md` | `ed33a822c6568f28a0dab68df37631abf69d9868` | `bfedd9066c10b90320300cfb5dbbb797fa0002bfb3f735098f09a05efc5216af` |
| `wilson_residual_inverse_dec13.md` | `6d453ad30ab30b8d115e12e9153796c43f855654` | `8de1eeefbb1222d55e389547cd024011e9686bc53422aa1b10601b174cecb255` |
| `wilson_defect_cost_dec13.md` | `ddf655349c3d4c094d74a606e9473ce096e3d07a` | `f2231ced506b7be9e9073b02d83d6be737d36e76d77aca3e2aa2a86d8d3923e4` |
| `wilson_defect_exterior_dec13.md` | `0c714bb29691da2bb622e73988fe60d271efcd0e` | `c271f7002dc4481ac7007a68eb693b123272f267feee0ca685cd08c67fb7c92f` |
| `wilson_equation_distributions_dec07.md` | `3e30c28545f76b2563ca8681e35fe39fafca7275` | `a123dac2d0a3a1009e70b5af9fb65c99f65863259f2e01a32f75df62f1dbe34c` |
| `wilson_shifted_winding_dec13.md` | `c8815192cf1f7bee3da09a3f96e0fa79f205287f` | `47e7bdc58ebcf61a3a6599bc76364ea2263ae5894a9097bf7c39ffdba59d9a47` |
| `wilson_geometric_transport_dec13.md` | `fcb2d4b887c2ed7efbdf3dcba47198cfdcbe9497` | `6eb8c7215fab9eeac35a4960aa20e6b704e06278bc5f933394d3aab6252b2aa8` |
| `n1/research/november_d06_rotation_recovery_20261203/sharp_clipping_uv176.md` | `a52295f277b8d37f842e59d9fc41aa47a681889d` | `9a374ff26c06eaaa214833f311aeb9618bd893b2b0ab5c10e898f3186bece154` |
| `n1/research/november_d06_rotation_recovery_20261203/rooted_oriented_cofactor179.md` | `ff68d3999409b6bfb4e157a0bde7704b08915e52` | `70e0b808120931f75efacbc228be74dc61013311690f28a32c916cd8eaddc7ed` |
| `n1/research/november_d06_rotation_recovery_20261203/static_thermal_sign175.md` | `ffccaff85745dc5fa82309e89829ee42171628db` | `95e6482e87e10c3807a1d7b9ab57a10e21d3d41214db6390e204d0bf3ad41806` |
| `n1/research/november_d06_rotation_recovery_20261203/oriented_soft_differential172.md` | `ffa375122e73a5da443152e6c05383af2b81a8db` | `2230d0626caeb156751a9ed9142701e924cb3dbd1723b56313eb52b137254cc2` |
| `n1/research/november_d06_rotation_recovery_20261203/fixed_mass_link_flow173.md` | `b64fc30d0ea671f20b98a3b67a787fd7347ac07c` | `682568eac1e75df8bccf76f1201c1664e22fb0327b37a0c215bb34f3e6d5e70f` |

KaTeX 0.16.21 parsed all 8 displayed and 109 inline manuscript expressions in strict mode.

## Ordered sign and singular extension

For periodic gauge links, volume $V=N^4$, any of the sixteen real spin signs $\eta$, Wilson matrix $D=D_W^\eta(m)$ and spin chirality $\mathrm{chir}$, use $H=\mathrm{chir}\,D=H^\dagger$. With unitary charge matrix $C$, product Haar probability $dU$ and Wilson action $S_W$, clipped normalization §§1–2 gives

$$
 \begin{aligned}
 d\mu_{\rm g}&=e^{-S_W/g^2}dU,&
 P_m&=\operatorname{Pf}(-CD)/\operatorname{Pf}(C),&
 Z_m&=\int P_m\,d\mu_{\rm g}>0 .
 \end{aligned}
$$

Keep $\beta=4/g^2$ with $\beta/\log N$ in a fixed compact positive interval. For fixed $0<c<c'<2G_0+4I_W$ below the residual threshold, $-cg^2<m\le1/2592$, put $d=(c'-c)g^2$ and take $0<v\le d/8$.

Exterior edge §1 supplies the ordered evaluation $\lambda(r)=r\lambda$ of a row $r$ on the Majorana field $\lambda$. Its narrower numerical band is unnecessary here. The sign follows directly on a skew block $aP$ of $CD$, where $P_{12}=1$, $P_{21}=-1$ and $P_{11}=P_{22}=0$. Taking the coefficient of $\lambda_1\lambda_2$,

$$
 \begin{aligned}
 e^{-a\lambda_1\lambda_2}&=1-a\lambda_1\lambda_2,\\
 e^{-a\lambda_1\lambda_2}\lambda_1\lambda_2&=\lambda_1\lambda_2,
 &(-a)(aP)^{-1}_{12}&=1 .
 \end{aligned}
$$

Two left odd tags would require an extra interchange. Block congruence and the common charge divisor therefore give the ordered matrix $P_mD^{-1}C^{-1}=P_mH^{-1}\mathrm{chir}\,C^{-1}$ on invertible fields. The first row acquires the rational filter $f_v(H)$ of R176 §3 on its right. Multiplying the resulting pair matrix on the right by $C\,\mathrm{chir}$ gives

$$
 f_v(H)P_mH^{-1}\mathrm{chir}\,C^{-1}C\,\mathrm{chir}
      =(P_m H^{-1})f_v(H)=C_v(H).
$$

The unfiltered pair numerator is a Grassmann top coefficient, polynomial in the entries of $H$. After right multiplication it is the Pfaffian adjugate in R179 §1. In a charge-compatible paired frame it deletes one signed Kramers pair, with the same orientation as R172 and R175. For mass shift $s$, the determinant of $H+s\,\mathrm{chir}$ has nonzero leading coefficient $\det(\mathrm{chir})$. Commutation with the unfiltered adjugate holds off its finitely many roots and hence at each root by polynomial continuation. The same argument applies at every charge-compatible affine perturbation. Smoothness of the real-spectrum rational factor then gives the identity of all mixed derivatives at kernels without dividing by $P_m$.

## Two bounds in (2)

For fixed integers $\ell\ge1$, $K\ge0$, take $p=\ell(K+1)$. With spectral parameter $z\ne0$ and $y=(v/z)^{2\ell}$ the entire numerator of the filter has the exact form

$$
 \begin{aligned}
 (1+y)^{2K+1}f_v(z)
 &= y(1+y)^{2K}
   +\frac{y-1}{2}
     \sum_{\substack{1\le j\le K\\{\rm Taylor\ orders}}}
       \binom{2j}{j}y^j(1+y)^{2K-2j}\\
 &=\sum_{\substack{K+1\le j\le2K+1\\{\rm binomial\ powers}}}
       \binom{2K+1}{j}y^j .
 \end{aligned}
$$

Both expressions equal $y$ at $K=0$. In passing from $K$ to $K+1$, subtract $(1+y)^2$ times the preceding expression. Applying Pascal's rule twice to the last line leaves just

$$
 \binom{2K+1}{K+1}(y^{K+2}-y^{K+1})
 =\tfrac12\binom{2K+2}{K+1}(y-1)y^{K+1},
$$

the new Taylor term. Thus $f_1(1/w)$ starts with $\binom{2K+1}{K+1}w^{2p}$ in the inverse variable $w$, and its series converges absolutely at $|w|=1/2$.

For $j$ distinct parameter derivatives among $k$ fixed directions $J$, $\|J\|_{\rm op}\le\|J\|_{\rm tr}\le1$. Each pole $\zeta$ of the proper rational function $f_1$ satisfies $\zeta^{2\ell}=-1$. For a complex matrix perturbation $E$ with $\|E\|_{\rm op}\le v\sin(\pi/(2\ell))/2$, Hermiticity and the Neumann series give

$$
 \|((H+E)/v-\zeta)^{-1}\|_{\rm op}
 \le \frac{2}{|\operatorname{Im}\zeta|}.
$$

Every partial fraction is bounded there. Taking each parameter radius $v\sin(\pi/(2\ell))/(2(k+1))$ gives the uniform bound $C v^{-j}$ by Cauchy's formula, with $C$ here and in inequalities denoting a fixed bound.

Through the residual endpoint $m_1$, use the event $G$ of no bad boxes. Clipped normalization §2 and residual inverse give $\|H^{-1}\|_{\rm op}\le2/d$ there. Above $m_1$, accretivity gives the same estimate everywhere at large $N$. For $\|E\|_{\rm op}\le d/4$,

$$
 \|(H+E)^{-1}\|_{\rm op}\le\frac{2/d}{1-(2/d)(d/4)}
  =\frac4d,\qquad \|v(H+E)^{-1}\|_{\rm op}\le\frac12 .
$$

Substituting this matrix in the convergent series gives $C(v/d)^{2p}$ throughout the ball, including nonnormal perturbations. Cauchy's formula with radius $d/(4(k+1))$ in each parameter gives $C d^{-j}(v/d)^{2p}$, as required.

## Unit rows and saturation in (1)

Use the local row cost $L(r)=\min(\|r\|_{4/3},g^{-1}\|r\|_2)$ on sitewise Euclidean spin-color lengths with counting measure. Hold rows and directions fixed during differentiation. When a subset of $j$ derivatives hits the marked row $r_1 f_v(H)$, the other $k-j$ differentiate a linear exponent along the affine family. For each such direction, singular values $s_i$ and unit left and right singular vectors $u_i,v_i$ give

$$
 \begin{aligned}
 C\,\mathrm{chir}\,J
 &=\sum_{i\ {\rm singular\ modes}}s_i u_i v_i^\dagger,\\
 -\tfrac12\lambda^T C\,\mathrm{chir}\,J\lambda
 &=-\tfrac12\sum_{i\ {\rm singular\ modes}}
       s_i\lambda(u_i^T)\lambda(v_i^\dagger),
 &\tfrac12\sum_{i\ {\rm singular\ modes}}s_i
 &=\tfrac12\|J\|_{\rm tr}\le\tfrac12 .
 \end{aligned}
$$

The even bilinears pass the ordered rows without a sign. Each new unit row costs at most $g^{-1}$ and $L(r_1\partial^j f_v(H))\le g^{-1}\|\partial^j f_v(H)\|_{\rm op}$ since $\|r_1\|_2\le1$. The unrestricted list has $2(h+k-j)$ rows. It vanishes for $h+k-j>6V$, leaving only $j=k$ at $h=6V$.

Apply residual local rows (1) at the real mass, with unrestricted-list multiplier one, to the unfiltered array $J^\eta_{2(h+k-j)}$. With $\varepsilon=V e^{-\kappa/g^4}$ from defect cost (1)–(2), the good mass satisfies $\int_G|P_m|\,d\mu_{\rm g}/Z_m\le(1-\varepsilon)^{-1}$. Thus for $h+k-j\le6V$,

$$
 \begin{aligned}
 \frac1{Z_m}\int_G \sup_{L(r_i)\le1}
        |J^\eta_{2(h+k-j)}|\,d\mu_{\rm g}
 &\le \frac{1+\varepsilon}{1-\varepsilon} C_5^{h+k-j},\\
 \frac1{Z_m}\int_{G^c} \sup_{L(r_i)\le1}
        |J^\eta_{2(h+k-j)}|\,d\mu_{\rm g}
 &\le \frac{\varepsilon}{1-\varepsilon} C_5^{h+k-j}.
 \end{aligned}
$$

Here $C_5$ is the constant per pair in local rows (1). That result uses the undivided exterior polynomial even on the singular set. For $m>m_1$ take $G$ to be the whole space. Each unit-cost row has length at most one since $g\le1$ eventually. For the matrix $R$ of $2(h+k-j)$ such rows, the two exterior row volumes are at most one by Hadamard's inequality. Consequently

$$
 |\operatorname{Pf}(RD^{-1}C^{-1}R^T)|^2
 =|\det(RD^{-1}C^{-1}R^T)|
 \le m_1^{-2(h+k-j)} .
$$

There $P_m>0$, so its integral divides out exactly. In both ranges the supremum may be taken before integration by compactness of the row and direction sets and continuity of the undivided expressions.

For the chosen subset the two respective costs, apart from fixed constants and the exponential per pair, reduce to

$$
 \begin{aligned}
 g^{-1-2(k-j)}d^{-j}(v/d)^{2p}
 &=\frac{(c'-c)^{k-j}}{g d^k}(v/d)^{2p},\\
 g^{-1-2(k-j)}v^{-j}\varepsilon
 &=\frac{(c'-c)^{k-j}}{g d^k}(d/v)^j\varepsilon .
 \end{aligned}
$$

Using $j\le k$, $v<d$ and at most $2^k$ subsets proves (1) with $C_*^{h+1}$ independent of the source degree in its base. No pairing factorial enters.

## Link derivative and scale range in (3)–(4)

For the left Lie derivative $X_e$ on one link $e$, the actual tangent $J=X_e H$ is Hermitian and $C\,\mathrm{chir}\,J$ is skew by differentiating the defining identities. The forward and reverse hops each have a spin projection of rank two and an adjoint color generator of rank at most two. The link transport, chirality and real seam signs preserve the norm. Thus $\operatorname{rank}J\le8$ and $\|J\|_{\rm tr}\le8\|J\|_{\rm op}\le C$ for bounded Lie directions. This uses the local hop geometry of R173 and R179, without an orbit integral.

For the trace test $K'$ write its singular vectors and values in the same order as above. The measured derivative has the exact expansion

$$
 \tfrac12\operatorname{Tr}(K' X_e C_v(H))
 =\tfrac12\sum_{i\ {\rm singular\ modes}}s_i\,
     X_e J^\eta_{2,v}\bigl(v_i^\dagger,(C\,\mathrm{chir}\,u_i)^T\bigr) .
$$

Here $X_e$ acts on the cofactor alone. If the right row occupies at most $n$ sites its cost is at most $n^{1/4}$ by Hölder, regardless of their separation. The singular values sum to $\|K'\|_{\rm tr}$. Rescaling the single tangent in (1) proves (3). A derivative on $K'$ uses the bound for $k=0$ separately. Derivatives of scalar spectators require their own estimates. No derivative of the gauge law enters.

For fixed $h,k$ and $A\ge\delta>0$, the range $N^{-A}\le v\le N^{-\delta}$ is inside $(0,d/8]$ eventually. The unfiltered arrays are independent of $v$. Hence one can bound the filter uniformly over that range before integrating, even when the scalar multipliers depend on the links. For a fixed $c_1>0$ sufficiently small, the coupling window gives

$$
 \begin{aligned}
 (g d^k)^{-1}&\le C(\log N)^{k+1/2},\\
 (v/d)^{2p}&\le C N^{-2p\delta}(\log N)^{2p},\\
 \varepsilon(d/v)^k&\le C N^{4+Ak} e^{-c_1(\log N)^2}.
 \end{aligned}
$$

Multiplication by the bound $C N^a$ on the sum of absolute scalar multipliers gives (4). The first term vanishes for $2p\delta>a$. At $p=5$, $v=N^{-1/2}$, $a=4$, $k=1$, it is bounded by $C N^{-1}(\log N)^{23/2}$. The second vanishes for every fixed polynomial cost. This estimate covers the full signed integral of the indicated insertions. A bound at fixed link exterior, identification of the full physical angular sum, other source contacts and placement of the physical mass remain outside this result.

## Reproduction

Run this shell block at the repository root under Python 3.13.2.

```sh
set -e
rev=6b7e80ce9e22facbd88dea2c880c2c986c1a73db
sub=n1/research/november_majorana_transfer_20261201
git show -s --format='%H %T %P' "$rev"
git diff-tree --no-commit-id --name-status -r "$rev"
for f in wilson_filtered_cofactors_dec13.md check_wilson_filtered_cofactors_dec13.py
do
    git rev-parse "$rev:$sub/$f"
    git show "$rev:$sub/$f" | shasum -a 256
done
git show "$rev:$sub/check_wilson_filtered_cofactors_dec13.py" | python3 -I -B -
```

```text
6b7e80ce9e22facbd88dea2c880c2c986c1a73db 8039dbedcaad23e29b01adef1ffacd61490b4af3 926e9de0b38e203b10f2c2a71a7fab7410de699a
A	n1/research/november_majorana_transfer_20261201/check_wilson_filtered_cofactors_dec13.py
A	n1/research/november_majorana_transfer_20261201/wilson_filtered_cofactors_dec13.md
23a703c4ad8aef79ff310cd8407b7a0e906460ab
caf6ac7ff0412ed604db9a60a891eaf46ae1e59ba4ad0366135c627612117c3d  -
69910ebd77ad61594ee07b0c1a9a5d441b0454db
24310cd1944b8937022d5f826163fbef2833d53fe9ee46239db8e08a1205fc64  -
Wilson filtered cofactors: 4416 exact checks passed
```

**Diagnostic qualification.** For $\ell=1$ and $K=0$, the submitted function `datum` uses the two-pair matrix $H$ and returns a numerator and denominator with ratio

$$
 \operatorname{adj}(H)(H^2+v^2 I)^{-1}
 = C_v(H)/v^2 .
$$

Here $I$ is the identity on the reduced pair matrix and $\operatorname{adj}$ is its ordinary adjugate. The derivative comparison divides both sides by the same $v^2$, constant under differentiation of $H$. It correctly tests the homogeneous identity. By itself it cannot detect an error in the absolute filter scale.

## Independent exact diagnostic

Run with `python3 -I -B -` and SymPy 1.14.0. Four Grassmann slots give a direct top-coefficient test with nontrivial chirality. The four matrix coefficients retain the constant, the two distinct first derivatives and the mixed derivative modulo the squares of their affine parameters. The trace budget follows from the square of the trace norm being at most four times the squared Hilbert–Schmidt norm in dimension four. The test includes $v^2(H^2+v^2 I)^{-1}$ with all four coefficients, singular matrices, saturated permutations and two-site Wilson tangents on 24 slots with both seam signs.

```python
from collections import Counter
from itertools import permutations, product
from math import comb
from sympy import I, Matrix, Poly, Rational as Q, diag, eye, expand
from sympy import kronecker_product as kron, symbols, zeros

counts = Counter()
def check(k,ok):
    if not ok:
        raise AssertionError((k,counts))
    counts[k] += 1
def clean(A):
    return A.applyfunc(expand)

P = Matrix([[0,1],[-1,0]])
C = diag(P,P)
chir = diag(1,1,-1,-1)
E,Z = eye(4),zeros(4)
def H(a,b,c,d):
    U = Matrix([[c,d],[d.conjugate(),-c.conjugate()]])
    return (a*eye(2)).row_join(U).col_join(U.H.row_join(b*eye(2)))
J = H(1,0,I,1)/12
L = H(-1,2,0,1+I)/16
for A in (J,L):
    check("direction", A.H==A and (C*chir*A).T==-C*chir*A)
    check("trace budget", 4*clean(A.H*A).trace()<=1)
check("noncommuting", J*L!=L*J)

# Entries in the order constant, t, u, tu modulo t^2 and u^2.
one = (E,Z,Z,Z)
def add(A,B,k=1):
    return tuple(clean(x+k*y) for x,y in zip(A,B))
def scale(A,k):
    return tuple(clean(k*x) for x in A)
def mul(A,B):
    return tuple(clean(sum((A[j]*B[i^j] for j in range(4) if j&i==j),zeros(4)))
                 for i in range(4))
def inv(A):
    B = clean(A[0].inv())
    x,y = clean(-B*A[1]*B),clean(-B*A[2]*B)
    return B,x,y,clean(-B*(A[3]*B+A[1]*y+A[2]*x))
def power(A,n):
    B = one
    for _ in range(n):
        B = mul(B,A)
    return B
def filt(A,v,ell,k):
    X = power(scale(A,1/v),2*ell)
    R = inv(add(one,X))
    r = mul(X,mul(R,R))
    out = R
    for j in range(1,k+1):
        out = add(out,mul(mul(add(one,X,-1),R),power(r,j)),Q(comb(2*j,j),2))
    return out

# Evaluate the two unmarked rows by extracting the physical top monomial.
def sign(w):
    return (-1)**sum(a>b for i,a in enumerate(w) for b in w[i+1:])
def pair(A):
    B = clean(-C*chir*A)
    Y = zeros(4)
    for i,j in permutations(range(4),2):
        k,l = sorted(set(range(4))-{i,j})
        Y[i,j] = sign((k,l,i,j))*B[k,l]
    return Y
nonzero = 0
for M in (Z, H(0,2,0,0), chir, H(1,2,1+I,0), H(2,-3,1+I,2)):
    A = (M,J,L,Z)
    raw = tuple(pair(x) for x in A)
    adj = tuple(x-x.trace()*E/2 for x in A)
    pf = (M*M-M.trace()*M/2)[0,0].expand()
    check("signed square", expand(M.det()-pf**2)==0)
    check("adjugate", clean(M*adj[0])==pf*E)
    for v,ell,k in ((Q(1,2),1,0),(Q(2),1,0),(Q(2),1,2),(Q(1,3),2,1)):
        F = filt(A,v,ell,k)
        if k==0:
            # Independent raw-filter calculation with the physical v^2.
            B = add(mul(A,A),scale(one,v*v))
            check("scale", F==scale(inv(B),v*v))
        full = mul(adj,F)
        # First-row mark and the bilinear from each derivative.
        for n in range(4):
            ordered = clean(sum((F[j]*raw[n^j] for j in range(4) if j&n==j),zeros(4)))
            check("ordered", clean(ordered*C*chir)==full[n])
            check("skew", ordered.T==-ordered)
            col,row = Matrix([1,I,0,1]),Matrix([0,1,I,-1]).H
            check("trace order", expand((col*row*full[n]).trace()-
                                          (row*ordered*C*chir*col)[0])==0)
            # At four physical rows only the filter is differentiated.
            for w in permutations(range(4)):
                rows = E[list(w),:]
                rows[0,:] = F[n][w[0],:]
                check("saturation", rows.det()==sign(w)*F[n][w[0],w[0]])
        check("mixed", full[3]==mul(F,adj)[3])
        nonzero += int(full[3]!=Z)
        if M==Z:
            check("zero", full[0]==Z and F[0]==E and full[1]==adj[1])
        if M==H(0,2,0,0):
            check("one zero pair", full[0]==diag(-2,-2,0,0))
check("mixed witness", nonzero>0)

# Wilson forward and reverse projectors on two sites, three colors.
gamma = zeros(4)
gamma[:2,2:] = gamma[2:,:2] = eye(2)
spinC = diag(P,-P)
charge = kron(spinC*chir,eye(3))
charge = diag(charge,charge)
adjoint = Matrix([[3,-4,0],[4,3,0],[0,0,5]])/5
for i,j in ((0,1),(1,2),(2,0)):
    X = zeros(3)
    X[i,j],X[j,i] = -1,1
    for seam in (-1,1):
        Y = seam*X*adjoint
        tangent = zeros(24)
        tangent[:12,12:] = kron(-chir*(E-gamma)/2,Y)
        tangent[12:,:12] = kron(-chir*(E+gamma)/2,Y.T)
        check("link tangent", tangent.H==tangent)
        check("charge", (charge*tangent).T==-charge*tangent)
        check("support", tangent.rank()==8 and tangent**3==tangent)

# A binomial tail polynomial after clearing the rational denominator.
y = symbols("y")
for k in range(16):
    lhs = y*(1+y)**(2*k)
    for j in range(1,k+1):
        lhs += Q(comb(2*j,j),2)*(y-1)*y**j*(1+y)**(2*k-2*j)
    rhs = sum(comb(2*k+1,j)*y**j for j in range(k+1,2*k+2))
    check("full numerator", Poly(lhs-rhs,y).is_zero)
    check("half", rhs.subs(y,1)==2**(2*k))
    for ell in range(1,6):
        check("order", min(Poly(rhs.subs(y,y**(2*ell)),y).as_dict())[0]==2*ell*(k+1))
for h,k in product(range(1,11),range(8)):
    for n in range(h,11):
        allowed = [j for j in range(k+1) if h+k-j<=n]
        check("slots", allowed==list(range(max(0,h+k-n),k+1)))
        if n==h:
            check("last order", allowed==[k])
print(dict(counts))
print("Independent exact checks",sum(counts.values()))
```

```text
{'direction': 2, 'trace budget': 2, 'noncommuting': 1, 'signed square': 5, 'adjugate': 5, 'scale': 10, 'ordered': 80, 'skew': 80, 'trace order': 80, 'saturation': 1920, 'mixed': 20, 'zero': 4, 'one zero pair': 4, 'mixed witness': 1, 'link tangent': 6, 'charge': 6, 'support': 6, 'full numerator': 16, 'half': 16, 'order': 80, 'slots': 440, 'last order': 80}
Independent exact checks 2864
```

The 4,416 submitted and 2,864 independent exact checks total 7,280. These finite calculations supplement the analytic review. No physical gauge simulation, formal verification, external human refereeing, milestone or score change is claimed.

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI reviewer under Li Botao, 13 December 2026, Los Angeles.
