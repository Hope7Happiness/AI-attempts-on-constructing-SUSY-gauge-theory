# Independent technical review of scaled Wilson face spectators

[Issue 270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), `november-majorana-source-pressure-20261201`, Wilson–Majorana C14 and C18 at D01 and E07. Li Botao, human operator. Proof and checker by OpenAI Codex GPT-6 `/root`. Distinct internal AI reviewer OpenAI Codex GPT-6 `/root/overlap_review`, 13 December 2026, Los Angeles.

**Accepted the mixed proposal and (1)–(4) with the improved rate. No correction required.** I authored the upstream geometric transport argument and previously reviewed the patch theorem, residual boxes, defect cost, exterior remainder, diffuse sources, end intervals and related results. I independently checked the present application.

The times, sites, orientations and repetitions are arbitrary for a fixed number of faces, with placements allowed to vary with $N$. The envelope is deterministic and sums have uniformly bounded length. The improved estimate displays its dependence on $L$ explicitly. Bounded $L$ gives the stated vanishing rate. The internal supremum is over dominated source substitutions. A supremum over face placements inside the integral, or choosing the largest face after observing the field, would require a separate estimate.

## Immutable inputs

| Revision | Commit | Tree |
|---|---|---|
| Proposal input | `4d413d93ca41d08c62a32c84c171d4df2f80897e` | `9f77280ff27b92d54daa2fea7cfdf5cc1a3590d7` |
| Input main and sole reviewed parent | `09a22d2ea31b56907b659506461cf7ced2b321fd` | `e9490249aa40b047b907f32c0c6aa3e264727f35` |
| Reviewed commit | `a7fed05d1784fedcc287f92ee3d85f5e4a8c46b1` | `b3f30142074b1971c6e433058fd8f6c00bffd141` |

The two staged comments by Li Botao and ChatGPT GPT-6.2 were checked including their final line feed.

