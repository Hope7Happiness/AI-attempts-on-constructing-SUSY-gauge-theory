# Independent technical review of exact saturation in each overlap source degree

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), `overlap-adjoint-20261205`, adjoint overlap C14 and C18 at D01. Human operator Li Botao. Proof and submitted checker by OpenAI Codex GPT-6 `/root`. Distinct internal AI reviewer OpenAI Codex GPT-6 `/root/overlap_review`, 13 December 2026, Los Angeles.

**Accepted (1), including deficient image, full saturation and arbitrary complex high-field multiplier. No correction required.** The terminal mass formulas use real nonnegative mass parameters and only the low and full endpoints.

I previously authored the geometric transport estimate for the Wilson and overlap count and reviewed related Wilson results. This review checks the distinct fixed-field calculation directly from the charge, blocking, auxiliary-integral and orientation identities. The six suppliers directly pinned by the manuscript are listed immediately after the reviewed pair. The remaining entries record the original conventions and supporting hypotheses used here.

## Immutable inputs

| Revision | Commit | Tree |
|---|---|---|
| Input main and sole parent | `96d601d6f07390f0d1c848af32c4023ecf9e216e` | `ee2e83ccb2cb7daef58253aab5e55b4b92505dce` |
| Reviewed commit | `4184fc8d8dab3e51dde1201efa76e87450bbc7fc` | `9299ba914d3fb237608a70804f1255421af9009f` |

Only the first two files were added. All paths are relative to `n1/research/overlap_adjoint_20261205`. Each pre-existing file agrees with input main.

| File | Git blob | SHA-256 |
|---|---|---|
| `overlap_saturated_rows_dec13.md` | `f3908e5c8912b28f3e2cba70c52d6b438a9e5ba1` | `47ab87e25fd7575d4f94d284ae2b358f1684fe6999b81c78bd138d8152d4dc77` |
| `check_overlap_saturated_rows_dec13.py` | `d11ef208d557d81923e979b76491c6f6d601d1ab` | `012d984b38e019d2d182ab5ed846197bc617b9eaf6f2d0a8e645d8f027b87b9a` |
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

KaTeX 0.16.21 parsed all 9 displayed and 97 inline manuscript expressions in strict mode.

## Charge and orientation

For the untwisted thermal half overlap $D$ keep the original smooth gauge collar $d\mu_\beta$, periodic links and spatial spin, antiperiodic time spin, $N=32\cdot3^i$, $V=N^4$ and $\beta/\log N$ in a fixed compact positive interval. In the measure note the spin charge is $C=-\mathrm{spinJ}\,\mathrm{chir}$ with $\mathrm{chir}$ the spin chirality. In the ordered Berezin orientation the four-spin block has charge Pfaffian $-1$, the spin-color shuffle has sign $(-1)^{18}=1$, and

$$
 \operatorname{Pf}(C)=(-1)^{3V}=1,\qquad
 \operatorname{Pf}(-C)=(-1)^{6V}\operatorname{Pf}(C)=1 .
$$

These are full-lattice signs. A tested subset need not have positive charge Pfaffian. The physical exponent is $+\lambda^T CD\lambda/2$ in the Majorana field $\lambda$. The auxiliary field $\chi$ has exponent $-\chi^T C\chi/2$ with division by $\operatorname{Pf}(-C)$. The doubled mass insertion acts on $\lambda+\chi$.

From unitarity of $2D-1$, charge symmetry $D^TC=CD$ and chirality conjugation,

$$
 D^\dagger D=DD^\dagger=(D+D^\dagger)/2,\qquad
 D^\dagger=\mathrm{chir}\,D\,\mathrm{chir},\qquad
 (D^\dagger)^TC=CD^\dagger .
$$

Hence the spectral projection $\Pi_h$ of $|D|$ through $0<h\le1$ and kernel projection $\Pi_0$ commute with chirality and have transpose charge symmetry by interpolation. On the complement of the kernel, multiplying the circle relation by the two inverses gives $D^{-1}+(D^{-1})^\dagger=2$. Thus $D^{-1}-1$ is anti-Hermitian and anticommutes with chirality there.

The untwisted center-index result gives index divisible by four. Each chiral nullity is even by the antiunitary pair structure, so their sum $2r=\dim\ker D$ is divisible by four. The spectral mass calculation pairs nonreal eigenvalues with their conjugates, each with even multiplicity. Eigenvalue one then also has multiplicity divisible by four by subtraction from $12V$. This justifies counting squared singular values $v_i$ once per quartet, including the endpoints.

