# Independent technical review of the weighted overlap phase and absolute comparison

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), `overlap-adjoint-20261205`, adjoint overlap C14 and C18 at D01. Human operator Li Botao. Common-weight phase and absolute comparison and joint diagnostic by Li Botao and ChatGPT GPT-6.2. Unequal-weight extension, proof and submitted checker by OpenAI Codex GPT-6 `/root`. Distinct internal AI reviewer OpenAI Codex GPT-6 `/root/overlap_review`, 13 December 2026, Los Angeles.

**Accepted (1)–(5), including the common-weight proposal and the extension of the actual phase bound to unequal nonnegative site weights. No correction required.** The absolute bound (5) is for common weights. Its convergence requires control of the low mass integral and its dilation.

I previously authored the geometric transport estimate for the Wilson and overlap count and reviewed the saturated rows and complex high-mode estimates. I checked the weighted kernel image, real parallel derivative, two unequal-weight contractions and absolute common-weight error independently. The compressed proof follows the physical polynomial through singular fields directly. It does not require dividing by a vanishing massless vacuum.

## Immutable inputs

| Revision | Commit | Tree |
|---|---|---|
| Proposal input and first parent of input main | `468ccf41cf0011d40676fa10e60f9961fd9c7ca2` | `998f7fea85b571074288244cd20fdd0b819875b9` |
| Input main | `96d601d6f07390f0d1c848af32c4023ecf9e216e` | `ee2e83ccb2cb7daef58253aab5e55b4b92505dce` |
| Saturated rows | `4184fc8d8dab3e51dde1201efa76e87450bbc7fc` | `9299ba914d3fb237608a70804f1255421af9009f` |
| Quadratic scalar restoration | `3d0c9a7fc37cb5ae55e8211f659baa0de040c0f4` | `f96fe740195c08132628ba031840a94502fb7e6e` |
| Complex high modes | `4ddf360bb9818ac302ef5bd71086872edf52b286` | `8e07f8430a651983ac835b2c0add5837bffbf81e` |
| Degree comparison and sole parent | `64f4ce9767286042e7615fd73658cb36eda2b22c` | `80958af18e0c0c6d07e7123339a139166bcd22eb` |
| Reviewed commit | `2ff6288984423f8d84a760f33e7499acd6667c48` | `0a58a9df5fba4c49acc62a9eae8def58b2109c6b` |

The staged issue texts include their final line feeds. The proposal's four supplier blobs agree at proposal input and input main.

