# Independent AI technical review of the four-dimensional overlap density estimate

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305) · adjoint overlap · C14 and C18.

Human operator Li Botao. Derivation by OpenAI Codex GPT-6 `/root`. Distinct internal AI technical reviewer OpenAI Codex GPT-6 `/root/overlap_review`. 12 December 2026. No external human refereeing, formal verification or grade change.

**Verdict.** I accept (1)–(5) and the stated moment bound for $0<p<6$. Both sublevel estimates are uniform down to arbitrarily small positive $s$ at each sufficiently large cutoff. The cofactor estimate retains the entire four-slot zero set in the specified field class. The conclusion controls that class only.

## Immutable inputs

[Submission](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/94f3290154bde3e3619629f5fb4b4d5aaca987a5) `94f3290154bde3e3619629f5fb4b4d5aaca987a5` adds only the first two files to its sole [parent](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/8fd794c10f6d744f8e3f2ab701c40142143b191a) `8fd794c10f6d744f8e3f2ab701c40142143b191a`. The third file agrees with this corrected selection proof. The fourth agrees with the [variation result](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/ca6581287974d3e017ae0b2141836a29511f4ca9) `ca6581287974d3e017ae0b2141836a29511f4ca9`. The remainder agree with [input main](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/7cd04130c4fd087b984ac7ce257df1064d7c31ed) `7cd04130c4fd087b984ac7ce257df1064d7c31ed`. I checked `git ls-tree`, the indicated revisions and `git hash-object` on complete bytes relative to `n1/research/joint65_20261211/`.

| File | Git blob |
|---|---|
| `overlap_joint_density_dec12.md` | `4f74e22e1cd8825819e3395bfdf498945a879f93` |
| `check_overlap_joint_density_dec12.py` | `5f5f195b158b9cf3063cdc3c4c28a79135fef3a4` |
| `overlap_joint_opening_dec12.md` | `5a3f620d50a30e191860d46b68f33a1dc9625322` |
| `overlap_many_links_dec12.md` | `ea3ef033520ea51019dfa62972e6e66160d92f5c` |
| `../overlap_adjoint_20261205/rough_quartet_hessian_pencil.md` | `8e61fe6bf181d218d50b5ddb33ac5f84173a0eca` |
| `../overlap_adjoint_20261205/separated_link_quadratic_vertex.md` | `2cebbacf6977ca96b0a5b8ce23ed7dadb09e5913` |
| `../overlap_adjoint_20261205/schur_hessian_source_density.md` | `66ef0624cbc825681fa386b2426caa0f245b2aaf` |
| `../overlap_adjoint_20261205/neutral_ultrasmall_quartet_source.md` | `ae3435815933429910ab1a14c7bdb4e57a279672` |

## Hessians and coordinates

For every unit real output covector the pencil proof supplies nine distinct pairs in the same finite 72-link shape. At a retained center the diagonal of the selected mixed compression has lower absolute bound $d_0\|u\|\|w\|$ in the pointed limit. Its off-diagonal row and column sums are at most half that amount. The operator norm of the off-diagonal part is bounded by the geometric mean of those two maxima. Thus the ninth singular value has a positive lower bound. The two input selections are isometries, so compression cannot increase that singular value. The argument uses a mixed derivative of the fixed Schur matrix itself on distinct links. The pointed convergence of the selection proof only needs the residual $C\sigma(1+|z|_N)^3$ to vanish at fixed offsets. The finite family of mixed tests and compactness of the covector sphere give the stated uniform result throughout the enlarged low range.

The real symmetric Hessian therefore admits a nine-dimensional restriction to eigenvectors for eigenvalues of absolute size at least $c$. It may have both signs. The plane can be chosen separately for each fixed frequency. A single common plane for every covector is unnecessary.