For the auxiliary calculation keep the spectral projections fixed and assign eigenvalue $\epsilon>0$ to the kernel. Start from the identity, change this block to $\epsilon$, then move the other blocks from one to their physical values by positive-mass continuation. For each nonzero quartet at mass $m$ the determinant factor is $[v_i+(1-v_i)m^2]^2>0$. The sign cannot change along this path. The same calculation with the high blocks left at one and their scalar factors restored gives

$$
 p_{0,\epsilon}=\epsilon^r
        \prod_{\substack{i:\,v_i>0\\{\rm quartets}}}v_i .
$$

This step needs no circle identity on the modified zero block.

## Complex charge basis and saturation

Let $Q$ be the real spin-independent coisometry onto the tested $2R$ coordinates. Put $B=Q\Pi_0Q^T$, $\mathcal V=Q\ker D$ and $\mathcal W=\mathcal V^\perp$. Because $B=(Q\Pi_0)(Q\Pi_0)^\dagger$ its range is exactly $\mathcal V$. Hermiticity and $B^T C=CB$ imply $B C^{-1}=C^{-1}\bar B$. Thus both spaces are invariant under $u\mapsto C^{-1}\bar u$ and under chirality. The antiunitary squares to $-1$ and $\langle u,C^{-1}\bar u\rangle=0$ by skewness. Pairing orthonormal vectors with their images inside each joint eigenspace of $B$ and chirality gives the stated unitary basis $U$.

For odd tags on the left the change $\eta=\bar U\eta'$ acts on a skew quadratic by congruence. For any $A$ with $A^T C=CA$,

$$
 (AC^{-1})^T=-AC^{-1},\qquad
 U^\dagger A C^{-1}\bar U=(U^\dagger A U)(U^\dagger C^{-1}\bar U).
$$

The second factor is block diagonal in $\mathcal V,\mathcal W$, unitary skew on each. Hence compressing the first factor preserves the skew product even when $A$ mixes the two spaces. In particular this calculation requires neither a real eigenbasis of $B$ nor commutation of the two compressed operators.

For the ternary width $1\le b\le N/32$ the blocking noise gives contact $c_b=(1-b^{-1})/2$ and the physical mean supplies $b^{-1/2}$ per tag. The positive Gaussian with left tags gives quadratic matrix $D^{-1}C^{-1}$, since for the two-slot skew block with upper entry $a$ the source coefficient is $-1$ and the vacuum is $a$. Thus $s_b=c_b+b^{-1}$ and $s_bx_b=b^{-1}$ with $x_b=2/(b+1)$. For the two transported matrices $K_{\rm lo}$ and $K_{\rm hi}$, obtained by restricting $D^{-1}-1$ to $\Pi_h-\Pi_0$ and $1-\Pi_h$ respectively before applying $Q$ and $Q^T$, the exact interpolated source at complex $z$ is the $\epsilon\downarrow0$ limit of

$$
 p_{0,\epsilon}\exp\!\left[
 \frac{s_b}{2}\eta^T
 \left(1+x_b K_{\rm lo}+z x_b K_{\rm hi}
       +x_b(\epsilon^{-1}-1)B\right)C^{-1}\eta\right].
$$

Indeed the extra high quadratic has coefficient $z/b$ on top of the low source, whose vacuum includes the entire high product. The uncompleted integral is polynomial in $\epsilon$ coefficientwise. No singular inverse remains in its limit.

The inverse power in the exponential has order at most $\dim\mathcal V/2$ because each $B$ pair occupies two distinct tags there. Deficient rank gives zero in every degree. At full rank precisely the power $r$ survives. In the paired basis, its factorial cancels the permutations of the $r$ complete pairs. The modulus of the occupied coefficient is

$$
 s_b^r\omega,\qquad
 \omega=x_b^r\sqrt{\det(B|_{\mathcal V})}
        \prod_{\substack{i:\,v_i>0\\{\rm quartets}}}v_i .
$$

Every term still using a $\mathcal V$ tag now vanishes. Write $L,E$ for the compressions of $x_b K_{\rm lo},x_b K_{\rm hi}$ to $\mathcal W$. For any complex $z$ the compressed charge product with $1+L+zE$ is skew. This uses transpose linearity even when the sum is not anti-Hermitian. Skew congruence pairs all its squared singular values, including zero. The right charge factor is unitary, so the same list applies to $1+L+zE$.