| Comment | Git hash of text | SHA-256 |
|---|---|---|
| [7686224884](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305#issuecomment-7686224884) | `409e05421b4c7447e745e296a878609711a6752e` | `109d6392ad048947b8d5f86b7b4c2bf4ab4d75c592092810ad3ce4a4f181b41a` |
| [7686233613](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305#issuecomment-7686233613) | `efbfe9544b45219dc16965243f8f0df359d28be2` | `43932d9f094dc7288b6c2e30688fb4f7c33e9ce8a45efd3fd5c6db947ee2a45d` |

The final six revisions form the consecutive chain from input main. Only the first two files below were added at the reviewed commit. Paths are relative to `n1/research/overlap_adjoint_20261205`. All prior files agree with the parent. From ordinary degrees onward they also agree with input main.

| File | Git blob | SHA-256 |
|---|---|---|
| `overlap_weighted_phase_dec13.md` | `ffd95467b92ed25d5cc8d2b91951e63679ef0f14` | `23bc576fa68d26fda611a4cf3daeab89c1b61306dab2ca52423d89fdd3494879` |
| `check_overlap_weighted_phase_dec13.py` | `061c69aae08208110e880f097539caa0904421d1` | `4013c625d4004821500af405de435ec3fc0079774bb03e5f94006777c2d9582b` |
| `overlap_quadratic_restoration_dec13.md` | `3884d7539f9c773d7aea2d245f5d59cf9ec483e9` | `db842f617acf45ebdd14caae1dae06a16936fc2df565aa040c54e5b68f69a5e7` |
| `overlap_saturated_rows_dec13.md` | `f3908e5c8912b28f3e2cba70c52d6b438a9e5ba1` | `47ab87e25fd7575d4f94d284ae2b358f1684fe6999b81c78bd138d8152d4dc77` |
| `overlap_ordinary_degrees_dec13.md` | `267cf8fcbc8ae51faf3076381eb5244caede2cf7` | `ebf2abec58f9151efb7584d449a74868c64a95126dccdd3ee06908295ec7a80a` |
| `overlap_massless_visibility_dec13.md` | `ca086e01f04d37a84e73e96fae2f9d41ccf9fd98` | `cbb5fd532ff90b5ec58765401ef7ebce30ce7ae93243aa2a1dac6b3bcf47f3c1` |
| `measure_and_chiral.md` | `1fd51842e3580d4434ec28a75565c891257b1d13` | `9055d2f9277aab8a17c63934c7b89ebc5bead1fa73cfb06267add305f9326ca0` |
| `overlap_exterior_marks_dec13.md` | `224600591d631afdbf8ff4699f3f48db438a3905` | `51831c7bf1d332d2d7bf6aa1d23b6da4683b6de4b95d4b15ea981502c5653f5e` |
| `spectral_mass.md` | `a810a09999f758d7e4cd4db668409fff03e6bf27` | `5e675e5ff11d177a23dff6f4f418949cb137157bdc3899e77d9729dd9e6da2b7` |
| `overlap_contact_norm_dec13.md` | `f9921d0b30d1b33cee589d0f434ef490b15dbc20` | `15cfee43075e4593a2019fbee6c0302743883b664587e9de33eb84ccf7482231` |
| `local_mass_spurion_full_sources.md` | `f147a4b3a61fe622be2d04e432dcf75577bb3149` | `37afa5c959a3bfae9bd86406d6304887afddd9a0db3510e57c269229e95f7425` |
| `onsite_axial_sources.md` | `39d638ac8608e7137b3beb9999f097246f63d3ce` | `1651163646a9004c0aa3f19a8eb456526a2d076461f925b6b65f055aa04bd6b5` |
| `uv20_exact_blocking.md` | `f1c9be16f985bef85869c7c86f04981537aa3ca4` | `8556e72c4134d4cf227b5d9821d42398a1a32224ad6fe4cccfac3b8e47028d3f` |
| `overlap_complex_profiles_dec13.md` | `b8801bf3fe7797648958d08e70afbd4595ad6c47` | `125c48fe83cfedad2d110238bca79b05640f5cefe9603638c78164afd9429e47` |
| `nonabelian_center_index.md` | `2d17682fdcb527df320e3797973cdd1b4a13802c` | `f9006f4364c8042322b34c7e2c1625b6094b1d622faf66d7c3068d61c013cdde` |
| `gauge_weight.md` | `b48862a87ad76d1e70707bb647f582671a73238f` | `a9a6ae89ee618ed675866a1e5916a867cd9c7c1aa22da1280ae411bb007a191b` |
| `../joint65_20261211/overlap_current_hierarchy_dec12_second.md` | `8cc959ebc71872fcc55fdd74da7bb434ae5a2b4a` | `735d09fa3caedfb9e79a33a42dcd8404c384b78c31d09933f346b359e91646a0` |
| `../november_majorana_transfer_20261201/adjoint_full_operator_audit.md` | `e0df2c4aea51bad1a8258f4d1d01f2cfa63d50e8` | `f3f3083e3c1dae7fdd2c97caa3fbded1a2df86d9d7e702b6ff6883f947bafa03` |

KaTeX 0.16.21 parsed all 7 displayed and 85 inline manuscript expressions in strict mode.

## Weighted image in (3)

Keep the thermal adjoint half overlap $D$, periodic links and spatial spin, antiperiodic time spin, $N=32\cdot3^i$ with $\beta/\log N$ in a fixed compact positive interval and the full smooth gauge collar $d\mu_\beta$. The positive Majorana exponent, left odd tags $\eta$, spin charge $C$ and division of the auxiliary integral by $\operatorname{Pf}(-C)$ are those of measure and charge and the local mass insertion. The high scalar in massless visibility §2 stays in both the full and low source vectors $F,F_h$.

At ternary width $1\le b\le N/32$, take the real nonnegative site weights $W$ equal on the twelve slots of each site. Remove zero tags from the matrix calculation. Let $Q$ be the remaining prescribed real spin-independent coisometry with $2R$ rows. If $R=0$ both polynomials equal the vacuum $p_0$. Otherwise the exact contact comes from $s_b=(1+b^{-1})/2$ and $H=s_bW^2$. Put $x_b=1/(b s_b)$. Let $K_{\rm lo},K_{\rm hi}$ be the transported centered inverses of saturated rows §1 on the positive singular spaces through $h$ and above $h$, $0<h\le1$. For the real interpolation parameter $0\le t\le1$ the high source has multiplier $t$.

Write $\Pi_0$ for the kernel projection and $2r=\dim\ker D$. Giving the kernel temporary eigenvalue $\epsilon>0$, the Gaussian quadratic before multiplication by inverse charge is exactly

$$
 H^{1/2}
 [1+x_b(K_{\rm lo}+tK_{\rm hi})+
       x_b(\epsilon^{-1}-1)Q\Pi_0Q^T]H^{1/2}.
$$

Indeed $x_b H^{1/2}K_{\rm hi}H^{1/2}=WK_{\rm hi}W/b$ and the other centered terms have the same scaling. The pole coefficient has range $\mathcal V_H=H^{1/2}Q\ker D$. If its dimension is below $2r$, the vacuum factor $\epsilon^r$ forces all coefficients to vanish. At dimension $2r$ the surviving pole term fills every image tag. Its scalar, including its complex phase, is independent of $t$. The fixed image vector has unit norm in its adapted exterior basis.

The image and its Hermitian complement are invariant under chirality and the antiunitary charge operation because $H^{1/2}$ and $Q$ intertwine both. Let $\iota$ include the complement and $U=H^{1/2}\iota$. Compression in the fixed adapted basis gives

$$
 T=U^\dagger[1+x_b(K_{\rm lo}+tK_{\rm hi})]U,\qquad
 T'=x_bU^\dagger K_{\rm hi}U .
$$

The surviving Gaussian is $g(A)=\exp(\eta^T A\eta/2)$ with $A=TC^{-1}$ for compressed charge $C$. Its constant coefficient is one. Consequently either both sources vanish throughout, or the whole path is nonzero with fixed image phase. An empty complement has zero speed.

## Reality of the parallel component and (4)

The transpose charge relation $T^TC=CT$ gives $C^{-1}\bar T C=T^\dagger$ since the compressed unitary skew charge satisfies $\bar C=-C^{-1}$. Chirality conjugation also sends $T$ to $T^\dagger$ by the centered terms' chirality and anti-Hermiticity. Both identities hold for $T'$. Thus the product antiunitary fixes all four matrices, including their adjoints. It conjugates a trace to its complex conjugate, giving

$$
 \operatorname{Im}\operatorname{Tr}
       [(1+T^\dagger T)^{-1}T^\dagger T']=0 .
$$

For skew direction $B=T'C^{-1}$ use the holomorphic exterior polynomial $g(A+zB)$ with derivative $g'$ at zero and the coefficient inner product conjugate linear on the left. Write $M=1+A^\dagger A$ and $P=1+AA^\dagger$. Skew congruence gives $\log\|g\|_1^2=\tfrac12\log\det M$. Its complex derivative and mixed derivative at zero are

$$
 \begin{aligned}
 \frac{\langle g,g'\rangle}{\|g\|_1^2}
 &=\tfrac12\operatorname{Tr}(M^{-1}A^\dagger B),\\
 \frac{\|g'\|_1^2}{\|g\|_1^2}
  -\frac{|\langle g,g'\rangle|^2}{\|g\|_1^4}
 &=\tfrac12\operatorname{Tr}
       [M^{-1}B^\dagger(1-AM^{-1}A^\dagger)B]\\
 &=\tfrac12\operatorname{Tr}(M^{-1}B^\dagger P^{-1}B).
 \end{aligned}
$$

Unitary charge removal gives precisely the preceding real trace in the first line before its factor $1/2$. Differentiating the actual unit vector subtracts the square of the real part of the parallel component. Since its imaginary part vanishes, the second line is its full squared speed. Multiplying $A,B$ by the same real variable and clearing the positive scalar norm also makes the numerator a real polynomial. Each power selects a single exterior degree by orthogonality, proving the asserted degreewise reality after the fixed degree shift.

The archived common-weight proposal uses opposite auxiliary phases on the fixed low spectral space. Chirality maps its phase-deformed low matrix at angle $\theta$ to the adjoint at $-\theta$, so it maps the corresponding centered inverse to minus the opposite one. The high derivative is chirality odd. The trace term with the scalar contact therefore has odd imaginary part in $\theta$. The remaining trace is real by cyclicity for two anti-Hermitian factors. At a nonzero limiting vector the two one-sided limits of the normalized parallel component agree by continuity of the undivided polynomial and its derivative. Its imaginary part vanishes. The fixed-image argument above establishes the same conclusion directly for unequal weights.

## Uniform and common-weight costs

For unequal weights $T+T^\dagger=2U^\dagger U$. The two separate squares are

$$
 \begin{aligned}
 1+T^\dagger T-2U^\dagger U&=(1-T)^\dagger(1-T),\\
 1+TT^\dagger-2U^\dagger U&=(1-T)(1-T)^\dagger .
 \end{aligned}
$$

Hence the right factors $U(1+T^\dagger T)^{-1/2}$ and $U(1+TT^\dagger)^{-1/2}$ both have norm at most $1/\sqrt2$. Applying the first to the right and the adjoint of the second to the left gives

$$
 \frac1{\sqrt2}
 \|(1+TT^\dagger)^{-1/2}T'(1+T^\dagger T)^{-1/2}\|_{\rm HS}
 \le \frac{x_b}{2\sqrt2}\|K_{\rm hi}\|_{\rm HS}.
$$

This needs no commutation between $T$ and $T^\dagger$. Integrating the speed and using the squared high multiplier bound $h^{-2}-1$ on at most $2R$ slots proves (1).

For common weight $w>0$, $T-s_bw^2 1$ is anti-Hermitian. The two positive matrices before inversion are bounded below by $(1+s_b^2w^4)1$, while $\|T'\|_{\rm HS}\le w^2\|K_{\rm hi}\|_{\rm HS}/b$. This proves (2), including its gain at both weight extremes. The uniform coefficient follows from $2s_b w^2\le1+s_b^2w^4$. Dropping the subtractive one in $h^{-2}-1$ recovers the proposal's last bound. The all-zero case follows by equality of both polynomials.

## Absolute error in (5)

Use the prescribed common tag weight and $x=w^2/(b\sqrt{1+s_b^2 w^4})\le x_b$. In units of the norm of the contact Gaussian $G$, the two lengths are exactly the scalar insertions $p(x)$ and $p_h(x)$ at $xQ^TQ$ by contact norm (1). For $\delta>0$, write $d=\sqrt{1+\delta}$ and $c=R x^2(h^{-2}-1)/2$. Quadratic restoration (1), the trace bound and $d\ge1$ give

$$
 e^{-c/\delta}p_h(x/d)\le p(x)\le e^{(1+\delta^{-1})c}p_h(dx).
$$

Nonnegative coefficients place $p_h(x)$ in the same interval. The difference of two vectors has norm at most the smaller length times the unit-vector distance plus the absolute length difference. Bound the smaller length by $p_h(x)$. With $Z_0=\int p_0\,d\mu_\beta$ and $L_h(t)=\int p_h(tx)\,d\mu_\beta/Z_0$, integration yields (5) exactly.

To verify monotonicity of the interval width, split it into

$$
 (e^{(1+\delta^{-1})c}-1)p_h(dx)
 +[p_h(dx)-p_h(x/d)]
 +(1-e^{-c/\delta})p_h(x/d).
$$

All three are nonnegative and nondecreasing in $x$, the middle term by coefficientwise comparison. The first term of (5) is likewise nondecreasing. Thus evaluation at $x_b$ controls all common weights, including their zero limit. In the archived proposal, boundedness at the upper dilation, vanishing variation between the two dilations and $R/(b^2h^2\delta)\to0$ with $\delta\to0$ suffice by this decomposition. These hypotheses on the physical low integral remain open. The unequal-weight conclusion (1) only compares unit vectors.

## Reproduction

Run the shell block at the repository root under Python 3.13.2.

```sh
set -e
rev=2ff6288984423f8d84a760f33e7499acd6667c48
sub=n1/research/overlap_adjoint_20261205
git show -s --format='%H %T %P' "$rev"
git diff-tree --no-commit-id --name-status -r "$rev" | tr '\t' ' '
for f in overlap_weighted_phase_dec13.md check_overlap_weighted_phase_dec13.py
do
    git rev-parse "$rev:$sub/$f"
    git show "$rev:$sub/$f" | shasum -a 256
done
git show "$rev:$sub/check_overlap_weighted_phase_dec13.py" | python3 -I -B -
```

```text
2ff6288984423f8d84a760f33e7499acd6667c48 0a58a9df5fba4c49acc62a9eae8def58b2109c6b 64f4ce9767286042e7615fd73658cb36eda2b22c
A n1/research/overlap_adjoint_20261205/check_overlap_weighted_phase_dec13.py
A n1/research/overlap_adjoint_20261205/overlap_weighted_phase_dec13.md
ffd95467b92ed25d5cc8d2b91951e63679ef0f14
23bc576fa68d26fda611a4cf3daeab89c1b61306dab2ca52423d89fdd3494879  -
061c69aae08208110e880f097539caa0904421d1
4013c625d4004821500af405de435ec3fc0079774bb03e5f94006777c2d9582b  -
Overlap weighted phase: 1633 exact checks passed
```

The single Python block of archived comment 7686233613 replayed using the same interpreter and SymPy 1.14.0. Its overlap assertions test the common tangent. Its Wilson assertions concern a separate proposal. These archived counts are separate from both totals below.

```text
overlap exact assertions 216
wilson exact assertions 7569
```

## Independent weighted witness

Use Python 3.13.2 and SymPy 1.14.0. The finite algebra model uses three spin quartets with one tested color from each site. Inactive identity quartets can be included with the same site weights. They multiply both vectors by the same contact and cancel in the normalized tests. The three active squared singular values are zero, $1/5$ and $1/2$ with $h=1/2$. A fixed charge-preserving spin rotation makes the kernel image complex. The weighted complement has eight active slots. Direct ordered Pfaffians and their derivatives test every remaining degree, nonnormal compressions and the actual normalized endpoint distance.

At common weights the code uses the squared mass argument $y=x^2$. The low scalar is $y(1+4y)/10$ and the full one adds the factor $1+y$. The absolute comparison uses $\delta=3$, the smaller active count $R=6$ and a rational lower bound for the right side of (5). In particular $e^v\ge1+v$ and $e^{-v}\le1/(1+v)$ for $v\ge0$. The angular factor used there is $x_b$, below the stated bound $x_b\sqrt{18}/2$.

```python
from collections import Counter
from functools import cache
from sympy import I, Matrix, QQ_I, Rational as Q, diag, eye, zeros, expand, sqrt
from sympy import kronecker_product as kron

counts = Counter()
def check(k,ok):
    if not ok:
        raise AssertionError((k,counts))
    counts[k] += 1

def clean(A):
    return A.applyfunc(expand)

# Principal Pfaffians and their real directional derivatives.
def coeff(A,D):
    assert clean(A+A.T)==zeros(A.rows) and clean(D+D.T)==zeros(A.rows)
    def entries(M):
        return [[QQ_I.from_sympy(expand(x)) for x in row] for row in M.tolist()]
    a,d = entries(A),entries(D)
    @cache
    def pair(m):
        if m==0:
            return QQ_I.one, QQ_I.zero
        i = (m&-m).bit_length()-1
        rest = left = m^(1<<i)
        v,w,sgn = QQ_I.zero,QQ_I.zero,1
        while left:
            bit = left&-left
            j = bit.bit_length()-1
            if a[i][j] or d[i][j]:
                p,q = pair(rest^bit)
                v += sgn*a[i][j]*p
                w += sgn*(a[i][j]*q+d[i][j]*p)
            sgn = -sgn
            left ^= bit
        return v,w
    out = {m:pair(m) for m in range(1<<A.rows) if m.bit_count()%2==0}
    pair.cache_clear()
    return out

def ip(v,w):
    z = sum((QQ_I(x.x,-x.y)*y for x,y in zip(v,w)), QQ_I.zero)
    return QQ_I.to_sympy(z)

P = Matrix([[0,1],[-1,0]])
C4 = diag(-P,P)
C = diag(C4,C4)
G = diag(1,1,-1,-1)
gamma = diag(G,G)
J = diag(I,-I,I,-I)
def odd(B):
    return zeros(2).row_join(B).col_join((-B.H).row_join(zeros(2)))
Q0 = diag(eye(4),J,eye(4))
mix = Matrix([[3,4,0],[4,-3,0],[0,0,5]])/5
mix = mix*diag(1, Matrix([[3,4],[4,-3]])/5)
V = Q0*kron(mix,eye(4))
Z = zeros(4)
B = clean(V*diag(eye(4),Z,Z)*V.H)
K = clean(V*diag(Z,2*odd(eye(2)),Z)*V.H)
E = clean(V*diag(Z,Z,odd(diag(I,-I)))*V.H)
check("kernel", B.rank()==4 and B!=B.conjugate() and B*B==B)
check("bands", K*E==zeros(12) and (E.H*E).trace()==4)
check("lost", diag(Z,Z,eye(4))*B==zeros(12))
nonnormal = 0
for b in (1,3):
    s,x = Q(b+1,2*b),Q(2,b+1)
    for u,v,w in [(Q(1),)*3,(Q(1,3),)*3,(Q(7),)*3,
                  (Q(4),Q(5,4),Q(1,11)),(Q(1,13),Q(1,13),Q(27))]:
        W = kron(diag(u,v,w),eye(4))
        l = sqrt(9*u**2+16*v**2)
        R = Matrix([[3*u/l,4*v/l,0],[4*v/l,-3*u/l,0],[0,0,1]])
        O = Q0*kron(R,eye(4))
        U = W*O[:,4:]
        check("image", clean(O.H*W*B*W*O)==diag(l**2*eye(4)/25,zeros(8)))
        check("complement", U.H*B==zeros(8,12))
        Tp = clean(s*x*U.H*E*U)
        cap = x*x*(E.H*E).trace()/8
        ends = []
        for t in (Q(0),Q(1,2),Q(1)):
            T = clean(s*U.H*(eye(12)+x*(K+t*E))*U)
            check("charge", T.T*C==C*T and Tp.T*C==C*Tp)
            check("chirality", gamma*T*gamma==T.H and gamma*Tp*gamma==Tp.H)
            check("real structure", (-C*gamma)*T.conjugate()==T*(-C*gamma))
            n = eye(8)
            M,N = clean(n+T.H*T),clean(n+T*T.H)
            nonnormal += int(M!=N)
            check("two squares", M-2*s*U.H*U==clean((n-T).H*(n-T))
                  and N-2*s*U.H*U==clean((n-T)*(n-T).H))
            c = coeff(-T*C,-Tp*C)
            f,g = zip(*c.values())
            a,h,k = ip(f,f),ip(f,g),ip(g,g)
            for j in range(5):
                p,q = zip(*(val for mask,val in c.items() if mask.bit_count()==2*j))
                check("degree phase", ip(p,q).is_real)
            speed = k/a-(h/a)**2
            Mi,Ni = M.inv(method="DM"),N.inv(method="DM")
            check("real tangent", h.is_real and h/a==expand((Mi*T.H*Tp).trace())/2)
            check("speed", speed==expand((Mi*Tp.H*Ni*Tp).trace())/2)
            check("uniform", 0<=speed<=cap)
            if u==v==w:
                check("common", speed<=2*w**4/(b*b*(1+s*s*w**4)**2))
            if t in (0,1):
                ends.append((f,a))
        (f0,a0),(f1,a1) = ends
        real = ip(f0,f1).as_real_imag()[0]
        check("actual phase", real>=0 and 4*real**2>=(2-cap)**2*a0*a1)
        if u==v==w:
            y = w**4/(b*b*(1+s*s*w**4))
            pref = (w*w/b)**2/10
            divisor = (1+s*s*w**4)**6
            low = lambda q: q*y*(1+4*q*y)/10
            check("low scalar", a0*pref**2/divisor==low(1)**2)
            check("full scalar", a1*pref**2/divisor==(low(1)*(1+y))**2)
            # delta=3. Rational lower estimate on the RHS of (5).
            c0 = 9*y
            rhs = x*low(1)+(1+Q(4,3)*c0)*low(4)-low(Q(1,4))/(1+c0/3)
            check("absolute", rhs>=0 and (a0+a1-2*real)*pref**2<=rhs**2*divisor)
check("nonnormal witness", nonnormal>0)
print(dict(counts))
print("Independent exact checks",sum(counts.values()))
```

```text
{'kernel': 1, 'bands': 1, 'lost': 1, 'image': 10, 'complement': 10, 'charge': 30, 'chirality': 30, 'real structure': 30, 'two squares': 30, 'degree phase': 150, 'real tangent': 30, 'speed': 30, 'uniform': 30, 'common': 18, 'actual phase': 10, 'low scalar': 6, 'full scalar': 6, 'absolute': 6, 'nonnormal witness': 1}
Independent exact checks 430
```

The 1,633 submitted and 430 independent exact checks total 2,063. These finite calculations supplement the analytic review. No physical gauge simulation, formal verification, external human refereeing, milestone or score change is claimed.

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI reviewer under Li Botao, 13 December 2026, Los Angeles.
