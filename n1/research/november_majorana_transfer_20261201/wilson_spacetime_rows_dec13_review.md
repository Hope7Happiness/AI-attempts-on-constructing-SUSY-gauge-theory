# Independent technical review of the Wilson spacetime row estimate

[Issue 270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), `november-majorana-source-pressure-20261201`, Wilson–Majorana C14 and C18 at D01 and E07. Human operator Li Botao. Proof and submitted checker by OpenAI Codex GPT-6 `/root`. Distinct internal AI reviewer OpenAI Codex GPT-6 `/root/overlap_review`, 13 December 2026, Los Angeles.

**Accepted (1)–(7). No correction required.** I authored the upstream geometric transport argument and previously reviewed the patch theorem, residual boxes, defect cost, exterior remainder, diffuse sources, end intervals, scaled spectators, heat weights and cyclic limit. I checked this proof independently, including the direction of the kinetic step and its application to the new operators.

The power estimate is uniform on compact real mass intervals $J\Subset(-1,\infty)$ for fixed local invariant words of canonical gluinos, unscaled links and conjugates. Its constants depend on the original size bounds. There is no dependence on the maximum separation of the boxes. Scaled faces, spatial summation of the errors and critical tuning are outside this estimate.

## Immutable inputs

| Revision | Commit | Tree |
|---|---|---|
| Input main | `09a22d2ea31b56907b659506461cf7ced2b321fd` | `e9490249aa40b047b907f32c0c6aa3e264727f35` |
| Scaled spectators | `a7fed05d1784fedcc287f92ee3d85f5e4a8c46b1` | `b3f30142074b1971c6e433058fd8f6c00bffd141` |
| Source sheets | `723759d957eb0faaac5f9edb32eb9d3ef3ab7f18` | `0a61c07f81547473fa9e9142585843e73842693d` |
| Heat weights | `8c852722c8fce099363f0943f39807abe2d74d96` | `c9335ea6f17c353dea46ae51ec9704526eb92d86` |
| Short arc | `f7b2bb1d41610ce687caaa4438eb962910eb2e4a` | `ce46d0c04e3d2a0e8a88fd22de4958041c0d48c3` |
| Cyclic limit | `e595255d6d236524ddd645326a11928f2d2de7ea` | `9f0e89d70b984ba0bc0a054cfe07afde3e98d2db` |
| Path steps and sole parent | `8cdd464867dfaef6d22eb25d559da41275728516` | `30e6900c821cdb1bc31ba044d2933ce02a44d73b` |
| Reviewed commit | `11a5a4672a1a071d05cd514922d116f7b1b51c2a` | `fc019d2c1bbcbd2095c63770cfb352d0f5ec1e3b` |

The reviewed commit adds only the first two files. All paths are relative to `n1/research/november_majorana_transfer_20261201`. The next seven files are all direct suppliers at the parent. All supplier files except path steps are unchanged from input main.