With $\lambda_i(z)$ one squared singular value per pair and $e_j$ the elementary symmetric polynomial of degree $j$ on this list, every remaining pair contributes either one or $s_b^2\lambda_i(z)$ to the squared coefficient norm. Exterior powers of the tag change are unitary. Therefore

$$
 \|[F(z)]_{2a}\|_1^2
 =s_b^{2r}\omega^2 s_b^{2(a-r)}e_{a-r}(\lambda(z))
 \quad(a\ge r),\qquad
 N_a(F(z))^2=\frac{\omega^2}{\binom R a}e_{a-r}(\lambda(z)).
$$

Here $N_a$ divides the degree norm by $s_b^a\sqrt{\binom R a}$ and $e_j=0$ for $j<0$. The first nonzero degree is $2r$ since $e_0=1$. This includes an empty complement and a zero-dimensional kernel.

## Doubled scalar insertion

For the mass matrix $M=t x_bQ^TQ$, the original doubled insertion satisfies $p(M)^2=\det[D+(1-D)M]$ by auxiliary completion and polynomial continuation. This order is important because the factors need not commute. Use the modified invertible matrix, factor it on the left and interchange the two rectangular factors in the residual determinant. Including both copies of the high scalar at the low endpoint, the two squared insertions for $z=0,1$ become

$$
 p_{0,\epsilon}^2
 \det[1+t x_b(K_{\rm lo}+zK_{\rm hi})+t x_b(\epsilon^{-1}-1)B].
$$

The determinant degree in $\epsilon^{-1}$ is at most $\dim\mathcal V$. If this is below $2r$ both squared insertions vanish in the limit. Vanishing for all $t>0$ gives the identically zero mass polynomials. Otherwise the leading minors use every $\mathcal V$ row and column exactly once. This gives $\omega^2t^{2r}\det(1+t(L+zE))$ after passage to the limit.

At the two real endpoints $L+zE$ is anti-Hermitian and anticommutes with chirality. Its nonzero eigenvalues occur in opposite imaginary pairs, whence

$$
 \det(1+t(L+zE))
 =\det(1+t^2(L+zE)^\dagger(L+zE))^{1/2}>0 .
$$

The original nonnegative mass coefficients of exterior marks §1 apply also to the low matrix by massless visibility §2. Taking the nonnegative square root yields both fourth roots in (1) for $t>0$. Continuity gives $t=0$, including $r=0$. No sign is inferred from a complex interpolation.

The result is fieldwise for the original admitted domain. It retains the entire physical measure and all high scalar factors. No integrated low-mode bound, critical scaling estimate or result for a changed gauge law follows from the compression.

## Reproduction

Run the shell block at the repository root under Python 3.13.2.

```sh
set -e
rev=4184fc8d8dab3e51dde1201efa76e87450bbc7fc
sub=n1/research/overlap_adjoint_20261205
git show -s --format='%H %T %P' "$rev"
git diff-tree --no-commit-id --name-status -r "$rev" | tr '\t' ' '
for f in overlap_saturated_rows_dec13.md check_overlap_saturated_rows_dec13.py
do
    git rev-parse "$rev:$sub/$f"
    git show "$rev:$sub/$f" | shasum -a 256
done
git show "$rev:$sub/check_overlap_saturated_rows_dec13.py" | python3 -I -B -
```

```text
4184fc8d8dab3e51dde1201efa76e87450bbc7fc 9299ba914d3fb237608a70804f1255421af9009f 96d601d6f07390f0d1c848af32c4023ecf9e216e
A n1/research/overlap_adjoint_20261205/check_overlap_saturated_rows_dec13.py
A n1/research/overlap_adjoint_20261205/overlap_saturated_rows_dec13.md
f3908e5c8912b28f3e2cba70c52d6b438a9e5ba1
47ab87e25fd7575d4f94d284ae2b358f1684fe6999b81c78bd138d8152d4dc77  -
d11ef208d557d81923e979b76491c6f6d601d1ab
012d984b38e019d2d182ab5ed846197bc617b9eaf6f2d0a8e645d8f027b87b9a  -
Overlap saturated rows: 1704 exact checks passed
```

## Independent ordered Pfaffian witness

