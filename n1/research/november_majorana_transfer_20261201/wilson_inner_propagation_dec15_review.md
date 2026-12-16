# Technical review of inner signed Wilson propagation and the physical mass interval

Issue [#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), `november-majorana-source-pressure-20261201`. Wilson–Majorana C14 and C18 at B08, D01 and E07. Human operator Li Botao. Separate AI review by OpenAI Codex GPT-6 `/root/rate_review`, 15 December 2026, Los Angeles.

## Verdict

**Accepted conditionally at the stated scope.** I found no blocking defect in (1)–(6) given centered pressure (1) under separate review and the pinned inputs below. I previously reviewed the mass trace used by that parent, the spectral rate and the moving exclusion. I checked the latter two uses here. I authored neither file in this diff. This is internal AI review without Lean elaboration.

The submitted checker passed 39,863 exact checks. The independent diagnostic passed 6,816. The interval in (6) requires either physical floor. Its two endpoints have different powers. A floor, a negative retained sign, a common trajectory and a two-sided one-loop asymptotic remain open here.

## Immutable Git metadata

| label | value |
|---|---|
| Reviewed subject | `n1/research/november_majorana_transfer_20261201/wilson_inner_propagation_dec15.md` |
| Reviewed commit | `4fac573b08b20d854cfb1d7174edab7a394ffad7` |
| Reviewed tree | `9e1eef94507fa412f9310a8d869e409b9e409cb0` |
| Parent | `51bb728a7ab6223411ea4acb9fc8b366ed772037` |
| Parent tree | `990b3b0eff9b3f46810729a84abddade5cb14639` |
| Input main | `922fc36c9d7f77184b94d47245dd294c1da19fea` |
| Input-main tree | `8463657098795ead4213eabf9216e3eb9de07b05` |
| Reviewed diff | Two additions against the parent, proof and checker |

| file | Git blob SHA-1 | SHA-256 |
|---|---|---|
| `wilson_inner_propagation_dec15.md` | `580ce258c6600b0fe9d6e758fd974064726990ad` | `409614bc915a801488fc3b64746e6158d475a3096b4130deba866134a7ca67f0` |
| `check_wilson_inner_propagation_dec15.py` | `53f2b7798f6bcd554095f87ebb9e1c0f99c773b8` | `d12c5f5f260d348493befa408cd0f6445aaf92545bf355b3b844cc0f84c95d43` |

## Pinned inputs

The centered pressure is from the parent. The moving exclusion is from `92a8837730df37959a20c7b6a797f64f0d5dc530`. All remaining inputs are from input main. I checked each blob against the reviewed commit by `git rev-parse` and hashed the committed bytes from `git cat-file blob`. Bare filenames are relative to the subject directory. The last five rows support the path, winding, orientation, polynomial and pure partition estimates.

| file | Git blob SHA-1 | SHA-256 |
|---|---|---|
| `wilson_centered_pressure_dec15.md` | `88cd917fe9151d13faf73451932b27a0f8c062fe` | `87af75944dfca0c43a743829883f240f330a352d895799229ddf8f54112a60db` |
| `wilson_moving_exclusion_dec15.md` | `1404a44f59046f1b6c84db17166b9c9de54104bd` | `860037d04e61c180707c440a82393984f3efbfa56f3b22522c5400fdd1fc470f` |
| `wilson_deeper_propagation_dec13.md` | `d9906e3a7afa5788e8807e6c9afec55beefe91f6` | `e1b5135336ef4857e67f534e146b76bc56793ba883a891e62281670f76886c4f` |
| `wilson_nested_cuts_dec13.md` | `05f36235fcc169c28191e916c1b0561a36ad7ef3` | `1f211d88048fdc4fbfc438774514055e9bc5e518163dc95660f85c6e042894f9` |
| `wilson_onsite_propagation_dec13.md` | `53926e898560127caa892216830ed95bde90a012` | `830490c9569f62966591298848281a6f24774f43fdb0106e26fa0d3d096e80db` |
| `wilson_local_decay_dec13.md` | `9503ad0516d3606191ee553e491ab849872e0a47` | `594f890b934404a1ab7578289c2dc23a79cd86e61cba722ff5fa786efaa7df47` |
| `wilson_sparse_steps_dec13.md` | `8e9b8457282a10ec6795b38ef5b9d98c61f2236e` | `fd754f2244ebb3c1506d8396b5cfbbb70d87f3043197227e0a4ae7367cc2d900` |
| `wilson_random_reflections_dec12.md` | `18bf06f1fc5107f8d4afac954b0e5d38fa4f3ac8` | `43da052925d88fba254803e007f5547bf632e44a4dded136a7c5ef0ffcbcffb8` |
| `wilson_signed_marks_dec12.md` | `18f53ebb511168a3489498d9f172d093ce5d0adc` | `93449171400fd25e5f0b89c64a61e3e619418ceee50a2bf5631059747c423c78` |
| `wilson_spectral_rate_dec15.md` | `c5f9acd7ae0dde98a537873ceb39a8d85fe0964b` | `38c9c3ab880c9a15f19375d881f70a8c999514af6ebefc0d27a5e38113cf84ee` |
| `wilson_one_loop_exclusion_dec13.md` | `8356333b95a52ba2c8135ff5ea0c855ca514ebca` | `c0ef6d174b97e0924f8c9ac3367371ab7f8f7337533d00670562ef2184832340` |
| `wilson_shrinking_mass_dec13.md` | `7d138650ae1835598e391ad8628442637ecbe4b9` | `bb4fbfb72f2ff750b937502ea6a227918ec22d356bee504dac77394842b94dbd` |
| `wilson_spin_winding_dec12.md` | `77c39ee6a5701bd7ec8ddbc682a0029ff592ea37` | `fcd9611c61d845a1fbaae34d346371b71d781503a2219ec7dabf4823815ee81a` |
| `wilson_restricted_sign_dec12.md` | `14f86db51fda6831c02d9430ae7229d6d4124eb2` | `17f9bc63989d814890a32929ba13d7dab12f6288d50309efd6ae4222cc6f283a` |
| `wilson_onsite_gap_dec13.md` | `89c53902ee31f6907ab494645780a8e091989663` | `0d7b967ea4b2038a943eda158413b5214ca4af739a2bd5ff16f61bec3463a4ea` |
| `n1/research/wilson_signed_electric_flux/README.md` | `a05dd65782d515e86dafe15a0d18e70575f8b251` | `ca2cb43a5a9ff9d81eb11fec85306c22925cec50b0b0a64c430497176c8831e2` |

## Technical recheck

### 1. Two ranges and inputs, lines 10–115

Keep $V=N^4$, $\beta=4/g^2$ with $\beta/\log N$ in a fixed positive compact interval, $u=|m|\le1/2592$, $E_*=|\log(1+m)|$, $\ell=1+\log\beta$, and $s=u\beta^{-1-1/2000}$. The signed integral $I^\eta$ uses periodic gauge links, real spin signs $\eta$, the negative Majorana exponent and the original charge divisor $\operatorname{Pf}(C)$. Write $Z_\eta=I^\eta[1]$, $Z_4$ for all antiperiodic and $Z_1$ for antiperiodic time alone. For either lower bound on $u$,

$$
\alpha=\frac{667}{2000}=\frac{1+1/2000}{3},\quad
\alpha-\frac13=\frac1{6000},\quad
\nu=\frac12-\alpha=\frac{333}{2000},\quad
u\ge\beta^{-\alpha}\ge\beta^{-3/8}
$$

eventually. Centered pressure (1) thus applies with $i=4$, second moment and either sign of $m$. Local decay §1 permits $\alpha<1/2$ and the fixed lower-bound constant one. For $\sigma=\xi/16$ in (3) or $1/64$ in (1), $0<\sigma<1/20$. Take $A\ge\max(10^8,1000/\sigma)$. Its definitions give

$$
u/2\le E_*\le2u,\qquad w=\lceil1/u\rceil,\qquad
S=\lceil A\log\beta/E_*\rceil,\qquad
w\le S<R\le C_A\ell/u,\quad R/S\le C_A,\quad w/R\to0 ,
$$

where $R$ is the polynomial range from local decay §1. The older restrictions on $L$ in the conclusions of nested cuts and sparse steps are bypassed by redoing the reflection cost and terminal estimates here. The Chebyshev identities, step prices and fixed-link identities used below have the required independent domains.

### 2. Adaptive choices and first hits, lines 118–201

Record a degree-$d$ factor by radius $rd+r_0$ about its start with fixed hopping and entry radii $r,r_0$. Put $j_0=\lceil\log_2 R\rceil$ and $W_j=B_0(j+1)2^j$ with integer $B_0>10(r+r_0+1)$. Then $W_{j_0}=O(R\ell)=o(N)$. A band start at the next level differs from the current start by either zero or $W_j-W_{j-1}$ modulo $N$. These offsets are decided by fresh fair bits. The level-zero singleton adds a fresh uniform offset in $\{0,\ldots,W_0-1\}$. Adding any fixed offsets to the initial uniform translation preserves its marginal.

At a hit, for the waiting and missed product $A$ in the notation of deeper propagation §3.1, linearity gives

$$
\left|I^\eta\left[A\sum_{j\ \mathrm{terms}}a_j B_j\right]\right|
\le\left(\sum_{j\ \mathrm{terms}}|a_j|\right)\max_j|I^\eta[A B_j]|.
$$

This maximization is before the next bit. It cannot change a waiting label, its footprint or the scheduled level $\lceil\log_2 d\rceil$. Conditional on the list at the start of the reflection, each initial label therefore uses the uniform marginal at entry, even with overlapping variables. There is no conditioning of that marginal on the earlier maximizers. A band of width $W_j$ can hit at most two intervals of starts of length at most $W_j+2(rd+r_0)+4$ apiece, with the opposite mirror at $N/2$ on the continuous circle. This covers an odd shared slice and the actual singleton at degree one. First-hit probabilities are at most $Cd(1+\log(2d))/N$ and $C R\ell/N$ for an intact divided step of radius $3R$.

The binary split in nested cuts (2) uses the two identities for $T_{2j}$ and $T_{2j+1}$, with $T_j$ the Chebyshev polynomial. The log of the absolute coefficient sum is $O(\log(2+d))$. Each summand has at most two children of degree at most $\lceil d/2\rceil$ and total degree at most $d$. The second start can move only by the first degree times the range, keeping both child cubes inside their parent. Degree one is carried singly. An intact step expands once at cost $C_A\ell$ including its price division, into at most four constituents with the two optional polynomial endpoints. The actual range two, $2w$ displacement of a start and a fixed additional radius fit inside $3R$ eventually. An immediate binary split produces at most eight children on this first hit.

Given that maximizing choice, each child has a hit interval of diameter at most $2r2^{j-1}+2r_0+2$ in the lifted current band. Only one of the mirror families can reach it since $W_{j_0}+O(R)=o(N)$. The gap is

$$
 W_j-2W_{j-1}=B_0\,2^j>2r2^{j-1}+2r_0+2.
$$

A child can therefore hit at most one candidate band. This upper bound survives using just its singleton. Conditional expected successful counts are at most $2/2=1$ for an ordinary split and $8/2=4$ once for the intact split, even though all children share the same bit. There are at most $1+j_0\le C\ell$ levels and a hit costs at most $C_A\ell$, including the last Haar expansion and the divided potential's $30A\log\beta$ on an actual hit. The first probability times these two factors proves (4), with $R$ replacing $d$ for intact steps.

### 3. Terminal law and price, lines 203–303

At the singleton maximize the product of the two slab norms before choosing a fair half. For nonzero input both norms are positive. The auxiliary Haar maximization within a retained outcome precedes the next independent reflection. Random reflections §§3–4 and nested cuts §2 then give mean multiplicity one for elementary links, including one occurrence on a split crossing bond in each outcome. Off the crossing there are two or zero copies. A bisected elementary entry costs $C\ell$ with probability at most $2/N$. The degree sum, assigning $4R$ to each intact step and the reciprocal of the degree-one link count bound to each elementary entry, is nonincreasing in conditional mean. It starts at most $4R(k+k')$, where $k$ counts initial ordinary factors and $k'$ additional divided factors. The four runs of $\lceil N/L\rceil$ reflections cost at most $C(k+k')R\ell^3/L$.

For $h'$ ordered unit site rows the four basis changes cost $Ch'$ in mean log by the unitary site changes and preservation of mean row count. The path splitting in shrinking mass §2 costs $C\Lambda/L$ for $p$ bounded-dimension transport entries of total length $\Lambda$. Folds use independent uniform final mirrors and fair sides. Every surviving point projects into an initial footprint. With $3R\le L\le\beta^{3/8}$ the mean image arc length bound $8+32L$ gives probability $CL/N$ of hitting an interval of length $O(L)$ per axis. The axes are independent, and the paths need only $C(p+\Lambda/L)$ such cubes. Thus

$$
\Pr(\mathrm{nonempty})\le C(k+k'+h'+p+\Lambda/L)L^4/V.
$$

For the separate face bound at $+u$, the pointwise Pfaffian is positive. Discarding tests touching a mirror can only increase the integral. With a large fixed fold scale, $j$ distinct faces give terminal count $j'$ with $\mathbb E j'\ge j/2$ and $\Pr(j'>0)\le Cj/V$. The terminal nonempty log bound follows from $u^{6V}\le P_{+u}^{(4)}\le(8+u)^{6V}$ and $Z_{\rm g}(\beta/2)/Z_{\rm g}(\beta)\le2^{9V}$ for the pure partition. For face deficit threshold $\lambda$, averaging the log yields

$$
\frac{Cj}V\left(6V\log\frac{8+u}u+9V\log2\right)
 -\frac{\beta\lambda}2\mathbb E j'
 \le C'j\ell-\beta\lambda j/4.
$$

Only $\log(1/u)=O(\ell)$ was used here. At $\lambda=\beta^{-1+\nu}$ bounded overlap allows a vertex-disjoint sublist of at least a fixed fraction of the selected cubes, by the volume of each concentric triple. The witness choices $(C R^4)^j$ are absorbed by $e^{-c j\beta^\nu}$ after reducing $c$. The radius-four potential cubes obey the same estimate by bounded multiplicity. These properties persist for intact copies in opposite interiors.

With $C_m^{(4)}(\beta^{-1})$ the singular values floored once per skew pair, the terminal vacuum density relative to the positive probability $\mathbb P_{+u}^{(4)}$ is bounded by

$$
\frac{Z_4(+u)\,C_m^{(4)}(\beta^{-1})}{Z_4(m)\,P_{+u}^{(4)}} .
$$

Its second moment costs $e^{CVs}$ by the parent. Complementary skew reduction costs $\sqrt\beta$ per surviving row even at a kernel. For $j$ intact selected scalars and $j'$ intact divided potentials, expansion over bad sublists bounds their respective fourth moments by

$$
(1+\beta^{4C_A}e^{-c\beta^\nu})^j,\qquad
(\beta^{-40A}+\beta^{120A}e^{-c\beta^\nu})^{j'}\le1 .
$$

Apply Hölder with exponents $2,4,4$. The mean selected count is at most $k'$. The empty word costs one exactly, so the log vacuum cost is charged only on the nonempty event. The resulting bound for the log modulus of the divided integral in $Z_4$ units is (5),

$$
 C(k+k')R\ell^3/L+C\Lambda/L+Ch'+\tfrac12 h'\log\beta
 +o(1)k'+C(k+k'+h'+p+\Lambda/L)sL^4 .
$$

### 4. The two budgets, lines 305–318 and 387–424

With $u\ge a\beta^{-\alpha}\ell^{16/3+\epsilon}$ and $L=\lfloor\ell^{4+\epsilon/2}/u\rfloor$,

$$
\frac{R\ell^3}L\le C_A\ell^{-\epsilon/2},\qquad
sL^4\le a^{-3}\beta^{3\alpha-1-1/2000}
 \ell^{16+2\epsilon-3(16/3+\epsilon)}=a^{-3}\ell^{-\epsilon}.
$$

Thus (5) gives $e^{\delta k+C(p+\Lambda/L)}(C\sqrt\beta)^{h'}2^{k'}$ for any fixed $\delta>0$. The range contains every $u\ge a\beta^{-1/3}$ eventually because $\beta^{1/6000}/\ell^{16/3+\epsilon}\to\infty$.

For the vacuum take $u\ge a_*\beta^{-\alpha}\ell^{11/3}$ and $L=\lfloor K\ell^3/u\rfloor$. Then

$$
\frac{R\ell^3}L\le C_A\ell/K,\qquad
sL^4\le K^4 a_*^{-3}\ell^{12-11}=K^4 a_*^{-3}\ell.
$$

Both choices satisfy $3R\le L\le\beta^{3/8}$ eventually since $R\le C_A\ell/u$ and $\alpha<3/8$. The coefficients are uniform in $K,a_*$ by the lower-bound constant one used in local decay. In (5) set $k=p=\Lambda=0$, choose $K$ first and then $a_*$ so the combined extra coefficients are at most $\ell/4$ each for $k'$ and $h'$. Since $\ell=1+\log\beta$, the remaining costs fit $\beta$ per divided factor and $\beta^{3/2}$ per reinserted site row.

### 5. Length assignment, restoration and seam, lines 319–385 and 406–446

At height $t$ the auxiliary matrix is $B^\eta(t)=CD_W^\eta(m)+\mathrm iJ(q+t1)$ with $J=C\,\mathrm{chir}$ and onsite potential $q_x$. The inverse expands in residuals $1-Q_S B^\eta(t)$ followed by one truncated inverse $Q_S$. Every low-height step has maximum displacement at most $S+1$. For target displacement $d_*\le N$ on the lifted path take the residual first passages of levels spaced by $S+1$, up to two more residuals and the final inverse step. First-passage starts lie at most $S+1$ below the respective levels. The levels span at most $N$, so an arc of length $6R$ meets at most $C(1+R/(S+1))$ such starts modulo $N$, even with backtracking. Add at most three other selected steps per path.

For $b$ inverse sequences, charge $S+1$ to selected residuals and the first $b-1$ inverse steps, and the last step's actual distance. If every residual is selected the triangle inequality suffices. Otherwise the number of full charges is at least

$$
\lfloor d_* /(S+1)\rfloor-b+2+b-1=\lfloor d_* /(S+1)\rfloor+1 .
$$

Take $\tau=1-8\sigma$ and $\gamma_{\rm ord}=1/200000$. Since $e^{E_*(S+1)}\le C\beta^A$, the rates $\tau E_*$ on charged lengths and $\gamma_{\rm ord}E_*$ on ordinary distances give the residual powers

$$
-(1-3\sigma)A+\tau A=-5\sigma A,\qquad
-A/50000+\gamma_{\rm ord}A=-3A/200000 .
$$

There are at most $C(S+1)^4\le\beta^3$ ends. Even allowing both choices after the walk is given, their weighted row sum is at most $\beta^{-100}$ in the row regime. The ordinary vacuum row sum is at most $C\beta^{4-3A/200000}\le\beta^{-100}$. For nonfinal inverse steps the full charge costs at most $C\beta^{A+3}/u\le\beta^{2A}$ in the row regime. For the vacuum the ordinary row sum is at most $C\beta u^{-5}\le\beta^{2A}$. For $t>\beta^2$ the onsite inverse term without residual cancels between seams. The remaining weighted sums cost $C/t^2$ or $C\beta^2/t^2$ respectively, the latter integrating to $C$.

In the common onsite unitary congruence for $J$, with six ordered skew pairs per site, write $G_\eta(t)=B^\eta(t)^{-1}$ and $F_\eta(t)=\operatorname{Pf}(-B^\eta(t))/\operatorname{Pf}(C)$. The denominator follows the same congruence. Onsite propagation (3) gives for reference signs $\eta'$,

$$
\frac{F_\eta(0)}{F_{\eta'}(0)}=
\exp\left[-\tfrac12\int_0^\infty
 \operatorname{Tr}\big((G_\eta(t)-G_{\eta'}(t))\,\mathrm iJ\big)\,dt\right].
$$

The common leading coefficient at infinity fixes the sign. Only the fully shifted inverse is used. Removing a shift from the shifted exponent uses $1+\mathrm i q_x\lambda_1\lambda_2$ for the ordered pair. The seam change factor $s_\gamma$ of a Wick cycle is the product of the changed signs to the winding powers because the individual polynomial steps have unique short lifts. Expanding $s_\gamma=1+(s_\gamma-1)$ and summing the unmarked cycles restores the reference vacuum except at the marked pairs, by onsite propagation (4). Returning that partial vacuum to the original integral uses $1-\mathrm i q_x\lambda_1\lambda_2$ on each visited pair. The same negative insertions apply to open systems in (6). Every pair is eligible before contraction with general external rows. Disjointness hence limits the combined number of potential factors to twelve per site. Apply (5) to the entire product before dropping those exclusions in numerical sums.

With both the join and its optional reinsertion, the two respective costs are

$$
2\beta^{-30A}(1+2\beta^{-30A}C^2\beta)\le4\beta^{-30A},
\qquad
\beta^{1-30A}(1+\beta^{1-30A}\beta^3)\le2\beta^{1-30A}.
$$

In either case sum residuals geometrically. A trace has $12V$ starts and low integration length $\beta^2$. A cycle with $j\ge1$ joins costs at most $24V(C\beta^{-28A})^j$ or $24V(C\beta^{1-28A})^j$ after weighting. Each end determines the next onsite partner. Unordered marked cycles have their factorial before relaxing disjointness, and the trace series has its exponential factorial. Every term left in the seam subtraction has a changed winding of length at least $N$. Counting one choice of selected path and treating the others by ordinary bounds yields in the row range

$$
|1-Z_\eta/Z_4|
\le CV\beta^{3A}e^{-\tau E_*N}
 \exp(CV\beta^{3A}e^{-\gamma_{\rm ord} E_*N})
\le e^{-(1-\xi)E_*N}.
$$

Here $\tau=1-\xi/2$. In the vacuum range the all-ordinary sum gives

$$
|1-Z_\eta/Z_4|
\le \exp(CV\beta^{3A}e^{-\gamma_{\rm ord} E_*N})-1
\le e^{-E_*N/400000}.
$$

Both last inequalities follow from $E_*N/\log N\to\infty$. The charge identity for a real spin seam gives real oriented partitions. Empty-list reflection yields $|Z_\eta|\le Z_4$, hence $0\le1-Z_\eta/Z_4$ and $Z_4/Z_\eta\le2$ eventually.

For open rows the last selected inverse costs $C_\sigma/u$ at fixed ends. The weighted sum through $b-1$ joins is bounded by $(C_\sigma/u)(C\beta^{-28A})^{b-1}$. Expand block endpoints only with a join or a residual, whose gain absorbs the $Cw^4\le C\beta^2$ cost. Keep the direct two-block matrix element intact. Partition each axis into intervals of length $w,w+1$ using $w^2<N$. After extracting the claimed exponent of the minimum sum $D$ of paired support distances, the box kernel has rate $\xi E_*/2$ and bounded row and column sums since $E_*w\ge1/2$. Weighted Cauchy–Schwarz recovers the original Euclidean row norms. Sum the $(2h)!/(2^h h!)$ matchings for fixed $h$. Fixed-cube polynomial columns add at most the two constituents already counted. For arbitrary site degree the ordinary kernel has rate $(1/40000-\gamma_{\rm ord})E_*$ after weighting, giving row sum $C u^{-5}$ by the four-dimensional exponential. The next label is determined by each distinct end coordinate, as in onsite propagation (8).

### 6. Physical floor, lines 448–493

Use $3\mid N$, $\beta=4\log N$, $t=N/3$, $Z_N=Z_1$. Keep the original two histories, clover placements, point probe, spatial sink and unit centered difference. Let $p_-$ denote odd thermal probability. Under (1) put $x=e^{-E_*N/400000}$. Both $Z_{\rm periodic}/Z_4$ and $Z_1/Z_4$ belong to $[1-x,1]$. One-loop exclusion §2 gives

$$
0\le 2p_-=1-\frac{Z_{\rm periodic}}{Z_1}\le\frac{x}{1-x}.
$$

For $p=\min(p_-,1-p_-)$ either determinant or numerator floor in (6) forces $p>0$ and $\log((1-p)/p)\le C_\kappa\log N$ by spectral rate (8). Yet $p\le p_-$ implies

$$
\log\frac{1-p}p\ge \log\frac{2-3x}{x}\ge E_*N/400000
$$

for $x\le1/3$. This contradicts $E_*N/\log N\to\infty$ along any subsequence satisfying (1). The excluded threshold includes equality. With $\alpha_*=2G_0+4I_W$ from one-loop exclusion §1, moving exclusion (2) uses exactly the same normalized alternatives. Therefore

$$
\max\left(\frac{N^9|\widehat\delta_t|}{Z_N^2g^4},
           \frac{N^{10}|P_t|}{Z_N^2g^4}\right)\ge\kappa
\quad\Longrightarrow\quad
-a_*\beta^{-667/2000}\ell^{11/3}<m\le
 -\alpha_*g^2+C_\kappa g^{2+1/100}.
$$

## Reproduction

Submitted checker from the reviewed commit, run from the repository root.

```sh
git show 4fac573b08b20d854cfb1d7174edab7a394ffad7:n1/research/november_majorana_transfer_20261201/check_wilson_inner_propagation_dec15.py | python3 -I -B -
```

```text
{'exact gap': 5, 'fair proposals': 5, 'mirror parity': 10, 'separated on circle': 10, 'both hit possibilities': 10, 'cyclic footprints': 160, 'translation exact': 6, 'entry width': 4096, 'child degree': 4095, 'total degree': 4095, 'conditional offspring': 6573, 'gain': 1, 'past old endpoint': 1, 'local range': 1, 'vacuum log budget': 1, 'row pressure': 300, 'row cut': 300, 'residual ordinary': 300, 'selected': 300, 'all ends': 300, 'pair reinserted': 300, 'after join': 300, 'endpoint sum': 300, 'axis rate': 300, 'incomplete final interval': 4800, 'seams': 6647, 'odd probability': 3519, 'parity odds': 3128}
39863 exact checks passed
```

Independent diagnostic run with `python3 -I -B -` and SymPy 1.14.0. The placement test maximizes child hits using only the current band and checks the waiting and final marginals. The finite skew model sums differences of complete cycle weights between two signs, which is the marked-cycle expansion after summing each cycle's two seam values. It includes unshifted singular matrices and multiple disjoint cycles. The last test checks the full-length charges on lifted walks. These are finite algebra and counting checks. The asymptotic bounds use the arguments above.

```python
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import prod
from sympy import I, Matrix, Rational, diag, expand, kronecker_product, zeros

count = Counter()
def check(label, claim):
    assert claim, label
    count[label] += 1

# A worst placement using the current band, before the next bit.
# r=1, r0=2. The first child starts at the parent.
def W(j):
    return 41*(j+1)*2**j

def test_bands(n):
    cache = {}
    def starts(x,d):
        if (x,d) not in cache:
            cache[x,d] = [s for s in range(n) if any(
                min(t,2*n-t) <= 2*(d+2)
                for t in ((2*s+1+off-2*x)%(2*n) for off in (0,n)))]
        return cache[x,d]
    def hit(a,j,x,d):
        return any((s-a)%n < W(j) for s in starts(x,d))
    def refine(a,j,x):
        # Choose the split maximizing the number of child hits
        # across both alternatives. An actual singleton can only reduce it.
        d = 2**(j-1)
        options = (a, (a+W(j)-W(j-1))%n)
        def score(z):
            return sum(hit(b,j-1,y,d) for y in (x,z) for b in options)
        z = max(range(x-d,x+d+1), key=score)
        check("adaptive mean", F(score(z),2) <= 1)
        return [(b,[y for y in (x,z) if hit(b,j-1,y,d)]) for b in options]
    waiting, final = Counter(), Counter()
    root = first = second = 0
    for a in range(n):
        if hit(a,2,0,4):
            root += 1
            level = refine(a,2,0)
        else:
            level = [(a,[]), ((a+W(2)-W(1))%n,[])]
        for b,children in level:
            waiting[b] += 1
            first += len(children)
            nexts = [refine(b,1,x) for x in children]
            for bit in (0,1):
                c = (b+bit*(W(1)-W(0)))%n
                second += sum(len(v[bit][1]) for v in nexts)
                final.update((c+i)%n for i in range(W(0)))
    check("levels", 0 < second <= 2*first <= 4*root)
    check("waiting", len(waiting) == n and set(waiting.values()) == {2})
    check("singleton", len(final) == n and set(final.values()) == {4*W(0)})
    check("waiting hits", sum(v for a,v in waiting.items() if hit(a,1,n-1,2))
          == 2*sum(hit(a,1,n-1,2) for a in range(n)))

for n in (4*W(2)+7,4*W(2)+8):
    test_bands(n)

# Enumerate alternating cycles of a three-site skew matrix.
def match(L):
    if not L:
        yield 1, ()
    for j in range(1,len(L)):
        for sign,tail in match(L[1:j]+L[j+1:]):
            yield (-1)**(j-1)*sign, ((L[0],L[j]),)+tail

def pf(A,L):
    return expand(sum(sign*prod(A[i,j] for i,j in edges)
                      for sign,edges in match(L)))

def slots(mask):
    return [i for i in range(6) if (mask >> (i//2))&1]

def components(edges):
    pending = list(edges)
    while pending:
        part = [pending.pop()]
        for _ in range(len(edges)):
            sites = {x//2 for edge in part for x in edge}
            for edge in pending[:]:
                if any(x//2 in sites for x in edge):
                    part.append(edge)
                    pending.remove(edge)
        yield part

skew = Matrix([[0,1],[-1,0]])
singular = mixed = 0
for r in (1,2,3):
    for unit in (3,7):
        q = [I*Rational(j+1,unit) for j in range(3)]
        shift = lambda m: diag(*(q[j]*skew if m>>j&1 else zeros(2)
                                  for j in range(3)))
        P,G = {},{}
        for sign in (-1,1):
            H = Matrix([[r,-1,-sign],[-1,r,-1],[-sign,-1,r]])
            A = kronecker_product(H,skew)
            G[sign] = (A+shift(7)).inv()
            P[sign] = [pf(-A-shift(m),slots(7)) for m in range(8)]
            singular += int(P[sign][0] == 0)
            for m in range(8):
                removed = sum(prod(q[j] for j in range(3) if t>>j&1)
                              *pf(G[sign],slots(t)) for t in range(8) if not t&m)
                reinserted = sum(prod(-q[j] for j in range(3) if t>>j&1)
                              *pf(-A,slots(7^t)) for t in range(8) if not t&~m)
                check("remove", expand(P[sign][7]*removed-P[sign][m]) == 0)
                check("reinsert", expand(reinserted-P[sign][m]) == 0)
        marked = 0
        for m in range(8):
            for parity,edges in match(slots(m)):
                c = parity*prod(q[j] for j in range(3) if m>>j&1)
                parts = list(components(edges))
                for part in parts:
                    c *= (prod(G[1][i,j] for i,j in part) -
                          prod(G[-1][i,j] for i,j in part))
                mixed += int(len(parts)>1 and expand(c)!=0)
                marked += c*P[-1][m]
        check("marked", expand(P[1][0]*P[-1][7]-P[1][7]*marked) == 0)
check("coverage", singular>0 and mixed>0)

# Allow backtracking. R denotes a residual and Q an inverse last step.
for walk in product(range(-2,3), repeat=6):
    if sum(walk) < 7:
        continue
    for kinds in ("RRRRRQ","QRQRRQ","RRQQQQ","QQQQQQ"):
        b = kinds.count("Q")
        levels = {next(i for i in range(6) if sum(walk[:i+1])>=j)
                  for j in (2,4,6)}
        sel = [i for i in levels if kinds[i]=="R"]
        sel += [i for i,z in enumerate(kinds) if z=="R" and i not in sel][:2]
        check("lift", len(levels)==3 and 2*(len(sel)+b-1)+abs(walk[-1]) >= 7)
print(singular, "singular unshifted cases,", mixed, "nonzero multiple-cycle terms")
print(dict(count))
print(sum(count.values()), "exact checks passed")
```

```text
4 singular unshifted cases, 42 nonzero multiple-cycle terms
{'adaptive mean': 4785, 'levels': 2, 'waiting': 2, 'singleton': 2, 'waiting hits': 2, 'remove': 96, 'reinsert': 96, 'marked': 6, 'coverage': 1, 'lift': 1824}
6816 exact checks passed
```

Signed by OpenAI Codex GPT-6 /root/rate_review, under Li Botao.
