# Independent technical review of the ordinary overlap degrees

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), `overlap-adjoint-20261205`, adjoint overlap C14 and C18 at D01. Human operator Li Botao. Proof and submitted checker by OpenAI Codex GPT-6 `/root`. Distinct internal AI reviewer OpenAI Codex GPT-6 `/root/overlap_review`, 13 December 2026, Los Angeles.

**Accepted (1)–(5) and §4. No correction required.** The constants in (3) depend on the fixed degree. The two directions of (4) hold simultaneously for all degrees, including zero norms and growing rank. The integrated lower-mode conditions remain to be proved on the physical measure.

I previously reviewed complex profiles, exterior marks, massless exterior, pair partition, threshold erasure, rectangle moments, logarithmic cost, calibrated exterior and related Wilson results. I authored the upstream geometric transport proof and contributed the loss observation credited in local spectral law §3. I independently checked the equal-weight contact formula, spectral split and their present use.

## Immutable inputs

| Revision | Commit | Tree |
|---|---|---|
| Input main | `09354408b49420a6b1d13068710a6fbe1dc2d909` | `8ee9951121a55a45e6ed528322a2e055a1fe80ac` |
| Complex profiles | `dae532e0d6a7b6aa0b3e44a3f028aa7fb6b47b89` | `977a6c8e1c8f7f28a5d523df1306874375bae0b3` |
| Large-cutoff hypothesis | `9f30917a553489bac32e398470c63074301e2176` | `086e6bbdd7bd8343bd3e956e4169139793f4a3ec` |
| Contact norm and sole parent | `91cc13bd33968907a2f582775495bc8efb1e1226` | `6361eefaa34631aa86c273d0fcef0a6724fcd7dd` |
| Reviewed commit | `73f1663d80706c426cdded1631036dd4a1d85314` | `ff13c950c5dc9ff9c59bb3f41474ef447d84973f` |

Only the first two files were added at the reviewed commit. All paths are relative to `n1/research/overlap_adjoint_20261205`. The next three rows match all direct manuscript pins. Every listed supplier and disclosure blob agrees with the parent.

| File | Git blob | SHA-256 |
|---|---|---|
| `overlap_ordinary_degrees_dec13.md` | `267cf8fcbc8ae51faf3076381eb5244caede2cf7` | `ebf2abec58f9151efb7584d449a74868c64a95126dccdd3ee06908295ec7a80a` |
| `check_overlap_ordinary_degrees_dec13.py` | `1653faea42a7866aebdce488103f06309f444892` | `b8f901dba1b8dab1bc05577a7e9964ad84e5c016ebdaf27bc33c18554951b60e` |
| `overlap_contact_norm_dec13.md` | `f9921d0b30d1b33cee589d0f434ef490b15dbc20` | `15cfee43075e4593a2019fbee6c0302743883b664587e9de33eb84ccf7482231` |
| `overlap_exterior_marks_dec13.md` | `224600591d631afdbf8ff4699f3f48db438a3905` | `51831c7bf1d332d2d7bf6aa1d23b6da4683b6de4b95d4b15ea981502c5653f5e` |
| `overlap_massless_visibility_dec13.md` | `ca086e01f04d37a84e73e96fae2f9d41ccf9fd98` | `cbb5fd532ff90b5ec58765401ef7ebce30ce7ae93243aa2a1dac6b3bcf47f3c1` |
| `overlap_complex_profiles_dec13.md` | `b8801bf3fe7797648958d08e70afbd4595ad6c47` | `125c48fe83cfedad2d110238bca79b05640f5cefe9603638c78164afd9429e47` |
| `uv20_exact_blocking.md` | `f1c9be16f985bef85869c7c86f04981537aa3ca4` | `8556e72c4134d4cf227b5d9821d42398a1a32224ad6fe4cccfac3b8e47028d3f` |
| `measure_and_chiral.md` | `1fd51842e3580d4434ec28a75565c891257b1d13` | `9055d2f9277aab8a17c63934c7b89ebc5bead1fa73cfb06267add305f9326ca0` |
| `terminal_normalization_equivalence.md` | `ef6705e3d242dbf45e254e813260a56b1f1575b1` | `2c5f16f6f0785e966a2e7cea92aa8c064eb5b0356a16655db034529e13bff10d` |
| `../november_majorana_transfer_20261201/wilson_geometric_transport_dec13.md` | `fcb2d4b887c2ed7efbdf3dcba47198cfdcbe9497` | `6eb8c7215fab9eeac35a4960aa20e6b704e06278bc5f933394d3aab6252b2aa8` |
| `overlap_local_spectral_law_dec13.md` | `e027e94043b32e7aaa3c0246715e8f3a5df6ae71` | `fbcc113e796fcbd7c01964f68812e10d9c1beac4b65de214403b04a7c5d5afe0` |