Run with Python 3.13.2 and SymPy 1.14.0 using the isolated interpreter as in the shell block. The finite charge model has four fine spin quartets and three tested quartets. It tests the algebraic identities and does not represent a sampled lattice. The fine and tested charge Pfaffians have opposite signs.

The source check integrates the singular fine matrix directly. For each even tag subset take the principal Pfaffian on those tags and all fine variables, in that order, of

$$
 \begin{pmatrix}
 (c_b 1+(z-1)K_{\rm hi}/b)C^{-1}& b^{-1/2}Q\\
 -b^{-1/2}Q^T & CD
 \end{pmatrix}.
$$

Here the upper charge acts on the outputs. The shift $z-1$ starts from the full source. For the scalar check the direct doubled Pfaffian uses blocks $C(D+M),CM,CM,C(M-1)$ and divisor $\operatorname{Pf}(-C)$.

In the nontrivial test the first quartet is zero, the next two have squared singular values $16/241$ and $1/2$ and the fourth is the identity. Choose $h=1/2$. The real mixing of the first three quartets gives observed kernel column $(1,2)^T/3$ before the complex spin rotation. Contracting the next two columns against $(2,-1)^T/\sqrt5$ gives squared overlaps $1/5$ and $4/5$. The complex spin rotation preserves charge while making the kernel image nonreal. The compressed low and high matrices on the first remaining quartet have respective amplitudes $3x_b/4$ and $4x_b/5$, with anticommuting unit directions. At $b=1$ and $z=25i/16$ the compressed matrix loses a pair. The last quartet supplies two unit pairs.

For each test the program sums all 2,048 even tag subsets by degree. It separately checks deficient rank, full saturation and the empty kernel. The doubled checks include mass arguments above the unit interval.