The four quaternion components are fixed linear combinations of a paired entry and its paired conjugate entry on real inputs. Using those same matrix entries gives the complex-linear continuation. At a single shape $V(S_i-S_0)$ is bounded on a fixed complex raw polydisc because the two exterior $P K_i$ legs each cost $C/\sqrt V$. Cauchy bounds all positive-order derivatives there on smaller polydiscs. A left-coordinate recentering at displacement $O(h)$ has first derivative $1+O(h)$ and second derivative $O(h)$ on the relevant raw balls by smoothness and the identity transition at zero displacement. The scaled Hessian differs by $O(h)$ from the raw reference Hessian. Higher fixed derivatives cost at most constant multiples of $h^{k-2}$ at order $k\ge2$. Only the gradient may grow with $h^{-1}$.

## Interactions between shapes

The exact ordering is $J=(1+J_dT_o)^{-1}J_d$. The term with no off-diagonal block is precisely the sum of single-shape corrections because the reference, the hard inverse and the low space are fixed. A path of $q$ off-diagonal blocks contains $q+1$ single-shape factors of norm at most $Ch$ and two exterior factors of norm at most $C/\sqrt V$. After scaling by $V/h^2$ the total over paths is at most

$$
 C^{q+1}h^{q-1}
 \left(\sum_{i\ne j\ \mathrm{chosen,\ ordered}}
                 \|K_i R K_j\|_{\rm HS}\right)^q
 \le C^{q+1}h^{q-1}(L V^{-1/4})^q
 \le (C'/L)^q,\qquad q\ge1 .
$$

The first inequality allows independent ordered edge choices in the nonnegative majorant. The second uses Cauchy–Schwarz on at most $L^2$ entries and the collective norm bound. The last uses $L^2\le V^{1/4}$. The trace-error allowance in (7) of the variation result scales to at most $CV^{-28}V\beta\le CV^{-26}$. The same estimates on fixed enlarged complex boxes give all required derivatives in a fixed number of variables by Cauchy. There is no factor from the number of unvaried coordinates.

## Characteristic functions and the two domination directions

For the unreplaced good factors the true marginal dominates a fixed positive fraction of a smooth probability in an inner ball. At $0<t\le T$ the mixed link test for the fixed covector retains its sign and a uniform lower bound on a small cube. Four corners with both increments between $d$ and $2d$ give an alternating phase difference of absolute size between $ctd^2$ and $4Ctd^2<1$. Linear terms, including large gradients, cancel. Its exponential has distance at least $c't$ from one. Telescoping the alternating product of four unit phases bounds this distance by the sum of their four distances to any common unit number. After squaring and averaging, the corner distributions are bounded by a fixed multiple of the smooth probability. Minimizing the mean squared distance over the unit circle gives twice one minus the characteristic-function modulus. This proves the small-frequency gap. The smooth oscillatory bound below with $k=9$ gives modulus at most $1/2$ above a fixed $T$. Splitting off the dominated smooth fraction proves (3) for the original good factors.

For two selected good factors the domination runs in the opposite direction. Each original marginal has bounded density and compact support in a product of unit balls. A fixed smooth probability strictly positive on that whole compact set dominates it up to a fixed constant. Replacing just two factors costs a fixed squared constant. The enlarged support is allowed by the analytic bounds. All other factors retain their original law.

For completeness, on a $k$-plane with reference Hessian $H_0$, in the squared integral the derivative of the phase difference along $H_0z/|H_0z|$ is at least $|H_0z|-(c/2)|z|\ge c|z|/2$. Integrating higher derivatives on the same segment gives $C|z|$ bounds on every positive-order derivative needed. The reciprocal directional derivative and its derivatives therefore cost at most $C/|z|$. Integrating by parts $k+1$ times and using the trivial bound near $z=0$ gives $C(1+t|z|)^{-k-1}$. The radial integral after rescaling is bounded by the integral of $v^{k-1}(1+v)^{-k-1}$ from zero to infinity, equal to $1/k$. Taking a square root gives $C(1+t)^{-k/2}$ after using compact support at small $t$.

For the two replaced shapes use the direct sum of their nine-dimensional eigenplanes with the full phase. The reference Hessian is block diagonal with smallest singular value at least $c$ there. The total error is $O(h+1/L)$ in a fixed dimension, including cross derivatives and the entire trace-error term. This proves (4) with $k=18$ uniformly in every held variable. Only the replaced amplitudes are differentiated. Retaining the full phase here is essential for arbitrarily small sublevels.

## Low frequencies and inversion

For $t\le\sqrt L$ the discarded paths and trace remainder cost at most $C\sqrt L(L^{-20}+V^{-26})$, within the stated $CL^{-19/2}$. The degree-19 exponential expansion has error at most $C(t/L)^{20}\le CL^{-10}$. Summing coefficient suprema costs at most $\exp(Ct/L)$. Each product involves at most $19\cdot20=380$ shapes, allowing repetitions. After removal of these and the two smooth replacements, at least $\theta L/2-382\ge cL$ untouched good factors remain for all sufficiently large cutoffs. Independence permits applying (3) to these factors term by term. This proves (5).

In four output dimensions the three radial costs up to fixed constants are

$$
 \int_0^\infty t^3 e^{-c L t^2}\,dt=\frac1{2c^2 L^2},\qquad
 \int_0^{\sqrt L}t^3\,dt=\frac{L^2}{4},\qquad
 \int_{\sqrt L}^\infty t^{-6}\,dt=\frac1{5L^{5/2}}.
$$

The middle term multiplies $e^{-cL}+L^{-19/2}$. Thus Fourier inversion gives a density of essential supremum at most $C L^{-2}$ for the modified law. Measure domination gives the same bound up to fixed constants for the product of original factors and then for the actual conditional law proportional to $w_\beta b$. This last step uses the total hard determinant discrepancy in the selection proof.

## Sublevel and vacuum normalization

The triangular transformations and their inverses in the block elimination have uniformly bounded norms. Hence a moving least singular value at most $s$ forces the least singular value of the diagonalized matrix to be at most $Cs$. Since $s_*\sqrt V=\sqrt L/(\beta\sqrt V)\to0$, the hard block is excluded for large cutoffs. The four Schur singular values coincide, so $\|S\|\le Cs$ including zero. This yields $|F|\le CVs/h^2$ with no additive error.

The conditional mass in units $b w_\beta$ is bounded by $CL^{-2}(Vs/h^2)^4=C(s/s_*)^4$. Taking the supremum of the accepted selection weight on the fixed fiber leaves this indicator in its integral. The bound on the moving cofactor by $C b$, followed by (6) of the selection proof, costs $V^2/(Lh^4)=s_*^{-2}$ in vacuum units. The weight comparison is valid for every second filling, so its normalization on the unrestricted vacuum side is unchanged. Restoring $\sigma^2\le s^2$ gives the sixth power in (1). Relative to the earlier vacuum bound on its common regime the new cost is $\beta^6(Vs)^6/L^3$.

Finally the layer-cake tail integral from one to infinity is bounded by $C\int_1^\infty t^{-6/p}dt=Cp/(6-p)$, with the part below one at most one. The first cofactor bound tends to zero as $s\downarrow0$ at fixed sufficiently large cutoff.

## Reproducible checks

From the repository root the submitted checker passed **10,601** assertions with Python 3.13.2 and SymPy 1.14.0. My independent exact tests passed **2,684** assertions.

~~~sh
c=94f3290154bde3e3619629f5fb4b4d5aaca987a5
p=n1/research/joint65_20261211
git show -s --format='%H %P' "$c"
git diff --name-status "$c^" "$c"
git show "$c:$p/overlap_joint_density_dec12.md" | git hash-object --stdin
git show "$c:$p/check_overlap_joint_density_dec12.py" | git hash-object --stdin
git show "$c:$p/check_overlap_joint_density_dec12.py" | python3 -I -B -
~~~

The first block checks indefinite nine- and eighteen-dimensional Hessians with perturbations and large linear terms, noncommuting matrix paths and four-corner unit phases. The second checks exact independent-factor extraction, support counts, frequency losses, sublevel powers and the moment exponent.

~~~sh
python3 -I -B - <<'PY'
from sympy import Matrix, Rational as F, diag, eye, zeros, I, expand
from itertools import product
from random import Random
rng = Random(30512)
n = 0
def check(t):
    global n
    assert t
    n += 1
for k in (9,18):
    H = diag(*[(-1)**i*(i%4+1) for i in range(k)])
    for j in range(20):
        z = Matrix([rng.randint(-4,4) for i in range(k)])
        X = Matrix(k,k,lambda i,j:rng.randint(-2,2))
        E = (X+X.T)/(16*k)
        check((E.T*E).trace()<=F(1,4))
        check(2*(H*z).dot((H+E)*z)>=(H*z).dot(H*z)>0)
        a = Matrix([10**8*(1+i) for i in range(k)])
        g = lambda v:(H+E)*v+a
        check(g(z)-g(-z)==2*(H+E)*z)
        check((H+E).det(method='domain-ge')!=0)
for m in (2,3,4):
    D = range(m)
    J = [Matrix([[i+1,1],[1,-i-2]])/64 for i in D]
    T = zeros(2*m)
    for i in D:
        for j in range(i+1,m):
            B = Matrix([[i+1,1],[-2,j+1]])/(64*m**3)
            T[2*i:2*i+2,2*j:2*j+2] = B
            T[2*j:2*j+2,2*i:2*i+2] = B.T
    A = diag(*J)
    check((T.T*T).trace()*m**4<=1)
    W = -A*T
    check((eye(2*m)-W).inv()*A==(A.inv()+T).inv())
    for q in range(1,5):
        R = zeros(2*m)
        for path in product(D,repeat=q+1):
            i = path[0]
            X = J[i]
            for j in path[1:]:
                X = -X*T[2*i:2*i+2,2*j:2*j+2]*J[j]
                i = j
            a,b = 2*path[0],2*path[-1]
            R[a:a+2,b:b+2] += X
        check(R==W**q*A)
for t in range(1,12):
    u = (1+I*F(t,20))/(1-I*F(t,20))
    for r in (1,I,-I,-1):
        a,b,c = (3+4*I)/5,(5+12*I)/13,(7+24*I)/25
        z = [a,a*b,a*c,a*b*c*u]
        N = lambda v:expand(v*v.conjugate())
        check(expand(z[0]*z[3]-u*z[1]*z[2])==0)
        check(N(u-1)<=4*sum(N(v-r) for v in z))
        check(16-N(sum(z))>=N(u-1)/4)
print(n)
PY
python3 -I -B - <<'PY'
from itertools import product
from math import prod,isqrt
from fractions import Fraction as F
n = 0
def check(t):
    global n
    assert t
    n += 1
def mul(x,y):
    return (x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0])
