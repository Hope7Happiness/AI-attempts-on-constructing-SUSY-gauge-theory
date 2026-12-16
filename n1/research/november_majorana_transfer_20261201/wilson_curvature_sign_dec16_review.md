# Independent review of the reflected Wilson sign test from local curvature moments

[Issue 270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), `november-majorana-source-pressure-20261201`, Wilson–Majorana C14 and C18 at B08, D01 and E07. Human operator Li Botao. Manuscript and submitted checker by OpenAI Codex GPT-6 `/root`. Distinct internal AI review by OpenAI Codex GPT-6 `/root/overlap_review`, 16 December 2026, UTC.

**Accepted (1)–(5) at `518587c57377030ff62ad3b16b6d63e2a5d9fe90` given the pinned local moment and scalar face estimates.** No blocking defect found. The joint failure estimate is for specified cells under the pure gauge probability. The all-pass conclusion is simultaneous in mass and real seam. It supplies no uniform lower bound on the probability that every cell passes.

I authored neither reviewed file and supplied no part of this proof. I previously reviewed Wilson cell and support estimates and contributed upstream geometric transport to the separate adjoint overlap workstream. This review covers the two files added at the head. This is an internal technical review without a grade or formal verification claim.

## Immutable sources

The table follows the sole-parent chain after input main. The local moment input agrees with its own commit. Every other listed project dependency agrees with input main. The older reference `154e3f550b563977d207c7684456a7356dab35a7` in the charge source is a commit containing precisely the listed center-index blob. Paths are relative to `n1/research/november_majorana_transfer_20261201`. SHA-256 covers raw Git payloads. I verified the manuscript pins and the [Overlap](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L52-L63), [Cliff](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Cliff.lean#L34-L74) and [Gap](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Operator/Gap.lean#L21-L216) donor hashes against the full-operator manifest. I checked [Aoki et al., arXiv 2407.17708v2](https://arxiv.org/pdf/2407.17708v2), Definition 3.3, Lemma 3.4 and Theorem 3.8 using the text reproduced by `pdftotext -layout` from the hashed paper. The continuum index theorem and the fixed smooth-family lattice index theorem are analytic inputs. No Lean build was run.

| Revision | Commit | Tree | SHA-256 of commit | SHA-256 of tree |
|---|---|---|---|---|
| Input main | `663477021a165941173251130af3282fbbb93757` | `30497a304a520c2f676bada9f954cf9141f4586e` | `f9ee7fa18b1a9b4efe58da13eedeb8bc37622f431506b16b96e0176d1a686bb4` | `80098ce563fac697ae10eb7a5fb055c737dab3c9d7166191db56e424faf61aa0` |
| Local moments and sole parent | `51e09bf306fc50d1b19bca7476232312e0632c5e` | `455667e1fd12c41d9c2403374c1e4114276f738b` | `832e6fa3fe530da992901182c34ea6e2052510b0754c562e296152f36daa610b` | `c04d3caf77e2edf62986fd1e4d24f4704fd722edbb583905e5f949499246c241` |
| Reviewed | `518587c57377030ff62ad3b16b6d63e2a5d9fe90` | `86b78bd9fcedce4cca84be80e33be52d143aa464` | `0064ca47e3c6e3b8673b0914625b4d756b3d3bafbe2a3c48a06090aa89c0c2b1` | `c8747d27ab12116e4c22f603ff3a827616949b42919f1fd279359f15866a0497` |

| Source | Git blob | SHA-256 |
|---|---|---|
| `wilson_curvature_sign_dec16.md` | `b9f9684dd23ea435779f8152d675fe1320702ab3` | `b0197ee3471251268322e6fee92d38b9a3a471b97f374bf2f8598203d9f14d1f` |
| `check_wilson_curvature_sign_dec16.py` | `ee70ab8cc00e5b2b487d546b7d18cc7dd5e3f092` | `8b480dad7dd788797314233d642fce635c4c0291125cedc8e0e86af185d53581` |
| `wilson_curvature_moments_dec16.md` | `ec5eb99a596247421947407c622f763b7bdd33bd` | `5caf43a42dc89eb1d084c130ec15eac5e23584ddadafc97c8e9ff9b55308ab74` |
| `wilson_energy_boxes_dec15.md` | `b1bcef7376f87e88649e32644270481923556a33` | `ba66d52c7f9ac4c406a49c94698acd77ba4099f01bb879afa22f43e8ef2162bc` |
| `../joint65_20261211/averaged_curvature_count_dec12.md` | `4c5a5a08ba7912aea4124441828933f82f5d63ab` | `511ed39e54005b4c586796de05354df887cf1def6d4a1d295b73d385ba2b079c` |
| `../overlap_adjoint_20261205/nonabelian_center_index.md` | `2d17682fdcb527df320e3797973cdd1b4a13802c` | `f9006f4364c8042322b34c7e2c1625b6094b1d622faf66d7c3068d61c013cdde` |
| `wilson_restricted_sign_dec12.md` | `14f86db51fda6831c02d9430ae7229d6d4124eb2` | `17f9bc63989d814890a32929ba13d7dab12f6288d50309efd6ae4222cc6f283a` |
| `../overlap_adjoint_20261205/quantitative_normalization.md` | `1c0b440b9dcc571ae4941fc828af3ff8a3554c9d` | `cda0a113fefa2af668108ba4b8bef181db24f0164b7d3d79c4b8e750eb23d45e` |
| `../overlap_adjoint_20261205/gauge_weight.md` | `b48862a87ad76d1e70707bb647f582671a73238f` | `a9a6ae89ee618ed675866a1e5916a867cd9c7c1aa22da1280ae411bb007a191b` |
| `../overlap_adjoint_20261205/smooth_index_bridge.md` | `c8f58df9632f992f9c1404a3302be2ca14ce7ca6` | `57af2d8665ad13c0989cc00863daccf9350efebdf69249dc82f0584e9f123948` |
| `adjoint_full_operator_audit.md` | `e0df2c4aea51bad1a8258f4d1d01f2cfa63d50e8` | `f3f3083e3c1dae7fdd2c97caa3fbded1a2df86d9d7e702b6ff6883f947bafa03` |
| `adjoint_full_operator_sources.json` | `b51853f63237ff5ad1f473e70d707ef04554cc34` | `518cadf7bc967fab0662dc79e7fab6f2ba6f2deef2b59ba6268f3ffb75e3dd96` |
| `wilson_signed_pressure_dec12.md` | `893f67f7d8ca929e450324d9ac63a467876355fd` | `95b528d18ccfca00d08a133de66112a3c13b152aaa27e42f918fafcac7ccd929` |
| `../joint65_20261211/creutz_response_dec12.md` | `a9e8d13e15d12ecf0e5cbad2e574240345787795` | `b37bbef3c3771b7180660c3abae8f1408bbfaf7eba63cb78ce27bd0cc9e6e608` |
| `../joint65_20261211/wilson_thermal_tails_dec12.md` | `bdd92061d8a44a6f38bc55222cb440319b45cd2e` | `2d55f83fffffbeebbd82f47e1cf973fa1033ff5bc1e420502834979b804de58c` |
| `../overlap_adjoint_20261205/nonabelian_index_review.md` | `fe47ae84324e2ab8951d1770299a60c91b3072ef` | `1f8cf9fbfd24623b1433a76b0ae6ff23e18d584a1b436b49c01f9775ca4693e8` |
| `../overlap_adjoint_20261205/smooth_index_bridge_review.md` | `e2c5d1c9e7952fc6997aa9dc810bab25d941d5ab` | `f9005b29abfe1b494f014cc0f223a8ea95bdc3e7eae93f9b054336ffd73126ad` |
| `../overlap_adjoint_20261205/check_nonabelian_center_index.py` | `f85821c92d8475e4d3e5d684a3b752b05afcedad` | `ce2c5acb2bd3ba0fac404bb3d77acdc71fafec5a4aa2689f2cdc93483b113e02` |
| `YM/CF/Lattice/Overlap.lean` | `87963f7dd352d0ef4ef29b075298251b2d95ad86` | `80559b4027fc19f5b84d9a7ec61434aa5a715866504678de9f69508a8e3f06e2` |
| `YM/CF/Lattice/Cliff.lean` | `aaea3fc5d8732937cb78b2bf3ab4575ca3fae30d` | `ad109e1a00a03e7b0a600bb9caa7661e9a07092d114c2c17b8cf7eb7f6edc46e` |
| `YM/CF/Operator/Gap.lean` | `db71bd3e8cf38dc64154e75552717e434acbc64d` | `397fe604231ed98f14f6488d466c8da8873d7b785066deab1ac07119af6d48e2` |
| Aoki et al., arXiv 2407.17708v2, pdf | external | `c6323676759e59174fd4c756676dfb732213be8561c5001ec2b30e1c5e115fb2` |
| Aoki et al., arXiv 2407.17708v2, txt | external | `06a82e78213a5f87467144a7574fe0f64d6aaa529a71d0a687a1c9d158a742ee` |

## 1. Deterministic compression

For the four unitary shifts $T_i$ with flat scalar seam, use the November increments $\mathrm{inc}_i=\mathrm{lap}_i+\gamma_i\mathrm{diff}_i$, with $\mathrm{lap}_i=1-(T_i+T_i^*)/2$, $\mathrm{diff}_i=(T_i-T_i^*)/2$ and $\gamma_i$ the Clifford matrices. Put $S_i=1-T_i$ and $K=\sum_{i\ {\rm axes}}\mathrm{lap}_i$. The Hermitian Wilson matrix $H_m=\mathrm{chir}\,D_W^\eta(m)$ satisfies

$$
 H_m^2=m^2 1+2(1+m)K+
 \sum_{i<j\ {\rm axis\ pairs}}S_i^*\mathrm{lap}_j S_i+\mathcal K .
$$

Indeed $\mathrm{inc}_i^*\mathrm{inc}_i=2\mathrm{lap}_i$, and the scalar part of the pair remainder is

$$
 \tfrac12 S_i^*[S_i,\mathrm{lap}_j]
 +\tfrac12[S_i,\mathrm{lap}_j]^*S_i
 =\mathrm{lap}_i\mathrm{lap}_j+\mathrm{lap}_j\mathrm{lap}_i
    -S_i^*\mathrm{lap}_j S_i .
$$

Here brackets are commutators. The remaining terms are $\gamma_j[\mathrm{lap}_i,\mathrm{diff}_j]+\gamma_i[\mathrm{lap}_j,\mathrm{diff}_i]-\gamma_i\gamma_j[\mathrm{diff}_i,\mathrm{diff}_j]$. The twenty differences per pair have coefficient norm $1/4$ each. Each exchanges two adjacent steps and has at most one additional common step, including any backtrack.

For a rectangle $Q$ of volume $v_Q$ with sides between $s$ and $8s$, remove the flat phase in its lift. Write $E_f=1-\operatorname{tr}_{\mathbf2}U_f/2$ for a fundamental face deficit and $E_Q$ for their internal sum. In the increasing tree frame a positive edge crosses at most $3(8s-1)$ later steps on commuting it back to its ordered position. The crossed faces are distinct by direction and level. Negative edges are inverses. With $\beta E_Q\le A_0v_Q$ the represented link error is at most

$$
 d\le C\sqrt{sE_Q}\le C s^{5/2}/\sqrt\beta .
$$

For an interval of $l$ sites the mean-zero square norm equals $l^{-1}$ times the unordered pair difference square sum. The coefficient after telescoping and Cauchy–Schwarz at the cut after $j$ sites is

$$
 \frac1l\sum_{\substack{0\le p<j\le q<l\\{\rm pairs\ across\ cut}}}(q-p)
 =\frac{j(l-j)}2\le\frac{l^2}8 .
$$

Telescope the four averaging projections and replace ordinary differences with covariant ones. For $z=z_0+z_1$ with constant part $z_0$, the internal unordered covariant edge energy $\mathcal E_Q$ then gives

$$
 \|z_1\|_Q^2\le Cs^2(\mathcal E_Q(z)+d^2\|z\|_Q^2) .
$$

The represented face chord is at most $\sqrt{8E_f}$. Both output and input multiplicities are bounded for each path type, also after taking the Hermitian part of the selected list. The operator norm of $\mathcal K_Q$ is at most $C\sqrt{E_Q}$ by row and column sums. Applying it to the constant part gives the sharper estimate

$$
 \|\mathcal K_Q z_0\|_Q^2
 \le C E_Q\|z_0\|_Q^2/v_Q
 \le C\|z_0\|_Q^2/\beta .
$$

The constant-constant term costs $\|\overline{\mathcal K}_Q\|_{\rm HS}\|z_0\|_Q^2$ by the normalized embedding. For the other terms, Young's inequality at fixed $\zeta>0$ gives an energy coefficient bounded by $Cs^4/\sqrt\beta+\zeta/2$ and a scalar cost bounded by

$$
 C s^9/\beta^{3/2}+C s^{7/2}/\beta+C_\zeta s^2/\beta
 \le C_\zeta s^4/\beta .
$$

Here $s\le H/32$, with $H$ the largest dyadic integer at most $\beta^{1/12}$, gives $s^4/\sqrt\beta\to0$ and $s^5\le\sqrt\beta$. This proves (3), including non-Hermitian sublists after taking their Hermitian parts.

## 2. Closed-cell allocation and reflection

Take $s$ the largest dyadic integer at most $\beta^{1/32}$. Since $H/s\to\infty$ is dyadic, eventually $32s\mid H$. With $H\mid L$ and even $n$ in $N=nL$, both $2H\mid N$ and $8\mid N$ hold. This verifies the arithmetic hypotheses of both probability inputs.

Partition each half-open cell on sites into disjoint boxes. For an output at distance at least four from the walls, the length-three rule puts both paths in the enlarged box clipped to the cell. This includes all intermediate sites of a backtrack. Every such ordered occurrence has exactly one owner. An occurrence with output on a shared plane is always left to the strip. For a partial operator $M$ the identity

$$
 \operatorname{Re}\langle z,Mz\rangle
 =\langle z,(M+M^*)z/2\rangle
$$

allows assignment by output alone even if the adjoint occurrence goes to a different rectangle. The full remainder is Hermitian. The enlarged boxes have lengths between $s$ and $s+8$ and uniformly bounded site and edge multiplicities.

A coordinate reversal on a local interval sends a face base coordinate $v$ to $L-v-1$ in a face direction and to $L-v$ in a transverse direction. It reverses the appropriate directed links. Thus it preserves the deficit, containment and sharing count. The sixteen pullbacks are permuted by any further coordinate reflection. They form an invariant test on the closed-cell links. Only the forward allocation is needed for the global form. The reflected tests use the reflected trees and path lists explicitly allowed by the moment input. There is no requirement that the original compression equal its individual reflected value. Removing the phase locally makes the test independent of the seam.

## 3. Simultaneous probabilities

Fix $j$ distinct cells before sampling. For each failed cell select a contained face or a reflected cube and one of the two sums with value at least $\delta/2$. There are at most $C(L+1)^4$ choices per cell. Keep a largest witness type of size $i\ge j/3$. In the two face cases each distinct face has at most four owners, because only the two transverse directions allow sharing. A cube of $3r$ bonds per axis, $r=\lceil u^{-1/2}\rceil$, contains at most $Cr^3$ wall faces by counting the fixed-width layers and the six orientations. The distinct faces therefore have total deficit at least $i\delta/8$. Energy boxes (6) gives log probability at most $-c\delta\beta i+Ci(1+r^3)$.

For the rectangle case a cube meets at most $C(1+r/s)^4$ enlarged boxes. Each marked cell uses just one reflection. Any site lies in at most sixteen closed cells and in a bounded number of enlarged boxes per cell. Thus the local moment (1) applies to a deterministic list with uniform overlap, including boundary coincidences. The reflected supports obey the same bound. With $\ell=1+\log\beta$, exponential Markov gives log probability at most

$$
 -c\delta\beta i+C i (r/s)^4(1+s^4\ell/H).
$$

This invocation uses the list estimate before any field-dependent choice. Its larger-chart repetition uses $32s\mid H$ and an even number of slabs. A reflected mark is pulled back as a function of the reversed links. Its interior support remains interior. The proof needs neither independent rectangles nor independent neighboring cells.

The two mass hypotheses imply eventually

$$
 \beta^{-13/24}\sqrt{\ell}\le u\le\sqrt{C_*}\,\beta^{-1/2},
 \qquad
 r^4\le16u^{-2}=o(\beta H/\ell).
$$

In particular $s/r\to0$, $r^3\le8\beta^{13/16}\ell^{-3/4}$, $r^4/s^4\le256\beta^{23/24}/\ell$ and $s^4/(\beta u)\le\beta^{-1/3}/\sqrt{\ell}$. Both witness costs beyond the negative term are $o(\beta i)$. The union costs at most $j(\log C+4\log(L+1))=o(\beta j)$ since $L\le\beta$. This proves (1) for arbitrary specified lists with the same eventual constants. At $u=\beta^{-1/2-\epsilon}$ the ratio $\beta u^2 H/\ell$ diverges for $0<\epsilon<1/24$.

## 4. Global form and gap

Every unassigned output is within three lattice steps of a grid plane. The charged face is at most three more steps away. Each elementary face is wholly in a closed cell because its coordinates are singletons or unit intervals with integral endpoints. In the direction of the nearby plane any containing interval has that plane as a wall for large $L$. This proves the twelve-site strip bound, including intersections of walls and periodic identifications.

For a product rectangle $P$ of $r$ through $2r$ sites per axis, enlarge by six sites in the periodic lift. A path with either endpoint in $P$ has its intervening face in this enlargement. Each enlarged interval has span at most $2r+11\le3r<L$ eventually and meets at most two closed cells. If its intersection with one cell $[c,c+L]$ is $[p,q]$, then

$$
 c\le\min(p,c+L-3r)\le p\le q\le\min(p,c+L-3r)+3r\le c+L .
$$

The product cubes cover the intersections inside at most sixteen cells. Every $Q$ meeting $P$ meets a tested cube in its own cell. Its entire $Y_Q$ is charged in (4), even if $Q$ protrudes outside that cube. Each relevant unassigned face lies wholly inside one of the cubes in a containing cell with the nearby wall.

For good $Q$ the squared cost summed on $Q$ is $v_Q\|\overline{\mathcal K}_Q\|_{\rm HS}^2$. For bad $Q$ the half-chord charges at both endpoints cost at most $CE_Q$ in summed squares by bounded multiplicity. Both are paid by $Y_Q$. The corresponding unassigned charges cost at most a constant times the indicated strip sum. The bounded number of summands at a site therefore gives $\sum_{x\in P\ {\rm sites}}B_0(x)^2\le C\delta$ for the manuscript's total scalar cost $B_0$.

Apply Cauchy–Schwarz on $P$ and energy boxes (4) to $|z(x)|$. A scalar difference is bounded by the covariant difference by unitarity. The internal edge energies over $P$ sum to at most $2\langle z,Kz\rangle$, and over the good $Q$ to at most a fixed multiple thereof. Using $r^{-2}\le u$ gives

$$
 |\langle z,\mathcal K z\rangle|
 \le(C\sqrt\delta+C\zeta)\langle z,Kz\rangle+
 \left(C\sqrt\delta\,u+C_\zeta s^4/\beta\right)\|z\|^2 .
$$

Choose $\delta,\zeta$ small and then $\beta$ large. This proves (5) uniformly over flat phases. For a unit vector with $\|H_{-b}z\|\le b/2$, the real part of $D_W^\eta(-b)$ gives $\langle z,Kz\rangle\le3b/2$. The positive squares in §1 at $m=-1$ and the mass difference give

$$
 1-\frac b4
 \le 1-\frac{3b/2+u}{10}
 \le\|H_{-1}z\|^2
 \le(1-b/2)^2,\qquad
 1-\frac b4-(1-b/2)^2=\frac{b(3-b)}4>0 .
$$

This contradiction proves the claimed gap. It also permits continuous unitary phase changes on all four axes.

## 5. External index input and the Pfaffian

On a passing field every face obeys $\|1-U_f\|=\sqrt{2E_f}<\sqrt{2\delta}<1/960$. Quantitative normalization §1 places it in the strictly positive region of the overlap collar. The links are periodic fundamental lifts and the binary center cochain is zero. This check invokes a deterministic index result on the field. The Wilson action and probability remain unchanged.

I checked the subdivision and smooth-family inputs for this untwisted use. At represented defect $e\le1/60$, the four directional trisections of the center-index input keep intermediate defects at most $5e/4\le1/48$. The transverse loss comes from differentiating four unitary geodesics twice and is at most $13e^2/4$ per transverse step. Each mixed step contracts the relevant orientation by at most $17/50$. The net coefficient is bounded by $(17/50)^2+13/120<1/4$. In one split the displacement of the Hermitian kernel from the copied tuple is at most $4(1001/1000)/48<\sqrt{1-30/48}$. Rotating child slots preserves the copied commutator bound, and each spectator contracts to chirality through matrices whose ungraded real part is at least identity. The spectator sign traces vanish. The principal lifts of the mixed face rotations agree on the first two children, and the last inherits the parent sign. Transverse products remain on the same lift branch. All initial signs are trivial here.

I also checked the smooth real-bundle construction needed after twelve rounds directly. At this point $e\le1/(60\cdot4^{12})$. For vertices $x,y$ sharing a unit cube, choose a shortest corner transport $g_{xy}$ from $y$ to $x$, using the inverse on reversal and the same choice on common faces. In each cube fix a corner $r$. A loop through three corners has at most twelve steps. Sorting them by axis and cancelling inverse pairs inside the cube requires at most 66 elementary interchanges, so

$$
 \|g_{xy}-g_{xr}g_{ry}\|\le66e .
$$

Use real tensor-product corner weights $w_x$ from $\cos f(t),\sin f(t)$ on each interval, with $f$ smooth, flat at the ends, rising from zero to $\pi/2$ and $0\le f'\le\pi$. Such an $f$ is obtained by integrating a smooth cutoff between zero and one, supported in the interval and equal to one on the middle half, then scaling the integral to $\pi/2$. Then $\|w\|_2=1$ and $\|\partial_i w\|_2\le\pi$. Form the symmetric matrix $M_{xy}=w_xw_y g_{xy}$ on vertex color spaces, zero outside the active corners. It is smooth across faces by flatness. In the cube the column isometry with blocks $W_x=w_xg_{xr}$ has $W^*\partial_i W=0$. Its projector $P_0=WW^*$ therefore has flat projected connection. Block Cauchy–Schwarz gives

$$
 \|M-P_0\|\le66e,\quad
 \|\partial_i(M-P_0)\|\le2\pi\cdot66e,\quad
 \|\partial_iP_0\|\le2\pi .
$$

Let $P$ now denote the spectral projector of $M$ above $1/2$. On the circle of radius $1/2$ around one the two resolvent norms are at most four and two. The resolvent identity and its derivative give

$$
 \begin{aligned}
 \|P-P_0\|&\le4\cdot66e,\\
 \|\partial_i(P-P_0)\|
 &\le\tfrac12(4^2+8\cdot4+2\cdot8)2\pi\cdot66e
 =64\pi\cdot66e,\qquad \|\partial_iP\|\le3\pi .
 \end{aligned}
$$

The rank is three by continuous spectral separation. Subtracting the zero curvature of $P_0$ and expanding the two projection factors and the commutator gives

$$
 \|P[\partial_iP,\partial_jP]P\|
 \le (2\cdot4\cdot8+2\cdot64\cdot5)\pi^2\cdot66e
 <1/100 .
$$

On an edge choose the root at one endpoint. Then $M=P_0$ there, so the projected parallel transport is exactly the prescribed link. The real bundle is oriented because the edge maps lie in $SO(3)$ and the one-skeleton generates the fundamental group. Contracting a face through subrectangles incurs holonomy length bounded by its area times the curvature bound. The lifted endpoint is principal. Hence the obstruction to extending the chosen edge lifts over each face is zero. The oriented bundle has an $SU(2)$ lift, and the complexified adjoint has roots $0,2x,-2x$ for fundamental roots $x,-x$. Its degree-four Chern character is $4x^2=-4c_2$, giving index divisible by four on the flat torus. The thermal line is flat.

Further exact-edge trisections of this **fixed** smooth connection cost at most $4/100$ in the same copied comparison by the area bound and have copied gap at least $\sqrt{1-30/100}$. Rescale the common period to one. In Aoki et al. the spacing $a$ and fixed physical mass $M>0$ give dimensionless mass $-aM$ in the same Wilson polynomial. The triangle holonomy constant $F$ bounds the represented plaquette defect by $2Fa^2$. For $aM\le t\le1$ and $120Fa\le M$,

$$
 \sigma_{\min}(H_{-t})\ge\sqrt{1-60Fa^2}-(1-t)
 \ge t-60Fa^2\ge aM/2 .
$$

Theorem 3.8 thus identifies the mass-one sign trace on these sufficiently fine refinements, up to a grading sign immaterial modulo four. This checks the external index input at its fixed smooth-family scope.

Returning to the original thermal kernel, $\nu=-\operatorname{Tr}\operatorname{sign}(H_{-1})/2\in4\mathbb Z$. The number of complex negative eigenvalues is $6V+\nu$ in dimension $12V$, unchanged on the mass and phase paths. At real endpoints put $J=C\,\mathrm{chir}$ and $A=H_{-b}$. The identity $A^TJ=JA$ splits the nondegenerate skew form into its eigenspace restrictions. If $d_\lambda$ is the complex multiplicity, then

$$
 \frac{\operatorname{Pf}(JA)}{\operatorname{Pf}(J)}
 =\prod_{\lambda\ {\rm distinct\ eigenvalues}}\lambda^{d_\lambda/2},
 \qquad
 \frac{\operatorname{Pf}(C)}{\operatorname{Pf}(J)}=(-1)^{3V}.
$$

The sign of the negative-exponent ratio in (2) is $(-1)^{6V+(6V+\nu)/2-3V}=1$. Only the Hermitian comparison is used between the real seams.

## Submitted checker

I ran the following shell block from the repository root with Python 3.13.2. All 84,409 checks passed. The pinned manuscript passed strict KaTeX parsing of 11 displays and 103 inline expressions. I separately replayed the pinned center-index checker. It passed all 24 directional orders, six orientations and 16 center assignments on the noncommuting strip.

```sh
rev=518587c57377030ff62ad3b16b6d63e2a5d9fe90
sub=n1/research/november_majorana_transfer_20261201
git show -s --format='%H %T %P' "$rev" "$rev^" "$rev^^"
git diff-tree --no-commit-id --name-status -r "$rev" | tr '\t' ' '
for f in wilson_curvature_sign_dec16.md check_wilson_curvature_sign_dec16.py
do
    git rev-parse "${rev}:$sub/$f"
    git show "${rev}:$sub/$f" | shasum -a 256
done
git show "${rev}:$sub/check_wilson_curvature_sign_dec16.py" | python3 -I -B -
```

```text
518587c57377030ff62ad3b16b6d63e2a5d9fe90 86b78bd9fcedce4cca84be80e33be52d143aa464 51e09bf306fc50d1b19bca7476232312e0632c5e
51e09bf306fc50d1b19bca7476232312e0632c5e 455667e1fd12c41d9c2403374c1e4114276f738b 663477021a165941173251130af3282fbbb93757
663477021a165941173251130af3282fbbb93757 30497a304a520c2f676bada9f954cf9141f4586e 8609bef29759ff6a5b72832e53b27aed12bca160 04f26cc20568aaee6af159ef6d389354aa34087f
A n1/research/november_majorana_transfer_20261201/check_wilson_curvature_sign_dec16.py
A n1/research/november_majorana_transfer_20261201/wilson_curvature_sign_dec16.md
b9f9684dd23ea435779f8152d675fe1320702ab3
b0197ee3471251268322e6fee92d38b9a3a471b97f374bf2f8598203d9f14d1f  -
ee70ab8cc00e5b2b487d546b7d18cc7dd5e3f092
8b480dad7dd788797314233d642fce635c4c0291125cedc8e0e86af185d53581  -
{'rectangle': 864, 'paths': 16002, 'multiplicity': 5382, 'assignment': 5382, 'whole': 546, 'wall': 588, 'two cells': 5097, 'witness': 6441, 'reverse': 6441, 'strip': 6441, 'containment': 5097, 'inside': 7776, 'sharing': 7776, 'involution': 7776, 'mass': 1000, 'gap': 1000, 'Pfaffian': 122, 'complement': 122, 'scale': 64, 'entropy': 64, 'border': 64, 'walls': 64, 'kinetic': 100, 'link error': 100, 'cross term': 100}
84409 exact checks passed
```

## Independent diagnostic

I ran the next block under `python3 -I -B -` with Python 3.13.2 and SymPy 1.14.0. It imports no submitted code. All 171,198 checks passed.

The first test treats shifts as free unitary generators commuting only with the spin algebra. It reduces Clifford signs and checks the Wilson identity at three masses for a polynomial of degree at most two. The geometric test separately retains the unreduced words. It traces the 60 distinct ordered path patterns under all sixteen reflections at wall, box and interior points with the cell grid translated relative to the site partition. The finite geometry examples test support and sharing only.

The remaining tests check the one-axis compression loads, the increasing tree, exponent budgets, corner sorting and the sign of a twelve-coordinate skew form after a complex basis change. The finite skew matrices test the charge congruence, including inertia values outside the untwisted index class. The index divisibility argument is in §5.

```python
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product

checks = Counter()
def test(k,ok):
    if not ok:
        raise AssertionError(k)
    checks[k] += 1

axes = range(1,5)
one = {((),()):F(1)}
def step(i):
    return {((),(i,)):F(1)}
def gamma(i):
    return {((i,),()):F(1)}
def add(*P):
    net = Counter()
    for p in P:
        net.update(p)
    return {k:v for k,v in net.items() if v}
def scale(q,p):
    return {k:v*q for k,v in p.items() if q*v}
def term(g,w,c):
    # Ordered Clifford monomial and reduced free shift word.
    for i,j in combinations(range(len(g)),2):
        if g[i]>g[j]:
            c = -c
    g = tuple(i for i in axes if g.count(i)%2)
    t = []
    for i in w:
        if t and i == -t[-1]:
            t.pop()
        else:
            t.append(i)
    return {(g,tuple(t)):c}
def mul(p,q):
    return add(*(term(g+h,w+v,a*b) for (g,w),a in p.items()
                 for (h,v),b in q.items()))
def star(p):
    return add(*(term(g[::-1],tuple(-i for i in w[::-1]),c)
                 for (g,w),c in p.items()))

def wilson():
    lap,inc = {},{}
    for i in axes:
        lap[i] = add(one,scale(F(-1,2),add(step(i),step(-i))))
        diff = scale(F(1,2),add(step(i),scale(-1,step(-i))))
        inc[i] = add(lap[i],mul(gamma(i),diff))
        test('diagonal',mul(star(inc[i]),inc[i]) == scale(2,lap[i]))
    supports = set()
    pieces = []
    for i,j in combinations(axes,2):
        paths = []
        for a in (-1,1):
            for b in (-1,1):
                for g,c in (((j,),-b),((i,),a),((i,j),-a*b)):
                    paths.append((g,c,(),a*i,b*j,()))
        for b in (-1,1):
            for c in (1,-1):
                paths.append(((),c,() if c==1 else (-i,),i,b*j,()))
                paths.append(((),c,(),-b*j,-i,() if c==1 else (i,)))
        test('absolute coefficient',sum(abs(c) for _,c,*_ in paths)==20)
        terms = []
        for g,c,p,a,b,q in paths:
            supports.add((p,a,b,q))
            terms.extend([term(g,p+(a,b)+q,F(c,4)),term(g,p+(b,a)+q,F(-c,4))])
        remainder = add(*terms)
        S = add(one,scale(-1,step(i)))
        square = mul(star(S),mul(lap[j],S))
        pieces.extend([square,remainder])
        test('Hermitian',star(remainder)==remainder)
        test('pair',add(square,remainder)==add(mul(star(inc[i]),inc[j]),
             mul(star(inc[j]),inc[i])))
    for m in (-1,0,F(2,3)):
        D = add(scale(m,one),*inc.values())
        test('Wilson square',mul(star(D),D)==add(scale(m*m,one),
             scale(2*(1+m),add(*lap.values())),*pieces))
    return sorted(supports)
supports = wilson()

def geometry():
    s,r,L = 8,67,768
    N = 2*L
    shift = (13,L+9,L+4,27)
    # The partition into P uses the torus origin, distinct from the cell grid.
    def interval(v):
        cycle,x = divmod(v,N)
        j = min(x//r,N//r-1)
        return cycle*N+j*r,cycle*N+(N if j+1==N//r else (j+1)*r)-1
    def walk(x,word):
        trace = [x]
        u = list(x)
        for j in word:
            u[abs(j)-1] += 1 if j>0 else -1
            trace.append(tuple(u))
        return trace
    def cover(x):
        low,high = interval(x)
        low -= 6
        high += 6
        return low,high
    def witness(x,c):
        low,high = cover(x)
        start = min(max(c,low),c+L-3*r)
        assert c <= start <= max(c,low) <= min(high,c+L) <= start+3*r <= c+L
        return start
    positions = [(v,v,v,v) for v in (0,1,3,4,7,8,9,L-5,L-4,L-3,L-1)]
    for i in range(4):
        for v in (0,3,L-3,L-1):
            positions.append(tuple(v if d==i else (d+4)*s for d in range(4)))
    used = Counter()
    for sign in product((-1,1),repeat=4):
        def reflect(t):
            return tuple(o+(v if a==1 else L-v) for v,o,a in zip(t,shift,sign))
        for x in positions:
            inner = all(4<=d<=L-4 for d in x)
            starts = [d//s*s for d in x]
            lo = tuple(max(t-4,0) for t in starts)
            hi = tuple(min(t+s+3,L) for t in starts)
            Q = [sorted(w) for w in zip(reflect(lo),reflect(hi))]
            for p,a,b,q in supports:
                # Keep every backtrack when forming the two paths.
                w = list(map(reflect,walk(x,p+(a,b)+q)))
                t = list(map(reflect,walk(x,p+(b,a)+q)))
                test('ends',w[-1]==t[-1])
                face = {w[len(p)],w[len(p)+1],t[len(p)+1],w[len(p)+2]}
                test('face',len(face)==4)
                if inner:
                    test('enlarged',all(low<=v<=high for y in w+t
                         for (low,high),v in zip(Q,y)))
                    for endpoint in (w[0],w[-1]):
                        test('Q witness',all(begin<=v<=begin+3*r for v,begin
                            in zip(endpoint,map(witness,endpoint,shift))))
                    continue
                limits = [(min(row),max(row)) for row in zip(*face)]
                choices = []
                for (l,h),o in zip(limits,shift):
                    choices.append([c for c in (o-L,o,o+L) if c<=l<=h<=c+L])
                cells = list(product(*choices))
                test('sharing',1<=len(cells)<=4)
                used[len(cells)] += 1
                for origins in cells:
                    test('strip',any(min(v-o,o+L-v)<=12 for y in face
                        for v,o in zip(y,origins)))
                    for endpoint in (w[0],w[-1]):
                        lower = list(map(witness,endpoint,origins))
                        test('whole face',all(m<=l<=h<=m+3*r
                             for m,(l,h) in zip(lower,limits)))
    test('all multiplicities',set(used)=={1,2,4})
geometry()

def compression():
    for m in range(2,65):
        for j in range(1,m):
            load = F(sum(q-p for p in range(j) for q in range(j,m)),m)
            test('Poincare',load == F(j*(m-j),2) <= F(m*m,8))
    for v in product((0,1,7,63),repeat=4):
        for i in range(4):
            if v[i]==63:
                continue
            # Commute the extra positive step left through the later runs.
            partial = list(v)
            faces = set()
            for j in range(3,i,-1):
                while partial[j]:
                    partial[j] -= 1
                    faces.add((i,j,tuple(partial)))
            test('tree',len(faces)==sum(v[i+1:])<=3*63)
    for j in range(1,13):
        scale = F(j,144)
        test('form',4*scale<F(1,2) and 9*scale-F(3,2)<=4*scale-1
             and F(7,2)*scale-1<=4*scale-1)
    a,r,h = F(1,32),F(13,48),F(1,12)
    test('mass',4*a-1+2*r==F(-1,3))
    test('entropy',3*r==F(13,16) and 4*r-4*a==F(23,24) and 4*r-h==1)
    for k in range(1,101):
        b = F(k,100)
        test('contradiction',1-F(1,10)*(F(3,2)*b+b)-(1-b/2)**2 ==
             b*(3-b)/4 >= b/2)
compression()

def interpolation():
    e = F(1,60*4**12)
    test('defect',66*e <= F(1,64) and 704*10*66*e < F(1,100))
    test('split',F(1001,1000)**2*(1-F(1,4*48**2))>=1 and
         (4*F(1001,1000*48))**2 < 1-F(30,48))
    test('round',F(17,50)**2+F(13,120)<F(1,4))
    def path(x,y):
        if x>y:
            return [-i for i in path(y,x)[::-1]]
        return [i*(b-a) for i,(a,b) in enumerate(zip(x,y),1) if a!=b]
    corners = list(product((0,1),repeat=4))
    for x,y,r in product(corners,repeat=3):
        w = path(x,y)+path(y,r)+path(r,x)
        swaps = 0
        for i in range(len(w)):
            for j in range(len(w)-1):
                if abs(w[j])>abs(w[j+1]):
                    w[j],w[j+1] = w[j+1],w[j]
                    swaps += 1
        test('corner',swaps<=66 and all(w[k]==-w[k+1] for k in range(0,len(w),2)))
interpolation()

def orientation():
    from functools import lru_cache
    import sympy as s
    def pf(A):
        assert A.T == -A
        @lru_cache(None)
        def top(order):
            if not order:
                return s.Integer(1)
            return s.expand(sum((-1)**(k+1)*A[order[0],order[k]]*
                    top(order[1:k]+order[k+1:]) for k in range(1,len(order))
                    if A[order[0],order[k]]))
        return top(tuple(range(A.rows)))
    J = s.diag(*([s.Matrix([[0,1],[-1,0]])]*6))
    C = J*s.diag(s.eye(6),-s.eye(6))
    v = s.Matrix([1,2,1,-2,3,4])
    U = s.kronecker_product(s.eye(6)-2*v*v.T/(v.T*v)[0],s.eye(2))
    T = s.eye(12)
    T.col_swap(0,3)
    T[1,1] = s.I
    ref = pf(T.T*C*T)
    test('basis',ref != pf(C) and ref != 0)
    for m in range(7):
        d = [(-1 if i<m else 1)*(1+i%3) for i in range(6)]
        A = U*s.diag(*(s.eye(2)*v for v in d))*U.H
        test('paired',A.T*J == J*A and A.H == A)
        ratio = pf(-T.T*J*A*T)/ref
        nu = 2*m-6
        test('charge',ratio == (-1)**(6+3)*s.prod(d) and
             (ratio>0) == (nu%4==0))
orientation()
print(dict(checks))
print(sum(checks.values()),'independent checks passed')
```

```text
{'diagonal': 4, 'absolute coefficient': 6, 'Hermitian': 6, 'pair': 6, 'Wilson square': 3, 'ends': 25920, 'face': 25920, 'sharing': 20160, 'strip': 24960, 'whole face': 49920, 'enlarged': 5760, 'Q witness': 11520, 'all multiplicities': 1, 'Poincare': 2016, 'tree': 768, 'form': 12, 'mass': 1, 'entropy': 1, 'contradiction': 100, 'defect': 1, 'split': 1, 'round': 1, 'corner': 4096, 'basis': 1, 'paired': 7, 'charge': 7}
171198 independent checks passed
```

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI reviewer under Li Botao, 16 December 2026, UTC.