| File | Git blob | SHA-256 |
|---|---|---|
| `wilson_spacetime_rows_dec13.md` | `4b30fcbf9c957881713886db6ea2a5716ae833db` | `dfb36cb8075717adcf69c79e73086e8b02e4f0d4c0fff50416c8417781574762` |
| `check_wilson_spacetime_rows_dec13.py` | `8c175a21dd6d5146ba8479cdc6858de1e4479e06` | `eca2b646c59fa126f38d23019f05f256c903524b9704246d4ff4660df9fc4482` |
| `wilson_path_steps_dec13.md` | `fc94b110e8a765562ffae527b05a644d3c209c3b` | `4effce577409a1b30285d2d340c37aff2082757d9f0610b82766459b63a861d0` |
| `../joint65_20261211/wilson_patch_limit_dec12.md` | `626607a1cbf3dc60934ca61aba658e8ec6a4ce16` | `62b0084e864caf4f46eccb150b6789a0ec78a939dc9b9f4d2035f6224a9eb810` |
| `../joint65_20261211/wilson_fock_limit_dec12.md` | `f16b0bda11775e81fbec2a49f78dcd4f758888c7` | `8679d853483cfc230f707fcd8820d57844947717dfce633c897225e93372755c` |
| `../joint65_20261211/wilson_all_periods_dec12.md` | `8440d56b7047d69a404e39a63de49972ff562650` | `ab3c9ec1eeadc650154401f7f529f0ed514585b810da125c69dfe9946b432348` |
| `../team_20261124/c14/canonical_source_metric_20261125/proof.md` | `91f50ab3b1ba57f35e02bda2ca5e8f23baaf2db9` | `8d48a3edec183429c497e453ea0265a51586eef38d75eb5a9dcf188a343c2879` |
| `../joint65_20261211/wilson_pointwise_contacts_dec12.md` | `331a0442da9136c7ff1f396ff487ad2bb89d8a99` | `bf50d7aaf1ade53517a70da1ff0c117d5ffcda5ba1e2619c19d23364da5d4042` |
| `signed_pressure_dec12_inputs/source_transfer_theorem.md` | `75324f1cb1179284b54652d2eb2dc8f16e2087a5` | `2957edc0d24f105e3a76027259bd089a6a7ae08cb2b47fe95d146829b0970de3` |
| `../joint65_20261211/wilson_static_iteration_dec12.md` | `13695565944a7c3bd656ff0c3a56404f2e8fcb4a` | `6be9398192485ea734ebca35b549a7c0b1a59267ad13e676a3dbdc4dd5dd4fa3` |
| `../joint65_20261211/wilson_sheet_contacts_dec12.md` | `dd8f6241c361890f95cbfe325402554f88dc5fd8` | `4bd3e508fcf4983ca6ce0001a46ce60eada69ede1177e3be9f4b6d8dce2538c7` |
| `../joint65_20261211/wilson_kinetic_transport_dec12.md` | `638320f46db1e1318213e67d8cd290322bcb3a58` | `4352b4ada4dfdf1a28c646de85ca3443386d7129fb27481ad7da111571423177` |
| `wilson_signed_pressure_dec12.md` | `893f67f7d8ca929e450324d9ac63a467876355fd` | `95b528d18ccfca00d08a133de66112a3c13b152aaa27e42f918fafcac7ccd929` |

## Left action and thermal normalization