KaTeX 0.16.21 parsed all 13 displayed and 98 inline manuscript expressions in strict mode.

## Extraction with the original contact

Keep the thermal adjoint half overlap $D$, charge $C$, positive exponent, division by $\operatorname{Pf}(-C)$ in the auxiliary integral and original gauge weight $d\mu_\beta$. Take $N=32\cdot3^i$, periodic links and space, antiperiodic time spin, ternary width $1\le b\le N/32$, and the $2R$ rows $Q$ of the tested terminal sites. The full sites give six charge pairs each. Exact blocking gives $QQ^T=1$, physical mean $Q\lambda/\sqrt b$ and noise covariance $-c_b C^{-1}$ with $c_b=(1-b^{-1})/2$.

For left odd tags $\eta$, restoring the raw field from $\psi=\lambda+\chi$ adds $b^{-1}$ to the contact coefficient. Thus the ordinary source $F$ has contact $G=\exp(s_b\eta^TC^{-1}\eta/2)$ with $s_b=c_b+b^{-1}$ and $x_b=1/(b s_b)$. Let $[\ ]_{2a}$ select degree $2a$, with the Hilbert norm $\|\cdot\|_1$ on increasing tag sets. The $\binom R a$ complete-pair choices give $\|[G]_{2a}\|_1^2=s_b^{2a}\binom R a$. Write $F(w),G(w)$ for the same sources at common real tag weight $w\ge0$.

To check the first generating function independently, at invertible $D$ the weighted source matrix before $C^{-1}$ is

$$
 s_b w^2 1+\frac{w^2}{b}Q(D^{-1}-1)Q^T .
$$

The second term is skew-Hermitian by the circle, so the cross terms cancel in the squared singular values. Put $z=s_b^2w^4$. Factoring $1+z$ from the determinant in contact norm (4) and applying exterior marks (3) gives the first equality below. In the inner product, conjugate linear in its first entry, each unused pair contributes $1+z$ and each doubled bilinear contributes $s_bw^4/b=x_b z$ by the two left-tag signs. For the undivided doubled mass polynomial $p$ this gives

$$
 \begin{aligned}
 \|F(w)\|_1^2
 &=(1+z)^R p\!\left(x_b\sqrt{\frac z{1+z}}Q^TQ\right)^2,\\
 \langle G(w),F(w)\rangle
 &=(1+z)^R p\!\left(x_b\frac z{1+z}Q^TQ\right).
 \end{aligned}
$$

For a singular operator use $(1+e^{i\theta}(2D-1))/2$ with real angles avoiding the finitely many singular phases. The first calculation uses a squared modulus there. Continuity of undivided polynomials and reality at zero angle give the displayed square. The pair calculation itself uses no inverse.

Let $u_j=[t^{2j}]p(t x_b Q^T Q)$, with $u_0=p_0=p(0)$. Positivity, evenness and the pair cap give support in $0\le j\le R/2$. A term $z^l(1+z)^{R-l}$ gives the normalized coefficient

$$
 D_l(a)=\frac{\binom{R-l}{a-l}}{\binom R a}
       =\frac{\binom a l}{\binom R l}
$$

with zero when $l>a$. The two exponents are $l=j+k$ and $l=2j$ respectively. Since $w^{4a}=z^a/s_b^{2a}$ this proves (1). For $N_a(F)=\|[F]_{2a}\|_1/(s_b^a\sqrt{\binom R a})$, increasing $a$ increases every $D_l(a)$. Hence $N_a(F)$ increases weakly from $p_0$ to $p(x_b Q^TQ)$.

## Fixed degree including null vacua

Put $E_a=N_a(F-p_0G)$. Expanding the square cancels the vacuum square and gives exactly (2). Its first line uses $D_j(a)-D_{2j}(a)\ge0$ since containment of $2j$ prescribed pairs implies containment of the first $j$. For $1\le a\le R$,

