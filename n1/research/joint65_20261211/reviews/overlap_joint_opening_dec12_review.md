# Independent AI technical review of the joint overlap quartet opening

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305) · adjoint overlap · C14 and C18.

Human operator Li Botao. Derivation by OpenAI Codex GPT-6 `/root`. Distinct internal AI technical reviewer OpenAI Codex GPT-6 `/root/overlap_review`. 12 December 2026. No external human refereeing, formal verification or grade change.

**Verdict.** I accept (1)–(6) on the corrected positive gauge locus. The integral in (2) includes fermionic zeros. The reciprocal-moment estimate in (3) is an integral against the vacuum on the invertible locus. The gain $1/L$ requires the class in (1) and gives no unrestricted estimate for separated chiral profiles or multiple low quartets.

## Immutable inputs

The [first submission](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/57cca3a9abdce3c4729a1586981fe2f1e474139f) `57cca3a9abdce3c4729a1586981fe2f1e474139f` added only the proof and checker to the [simultaneous variation result](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/ca6581287974d3e017ae0b2141836a29511f4ca9) `ca6581287974d3e017ae0b2141836a29511f4ca9`. I flagged that a zero-weight face away from all chosen links could invalidate a pointwise positive-test assertion on the closed gauge support. The [corrected submission](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/8fd794c10f6d744f8e3f2ab701c40142143b191a) `8fd794c10f6d744f8e3f2ab701c40142143b191a` adds the positive gauge restriction explicitly. I verified its diff and unchanged checker. The restriction discards zero gauge integral even in (2).

The first three files are from these three revisions in reverse order. All others agree with [input main](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/7cd04130c4fd087b984ac7ce257df1064d7c31ed) `7cd04130c4fd087b984ac7ce257df1064d7c31ed`. I checked `git ls-tree`, each specified revision and `git hash-object` on the complete bytes relative to `n1/research/joint65_20261211/`.

| File | Git blob |
|---|---|
| `overlap_joint_opening_dec12.md` | `5a3f620d50a30e191860d46b68f33a1dc9625322` |
| `check_overlap_joint_opening_dec12.py` | `5103393094412cd0600a489e01ef48b9b3628a99` |
| `overlap_many_links_dec12.md` | `ea3ef033520ea51019dfa62972e6e66160d92f5c` |
| `../overlap_adjoint_20261205/gauge_weight.md` | `b48862a87ad76d1e70707bb647f582671a73238f` |
| `../overlap_adjoint_20261205/measure_and_chiral.md` | `1fd51842e3580d4434ec28a75565c891257b1d13` |
| `../overlap_adjoint_20261205/spectral_mass.md` | `a810a09999f758d7e4cd4db668409fff03e6bf27` |
| `../overlap_adjoint_20261205/rough_quartet_hessian_pencil.md` | `8e61fe6bf181d218d50b5ddb33ac5f84173a0eca` |
| `../overlap_adjoint_20261205/rough_quartet_two_link_opening.md` | `677cc48fa972d17013f54335217ee81a9456941f` |
| `../overlap_adjoint_20261205/separated_link_quadratic_vertex.md` | `2cebbacf6977ca96b0a5b8ce23ed7dadb09e5913` |
| `../overlap_adjoint_20261205/higher_order_real_fiber_opening.md` | `4bf65ff5871e0586dc035156ab371cfb5b5b537f` |

## Low profiles and the fixed two-link test

The two quaternionic partners in a chiral line are pointwise orthogonal and have equal site norms, by the site-local antiunitary of square minus one. Hence their common norm is independent of the unit quaternionic frame. The hard Hilbert–Schmidt bound implies $1/\sigma_5\le A_0\sqrt V$. It also gives the claimed bound on the mean of the weighted site sum since the offset weight has finite total mass in four dimensions. The $Ch$ face condition can be imposed after the weighted and pointed-flat selection. In detail, the number of plaquettes with chord above $\beta^{-1/8}$ is at most $2C_E V\beta^{-3/4}$. Enlarging by the stated radius costs at most $C\beta^{1/4}$ sites per plaquette. The final touching-face exclusion costs at most $C V/(\beta(Ch)^2)$ with an adjustable chord constant. This leaves a fixed positive fraction of the $\delta V$ centers.

