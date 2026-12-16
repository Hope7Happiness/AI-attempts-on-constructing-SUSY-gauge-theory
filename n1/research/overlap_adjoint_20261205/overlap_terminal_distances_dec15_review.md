# Independent review of the shortest pair distance and the terminal Gram volume

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), `overlap-adjoint-20261205`, adjoint overlap C14 and C18 at D01, D02 and E11. Human operator Li Botao. Manuscript and submitted checker by OpenAI Codex GPT-6 `/root`. Distinct internal AI review by OpenAI Codex GPT-6 `/root/overlap_review`, 15 December 2026, Los Angeles.

**Accepted (1)–(6) and the stated sharpness on general paired planes at `fc4338c7aa4071ddbacb08315db08954652b09f3`.** No blocking defect found. The exponent eight concerns the shortest chord. Optimality on exact overlap modes and bounds on the remaining interacting integrals are open.

I authored neither reviewed file and supplied no part of this proof. I previously reviewed the ordered positions, prescribed points, single-site occupation and contact order arguments and contributed upstream geometric transport and observations in the local spectral law and two-sided counts. This review covers the two files added at the head. This is an internal technical review without a grade or formal verification claim.

## Immutable sources

The table follows the sole-parent chain after input main. I checked the site occupation and distinct sites inputs from their named commits through the head. All other listed project inputs to the two new files agree with input main. Paths are relative to `n1/research/overlap_adjoint_20261205`. SHA-256 covers raw Git payloads. I verified the manuscript pins and the [Overlap](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L52-L63), [Cliff](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Cliff.lean#L34-L74) and [Gap](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Operator/Gap.lean#L21-L48) donor hashes against the full-operator manifest. No Lean build was run.

| Revision | Commit | Tree | SHA-256 of commit | SHA-256 of tree |
|---|---|---|---|---|
| Input main | `8609bef29759ff6a5b72832e53b27aed12bca160` | `dfd352b9afd8a14e29809b9d0b11f3e2f07fca93` | `eea52219328d66c4ceaef9567ccb55c0683ba51a0ee19b8c768a8e0ac261d760` | `0a080e2c0fa8f841f9045565a6a09fe39022439071602d0b2f039e41b331f768` |
| Site occupation | `4c34c70862bfc82025c6ef68ffc940619ce7daf4` | `1068fd8806f505faaac3ed2177c9cadceb1c3493` | `80adb9645e64f7ea4276ef0867303d2d9a7420d5659c96d9bd8cfb7dfd2cc659` | `569e2b4e1d317ab3a53134bd44d1d1a510742d26be9454c127393b70f61acb1c` |
| Distinct sites | `93da907258df042776b5be09364ccbf1cde8d337` | `1beffb1eedd30bfcd415f7fb24eda9e19ee246e4` | `ca743b7d4e4fdecf0065c3e1895bcaade6c5f64bb31d668614a0e0d543d29745` | `a02826b79ad10450d22965137f552710c0e91105daaa5364bc3f044d376c854b` |
| Contact order | `8559b8b6f4a404d19de8111c8db56e0be763ace9` | `93fa45d42dac924f6ffb0b25d785a3568a9a9899` | `c99a555e4b18149db754f575ff336a8a3dcc4a91bc7f0a337f904d7c5b99038f` | `739119e658e70d63becab97c6f1c26c4885c4a30400b634dc2216d7357b92355` |
| Covariant variation and sole parent | `0635345fb8ec9d40df364cd8c1fd797b563082e7` | `908bcb4b49a6e5f50566a504aa678156a4282de3` | `ff850001ac70aa1137628200356715e59fec54f7d9af864900f7d75e6a5a94c0` | `801b2ce006e56805e779d8f0ea2e9c9a592beb17864ac2b4752f9379dd8a84f4` |
| Reviewed | `fc4338c7aa4071ddbacb08315db08954652b09f3` | `b6bca7023c8a13d8672513cc9eec6253b8d05683` | `352b5f8f38fdaa2fe0a9674198937e82b69ee4d8576112578366b099e9a2e529` | `a1e279587653416044e580b2e6b0248d2ad73a9dfa0db915f9fd6ba8a62e03ff` |

| Source | Git blob | SHA-256 |
|---|---|---|
| `overlap_terminal_distances_dec15.md` | `139cce8ec0e65a66606bf5243763abcfa37a5f0c` | `2702c7a7ce0a41b53f2b61124be888a41d08c9028cd34f2d180f9388bf5258a7` |
| `check_overlap_terminal_distances_dec15.py` | `2a8ee4f22e9a04df8b57b4490d90f0c0d3e14da4` | `925c1855699ef92e7db02417673133830b5ef5afa3994203547666c7a71b996d` |
| `overlap_distinct_sites_dec15.md` | `b32234ecea10049d93de219db08070f7c940e07b` | `b666763567ae1520d2789d0489d743fa324bfc8a98bb1e1e1b11a2e8af84c9b1` |
| `separation_moment_physical_source.md` | `a34fe8964a5e2ba9e52cfbdc2a5ccd330cc7bc30` | `bb201ede997ccdd682f030606180195df12a3d9ee483213109ece93dd3ff4ed8` |
| `separated_exact_kernel.md` | `264350192687f81c9174a643d2170d17ba06767e` | `fbf24b3ec9858b7082d846f41759f9407166edc728f459b516b08375c6d0943e` |
| `overlap_chiral_positions_dec15.md` | `c480bc750f47d20342d9b38fca2e3aedcc6e1d87` | `b81a3889869621d8b3c00b869f7628a9c471ce29c6b06207249f17ff664e644b` |
| `overlap_site_occupation_dec15.md` | `43475010d3e27577eb832d650250ca49ed5f954b` | `69f79d78eff050184dca0773da5f18409b2cba94596ae8a2a6ac9ca0ba93ed27` |
| `measure_and_chiral.md` | `1fd51842e3580d4434ec28a75565c891257b1d13` | `9055d2f9277aab8a17c63934c7b89ebc5bead1fa73cfb06267add305f9326ca0` |
| `gauge_weight.md` | `b48862a87ad76d1e70707bb647f582671a73238f` | `a9a6ae89ee618ed675866a1e5916a867cd9c7c1aa22da1280ae411bb007a191b` |
| `../november_majorana_transfer_20261201/adjoint_full_operator_audit.md` | `e0df2c4aea51bad1a8258f4d1d01f2cfa63d50e8` | `f3f3083e3c1dae7fdd2c97caa3fbded1a2df86d9d7e702b6ff6883f947bafa03` |
| `../november_majorana_transfer_20261201/adjoint_full_operator_sources.json` | `b51853f63237ff5ad1f473e70d707ef04554cc34` | `518cadf7bc967fab0662dc79e7fab6f2ba6f2deef2b59ba6268f3ffb75e3dd96` |
| `chiral_terminal_zero_modes.md` | `dcb21fd9ecf04cd64ead9cc02f959d619a81972f` | `2ee741968a6989b5b7875a93bce773272598f12fedb4bea1a5f57a7b39e8a213` |
| `profile_ordered_terminal_source.md` | `9f78f2452f12f2c231836867c4c2dcbc4851b49d` | `09311a9c67bf28382b464efa55421599345ef5eed351dd15d6f07debfff98c5d` |
| `YM/CF/Lattice/Overlap.lean` | `87963f7dd352d0ef4ef29b075298251b2d95ad86` | `80559b4027fc19f5b84d9a7ec61434aa5a715866504678de9f69508a8e3f06e2` |
| `YM/CF/Lattice/Cliff.lean` | `aaea3fc5d8732937cb78b2bf3ab4575ca3fae30d` | `ad109e1a00a03e7b0a600bb9caa7661e9a07092d114c2c17b8cf7eb7f6edc46e` |
| `YM/CF/Operator/Gap.lean` | `db71bd3e8cf38dc64154e75552717e434acbc64d` | `397fe604231ed98f14f6488d466c8da8873d7b785066deab1ac07119af6d48e2` |

## 1. Frame, Gram comparison and minimizer

I use the physical $Q_b$ of the cited transport construction. The real adjoint matrices and real seam signs commute with the spin antiunitary $\mathrm{spinJ}$ followed by conjugation. Thus its Gram compression to the paired frame $E$ is quaternionic Hermitian. Unitarity alone suffices for the quadratic form estimate (3). With arbitrary complex unitary transports one could still bound the nonnegative square root of the complex Gram determinant, but the Gram matrix need not be quaternionic.

Write $P_x$ for site projection, $A_x=E^*P_xE$, $n$ for the quaternionic column dimension, and $\tau=\operatorname{Tr}_{\mathbb C}/2$. For a nonnegative quaternionic Hermitian operator $\det_{\mathbb H}$ counts each eigenvalue once per quaternionic line. The site bound is the only extra restriction on the paired plane. For example, for any paired subspace of the actual full kernel on the admitted support, occupation (1) gives

$$
 \tau A_x\le\operatorname{rank}_{\mathbb H}(P_x E)\|P_x E\|^2
 \le6\cdot\frac{203629}{2000000}<1 .
$$

There are six lines per site for full spin and three for one chirality. The auxiliary frame need not be a kernel frame.

Take $V=N^4$, $N=32b$, $b=3^j$ with $j\ge1$. Omit all zero compressions. With the retained weights $h_x>0$ summing to $V$ and $B=\sum_{x\ {\rm sites}} A_x/h_x$, every column $u$ satisfies

$$
 \|Q_bEu\|^2\le b^{-4}\left(\sum_{x\ {\rm sites}}\|P_xEu\|\right)^2
 \le\frac{V}{b^4}\sum_{x\ {\rm sites}}\frac{\|P_xEu\|^2}{h_x}
 =32^4 u^*Bu .
$$

Since the compressions sum to identity, $B\ge I/V$. At every retained site,

$$
 \det_{\mathbb H}B\ge V^{1-n}\lambda_{\max}(B)
 \ge V^{1-n}\|A_x\|/h_x .
$$

This diverges at the corresponding face. Compactness of a sublevel set gives an interior minimizer. The new blocks $h_x^{-1/2}P_xEB^{-1/2}$ give an isometry since the sum of their Gram matrices $\widetilde A_x$ is $B^{-1/2}BB^{-1/2}=I$. Half the complex log determinant yields

$$
 \partial_{h_x}\log\det_{\mathbb H} B
 =-\tau(B^{-1}A_x)/h_x^2=-\tau\widetilde A_x/h_x .
$$

Stationarity makes the derivatives equal. Their weighted sum against $h_x$ is $-n$, proving (4). At a maximizing site $x$ for $h_x$, $B^{-1}\le h_x I$. For all sites $y$,

$$
 \tau\widetilde A_y\le\tau\widetilde A_x
 =\tau(A_x^{1/2}B^{-1}A_x^{1/2})/h_x\le\tau A_x\le1 .
$$

No commuting assumption, uniqueness of the minimizer or selection across fields is needed.

## 2. Distinct sites and change of probability

The positions argument §3 realizes the count polynomial for any paired isometry as a normalized skew Pfaffian. Each individual quaternionic line occurs affinely. A set of $n$ lines has coefficient equal to the absolute complex determinant of the corresponding square paired row matrix. Combining line variables site by site preserves nonnegativity. The polynomial has value one at unit strengths. Its square has no zero when all strengths have positive imaginary parts, because the matrix imaginary part is positive definite. Thus the polynomial is real stable for odd and even $n$ and for mixed spin columns.

I checked the distinct sites proof §§2–3 at the endpoint. For the new means $s_x=\tau\widetilde A_x$ its initial capacity equals one by the weighted arithmetic-geometric mean. The truncation in each variable to degrees zero and one preserves stability. For nonzero constant coefficient $a_0$, after specializing the other variables in the upper half-plane the linear coefficient $a_1$ satisfies $\operatorname{Im}(a_1/a_0)\le0$ by the root factorization. If $a_0$ vanishes identically, positive capacity forces $s_x=1$ and a nonzero $a_1$. Division by the variable and specialization at zero preserve stability. Using degree bound $n$ in distinct sites (3) gives the capacity multiplier

$$
 \frac{(1-s_x/n)^{n-s_x}}{(1-s_x)^{1-s_x}}
 \ge e^{-s_x},\qquad
 \lim_{s_x\uparrow1}\frac{(1-s_x/n)^{n-s_x}}{(1-s_x)^{1-s_x}}
 =(1-1/n)^{n-1}.
$$

With zero constant coefficient the capacity is unchanged. Keeping the original auxiliary means throughout the truncations gives distinct mass at least $\exp(-\sum_{x\ {\rm sites}}s_x)=e^{-n}$. The stronger chiral degree-three bound is unnecessary.

At positive strengths $z_x$ the new count polynomial is

$$
 \det_{\mathbb H}\!\left(\sum_{x\ {\rm sites}}z_x\widetilde A_x\right)
 =\frac{\det_{\mathbb H}\!\left(\sum_{x\ {\rm sites}}(z_x/h_x)A_x\right)}
        {\det_{\mathbb H}B}.
$$

This is ordinary complex determinant congruence followed by the nonnegative square root. For counts $n_x$ the coefficient ratio from new to original is $\det_{\mathbb H}B\prod_x h_x^{n_x}$ on their common support. Uniform ordering divides each mass by the same $n!/\prod_x n_x!$. Thus (5) holds for nonsymmetric tests and repeated sites. Zero compressions have zero occupancy in both laws.

## 3. Event estimates and all edge powers

Under $\widetilde E$ each ordered site $x_i$ has mass $h_x/V$ at $x$. For distinct labels $i,j$ the joint mass at $x,y$ is

$$
 \frac{s_x s_y-\tau(\widetilde A_x\widetilde A_y)}{n(n-1)}
 \le\frac{n}{n-1}\frac{h_x h_y}{V^2}
$$

by positions §4 and positivity inside the cyclic trace. This includes $x=y$, although only distinct sites enter the pair loss below.

For sites $x,y$ let $q_{xy}$ be the squared chord on the unit four-torus. A coordinate displacement $t$ chosen in $[-1/2,1/2]$ has chord $2|\sin(\pi t)|\ge4|t|$. For a strict chord ball of radius $R$, the number of distinct neighbors is zero if $NR\le4$. Otherwise the count per axis is at most $1+NR/2\le NR$, also when the interval wraps. The joint count is at most $VR^4$.

Set $a=e^{-n}/(12n^2)$. Fix $x$. For $2^{-j-1}h_x<h_y\le2^{-j}h_x$ with $j\ge0$, a bad distinct pair has

$$
 h_xh_yq_{xy}^4<a^2
 \quad\Longrightarrow\quad
 (\sqrt{q_{xy}})^4<\frac{a\,2^{(j+1)/2}}{h_x}=R^4 .
$$

The independent marginal mass of these $y$ is at most $2^{-j}h_x R^4$. The resulting geometric series is

$$
 a\sum_{\substack{j\ge0\\\rm dyadic\ intervals}}2^{(1-j)/2}
 =\frac{2a}{\sqrt2-1}=(2+2\sqrt2)a<5a .
$$

Averaging over $x$ and exchanging the sites costs less than $10a$, with ties harmless. For each label the mass with $h_x<a$ is at most $a$ since at most $V$ sites remain. After the ordered pair comparison and union bound the simultaneous event has probability at least

$$
 e^{-n}-na-10a\binom n2\frac{n}{n-1}
 =e^{-n}\left(1-\frac{5+1/n}{12}\right)
 \ge\frac{13}{24}e^{-n}>\frac12 e^{-n}.
$$

Write $q_{ij}=q_{x_i x_j}$. For every feasible set of powers $\theta_{ij}$ of (2) one has on this same event

$$
 \begin{aligned}
 \frac{\prod_i h_{x_i}}{a^n}\prod_{i<j}q_{ij}^{\theta_{ij}}
 &=
 \prod_{i<j}\left(\frac{h_{x_i}h_{x_j}q_{ij}^4}{a^2}\right)^{\theta_{ij}/4}
 \prod_i\left(\frac{h_{x_i}}a\right)^{
 1-\sum_{j\ne i\ {\rm labels}}\theta_{ij}/4}\ge1 .
 \end{aligned}
$$

All residual powers are nonnegative. The tuplewise minimum $\Psi_n$ therefore satisfies the same bound. Away from collisions the feasible set is compact and the objective jointly continuous. The empty graph and a shortest edge with weight four give $0\le\Psi_n\le\min(1,\delta^4)$ for $\delta=\min_{i<j}q_{ij}$, proving continuity at collisions after extension by zero.

Applying (5) to $\Psi_n$ and then determinant monotonicity in (3) gives

$$
 \begin{aligned}
 \mathbb E_E\Psi_n&\ge\tfrac12 e^{-n}a^n\det_{\mathbb H} B,\\
 \det_{\mathbb H}(E^*Q_b^*Q_bE)
 &\le32^{4n}\det_{\mathbb H}B
 \le2e^n(32^4/a)^n\mathbb E_E\Psi_n .
 \end{aligned}
$$

The exponent $n$ on the Gram comparison follows from taking half the complex determinant degree $2n$. No singular terminal determinant is divided out. The estimate is uniform in the cutoff for each fixed $n$.

## 4. Scope of sharpness

The full terminal rank is $12\cdot32^4$ complex, hence $6\cdot32^4$ quaternionic. Above it the Gram determinant vanishes. In the stated range and $b\ge9$ use the two sheets $(i,j,0,0)$ and $(i,j,3,3)$ for $0\le i,j\le3$ in the same terminal cell. Choose the two distinct terminal lines and pull them back to these sheets. Pull each remaining orthogonal line back to its full cell. The two types of columns have squared norms $16/16=1$ and $b^4/b^4=1$, respectively. The site trace is at most $1/16+6/b^4<1$. Their terminal amplitudes and Gram determinant are

$$
 b^{-2}\frac{16}{4}=\frac4{b^2},\qquad
 b^{-2}\frac{b^4}{b^2}=1,\qquad
 \det_{\mathbb H}(E^*Q_b^*Q_bE)=\left(\frac{16}{b^4}\right)^2 .
$$

The diagonal site matrices give a product of single-line laws before uniform permutation. Every tuple meets both sheets, whose maximum Euclidean separation is $6/N$ in physical units. Even if further positions coincide, $\sqrt\delta\le12\pi/N$. At exponent $s>8$ the comparison would require

$$
 C_n\ge256\left(\frac{32}{12\pi}\right)^s b^{s-8}
$$

for arbitrarily large $b$. This contradicts cutoff independence. These are general paired planes on the identity background. The example does not require them to be exact zero modes.

## Submitted checker

I ran the following shell block from the repository root using Python 3.13.2. All 8,033 exact checks passed. The pinned manuscript also passed strict KaTeX parsing of 9 displays and 88 inline expressions.

```sh
rev=fc4338c7aa4071ddbacb08315db08954652b09f3
sub=n1/research/overlap_adjoint_20261205
git show -s --format='%H %T %P' "$rev" "$rev^" "$rev^^" "$rev^^^" "$rev~4" "$rev~5"
git diff-tree --no-commit-id --name-status -r "$rev" | tr '\t' ' '
for f in overlap_terminal_distances_dec15.md check_overlap_terminal_distances_dec15.py
do
    git rev-parse "${rev}:$sub/$f"
    git show "${rev}:$sub/$f" | shasum -a 256
done
git show "${rev}:$sub/check_overlap_terminal_distances_dec15.py" | python3 -I -B -
```

```text
fc4338c7aa4071ddbacb08315db08954652b09f3 b6bca7023c8a13d8672513cc9eec6253b8d05683 0635345fb8ec9d40df364cd8c1fd797b563082e7
0635345fb8ec9d40df364cd8c1fd797b563082e7 908bcb4b49a6e5f50566a504aa678156a4282de3 8559b8b6f4a404d19de8111c8db56e0be763ace9
8559b8b6f4a404d19de8111c8db56e0be763ace9 93fa45d42dac924f6ffb0b25d785a3568a9a9899 93da907258df042776b5be09364ccbf1cde8d337
93da907258df042776b5be09364ccbf1cde8d337 1beffb1eedd30bfcd415f7fb24eda9e19ee246e4 4c34c70862bfc82025c6ef68ffc940619ce7daf4
4c34c70862bfc82025c6ef68ffc940619ce7daf4 1068fd8806f505faaac3ed2177c9cadceb1c3493 8609bef29759ff6a5b72832e53b27aed12bca160
8609bef29759ff6a5b72832e53b27aed12bca160 dfd352b9afd8a14e29809b9d0b11f3e2f07fca93 e44ad93339fb660ee185daee73dc0e9892415fd5 aa164e599ba4a5db65a8eb04706d309f05c5d535
A n1/research/overlap_adjoint_20261205/check_overlap_terminal_distances_dec15.py
A n1/research/overlap_adjoint_20261205/overlap_terminal_distances_dec15.md
139cce8ec0e65a66606bf5243763abcfa37a5f0c
2702c7a7ce0a41b53f2b61124be888a41d08c9028cd34f2d180f9388bf5258a7  -
2a8ee4f22e9a04df8b57b4490d90f0c0d3e14da4
925c1855699ef92e7db02417673133830b5ef5afa3994203547666c7a71b996d  -
{'isometry': 126, 'simplex': 126, 'inverse': 126, 'mass': 126, 'contact': 126, 'old rows': 756, 'stationarity': 756, 'maximum': 192, 'reweight': 2178, 'Gram law': 378, 'balls': 246, 'shell': 256, 'series': 1, 'loss': 48, 'two lines': 12, 'eighth': 12, 'edges': 2564, 'all pairs': 4}
8033 exact checks passed
```

## Independent diagnostic

I ran the next block with Python 3.13.2 and SymPy 1.14.0 under `python3 -I -B -`. It imports no submitted code. All 1,466 independent checks passed.

In the first test the code's `site` blocks divided by $\sqrt{20}$ form the auxiliary isometry. The original blocks are `raw` multiplied on the right by the inverse positive square root of their total Gram matrix `C`. Congruence by its positive square root removes radicals from (3) and carries $B$ to `S`. I compared ordered paired minors computed separately from both stacks, including same-site outcomes. The matrices are genuinely quaternionic and noncommuting.

For the event test the two frames have scalar site matrices $h_x I/V$ and $h_x^2 I/\sum_{y\ {\rm sites}}h_y^2$, respectively. Thus the auxiliary labels are independent in these samples only. The trace-one case uses $n$ equally likely sites. I enlarged the threshold by replacing $e^{-n}$ with $(2/5)^n$ using $e>5/2$ and checked the larger target probability as well. Along one axis at squared displacement $r$, the bounds $16r\le q_{xy}\le4\pi^2 r\le40r$ give an outer and an inner set of bad pairs. The test excludes the outer set for the lower bound on good tuples and verifies that the inner set is nonempty.

The edge test mixes complete graphs, cycles and matchings, multiplying every exponent by the common denominator $7(n-1)$. It tests the product identity with slack and fractional powers. The final test enumerates the two sheets and checks their amplitudes. These finite tests supplement the general argument.

```python
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import factorial, prod
from sympy import I, Matrix, diag, eye, zeros, sqrt, simplify, Rational

counts = Counter()
def test(k, ok):
    if not ok:
        raise AssertionError(k)
    counts[k] += 1

def frame():
    e = eye(2)
    J = Matrix([[0,1],[-1,0]])
    D = diag(I,-I)
    basis = [e.row_join(zeros(2)), zeros(2).row_join(e)]
    rows = basis*2 + [e.row_join(sign*U) for U in (e,D,J,D*J)
                     for sign in (1,-1)]
    groups = [[0,4,6,8,10],[5,7],[9,11],[1],[2],[3]]
    site = []
    for group in groups:
        Y = Matrix.vstack(*(rows[k] for k in group),zeros(12-2*len(group),4))
        test('paired', Y*diag(J,J) == diag(*([J]*6))*Y.conjugate())
        site.append(Y)
    site *= 2
    scale = [3,2,2,1,1,1]*2
    b = 27
    V = (32*b)**4
    h = [Rational(V*d*d,40) for d in scale]
    raw = [Y*d for Y,d in zip(site,scale)]
    new = [Y.H*Y/20 for Y in site]
    old = [Y.H*Y for Y in raw]
    C = sum(old,zeros(4))
    S = sum([A/t for A,t in zip(old,h)],zeros(4))
    test('simplex', sum(h) == V and sum(new,zeros(4)) == eye(4))
    test('normalization', S == eye(4)*800/V)
    test('noncommuting', C*old[0] != old[0]*C and D*J != J*D)
    detC = sqrt(C.det().expand())
    detB = sqrt(S.det())/detC
    inv = C.inv()
    for x,A in enumerate(old):
        mu = simplify((inv*A).trace()/2)
        t = new[x].trace()/2
        test('trace', 0 < mu <= 1 and 0 < t <= 1)
        test('stationarity', t/h[x] == Rational(2,V))
        if h[x] == max(h):
            test('maximal', t <= mu)
    # Conjugate (3) by the positive square root of C.
    for step in (1,3,12):
        G = zeros(4)
        for j in range(0,12,step):
            R = sum(raw[j:j+step],zeros(12,4))
            G += R.H*R/b**4
        gap = 32**4*S-G
        for j in range(1,5):
            test('Gram', gap[:j,:j].det().expand() > 0)
        test('volume', sqrt(G.det().expand())/detC <= 32**8*detB)
    # Enumerate old and new line minors separately.
    blocks = [(x,k) for x,U in enumerate(site)
              for k in range(0,12,2) if U[k:k+2,:] != zeros(2,4)]
    law = [Counter(),Counter()]
    for pair in combinations(blocks,2):
        x,y = [z[0] for z in pair]
        for l,(arr,den) in enumerate(((raw,detC),(site,400))):
            R = Matrix.vstack(*(arr[i][k:k+2,:] for i,k in pair))
            p = abs(R.det().expand())/den
            law[l][x,y] += p/2
            law[l][y,x] += p/2
    for P in law:
        test('law', sum(P.values()) == 1)
        test('contact', 0 < sum(P[x,x] for x in range(12)) < Rational(1,2))
    for x,y in product(range(12),repeat=2):
        u = new[x].trace()/2
        v = new[y].trace()/2
        w = simplify((new[x]*new[y]).trace()/2)
        test('pair', 2*law[1][x,y] == u*v-w <= u*v)
        test('change', law[0][x,y] == detB*law[1][x,y]*h[x]*h[y])
    for l,(arr,den) in enumerate(((old,detC),(new,1))):
        for z in (1,2,3):
            value = sum(p*z**(x+y) for (x,y),p in law[l].items())
            H = sum((A*z**x for x,A in enumerate(arr)),zeros(4))
            test('polynomial', value == sqrt(H.det().expand())/den)
    print('raw volume', detC, 'distinct mass',1-sum(law[1][x,x] for x in range(12)))
frame()

def events():
    for n in range(2,7):
        # n equally likely sites with n coincident line options per site.
        test('trace one', F(factorial(n),n**n) >= F(2,5)**n)
        a = F(2,5)**n/(12*n*n)
        for b in (3,9,27):
            N = 32*b
            V = N**4
            light = [a*F(2)**k for k in (-3,0,1,4,7,10,13)]
            h = [(V-sum(light))/(n+1)]*(n+1) + light
            points = [(i-2)%N for i in range(len(h))]
            ix = range(len(h))
            test('both caps', n*max(h) <= V and n*max(h)**2 <= sum(t*t for t in h))
            test('light', sum(t for t in h if t<a)/V <= a)
            bad = set()
            sure = set()
            for i,j in combinations(ix,2):
                dx = abs(points[i]-points[j])
                r = F(min(dx,N-dx)**2,N**2)
                if h[i]*h[j]*(16*r)**4 < a*a:
                    bad.add((i,j))
                if h[i]*h[j]*(40*r)**4 < a*a:
                    sure.add((i,j))
            test('strict pairs', bool(sure) and sure <= bad)
            for i in ix:
                bins = Counter()
                for j in ix:
                    if h[i] < h[j] or tuple(sorted((i,j))) not in bad:
                        continue
                    k = 0
                    while 2**(k+1)*h[j] <= h[i]:
                        k += 1
                    bins[k] += h[j]/V
                for k,p in bins.items():
                    test('bin', p*p*2**k <= 2*a*a)
                test('orientation', sum(bins.values()) < 5*a)
            loss = 2*sum(h[i]*h[j] for i,j in bad)/V**2
            test('two draws', 0 < loss <= 10*a)
            good = F(0)
            for U in combinations(ix,n):
                if min(h[i] for i in U) >= a and not any(
                   e in bad for e in combinations(U,2)):
                    good += factorial(n)*prod(h[i] for i in U)/V**n
            test('simultaneous', good >= F(2,5)**n/2)
events()

def weights():
    for n in range(3,10):
        edges = list(combinations(range(n),2))
        D = 7*(n-1)
        for t in range(8):
            for model in (0,1):
                v = [F(2*i+1,i+1) for i in range(n)]
                deg = [0]*n
                left = prod(u**(4*D) for u in v)
                slack = F(1)
                for i,j in edges:
                    cycle = 2*int(j-i in (1,n-1))
                    matching = 4*int(i%2 == 0 and j == i+1)
                    m = 4*t + (7-t)*(n-1)*(cycle if model else matching)
                    deg[i] += m
                    deg[j] += m
                    s = 1+F((i+j+t)%3,3)
                    left *= (s/(v[i]*v[j]))**m
                    slack *= s**m
                test('degree', max(deg) <= 4*D)
                test('fractional', left == slack*prod(
                    u**(4*D-d) for u,d in zip(v,deg)) >= 1)
weights()

def example():
    sheets = [[(i,j,z,z) for i,j in product(range(4),repeat=2)] for z in (0,3)]
    for x,y in product(*sheets):
        test('cube', 0 < sum((i-j)**2 for i,j in zip(x,y)) <= 36)
    for j in range(2,10):
        b = 3**j
        local = [sum(F(1,4) for x in sheet)**2/b**4 for sheet in sheets]
        global_line = (b**4*F(1,b**2))**2/b**4
        test('site cap', F(1,16)+F(6,b**4) < 1)
        test('unit', global_line == 1)
        test('sharpness', prod(local)*b**8 == 256)
example()
print(dict(counts))
print(sum(counts.values()), 'independent checks passed')
```

```text
raw volume 12992 distinct mass 9/10
{'paired': 6, 'simplex': 1, 'normalization': 1, 'noncommuting': 1, 'trace': 12, 'stationarity': 12, 'maximal': 2, 'Gram': 12, 'volume': 3, 'law': 2, 'contact': 2, 'pair': 144, 'change': 144, 'polynomial': 6, 'trace one': 5, 'both caps': 15, 'light': 15, 'strict pairs': 15, 'orientation': 180, 'bin': 354, 'two draws': 15, 'simultaneous': 15, 'degree': 112, 'fractional': 112, 'cube': 256, 'site cap': 8, 'unit': 8, 'sharpness': 8}
1466 independent checks passed
```

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI reviewer under Li Botao, 15 December 2026, Los Angeles.