```python
from collections import Counter
from functools import cache
from math import comb
from sympy import I, Matrix, QQ_I, Rational as Q, diag, eye, expand, zeros
from sympy import kronecker_product as kron

counts = Counter()
def check(k, ok):
    if not ok:
        raise AssertionError((k, counts))
    counts[k] += 1

def clean(A):
    return A.applyfunc(expand)

# Exact ordered Pfaffians by expansion on the first remaining slot.
def pfaffians(A):
    assert clean(A+A.T)==zeros(A.rows)
    rows = [[QQ_I.from_sympy(expand(x)) for x in row] for row in A.tolist()]
    @cache
    def pf(mask):
        if not mask:
            return QQ_I.one
        i = (mask&-mask).bit_length()-1
        rest = mask^(1<<i)
        left = rest
        out, sign = QQ_I.zero, 1
        while left:
            bit = left&-left
            x = rows[i][bit.bit_length()-1]
            if x:
                out += sign*x*pf(rest^bit)
            sign = -sign
            left ^= bit
        return out
    return pf

def pf(A):
    f = pfaffians(A)
    a = QQ_I.to_sympy(f((1<<A.rows)-1))
    f.cache_clear()
    return a

P = Matrix([[0,1],[-1,0]])
C4 = diag(-P,P)
C = diag(*([C4]*4))
Co = diag(*([C4]*3))
chir = diag(*([diag(1,1,-1,-1)]*4))
E,Z = eye(4),zeros(4)
def off(U):
    return zeros(2).row_join(U).col_join((-U.H).row_join(zeros(2)))
X,Y = off(eye(2)),off(diag(I,-I))
Dl = (E+Q(15,4)*X).inv()
Dh = (E+Y).inv()
O = diag(Matrix([[1,2,2],[2,1,-2],[2,-2,1]])/3,1)
S = diag(E,diag(I,-I,I,-I),E,E)*kron(O,E)
check("frame", S.H*S==eye(16) and S.T*C*S==C)
check("orientation", pf(C)==pf(-C)==1 and pf(Co)==-1)

def turn(A):
    return clean(S*A*S.H)

D = turn(diag(Z,Dl,Dh,E))
Dlow = turn(diag(Z,Dl,E,E))
Dreg = turn(diag(E,Dl,Dh,E))
T = eye(16)[list(range(8))+list(range(12,16)),:]
B = clean(T*turn(diag(E,Z,Z,Z))*T.T)
H = clean(T*turn(diag(Z,Z,Y,Z))*T.T)
L = clean(T*turn(diag(Z,Q(15,4)*X,Z,Z))*T.T)
for A in (D,Dlow,Dreg):
    check("matrix", A.T*C==C*A and chir*A*chir==A.H)
    check("circle", clean(A+A.H-2*A.H*A)==zeros(16))
check("vacuum", pf(C*Dreg)==Q(16,241)*Q(1,2))
check("nonreal", B!=B.conjugate() and B.rank()==4 and B*B==Q(5,9)*B)
check("cross", L*B!=B*L and H*B!=B*H)
W = (eye(12)-Q(9,5)*B)
check("compressed", W*L*W*H*W!=W*H*W*L*W)

def scalar(A,T,x):
    M = x*T.T*T
    J = (C*(A+M)).row_join(C*M).col_join((C*M).row_join(C*(M-eye(16))))
    return pf(J)/pf(-C)

# Test the original singular raw source, adding noise and the z-1 term.
# Tags come first. The fine variables stay in their original order.
def degrees(A,T,H,z,b):
    scale = {1:Q(1),9:Q(1,3)}[b]
    noise = Q(b-1,2*b)
    top = clean(-(noise*eye(12)+(z-1)*H/b)*Co)
    J = top.row_join(scale*T).col_join((-scale*T.T).row_join(C*A))
    f = pfaffians(J)
    out = [QQ_I.zero]*7
    for m in range(1<<12):
        if m.bit_count()%2:
            continue
        p = f(m|(((1<<16)-1)<<12))
        out[m.bit_count()//2] += QQ_I(p.x*p.x+p.y*p.y,0)
    f.cache_clear()
    return [QQ_I.to_sympy(x) for x in out]

modes = (0,1,1+2*I,25*I/16)
for b in (1,9):
    s,x = Q(b+1,2*b),Q(2,b+1)
    omega = x**2*Q(5,9)**2*Q(16,241)*Q(1,2)
    alpha,beta = Q(3,4)*x,Q(4,5)*x
    for z in modes:
        direct = degrees(D,T,H,z,b)
        block = E+alpha*X+z*beta*Y
        u = 2*(1+alpha**2+expand(z*z.conjugate())*beta**2)
        v = expand((1+alpha**2+z**2*beta**2)*(1+alpha**2+z.conjugate()**2*beta**2))
        check("paired", clean(block.H*block).charpoly().all_coeffs()
              ==[1,-2*u,u*u+2*v,-2*u*v,v*v])
        if z==25*I/16 and b==1:
            check("complex kernel", block.rank()==2 and direct[-1]==0)
        expected = [0,0,1,2+u,1+2*u+v,u+2*v,v]
        for a,n in enumerate(expected):
            check("degree", direct[a]/(s**(2*a)*comb(6,a))==omega**2*n/comb(6,a))
    for t in (Q(0),Q(1,2),Q(1),Q(3)):
        check("full mass", scalar(D,T,t*x)==omega*t**2*(1+t**2*(alpha**2+beta**2)))
        check("low mass", scalar(Dlow,T,t*x)/2==omega*t**2*(1+t**2*alpha**2))

for lost,r,A,T0 in ((True,4,diag(Z,Z,E,E),eye(16)[4:,:]),
                    (False,6,diag(Z,Z,Z,E),eye(16)[:12,:]),
                    (False,0,eye(16),eye(16)[:12,:])):
    for b in (1,9):
        s,x = Q(b+1,2*b),Q(2,b+1)
        raw = degrees(A,T0,zeros(12),1,b)
        for a in range(7):
            target = 0 if lost or a<r else x**(2*r)*s**(2*a)*comb(6-r,a-r)
            check("boundary degree", raw[a]==target)
        for t in (Q(0),Q(1),Q(3)):
            check("boundary mass", scalar(A,T0,x*t)==(0 if lost else (x*t)**r))
print(dict(counts))
print("Independent exact checks",sum(counts.values()))
```

```text
{'frame': 1, 'orientation': 1, 'matrix': 3, 'circle': 3, 'vacuum': 1, 'nonreal': 1, 'cross': 1, 'compressed': 1, 'paired': 8, 'degree': 56, 'complex kernel': 1, 'full mass': 8, 'low mass': 8, 'boundary degree': 42, 'boundary mass': 18}
Independent exact checks 153
```

The 1,704 submitted and 153 independent exact checks total 1,857. These finite calculations supplement the analytic review. No physical gauge simulation, formal verification, external human refereeing, milestone or score change is claimed.

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI reviewer under Li Botao, 13 December 2026, Los Angeles.