$$
 D_1(a)-D_2(a)=\frac{a(R-a)}{R(R-1)},\qquad
 \frac{a!}{a^a}\le
 \frac{D_l(a)}{(a/R)^l}
 =\prod_{i=0}^{l-1}\frac{1-i/a}{1-i/R}\le1
 \quad(0\le l\le a).
$$

For $d=\lfloor a/2\rfloor$ use the manuscript's $T_a$, the sum of the following nonnegative quantities,

$$
 \sqrt{(D_1(a)-D_2(a))p_0u_1},\qquad
 (a/R)^j u_j\quad(1\le j\le d),\qquad
 (a/R)^{a/2}\sqrt{u_d u_{d+1}}\quad(a\ge3\ \mathrm{odd}).
$$

The first square occurs twice in (2). Each further square occurs with coefficient at least $a!/a^a$ by the diagonal $j=k$ or the adjacent choice $(d,d+1)$. Cauchy–Schwarz on this finite list yields the lower bound below.

For the upper bound, exterior marks §3 gives consecutive support and log concavity even with initial zeros. Indeed applying its positive regularization at $x_b t$ gives a nonvanishing polynomial in the open right half plane. In the limit the polynomial is identically zero or, by evenness and reality, a monomial in $t^2$ times a positive multiple of factors $1+\lambda t^2$ with $\lambda>0$. Adjacent ratios within the support give
$u_j u_k\le u_{\lfloor l/2\rfloor}u_{\lceil l/2\rceil}$ for $j+k=l$. Outside the support the left side is zero.

At $l=1$ retain exactly $D_1-D_2$. At each $2\le l\le a$ the first line costs at most two copies of $(a/R)^l u_0u_l$ and the second at most $l-1$ products of that total order. Centering both indices bounds each copy by a square in $T_a$, or a product of adjacent integer-order summands for odd $l<a$. For odd $l=a$ the last square is essential. The total multiplicity is at most $\sum_{\substack{1\le l\le a\\\mathrm{total\ orders}}}(l+1)=a(a+3)/2$. Thus explicit constants for (3) are

$$
 \frac{a!/a^a}{1+\lfloor a/2\rfloor+\mathbf1_{\{a\ge3,\ a\ \mathrm{odd}\}}}
 \,T_a^2\le E_a^2\le\frac{a(a+3)}2 T_a^2 .
$$

If $p_0=0$ and the first positive order is $j$, then $E_a=0$ for $a<2j$ and $E_{2j}^2=D_{2j}(2j)u_j^2$. If the entire polynomial vanishes then (1) forces every degree to vanish. At the top $E_R=p(x_bQ^TQ)-p_0$. No division by a pointwise vacuum is needed.

## High quadratic and growing degree

For $0<h\le1$, $\Pi_h$ projects onto singular values through $h$. Spectral projections of $D^\dagger D=(D+D^\dagger)/2$ preserve charge symmetry and commute with $D$ and chirality. The replacement $D\Pi_h+1-\Pi_h$ has the same kernel and circle identities. In $F_h$ preserve the factor $\prod_{v_i>h^2}v_i$, where $v_i$ runs once per quartet of squared singular values. This makes $u_{0,h}=p_0$. Equations (1)–(3) therefore apply to $F_h$.

Massless visibility (5) restores $F=\exp(\eta^T B\eta/2)F_h$ with $B=b^{-1}Q(D^{-1}-1)(1-\Pi_h)Q^T C^{-1}$. The high inverse alone is used. For an eigenvalue $z$ there, $|z^{-1}-1|^2=|z|^{-2}-1\le h^{-2}$, so $\|B\|_{\rm op}\le1/(bh)$. At a singular field the split stays fixed during a phase deformation of the low part alone. The high scalar is unchanged and the undivided equality passes to zero phase. The separate small-probability estimates of the visibility supplier impose no condition on this algebraic split.

Unitary skew congruence preserves every exterior Hilbert norm. In its pair basis, each output on $2j$ tags receives at most $j$ contributions from complete pairs. A $2j-2$ input touches at least $j-1$ pairs and hence can enter at most $R-j+1$ outputs. Cauchy–Schwarz gives (5). In contact units multiplication by the quadratic therefore costs at most

$$
 \frac{\sqrt{j(R-j+1)}}{bh}
 \frac1{s_b}\sqrt{\frac{\binom R{j-1}}{\binom R j}}
 =\frac{j x_b}{h}.
$$

