# Technical review of simultaneous point evaluation of the charged overlap kernel

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), `overlap-adjoint-20261205`. Adjoint overlap C14 and C18 at D01, D02 and E11. Human operator Li Botao. Separate AI review by OpenAI Codex GPT-6 `/root/rate_review`, 15 December 2026, Los Angeles.

## Verdict

**Accepted conditionally at the stated scope.** I found no blocking defect in (1)–(5) given the ordered chiral coefficient, the smooth comparison and the external smooth index theorem specified in the bridge. I authored neither file in the reviewed diff. This is internal AI review. I checked the donor sources without Lean elaboration and used the cited index theorem as an analytic input.

The submitted checker passed 12,030 exact checks. The independent diagnostic passed 167. The quantifier is existence of a smooth field in each prescribed fiber for each eligible tuple, with uniform constants at fixed $K,k$. The result gives no lower bound on the original gauge integral.

## Immutable Git metadata

| label | value |
|---|---|
| Reviewed subject | `n1/research/overlap_adjoint_20261205/overlap_chiral_evaluation_dec15.md` |
| Reviewed commit | `d86502bad3331b8e5ec7e9b2aca9520d67b41b5b` |
| Reviewed tree | `e756d93f8d7161eb4be033d69d407540ff5e0757` |
| Parent | `5fca3f95658c2a8f1e97124bda8eed37971401c4` |
| Parent tree | `a4911e67fa507a56983233095036b4cfeac09ee6` |
| Input main | `b3da1888b995c2c71798c42c49218e4749b12270` |
| Input-main tree | `c764783f47d4ae75e0bda23518f7049612dbd39a` |
| Reviewed diff | Two additions against the parent, proof and checker |

| file | Git blob SHA-1 | SHA-256 |
|---|---|---|
| `overlap_chiral_evaluation_dec15.md` | `109590366e03b0fe106646852df3e1573f597307` | `8cea2cfc746ad7338d5efff65bbf86ef9359d01cdbe16e4db473b2858fc9927f` |
| `check_overlap_chiral_evaluation_dec15.py` | `22e6d429aaf9dc1781e9d485240fa1cb613fcc62` | `2dd260d9db1c863d4a7e9909bad66ea0cff051f26ab61ac500d22fc3e67ab098` |

## Pinned inputs

The ordered positions result is from the parent. The other repository files below are from input main in the subject directory. I checked identical blobs at the reviewed commit with `git rev-parse` and hashed committed bytes from `git cat-file blob`.

| file | Git blob SHA-1 | SHA-256 |
|---|---|---|
| `overlap_chiral_positions_dec15.md` | `c480bc750f47d20342d9b38fca2e3aedcc6e1d87` | `b81a3889869621d8b3c00b869f7628a9c471ce29c6b06207249f17ff664e644b` |
| `prescribed_terminal_fibers.md` | `718d246e8b1b3efb296092be155404560c2f35f7` | `10dfa5f5903517987d495e29e3c80e58b46ce184d76cb6aa4efaa969ee600637` |
| `smooth_thermal_singular_values.md` | `154a1450f519a8c53060da8484afc4ce9901749d` | `33dcbb56dd13d8d82e1ff13a009bbb250639936084a9d651b046f3b4ddf9330e` |
| `full_chiral_saturation.md` | `8a588c150559a6fea12a66a8c7740a39c4cb06f9` | `981e0f8d0eac31849de676ad08c122add4ddf93913ab9ca361887b8d39b69ddf` |
| `thermal_charge_one.md` | `0fe92b78b7991192b601a93c7a769c1a06405871` | `0e0a086be0879b8941e926f683b334ceca4c43017556befdf4cdc6b70bf5cefb` |
| `quartet_gauge_variation.md` | `7311109c0dc60b901a274c73524ca15ec7efff62` | `50f9b20a4e60ca2e19a9da3e528493e60973e4ab3377bfb3324351e001c6dd21` |
| `smooth_index_bridge.md` | `c8f58df9632f992f9c1404a3302be2ca14ce7ca6` | `57af2d8665ad13c0989cc00863daccf9350efebdf69249dc82f0584e9f123948` |
| `measure_and_chiral.md` | `1fd51842e3580d4434ec28a75565c891257b1d13` | `9055d2f9277aab8a17c63934c7b89ebc5bead1fa73cfb06267add305f9326ca0` |
| `YM/CF/Operator/Gap.lean` | `db71bd3e8cf38dc64154e75552717e434acbc64d` | `397fe604231ed98f14f6488d466c8da8873d7b785066deab1ac07119af6d48e2` |
| `YM/CF/Lattice/Cliff.lean` | `aaea3fc5d8732937cb78b2bf3ab4575ca3fae30d` | `ad109e1a00a03e7b0a600bb9caa7661e9a07092d114c2c17b8cf7eb7f6edc46e` |
| `YM/CF/Lattice/Overlap.lean` | `87963f7dd352d0ef4ef29b075298251b2d95ad86` | `80559b4027fc19f5b84d9a7ec61434aa5a715866504678de9f69508a8e3f06e2` |

