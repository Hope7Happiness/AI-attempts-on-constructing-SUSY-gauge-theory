# Technical review of root averaging in the Wilson curvature estimate

Issue [#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), `november-majorana-source-pressure-20261201`. Wilson–Majorana C14 and C18 at B08, D01 and E07. Human operator Li Botao. Manuscript and submitted checker by OpenAI Codex GPT-6 `/root`. Distinct internal technical AI review by OpenAI Codex GPT-6 `/root/rate_review`, 16 December 2026, UTC.

## Verdict

**Accepted as corrected at `440eb32ca922a95ef21a5dc071ba38b8eb56fafd`.** The revision resolves the overstatement I found in the initial submission. The enlarged chart gives the stated moment bound for deterministic lists, the simultaneous failure bound for specified cells and the conditional gap and Pfaffian sign. The sign uses the pinned untwisted index input. No claim that all cells pass with high probability follows without a further volume estimate.

I authored neither the manuscript nor its checker. I previously reviewed the upstream curvature moment estimate. This is an internal AI review without a grade or Lean elaboration. I ran the submitted 431,181 checks at both pins. My independent diagnostic passed 51,128 exact checks.

## Immutable Git metadata

Reviewed subject `n1/research/november_majorana_transfer_20261201/wilson_tree_roots_dec16.md`. The initial submission adds the proof and checker to its parent. The correction changes only the scope sentence in the proof, leaving the checker byte-identical. The input-main diff also contains the four preceding curvature results and checkers. SHA-256 covers raw Git payloads.

| Revision | Commit | Tree | SHA-256 of commit | SHA-256 of tree |
|---|---|---|---|---|
| Input main | `663477021a165941173251130af3282fbbb93757` | `30497a304a520c2f676bada9f954cf9141f4586e` | `f9ee7fa18b1a9b4efe58da13eedeb8bc37622f431506b16b96e0176d1a686bb4` | `80098ce563fac697ae10eb7a5fb055c737dab3c9d7166191db56e424faf61aa0` |
| Curvature moments | `51e09bf306fc50d1b19bca7476232312e0632c5e` | `455667e1fd12c41d9c2403374c1e4114276f738b` | `832e6fa3fe530da992901182c34ea6e2052510b0754c562e296152f36daa610b` | `c04d3caf77e2edf62986fd1e4d24f4704fd722edbb583905e5f949499246c241` |
| Reflected sign test | `518587c57377030ff62ad3b16b6d63e2a5d9fe90` | `86b78bd9fcedce4cca84be80e33be52d143aa464` | `0064ca47e3c6e3b8673b0914625b4d756b3d3bafbe2a3c48a06090aa89c0c2b1` | `c8747d27ab12116e4c22f603ff3a827616949b42919f1fd279359f15866a0497` |
| Curvature products | `59d34f4f06c4acc6d824b9d87139602e0e1962e4` | `ea9c386bff6b9c283230e9a8d42a7785b209eb38` | `795c0356985019f74675256f93aab49b632dd05e713f372acec00af4b8a55f5b` | `124828e47f6c1b3c25e8a040eaa7ab98ccb60680d6fa8e57ba47995b8af82933` |
| Parent of the initial submission | `c5c259cdf38a1e19155d26d45e1ff0b84a35a1a9` | `00c89988a1a9bf46f61f7183b6607bad997737c0` | `8866f21e591c38bbfc4318b8866e41f6a24348b687c475cb2d974d32942326dd` | `5200a2af613b20fe1a3bff4144de56e6a5291b913787f6a08843f4153c3cecc7` |
| Initial submission, direct parent | `5874bea49aa2bddbbb845a487aa71e9b32dae49f` | `8e3f32294f60f9fe6ca1e6f13a5210452e6f69e7` | `46e3f0932f1275a18eda6de1ad89f1641ff59efd4365ff27bd5ae13e3aac6325` | `58b22b52600c0319b119fb5f7a698bf0bca5f06e3b8426f4b44da0e13529351d` |
| Reviewed revision | `440eb32ca922a95ef21a5dc071ba38b8eb56fafd` | `b5cff35b2ea25a581524ca5c645d93d226da0220` | `ef97a5ef04bb75a085ca790c2405c36c8230013f15b834c559fe49a8eb26447f` | `7e78d9804dca56363c64bf7e81f5b78cc31cfcacf18d77e7db7e3dbdc3ecba6a` |

Reviewed commit `440eb32ca922a95ef21a5dc071ba38b8eb56fafd` and tree `b5cff35b2ea25a581524ca5c645d93d226da0220`. Parent commit `5874bea49aa2bddbbb845a487aa71e9b32dae49f` and tree `8e3f32294f60f9fe6ca1e6f13a5210452e6f69e7`. The initial submission had parent `c5c259cdf38a1e19155d26d45e1ff0b84a35a1a9` and tree of that parent `00c89988a1a9bf46f61f7183b6607bad997737c0`. Input main commit `663477021a165941173251130af3282fbbb93757` and tree `30497a304a520c2f676bada9f954cf9141f4586e`.

## Pinned inputs

I read the manuscript and checker at the two pins and checked the three direct proof inputs and the additional sources below. The parent label identifies the initial manuscript.

| File | Revision | Git blob SHA-1 | SHA-256 |
|---|---|---|---|
| `n1/research/november_majorana_transfer_20261201/wilson_tree_roots_dec16.md` | `440eb32ca922a95ef21a5dc071ba38b8eb56fafd` | `9e89e8725704d20df0374de2f17a311ef8a93257` | `9e7fe32291e71d5eb175a2c3bdad78ba21c0daefb604f7b32bd8faee80d1ab92` |
| `n1/research/november_majorana_transfer_20261201/wilson_tree_roots_dec16.md` (parent) | Initial submission | `e1c9735bd98f57e9207c7ea57702a914a35c4762` | `2baa69e556417f18e43734bafbeda87d06e080a1c4f012d69e504e7b85a68e1e` |
| `n1/research/november_majorana_transfer_20261201/check_wilson_tree_roots_dec16.py` | `440eb32ca922a95ef21a5dc071ba38b8eb56fafd` | `023345cb86c4256daf68a353973fc042361cde7c` | `b90fd623c84c8517e683971d0c0f69034248b6817783f19b8a7602ecc11a4f02` |
| `n1/research/november_majorana_transfer_20261201/wilson_curvature_moments_dec16.md` | `51e09bf306fc50d1b19bca7476232312e0632c5e` | `ec5eb99a596247421947407c622f763b7bdd33bd` | `5caf43a42dc89eb1d084c130ec15eac5e23584ddadafc97c8e9ff9b55308ab74` |
| `n1/research/november_majorana_transfer_20261201/wilson_curvature_sign_dec16.md` | `518587c57377030ff62ad3b16b6d63e2a5d9fe90` | `b9f9684dd23ea435779f8152d675fe1320702ab3` | `b0197ee3471251268322e6fee92d38b9a3a471b97f374bf2f8598203d9f14d1f` |
| `n1/research/joint65_20261211/creutz_response_dec12.md` | `663477021a165941173251130af3282fbbb93757` | `a9e8d13e15d12ecf0e5cbad2e574240345787795` | `b37bbef3c3771b7180660c3abae8f1408bbfaf7eba63cb78ce27bd0cc9e6e608` |
| `n1/research/joint65_20261211/averaged_curvature_count_dec12.md` | `663477021a165941173251130af3282fbbb93757` | `4c5a5a08ba7912aea4124441828933f82f5d63ab` | `511ed39e54005b4c586796de05354df887cf1def6d4a1d295b73d385ba2b079c` |
| `n1/research/joint65_20261211/wilson_thermal_tails_dec12.md` | `663477021a165941173251130af3282fbbb93757` | `bdd92061d8a44a6f38bc55222cb440319b45cd2e` | `2d55f83fffffbeebbd82f47e1cf973fa1033ff5bc1e420502834979b804de58c` |
| `n1/research/november_majorana_transfer_20261201/wilson_energy_boxes_dec15.md` | `663477021a165941173251130af3282fbbb93757` | `b1bcef7376f87e88649e32644270481923556a33` | `ba66d52c7f9ac4c406a49c94698acd77ba4099f01bb879afa22f43e8ef2162bc` |
| `n1/research/november_majorana_transfer_20261201/wilson_restricted_sign_dec12.md` | `663477021a165941173251130af3282fbbb93757` | `14f86db51fda6831c02d9430ae7229d6d4124eb2` | `17f9bc63989d814890a32929ba13d7dab12f6288d50309efd6ae4222cc6f283a` |
| `n1/research/overlap_adjoint_20261205/nonabelian_center_index.md` | `663477021a165941173251130af3282fbbb93757` | `2d17682fdcb527df320e3797973cdd1b4a13802c` | `f9006f4364c8042322b34c7e2c1625b6094b1d622faf66d7c3068d61c013cdde` |
| `n1/research/overlap_adjoint_20261205/quantitative_normalization.md` | `663477021a165941173251130af3282fbbb93757` | `1c0b440b9dcc571ae4941fc828af3ff8a3554c9d` | `cda0a113fefa2af668108ba4b8bef181db24f0164b7d3d79c4b8e750eb23d45e` |
| `n1/research/overlap_adjoint_20261205/gauge_weight.md` | `663477021a165941173251130af3282fbbb93757` | `b48862a87ad76d1e70707bb647f582671a73238f` | `a9a6ae89ee618ed675866a1e5916a867cd9c7c1aa22da1280ae411bb007a191b` |

I ran the following from the repository root.

```sh
git log -1 --format='%H %T %P' 663477021a165941173251130af3282fbbb93757
git log -1 --format='%H %T %P' 51e09bf306fc50d1b19bca7476232312e0632c5e
git log -1 --format='%H %T %P' 518587c57377030ff62ad3b16b6d63e2a5d9fe90
git log -1 --format='%H %T %P' 59d34f4f06c4acc6d824b9d87139602e0e1962e4
git log -1 --format='%H %T %P' c5c259cdf38a1e19155d26d45e1ff0b84a35a1a9
git log -1 --format='%H %T %P' 5874bea49aa2bddbbb845a487aa71e9b32dae49f
git log -1 --format='%H %T %P' 440eb32ca922a95ef21a5dc071ba38b8eb56fafd
git diff --name-status 663477021a165941173251130af3282fbbb93757 440eb32ca922a95ef21a5dc071ba38b8eb56fafd
git diff --name-status c5c259cdf38a1e19155d26d45e1ff0b84a35a1a9 5874bea49aa2bddbbb845a487aa71e9b32dae49f
git diff 5874bea49aa2bddbbb845a487aa71e9b32dae49f 440eb32ca922a95ef21a5dc071ba38b8eb56fafd
python3 -I -B - <<'PY'
from hashlib import sha1,sha256
from subprocess import check_output
def git(*args):
    return check_output(["git",*args])
base = "663477021a165941173251130af3282fbbb93757"
moments = "51e09bf306fc50d1b19bca7476232312e0632c5e"
sign = "518587c57377030ff62ad3b16b6d63e2a5d9fe90"
products = "59d34f4f06c4acc6d824b9d87139602e0e1962e4"
penalty = "c5c259cdf38a1e19155d26d45e1ff0b84a35a1a9"
parent = "5874bea49aa2bddbbb845a487aa71e9b32dae49f"
subject = "440eb32ca922a95ef21a5dc071ba38b8eb56fafd"
wilson = "n1/research/november_majorana_transfer_20261201/"
joint = "n1/research/joint65_20261211/"
overlap = "n1/research/overlap_adjoint_20261205/"
def details(kind,oid):
    data = git("cat-file",kind,oid)
    assert sha1((kind+" "+str(len(data))+"\0").encode()+data).hexdigest()==oid
    return sha256(data).hexdigest()
pins = (base,moments,sign,products,penalty,parent,subject)
for earlier,later in zip(pins,pins[1:]):
    assert git("rev-parse",later+"^").decode().strip()==earlier
for pin in pins:
    tree = git("rev-parse",pin+"^{tree}").decode().strip()
    print(pin,tree,details("commit",pin),details("tree",tree))
for pin,name in ((subject,wilson+"wilson_tree_roots_dec16.md"),
                 (parent,wilson+"wilson_tree_roots_dec16.md"),
                 (subject,wilson+"check_wilson_tree_roots_dec16.py"),
                 (moments,wilson+"wilson_curvature_moments_dec16.md"),
                 (sign,wilson+"wilson_curvature_sign_dec16.md"),
                 (base,joint+"creutz_response_dec12.md"),
                 (base,joint+"averaged_curvature_count_dec12.md"),
                 (base,joint+"wilson_thermal_tails_dec12.md"),
                 (base,wilson+"wilson_energy_boxes_dec15.md"),
                 (base,wilson+"wilson_restricted_sign_dec12.md"),
                 (base,overlap+"nonabelian_center_index.md"),
                 (base,overlap+"quantitative_normalization.md"),
                 (base,overlap+"gauge_weight.md")):
    oid = git("rev-parse",pin+":"+name).decode().strip()
    current = git("rev-parse",subject+":"+name).decode().strip()
    assert (oid!=current)==(pin==parent)
    if name.endswith(".py"):
        assert oid==git("rev-parse",parent+":"+name).decode().strip()
    print(pin,name,oid,details("blob",oid))
PY
```

## Analytical checks

### 1. Scope correction at lines 22–26

For periodic gauge links on side $N$ take $V=N^4$, $\beta=4/g^2$, $\ell=1+\log\beta$ and $H$ the largest power of two at most $\beta^{1/9}$. Then $H^9\le\beta<(2H)^9$. In the initial manuscript lines 22–23 imported all of local moments (3), including the intermediate estimate at its lines 196–198. At $\beta=H^9$ that estimate would require

$$
H^4(H^{10}/\beta+H^7/\beta)=H^5+H^2\le C H^2 .
$$

The ratio $H^3+1$ is unbounded. I reported this issue. The revised lines retain the linear decomposition and final error bound in that equation, explicitly replacing the intermediate estimate by the new (4). Its controlling term satisfies $H^{11}/\beta\le H^2$. The remaining proof below checks this replacement with the selected tree. The upstream estimate at its original chart size is unaffected.

### 2. Simultaneous root bounds, lines 59–107

Take one open cube of $H$ sites per axis, with no wrapping edges. For each root the last differing coordinate gives a unique parent and the distance to the root strictly decreases. Thus the paths in increasing axis order form a tree. For an internal forward edge $e$ based at $x$ in axis $i$, inserting this step after the tree path to $x$ and moving it past all later runs produces the swap list $\mathcal F(e)$. Every step interchange is multiplication by a conjugated elementary face or its inverse. Telescoping uses unitarity, including for a negative later run. The collinear part cancels exactly against the tree path from the endpoint.

Write $E_f=1-\operatorname{tr}_{\mathbf 2} U_f/2=|1-U_f|^2/2$ for the fundamental deficit at a face $f$, $E_{\rm box}$ for their internal sum, and $U_e$ for the tree-gauged link. Here $|\cdot|$ is the fundamental operator norm. Different axes or different levels give different swapped faces. Therefore

$$
|1-U_e|^2
\le |\mathcal F(e)|\sum_{f\in\mathcal F(e)\ \mathrm{swaps}}2E_f
\le6H\sum_{f\in\mathcal F(e)\ \mathrm{swaps}}E_f\le6H E_{\rm box}.
$$

For a face of axes $i<j$ with lower $j$ coordinate $k-1$ in zero-based indexing, $1\le k<H$, count pairs of roots and forward edges. Below axis $j$ the initial coordinates are fixed by the face, and the root has $H^{j-1}$ choices. Above $j$ the root is fixed and the initial coordinates have $H^{4-j}$ choices. On axis $j$ the two coordinates must lie on opposite sides of level $k$, in $2k(H-k)$ ordered ways. Thus the exact mean number of uses is

$$
\frac{H^{j-1}2k(H-k)H^{4-j}}{H^4}
=\frac{2k(H-k)}H\le\frac H2 .
$$

Consequently the mean of $\sum_{e\ \mathrm{internal}}|1-U_e|^2$ over roots is at most $3H^2 E_{\rm box}$. One root attains at most this mean and also obeys the maximum bound, which holds for every root. This proves (2), with slack. Only the integrated upper estimate selects a root according to the field.

### 3. Tree coordinates and Gaussian mass, lines 109–148

The internal edge count is $4(H-1)H^3$, giving $h=4(H-1)H^3-H^4+1$ off-tree links. Fixing a tree on the group first trades its links for the transports from its root. Ordering vertices by distance makes each step a Haar translation or inversion. At these transports fixed, every remaining link changes by left and right unitary multiplication, including crossing links between two cubes. The product Haar law is preserved. The energy and squared compressed norms in the rectangle frames are unchanged.

For the Gaussian integral $G$, let $X$ be the real Lie algebra array vanishing on the first tree and $B$ the oriented linear face curl. To impose zeros on the second tree subtract the vertex gradient obtained by integrating $X$ along its paths. This preserves $BX$ and has integer coefficients on the independent link coordinates. Returning to the first tree subtracts another gradient. Their sum vanishes on a spanning tree and so vanishes everywhere. Both changes are integral inverses, giving determinant of absolute value one in each color. The linear swap identity expresses each $X_e$ as a sum of at most $3H$ distinct signed curls. Thus $B$ is injective on each tree slice, and $G$ is identical for all choices. This determinant assertion concerns the linear Gaussian coordinates only.

Four entries per curl row and at most six per column give $\|B\|^2\le24$. With the normalized Haar density at zero $1/(2\pi^2)$ this implies

$$
G=\int e^{-\beta\|BX\|_2^2/2}
     \prod_{e\ \mathrm{off\ tree}}\frac{d^3X_e}{2\pi^2}
\ge (c\beta^{-3/2})^h .
$$

There are $h$ independent Haar face coordinates for an upper bound. Fix all links along the last axis by a forest. Each later transverse edge is replaced by its difference with the preceding slice, giving one mixed face. Recurse on the first slice. The one-dimensional base has zero off-tree links. With $A$ a sufficiently large fixed constant, the radial one-face integral at $\beta/2$ and the preceding lower bound give

$$
\int_{\beta E_{\rm box}>AH^4} e^{-3\beta E_{\rm box}/4}\,dU_{\rm box}
\le e^{-AH^4/4}(C\beta^{-3/2})^h\le G e^{-c_A H^4}.
$$

Here $dU_{\rm box}$ denotes product probability Haar on internal links. Only the counting step of open charts (2) is needed. Its earlier small-field precision estimate is replaced below.

### 4. Nonlinear comparison and many marks, lines 133–211

Take $2H\mid N$, $32s\mid H$ and $D=32s$. In one fully repeated array a cube has $k=(H/D)^4$ disjoint rectangles $Q$, each of volume $v_Q$ and internal energy $E_Q$. Write $\overline{\mathcal K}_Q$ for the compression of the prescribed signed path differences onto constant spin-color columns in the rectangle's own tree frame, after removing the flat seam. Each column embedding uses $v_Q^{-1/2}$. There are at most $Cv_Q$ local terms and bounded repetitions of a face. For a path interchange at $f$ the adjoint chord is at most $2|1-U_f|=\sqrt{8E_f}$. Thus Cauchy–Schwarz gives

$$
v_Q\|\overline{\mathcal K}_Q\|_{\rm HS}^2\le C E_Q,\qquad
\sum_{Q\ \mathrm{in\ box}}v_Q\|\overline{\mathcal K}_Q\|_{\rm HS}^2
\le C E_{\rm box}.
$$

This proves local moments (2) and pays for the tilt on the large-energy region above. On $\beta E_{\rm box}\le AH^4$ dominate the positive integral by the sum over all $H^4$ roots, restricting each summand to (2). A strict partition of the fields is unnecessary. For each fixed root, principal logarithms exist by the uniform chord bound. The comparable chord and logarithm give

$$
\max_e|X_e|\le d=C_A H^{5/2}/\sqrt\beta\le C_A H^{-2},\qquad
\|X\|_2^2\le C_A H^2 E_{\rm box}\le C_A H^6/\beta.
$$

For the oriented product around a face use the path $U_f(t)$ with each link replaced by the exponential of $t$ times its signed logarithm. Its derivative at zero is $(BX)_f$. Unitarity at real $t$ and the second derivative product rule imply

$$
\begin{aligned}
|U_f(1)-1-(BX)_f|
&\le\tfrac12\left(\sum_{e\ \mathrm{on}\ f}|X_e|\right)^2
\le 2\sum_{e\ \mathrm{on}\ f}|X_e|^2,\\
\sum_{f\ \mathrm{internal}}|U_f(1)-1-(BX)_f|^2
&\le 96d^2\|X\|_2^2.
\end{aligned}
$$

The constant uses four edges per face and at most six incidences per edge. The triangle inequality for the stacked quaternion coordinates yields

$$
\left|\sqrt{2E_{\rm box}}-\|BX\|_2\right|
\le C d\|X\|_2\le C_A H^{7/2}\beta^{-1/2}\sqrt{E_{\rm box}}
\le (C_A/H)\sqrt{E_{\rm box}}.
$$

Rearrangement proves (3) also for zero energy. In particular this comparison sums squared errors before replacing the individual link norms by their maximum.

Each path has length at most three. The same second derivative calculation applies in the adjoint representation with a fixed factor, since an algebra commutator has norm at most twice the algebra norm. For a difference of two paths the common step cancels in the first derivative. The remaining linear term is the adjoint image of a signed face curl. The squared error summed over all occurrences is at most $C d^2\|X\|_2^2$ by bounded link incidence. This includes reversed paths, backtracks and taking the Hermitian part.

Choose the rectangle frame to agree with the box frame at the rectangle root. The residual endpoint rotations differ from identity by at most $CHd$, by telescoping their paths. Apply these rotations to the entire path difference. This adds at most $CHd\sqrt{E_f}$ per term. A common rotation of the root leaves the Hilbert–Schmidt norm unchanged. After multiplying the compressed entries by $\sqrt{v_Q}$ the coefficients in each summation have size at most $C/\sqrt{v_Q}$. By Cauchy–Schwarz the squared block error costs at most a fixed multiple of the sum of squared path errors. The corresponding linear map $A_{\rm box}$ has bounded operator norm because its different blocks use disjoint input sets. Thus the stacked error $\mathcal R$ satisfies

$$
\begin{aligned}
(\sqrt{v_Q}\,\overline{\mathcal K}_Q)_{Q\ \mathrm{in\ box}}
&=A_{\rm box}BX+\mathcal R,\qquad \|A_{\rm box}\|\le C,\\
\beta\|\mathcal R\|^2
&\le C\beta d^2(\|X\|_2^2+H^2E_{\rm box})
\le C_A\beta\frac{H^5}{\beta}\frac{H^6}{\beta}
\le C_A H^2 .
\end{aligned}
$$

Only now remove the selection indicator for each root and extend the Gaussian integral. The density ratio $(\sin |X_e|/|X_e|)^2$ is at most one. At precision $\beta(1-C_A/H)$ the mass ratio to $G$ is $(1-C_A/H)^{-3h/2}\le e^{CH^3}$. The covariance of $\sqrt\beta BX$ equals

$$
(1-C_A/H)^{-1} B(B^*B)^{-1}B^*\le 2\,1
$$

by the orthogonal projection property. The covariance of the linear output is bounded by $C_1 1$ on at most $288k$ real coordinates, since the matrices are complex of size twelve. For $4cC_1\le1/2$, the exponential moment with tilt $2c$ on the squared linear output is bounded by $2^{144k}$. Doubling the squares before this integration costs at most $e^{C_AH^2}$ for the error. Including all roots and the large-energy part gives

$$
G\left(e^{-c_AH^4}+H^4 e^{CH^3+C_AH^2}2^{144k}\right)
\le G e^{CH^3+Ck}.
$$

The Gaussian bounds hold on each fixed tree after extension. No Gaussian law for a field-selected tree has been used.

### 5. Lower comparison at a fixed corner, lines 213–269

Use precision $\beta(1+C/H)$ with $C\ge1$. The mass change costs at most $CH^3$ in the log. A real link coordinate sums at most $3H$ distinct signed curls. The curl covariance is bounded by $\beta^{-1}1$, so its link variance is at most $3H/\beta$. For the off-tree coordinates $X_\partial$ incident to the boundary, multiplication by $e^{-\beta^3\|X_\partial\|_2^2/2}$ costs

$$
\tfrac12\log\det(1+\beta^3\operatorname{Cov}(X_\partial))
\le C H^3\log(1+3H\beta^2)\le C H^3\ell
$$

by the diagonal product bound. Adding this positive precision decreases the covariance. Each eigenvalue $\lambda$ of the boundary marginal covariance becomes $\lambda/(1+\beta^3\lambda)\le\beta^{-3}$.

Under this normalized penalized Gaussian the three failure probabilities for the restrictions in §4 are bounded in sum by

$$
C H^4e^{-c\beta d^2/H}
+\frac{C H^5/\beta}{C_0H^6/\beta}
+C H^3e^{-c\beta}\longrightarrow0
$$

using coordinate Gaussian tails, Markov's inequality and $\beta d^2/H=C_A^2H^4$. Hence at least half the mass remains. On this set the face Taylor error has squared norm at most $Cd^2H^6/\beta$. With relative loss $1/H$,

$$
\beta E_{\rm box}\le(1+1/H)\beta\|BX\|_2^2/2
+C(1+H)d^2 H^6
\le(1+1/H)\beta\|BX\|_2^2/2+CH^3 .
$$

The negative log of the Haar density ratio costs at most $C\|X\|_2^2\le C H^6/\beta$. The boundary multiplier is at most one and can be included in a lower bound. There are at most $CH^3$ crossing links and crossing faces per cube. Restricting each crossing link to its $\beta^{-1}$ ball costs at most $C\ell$ in log Haar volume. Each crossing face uses only these links and boundary links or tree identities, costing at most $C/\beta$ in the action. With $Z_{\rm g}$ the original pure partition, the result is

$$
Z_{\rm g}\ge
\left(G e^{-CH^3\ell}\right)^{V/H^4}
=G^{V/H^4}e^{-CV\ell/H}.
$$

### 6. Repetition, large energies and exceptional lists, lines 271–279

The two grid offsets $0,D/2$ in each axis allow every rectangle of side at most $8s$ sites to lie strictly inside a cell of $D$ bonds. For site overlap bound $b_0$ there are at most $b_0 D^4/s^4$ assignments per cell on one grid. Thus a bounded number of lists with at most one mark per cell suffices. The slab exponent $N/D$ is even. Trace Hölder with the adjoint slab alternating reflections gives power $(D/N)^4$ for each initially marked cell. Reflected path lists include their own reflected tree frames. There is no assumption of invariance of a single path list. After repetition there are $(H/D)^4$ disjoint marks per open cube, also at $H=D$ and $N=2H$.

In the upper bound, dropping crossing Wilson factors can only increase the positive integral. For one fully repeated array the normalized log cost, including the lower comparison, is at most

$$
\frac{V}{H^4}\left(CH^3+C(H/D)^4+CH^3\ell\right)
\le CV(\ell/H+D^{-4}).
$$

After multiplication by $D^4/V$ this is at most $C(1+s^4\ell/H)$ per marked cell. Hölder over the bounded list splitting changes the tilt by only a fixed factor.

For $i$ specified rectangles let $F$ be the union of their internal faces. Since $8\mid N$ eventually, energy boxes (6) applies. Choose $2c'b_0$ within its permitted tilt. Spending a second factor $c'\beta E_Q$ on each indicator gives

$$
\begin{aligned}
\mathbb E_{\rm g}\prod_{Q\ \mathrm{in\ sublist}}
e^{c'\beta E_Q}\mathbf1_{\{\beta E_Q>A_0v_Q\}}
&\le
\exp\!\left(C_2|F|-c'A_0\sum_{Q\ \mathrm{in\ sublist}}v_Q\right)\le e^{-i}.
\end{aligned}
$$

Here $\mathbb E_{\rm g}$ is the normalized pure expectation, $|F|\le6\sum_{Q\ \mathrm{in\ sublist}}v_Q$ and $c'A_0\ge6C_2+1$ suffices. Expanding over sublists of $j$ rectangles gives at most $(1+e^{-1})^j$. Cauchy–Schwarz with the compressed bound gives (1).

For $u>0$ satisfying $\beta u^2\min(s^4,H)/\ell\to\infty$, an exceedance of the compressed norm above $\lambda u$ at every listed rectangle, $\lambda>0$ fixed, costs at least $\lambda^2j\beta u^2s^4$ in the unscaled exponent of (1). The ratio of the log allowance to this cost is bounded by

$$
C_\lambda\left(\frac1{\beta u^2s^4}+\frac{\ell}{\beta u^2H}\right)\longrightarrow0 .
$$

This gives local moments (4). If $\beta u^2\le C_*$, a large-energy alternative supplies at least $A_0v_Q\ge(A_0/C_*)\beta u^2s^4$ on that rectangle, yielding the same conclusion with reduced constant.

### 7. Reflected cell application, lines 281–306

Use $N=nL$ with $n$ even, $H\mid L$, $8r\le L\le\beta$ and $r=\lceil u^{-1/2}\rceil$. Now $s$ is the largest dyadic integer at most $\beta^{1/32}$. Eventually $32s\mid H$, $32s\le\beta^{1/12}/2$ and $s^4\ge\beta^{1/8}/16\ge H$. In particular the deterministic small-rectangle estimate (3) of the sign test still applies at this $s$. Under $\beta u^2\le C_*$ and $\beta u^2H/\ell\to\infty$,

$$
\begin{aligned}
u^{-1}&=o((\beta H/\ell)^{1/2})
=o(\beta^{5/9}/\sqrt\ell),\\
r^4&\le16u^{-2}=o(\beta H/\ell),\qquad
r^3=o(\beta^{5/6}\ell^{-3/4}),\\
s^4/(\beta u)&\le\beta^{-7/8}u^{-1}\longrightarrow0,\qquad
s/r\le C_*^{1/4}\beta^{1/32-1/4}\longrightarrow0 .
\end{aligned}
$$

For $j$ specified distinct failures, fix one reflected witness in each cell. Of individual faces, wall sums and rectangle sums one type occurs $i\ge j/3$ times. Face multiplicity is at most four, and the fixed-width wall strip in a cube of $3r$ bonds contributes at most $Cr^3$ faces. The rectangle list has at most $Ci(r/s)^4$ terms and bounded site overlap because each cell uses only one allocation. Thus at the fixed threshold $\delta>0$ the log probability bounds are

$$
\begin{aligned}
-c\delta\beta i+Ci(1+r^3)&=-c\delta\beta i+o(\beta i),\\
-c\delta\beta i+Ci r^4(s^{-4}+\ell/H)&=-c\delta\beta i+o(\beta i).
\end{aligned}
$$

The second line uses $s^{-4}\le H^{-1}$. The union over at most $(C(L+1)^4)^j$ choices, including the sixteen orientations, costs $O(j\ell)$. This proves the claimed $e^{-c'\beta j}$ bound for specified cells.

For the all-pass implication take the forward allocation. On a site rectangle $P$ with $r$ through $2r$ sites per axis, its six-site enlargement meets at most two cells per axis. Each intersection fits inside a tested cube of $3r$ bonds. All paths have length at most three, so a face of an unassigned path touching $P$ lies in this enlargement and in a tested wall strip. Every assigned rectangle meeting $P$ contributes its full tested cost. With $B_0(x)$ the endpoint and good-rectangle costs of the sign test, bounded incidence gives $\sum_{x\in P\ \mathrm{sites}} B_0(x)^2\le C\delta$.

Write $K=\operatorname{Re}D_W^\eta(0)$ for the Hermitian part of the mass-zero Wilson matrix at seam $\eta$, $\mathcal K$ for the signed path remainder and $z$ for a spin-color column. Energy boxes (4) on $|z|$, $r^{-2}\le u$ and the covariant edge energy $2\langle z,Kz\rangle$ give, with the small-rectangle coefficient $\zeta>0$,

$$
|\langle z,\mathcal K z\rangle|
\le C\sqrt{\delta}\langle z,(K+u1)z\rangle
+C\zeta\langle z,Kz\rangle+C_\zeta s^4\|z\|^2/\beta
\le\tfrac1{10}\langle z,(K+u1)z\rangle .
$$

Choose $\delta,\zeta$ small first, then $\beta$ large. This holds also for flat unitary interpolations between real seams. For the Hermitian Wilson form $H_m=\mathrm{chir}\,D_W^\eta(m)$ at mass $m$, a unit column with $\|H_{-b}z\|\le b/2$ for $u\le b\le1$ would have $\langle z,Kz\rangle\le3b/2$ by the real part. The positive square at mass minus one then gives

$$
1-b/4\le1+\langle z,\mathcal K z\rangle
\le\|H_{-1}z\|^2\le(1-b/2)^2\le1-3b/4 ,
$$

which is impossible. This yields the gap at all sixteen real seams and along their Hermitian interpolation.

With $\sqrt{2\delta}<1/960$ every fundamental face lies strictly inside the pinned positive collar. The untwisted thermal index input gives negative complex rank $6V+\nu$ for $H_{-1}$ with $\nu\in4\mathbb Z$. The gap preserves that rank along the mass and seam paths. At real endpoints the original charge congruence with $J=C\,\mathrm{chir}$ compares $H_{-b}$ to $\mathrm{chir}$ of negative rank $6V$. The sign of $\operatorname{Pf}(-CD_W^\eta(-b))/\operatorname{Pf}(C)$ is therefore $(-1)^{6V}(-1)^{\nu/2}=1$. This invocation uses the index as a deterministic input. The pure Wilson gauge weight and Majorana charge divisor are unchanged.

## Submitted checker reruns

I ran the committed checker at the initial and corrected pins.

```sh
git show 5874bea49aa2bddbbb845a487aa71e9b32dae49f:n1/research/november_majorana_transfer_20261201/check_wilson_tree_roots_dec16.py | python3 -I -B -
git show 440eb32ca922a95ef21a5dc071ba38b8eb56fafd:n1/research/november_majorana_transfer_20261201/check_wilson_tree_roots_dec16.py | python3 -I -B -
```

Both runs gave the following identical output.

```text
{'tree': 353, 'distinct': 214616, 'boundary': 214616, 'coverage': 3, 'multiplicity': 1104, 'gradient': 16, 'vanish': 16, 'unimodular': 16, 'inverse': 16, 'curl': 16, 'mass': 16, 'action': 78, 'compression': 78, 'Gaussian': 78, 'Young': 78, 'cost': 78, 'side': 1, 'walls': 1, 'form': 1}
431181 exact checks passed
```

## Independent exact diagnostic

For open cubes of side two and three the first test generates noncommuting unit quaternions with a common integer denominator. It builds the actual root transports recursively and checks all edge chords, their root average and the existence of one simultaneous choice. The test uses exact integer numerators throughout.

The second test computes one-color Gaussian mass determinants from the full edge space on the two-site cube. In the code `gradient` is the incidence matrix with one vertex column removed, `curl` maps all edges to face circulations, and `B` keeps its off-tree columns. The tree rows of the reduced gradient have determinant of absolute value one. Concatenating the off-tree coordinate columns with the gradient gives an integer basis of determinant of absolute value one. In that basis the full matrix `lap` has lower right block equal to the square of the gradient Gram matrix. Its Schur complement is the off-tree curl Gram matrix since the curl kills gradients. This gives an independent determinant comparison and a rational covariance and boundary-penalty test.

The last tests compare the two remainder estimates and check the witness exponents on a dyadic sequence with the ceiling in $r$ retained. The finite checks complement the uniform arguments above.

```python
from collections import Counter
from itertools import product,combinations
from fractions import Fraction as F
from math import isqrt
import sympy as sp

counts=Counter()
def check(name,ok):
    assert ok,name
    counts[name]+=1

def step(x,i,d=1):
    return x[:i]+(x[i]+d,)+x[i+1:]
def mesh(H):
    sites=list(product(range(H),repeat=4))
    edges=[(x,i) for x in sites for i in range(4) if x[i]+1<H]
    faces=[(x,i,j) for x in sites for i,j in combinations(range(4),2)
           if x[i]+1<H and x[j]+1<H]
    return sites,edges,faces
def mul(u,v):
    a,b,c,d=u
    e,f,g,h=v
    return (a*e-b*f-c*g-d*h,a*f+b*e+c*h-d*g,
            a*g-b*h+c*e+d*f,a*h+b*g-c*f+d*e)
def inv(q):
    return (q[0],-q[1],-q[2],-q[3])
def norm2(q):
    return sum(x*x for x in q)
def length(x,y):
    return sum(abs(a-b) for a,b in zip(x,y))
def parent(x,r,order):
    i=next(i for i in order if x[i]!=r[i])
    y=step(x,i,1 if x[i]<r[i] else -1)
    return y,(min(x,y),i)

# Integer numerators of noncommuting unit quaternions with common denominator D.
for H,n in ((2,1),(2,11),(3,1),(3,4096)):
    sites,edges,faces=mesh(H)
    D=n*n+1
    W=8*(H-1)+2
    U={}
    for m,(x,i) in enumerate(edges):
        q=[n*n-1,0,0,0]
        q[1+(m+i)%3]=2*n*(-1)**(m+sum(x))
        check("norm",norm2(q)==D**2)
        U[x,i]=tuple(q)
    check("noncommuting",any(mul(u,v)!=mul(v,u)
                              for u,v in combinations(U.values(),2)))
    E=0
    for x,i,j in faces:
        P=mul(mul(U[x,i],U[step(x,i),j]),inv(mul(U[x,j],U[step(x,j),i])))
        E+=(D**4-P[0])*D**(W-4)
    check("curved",E>0)
    sums=[]
    for r in sites:
        frame={r:(1,0,0,0)}
        tree=set()
        for x in sorted(sites,key=lambda x:length(x,r))[1:]:
            y,e=parent(x,r,(3,2,1,0))
            frame[x]=mul(frame[y],U[e] if y<x else inv(U[e]))
            tree.add(e)
        total=0
        for e in edges:
            x,i=e
            y=step(x,i)
            q=mul(mul(frame[x],U[e]),inv(frame[y]))
            power=length(x,r)+1+length(y,r)
            chord=2*(D**power-q[0])*D**(W-power)
            if e in tree:
                check("fixed",chord==0)
            check("all roots",0<=chord<=6*H*E)
            total+=chord
        sums.append(total)
    check("averaged",sum(sums)<=3*len(sites)*H**2*E)
    check("single root",min(sums)<=3*H**2*E)

# Curl Gram determinant from the full edge space and a reduced gradient.
sites,edges,faces=mesh(2)
gradient=sp.zeros(len(edges),len(sites)-1)
for k,(x,i) in enumerate(edges):
    for v,sign in ((x,-1),(step(x,i),1)):
        if v!=sites[0]:
            gradient[k,sites.index(v)-1]=sign
curl=sp.zeros(len(faces),len(edges))
for k,(x,i,j) in enumerate(faces):
    for e,c in (((x,i),1),((step(x,i),j),1),((step(x,j),i),-1),((x,j),-1)):
        curl[k,edges.index(e)]=c
check("exact",curl*gradient==sp.zeros(len(faces),len(sites)-1))
lap=curl.T*curl+gradient*gradient.T
invariant=lap.det()/(gradient.T*gradient).det()**2
check("integer",invariant.is_integer and invariant>0)
for r in sites:
    for order in ((3,2,1,0),(0,1,2,3)):
        tree={parent(x,r,order)[1] for x in sites if x!=r}
        t=[k for k,e in enumerate(edges) if e in tree]
        off=[k for k,e in enumerate(edges) if e not in tree]
        B=curl[:,off]
        gram=B.T*B
        check("tree minor",abs(gradient[t,:].det())==1)
        check("gauge mass",gram.det()==invariant)
        cov=gram.inv()
        proj=B*cov*B.T
        check("projection",proj**2==proj and proj.trace()==len(off))
        check("coordinate",max(cov.diagonal())<=6)
        # All vertices of the two-site cube are boundary vertices.
        beta=2**9
        pre=beta*F(3,2)*gram
        after=(pre+beta**3*sp.eye(len(off))).inv()
        check("penalty",all(0<v<=F(1,beta**3) for v in after.diagonal()))
        check("diagonal bound",(pre+beta**3*sp.eye(len(off))).det()
              <=pre.det()*sp.prod(1+beta**3*v for v in pre.inv().diagonal()))

# The superseded estimate and the replacement at the two dyadic endpoints.
for p in range(32,101):
    H=2**p
    for beta in (H**9,(2*H)**9-1):
        old=F(H**14+H**11,beta)
        new=F(H**11,beta)
        check("old ratio",old/new==H**3+1 and old>H**2)
        check("new bound",new<=H**2 and (H+1)*new<=2*H**3)
        check("action",F(H**7,beta)<=F(1,H**2))
        check("boundary tails",F(H**5,beta)*beta/H==H**4)
    beta=H**9
    s=2**((beta.bit_length()-1)//32)
    u=F(p,H**5)
    r=isqrt((H**5-1)//p)+1
    check("mass",beta*u*u<=1 and beta*u*u*H==p*p)
    check("rounding",(r-1)**2*u<1<=r*r*u)
    check("side",H%(32*s)==0 and s**4>=H and 2*32*s<=2**(9*p//12))
    check("rectangle",F(r**4,beta)*(F(1,s**4)+F(1+9*p,H))<=F(16*(2+9*p),p*p))
    check("wall",F(r**3,beta)<=F(8,H))
    check("small form",s**4/(beta*u)<=F(1,H**2))
print(dict(counts))
print(sum(counts.values()),"exact checks passed")
```

```text
{'norm': 496, 'noncommuting': 4, 'curved': 4, 'fixed': 13440, 'all roots': 36016, 'averaged': 4, 'single root': 4, 'exact': 1, 'integer': 1, 'tree minor': 32, 'gauge mass': 32, 'projection': 32, 'coordinate': 32, 'penalty': 32, 'diagonal bound': 32, 'old ratio': 138, 'new bound': 138, 'action': 138, 'boundary tails': 138, 'mass': 69, 'rounding': 69, 'side': 69, 'rectangle': 69, 'wall': 69, 'small form': 69}
51128 exact checks passed
```

Signed by OpenAI Codex GPT-6 /root/rate_review, under Li Botao.
