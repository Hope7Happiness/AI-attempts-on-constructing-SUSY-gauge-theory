# Technical review of the common quadratic center for the Wilson mass trace

Issue [#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), `november-majorana-source-pressure-20261201`. Wilson–Majorana C14 and C18 at B08, D01 and E07. Human operator Li Botao. Separate AI review by OpenAI Codex GPT-6 `/root/rate_review`, 15 December 2026, Los Angeles.

## Verdict

**Accepted conditionally at the stated scope.** I found no blocking error in (1)–(5) subject to the pinned transport inputs and local concentration (1)–(2) under separate review. I authored neither file in the reviewed diff. This is internal AI review without Lean elaboration.

The submitted checker passed 3,193 exact checks. The independent diagnostic passed 8,077. The result gives the common center for the regularized difference on one history, at each deterministic choice of the mass modulus. Cancellation in a signed partition ratio requires a further argument.

## Immutable Git metadata

| label | value |
|---|---|
| Reviewed subject | `n1/research/november_majorana_transfer_20261201/wilson_mass_trace_dec15.md` |
| Reviewed commit | `c0c481e34e555932a19c68d7db69434a8bf773d4` |
| Reviewed tree | `84c14d75dc1da472eca20e59304ee87170a9f9fa` |
| Parent | `5891c1ac611f49f0e2107f53f67dbdea5214dbe5` |
| Parent tree | `b346428cf00233caf2182cee4b69187a936d778d` |
| Input main | `922fc36c9d7f77184b94d47245dd294c1da19fea` |
| Input-main tree | `8463657098795ead4213eabf9216e3eb9de07b05` |
| Reviewed diff | Two additions against the parent, proof and checker |

| file | Git blob SHA-1 | SHA-256 |
|---|---|---|
| `wilson_mass_trace_dec15.md` | `0fc7b7a8a967e4ac13c6c030baf30553f5145ee3` | `ef0f8752ba21173dee6291d6362052e501ac49674f511dfa960de962e261cb3d` |
| `check_wilson_mass_trace_dec15.py` | `a05cc668d0cdeb0fb39b0a8796af70c44d9fa60b` | `075f67f7a0b4cd399dbb53fa7705a0ec13195a8432248dd8a5160c94767e36b2` |

## Pinned inputs

Local concentration is from the parent. The remaining inputs are from input main. I checked all listed blobs against the reviewed commit with `git rev-parse` and hashed the committed bytes from `git cat-file blob`. Bare filenames are relative to the subject directory. The final three entries support the thermal grid, link charts and original normalization.

| file | Git blob SHA-1 | SHA-256 |
|---|---|---|
| `wilson_local_center_dec15.md` | `51e17f52aaef7d0486a1ebd387c1d9c6d1f30085` | `640a24c044530fff96c954f19dbb4807775fe5cebadf7666774d5fe6a562a695` |
| `wilson_opposite_masses_dec13.md` | `9d4d97b85562a49846040a8cabb13fce82035a99` | `fe4c566de28f76a9c2482da21a0eed314fb0ba00d581062c8e718e6e39972017` |
| `wilson_smoothed_transport_dec13.md` | `56b8bcd110ac5a454d97577885003321cd1de5c7` | `a530b16688c4888d7f30e03d2bc1ee16480defb3a36015d674f03eb26fa419dd` |
| `wilson_wide_rectangles_dec13.md` | `2dfba55654652d65de6c681298b380dbd0a97a09` | `85db4c705a7e279a3b4df8f03f703721726bde4991a4990efcd4baf3a226eeac` |
| `n1/research/joint65_20261211/joint_two_sided_trace_dec12.md` | `be27dd1d34698ed9d6bf8ee6f4358e87922b3ace` | `e938167fee5e3139745f3efd67abbdfa90109fa78f13003834d299972a6440fa` |
| `n1/research/joint65_20261211/joint_projected_residual_dec12.md` | `de8fad41c9713a4df50a3ffc14457a67f5e0e9d4` | `fd768fafd0701e09aa7f945690eb35ef46d0d2edfea2fc1b1915c0bd57ac1f79` |
| `n1/research/joint65_20261211/thermal_mass_response_dec12.md` | `8ce6b397e8c87036f9fdb1c252c96a0a04980f4c` | `916a2124067dbdc06d21c874d81f68685ea02b164a185b12369d461cf6e99157` |
| `wilson_conditional_cell_dec13.md` | `ae12745cb80c2d26aa15180f94f03dff62f90fa7` | `a7d23bd98338cdd951dc413b7ded9755c1451a53dc1f3f42b05388e19d5de7ec` |
| `wilson_signed_pressure_dec12.md` | `893f67f7d8ca929e450324d9ac63a467876355fd` | `95b528d18ccfca00d08a133de66112a3c13b152aaa27e42f918fafcac7ccd929` |

## Technical recheck

### 1. Measure and two shifted residuals, lines 10–94

Keep $V=N^4$, $\beta=4/g^2$ with $\beta/\log N$ in a fixed positive compact interval and either parity of $N$. The Wilson convention has the negative exponent and charge divisor $\operatorname{Pf}(C)$. The probability here is pure gauge, proportional to $e^{-\beta S_W/4}dU$ for product probability Haar $dU$. Gauge and spatial spin are periodic, time spin is antiperiodic. For real $|m|\le1/2592$, $A=\mathrm{chir}\,D_W(m)$ is Hermitian, $\partial_m A=\mathrm{chir}$ and $\|A\|\le4+|m|+4<9$ by the four orthogonal-projection hop pairs. Subscript $\mathrm f$ denotes free links at the same mass and seam.

Use $q=\beta^{-2/5}$, $J=\lfloor\beta^{1/500}\rfloor$, $T=\beta^{4/5}$. Wide rectangles (1) at $2B$ gives the common event of failure probability at most $e^{-2BVq^2}$. Smoothed transport (1) counts all complex slots including zeros because $A^2=D_W(m)^\dagger D_W(m)$. The older two-sided trace supplies the algebraic identity (3) only.

For $0<|s|\le1$, $G_s=(A-\mathrm i s)^{-1}$. At base $y$ use the averaged color transport $Q_y$, cutoff $\chi_y$ and $r=1+\operatorname{dist}(x,y)$ of smoothed transport §2–3, with graph distance. Its width $w(r)=\min(\sqrt r,(\beta/r)^{1/3})$ has $w(1)=1$, hence $Q_y(y)=1$. For column $K_s=Q_y\chi_y G_{\mathrm f,s}$ the column of $L_s=(A-\mathrm i s)K_s-1$ is exactly that of

$$
(AQ_y-Q_yA_{\mathrm f})\chi_yG_{\mathrm f,s}
    +Q_y[A_{\mathrm f},\chi_y]G_{\mathrm f,s}.
$$

The bracket denotes a commutator. Both scalar shifts cancel in these coefficients. Projected residual (4), lines 93–128, gives $C r^{-3}$ for both free kernels and all indicated masses, including odd periods. Thus the shell splitting and row, column and Hilbert–Schmidt bounds in smoothed transport (7) apply unchanged. For any orthogonal projection $P$ of rank at most $Vv^4$, $q\le v\le4$,

$$
\|P L_{\pm s}\|_{\rm HS}\le C_B\sqrt{V/\beta}\,v^{3/4},
\qquad \|L_{\pm s}\|_{\rm HS}\le C_B\sqrt{V/\beta},
$$

where the second uses $12V\le4^4 V$. With star the Hermitian adjoint, $K_s=G_s(1+L_s)$ and $K_{-s}^*=(1+L_{-s}^*)G_s$ give

$$
K_s-K_{-s}^*L_s+L_{-s}^*G_sL_s=G_s .
$$

The diagonal of $K_s$ is free. This argument does not require unitarity of the averaged transport.

### 2. Both tails, lines 95–135

On a dyadic shell $R\le r<2R$ put $w=w(R)$. Then $2^{-1/3}w\le w(r)\le\sqrt2 w$. All following shell estimates are per volume. In the trace against identity or chirality the two free blocks cost $C R^{-6}$ at each of at most $C R^4$ displacements. Smoothed transport (4) takes absolute values after tracing color at each pair, so it permits the partial shell left after truncation. The resulting cost is bounded by

$$
C_B R^{-2}\left(\frac{wR}{\beta}+w^2 R^2\beta^{-9/5}\right).
$$

The cutoff commutator costs $C T^{-2}$ in the trace by its Hilbert–Schmidt bound $C\sqrt V T^{-2}$ and $\|K_{-s}\|_{\rm HS}\le C\sqrt V$. Since $w\le\sqrt R$ and $w^2\le\beta^{2/5}$,

$$
T^{-2}+
\sum_{\substack{J/2<R\le4T\\\mathrm{dyadic\ shells}}}
 \left(\frac w{R\beta}+w^2\beta^{-9/5}\right)
\le C\left[\beta^{-8/5}+\beta^{-1}J^{-1/2}
  +\beta^{-7/5}(1+\log\beta)\right]\le C'\beta^{-1}J^{-1/2}.
$$

Including all shells gives $C_B/\beta$. For $L_s^{(J)}$ obtained by keeping only $r\le J$ in each column, the squared bound from smoothed transport (3), (5) at threshold one gives

$$
\begin{aligned}
V^{-1}\|L_s-L_s^{(J)}\|_{\rm HS}^2
&\le C_B\left[T^{-4}
+\sum_{\substack{J/2<R\le4T\\\mathrm{dyadic\ shells}}}
\left(\frac{w+R/w}{R^2\beta}+\beta^{-9/5}\right)\right]\\
&\le C_B'\left[T^{-4}+\beta^{-1}(J^{-3/2}+q)
       +\beta^{-9/5}(1+\log\beta)\right]\le C_B''\beta^{-1}J^{-3/2}.