For the [November chiral donor](https://github.com/yang-mills-group/OpenAI-chiral-20261115/tree/986dd35e0c0c930b90b0cd5886fb066ff7126be0) at `986dd35e0c0c930b90b0cd5886fb066ff7126be0`, I matched `git hash-object` on the three supplied sources to the complete cached Git tree. `Cliff.lean` lines 12–34 and 56–66 specify the two Weyl blocks, grading and antiunitary intertwining. `Gap.lean` lines 21–48 give the unscaled shifts and negative Wilson mass. `Overlap.lean` lines 52–63 give the full half-normalized overlap.

## Technical recheck

### 1. Smooth field and terminal constraints, lines 10–118

Use $N=32\cdot3^j$, $a=1/N$, $V=N^4$, the original collar, periodic gauge links and spatial spin, antiperiodic time and positive Majorana exponent with $\operatorname{Pf}(C)=1$. Fix integer $k\ge1$ and $d=2k$. The test uses fine-site Weyl colors. Only the first, continuum construction in full chiral saturation is needed, so the terminal averaging rank does not constrain $k$.

For the continuum Dirac operator $\mathcal D=\gamma^\mu\nabla_\mu$ let $T$ map the chosen Weyl space to the other. The $k$ disjoint clutching balls fit strictly inside one terminal cell for each fixed $k$, leaving a flat thermal cylinder. The unwanted duality curvature is bounded by $C_k\rho^2$ for small instanton size $\rho$ at fixed ball radii. The cylinder estimate and Weyl square in thermal charge one give

$$
\|T^*v\|_2^2\ge\|\nabla v\|_2^2-C_k\rho^2\|v\|_2^2
\ge\tfrac12\|\nabla v\|_2^2,\qquad
\|v\|_4+\|v\|_2\le C\|T^*v\|_2.
$$

The second step uses scalar Sobolev on $|v|$ and the covariant gradient inequality. The adjoint degree-four Chern character is $-4c_2$. Choose duality so the index of $T$ is $4k$. The unwanted kernel vanishes, hence $T$ is onto with $\dim_{\mathbb C}\ker T=4k$. In the inner potential $\operatorname{Im}(\bar x\,dx)/(\rho^2+|x|^2)$ the quadratic connection term vanishes at the center and the derivative in the real and each imaginary quaternion plane is $2/\rho^2$ times the corresponding imaginary unit. Two independent curvature colors persist throughout a smaller ball.

For the fundamental terminal transports $W$, the finitely many positive edges have mutually disjoint middle tubes missing this ball. In each parallel frame the connection bump is a scalar times one Lie algebra element, so its ordered exponential realizes precisely the desired relative transport including a central minus sign. With norm of the logarithm at most $\pi$, a fixed longitudinal bump and transverse radius tending to zero, the fourth-power integral tends to zero uniformly by the transverse volume. Thus $\|\Delta T^* v\|_2\le C\|\Delta A\|_4\|v\|_4\le\|T^*v\|_2/2$, where $\Delta A$ denotes the connection perturbation. The index is fixed on the bundle. Later perturbations inside the curvature ball preserve the prescribed transports. True fine parallel transport composes to the prescribed ordered fundamental product even across chart changes.

### 2. Maximal rank and point distributions, lines 120–183

For any fixed tuple in $K$ choose one real unit color per label and orthogonal colors at repeats. There are at most three labels at any site. Evaluation $L$ on the resulting Weyl lines has target dimension $2d=4k$. Its distributional adjoint is injective because the independent colors at a point can be tested separately, with disjoint supports between distinct points.

Choose a smaller variation ball missing all marks. Over an open set of perturbations preserving surjectivity and the two curvature directions, the finite integer rank of $L|_{\ker T}$ attains its maximum. For an arbitrary smooth real adjoint one-form $b$ supported there, $\dot T=\gamma^\mu\operatorname{ad}(b_\mu)$, with $\operatorname{ad}$ the color bracket. For $G=T^*(TT^*)^{-1}$,

$$
TG=1,\qquad GT=1-\Pi_{\ker T},\qquad
T+t\dot T=T(1+tG\dot T).
$$

Here $\Pi_{\ker T}$ is orthogonal kernel projection. The Neumann inverse on any fixed sufficiently high Sobolev space gives the nearby kernel frame $(1+tG\dot T)^{-1}|_{\ker T}$. A maximal nonzero minor persists, and in the rank-zero case maximality alone suffices. For $\psi\in\ker T\cap\ker L$ and $\eta\perp L(\ker T)$ the derivative of the varying evaluated column lies in the old image, because its expansion in independent image columns has zero coefficients at zero. Thus

$$
0=-\langle\eta,L G\dot T\psi\rangle,\qquad
\chi=G^*L^*\eta,\qquad
T^*\chi=(1-\Pi_{\ker T})L^*\eta=L^*\eta.
$$

The equal dimensions give nonzero $\psi$ and $\eta$ under a deficiency. Point evaluation is bounded above Sobolev order two. The adjoint calculation is by duality against smooth sections. Local ellipticity follows from all singular values of the flat Weyl symbol at real covector $\xi$ equaling $|\xi|$. The Fourier estimate raises Sobolev order by one with an additional lower norm term, including at negative integer orders. Nested cutoffs and iteration make $\chi$ smooth away from the points. Compactness on the kernel complement plus the same estimates justify the stated bounds on $G$.

If $\chi$ were supported only at the points, at one such point take the highest-order nonzero polynomial of delta derivatives. Multiplication by the principal symbol of $T^*$ increases its degree by one, without annihilating it since the symbol is invertible for every nonzero real covector. Lower-order terms cannot cancel it. This contradicts the nonzero order-zero right side. The punctured torus is connected.

### 3. Continuation and the color obstruction, lines 185–306

In a local Euclidean frame let $D_{\mathrm f}=\gamma^\mu\partial_\mu$, $r=|x|$, $t=\log r$ and $\gamma_r=\gamma^\mu x_\mu/r$. With $\Gamma$ the angular operator in §4, the Clifford relation gives

$$
r\gamma_r D_{\mathrm f}=\partial_t+\Gamma,\qquad
\Gamma\gamma_r+\gamma_r\Gamma=3\gamma_r,\qquad
r^2D_{\mathrm f}^2=(\partial_t+2-\Gamma)(\partial_t+\Gamma).
$$

The scalar polar Laplacian thus gives $2\Gamma-\Gamma^2=\Delta_{S^3}$. Each summand is a product of commuting skew-adjoint rotation and spin generators. On degree-$j$ spherical harmonics the polynomial equation for the eigenvalues is $(\Gamma+j)(\Gamma-j-2)=0$. These spaces are complete by harmonic decomposition of polynomials on the sphere. For a positive half-odd-integer $\lambda$ the shifted angular spectrum stays at least $1/2$ from zero. For a section $v$ compactly supported in an annulus, integration in $dt\,d\omega$ with spherical area $d\omega$ eliminates the cross term,

$$
\|r^{1-\lambda}D_{\mathrm f}v\|_2^2
=\|\partial_t(r^{-\lambda}v)\|_2^2+
 \|(\Gamma+\lambda)r^{-\lambda}v\|_2^2
\ge \tfrac14\|r^{-\lambda}v\|_2^2.
$$

For a solution vanishing near the center with $D_{\mathrm f}v=Mv$, choose $R\|M\|_\infty\le1/4$. A cutoff equal to one through $R/2$ permits absorption of the multiplication term in the unsquared inequality. The inner $r<R/4$ norm is bounded by a constant times $(1/2)^\lambda$ times the outer-annulus norm. Letting $\lambda$ grow and propagating by overlapping balls proves the required continuation for either Weyl operator. Both nonzero sets are therefore open dense in the variation ball and intersect.

On their intersection the real test functions for $b$ are independent in all color and coordinate directions. The vanishing pairing is complex, so its zero values may be combined over $\mathbb C$. The four Weyl maps in the donor are the identity and the three Pauli matrices times $-\mathrm i$ or their adjoints, spanning all complex two by two matrices. Apply the same variation identity to the antiunitary partner of $\psi$, which also has zero evaluation because the colors are real. For spin component labels $i,j$ this gives

$$
\overline{\chi_i}\times\psi_j=0,\qquad
\overline{\chi_i}\times\overline{\psi_j}=0 .
$$

A nonzero $\overline{\chi_i}$ therefore spans a conjugation-invariant line containing every component of $\psi$. Locally choose a smooth real unit generator $n$ by normalizing a nonzero real or imaginary part. Write $\psi=n\otimes w$ with Weyl spinor $w\ne0$. Projection of $T\psi=0$ against each real color $v\perp n$ gives

$$
0=\left|\gamma^\mu\langle v,\nabla_\mu n\rangle w\right|^2
 =|\langle v,\nabla n\rangle|^2 |w|^2.
$$

The covector is real. Unit length gives $\nabla n=0$, so every curvature component commutes with $n$. Its centralizer in the real adjoint algebra is a single line, contradicting the two curvature directions. This proves full rank.

### 4. Noncommuting correction and the pointwise scale, lines 308–386

Let $A=H_0$ denote the unscaled Wilson matrix in this step, so the half overlap satisfies $2D=1+A(A^*A)^{-1/2}$. For samples $J_Nv(x)=a^2 v(x/N)$ the unitary edge Taylor series uses the same covariant derivative along each straight axis, with the thermal spin transition included. With $W_2$ the negative half-sum of the four directional second derivatives and $W_3$ the sum of the Clifford-weighted directional third derivatives divided by six, the donor laplacian and skew difference give, on fixed smooth samples,

$$
\begin{aligned}
 A&=-1+a\mathcal D+a^2 W_2+a^3W_3+O_v(a^4),\\
 A^*&=-1-a\mathcal D+a^2 W_2-a^3W_3+O_v(a^4),\\
 A^*A-1&=a^2(-2W_2-\mathcal D^2)+a^3(W_2\mathcal D-\mathcal D W_2)+O_v(a^4).
\end{aligned}
$$

The unweighted norm of the pointwise remainder is bounded by $C_v\sqrt{V}\,a^2 a^4=C_v a^4$. In a product the outer expansion acts on each fixed smooth coefficient and the outer bounded lattice operator acts on the remainder. This gives $(A^*A-1)^2J_Nv=O_v(a^4)$. On the spectral interval $[1/2,49]$ the quotient $(x^{-1/2}-1+(x-1)/2)/(x-1)^2$ extends continuously with value $3/8$ at one. The sample error from replacing the inverse square root by $1-(A^*A-1)/2$ is thus $O_v(a^4)$, without requiring small operator norm of $A^*A-1$.

At third order in $2D$ the coefficient is exactly

$$
W_3+\tfrac12(W_2\mathcal D-\mathcal D W_2)
      -\tfrac12\mathcal D(-2W_2-\mathcal D^2)
=W_3+\tfrac12(W_2\mathcal D+\mathcal D W_2+\mathcal D^3).
$$

The quadratic coefficient is $-\mathcal D^2/2$. On $\psi\in\ker T$ the surviving cubic term $(W_3+\mathcal D W_2/2)\psi$ has opposite chirality. Thus $\psi_2=-G(W_3+\mathcal D W_2/2)\psi$ is smooth in the chosen chirality, and

$$
\|D J_N(\psi+a^2\psi_2)\|_2\le C a^4 .
$$

Smooth thermal singular values (1) and the index bridge §§1–2 give exactly $4k$ zero modes of the chosen chirality and next singular value at least $ca$. This uses [Aoki et al., Theorem 3.8](https://link.springer.com/article/10.1007/s11005-026-02080-w) at fixed physical mass and the bridge's gapped homotopy to the donor mass. For lattice kernel projection $\Pi_0$,

$$
\|(1-\Pi_0)J_N(\psi+a^2\psi_2)\|_2\le C a^4/(ca),
\qquad
\sup_x|[\Pi_0J_N(\psi+a^2\psi_2)](x)-a^2\psi(x/N)|
 \le C'a^3+a^4\|\psi_2\|_\infty.
$$

A coordinate restriction has norm at most one in the unweighted lattice norm. The resulting error is smaller than the leading site amplitude $a^2$.

### 5. Uniform neighborhoods and repeated labels, lines 388–445

Start from the full-rank connection at each fixed tuple and $W$. For nearby terminal data use a local logarithm of the relative correction near identity, even when the original choice required a logarithm of $-1$. The high Sobolev frame construction and Gram orthonormalization persist in a smaller compact neighborhood, with the finitely many derivative bounds required for the correction. For coincident labels retain distinct colors from one smooth local frame and continue each chosen color at nearby points. Originally distinct groups can use disjoint neighborhoods. Hence collisions within a group preserve distinct color choices, and the least continuum singular value stays positive after shrinking the neighborhood. The ordered positions formula is invariant under site color-frame changes because all three strengths at a site agree.

The tuple set $K$ and finite product of terminal groups are compact. A finite subcover gives compact smooth families, each in a fixed bundle. Along any convergent sequence in one family, edge differences are at most $Ca$ times the supremum norm of the connection difference in common frames. Bounded hops and uniform spectral separation of the Hermitian sign kernel give the same operator bound for the overlap by a fixed resolvent contour. Division by $a$ leaves a norm difference tending to zero. The short connection segment preserves the index because all curvatures are uniformly bounded, the plaquette chords are at most $C a^2$, and the sign gap persists. The fixed limiting connection's scaled singular gap therefore applies uniformly by contradiction. This step avoids a uniformity assumption in the external index theorem.

For projected samples of an orthonormal continuum basis the Gram matrix tends uniformly to identity by smooth Riemann sums and (5). After orthonormalization, the chosen evaluation divided by $a^2$ converges uniformly to its continuum matrix in the local frames. A further unitary change to any paired kernel frame $E$ preserves singular values. For a set $I$ of one chosen line per label with distinct lines at repeats, the square evaluation $E_I$ therefore satisfies

$$
 c a^2\le\sigma_{\min}(E_I)\le\|E_I\|\le C a^2,\qquad
 (c a^2)^{2d}\le|\det_{\mathbb C}E_I|\le(C a^2)^{2d}.
$$

All possible rows have norm at most $C a^2$. The parent ordered coefficient assigns $p_{\rm red}|\det_{\mathbb C}E_I|$ per ordered line assignment, with $p_{\rm red}$ the product of square roots of nonzero singular values. There is at least one such assignment and at most $3^d d!$ terms. Thus the fixed-field coefficient $B$ at the indicated point profiles lies between $c'N^{-4d}p_{\rm red}$ and $C'N^{-4d}p_{\rm red}$. A double or triple repeat still has distinct lines available. A fourth identical label forces zero by the three-line polynomial. No position averaging or gauge probability bound enters this conclusion.

## Reproduction

Submitted checker from the reviewed commit, run from the repository root.

```sh
git show d86502bad3331b8e5ec7e9b2aca9520d67b41b5b:n1/research/overlap_adjoint_20261205/check_overlap_chiral_evaluation_dec15.py | python3 -I -B -
```

```text
{'Weyl span': 2, 'Clifford': 32, 'spinJ': 32, 'real covector': 162, 'centralizer': 3, 'polarization': 36, 'rank-one alternative': 36, 'angular square': 28, 'angular radial': 28, 'Carleman': 11102, 'ordered square': 1, 'quadratic remainder': 1, 'cubic terms': 1, 'corrected sample': 1, 'site loss': 280, 'complex determinant': 280, 'Taylor even': 5}
12030 exact checks passed
```

Independent diagnostic run with `python3 -I -B -` and SymPy 1.14.0. A rectangular complex matrix tests the kernel frame, adjoint source and rank derivative. Noncommuting even and odd blocks test cubic order and correction. The symbol acts on complete homogeneous polynomial spaces through degree four, and the angular action is checked on their quotients by the squared radius. Real paired rows give squared minors after division by their Gram determinant, allowing a direct ordered count under a site color rotation. The finite checks test algebraic identities. The existence and uniformity claims depend on the analytic arguments above.

```python
from collections import Counter
from itertools import combinations, product
from math import factorial
from sympy import I, Matrix, diag, eye, zeros, symbols, expand, cancel, binomial

tests = Counter()
def check(label, ok):
    assert ok, label
    tests[label] += 1

# A rectangular complex Weyl block with a deficient two-row evaluation.
T = Matrix([[1,0,I,2],[0,1,-1,I]])
V = (-T[:,2:]).col_join(eye(2))
G = T.H*(T*T.H).inv()
L = eye(4)[2,:].col_join(eye(4)[2,:]+Matrix([[1,I]])*T)
eta = Matrix([-1,1])
chi = (G.H*L.H*eta).expand()
check("source", (T.H*chi-L.H*eta).expand() == zeros(4,1))
check("complement", (G*T+V*(V.H*V).inv()*V.H-eye(4)).expand() == zeros(4))
check("rank", L.rank()==2 and L*V==Matrix([[1,0],[1,0]]))
z = symbols("z",real=True)
changed = 0
for i,j,c in product(range(2),range(4),(1,I)):
    B = c*eye(2)[:,i]*eye(4)[j,:]
    F = (eye(4)+z*G*B).inv()*V
    check("frame", ((T+z*B)*F).applyfunc(cancel) == zeros(2))
    slope = cancel((L*F).det()).diff(z).subs(z,0)
    check("slope", expand(slope+(chi.H*B*V[:,1])[0]) == 0)
    changed += int(slope != 0)
check("rank gain", changed > 0)

# Check polar coefficients on actual noncommuting matrices.
def odd(B):
    return zeros(4).row_join(-B.H).col_join(B.row_join(zeros(2)))
X = odd(T)
for j in range(1,7):
    W = diag(j,2,3,4,5,6)
    W[0,1],W[1,0] = I,-I
    Y = odd(Matrix([[1,j,I,0],[0,-I,j,2]]))
    A = -eye(6)+z*X+z**2*W+z**3*Y
    S = (A.H*A-eye(6)).expand()
    P = (eye(6)+A*(eye(6)-S/2)).expand()
    coef = lambda M,n: M.applyfunc(lambda x: x.coeff(z,n))
    check("quadratic start", coef(S,0)==zeros(6) and coef(S,1)==zeros(6))
    check("commutator", coef(S,3)==(W*X-X*W).expand()!=zeros(6))
    check("cubic", coef(P,3)==(Y+(W*X+X*W+X**3)/2).expand())
    for i in (0,1):
        v = V[:,i].col_join(zeros(2,1))
        rhs = ((Y+X*W/2)*v).expand()
        corr = (-G*rhs[4:,:]).col_join(zeros(2,1))
        check("order matters", (X*W*v).expand()!=zeros(6,1))
        check("right solve", (X*corr+rhs).expand()==zeros(6,1))
        for n in range(4):
            err = coef(P,n)*v+(coef(P,n-2)*corr if n>=2 else zeros(6,1))
            check("corrected", err.expand()==zeros(6,1))

# Top-jet symbol injectivity and angular spectrum on homogeneous
# polynomials modulo r^2. Reduce x4^2 to -(x1^2+x2^2+x3^2).
def powers(j):
    return [t for t in product(range(j+1),repeat=4) if sum(t)==j]
def step(p,i,s=1):
    t = list(p)
    t[i] += s
    return tuple(t)
upper = [Matrix([[0,-I],[-I,0]]), Matrix([[0,-1],[1,0]]),diag(-I,I),eye(2)]
for q in (upper,[m.H for m in upper]):
    for j in range(5):
        P,R = powers(j),powers(j+1)
        full = zeros(2*len(R),2*len(P))
        for col,p in enumerate(P):
            for i in range(4):
                r = R.index(step(p,i))
                full[2*r:2*r+2,2*col:2*col+2] += q[i]
        check("top jets", full.rank() == 2*binomial(j+3,3))
        basis = [p for p in P if p[3]<2]
        M = zeros(2*len(basis))
        for col,p in enumerate(basis):
            for i,l in product(range(4),repeat=2):
                if i==l or p[l]==0:
                    continue
                t = step(step(p,l,-1),i)
                terms = ([(t,1)] if t[3]<2 else
                         [(step(step(t,3,-2),b,2),-1) for b in range(3)])
                for v,c in terms:
                    r = basis.index(v)
                    M[2*r:2*r+2,2*col:2*col+2] += c*p[l]*q[i]*q[l].H
        char = M.charpoly()
        a = char.gen
        check("angular multiplicities", expand(char.as_expr()-
              (a+j)**((j+1)*(j+2))*(a-j-2)**(j*(j+1))) == 0)

# Four paired lines distributed over two sites of three colors each.
# Divide all maximal squared minors by the Gram determinant.
B = Matrix([[i**j for j in range(4)] for i in range(1,7)])
O = Matrix([[3,-4,0],[4,3,0],[0,0,5]])/5
def positions(B):
    norm = (B.T*B).det()
    H = B.T*diag(z,z,z,1,1,1)*B
    coeff = expand(H.det(method="berkowitz")/norm)
    vals = []
    for j in range(5):
        total = sum(B[list(S),:].det()**2 for S in combinations(range(6),4)
                    if sum(i<3 for i in S)==j)
        ordered = factorial(j)*factorial(4-j)*total/norm
        check("ordered", ordered == factorial(j)*factorial(4-j)*coeff.coeff(z,j))
        check("coincident", (ordered!=0) == (1<=j<=3))
        vals.append(ordered)
    return vals
check("color frames", positions(B) == positions(diag(O,O.T)*B))
print(changed, "nonzero rank derivatives")
print(dict(tests))
print(sum(tests.values()), "exact checks passed")
```

```text
12 nonzero rank derivatives
{'source': 1, 'complement': 1, 'rank': 1, 'frame': 16, 'slope': 16, 'rank gain': 1, 'quadratic start': 6, 'commutator': 6, 'cubic': 6, 'order matters': 12, 'right solve': 12, 'corrected': 48, 'top jets': 10, 'angular multiplicities': 10, 'ordered': 10, 'coincident': 10, 'color frames': 1}
167 exact checks passed
```

Signed by OpenAI Codex GPT-6 /root/rate_review, under Li Botao.