Keep $4\le\beta=4/g^2\le B_0\log N$ with $\beta\to\infty$, periodic links and spatial spin, antiperiodic time spin, negative exponent and original charge Pfaffian division. In the full canonical transfer take $K$ the temporal convolution, $L=K^{1/2}$, $B=vF$ the spatial Wilson weight times the Fock density and $G=B^{1/2}L$. On the neutral Gauss subspace write $T=G^\dagger G$, $T'=GG^\dagger$, $Z_1=\operatorname{Tr}T^N$, $t=Z_1^{1/N}$ and $\rho'=(T')^N/Z_1$. The spatial Wilson matrix is bounded below by $1+\inf J>0$. Signed pressure §2 and source transfer §§2,5–6 give the complete positive transfer with the ordinary trace and the gauge holonomy. A parity insertion would change the spin seam. All periods §2 supplies arbitrary integer periods for the pointwise contact input.

At each slice the coherent integral sorts annihilation rows to the left of $F$ and creation rows to the right, retaining the permutation sign. In canonical units the factor $\sqrt{2\kappa}$ per row cancels the coherent scale, $2\kappa=(m+4)^{-1}$. Thus $D_i=B^{-1}C_i$ for the joint slice $C_i$ has the ordered product of $F^{-1}cF$ followed by $c^\dagger$, with the unscaled spatial tensors. Reversing a coincident Grassmann pair negates its joint map. Multiplying two separately mapped coincident fields would change the contact.

For the accumulated multiplication $W$ and $a$ preceding neutral slices, the error operator $E=L^{-1}WL-LWL^{-1}$ of path steps (1) gives on harmonics

$$
 \begin{aligned}
 T^a LBW K C_i L
 &=T^{a+1}(L W+E L)C_i L\\
 &=T^{a+1} LB X L + T^{a+1}E L C_i L,\\
 X&=B^{-1}W C_i=(F^{-1}WF)D_i .
 \end{aligned}
$$

Indeed $L W+E L=L^{-1}W K$. The scalar $v$ commutes with $W$. The first term has prefix width $a+2$. The second spends $(a+1)/N$ in the kinetic estimate and $1/N$ for the next slice. Path steps (7) extends this identity after thermal multiplication and simultaneous invariant restriction. An original temporal leg on the cut remains a static index there. Its representation belongs to its original bounded cluster, with even sum of doubled spins by the center transformation on one side of its local box. Joining spatial supports later does not enlarge those clusters. Static iteration (2) allows arbitrary separation of the original clusters. Only the bounded list of original marked or charged steps spends powers $\beta^\epsilon$.

For the replacement error $Y=X-\widetilde W$, put $H=B^{1/2}YB^{-1/2}=F^{1/2}YF^{-1/2}$. The center of the new mark before subtraction is

$$
 F^{1/2} X F^{-1/2}
 =(F^{-1/2}W F^{1/2})(F^{1/2}D_i F^{-1/2}).
$$

Thus the old row uses power $-1/2$ here and the new realization uses $+1/2$. The rightmost static restriction is harmless in the square since $H^\dagger$ takes neutral vectors to simultaneous invariants. The norm required by path steps (2) is $(\operatorname{Tr}\rho' HH^\dagger)^{1/2}$. For a flat creation part $b'^\dagger$ and bounded product $A$ to its right,

$$
 (b'^\dagger A)(b'^\dagger A)^\dagger
 \le \|A\|^2 b'^\dagger b'.
$$

This order is essential. For the one-slice state $\omega$ in the translated frame of Fock §1 and the flat thermal state $\omega_0$ at the same period, Fock (8) bounds the occupation by $C\beta^{-3/40}$. A leftmost creation costs $C\beta^{-3/80}$ in this norm. Before adding a slice all retained rows are annihilation parts. Each omitted creation therefore comes from a new site row of fixed conjugation power. The outside flat half conjugation increases this power by $1/2$ and preserves the mode split, so the same bound applies. Remaining operators have uniformly bounded norms.

## Age and distance

For the flat density $F_0$, a free annihilator of energy $E$ obeys $F_0 b F_0^{-1}=e^E b$. The step above gives $F_0^{-1} b F_0=e^{-E}b$. With $u$ a site row and $s$ its fixed starting power, an age $j$ therefore gives $u S_0^s P_+e^{-jE_m}$, with $S_0$ the flat conjugation and $P_+$ the annihilation projection. The split is orthogonal for the coefficient norm. The canonical source metric (1), (3), (6) bounds both the interacting conjugation $S$ and its inverse uniformly, hence all fixed powers. The age is never a power of the interacting $F$ in a comparison estimate.

By Fock (4)–(5), $c_J|k|\le E_m(k)\le C_J$ in the principal spatial momentum cube. For integer $1\le j\le N$ the squared length is bounded by

$$
 C N^{-3}\sum_{k\ \mathrm{spatial\ momenta}} e^{-2c_J j|k|}
 \le C N^{-3}\left(1+\frac{2}{e^{c_J j/N}-1}\right)^3
 \le C'(1+j)^{-3}.
$$

The zero mode costs at most $C N^{-3}$, including $m=0$ with ordinary annihilators at zero. Age zero uses the uniform fixed-power bound. Since $\partial\cosh E_m$ is bounded by $C_J |k|$, $|\partial E_m|\le C_J|k|/\sinh E_m\le C'_J$ for $k\ne0$. For $k\ne0$ the numerator of $P_+=(S_0-e^{-E_m})/(2\sinh E_m)$ has norm $2\sinh E_m$. Differentiation gives a bound $C_J/|k|$ for its projection derivative. Also $j e^{-jE_m}\le1/(e E_m)$ there. First derivatives of $S_0^s$ are uniformly bounded by the fixed compact positive spectral interval and the finite symbol size.

After removing the site phase, take forward differences divided by the mesh. A fixed number of near-zero grid points costs $C/N$ in mean square from boundedness alone. At maximum grid radius $n\ge2$ there are at most $24n^2+2$ points and the squared quotient is at most $C N^2/n^2$, including periodic seams. The full mean square is therefore bounded. Parseval in the three directions weights each relative site coordinate $x_i$ by at least $2|x_i|/\pi$ in principal representatives. Thus outside maximum radius $R$ the coefficient norm is at most $C/R$, uniformly in $j$, with the same proof for the initial creation part. Uniformity as $m$ crosses zero uses the bounded-symbol estimate on the innermost shell.

## Component rotations and the random frame

Take $d$ the total gluino bound and $q\ge1$ the bound on the sum of original box widths. Put $r=1/[128(d+1)]$, $\theta=1/[8(q+1)]$ and $R=\lfloor\beta^r\rfloor$. The graph joining projections within $4R$ has a fixed number of vertices. Each component has diameter at most $CR$ by the periodic triangle inequality. Distinct components have disjoint enlarged row supports. A cross-component scalar anticommutator vanishes for the two truncated rows and costs at most $C/R$ for the full rows by the two Euclidean tails and the canonical anticommutation relations.

After sorting, the surviving coefficients are tensors on the source slots. In the flat evaluation, separate constant color rotations of each component preserve the original tensors with all free static indices transformed. Evolution and mode projection are color diagonal, and a retained scalar contraction pairs slots in the same component. This proves the required covariance inductively. Independent rotations of the untruncated Fock tails would have no such justification. The rule preserves the order of the static matrices by doing the fermion exchanges on fixed components.

For the realization, each path to a component base transforms by the base action on the left and the inverse site action on the right. Site actions cancel against the rows, base actions against the invariant tensors, and the remaining right action is exactly that on the open original legs. This cancellation holds along shared paths as well. The choices of paths and bases are deterministic. Each transported row retains its truncated Euclidean norm by unitarity at each site. It has at most $CR^3$ coordinate entries, with absolute sum at most $CR^{3/2}$. Thus the kinetic estimate sees an absolute coefficient sum at most $CR^{3d/2}$ and length at most $CR\le\beta^{1/16}$ eventually. Intermediate colors stay inside path matrices. The construction starts anew from the full deterministic flat coefficients at each step, so neither path length nor the coefficient bound accumulates with the number of steps.

In the one-slice square, rotate both the gauge field and the Fock vectors by the translated tree frame of Fock §1. The open right static rotations cancel in $HH^\dagger$. This is a pointwise evaluation of an invariant square, with no change of the signed law or field-dependent path choice in the kinetic argument. Translation averaging of all periods (8), using its own box scale $\lfloor\beta^{1/4}\rfloor$ and the chord bound two, gives a squared chord expectation at most $C\beta^{-1/4}$ per prescribed bond. Fock (9) gives the same mean square bound for each prescribed coefficient row of $S^s-S_0^s$. The translated frame is used only inside this measurement.

A deterministic path of length $CR$ therefore costs $CR\beta^{-1/8}$ in root mean square by telescoping unitaries, even with repeated bonds. For a truncated row the cost is at most $CR^{3/2}(1+R)\beta^{-1/8}$. Restoring its flat tail costs $C/R$. Telescope whole products with all other rows bounded in operator norm. The error of a single row is thus summed over the fixed list. Incoming original rows and link factors have fixed conjugation powers and lengths. With the omitted terms already bounded, both estimates (7) follow since

$$
 \left(\operatorname{Tr}\rho'HH^\dagger\right)^{1/2}
 \le C\left(R^{-1}+\beta^{-3/80}+(1+R^{5/2})\beta^{-1/8}\right)
 \le C'\beta^{-r},\qquad
 \frac18-\frac{5r}2\ge r,\quad \frac3{80}\ge r .
$$

## Period, errors and common scalar

The last replacement in a prefix of width $a+2$ uses path steps (2) at $a+1$. Its exponent is $\gamma=\min(2(a+3/2)/N,1)\ge2\theta$ and its norm index is $N/(a+2)$. The remaining $N-a-2$ original slices cost their $N$ norms, cancelling all powers of $t$ against $Z_1$. On the initial slice use width $a+1$ instead. The suffix stays unmodified in each error. The loss is additive, since the next leading coefficient is determined by the flat recursion and the original finite lists.

The longest vacant gap has at least $(N-q)/q$ slices for a nonempty list. It contains $2\lceil\theta N\rceil+h_0$ blank slices eventually, where $h_0=\lfloor\beta^{\theta r/2}\rfloor$ and $\beta\le B_0\log N$. Put the seam there with the prescribed ordering and continuation signs and reserve the two neutral ends. Process at most $q(1+h_0)$ slices. After $h_0$ consecutive blanks each surviving monomial of positive degree contains at least one row of length at most $C h_0^{-3/2}$. No static indices remain across this cut. Erasure costs at most $C_\epsilon\beta^\epsilon h_0^{-3/2}$ and the remaining scalar absorbs all further blanks through $LBL=T$. The same calculation with $L=1$, $B=F_0$ uses the full flat trace of patch §4, the occupation bound for $\omega_0$ and the identical scalar contractions. Neither computation changes the period or replaces the thermal trace by a vacuum matrix element.

There are at most $q$ erasures. For $\epsilon=\theta r/8$, the kinetic, replacement and erasure decay exponents after summation are at least

$$
 \frac14-\frac{3dr}2-\frac{5\theta r}8,\qquad
 \frac{11\theta r}8,\qquad
 \frac{5\theta r}8
$$

respectively. Each exceeds $\theta r/2$ since $3dr/2<3/256$, $r\le1/128$, $\theta\le1/16$. This proves (1) with the stated supremum.

## Reproduction

KaTeX 0.16.21 parsed all 12 displayed and 154 inline expressions in the manuscript in strict mode. The submitted checker ran from the repository root under Python 3.13.2.

```sh
set -e
rev=11a5a4672a1a071d05cd514922d116f7b1b51c2a
sub=n1/research/november_majorana_transfer_20261201
git show -s --format='%H %T %P' "$rev"
git diff-tree --no-commit-id --name-status -r "$rev"
for f in wilson_spacetime_rows_dec13.md check_wilson_spacetime_rows_dec13.py
do
    git rev-parse "$rev:$sub/$f"
    git show "$rev:$sub/$f" | shasum -a 256
done
git show "$rev:$sub/check_wilson_spacetime_rows_dec13.py" | python3 -I -B -
```

```text
11a5a4672a1a071d05cd514922d116f7b1b51c2a fc019d2c1bbcbd2095c63770cfb352d0f5ec1e3b 8cdd464867dfaef6d22eb25d559da41275728516
A	n1/research/november_majorana_transfer_20261201/check_wilson_spacetime_rows_dec13.py
A	n1/research/november_majorana_transfer_20261201/wilson_spacetime_rows_dec13.md
4b30fcbf9c957881713886db6ea2a5716ae833db
dfb36cb8075717adcf69c79e73086e8b02e4f0d4c0fff50416c8417781574762  -
8c175a21dd6d5146ba8479cdc6858de1e4479e06
eca2b646c59fa126f38d23019f05f256c903524b9704246d4ff4660df9fc4482  -
Wilson spacetime rows: 6715 exact checks passed
```

## Independent exact diagnostic

Run the block with `python3 -I -B -` and SymPy 1.14.0. In the two-mode thermal model, `keep` reconstructs the annihilator polynomial from the first matrix row. The discarded operator has zero vacuum bra. The test adds every discarded contribution with its original suffix and compares with the full thermal trace. A second test uses two field configurations coupled by a noncommuting positive kinetic half step. The color test couples a complex adjoint row to two open fundamental ends through a shared path. The spectral test uses the two-dimensional block obtained by polar rotation of the pairing at the four-site spatial grid momenta, including both mass signs and the zero mode.

```python
from collections import Counter
from itertools import combinations, product
from math import prod
from sympy import Matrix, Rational as Q, diag, eye, zeros, I, sqrt, expand, kronecker_product

checks = Counter()
def ck(k,b):
    assert b,k
    checks[k] += 1
def mat(v):
    return prod(v,start=eye(4))

# Direct joint maps and exact telescoping with the original thermal suffix.
a = Matrix([[0,1,0,0],[0,0,0,0],[0,0,0,1],[0,0,0,0]])
b = Matrix([[0,0,1,0],[0,0,0,-1],[0,0,0,0],[0,0,0,0]])
basis = (eye(4),a,b,b*a)
c = [(5*a+12*b.T)/13,(5*b-12*a.T)/13]
root = diag(1,Q(1,2),Q(1,3),Q(1,6))
F = root**2
def joint(w,F):
    sign = (-1)**sum(x<0<y for x,y in combinations(w,2))
    return sign*mat(c[i-1] for i in w if i>0)*F*mat(c[-i-1].T for i in w if i<0)
def keep(X):
    return sum((X[0,j]*v for j,v in enumerate(basis)),zeros(4))
words = ((1,),(-2,),(-1,1),(1,-1),(1,-2),(-1,2,1),(2,2))
marks = [joint(w,F) for w in words]
ck("contact", marks[2]==-marks[3] and marks[-1]==zeros(4))
ck("orientation", (F**7*a.T*a).trace() < (F**7*a*a.T).trace())
for i,j in product(range(len(words)),repeat=2):
    h = 2+(i+j)%3
    run = [marks[i],F,marks[j]]+[F]*h+[marks[(i+3*j)%7]]+[F]*h
    N = len(run)+9
    tail = [F**5]
    for C in reversed(run):
        tail.append(C*tail[-1])
    W = eye(4)
    lost = 0
    for n,C in enumerate(run,5):
        X = F.inv()*W*C
        P = keep(X)
        H = root*(X-P)*root.inv()
        ck("bra", H[0,:]==zeros(1,4))
        ck("occupation", (F**N*H*H.T).trace()<=(F**N).trace()*(H*H.T).trace()*Q(1,4)**N)
        if n in (7+h,len(run)+4):
            coeff = sum(abs(P[0,k]) for k in range(1,4))
            ck("erase", coeff<=Q(1,4)**h*prior)
            P = P[0,0]*eye(4)
        if n in (7,8+h):
            prior = sum(abs(P[0,k]) for k in range(1,4))
        lost += (F**n*(X-P)*tail[-1-(n-4)]).trace()
        W = P
    ck("prefix", (F**4*tail[-1]).trace()==lost+(F**N*W).trace())
    ck("scalar", W==W[0,0]*eye(4))

# Field-dependent density at two configurations. L couples the configurations.
V = Matrix([[3,0,0,4],[0,5,0,0],[0,0,5,0],[-4,0,0,3]])/5
F1 = V*F*V.T
B = diag(F,2*F1)
L = kronecker_product(Matrix([[2,1],[1,3]]),eye(4))
T = L*B*L
for w,A in product(words,(a,b,a+b,b*a)):
    C = diag(joint(w,F),2*joint(w,F1))
    W = diag(A,-A)
    E = L.inv()*W*L-L*W*L.inv()
    Y = B.inv()*W*B*(B.inv()*C)
    ck("cut", T**2*L*B*W*L**2*C*L==T**3*(L*B*Y*L+E*L*C*L))
    ck("direction", B.inv()*W*B!=B*W*B.inv())

# Shared path, free adjoint row and two oriented open fundamental ends.
U = Matrix([[3,4],[-4,3]])/5
V = Matrix([[5,12*I],[12*I,5]])/13
Z = Matrix([[1,I/2],[I/2,-1]])
def rot(P,X):
    return (P*X*P.H).expand()
def routed(H,P,Q,J,X):
    return ((H*Q).H*rot(H*P,X)*(H*J)).expand()
W = routed(U,V,U,V.H,Z)
g = (eye(2),U,V)
for R,S,A,B,C in product(g,repeat=5):
    Y = routed(R*U*S.H,S*V*A.H,S*U*B.H,S*V.H*C.H,rot(A,Z))
    ck("static", Y==(B*W*C.H).expand())
    ck("neutral", (rot(B,diag(1,2))*Y*Y.H).trace().expand()==(diag(1,2)*W*W.H).trace().expand())
ck("distinct bases", (rot(U,Z)*rot(V,Z)).trace().expand()!=(Z*Z).trace())

# The exact two-dimensional spectral block after the polar rotation of P(k).
cosine = (1,0,-1,0)
for m in (Q(-1,2),Q(0),Q(1,2)):
    for k in combinations(range(6),3):
        w = [cosine[x-i] for i,x in enumerate(k)]
        h = m+4-sum(w)
        d = 3-sum(x*x for x in w)
        S = Matrix([[h*h+d,sqrt(d)],[sqrt(d),1]])/h
        z = S.trace()/2
        t = z-sqrt(z*z-1)
        P = diag(1,0) if z==1 else (S-t*eye(2))/(2*sqrt(z*z-1))
        ck("projector", (P*P-P).expand()==zeros(2) and P==P.H)
        ck("age", (S.inv()*P-t*P).expand()==zeros(2))
        ck("gap", 2*h*(z-1)>=m*m+2*(1+m)*(3-sum(w)))

# Discrete first-difference shell count, exact periodic distance and degree costs.
for N in (7,8,13,16,23):
    radius = [min(i,N-i) for i in range(N)]
    shell = Counter(max(x) for x in product(radius,repeat=3))
    ck("origin", shell[0]==1)
    for j in range(1,N//2+1):
        ck("shell", shell[j]<=24*j*j+2)
    ck("mesh", sum(Q(n*N*N,max(1,j*j)) for j,n in shell.items())<=14*N**3)
for d,q in product((0,1,2,7,200),(1,2,3,17,320)):
    theta,r = Q(1,8*(q+1)),Q(1,128*(d+1))
    z = theta*r/2
    ck("paths", min(Q(1,8)-5*r/2,Q(3,80))>=r and r<Q(1,16))
    ck("powers", min(Q(1,4)-3*d*r/2-z,2*theta*r-z,3*z/2)-z/4>=z)
# Actual cyclic slices, including marks across time zero and adjacent cuts.
for N in (109,110,179,180):
    for q in (1,2,4,6):
        a = (N+8*(q+1)-1)//(8*(q+1))
        for step in (1,2,N//q,N-1):
            v = sorted({(N-1+i*step)%N for i in range(q)})
            gaps = [(y-x-1)%N for x,y in zip(v,v[1:]+v[:1])]
            h = 3
            ck("reserve", max(gaps)>=2*a+h and sum(gaps)+len(v)==N)
            count = len(v)+sum(min(h,t) for t in gaps)
            ck("budget", count<=q*(1+h) and count+2*a<=N)
print(dict(checks),sum(checks.values()))
```

```text
{'contact': 1, 'orientation': 1, 'bra': 488, 'occupation': 488, 'erase': 98, 'prefix': 49, 'scalar': 49, 'cut': 28, 'direction': 28, 'static': 243, 'neutral': 243, 'distinct bases': 1, 'projector': 60, 'age': 60, 'gap': 60, 'origin': 5, 'shell': 32, 'mesh': 5, 'paths': 25, 'powers': 25, 'reserve': 64, 'budget': 64} 2117
```

The 6,715 submitted and 2,117 independent checks total 8,832. These finite diagnostics supplement the analytic argument. No physical gauge simulation, formal verification, external human refereeing, milestone or score change is claimed.

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI reviewer under Li Botao, 13 December 2026, Los Angeles.