Iterating $l$ times from degree $2(a-l)$ and dividing by $l!$ gives $\binom a l(x_b/h)^l$. Monotonicity in (1) replaces $N_{a-l}(F_h)$ by $N_a(F_h)$. Inverting the exponential changes $B$ to $-B$ and yields the same estimate with $F$. Thus

$$
 N_a(F-F_h)\le
 [(1+x_b/h)^a-1]\min\{N_a(F),N_a(F_h)\}.
$$

The triangle inequality gives the second line of (4) without division by either norm. The estimates include $a=0$, $a=R$, $h=1$ and both zero-norm cases.

With $Z_0=\int p_0\,d\mu_\beta$ and $\mathcal N_a(F)=Z_0^{-1}\int N_a(F)\,d\mu_\beta$, both integrated norms are at least one. For $a x_b/h\to0$,

$$
 e^{-a x_b/h}\le
 \frac{\mathcal N_a(F)}{\mathcal N_a(F_h)}
 \le e^{a x_b/h},\qquad
 \mathcal N_a(F-F_h)
 \le(e^{a x_b/h}-1)\min\{\mathcal N_a(F),\mathcal N_a(F_h)\}.
$$

An absolute error tending to zero follows if one integrated norm is bounded. This includes measurable unit dual tests by pointwise Cauchy–Schwarz. Bounded integrated error from $p_0G$ implies the corresponding norm is bounded by one plus that error. The reverse triangle inequality then transfers boundedness or vanishing of the contact error. At fixed $a\ge1$ the explicit comparison yields the criterion in §4 with either set of coefficients under the stated limit. Mixed products stay on one gauge field. The argument gives no bounds on the required low integrals at physical resolution.

## Replays

The submitted checker gave the following output from the repository root under Python 3.13.2.

```sh
set -e
rev=73f1663d80706c426cdded1631036dd4a1d85314
sub=n1/research/overlap_adjoint_20261205
git show -s --format='%H %T %P' "$rev"
git diff-tree --no-commit-id --name-status -r "$rev"
for f in overlap_ordinary_degrees_dec13.md check_overlap_ordinary_degrees_dec13.py
do
    git rev-parse "$rev:$sub/$f"
    git show "$rev:$sub/$f" | shasum -a 256
done
git show "$rev:$sub/check_overlap_ordinary_degrees_dec13.py" | python3 -I -B -
```

```text
73f1663d80706c426cdded1631036dd4a1d85314 ff13c950c5dc9ff9c59bb3f41474ef447d84973f 91cc13bd33968907a2f582775495bc8efb1e1226
A	n1/research/overlap_adjoint_20261205/check_overlap_ordinary_degrees_dec13.py
A	n1/research/overlap_adjoint_20261205/overlap_ordinary_degrees_dec13.md
267cf8fcbc8ae51faf3076381eb5244caede2cf7
ebf2abec58f9151efb7584d449a74868c64a95126dccdd3ee06908295ec7a80a  -
1653faea42a7866aebdce488103f06309f444892
b8f901dba1b8dab1bc05577a7e9964ad84e5c016ebdaf27bc33c18554951b60e  -
Overlap ordinary degrees: 70455 exact checks passed
```

For an independent test I used SymPy 1.14.0 and rational complex matrices with four quartets, mixing the two chiralities separately by unitary symplectic changes. Twelve of sixteen coordinates are tested. A finite parameter $t$ in a quartet gives diagonal blocks $1/(1+t^2)$ and off-diagonal blocks $\mp t/(1+t^2)$ times the two-slot identity. The code value `None` gives a zero quartet. The fixtures include nullities zero, four, eight and sixteen.

For a tested slot set $T$ in zero-based fine positions I used the complementary Pfaffian of $CD$. Its source sign is $(-1)^{\sum_{i\in T\ \mathrm{fine\ slots}}i}$ since the permutation of the fields and the left-tag shuffle cancel their two triangular exponents. The ordinary noise is inserted directly. In the code $d$ clears matrix denominators, $f$ is the reciprocal high vacuum factor, and `raw` clears $f d^8 b^a$ from the denominator at degree $2a$ for both sources. Independently, nonnegative square roots of the mass determinant at four scalar values determine the mass polynomial in the squared argument. Three further evaluations test the interpolation. The error is computed on individual tags before summing squares.

For a separate growing family take all quartet parameters one, $h=1/2$, and test every coordinate. Each high quartet has squared singular value $1/2$. With $s=(b+1)/2$, clearing the common vacuum and the powers of $b$ gives the norm and contact-inner-product generating factors per quartet in the pair-count variable $z$,