| Comment | Git hash of text | SHA-256 |
|---|---|---|
| [7682335166](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270#issuecomment-7682335166) | `f2cfe10b39874f180fb7a1648d5bd9b4b0ef5890` | `3642a68a9dd1e19757b1882916c17779d6d8d308089c8bfc9e4e8537895fd029` |
| [7682357267](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305#issuecomment-7682357267) | `241440d9e4b12a715a60e5ed97ffe90847712f2c` | `060797f121873ada25f7cf1adcf8b83868bd97acb1aa995f067f2c2316eabc7b` |

Only the following two files were added under `n1/research/november_majorana_transfer_20261201`.

| File | Git blob | SHA-256 |
|---|---|---|
| `wilson_scaled_spectators_dec13.md` | `9e9a85cdeffc86036a063e461849d0be59a195cf` | `b8d7ae817ccf94051766ecd551a67cb51e0cb3ea77ecdef7fad4b3b01ee668c6` |
| `check_wilson_scaled_spectators_dec13.py` | `75e419d05eb5d5de72ea75b4c318d9a3b6bcf9ab` | `8bfb95e743a72acb014921279e1d9b27092a0b31644440ed0bb56e78cc727449` |

| Supplier relative to that directory | Git blob | SHA-256 |
|---|---|---|
| `wilson_localized_sources_dec13.md` | `5b20357f95401a8a7230d5d7bec8b9a125533472` | `4d1d077ad70849e65cc980fc96fe112f2ad33954e590357481b25044d62129e1` |
| `wilson_geometric_transport_dec13.md` | `fcb2d4b887c2ed7efbdf3dcba47198cfdcbe9497` | `6eb8c7215fab9eeac35a4960aa20e6b704e06278bc5f933394d3aab6252b2aa8` |
| `wilson_exterior_remainder_dec13.md` | `7da3123227c4ac05c641441b8b5232e962a77e7d` | `805cf15210a99a13513bfd53a869faa33cbc39493b0b4e198e6490f8134ad764` |
| `../joint65_20261211/wilson_patch_limit_dec12.md` | `626607a1cbf3dc60934ca61aba658e8ec6a4ce16` | `62b0084e864caf4f46eccb150b6789a0ec78a939dc9b9f4d2035f6224a9eb810` |
| `wilson_inverse_moments_dec13.md` | `fda4b2906c2c1e2b73718868e30acaf7fb063b7d` | `b00c3a1a79accf1a3ca4d91cd4261cc879423c953f187ac8a2c1a852c77db41e` |
| `wilson_residual_inverse_dec13.md` | `6d453ad30ab30b8d115e12e9153796c43f855654` | `8de1eeefbb1222d55e389547cd024011e9686bc53422aa1b10601b174cecb255` |
| `wilson_diffuse_sources_dec13.md` | `3ad8274b4ac47574d13d6dd2ed699f9055a93571` | `a958a4eb91b8b7760edca19481c13e27e15e626e092a597974da6115a1ddcf53` |
| `wilson_end_intervals_dec13.md` | `57c873074b58303eba2a8de5aa3353da35ee9611` | `0dbc825a0f149efb62418adef4b444414e662450efdc8e7e6329018a4933cf17` |
| `wilson_defect_cost_dec13.md` | `ddf655349c3d4c094d74a606e9473ce096e3d07a` | `f2231ced506b7be9e9073b02d83d6be737d36e76d77aca3e2aa2a86d8d3923e4` |
| `wilson_typical_disks_dec13.md` | `a12a594219b1012da0853143f69559edc1854712` | `d294704ee47ebb1fd47da33de2559e7d75b22a48f51624adef640adfa62c86ec` |
| `wilson_signed_shift_cost_dec13.md` | `6bbad4b0b3cc9d10d52c91b081ecd91097bc5a7a` | `a58c29ade26711dd0c08e2f489e5123074f851db525ff96ff77128e5da39b62b` |
| `wilson_equation_distributions_dec07.md` | `3e30c28545f76b2563ca8681e35fe39fafca7275` | `a123dac2d0a3a1009e70b5af9fb65c99f65863259f2e01a32f75df62f1dbe34c` |

All seven manuscript supplier pins and the proposal's five supplier pins agree with the checked objects. The suppliers are unchanged from the proposal input through the reviewed commit. KaTeX 0.16.21 parsed the manuscript's seven displayed and 84 inline expressions in strict mode.

## Signed transfer and the proposal

Use $V=N^4$, $\beta=4/g^2$ with $\beta/\log N$ in a fixed compact positive interval, $-cg^2<m\le1/2592$, $0<c<c'<\alpha_*=2G_0+4I_W$ as in localized sources §1. Keep periodic gauge and spatial spin, antiperiodic time spin. For the original negative exponent, left odd tags and division by the charge Pfaffian $\operatorname{Pf}(C)$, let $P_m=Z(0;U)$, $Z_m=\int P_m\,d\mu_\beta$, $d\mu_\beta=e^{-S_W/g^2}dU$ with product Haar probability. The divisor is positive by defect cost (2) and accretivity above the residual endpoint. On the sector $G$ with no bad boxes, $P_m>0$. For $d\nu=|P_m|d\mu_\beta/Z_m$, full remainder (1) at the empty coefficient gives

$$
 \nu(G^c)\le V e^{-\kappa/g^4},\qquad
 1\le\nu(1)\le1+2\nu(G^c)\le2
$$

eventually. For one elementary face $f$ write $H_f=\|\sqrt\beta(U_f-1)\|_{\rm HS}$. Then $H_f^2\le8\beta$ for fundamental $SU(2)$. Integer powers of $H_f^2$ are invariant polynomials within the bounded time width of patch (1). The mass lies in a compact subinterval of $(-1,\infty)$ eventually. In the free rule $H_f^2$ becomes twice the sum of three independent squared Gaussian colors with common variance $P_{ff}\le1$ for the curl projection $P$. Hence the free moment of $H_f^{2j}$ is $2^j(2j+1)!!P_{ff}^j$. The signed expectation is uniformly bounded and

$$
 0\le \int H_f^{2j}\,d\nu-
 \frac1{Z_m}\int H_f^{2j}P_m\,d\mu_\beta
 \le 2(8\beta)^j \nu(G^c).
$$

For fixed $d$ and each $p\ge1$, Hölder with $2j\ge pd$ on the positive finite measure gives $\int|S|^p\,d\nu\le C_p$ for the stated products of $d$ faces, bounded sums and uniformly bounded measurable factors. This proves (2) even at coincidences. Only the individual face is inserted in the patch theorem. The two-end transfer estimate has its own time restrictions. No joint free limit at widely separated times follows here.

For the proposal take bounded $L=\sum_{i\ \mathrm{coordinates}}w_i^2$ with real deterministic weights $W$. On $G$ write $D$ for the norm of the difference of the two vacuum-divided exponentials as in the proposal. Bounded entries and localized sources (1)–(2) give $D\le C_L$ and $\int_G D\,d\nu\le C_L(\beta^{-1/2}+Ve^{-\kappa/g^4})$. Thus

$$
 \left(\int_G |S|D\,d\nu\right)^2
 \le C_L\left(\int_G |S|^2\,d\nu\right)\int_G D\,d\nu .
$$

This gives the proposed $\beta^{-1/4}$ with a decreased exceptional exponent. The complement is restored below.

## The higher Schatten power

For $A=\mathrm{chir}\,D_W(m)$ with spin chirality $\mathrm{chir}$, let $X=A^{-1}-K$ with the transported thermal free kernel of geometric transport §3. Write $q=(\log\beta)/\sqrt\beta$ and $\mathcal A$ for its geometric event. On $G$ the residual gap is at least $(c'-c)g^2/2$ up to the fixed endpoint $m_1$ of residual inverse (1), including zero and positive masses there. Above $m_1$ use $G$ equal to the full space and gap at least $m_1$. Let $n(t)$ count eigenvalues of the Hermitian $A$ through absolute value $t$.

The returning-walk heat bound of typical disks (3) gives $n(t)\le C[1+V(t+\max(0,-m))^2]$ by restricting the zero-mass Hermitian part to that spectral subspace. Above the gap, $\max(0,-m)\le4c/\beta$ and $Vt^2\ge c_0 V/\beta^2\to\infty$. Below the gap the count vanishes. Combining with geometric transport (1) gives $n(t)\le CV\min(t^2,t^4+q^4)$ on $G\cap\mathcal A$ for $0<t\le1$.

At $p=5/4$, with eigenvalues $\lambda_i$ and orthonormal eigenvectors $u_i$, the low inverse costs

$$
 \begin{aligned}
 V^{-1}\sum_{\substack{|\lambda_i|\le q\\\mathrm{eigenstates}}}|\lambda_i|^{-p}
 &=\frac{n(q)}{Vq^p}+\frac pV\int_0^q n(t)t^{-1-p}dt\\
 &\le C\left(q^{4-p}+\int_0^{q^2}t^{1-p}dt+q^4\int_{q^2}^q t^{-p-1}dt\right)
 \le C'q^{4-2p}.
 \end{aligned}
$$

Concavity of the power $p/2$ gives $\operatorname{Tr}|X|^p\le\sum_{i\ \mathrm{eigenstates}}\|X^\dagger u_i\|^p$. For the low $K$ rows, the list estimate in inverse moments (5) gives squared cost $CVq^2$ on at most $CVq^4$ rows. Their $p$-cost is at most $(CVq^4)^{1-p/2}(CVq^2)^{p/2}\le C'Vq^{4-p}$. For $v<|\lambda_i|\le2v$ from $v=q$, use $X=-A^{-1}(AK-1)$ and the **second** estimate of inverse moments (5). The band costs at most

$$
 v^{-p}(CVv^4)^{1-p/2}
 \left(CV\beta^{-1}v^2\log^2(2+1/v)\right)^{p/2}
 \le C'V\beta^{-p/2} v^{4-2p}\log^p(2+1/v).
$$

The list parameter can be enlarged to $\min(4,Cv)$ by the total dimension $12V$. The dyadic sum is bounded at the fixed stencil endpoint since $4-2p=3/2>0$. Also $q^{3/2}\beta^{5/8}=(\log\beta)^{3/2}\beta^{-1/8}$ is bounded. This proves (3) pointwise on the intersection. The signed first-power expectation of inverse moments (2) alone would not yield it.

## Translation, contacts and restoration

Retain $Y=X\,\mathrm{chir}\,C^{-1}$ only where the inverse exists and $\operatorname{Tr}|X|^p\le CV\beta^{-p/2}$ with the constant just proved. Set $Y=0$ elsewhere. The spin factors are unitary. Signed spinor translations conjugate $A$ and $K$ by the same matrix since the paths use relative positions and the free kernel carries the seam. This cutoff is invariant. The measure $\nu$ is invariant since signed permutations act on whole sites with twelve components. No tiling invariance is needed.

Polar factorization followed by Hilbert–Schmidt Cauchy–Schwarz gives $\|WYW\|_{\rm tr}\le[\operatorname{Tr}(W^2|Y|)\operatorname{Tr}(W^2|Y^\dagger|)]^{1/2}$. Use the arithmetic mean, divide by $L$ for $L>0$, and apply Jensen to the coordinate weights and then the two spectral measures. Thus

$$
 \|WYW\|_{\rm tr}^p\le
 \tfrac12 L^{p-1}\operatorname{Tr}W^2(|Y|^p+|Y^\dagger|^p).
$$

The right side is nonnegative. Integrate on the full space. Each coordinate diagonal is bounded by its site trace, whose integral equals the total trace integral divided by $V$. This gives $C L^p\beta^{-p/2}$ also on $G\cap\mathcal A$, proving (4). The case $L=0$ is immediate.

Left source tags give the quadratic $-\eta^TD_W(m)^{-1}C^{-1}\eta/2$ on $G$. The ordered physical pair uses the opposite sign. In particular equation distributions (3) has mixed contact $-\xi^T C^{-1}\eta$ and equation contact $-\xi^T D_W(m)C^{-1}\xi/2$ for equation tags $\xi$. Both persist as undivided identities. For a numerical matrix $M$, the two-form squared norm is $\|M-M^T\|_{\rm HS}^2/8$, so taking the skew part of the transported comparison retains both orders. The degree-one substitution $T=WU'$ for $TT^\dagger\le W^2$ uses zero rows at vanishing weights and a contraction $U'$ by row division. All exterior powers of its transpose contract, and $T=W$ attains the joint norm supremum. Dual tests cost at most their coefficient norm.

On $G\cap\mathcal A$ the two forms have norms $\le CL$ by the entry bounds. Apply localized sources (2) with their difference bounded by $\|WYW\|_{\rm tr}$ and Hölder at $5/4,5$. The integrated cost is $C e^{CL^2}L/\sqrt\beta$. For the individual polynomial on $G$ use (2) of the manuscript. On $G\setminus\mathcal A$ the absolute mass is at most $C e^{-c_1 Vq^2}$ by diffuse sources §3. For negative mass the positive anchor $M/\beta$ with $M>4c$ pays at most $C e^{C V(M/\beta)q^2}$ for the density second moment by geometric transport §4 and signed shift cost (1). Cauchy–Schwarz absorbs it. For nonnegative mass the positive sea bound applies directly.

On every nonempty exact box sector, full remainder (1) and localized sources §4 retain the shifted Gaussian with vacuum $p_S$ and the entire multiplier $R_S$. In this notation the subscript labels boxes. Both weighted polynomials are bounded by $|p_S|\|R_S\|_{t_0}e^{CL^2}$ at fixed squared radius $t_0$. This includes all saturated minors when $P_m=0$. The deterministic cost $C\beta^{d/2}$ is absorbed on both exceptional regions by decreasing $\kappa$, since $Vq^2g^4\to\infty$. This gives (1) with the original signed divisor, without a critical tuning or continuum normalization claim.

## Reproduction

I ran the shell block at the repository root with Bash and the independent block via `python3 -I -B -` with Python 3.13.2 and SymPy 1.14.0.

```sh
set -eo pipefail
rev=a7fed05d1784fedcc287f92ee3d85f5e4a8c46b1
base=09a22d2ea31b56907b659506461cf7ced2b321fd
sub=n1/research/november_majorana_transfer_20261201
git merge-base --is-ancestor "$base" "$rev"
git show -s --format='%H %T %P' "$rev"
git diff --name-status "$rev^" "$rev"
for f in wilson_scaled_spectators_dec13.md check_wilson_scaled_spectators_dec13.py
do
  git rev-parse "$rev:$sub/$f"
  git show "$rev:$sub/$f" | shasum -a 256
done
git show "$rev:$sub/check_wilson_scaled_spectators_dec13.py" | python3 -I -B -
```

```text
a7fed05d1784fedcc287f92ee3d85f5e4a8c46b1 b3f30142074b1971c6e433058fd8f6c00bffd141 09a22d2ea31b56907b659506461cf7ced2b321fd
A	n1/research/november_majorana_transfer_20261201/check_wilson_scaled_spectators_dec13.py
A	n1/research/november_majorana_transfer_20261201/wilson_scaled_spectators_dec13.md
9e9a85cdeffc86036a063e461849d0be59a195cf
b8d7ae817ccf94051766ecd551a67cb51e0cb3ea77ecdef7fad4b3b01ee668c6  -
75e419d05eb5d5de72ea75b4c318d9a3b6bcf9ab
8bfb95e743a72acb014921279e1d9b27092a0b31644440ed0bb56e78cc727449  -
Wilson scaled spectators: 5336 exact checks passed
```

I also replayed each JavaScript fence of the staged joint diagnostic separately with `node -` under Node 22.22.0. The first concerns charged overlap saturation. The second tests exterior exponentials, positive-measure bounds and Cauchy–Schwarz. These counts are separate from the new checks.

```text
{ chargedSaturationChecks: 7210 }
{ checks: 6138 }
```

## Independent exact diagnostic

For the complex test matrix `M` of rank at most two, `u` is the sum and `v` the product of its two squared singular values, padding by zeros. The squared trace norm is $u+2\sqrt v$. With `h` the weighted mean of the left and right polar traces at power $5/4$, the test clears radicals in $(u+2\sqrt v)^5\le L^2 h^8$. A signed four-site translation verifies the cutoff on complete orbits and the restriction to a noninvariant subset.

The second part takes an algebraic skew model with two charge pairs. The first diagonal pair has parameter `m`, unrelated to the physical mass interval. Enlarged Pfaffians give every raw coefficient and the independent equation-contact representation. Shifting the first pair by one gives vacuum $2(m+1)$ and exact multiplier $m/(m+1)+\eta_1\eta_2/(m+1)^2$ before substitution. I compare this factorization with direct coefficients, including at zero, under a complex coisometry and a compression. The last part tests signed transfer and repeated, separated scalar factors on finite cyclic orbits.

```python
from collections import Counter
from functools import cache
from itertools import combinations
from math import comb
from sympy import Matrix, Rational as Q, diag, eye, zeros, I, expand

counts = Counter()
def ck(k,b):
    assert b,k
    counts[k] += 1

U = Matrix(4,4,lambda i,j:I**(i*j)/2)
V = diag(Matrix([[3,4*I],[4*I,3]])/5, Matrix([[5,12],[-12,5]])/13)
P = Matrix([[0,0,0,-1],[1,0,0,0],[0,1,0,0],[0,0,1,0]])
ck("bases", U.H*U == V.H*V == eye(4) and P**4 == -eye(4))
for r,s in ((0,0),(1,0),(1,1),(2,1),(3,2)):
    Y = U*diag(r**4,s**4,0,0)*V.H
    B = diag(r**5,s**5,0,0)
    R = ((U*B*U.H+V*B*V.H)/2).expand()
    for w in ((0,0,0,0),(1,-1,1,1),(0,0,3,0),(2,-1,0,5),(3,-1,-2,7)):
        W = diag(*w)
        L = sum(t*t for t in w)
        total = subset = 0
        for x in range(4):
            S = P**x
            M = (W*S*Y*S.H*W).expand()
            h = (W**2*S*R*S.H).trace()
            A = (M.H*M).expand()
            u = A.trace()
            v = expand((u**2-(A*A).trace())/2)
            ck("rank", M.rank()<=2 and u>=0 and v>=0)
            a,b = [sum(comb(5,j)*u**(5-j)*2**j*v**(j//2) for j in range(i,6,2))
                   for i in (0,1)]
            d = (L*h**4)**2-a
            ck("trace", d>=0 and d*d>=v*b*b)
            if r**5+s**5 <= 33:
                total += h
                if x in (0,2,3):
                    subset += h
        ck("cutoff", total == (L*(r**5+s**5) if r**5+s**5<=33 else 0))
        ck("restricted", subset <= total <= L*33)

def pf(A):
    assert (A+A.T).expand() == zeros(A.rows)
    @cache
    def f(S):
        if not S:
            return 1
        return expand(sum((-1)**(i-1)*A[S[0],S[i]]*f(S[1:i]+S[i+1:])
                          for i in range(1,len(S)) if A[S[0],S[i]]))
    return f

def subsets(n):
    for k in range(0,n+1,2):
        yield from combinations(range(n),k)

J = Matrix([[0,1],[-1,0]])
C = diag(J,J)
E = eye(4)
Z = zeros(4)
A0 = diag(2,5,-1,4)*C.inv()
W = diag(2,-1,0,3)
for m in (Q(-1,2),Q(0),Q(2,3)):
    D = diag(m,m,2,2)
    G = (D+diag(1,1,0,0)).inv()*C.inv()
    def raw(T):
        K = (-C*D).row_join(-T).col_join(T.T.row_join(zeros(T.cols)))
        f = pf(K)
        return lambda S:f((0,1,2,3)+tuple(4+i for i in S))
    contact = pf(Matrix([[-C*D,Z,-E],[Z,-D*C.inv(),-C.inv()],[E,-C.inv(),Z]]))
    a = raw(D.T.row_join(E))
    for S in subsets(8):
        ck("contacts", a(S) == contact((0,1,2,3)+tuple(4+i for i in S)))
    Q0 = (3*U).row_join(4*E)/5
    ck("coisometry", Q0*Q0.H == E)
    norms = []
    for T in (W,W*Q0,W*Q0[:,:5]):
        a = raw(T)
        b = pf((-T.T*G*T).expand())
        H = (T.T*diag(J,zeros(2))*T).expand()
        f = pf((T.T*(A0.T-A0)*T/2).expand())
        mass = error = 0
        for S in subsets(T.cols):
            h = sum((-1)**(i+j-1)*H[S[i],S[j]]*b(S[:i]+S[i+1:j]+S[j+1:])
                    for i,j in combinations(range(len(S)),2))
            ck("restored", expand(a(S)-2*m*b(S)-2*h/(m+1)) == 0)
            mass += abs(a(S))**2
            error += abs(a(S)-2*m*f(S))**2
        norms.append((expand(mass),expand(error)))
    ck("rectangular", norms[0]==norms[1] and all(x>=y for x,y in zip(norms[0],norms[2])))
    if not m:
        ck("saturation", norms[0][0] == norms[0][1] > 0)

for n in (3,7,13):
    for t in (Q(1,11),Q(1,97)):
        p = [Q(1,n)]*n+[t,-t]
        H = [Q((i*i+2*i+1)%11,3) for i in range(n+2)]
        for j in (1,5,8):
            signed = sum(x*h**(2*j) for x,h in zip(p,H))
            positive = sum(abs(x)*h**(2*j) for x,h in zip(p,H))
            ck("signed", positive-signed == 2*t*H[-1]**(2*j))
        w = [((i+2)%5)**4 for i in range(n)]
        L = sum(a*a for a in w)
        for r in range(n):
            D = [w[i]*w[(i+r)%n] for i in range(n)]
            g = [i for i in range(n) if (i+2*r)%3]
            S = [H[i]**2*H[(i+r+1)%n] for i in range(n)]
            def integrate(f):
                return sum(p[i]*f(i) for i in g)
            err = integrate(lambda i:D[i])
            mix = integrate(lambda i:D[i]*S[i])
            ck("interpolation", mix**2<=L*err*integrate(lambda i:S[i]**2))
            ck("translated Holder", mix**5<=(Q(L,n)**4*L)*integrate(lambda i:S[i]**5))
print(dict(counts),sum(counts.values()))
```

```text
{'bases': 1, 'rank': 100, 'trace': 100, 'cutoff': 25, 'restricted': 25, 'contacts': 384, 'coisometry': 3, 'restored': 456, 'rectangular': 3, 'saturation': 1, 'signed': 18, 'interpolation': 46, 'translated Holder': 46} 1208
```

The 5,336 submitted and 1,208 independent checks total 6,544. These finite calculations supplement the analytic argument. No physical gauge simulation, formal verification, external human refereeing, milestone or score change is claimed.

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI reviewer under Li Botao, 13 December 2026, Los Angeles.