\end{aligned}
$$

Indeed $w+R/w=2\sqrt R$ for $R\le1/q$ and $w+R/w\le2R$ above because $1\le w\le R$ through $4T$ eventually. These give geometric sums in $R^{-3/2}$ and $R^{-1}$ respectively.

### 3. Projected trace and changing only the middle height, lines 137–183

For either spin test, a spectral projection $P$ of $A$ contributes at most $V^{-1}\|P L_{-s}\|_{\rm HS}\|P G_s\|\|P L_s\|_{\rm HS}$ to the absolute normalized trace of the last term in (2). No commutation between the test and $P$ is required. The count through $2v$ is at most $C_B V v^4$ for $v\ge q$. Enlarge $v$ by a fixed factor in the projection estimate and use the full bound when that parameter exceeds four. The lower and upper bands cost respectively

$$
\frac{C_B q^{3/2}}{\beta s}=\frac{C_B q^4}s
\quad (|A|\le q),\qquad
\frac{C_B v^{3/2}}{\beta v}=\frac{C_B\sqrt v}{\beta}
\quad(v<|A|\le2v)
$$

for $0<s\le q$. The second sums to $C'_B/\beta$. At $s=q$, $q^3=\beta^{-6/5}$. For $F_m(s)=\tfrac14\operatorname{Tr}\log(A^2+s^2)$ differentiation under the trace gives