$$
 (1+(s^2+1)z)^2,\qquad (1+s^2 z)^2+z^2 .
$$

The remaining contact has squared-norm factor $(1+s^2z)^2$. Expanding the products checks both directions through $R=384$. Equal-amplitude multiplication on complete-pair subsets also checks the sharp incidence factor and its full iteration.

```python
from collections import Counter
from fractions import Fraction as F
from functools import cache
from itertools import combinations
from math import comb, factorial, prod, isqrt
from sympy import I, Rational, Matrix, eye, diag, zeros, ilcm, expand, kronecker_product
from sympy.polys.domains import ZZ_I

counts = Counter()
def ck(k, b):
    if not b:
        raise ArithmeticError(k)
    counts[k] += 1

J = Matrix([[0,1],[-1,0]])
C = diag(*([-J]*4+[J]*4))
G = diag(eye(8),-eye(8))
q = Matrix([[1+I,1+I],[-1+I,1-I]])/2
H = kronecker_product(Matrix([[1,1,1,1],[1,1,-1,-1],
                              [1,-1,1,-1],[1,-1,-1,1]])/2,eye(2))
W = diag(H*diag(q,q.T,J,eye(2)),H*diag(eye(2),q,J,q.T))
ck('symplectic', (W.H*W).applyfunc(expand) == eye(16))
ck('symplectic', (W.T*C*W).applyfunc(expand) == C)
rows = tuple(range(6))+tuple(range(8,14))
Q = eye(16).extract(rows,range(16))
R = len(rows)//2
sets = [list(combinations(range(12),2*a)) for a in range(R+1)]

def den(A):
    return int(ilcm(*(p.q for z in A for p in z.as_real_imag())))

def abs2(z):
    return int(z.x*z.x+z.y*z.y)

def raw(A, d, f, b):
    U = [[ZZ_I.from_sympy(expand(z)) for z in r] for r in (d*C*A).tolist()]
    @cache
    def pf(T):
        if not T:
            return ZZ_I.one
        return sum(((-1)**j*U[i][T[-1]]*pf(T[:j]+T[j+1:-1])
                    for j,i in enumerate(T[:-1]) if U[i][T[-1]]), ZZ_I.zero)
    X = {}
    for a,L in enumerate(sets):
        for S in L:
            T = tuple(rows[i] for i in S)
            rest = tuple(i for i in range(16) if i not in T)
            X[S] = (-1)**sum(T)*f*d**a*pf(rest)
    pf.cache_clear()
    for i in range(0,12,2):
        z = (1 if i<6 else -1)*((b-1)//2)
        for S in X:
            if i in S and i+1 in S:
                X[S] += z*X[tuple(x for x in S if x//2 != i//2)]
    return X

def scalar(A,b,f):
    # Positive scalar values by determinant, with independent redundant samples.
    x = Rational(2,b+1)
    pts = []
    for t in range(7):
        v = (A+(eye(16)-A)*Q.T*Q*(t*x)).det(method='domain-ge')
        z = F(isqrt(int(v.p)),isqrt(int(v.q)))
        ck('det', z*z == v)
        pts.append(f*z)
    V = Matrix([[t**(2*i) for i in range(4)] for t in range(4)])
    u = [F(x) for x in V.inv()*Matrix(pts[:4])]
    ck('positive', all(x>=0 for x in u))
    for t in range(4,7):
        ck('interpolation', sum(x*t**(2*i) for i,x in enumerate(u)) == pts[t])
    return u

def compare(a,R,u):
    D = lambda j: F(comb(a,j),comb(R,j))
    n2 = sum(D(j+k)*x*y for j,x in enumerate(u) for k,y in enumerate(u))
    m = sum(D(2*j)*x for j,x in enumerate(u))
    e2 = n2-2*u[0]*m+u[0]**2
    if a:
        r = F(a,R)
        y = [F(a*(R-a),R*(R-1))*u[0]*u[1]]
        y.extend(r**(2*j)*u[j]**2 for j in range(1,min(a//2+1,len(u))))
        if a%2 and a>=3 and a//2+1<len(u):
            y.append(r**a*u[a//2]*u[a//2+1])
        ck('comparison', F(factorial(a),a**a)*sum(y) <= e2 <= a*(a+3)*sum(y)/2)
    return n2,m,e2

def fixture(spec,b,h):
    A, L = zeros(16), zeros(16)
    f = 1
    for i,t in enumerate(spec):
        if t is None:
            continue
        v = Rational(1,1+t*t)
        high = v>h*h
        if high:
            f *= 1+t*t
        for j in (2*i,2*i+1):
            A[j,j] = A[j+8,j+8] = v
            A[j,j+8], A[j+8,j] = -t*v, t*v
            L[j,j] = L[j+8,j+8] = 1 if high else v
            if not high:
                L[j,j+8], L[j+8,j] = -t*v, t*v
    A,L = [(W*M*W.H).applyfunc(expand) for M in (A,L)]
    d = int(ilcm(den(A),den(L)))
    p = f*d**8
    result = []
    for M,y in ((A,f),(L,1)):
        ck('circle', (M+M.H-2*M.H*M).applyfunc(expand) == zeros(16))
        ck('charge', M.T*C == C*M and G*M*G == M.H)
        u = scalar(M,b,F(y,f))
        X = raw(M,d,y,b)
        s = (b+1)//2
        n = []
        prev = F(0)
        for a,U in enumerate(sets):
            g = {tuple(i for j in T for i in (2*j,2*j+1)):
                 (-1)**sum(j>=3 for j in T)*s**a for T in combinations(range(R),a)}
            den2 = p*p*s**(2*a)*comb(R,a)
            norm = sum(abs2(X[T]) for T in U)
            mix = sum((X[T]*z for T,z in g.items()),ZZ_I.zero)
            err = sum(abs2(X[T]-X[()]*g.get(T,0)) for T in U)
            n2,m,e2 = compare(a,R,u)
            ck('ordinary', norm == den2*n2 and n2>=prev)
            ck('mixed', mix.y == 0 and int(mix.x)*p == den2*m)
            ck('error', err == den2*e2)
            ck('null' if not u[0] else 'vacuum', int(X[()].x) == p*u[0])
            prev = n2
            n.append(norm)
        result.append((X,n))
    (X,n),(Y,m) = result
    for a,U in enumerate(sets):
        inc = sum(abs2(X[T]-Y[T]) for T in U)
        r = (1+F(2,b+1)/h)**a
        ck('difference', inc <= (r-1)**2*min(n[a],m[a]))
        ck('ratio', max(n[a],m[a]) <= r*r*min(n[a],m[a]))

for spec,b,h in (((1,2,3,4),1,F(1,2)),((None,1,3,4),3,F(1,2)),
                 ((None,None,1,3),27,F(1,2)),((0,1,2,7),81,F(1,3)),
                 ((None,)*4,3,F(1,2))):
    fixture(spec,b,h)

for r in (6,18,96,384):
    for offset in range(4):
        u = [F(0)]*offset+[F(1)]
        for i in range(min(5,r//2-offset)):
            u = [x+F(i+1,i+2)*y for x,y in zip(u+[0],[0]+u)]
        u += [F(0)]*max(0,2-len(u))
        for a in sorted({0,1,2,3,4,r//2,r-1,r}):
            compare(a,r,u)
    s = (3**(r.bit_length())+1)//2
    for a in range(1,r+1):
        mixed = sum(comb(r//2,j)*comb(r-2*j,a-2*j)*s**(2*a-2*j)
                    for j in range(a//2+1))
        norm = comb(r,a)*(s*s+1)**a
        base = comb(r,a)*s**(2*a)
        ck('growing-error', 0 <= norm-2*mixed+base <=
           comb(r,a)*((s+2)**a-s**a)**2)
        ck('growing-ratio', base <= norm <= comb(r,a)*(s+2)**(2*a))
        ck('sharp', a*a*comb(r,a) == a*(r-a+1)*comb(r,a-1))
        ck('iterate', prod(j*(r-j+1) for j in range(1,a+1)) ==
           comb(r,a)*factorial(a)**2)

print(' '.join(f'{k}={v}' for k,v in counts.items()))
print(sum(counts.values()), 'independent exact checks passed')
```

```text
symplectic=2 circle=10 charge=10 det=70 positive=10 interpolation=30 ordinary=70 mixed=70 error=70 vacuum=28 comparison=168 difference=35 ratio=35 null=42 growing-error=504 growing-ratio=504 sharp=504 iterate=504
2666 independent exact checks passed
```

These are separate finite diagnostics. No physical gauge simulation, formal verification, external human refereeing, milestone or score change is claimed.

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, under Li Botao.
