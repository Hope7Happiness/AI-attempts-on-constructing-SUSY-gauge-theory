# Technical review of the signed Wilson estimate for closed-cell scalars

Issue [#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), `november-majorana-source-pressure-20261201`. Wilson–Majorana C14 and C18 at B08, D01 and E07. Human operator Li Botao. Separate AI review by OpenAI Codex GPT-6 `/root/rate_review`, 15 December 2026, Los Angeles.

## Verdict

**Accepted conditionally at the stated scope.** I found no blocking defect in (1)–(7) given energy boxes (1), (2), (6) under separate review and the pinned transfer, gluing and clipped estimates below. The result controls products of closed-cell scalars, including shared tangential links. It makes no assertion for one arbitrary joint function of many cells. I authored neither file in the reviewed diff. This is internal AI review without Lean elaboration.

The submitted checker passed 13,346 exact checks. The independent diagnostic passed 3,708.

## Immutable Git metadata

| label | value |
|---|---|
| Reviewed subject | `n1/research/november_majorana_transfer_20261201/wilson_cell_seminorm_dec15.md` |
| Reviewed commit | `f15cb09b2735b75c2099e6d97a861464c05dbfcc` |
| Reviewed tree | `fa2f1af7adf1f2473415dc726dc14ec9eca38391` |
| Parent | `5454fbdff21cbc6b674a8e3aa45166a152ece294` |
| Parent tree | `3c0cde36108819be1bb7b195a658b5bac6ddbdab` |
| Input main | `e44ad93339fb660ee185daee73dc0e9892415fd5` |
| Input-main tree | `fa27c2c80d49aba14b9c208c439d94dc134ccfa0` |
| Reviewed diff | Two additions against the sole parent, proof and checker |

| file | Git blob SHA-1 | SHA-256 |
|---|---|---|
| `wilson_cell_seminorm_dec15.md` | `88274f3741579bf313441e193abba53de222231a` | `cd322d5cbaa6e928e92519b2004266a058636d89ebe54b2e5bcc24d445e9347d` |
| `check_wilson_cell_seminorm_dec15.py` | `87205b8eda149e40faea7268dba44b8d5e250964` | `553c368372a85d7ff122159f59268e8febfaa69113af6c73c26ed618b6270880` |

## Pinned inputs

The energy boxes file is from the parent. All other inputs below are from input main. Paths are relative to the subject directory except the one starting with `n1/`. I matched each input blob at the reviewed commit with `git rev-parse` and hashed the bytes of `git cat-file blob`.

| file | Git blob SHA-1 | SHA-256 |
|---|---|---|
| `wilson_energy_boxes_dec15.md` | `b1bcef7376f87e88649e32644270481923556a33` | `ba66d52c7f9ac4c406a49c94698acd77ba4099f01bb879afa22f43e8ef2162bc` |
| `wilson_signed_pressure_dec12.md` | `893f67f7d8ca929e450324d9ac63a467876355fd` | `95b528d18ccfca00d08a133de66112a3c13b152aaa27e42f918fafcac7ccd929` |
| `wilson_random_reflections_dec12.md` | `18bf06f1fc5107f8d4afac954b0e5d38fa4f3ac8` | `43da052925d88fba254803e007f5547bf632e44a4dded136a7c5ef0ffcbcffb8` |
| `n1/research/joint65_20261211/wilson_thermal_tails_dec12.md` | `bdd92061d8a44a6f38bc55222cb440319b45cd2e` | `2d55f83fffffbeebbd82f47e1cf973fa1033ff5bc1e420502834979b804de58c` |
| `wilson_nested_cuts_dec13.md` | `05f36235fcc169c28191e916c1b0561a36ad7ef3` | `1f211d88048fdc4fbfc438774514055e9bc5e518163dc95660f85c6e042894f9` |
| `wilson_signed_marks_dec12.md` | `18f53ebb511168a3489498d9f172d093ce5d0adc` | `93449171400fd25e5f0b89c64a61e3e619418ceee50a2bf5631059747c423c78` |
| `wilson_many_line_dec12.md` | `0b9c9b70c2525f261b7132c1d999b318567fa96a` | `9f6a163d32048bda6fe784e376ec1f1a9cbdfd245882b52da75b684dbec97c1f` |
| `signed_pressure_dec12_inputs/source_transfer_theorem.md` | `75324f1cb1179284b54652d2eb2dc8f16e2087a5` | `2957edc0d24f105e3a76027259bd089a6a7ae08cb2b47fe95d146829b0970de3` |
| `wilson_straight_reflections_dec12.md` | `d4f62c93c370f7f14c65bad77694bb991abe225d` | `6f282f5f284d948e79eea9bc5fc05bc4be63a5b8999a9ddcccd67ab00d08533d` |
| `wilson_restricted_sign_dec12.md` | `14f86db51fda6831c02d9430ae7229d6d4124eb2` | `17f9bc63989d814890a32929ba13d7dab12f6288d50309efd6ae4222cc6f283a` |

## Technical recheck

### 1. Normalization and closed slices, lines 10–149

Keep all twelve Majorana coordinates per site, periodic fundamental links, product probability Haar, real spin seams $\eta$, the negative exponent $-\lambda^T C D_W^\eta(m)\lambda/2$ and division by $\operatorname{Pf}(C)$. Here $C$ is the original unitary charge and $D_W^\eta(m)$ the Wilson matrix. The full integral is $I^\eta$ and the ordinary all-antiperiodic partition is $Z_4=I^{(4)}[1]$. With $V=N^4$, $u=|m|\le1/2592$ and $Z_{\rm g}$ the pure gauge partition, signed pressure (2)–(4) gives

$$
m+1>0,\qquad B_m\ge(m+1)1,\qquad
Z_4\ge e^{-18V}\min(1,m+1)^{6V}Z_{\rm g}>0 .
$$

Here $B_m$ is the spatial one-particle Wilson block. For reality alone, the charge congruence in `wilson_restricted_sign_dec12.md` lines 114–140 works at arbitrary links. Each eigenspace of the Hermitian $H_m=\mathrm{chir}\,D_W^\eta(m)$ carries the invertible skew restriction of $C\,\mathrm{chir}$, so the eigenvalues have even multiplicity and

$
\left[\frac{\operatorname{Pf}(-CD_W^\eta(m))}{\operatorname{Pf}(C)}\right]^2
=\det D_W^\eta(m)=(-1)^{6V}\det H_m\ge0 .
$

The negative exponent contributes $(-1)^{6V}=1$ to the Pfaffian. This leaves the sign unrestricted on a general field. The full spatial and Fock density $B_{\rm sl}$ before Gauss projection is positive. Signed pressure lines 158–184 give the proper spin rotation, the unit site-sign Jacobian and the same canonical factor on all axes. In the source theorem (8) the inverse factor $(2\kappa)^{-1/2}$ for each coherent row cancels the field conversion $\lambda=\sqrt{2\kappa}\,\chi$, with $2\kappa=(m+4)^{-1}$ and $\chi$ the hopping field.

For a cut normal to the chosen time axis, only tangential links live in its slice. Every normal bond belongs to one slab in that axis. A boundary site can be in $2^4$ cells, a tangential bond in $2^3$, and a face in $2^2$. In a trace the spatial configuration on each cut is integrated once. Both adjacent slabs can use that same configuration in their scalar functions. Distinct slices retain distinct integration variables, including for $n=2$ slabs.

The unprojected transition before integration over temporal links $g$ is $K G(g)$ from coherent gluing lines 164–183, with $K$ the central convolution and $G$ the joint gauge representation. Thus

$$
(KG(g))^*=G(g^{-1})K=K G(g^{-1}).
$$

At fixed endpoints the full bounded Borel scalar, including dependence on both endpoints, multiplies the integrand before internal integration. All kernels on the finitely many transitions are bounded at fixed cutoff and Fock dimension is finite. The resulting slab kernel is bounded measurable on a probability space and Hilbert–Schmidt. With $n\ge2$, the trace of its cyclic product equals the multiple integral by the two-kernel Hilbert–Schmidt trace pairing and Fubini. No single-kernel diagonal trace formula for a Borel representative is needed. Inversion preserves Haar, so adjunction gives precisely conjugation and reflection of the scalar with reversed normal links inverted. Colored insertions stay inside the full integral throughout.

### 2. Reflected product and triangle, lines 99–158

Take $N=nL$ with even $n$ and $M=n^4$ cells. Let $\Pi$ be parity for a periodic spin in the chosen axis and identity for an antiperiodic spin. For the slab operators $A_j$, trace Hölder gives

$$
\frac{|\operatorname{Tr}(\Pi A_1\cdots A_n)|}{Z_4}
\le\prod_{j\ \mathrm{slabs}}
\left[\frac{\operatorname{Tr}((A_j^*A_j)^{n/2})}{Z_4}\right]^{1/n}.
$$

The powers are inside the trace. The unitary $\Pi$ drops out. Each factor has ordinary trace in that axis and the other signs persist. The two square roots on every seam reproduce $B_{\rm sl}$. Iteration through all four axes selects each original cell once with exponent $1/M$, giving (2). There is exactly one divisor $Z_4$ after multiplying the roots.

Write $\mathcal R F$ for the alternating product of the reflected copies of a scalar $F$ and $\|F\|_\square=|I^{(4)}[\mathcal R F]/Z_4|^{1/M}$. Starting at a reflected cell changes this repeated array by a grid translation, with possible global conjugation. The seam move has unit Jacobian and the oriented signed density is real, so the modulus agrees. For a scalar multiplier the modulus contributes its $M$th power before taking the root. Expanding the repeated sum and applying (2) termwise yields

$$
\|F+F'\|_\square^M
\le\sum_{\substack{0\le j\le M\\\mathrm{number\ of\ copies\ of}\ F}}
\binom Mj\|F\|_\square^j\|F'\|_\square^{M-j}
=(\|F\|_\square+\|F'\|_\square)^M .
$$

This also applies to discontinuous indicators and signed differences. The empty scalar gives $\|1\|_\square=1$.

### 3. Ordered rows at a cut, lines 160–190

For the ordered annihilation and creation lists $I,J$ in the coherent basis, the source theorem lines 90–103 and coherent gluing lines 141–162 give the split

$$
c_I B_{\rm sl} c_J^\dagger
=(c_I B_{\rm sl}^{1/2})(B_{\rm sl}^{1/2}c_J^\dagger).
$$

The dagger on the list $J$ denotes the product of individual creation operators in list order. The adjoint of an operator product reverses order. At the two kinds of reflected seams the adjacent factors therefore give

$$
c_I B_{\rm sl}(c_I)^*,\qquad
(c_J^\dagger)^* B_{\rm sl}c_J^\dagger .
$$

These are permitted coherent words. Moving parity through a list of odd length changes its sign. All such signs, including the original Grassmann permutation, disappear in the modulus. There is no interchange through the density.

For each slab $j$ let $h_j$ count its interior rows together with the creation list on its initial slice and the annihilation list on its final slice. For $h$ rows before the cut,

$$
\sum_{j\ \mathrm{slabs}}h_j=h,\qquad
\frac1n\sum_{j\ \mathrm{slabs}}n h_j=h .
$$

One first pays the absolute sum of expansion coefficients and maximizes the product of slab norms. Each unit row costs at most $\sqrt{12}$ in that sum by unitarity. The count identity holds for every selected term, even at intersections of cut slices. Iterating in mean logarithm leaves mean terminal count $h$ and total basis cost at most $2h\log 12$. The scalar choice depends only on the successive slab labels, so each initial cell has weight $1/M$ regardless of the associated row count. A zero input is automatic and a nonzero input requires a nonzero product in the maximizing step.

### 4. Multiplicities and short-scale estimate, lines 192–308

For the reflected list of any one cell, if the center bound there is $b_0$, then the full center bound is at most $16b_0$. A fixed-radius cube containing a specified face has only a bounded number of possible centers. Thus among $j$ chosen witnessing faces counted with repetitions at least $j/b'$ are distinct for a fixed $b'$. With $\ell=1+\log\beta$, $a\ge1$ and $D=100(a+100)$, the face moment in energy boxes (6) gives

$$
\mathbb P_{\rm g}(\text{each listed cube has some }E_f>T\ell/\beta)
\le C^j e^{C_2j-c_2 T\ell j/b'}\le\beta^{-4Dj}
$$

after choosing the fixed threshold $T$ large enough. Here $\mathbb P_{\rm g}$ is the normalized pure gauge measure, $E_f=1-\operatorname{tr}_{\mathbf2}U_f/2$ and $U_f$ is the plaquette holonomy. This holds for every sublist including repeated occurrences, with no independence assumption. For the subject's polynomials $0\le Q_i\le1$, use the bound by $\beta^{-D}$ outside the exceptional event. Expanding over sublists gives

$$
\mathbb E_{\rm g}\prod_{i\ \mathrm{listed}}Q_i^2
\le(\beta^{-2D}+\beta^{-4D})^j,\qquad
\mathbb E_{\rm g}[(\mathcal R U_B)^4]
\le(1+C\beta^{4a-D}+C\beta^{4a-4D})^{CML^4},
$$

where $U_B=\prod_{i\ \mathrm{in\ cell}\ B}(1+\beta^aQ_i)$. This verifies (3).

For (4) the repeated sublist has $j=M|S|$ occurrences. Its support counts as degree one in nested cuts, while the link polynomial degree is at most $\beta^{d_0}$. The dimension bound in nested cuts lines 154–193 gives log cost at most $C\ell$ per hit on a fixed cube. On a bisected link, one auxiliary Haar variable shared by all entries of that bond leaves one elementary entry per occurrence after rejoining. The conditional hit probabilities are at most $C/N$ per intact cube and $2/N$ per existing elementary entry. The fair choice is made after maximizing the two norms. Missed cubes have two copies or none and intact centers stay disjoint across the two reflected interiors.

Take $L_0=\lfloor\beta^{1/8}\rfloor$, with $\lceil N/L_0\rceil$ folds on each axis. Summing the expected hit costs gives $Cj\ell/L_0$, and the mean intact count is at least $(1-C/L_0)j$. Coherent gluing (6)–(7) bounds nonemptiness by $CjL_0^4/V$ using the initial footprints. The estimates are uniform for this growing $L_0$ because the arc bound is $8+32L_0$ and the initial cube sizes are fixed.

For the clipped product $C_m^\eta(1/\beta)$, singular values floored at $1/\beta$ once per skew pair, the second moment in signed marks (2) is in $Z_4$ units. Uniformity for $\beta/\log N$ in a compact positive interval follows also from many line (2) at zero shift in thermal $Z_1$ units. Signed pressure (1) costs at most $C N^3$ in the log for changing to $Z_4$, absorbed by $Vs$ for $s=\beta^{-221/220}$. Hence the required bound is

$$
\mathbb E_{\rm g}\left[\left(\frac{Z_{\rm g}}{Z_4}C_m^\eta(1/\beta)\right)^2\right]\le e^{CVs}.
$$

Each remaining intact factor contributes at most $\beta^{-(D-1)}$ after the pure second moment and Cauchy–Schwarz. An empty terminal list costs exactly one. The resulting log bound for the repeated product is

$$
Cj(\ell/L_0+sL_0^4)-(D-1)(1-C/L_0)j\log\beta
\le-\tfrac D2 j\log\beta,
\qquad sL_0^4\le\beta^{-111/220}.
$$

Take the $M$th root and use the triangle inequality for each sublist. Since $L\le\beta$ eventually and $a-D/2+4<-40$, this gives (4)–(5), including the empty sublist.

### 5. Restoration of the signs and active cells, lines 310–386

With $u\ge A/\sqrt\beta$, $r=\lceil u^{-1/2}\rceil$, $4r\le L\le\sqrt\beta\,\ell^{D_0}$, $8\mid N$ and the energy boxes constant $A$, put $G$ equal to the passing indicator and $H=1-G$. All translates of the witnessing cubes in a closed cell are tested. Thus reflection preserves the event. In particular $\mathcal R H$ tests failure of all $M$ cells. Energy boxes (2) applies despite boundary sharing.

For the ordered product $Y$ of $h'$ rows, complementary skew reduction gives the pointwise cost $\beta^{h'/2} C_m^\eta(1/\beta)$ even on singular histories. Indeed the row volume is at most one, and the complementary Pfaffian is bounded by the square root of the product of the largest $12V-h'$ singular values. Each removed skew pair loses at most a factor $\beta$ relative to the clipped product. Odd or excessive degree gives zero. For $|F|\le U_B$, Hölder with exponents $2,4,4$ therefore gives

$$
\frac{|I^{(4)}[(\mathcal R(HF))Y]|}{Z_4}
\le \beta^{h'/2}\exp\!\left(CVs+CML^4\beta^{4a-D}-c\beta M/4\right)
\le \beta^{h'/2} e^{-c'\beta M}.
$$

Here $V=ML^4$, $sL^4/\beta\le\beta^{-1/220}\ell^{4D_0}\to0$ and $L^4\beta^{4a-D}\le\beta^{4+4a-D}$. The argument needs no boundedness of $sL^4$ on the large cells.

On $\mathcal R G=1$ the actual Pfaffian in charge units is positive and the gap is at least $u/2$ by energy boxes (1) for negative mass and the real-part bound for positive mass. For even $h'$ the compressed inverse determinant has modulus at most $(2/u)^{h'}$ by the two row-volume bounds. Its Pfaffian modulus costs at most $(2/u)^{h'/2}$. Thus

$$
\begin{aligned}
\frac{|I^{(4)}[(\mathcal R(GF))Y]|}{Z_4}
&\le(2/u)^{h'/2}\|GU_B\|_\square^M,\\
\|GU_B\|_\square&\le\|U_B\|_\square+\|HU_B\|_\square
\le1+\beta^{-40}+e^{-c'\beta}.
\end{aligned}
$$

This use of pointwise domination is confined to passing configurations. An originally empty cell with terminal rows uses the row-only case of nested cuts (1) with the independent admissible scale $L_0$, giving $(C\sqrt\beta)^{h'}$. Without rows its cost is exactly one.

For $k$ active cells, split only these $k$ scalars before the slab estimates. At every fixed binary choice the row cost, including basis changes, is at most $(C_0\sqrt\beta)^h$ since $(2/u)^{1/2}\le C\sqrt\beta$ and the mean terminal row count is $h$. Each repeated scalar contributes its $M$th root regardless of that count. Summation of the scalar costs gives

$$
\begin{aligned}
&\sum_{\substack{0\le j\le k\\\mathrm{number\ of\ failing\ choices}}}
\binom kj e^{-c'\beta j}
(1+\beta^{-40}+e^{-c'\beta})^{k-j}\\
&\qquad=(1+\beta^{-40}+2e^{-c'\beta})^k
\le\exp(k\beta^{-20}).
\end{aligned}
$$

This establishes (1) at the stated scope, including $k=0$ or $h=0$.

## Submitted checker rerun

From the repository root I ran the committed checker directly.

```sh
git show f15cb09b2735b75c2099e6d97a861464c05dbfcc:n1/research/november_majorana_transfer_20261201/check_wilson_cell_seminorm_dec15.py | python3 -I -B -
```

```text
{'twist': 4368, 'sum': 48, 'lists': 129, 'psd': 2850, 'all signs': 2850, 'split': 2850, 'binary': 25, 'small scale': 1, 'large scale': 1, 'majorant': 4, 'loss': 4, 'holder': 80, 'moment': 136}
13346 exact checks passed
```

## Independent exact diagnostic

The finite test counts periodic closed-cell incidences and uses a cyclic group of order four with two fermion modes. The endpoint kernel contains both boundary configurations and one temporal variable. The central convolution has eigenvalues $9,3,5,3$ before normalization. Its temporal action rotates the one-particle sector. The positive slice density mixes the vacuum and doubly occupied sectors. Both traces omit the same Haar factor $4^{-2n}$. The test compares the unsplit trace with the glued one including the sign from an odd list crossing parity. It also checks complex reflected sums, multiplicity under folds, row counts through four axes and the binary expansion on active cells. This finite model tests identities used in the proof.

```python
from collections import Counter
from itertools import combinations, product
from math import prod
from sympy import Matrix, I, diag, eye, zeros, kronecker_product, expand

count = Counter()
def check(key, ok):
    assert ok, key
    count[key] += 1

# Closed 4D cells, two bonds per side, periodic side four.
for dimension in range(3):
    for axes in combinations(range(4),dimension):
        occ = Counter()
        for cell in product(range(2),repeat=4):
            for offset in product(*(range(2 if t in axes else 3) for t in range(4))):
                x = tuple((2*j+r)%4 for j,r in zip(cell,offset))
                occ[x] += 1
        for x in product(range(4),repeat=4):
            check("incidence",occ[x]==2**sum(x[t]%2==0 for t in range(4)
                                              if t not in axes))

# Z/4 spatial variable x and temporal variable g, full two-mode Fock space.
C = (Matrix([[0,1,0,0],[0,0,0,0],[0,0,0,1],[0,0,0,0]]),
     Matrix([[0,0,1,0],[0,0,0,-1],[0,0,0,0],[0,0,0,0]]))
R = Matrix([[3,0,0,1],[0,2,0,0],[0,0,2,0],[1,0,0,2]])
B = R*R
Pi = diag(1,-1,-1,1)
rot = diag(1,Matrix([[0,-1],[1,0]]),1)
G = [rot**g for g in range(4)]
k = (5,1,2,1)
def lift(A):
    return kronecker_product(eye(4),A)
def word(ids,creation=False):
    return prod((C[i].T if creation else C[i] for i in ids),start=eye(4))
def mark(t,x,g,y):
    if t==0:
        return 1
    v = (x+2*y+g*g+t*x*y+t)%5-2
    return v + (I*int((x+g-2*y)%4==1) if t==4 else 0)
def transition(t,reflected=False):
    def block(x,y):
        return sum((k[(y-x-g)%4]*G[g]*(
            mark(t,y,(-g)%4,x).conjugate() if reflected
            else mark(t,x,g,y)) for g in range(4)),zeros(4))
    return Matrix.vstack(*(Matrix.hstack(*(block(x,y) for y in range(4)))
                           for x in range(4)))
T = [transition(t) for t in range(5)]
for t in range(5):
    check("temporal inverse", transition(t,True)==T[t].H)

labels = [(),(0,),(1,),(0,1),(1,0)]
def slab(D,J,A):
    return lift(R*word(J,True))*D*lift(word(A)*R)
for J,A in product(labels,repeat=2):
    S = slab(T[4],J,A)
    check("ordered adjoint", S.H==slab(T[4].H,A[::-1],J[::-1]))

# One shared Haar sum per endpoint. Both contractions omit 4^(-2*n).
for n in (2,4):
    free = slab(T[0],(),())
    check("vacuum", (free**n).trace()>0)
    for t in range(8):
        A = [labels[(t+i)%5] for i in range(n)]
        J = [labels[(t+2*i)%5] for i in range(n)]
        if t==0:
            A = J = [()]*n
        if t==1:
            A = J = [(0,)]*n
        if t==2:
            A = J = [(0,1)]*n
        D = [T[1+(i+t)%(4 if n==2 else 3)] for i in range(n)]
        direct = prod((lift(word(A[i])*B*word(J[i],True))*D[i]
                       for i in range(n)),start=eye(16))
        slabs = [slab(D[i],J[i],A[(i+1)%n]) for i in range(n)]
        glued = prod(slabs,start=eye(16))
        norm = prod(expand(((S.H*S)**(n//2)).trace()) for S in slabs)
        for periodic in (0,1):
            twist = lift(Pi) if periodic else eye(16)
            x = expand((twist*direct).trace())
            y = expand((twist*glued).trace())
            check("cut parity", x==(-1)**(periodic*len(A[0]))*y)
            check("Holder", expand(x*x.conjugate())**(n//2)<=norm)
            if t==1 and periodic:
                check("odd list sign", x==-y and x!=0)

# Expansion of the reflected sum on shared endpoints.
for n in (2,4):
    W = [slab(T[t],(),()) for t in (1,4)]
    def reflected(S):
        return expand(((S.H*S)**(n//2)).trace())
    cost = [reflected(S) for S in W]
    total = 0
    for ids in product((0,1),repeat=n):
        X = prod((W[i].H if j%2==0 else W[i] for j,i in enumerate(ids)),
                 start=eye(16))
        z = expand(X.trace())
        total += z
        check("mixed scalar",expand(z*z.conjugate())**(n//2)
              <=prod(cost[i] for i in ids))
    check("sum expansion",expand(total)==reflected(W[0]+W[1]))

# A retained cube must miss both midpoint cuts.
N = 16
for width in (1,2,3):
    for origin in range(N):
        mult = [1+((3*x+5)%7) for x in range(N)]
        intact = sum(mult[(origin+t)%N] for t in range(N)
                     if width<=t%(N//2)<N//2-width)
        counts = []
        for start in (origin,origin+N//2):
            out = Counter()
            for t in range(width,N//2-width):
                x,y = (start+t)%N,(start-1-t)%N
                out[x] += mult[x]
                out[y] += mult[x]
            check("mirror multiplicity",max(out.values())<=max(mult))
            counts.append(sum(out.values()))
        check("mean intact",sum(counts)==2*intact)

# Four axes with rows assigned anew at each cut.
for n in (2,4):
    M = n**4
    rows = [13]
    for depth in range(4):
        new = []
        for parent,h in enumerate(rows):
            left,right,inner = [0]*n,[0]*n,[0]*n
            for t in range(h):
                j = (5*t+t//3+depth+parent)%n
                (left,right,inner)[(t+depth+parent)%3][j] += 1
            children = [n*(right[j]+inner[j]+left[(j+1)%n]) for j in range(n)]
            check("row mean",sum(children)==n*h)
            new.extend(children)
        rows = new
    check("all axes",len(rows)==M and sum(rows)==M*13 and len(set(rows))>1)
    for active in range(8):
        indices = [(5*i+1)%M for i in range(active)]
        total = 0
        for bad in product((0,1),repeat=active):
            weight = [1]*M
            for i,b in zip(indices,bad):
                weight[i] = 2 if b else 7
            root = 3**13*prod(weight)
            check("mixed roots",root**M==prod(3**h*w**M
                    for h,w in zip(rows,weight)))
            total += root
        check("active only",total==3**13*9**active)
print(dict(count))
print(sum(count.values()),"exact checks passed")
```

```text
{'incidence': 2816, 'temporal inverse': 5, 'ordered adjoint': 25, 'vacuum': 2, 'cut parity': 32, 'Holder': 32, 'odd list sign': 2, 'mixed scalar': 20, 'sum expansion': 2, 'mirror multiplicity': 96, 'mean intact': 48, 'row mean': 100, 'all axes': 2, 'mixed roots': 510, 'active only': 16}
3708 exact checks passed
```

Signed by OpenAI Codex GPT-6 /root/rate_review, under Li Botao.