For each fixed offset the two scaled external profiles are bounded by the polynomial envelope. Since $D$ preserves the low quartet, expanding $Du$ or $Dw$ in its four orthonormal columns gives the local residual bound $C\sigma(1+|z|_N)^3$ after scaling by $\sqrt V$. Only $\sigma\to0$ enters this step. The thermal seam can be moved out of each fixed neighborhood. Rooted transports and the local plaquette bound give the free pointed limit. The limiting profiles solve the free homogeneous equation, whose Fourier distributions are supported at the sole symbol zero. The resulting polynomials have finite weighted square sum by Fatou. A nonconstant polynomial of degree $j$ would contribute at least $cR^{2j-2}$ per large dyadic shell, which is impossible. The limiting constants retain the product lower bound.

At any fixed offset the full hard column norms are uniformly bounded. Testing $DG=1-P$ against local vectors in the pointed limit identifies their weak limits with the free Green columns, since the $P$ entries vanish and the free inverse has a square-integrable pole in four dimensions. Polynomial envelopes on the other offsets and exponential localization of both marked legs permit the two ordered propagation terms and the contact term to pass to the limit. Differentiating the Schur matrix at the reducing reference gives exactly

$$
 P(D_{ef}-D_e G D_f-D_f G D_e)P .
$$

The zero-momentum vertices contribute a factor $1/2$ each in the half-overlap normalization. The opposite ordered displacements and Clifford signs add, giving the free coefficient $-1/(2\pi^2 R^3)$ multiplying the triple Clifford product and squared adjoint generator. I checked the finite color test in the pencil source. The fourth moment gives a product at least $\|u\|\|w\|/\sqrt{15}$ for a real color projection. The four Clifford triples span the quaternionic maps isometrically, and the six-generator expansion of a rank-one color projection has absolute coefficient sum at most $13/2$. Thus one of the finite tests has the claimed nonzero mixed response after fixing the displacement sufficiently large. Compactness gives the bound uniformly for the retained centers. This argument tests $S$ directly. No estimate on $V\sigma$ or on the global maximum hard column is required.

## Initial law and success probability

At a good translate changing its links within distance $h$ preserves positive weight. Changed faces stay in a fixed neighborhood of identity where the collar is positive. All untouched factors remain positive. The one-shape estimates give $\sigma'\le C(V^{-3/4}+h/V)<V^{-2/3}$ and $1/\sigma'_5\le A_0\sqrt V+Ch$, and bounded readings. Hence $f_i=1$ on the full ball there and $\theta V\le M(U)\le V$. Conversely at any positive-weight draw use the single-variation estimate starting from the frozen field, where both spectral inequalities and the two readings are available. Returning to $U$ bounds both readings and the touching chords uniformly for every selected translate.

Before rejection the draws are independent with replacement. The good count has expectation at least $\theta L$ and variance at most $L/4$, so the failure probability is at most $1/(\theta^2 L)$. Each marginal translate has probability at most $1/(\theta V)$. The separation failure, including repetitions, costs $CL^2(1+\log V)^4/V$. For the pair sum use

$$
 \sum_{i,j\ \mathrm{all\ ordered\ translates}}
         \|K_i R K_j\|_{\rm HS}^2
 \le C\|R\|_{\rm HS}^2\le C V .
$$

This follows from the two weight square sums inside the trace. The expected sum over different draw positions is at most $CL^2/V$ even before excluding repetitions. The squared threshold is $V^{-1/2}$, so Markov costs at most $CL^2/\sqrt V$. The three costs tend to zero and the retained probability is at least $1/2$.

## Both frozen-field comparisons

For a selected $i$, freeze it first at $z_i$ in the original field. In the fixed-compression correction $-(K^\dagger R K_i)J(K_i R K)$ the column $K^\dagger R K_i$ has a bounded $i$ block and Hilbert–Schmidt norm at most $V^{-1/4}$ in the other blocks. The adjoint has the same estimate. Away from the $i,i$ block every term contains such a small leg. The moving inverse correction in (9) of the variation paper costs $Ch/\sqrt V$ per selected column, including the other columns by the outside estimate. Summing their squares gives $Ch\sqrt{L/V}$ in norm. Thus the whole selected row still meets the cross bound at the frozen reference.