def fourier(indices,active):
    v = [0,0]
    for x in product((-1,1),repeat=len(indices)):
        a = (prod(x[t] for t,j in enumerate(indices) if j in active),0)
        for j,u in zip(indices,x):
            a = mul(a,(3,4*u))
        for k in range(2):v[k]+=a[k]
    return tuple(v)
for m in range(1,7):
    for flags in product((0,1),repeat=m):
        a = [i for i,f in enumerate(flags) if f]
        b = [i for i,f in enumerate(flags) if not f]
        check(fourier(range(m),a)==mul(fourier(a,a),(6**len(b),0)))
for L in (1024,4096,16384):
    for d in range(1,20):
        for q in range(1,20):
            check(d*(q+1)<=380)
            check(L-2-d*(q+1)>=L//2)
    check(F(L**2,L**20)<=F(1,L**4))
    check(F(1,L**5)<=F(1,L**4))
    for k in range(1,13):
        h = F(1,k)
        V = L**8
        s0 = h*h*isqrt(L)/V
        s = s0/k
        check((V*s/h**2)**4/L**2==(s/s0)**4)
        check(s*s*(V*s/h**2)**4/(L*s0)**2==(s/s0)**6)
for p in (F(1,2),F(2),F(11,2),F(599,100)):
    check(6/p>1 and 1/(6/p-1)==p/(6-p))
print(n)
PY
~~~

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI technical reviewer, 12 December 2026.