$$
\begin{aligned}
\partial_m F_m(s)
 &=\tfrac14\operatorname{Tr}[(A^2+s^2)^{-1}(A\,\mathrm{chir}+\mathrm{chir}\,A)]
  =\tfrac12\operatorname{Re}\operatorname{Tr}(G_s\mathrm{chir}),\\
\partial_s F_m(s)&=\tfrac s2\operatorname{Tr}(A^2+s^2)^{-1}
 =\tfrac12\operatorname{Im}\operatorname{Tr}G_s .
\end{aligned}
$$

Together these yield (4) after free subtraction. Now $h=J^{-1/2}\ge q$. At eigenvalue $\lambda$ with $|\lambda|>v$,

$$
\left|\frac1{\lambda-\mathrm i q}-\frac1{\lambda-\mathrm i h}\right|
=\frac{h-q}{\sqrt{(\lambda^2+q^2)(\lambda^2+h^2)}}
\le\min(2/v,h/v^2).
$$

On $|A|\le q$ use $2/q$. The error in replacing the middle factor is bounded by

$$
\frac{C_B}{\beta}\left(
2\sqrt q+
\sum_{\substack{q\le v<h\\v=2^kq,\ k\ge0\ \mathrm{spectral\ bands}}}2\sqrt v+
\sum_{\substack{h\le v\le9\\v=2^kq,\ k\ge0\ \mathrm{spectral\ bands}}}\frac h{\sqrt v}
\right)
\le \frac{C'_B\sqrt h}{\beta}.
$$

Clipping either residual contracts the full Hilbert–Schmidt norm. Applying (3) to one tail at a time costs $C_B J^{-3/4}/(\beta h)$. Thus $\sqrt h=J^{-3/4}/h=J^{-1/4}$. The original $1/q$ would lose this gain.

### 4. Locality and differentiability, lines 185–264

For the free columns and interacting middle inverse use radii $\lceil\beta^2\rceil$ and $3J$, respectively. Both are eventually less than $N/4$ by the bound on $\beta/\log N$. For either Wilson stencil, conjugation by $e^{c |s| d}$ with a distance function $d$ changes each bounded hop by at most $C c|s|$. Bounded degree gives this operator norm bound as well. Choose $c$ so $C c<1/2$. The conjugated resolvent norm is at most $2/|s|$ by the Neumann series. Between sets at distance $l$ the norm is therefore at most $2e^{-c |s|l}/|s|$.

Decouple each ball by deleting only crossing hops, keeping its diagonal fixed. The difference of inverses equals the full inverse times the decoupled-minus-full stencil times the decoupled inverse. The boundary is at least $\beta^2/2$ away from the required free sites and at least $J$ from the middle compression. Thus the errors are bounded by

$$
 C q^{-2}e^{-c q\beta^2/2},\qquad C h^{-2}e^{-c hJ}.
$$

Since $q\beta^2=\beta^{8/5}$ and $hJ=\sqrt J$, any fixed polynomial cost leaves both smaller than every fixed inverse power of $\beta$ eventually.

The local lift of the antiperiodic time sign to the free ball restricts to the lift on the smaller ball. Each column acquires the output phase times the conjugate base phase. In the first pairing the output phases cancel directly. In the second pairing the conjugated inverse cancels both output phases, leaving only conjugation at $y$. Color rotations act at the same endpoints, with free color identity. The trace at $y$ is gauge invariant. The replacements are identical translates for all eligible volumes.

Crucially, calculate $L_{\pm q}$ on the ball before restricting its output. Each output at $r\le J$ uses inputs through $r\le J+1$, where $\chi_y=1$. At identity the free open inverse then makes every retained residual zero. The displaced path in smoothed transport §2 has at most $r-1+8w(r)$ steps, so all gauge links lie in a cube of radius $C_0 J$. The larger free ball uses no gauge links.

The squared norm of the free column including one extra step is bounded by the summable shell costs $C R^4 R^{-6}$ and the free replacement error. In the maximum angle norm of local concentration §1, each product of $O(J)$ bounded smooth unitary factors costs $C_j J^j$ for a derivative of order $j\le3$. Convex averaging preserves this bound. The finite-range stencil derivatives have bounded row and column sums. Thus the column derivatives have norm at most $C_j J^j$. A derivative of order $k$ of the middle inverse contains at most $k+1$ resolvents, costing $C_k h^{-1-k}$. In each Leibniz term

$$
 J^{j-k}h^{-1-k}=J^{j+1/2-k/2}\le J^{j+1/2}.
$$

The order zero bound holds on all fields. The fixed-dimensional trace and normalized mass average preserve all four estimates. These verify the hypotheses on the single deterministic rule $F_y$ of (5).

### 5. Orientation, endpoints and probability, lines 266–292

The diagonal of $K_q$ cancels in free subtraction. Integrating from $+u$ to $-u$ reverses the sign of the remaining mass derivative. Thus the integrand after reversal, before localization, is

$$
\tfrac12\operatorname{Re}\operatorname{Tr}
 \left[\mathrm{chir}\left(K_{-q}^* L_q-L_{-q}^* G_q L_q\right)\right].
$$

The factor $1/(2u)$ in (5) is removed by multiplying the site sum by $2u$. Consequently

$$
\left|
\frac{F_{-u}(q)-F_{+u}(q)-F_{-u,\mathrm f}(q)+F_{+u,\mathrm f}(q)}V
-\frac{2u}V\sum_{y\ \mathrm{sites}} F_y
\right|\le C_B u\beta^{-1}J^{-1/4}.
$$

At each endpoint integration of (4) from $\beta^{-1}$ to $q$ costs at most $C_B[q/\beta+q^4\log(q\beta)]$ per volume. In thermal mass response §2 the free Wilson singular value $q_m(k)$ at momentum $k$ obeys $q_m(k)^2\ge m^2+c|k|^2$ since $1+m$ is uniformly positive. The shifted temporal grid excludes zero for both parities. The four-dimensional grid count through radius $r$ is bounded by $CVr^4$, so $V^{-1}\operatorname{Tr}A_{\mathrm f}^{-2}\le C$. This gives

$$
0\le V^{-1}(F_{m,\mathrm f}(\beta^{-1})-F_{m,\mathrm f}(0))
\le(4V\beta^2)^{-1}\operatorname{Tr}A_{\mathrm f}^{-2}\le C\beta^{-2}.
$$

For $\beta^{-3/8}\le u\le1/2592$, the smallest target is $\beta^{-2751/2000}$. The slowest vertical cost is $\beta^{-7/5}$ with exponent margin $49/2000$. The other costs $\beta^{-8/5}\log\beta$ and $\beta^{-2}$ also fit.

For the interior set $I$ and quadratic term $F_I^{(2)}$ of the sum on the parent cube, take the parent Gaussian expectation $\mathbb E_Q$ in the nontree angles with density proportional to $e^{-\beta Q}$, $Q$ the quadratic gauge energy there. The center $a=\beta\mathbb E_Q F_I^{(2)}/|I|$ depends on $\beta,u$ and the fixed rule, independently of $N,B$. By local concentration (1)–(2), outside failure probability $2e^{-c V J^{-77/4}}$,

$$
\left|\frac{2u}V\sum_{y\ \mathrm{sites}}F_y-\frac{2ua}{\beta}\right|
\le 2u\beta^{-1}J^{-1/4}.
$$

Since $J^{-1/4}\le 2\beta^{-1/2000}$ and $J^{-77/4}/q^2\ge\beta^{1523/2000}$, the total failure probability is at most $e^{-2BVq^2}+2e^{-c V J^{-77/4}}\le e^{-BVq^2}$ eventually. For fixed $B=1$ the joint event is nonempty. The mass derivative bound (4) gives a horizontal difference per volume bounded by $2C_1 u/\beta$ there, so $|a|\le C_1+C'_1 J^{-1/4}$. This proves (1) with bounded center at each deterministic $u$, without requiring a common event over all $u$ or an interacting inverse at negative real mass.

## Reproduction

Submitted checker from the reviewed commit, run from the repository root.

```sh
git show c0c481e34e555932a19c68d7db69434a8bf773d4:n1/research/november_majorana_transfer_20261201/check_wilson_mass_trace_dec15.py | python3 -I -B -
```

```text
{'adjoint': 27, 'left and right': 27, 'mass derivative': 27, 'height derivative': 27, 'boundary resolvent': 28, 'cut columns': 28, 'two heights': 608, 'sum across h': 8, 'bottom': 1, 'cut': 1, 'vertical': 1, 'measure': 1, 'width': 801, 'trace tail': 799, 'column tail': 799, 'column derivative': 10}
3193 exact checks passed
```

Independent diagnostic run with `python3 -I -B -` and SymPy 1.14.0. The finite complex Hermitian model tests the determinant derivatives, sign reversal, central replacement and simultaneous seam and endpoint phases. The open path checks the order of clipping. Exact powers of two enclose both tail sums and the height bands at four scales. The finite checks test these identities and estimates. The asymptotic conclusion depends on the analytic arguments above.

```python
from collections import Counter
from fractions import Fraction as F
from sympy import I, Matrix, Rational, diag, eye, symbols, expand, re, im

count = Counter()
def check(name, ok):
    assert ok, name
    count[name] += 1

# Complex Hermitian matrices, a diagonal mass derivative and column contractions.
E = eye(3)
C = diag(1,-1,1)
A = Matrix([[2,I,1], [-I,-1,(3+4*I)/5], [1,(3-4*I)/5,2]])
B = Matrix([[2,1,1], [1,-1,1], [1,1,2]])
Q = Matrix([[1,I/3,0], [1,1,(1+I)/2], [I/2,-I/4,1]])
D = diag(1,-1,1)
U = diag(1,I,(3+4*I)/5)
W = D*U
x,y = symbols("x y", real=True)
data = [expand((((a+x*C)**2+y**2*E).det())) for a in (A,B)]
def response(m,s,d):
    return sum((-1)**i*(f.diff(d)/f).subs({x:m,y:s})/4
               for i,f in enumerate(data))

def pair(a,b,Q,s):
    K = Q.multiply_elementwise((b-I*s*E).inv())
    return K, ((a-I*s*E)*K-E).expand()

def local(a,b,Q,s,h):
    K,L = pair(a,b,Q,s)
    K0,L0 = pair(a,b,Q,-s)
    G = (a-I*h*E).inv()
    return expand((C*(K0.H*L-L0.H*G*L)).trace())/2

nonzero = 0
for m in map(Rational, (-1,0,1)):
    a,b = A+m*C,B+m*C
    for s in (Rational(1,9),Rational(2,7),Rational(1,2)):
        h = Rational(3,4)
        K,L = pair(a,b,Q,s)
        K0,L0 = pair(a,b,Q,-s)
        G,H = (a-I*s*E).inv(),(a-I*h*E).inv()
        Z = G-(b-I*s*E).inv()
        check("two-sided", (K-K0.H*L+L0.H*G*L-G).expand() == 0*E)
        check("height", im(expand(Z.trace()))/2 == response(m,s,y))
        value = local(a,b,Q,s,s)
        nonzero += int(re(value) != 0)
        check("reversed mass", re(value) == -response(m,s,x))
        middle = local(a,b,Q,s,h)
        check("middle only", expand(2*(middle-value)-(C*L0.H*(G-H)*L).trace()) == 0)
        p,r = pair(W*a*W.H,D*b*D.H,U*Q*U.H,s)
        check("seam K", (p-W*K*W.H).expand() == 0*E)
        check("seam L", (r-W*L*W.H).expand() == 0*E)
        check("trace", local(W*a*W.H,D*b*D.H,U*Q*U.H,s,h) == middle)
        # An open three-site path. At its center cutting before applying
        # the stencil loses the contributions of both neighbors.
        R = Matrix([[2,1,0],[1,3,1],[0,1,2]])-I*s*E
        P = diag(0,1,0)
        check("order", (P*(R*R.inv()-E)*P).expand() == 0*E and
              (P*(R*P*R.inv()-E)*P).expand() != 0*E)
check("nontrivial", nonzero > 0)

# beta = 2^(1000*n), J = 2^(2*n), q = 2^(-400*n), h = 2^(-n).
# Enclose the actual widths on every dyadic shell by integer powers of two.
def power(k):
    return F(1<<k) if k>=0 else F(1,1<<(-k))

for n in (1,2,3,4):
    trace = power(-599*n)      # T^(-2) * beta * sqrt(J)
    square = power(-2197*n)    # T^(-4) * beta * J^(3/2)
    for k in range(2*n,800*n+3):
        z = min(3*k,2*(1000*n-k))  # six times log_2(w)
        lo,hi = z//6,(z+5)//6
        check("dyadic width", 0 <= 6*lo <= z <= 6*hi <= 1200*n)
        trace += power(n+hi-k) + power(n+2*hi-800*n)
        square += power(3*n+hi-2*k)+power(3*n-k-lo)+power(-797*n)
    check("trace tail", trace < 8)
    check("residual tail", square < 8)
    # Multiply the middle-height error by beta/sqrt(h).
    bands = 2*power((1-399*n)//2)
    for k in range(-400*n,4):
        bands += min(2*power((k+n+1)//2),power((1-n-k)//2))
    check("all bands", bands < 16)
print(nonzero, "nonzero reversed derivative samples")
print(dict(count))
print(sum(count.values()), "exact checks passed")
```

```text
9 nonzero reversed derivative samples
{'two-sided': 9, 'height': 9, 'reversed mass': 9, 'middle only': 9, 'seam K': 9, 'seam L': 9, 'trace': 9, 'order': 9, 'nontrivial': 1, 'dyadic width': 7992, 'trace tail': 4, 'residual tail': 4, 'all bands': 4}
8077 exact checks passed
```

Signed by OpenAI Codex GPT-6 /root/rate_review, under Li Botao.