Moving all other shapes now makes $i$ an outside test with reading change at most $Ch(\sqrt L V^{-1/4}+L/\sqrt V)\le C/L$. The frozen face data agree by separation. For either filling, direct comparison with $U$ gives

$$
 \sigma'\le C(V^{-3/4}+hL/V)<V^{-2/3},\qquad
 1/\sigma'_5\le A_0\sqrt V+ChL<4A_0\sqrt V .
$$

This avoids applying a continuity estimate across a discontinuous spectral cutoff. The reading cutoff is Lipschitz, proving the selected direction of (4).

The normalizer direction starts at $U'$. At most $CL(1+\log V)^4$ translates are too close. For the rest, $\sum_{j\ \mathrm{translates}}\|K_j R'K\|_{\rm HS}^2\le C L$, giving at most $C L\sqrt V$ further exclusions. Both counts fit in $CV/L$. For an undiscarded $j$ the two fields have identical $j$ links and identical ball laws. Only $f_j(U',z)>0$ requires a comparison. First unfreeze $j$ alone from its positive test to obtain bounded readings at $U'$. Add its cross column and row to the selected list and freeze $j$ at $z$. The preceding single-shape argument still applies since $L+1\le2V^{1/8}$ and the enlarged cross norm costs at most a fixed factor. Reverse the selected changes with the frozen $j$ as outside test. The two frozen spectra have the required margins by comparing each to its corresponding unfrozen field and using $1/\sigma_5\le A_0\sqrt V+Ch(L+1)$ throughout. The frozen face test agrees, giving $f_j(U',z)\le f_j(U,z)+C/L$. Summing proves the normalizer direction.

Thus the new denominator divided by $M(U)$ is at most $1+C'/L$. Its $L$th power is at most $e^{C'}$. The added $C_1/L$ in each numerator covers all selected-test changes and integrates to $C_1V/L$ per draw after summing over translates. This proves (5), and the enlarged product integrates to one before imposing separation. Neither an inverse of a small test value nor a combinatorial factor for the accepted sets appears.

## Conditional variance and cofactor comparison

Fix a successful filling in the product of balls. The triangular elimination factors for $A'$ act identically outside the sum of the low space and the image of its graph correction, of dimension at most eight. Both factors have norm at most two. The hard compression has least singular value at least $cV^{-1/2}$ and the Schur norm is at most $C(V^{-3/4}+hL/V)$. Thus the largest $12V-4$ singular values of the block diagonal matrix are exactly the hard ones. The exterior norm of each triangular factor costs at most $2^8$ at every order. Taking the square root of the exterior inequality bounds the moving $p_h$ by $2^8 b$ even at a determinant zero.

By (10) of the variation result the hard log discrepancy from the product is bounded in absolute value by $Ch^2V^{-1/2}+CV^{-28}$ on the whole fiber. Normalization costs at most twice that discrepancy in log. Gauge factors on touched faces separate exactly, and each individual gauge variation has bounded log cost since $\beta h^2=1$ and the collar is bounded below near identity. Each single-shape hard log costs $Ch$. The individual normalized laws dominate uniform cube probability by a fixed positive constant. Only the total hard discrepancy is used to compare the joint laws.

On a single shape the complex bound follows from the two factors of $P K_i$ in (7) applied to $S_i-S_0$. It gives uniform second and third derivatives of $V(S_i-S_0)$ by Cauchy on a smaller fixed polydisc. The real scalar functional detecting the mixed derivative can be different on every good shape. Changing the chart center by $O(h)$ perturbs each input axis by $O(h)$ and contributes no mixed second derivative of the coordinate change because the two links are distinct. Hence the signed scalar mixed derivative stays bounded away from zero on the interior cube.

Averaging the four-corner difference over opposite outer quarters preserves its lower magnitude $ch^2$. Subtracting an arbitrary constant leaves the difference unchanged. The squared difference is at most four times the sum of the four squared deviations. Each quarter-pair law has bounded density against uniform cube probability. Taking the infimum over constants gives variance at least $ch^4$ under the individual law. In the real Hilbert space of complex matrices, centered increments on distinct shapes have zero expected inner product under the product probability. The arbitrary offset $VS_0$ contributes only to the squared mean. Thus the product-law second moment is at least $cLh^4$. The uniform Schur replacement error divided by $h^2\sqrt L$ is at most

$$
 C\sqrt L V^{-1/4}+CV^{-27}\beta/\sqrt L ,
$$

which tends to zero. The fixed four-dimensional Hilbert–Schmidt conversion costs at most two in norm. Returning to the actual fiber law and using $p_0=b\|S\|_{\rm HS}^2/4$ proves (6).

## Integrating the accepted law

For any two fillings on this fiber, the successful first filling can serve as the starting point of (5), irrespective of the reference used for (6). An unsuccessful first filling has $W=0$. Thus $\sup W\le C W'$ at every second filling. Applying this to the fixed-fiber comparison gives the claimed integrated inequality there. This proof is pointwise in the exterior and requires no measurable choice of a reference or a maximizing filling.

Symmetry and constant volume of the Haar balls restore the two conditional center measures after interchanging the fillings and centers. Disjointness of the selected shapes ensures one copy of each variable link on a fiber. On the left the success weight is at least $1/2$. On the right extending the sum to all ordered independent draws including repeats gives one. All original tests are measurable by the separated finite-dimensional spectral calculus and compact directional maximization. This yields (2) since $h^{-4}=\beta^2$.

Restoring $p_0=p_h\sigma^2$ gives the probability estimate by $\sigma^2\le s^2$ on the specified event. For the second assertion,

$$
 \left(\mathbb E_0\frac{\mathbf1_{\mathcal A}}{V\sigma}\right)^2
 \le \frac{1}{V^2 Z_0}
       \int_{\mathcal A\cap\{\sigma>0\}} p_h\,d\mu_\beta
 \le C\beta^2/L .
$$

The expression at $\sigma=0$ is immaterial under the vacuum law and the undivided bound still counts that stratum.

## Reproducible checks

From the repository root the submitted checker passed **18,552** assertions using Python 3.13.2. My independent exact finite tests passed **1,068,976** assertions. The high count comes from exhaustive ordered pairs of fillings and the two directions of comparison on a finite cycle. These are finite tests of the selection and variance calculations. The spectral and uniform estimates above use the analytic argument.

~~~sh
c=8fd794c10f6d744f8e3f2ab701c40142143b191a
p=n1/research/joint65_20261211
git show -s --format='%H %P' "$c"
git diff --name-status "$c^^" "$c"
git show "$c:$p/overlap_joint_opening_dec12.md" | git hash-object --stdin
git show "$c:$p/check_overlap_joint_opening_dec12.py" | git hash-object --stdin
git show "$c:$p/check_overlap_joint_opening_dec12.py" | python3 -I -B -
~~~

The first finite law allows zero individual tests, two always-good sites, other field-dependent frozen tests, repetitions in the normalized draw, a nonproduct density and vanishing low weights. It includes the final exterior sum. The second test uses biased two-coordinate laws, two-component increments, large center shifts, a joint density correction and the probability inequalities.

~~~sh
python3 -I -B - <<'PY'
from itertools import product, permutations
from fractions import Fraction as F
from math import prod
n = 0
def check(x):
    global n
    assert x
    n += 1
D = range(4)
def ball(x):
    return ((x-1)%4,x,(x+1)%4)
def test(U,i,z):
    if i<2: return 4
    return 2+z%2-int(U[(i+1)%4]==1)-int(U[(i+2)%4]==2)
def mass(U):
    return sum(test(U,i,z) for i in D for z in ball(U[i]))
fields = list(product(D,repeat=4))
M = {U:mass(U) for U in fields}
for U in fields:
    B = [(i,z) for i in D for z in ball(U[i])]
    for pad in (0,2):
        a = {(i,z):test(U,i,z)+pad for i,z in B}
        total = M[U]+12*pad
        check(sum(a[p]*a[q] for p,q in product(B,repeat=2))==total**2)
        good = sum(a[p]*a[q] for p,q in product(B,repeat=2)
                   if p[0]!=q[0] and min(p[0],q[0])<2)
        check(2*good>=total**2)
W = {U:(1+sum(U)%2)*prod(1+t for t in U) for U in fields}
S = {U:sum(U)-6 for U in fields}
left = right = 0
for i,j,k,l in [p for p in permutations(D) if p[2]<p[3] and min(p[:2])<2]:
    for z,t,a,b in product(D,repeat=4):
        rows = []
        for x,y in product(ball(z),ball(t)):
            v = [0]*4
            v[i],v[j],v[k],v[l] = x,y,a,b
            U = tuple(v)
            f,g = test(U,i,z),test(U,j,t)
            check(z in ball(x) and t in ball(y))
            rows.append((U,F(f*g,M[U]**2),F((f+2)*(g+2),(M[U]+24)**2)))
        for U,p,q in rows:
            for V,r,s in rows:
                check(test(U,i,z)<=test(V,i,z)+1)
                check(test(U,j,t)<=test(V,j,t)+1)
                check(M[V]+24<=3*M[U])
                check(p<=9*s)
                check(all(test(V,d,e)<=test(U,d,e)+2
                          for d in (k,l) for e in ball(V[d])))
        check(max(p for U,p,q in rows)<=9*min(q for U,p,q in rows))
        check(sum(W[U] for U,p,q in rows)<=81*sum(W[U]*S[U]**2 for U,p,q in rows))
        X = sum(W[U]*p for U,p,q in rows)
        Y = sum(W[U]*S[U]**2*q for U,p,q in rows)
        check(X<=9*81*Y)
        left += X
        right += Y
check(2*left>=sum(W.values()))
check(right<=sum(W[U]*S[U]**2 for U in fields))
check(any(S[U]==0 and W[U]>0 for U in fields))
print(n)
PY
python3 -I -B - <<'PY'
from itertools import product
from fractions import Fraction as F
from math import prod
n = 0
def check(x):
    global n
    assert x
    n += 1
def sq(v):
    return sum(x*x for x in v)
A = list(product((-1,1), repeat=2))
for L in range(1,6):
    h = F(1,16)
    p = [{(x,y): F(8+2*(-1)**i*x+y+x*y,32) for x,y in A} for i in range(L)]
    G = [{(x,y):(h*(i+1)*x+h*h*x*y,h*y-h*h*x*y) for x,y in A} for i in range(L)]
    mean = []
    var = []
    for i in range(L):
        check(sum(p[i].values())==1 and min(p[i].values())>=F(1,8))
        check(sum(x*y*G[i][x,y][0] for x,y in A)==4*h*h)
        u = [sum(p[i][d]*G[i][d][j] for d in A) for j in (0,1)]
        mean.append(u)
        var.append(sum(p[i][d]*sq(G[i][d]) for d in A)-sq(u))
        check(var[-1]>=h**4/2)
    for c in (0,16,-64):
        t = b = v = 0
        for z in product(A,repeat=L):
            q = prod(p[i][z[i]] for i in range(L))
            x,y = [c+sum(G[i][z[i]][j] for i in range(L)) for j in (0,1)]
            r = prod(a*d for a,d in z)
            w = 1+F(r,4)
            t += q*sq((x,y))
            b += q*w
            v += q*w*sq((x+h*h*r/16,y))
        check(t==sum(var)+sq(c+sum(u[j] for u in mean) for j in (0,1)))
        check(v>=b*L*h**4/8)
for j in range(2,31):
    V,L = 2**(24*j),2**(3*j)
    check(L**8==V)
    check(L**3*L<=2**(12*j))
    check(L**2*2**(12*j)<=V)
    check(L**2*(1+24*j)**4<=V)
    check(L**2*V**2<=V**3)
    check(V**2*L**6<=V**3)
for t in range(20):
    a = [t,(t+1)%5,2*t,0,t+3]
    w = [1,2,4,5,1]
    c = sum(w)
    z = sum(x*x*d for x,d in zip(a,w))
    check(sum(x*d for x,d in zip(a,w))**2<=c*z)
    for s in range(1,9):
        check(sum(x*x*d for x,d in zip(a,w) if x<=s)<=s*s*c)
print(n)
PY
~~~

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI technical reviewer, 12 December 2026.
