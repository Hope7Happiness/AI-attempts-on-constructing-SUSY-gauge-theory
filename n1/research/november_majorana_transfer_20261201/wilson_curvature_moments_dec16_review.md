# Technical review of local exponential moments for signed Wilson commutators

Issue [#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), `november-majorana-source-pressure-20261201`. Wilson–Majorana C14 and C18 at B08, D01 and E07. Human operator Li Botao. Manuscript and submitted checker by OpenAI Codex GPT-6 `/root`. Distinct internal technical AI review by OpenAI Codex GPT-6 `/root/rate_review`, 16 December 2026, UTC.

## Verdict

**Accepted at the stated pure-gauge scope.** I found no blocking defect in (1)–(4). The constants are uniform for deterministic lists of the prescribed rectangles, fixed overlap bound and stated divisible periods. A field-dependent selection requires its own counting argument. Transfer to the original signed Majorana integral with its physical sources and denominator remains separate.

I authored neither addition. This is an internal AI review without a grade or Lean elaboration. The submitted checker passed 15,418 exact checks. My independent diagnostic passed 905.

## Immutable Git metadata

Reviewed subject `n1/research/november_majorana_transfer_20261201/wilson_curvature_moments_dec16.md`. The diff from input main, also the sole parent, adds precisely the proof and checker. SHA-256 covers raw Git payloads.

| Revision | Commit | Tree | SHA-256 of commit | SHA-256 of tree |
|---|---|---|---|---|
| Input main and sole parent | `663477021a165941173251130af3282fbbb93757` | `30497a304a520c2f676bada9f954cf9141f4586e` | `f9ee7fa18b1a9b4efe58da13eedeb8bc37622f431506b16b96e0176d1a686bb4` | `80098ce563fac697ae10eb7a5fb055c737dab3c9d7166191db56e424faf61aa0` |
| Reviewed subject | `51e09bf306fc50d1b19bca7476232312e0632c5e` | `455667e1fd12c41d9c2403374c1e4114276f738b` | `832e6fa3fe530da992901182c34ea6e2052510b0754c562e296152f36daa610b` | `c04d3caf77e2edf62986fd1e4d24f4704fd722edbb583905e5f949499246c241` |

Reviewed commit `51e09bf306fc50d1b19bca7476232312e0632c5e` and tree `455667e1fd12c41d9c2403374c1e4114276f738b`. Parent and input main commit `663477021a165941173251130af3282fbbb93757` and tree `30497a304a520c2f676bada9f954cf9141f4586e`.

## Pinned inputs

The four internal source pins match the parent and subject. I also checked the period and normalization conventions of the original signed pressure. The [November Wilson frame and mixed-pair proof](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Operator/Gap.lean#L21-L216) is from `yang-mills-group/OpenAI-chiral-20261115`. I fetched that file at its exact commit through GitHub and compared its full contents to the copy checked by `git hash-object` and SHA-256.

| File | Commit | Git blob SHA-1 | SHA-256 |
|---|---|---|---|
| `n1/research/november_majorana_transfer_20261201/wilson_curvature_moments_dec16.md` | `51e09bf306fc50d1b19bca7476232312e0632c5e` | `ec5eb99a596247421947407c622f763b7bdd33bd` | `5caf43a42dc89eb1d084c130ec15eac5e23584ddadafc97c8e9ff9b55308ab74` |
| `n1/research/november_majorana_transfer_20261201/check_wilson_curvature_moments_dec16.py` | `51e09bf306fc50d1b19bca7476232312e0632c5e` | `312eff750e0c2a9f3d99da569654456976da7ee2` | `e1caad564753c54eda6d2f9707f61cb9dd856003ba06e88d23c1c59629e1d2b2` |
| `n1/research/november_majorana_transfer_20261201/wilson_energy_boxes_dec15.md` | `663477021a165941173251130af3282fbbb93757` | `b1bcef7376f87e88649e32644270481923556a33` | `ba66d52c7f9ac4c406a49c94698acd77ba4099f01bb879afa22f43e8ef2162bc` |
| `n1/research/joint65_20261211/averaged_curvature_count_dec12.md` | `663477021a165941173251130af3282fbbb93757` | `4c5a5a08ba7912aea4124441828933f82f5d63ab` | `511ed39e54005b4c586796de05354df887cf1def6d4a1d295b73d385ba2b079c` |
| `n1/research/joint65_20261211/wilson_thermal_tails_dec12.md` | `663477021a165941173251130af3282fbbb93757` | `bdd92061d8a44a6f38bc55222cb440319b45cd2e` | `2d55f83fffffbeebbd82f47e1cf973fa1033ff5bc1e420502834979b804de58c` |
| `n1/research/joint65_20261211/creutz_response_dec12.md` | `663477021a165941173251130af3282fbbb93757` | `a9e8d13e15d12ecf0e5cbad2e574240345787795` | `b37bbef3c3771b7180660c3abae8f1408bbfaf7eba63cb78ce27bd0cc9e6e608` |
| `n1/research/november_majorana_transfer_20261201/wilson_signed_pressure_dec12.md` | `663477021a165941173251130af3282fbbb93757` | `893f67f7d8ca929e450324d9ac63a467876355fd` | `95b528d18ccfca00d08a133de66112a3c13b152aaa27e42f918fafcac7ccd929` |
| `YM/CF/Operator/Gap.lean` | `986dd35e0c0c930b90b0cd5886fb066ff7126be0` | `db71bd3e8cf38dc64154e75552717e434acbc64d` | `397fe604231ed98f14f6488d466c8da8873d7b785066deab1ac07119af6d48e2` |

I ran the following from the subject repository root.

```sh
git log -1 --format='%H %T %P' 51e09bf306fc50d1b19bca7476232312e0632c5e
git log -1 --format='%H %T %P' 663477021a165941173251130af3282fbbb93757
git diff --name-status 663477021a165941173251130af3282fbbb93757 51e09bf306fc50d1b19bca7476232312e0632c5e
python3 -I -B - <<'PY'
from hashlib import sha1,sha256
from subprocess import check_output
def git(*args):
    return check_output(["git",*args])
subject = "51e09bf306fc50d1b19bca7476232312e0632c5e"
base = "663477021a165941173251130af3282fbbb93757"
wilson = "n1/research/november_majorana_transfer_20261201/"
joint = "n1/research/joint65_20261211/"
def details(kind,oid):
    data = git("cat-file",kind,oid)
    assert sha1((kind+" "+str(len(data))+"\0").encode()+data).hexdigest()==oid
    return sha256(data).hexdigest()
for pin in (base,subject):
    tree = git("rev-parse",pin+"^{tree}").decode().strip()
    print(pin,tree,details("commit",pin),details("tree",tree))
for pin,name in ((subject,wilson+"wilson_curvature_moments_dec16.md"),
                 (subject,wilson+"check_wilson_curvature_moments_dec16.py"),
                 (base,wilson+"wilson_energy_boxes_dec15.md"),
                 (base,joint+"averaged_curvature_count_dec12.md"),
                 (base,joint+"wilson_thermal_tails_dec12.md"),
                 (base,joint+"creutz_response_dec12.md"),
                 (base,wilson+"wilson_signed_pressure_dec12.md")):
    oid = git("rev-parse",pin+":"+name).decode().strip()
    assert oid == git("rev-parse",subject+":"+name).decode().strip()
    print(pin,name,oid,details("blob",oid))
PY
```

## Technical recheck

### 1. Regulator, signed differences and support, lines 10–85 and 157–174

Use periodic fundamental $SU(2)$ links with product probability Haar $dU$, side $N$, volume $V=N^4$ and $\beta=4/g^2$. The pure gauge law $\mathbb P_{\rm g}$ has weight $\exp(-\beta\sum_{f\ \mathrm{faces}}E_f)/Z_{\rm g}$ with fundamental deficit $E_f=1-\operatorname{tr}_{\mathbf2}(U_f)/2$. The signed Wilson comparison would also include the negative Majorana exponent and division by the charge Pfaffian. Neither is inserted in (1).

In November `Gap.lean`, `WilsonFrame` lines 21–48 assumes unitary shifts $T_i$ commuting with spin, Hermitian Clifford matrices $\gamma_i$ and grading $\mathrm{chir}$. Its `H_square` and `self_inc` identities use these hypotheses. For $\mathrm{lap}_i=1-(T_i+T_i^*)/2$, $\mathrm{diff}_i=(T_i-T_i^*)/2$, $\mathrm{inc}_i=\mathrm{lap}_i+\gamma_i\mathrm{diff}_i$,

$$
\mathrm{inc}_i^*\mathrm{inc}_i
=\mathrm{lap}_i^2-\mathrm{diff}_i^2=2\mathrm{lap}_i .
$$

The actual adjoint transport with scalar unitary seam phases obeys these hypotheses. For real mass $m$, set $D_W(m)=m+\sum_{i\ \mathrm{axes}}\mathrm{inc}_i$, $H_m=\mathrm{chir}\,D_W(m)$ and $K=\sum_{i\ \mathrm{axes}}\mathrm{lap}_i$. Using $S_i=1-T_i$ in the notation of the curvature count, `lap_pair_err` and `cross_bound` at lines 128–196 give the decomposition before bounding commutators,

$$
\begin{aligned}
H_m^2=D_W(m)^*D_W(m)
&=m^2 1+2(1+m)K
  +\sum_{\substack{i<j\\\mathrm{axis\ pairs}}}S_i^*\mathrm{lap}_j S_i+\mathcal K,\\
\mathcal K_{ij}
&=\tfrac12 S_i^*[S_i,\mathrm{lap}_j]
 +\tfrac12[S_i,\mathrm{lap}_j]^* S_i\\
&\quad+\gamma_j[\mathrm{lap}_i,\mathrm{diff}_j]
 +\gamma_i[\mathrm{lap}_j,\mathrm{diff}_i]
 -\gamma_i\gamma_j[\mathrm{diff}_i,\mathrm{diff}_j].
\end{aligned}
$$

Here $\mathcal K$ sums these pair remainders. Dropping the positive squares proves the initial form bound. The original signed sublists enter only in the subsequent moment estimate.

Each term interchanges two oriented steps with at most one common prefix or suffix step. Testing the whole support before cancellation includes the full face even with a backtrack. The norm of the difference is at most $\|1-\operatorname{Ad} U_f\|\le2\|1-U_f\|=\sqrt{8E_f}$. The original coefficients have bounded total magnitude per site, and each face occurs a bounded number of times. In a rectangle $Q$ of $v_Q$ sites, normalized constant columns in the tree frame give a factor $1/v_Q$ per matrix contribution. With $E_Q$ the sum over internal faces and $\overline{\mathcal K}_Q$ the compressed matrix,

$$
v_Q\|\overline{\mathcal K}_Q\|_{\rm HS}^2
\le\frac{C}{v_Q}
 \left(\sum_{f\ \mathrm{path\ occurrences}}\sqrt{E_f}\right)^2
\le C E_Q .
$$

Here the Hilbert–Schmidt norm includes all twelve spin-color coordinates. Taking a Hermitian part is contractive. The seam is flat on a lifted rectangle and removable by site phases. A root change conjugates the compressed matrix unitarily. The bound survives any fixed omission, reversal or reflection with the corresponding tree, because all occurrences retain their support and bounded multiplicity.

### 2. Arbitrary lists, slab traces and repeated charts, lines 87–123

Write $\ell=1+\log\beta$. The largest power of two $H\le\beta^{1/12}$ satisfies $H^{12}\le\beta<(2H)^{12}$. The assumptions $D=32s\mid H$ and $2H\mid N$ give even $N/D$ and $8\mid N$. The pure argument uses these divisibilities. It does not import the special periods of the joint Wilson and overlap application.

Each rectangle spans at most $8s-1$ bonds along one axis. It cannot meet both sets of planes at offsets zero and $D/2$. Choosing an avoiding offset on every axis places it strictly inside one cell of a grid among sixteen. At site multiplicity at most $b_0$ each cell contains at most $b_0(D-1)^4/s^4\le b_0\,32^4$ assigned rectangles. Assign slots within each cell independently and group equal slots. The number of lists is bounded independently of $s$ and the initial length $j$. This works also for repeated rectangles with different sublists.

For a slab operator $A_i$, include half the unmarked tangential action on each boundary and integrate its interior variables and normal links. Strict interior support makes each mark a bounded real multiplier inside the slab at fixed cutoff. The slab kernels are Hilbert–Schmidt. Reflection interchanges boundary arguments and inverts reversed links, preserving Haar and action. Its kernel is the adjoint, with the mark reflected as a whole. The mark itself need not be invariant. Trace Hölder in one direction gives

$$
\left|\operatorname{Tr}\prod_{i\ \mathrm{slabs}} A_i\right|
\le\prod_{i\ \mathrm{slabs}}
\left[\operatorname{Tr}\big((A_i^*A_i)^{N/(2D)}\big)\right]^{D/N}.
$$

The repeated factors use alternating orientations. For unmarked slabs the corresponding full partition is $Z_{\rm g}$. The exponents sum to one, so normalization is preserved at each step. Iterating in the other directions is legitimate since reflection preserves strict interior support along the remaining axes. The final exponent is $(D/N)^4=D^4/V$ per initial cell. Empty cells give normalized factor one.

Partition a fully repeated array at grid planes into disjoint cubes of $H$ consecutive sites. Each cube contains $k=(H/D)^4$ marks. A reflected interior interval stays between offsets $1$ and $D-1$. Thus every mark and its tree lie in one open cube, all its input faces are internal and different marks have disjoint supports. This includes $H=D$ and $N=2H$. No independence of adjacent slabs or boundary links is assumed.

### 3. Open chart normalization, lines 125–177 and 210–225

An $H$-cube has $h=4(H-1)H^3-H^4+1$ off-tree links. Setting its increasing-coordinate tree links to identity leaves product Haar on the other links by successive site rotations, including crossing links. Use the off-tree logarithms $X$ in the fundamental operator norm, with zero tree values, and let $BX$ denote their internal linear curl. Vanishing curl implies a gradient on the open cube, and zero tree values force that gradient to vanish. Thus $B$ is injective. Four entries per scalar row and at most six per column give $\|B\|^2\le24$. The open-chart mass

$$
G=\int e^{-\beta\|BX\|_2^2/2}
        \prod_{e\ \mathrm{off\ tree}}\frac{d^3X_e}{2\pi^2}
\ge(c\beta^{-3/2})^h
$$

uses the normalized Haar density at the identity. The Wilson collar quotient is one.

By (2) and disjoint support, a sufficiently small fixed tilt of the compressed terms consumes at most one quarter of the internal action. On $\beta E_{\rm box}>A H^4$ the remaining weight is bounded by $e^{-A H^4/4}e^{-\beta E_{\rm box}/2}$. In the open-box Haar integral fix the last-direction forest and change transverse links in later slices into mixed-face differences. Repeat on the base slice. This produces $h$ independent Haar face variables for the pure upper integral after dropping other deficits. Thus the bad part is bounded by

$$
e^{-A H^4/4}(C\beta^{-3/2})^h\le G e^{-c_A H^4}
$$

for $A$ sufficiently large. Only the scalar action remains when using this change of variables.

The increasing-tree filling interchanges one extra step with at most $3(H-1)$ later steps, with bounded face multiplicity. Squared link chord is at most $C H E_{\rm box}$. The good part therefore lies in $\max_e|X_e|\le d=C_A H^{5/2}/\sqrt\beta$. The product of the four fundamental exponentials on a face has remainder at most $C d^2$ after its constant and linear terms. Since $\sqrt\beta d^2\le C_A/H$ and $2E_f=\|1-U_f\|^2$,

$$
\left|\beta E_f-\tfrac12\beta|(BX)_f|^2\right|
\le \frac{C_A}{H}\left(1+\tfrac12\beta|(BX)_f|^2\right).
$$

Summing gives an additive $C_A H^3$ and precision change of relative size $C_A/H$. Scaling the $3h$ real coordinates costs at most $C_A H^3$ in log mass. The Haar density costs at most $C H^4 d^2$ there.

For the partition lower bound use the larger precision on the full log chart. Every scalar link coordinate is a sum of curl entries with squared coefficient norm at most $C H$ by the same filling. Its Gaussian variance is at most $C H/\beta$. The boundary coordinates $X_\partial$ number at most $C H^3$. Multiplying by $e^{-\beta^3|X_\partial|^2/2}$ costs in log mass at most

$$
\tfrac12\log\det(1+\beta^3\operatorname{Cov}(X_\partial))
\le C H^3\log(1+C\beta^2 H)\le C H^3\ell .
$$

All variances decrease and the boundary variances are at most $\beta^{-3}$ by diagonalizing the boundary covariance. Gaussian tails and a union bound leave at least half the mass inside radius $d$ on internal links and $\beta^{-1}$ on boundary links, since $\beta d^2/H=C_A^2 H^4$. Restrict every crossing link also to radius $\beta^{-1}$. Every crossing face then has only small links or tree identities and costs at most $C/\beta$ in action. The crossing Haar balls cost at most $C V\ell/H$ in log mass. Hence

$$
Z_{\rm g}\ge G^{V/H^4}\exp(-CV\ell/H).
$$

The cited open-chart bounds use only the size comparisons verified above. The lower integration region need not satisfy the energy cutoff of the upper comparison.

### 4. Endpoint frames and the joint Gaussian, lines 176–234

Align the small-tree root with the large frame at that site. The resulting frame changes at both endpoints differ from identity by at most $C H d$ by telescoping unitary products along paths of length at most $4(8s-1)$. The reflected tree has the same depth bound. If a path difference is multiplied by these two endpoint rotations, subtracting its original value costs at most $C H d\sqrt{E_f}$ by (2)'s single-face estimate. The rotations act on the whole difference. The common step cancels in the linear term, leaving the adjoint Lie algebra image of the oriented curl and a $C d^2$ error. Root alignment is legitimate separately on each output because its norm is invariant. This makes the linear map deterministic for a fixed list.

In the stack of $\sqrt{v_Q}\,\overline{\mathcal K}_Q$ each block of $A_{\rm box}$ has at most $C v_Q$ input face components with coefficients bounded by $C/\sqrt{v_Q}$. Its norm is bounded independently of the size. Disjoint inputs give the same bound for the stacked operator by summing the squared block estimates. For the remainder $\mathcal R$ use the same compression Cauchy–Schwarz bound on each block. Since $\sum_{Q\ \mathrm{in\ chart}} v_Q\le H^4$ and $\sum_{Q\ \mathrm{in\ chart}} E_Q\le E_{\rm box}$ in one repeated chart,

$$
\begin{aligned}
\beta\|\mathcal R\|^2
&\le C\beta(H^4 d^4+H^2 d^2 E_{\rm box})\\
&\le C_A(H^{14}+H^{11})/\beta
\le C_A(H^2+H^{-1}).
\end{aligned}
$$

This accounts for the cost once per chart. At reduced Gaussian precision $\beta(1-C/H)$,

$$
\operatorname{Cov}(\sqrt\beta\,BX)
=(1-C/H)^{-1}B(B^*B)^{-1}B^* .
$$

The matrix after the scalar is the orthogonal projection onto the curl range. The covariance of $\sqrt\beta A_{\rm box}BX$ is bounded by $C_1 1$ on at most $2\cdot12^2 k=288k$ real output coordinates, even with correlations between different marks. For its eigenvalues $\lambda_i$ and $4c C_1\le1/2$,

$$
\mathbb E\exp(2c\beta\|A_{\rm box}BX\|^2)
=\prod_{i\ \mathrm{covariance\ modes}}(1-4c\lambda_i)^{-1/2}
\le2^{144k}.
$$

Use $\|A_{\rm box}BX+\mathcal R\|^2\le2\|A_{\rm box}BX\|^2+2\|\mathcal R\|^2$ on the chart before Gaussian extension. The remainder costs at most $C_A H^2$ in the exponent. Including the bad part gives at most $G\exp(C H^3+C k)$ per cube. Drop crossing factors in the numerator and divide by the lower comparison. The log cost per initial mark is bounded by

$$
C\frac{D^4}{V}\frac{V}{H^4}
       \left(H^3\ell+(H/D)^4\right)
=C(1+D^4\ell/H)\le C'(1+s^4\ell/H).
$$

Ordinary Hölder over the bounded number of lists from §2 reduces the allowed tilt by a fixed factor. The support overlap bound is paid here. The chart entropy can stay bounded for growing $s$, for example along allowed powers with $s^4\le H/\ell$.

### 5. Large-energy part and the probability estimate, lines 236–276

A face in the union $F$ of an $i$-term sublist occurs at most $b_0$ times by the site hypothesis. The energy-box bound (6) applies to distinct faces since $8\mid N$. Choose $2c'b_0$ at most its allowed tilt. On the selected high-energy events,

$$
\begin{aligned}
\mathbb E_{\rm g}\prod_{Q\ \mathrm{sublist}}
 e^{c'\beta E_Q}\mathbf1_{\{\beta E_Q>A_0 v_Q\}}
&\le\exp\left(C_2|F|-c'A_0\sum_{Q\ \mathrm{sublist}}v_Q\right)\\
&\le e^{-i}
\end{aligned}
$$

when $c'A_0\ge6C_2+1$, by $|F|\le6\sum_{Q\ \mathrm{sublist}} v_Q$ and $v_Q\ge1$. In the first line spend another $c'\beta E_Q$ to pay for each indicator. Each tilted energy-tail factor is bounded by one plus its marked exponential, giving total cost at most $(1+e^{-1})^j\le e^j$. Cauchy–Schwarz combines the two moments at half the smaller tilt and gives (1).

If every listed norm exceeds $\lambda u$, the argument of the tilt in (1) is at least $c\lambda^2j\beta u^2s^4$. The ratio of the log cost to $j\beta u^2s^4$ for $j>0$ is bounded by

$$
C\left(\frac{1}{\beta u^2s^4}+\frac{\ell}{\beta u^2 H}\right)\longrightarrow0.
$$

The first scale hypothesis also gives $\beta u^2s^4/\log\beta\to\infty$. This proves (4). When $\beta u^2$ has a fixed positive upper bound, each alternative energy excursion supplies $A_0 v_Q$ in $\beta Y_Q$, so the same estimate holds with the constant reduced according to that upper bound. The empty list is immediate. Arbitrary field-dependent witness searches and the signed physical-source comparison are outside the estimate.

## Submitted checker rerun

I ran the committed checker directly.

```sh
git show 51e09bf306fc50d1b19bca7476232312e0632c5e:n1/research/november_majorana_transfer_20261201/check_wilson_curvature_moments_dec16.py | python3 -I -B -
```

```text
{'offset': 1440, 'mirror': 2520, 'interior': 10080, 'count': 48, 'even': 48, 'amortization': 144, 'tree': 28, 'precision': 28, 'orthogonal': 28, 'tree independence': 28, 'contraction': 436, 'simultaneous': 16, 'joint complement': 16, 'curl': 72, 'unitarity': 72, 'frame cancellation': 72, 'quadratic cost': 72, 'relative path': 72, 'chart': 62, 'error': 62, 'lower ball': 62, 'cost': 9, 'endpoint': 3}
15418 exact checks passed
```

## Independent exact diagnostic

For the reflection step I enumerated binary configurations on a periodic four-by-two lattice with a reflection-invariant base factor and asymmetric marks of ordered corners. The unnormalized eighth power is compared with the product of the eight reflected partition integrals. This finite test permits different marks and empty cells.

The second calculation uses exact unit quaternions with scalar entry $(1-t^2)/(1+t^2)$ and vector entry $2t/(1+t^2)$ times a signed axis for the rational parameter $t$. The axis labels in the code describe Lie algebra directions of the link values. Products are noncommutative. I checked the full represented difference, including a cancelling prefix or suffix, reversed orientations, and two independently changing endpoint frames. The frame bound is tested against the energy of the original face.

For the covariance test the open three-dimensional grid of $q$ by two by two sites has $q-1$ cubes. The two end faces of each cube give the axial difference row. Its other four faces occur in no other cube. The code projects onto the orthogonal complement of these cube boundaries, of dimension $4q-3$ by the edge count minus the tree. The $q$ selected transverse faces are disjoint and have correlated Gaussian outputs. I checked the determinant bound including independent output signs. The final tests check the chart exponent, both error powers and the energy-sublist expansion. These finite diagnostics support the computations above.

```python
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb,prod
from sympy import Matrix,eye,zeros,diag,Rational as R

tests = Counter()
def check(key,yes):
    assert yes,key
    tests[key] += 1

# Binary 4-by-2 torus. Ordered corner marks can break each reflection.
cells = list(product(range(4),range(2)))
corners = list(product(range(2),repeat=2))
def partition(marks):
    z = 0
    for state in product((0,1),repeat=8):
        w = 1
        for (x,y),(mark,a,b) in zip(cells,marks):
            values = [state[2*((x+(i^a))%4)+((y+(j^b))%2)]
                      for i,j in corners]
            p,q,r,s = values
            w *= 1+(p==s)+(q==r)
            if mark:
                w *= 1+(p+2*q+3*r+5*s+mark*(p+3*s+1))%7
        z += w
    return z
repeat = {}
for x,y in cells:
    for m in range(4):
        repeat[x,y,m] = partition([(m,(i-x)%2,(j-y)%2) for i,j in cells])
strict = 0
for seed in range(20):
    marks = [(seed*(i+1)+i*i+3*j+seed//4)%4 for i,j in cells]
    lhs = partition([(m,0,0) for m in marks])**8
    rhs = prod(repeat[x,y,m] for (x,y),m in zip(cells,marks))
    check("reflected trace",lhs<=rhs)
    strict += int(lhs<rhs)
check("strict",strict>0)

# Exact SU(2) paths. Rigid rotations are adjoint images of unit quaternions.
def mul(a,b):
    s,x,y,z = a
    t,u,v,w = b
    return (s*t-x*u-y*v-z*w,s*u+x*t+y*w-z*v,
            s*v-x*w+y*t+z*u,s*w+x*v-y*u+z*t)
def star(a):
    return (a[0],-a[1],-a[2],-a[3])
def rotate(a):
    return Matrix.hstack(*(Matrix(mul(mul(a,(0,*v)),star(a))[1:])
                           for v in eye(3).tolist()))
def norm(A):
    return sum(x*x for x in A)
def cross(x,y,z):
    return Matrix([[0,-z,y],[z,0,-x],[-y,x,0]])
def path(word,t):
    q = (1,0,0,0)
    for i in word:
        v = eye(3)[:,abs(i)-1]*(1 if i>0 else -1)
        q = mul(q,((1-t*t)/(1+t*t),*(2*t*v/(1+t*t))))
    return q
def inverse(word):
    return [-i for i in word[::-1]]
for t in (R(1,16),R(1,64),R(1,256)):
    for L in (1,3,7):
        left = rotate(path(([1,-2,3]*L)[:L],t))
        right = rotate(path(([-3,1,2]*L)[:L],t))
        check("tree length",max(norm(left-eye(3)),norm(right-eye(3)))<=32*L**2*t**2)
        for prefix,suffix in (([],[]),([-1],[]),([],[3])):
            for flip in (False,True):
                a = prefix+[1,2]+suffix
                b = prefix+[2,-3]+suffix
                if flip:
                    a,b = inverse(a),inverse(b)
                u,v = path(a,t),path(b,t)
                E = 1-mul(u,star(v))[0]
                A = rotate(u)-rotate(v)
                B = left*A*right
                curl = (-1 if flip else 1)*4*t*cross(1,0,1)
                check("represented chord",norm(A)==8*E*(2-E)<=16*E)
                check("common step",norm(A-curl)<=64000*t**4)
                check("frame",norm(B-A)<=128*L**2*t**2*norm(A))
                check("combined",norm(B-curl)<=128000*t**4+4096*L**2*t**2*E)
                check("unitarity",norm(B)==norm(A))

# Open q-by-2-by-2 complex of sites. Its q-1 cubes give curl relations.
for q in range(2,8):
    B = zeros(q-1,q)
    for i in range(q-1):
        B[i,i],B[i,i+1] = -1,1
    U = eye(q-1)
    D = Matrix.hstack(B,U,-U,U,-U)
    P = eye(D.cols)-D.T*(D*D.T).inv()*D
    check("curl rank",P.trace()==4*q-3 and D*P==zeros(q-1,D.cols))
    check("projection",P==P.T and P*P==P)
    for seed in range(5):
        A = diag(*[(-1)**((i+seed*i*i)//3) for i in range(q)]).row_join(
            zeros(q,4*(q-1)))
        C = A*P*A.T
        check("correlation",C[0,q-1]!=0 and A*A.T==eye(q))
        check("complement",eye(q)-C==(A-A*P)*(A-A*P).T)
        for t in (R(1,4),R(1,2)):
            check("Gaussian", (eye(q)-t*C).det()>=(1-t)**q)

for s,k,h in product((1,2,4,32),(1,2,4,16),(2,6,10)):
    D = 32*s
    H = k*D
    N = h*H
    for ell in (3,17,101):
        debit = F(1,(N//D)**4)*(N//H)**4*(H**3*ell+k**4)
        check("chart aggregation",debit==1+F(D**4*ell,H))
    for beta in (H**12,H**12+37,(2*H)**12-1):
        check("both errors",F(H**14+H**11,beta)<=H**2+F(1,H))
        check("precision",F(H**10,beta)<=F(1,H**2))
for j in range(41):
    check("large energy",sum(comb(j,i)*F(1,2**i) for i in range(j+1))==
          F(3,2)**j<=2**j)
print(dict(tests))
print(sum(tests.values()),"exact checks passed")
```

```text
{'reflected trace': 20, 'strict': 1, 'tree length': 9, 'represented chord': 54, 'common step': 54, 'frame': 54, 'combined': 54, 'unitarity': 54, 'curl rank': 6, 'projection': 6, 'correlation': 30, 'complement': 30, 'Gaussian': 60, 'chart aggregation': 144, 'both errors': 144, 'precision': 144, 'large energy': 41}
905 exact checks passed
```

Signed by OpenAI Codex GPT-6 /root/rate_review, under Li Botao.
