# Independent review of the sparse Wilson shift from the compressed curvature

[Issue 270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), `november-majorana-source-pressure-20261201`, Wilson–Majorana C14 and C18 at B08, D01 and E07. Human operator Li Botao. Manuscript and submitted checker by OpenAI Codex GPT-6 `/root`. Distinct internal AI review by OpenAI Codex GPT-6 `/root/overlap_review`, 16 December 2026, UTC.

**Accepted (1)–(8) at `c5c259cdf38a1e19155d26d45e1ff0b84a35a1a9` given the pinned moment, rectangle and signed product estimates.** No blocking defect found. Equation (8) controls the additional scalar factors in the original signed integral for either mass sign. The density is unchanged. Removal of the shift from an observable remains separate.

I authored neither reviewed file and supplied no part of this proof. I previously reviewed the full cells, logarithmic supports and reflected sign estimates and contributed upstream geometric transport to the separate adjoint overlap workstream. This review covers the two files added at the head. This is an internal technical review without a grade or formal verification claim.

## Immutable sources

The table follows the sole-parent chain after input main. The local moments, reflected sign and signed products inputs agree with their respective commits. The other project dependencies agree with input main. Paths are relative to `n1/research/november_majorana_transfer_20261201`. SHA-256 covers raw Git payloads. I verified the manuscript pins and the [Overlap](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L52-L63), [Cliff](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Cliff.lean#L34-L74) and [Gap](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Operator/Gap.lean#L21-L216) donor hashes against the full-operator manifest. I use the parent product theorem as an input. No Lean build was run.

| Revision | Commit | Tree | SHA-256 of commit | SHA-256 of tree |
|---|---|---|---|---|
| Input main | `663477021a165941173251130af3282fbbb93757` | `30497a304a520c2f676bada9f954cf9141f4586e` | `f9ee7fa18b1a9b4efe58da13eedeb8bc37622f431506b16b96e0176d1a686bb4` | `80098ce563fac697ae10eb7a5fb055c737dab3c9d7166191db56e424faf61aa0` |
| Local moments | `51e09bf306fc50d1b19bca7476232312e0632c5e` | `455667e1fd12c41d9c2403374c1e4114276f738b` | `832e6fa3fe530da992901182c34ea6e2052510b0754c562e296152f36daa610b` | `c04d3caf77e2edf62986fd1e4d24f4704fd722edbb583905e5f949499246c241` |
| Reflected sign | `518587c57377030ff62ad3b16b6d63e2a5d9fe90` | `86b78bd9fcedce4cca84be80e33be52d143aa464` | `0064ca47e3c6e3b8673b0914625b4d756b3d3bafbe2a3c48a06090aa89c0c2b1` | `c8747d27ab12116e4c22f603ff3a827616949b42919f1fd279359f15866a0497` |
| Signed products and sole parent | `59d34f4f06c4acc6d824b9d87139602e0e1962e4` | `ea9c386bff6b9c283230e9a8d42a7785b209eb38` | `795c0356985019f74675256f93aab49b632dd05e713f372acec00af4b8a55f5b` | `124828e47f6c1b3c25e8a040eaa7ab98ccb60680d6fa8e57ba47995b8af82933` |
| Reviewed | `c5c259cdf38a1e19155d26d45e1ff0b84a35a1a9` | `00c89988a1a9bf46f61f7183b6607bad997737c0` | `8866f21e591c38bbfc4318b8866e41f6a24348b687c475cb2d974d32942326dd` | `5200a2af613b20fe1a3bff4144de56e6a5291b913787f6a08843f4153c3cecc7` |

| Source | Git blob | SHA-256 |
|---|---|---|
| `wilson_curvature_penalty_dec16.md` | `0149a5a228fe3bacfc55431c344ca658182f1994` | `539e3425d9a8e9c157d9b7eaedd9348c7bc7ad0c42f7093a135cbe65476095c5` |
| `check_wilson_curvature_penalty_dec16.py` | `6768f6f9fddb7d61d7103e1386ef73a281d77914` | `bc3870685c1fdfe2ee617fb2947d8718462cc85334726469bd5b0729249bfe25` |
| `wilson_curvature_products_dec16.md` | `be703b1e86630894579f864860e28ca66d066f99` | `3bdd102f44153dc2000f1fc0829e36f266e4b1de16e4d2ed28f2ebe075b25ac2` |
| `wilson_signed_mesh_dec15.md` | `c6c5ce14092f01d00033f3553f538102f446d31a` | `af248e90f867b9290a0442de8edef6d17646a6d90a3d416af7fbb5a75f5c21c7` |
| `wilson_sparse_penalty_dec15.md` | `eed16f661b8650a2cd661968ba8d7b10f1b909d4` | `c7202c6314a5f55974476f5bdd9cd660a8821b9986d1cefa94938716f7ba7af7` |
| `wilson_curvature_moments_dec16.md` | `ec5eb99a596247421947407c622f763b7bdd33bd` | `5caf43a42dc89eb1d084c130ec15eac5e23584ddadafc97c8e9ff9b55308ab74` |
| `wilson_energy_boxes_dec15.md` | `b1bcef7376f87e88649e32644270481923556a33` | `ba66d52c7f9ac4c406a49c94698acd77ba4099f01bb879afa22f43e8ef2162bc` |
| `wilson_curvature_sign_dec16.md` | `b9f9684dd23ea435779f8152d675fe1320702ab3` | `b0197ee3471251268322e6fee92d38b9a3a471b97f374bf2f8598203d9f14d1f` |
| `wilson_local_decay_dec13.md` | `9503ad0516d3606191ee553e491ab849872e0a47` | `594f890b934404a1ab7578289c2dc23a79cd86e61cba722ff5fa786efaa7df47` |
| `wilson_onsite_gap_dec13.md` | `89c53902ee31f6907ab494645780a8e091989663` | `0d7b967ea4b2038a943eda158413b5214ca4af739a2bd5ff16f61bec3463a4ea` |
| `wilson_full_cells_dec15.md` | `fb43f6125c0b54d4362ebb291d9676814ad0f26f` | `d3197319ac0c39d1c185df8bd0eeff84e5ca8f92fe6788a2b1a2d043ad389f9d` |
| `wilson_logarithmic_boxes_dec15.md` | `7da12840a9d2898e0dc158ce63a32a69d49073c3` | `4fdb8abb992dacefa75f9203604b755e0afb2faabeb69cfb15b863306db5edec` |
| `wilson_nested_cuts_dec13.md` | `05f36235fcc169c28191e916c1b0561a36ad7ef3` | `1f211d88048fdc4fbfc438774514055e9bc5e518163dc95660f85c6e042894f9` |
| `wilson_sparse_steps_dec13.md` | `8e9b8457282a10ec6795b38ef5b9d98c61f2236e` | `fd754f2244ebb3c1506d8396b5cfbbb70d87f3043197227e0a4ae7367cc2d900` |
| `wilson_signed_pressure_dec12.md` | `893f67f7d8ca929e450324d9ac63a467876355fd` | `95b528d18ccfca00d08a133de66112a3c13b152aaa27e42f918fafcac7ccd929` |
| `wilson_restricted_sign_dec12.md` | `14f86db51fda6831c02d9430ae7229d6d4124eb2` | `17f9bc63989d814890a32929ba13d7dab12f6288d50309efd6ae4222cc6f283a` |
| `adjoint_full_operator_audit.md` | `e0df2c4aea51bad1a8258f4d1d01f2cfa63d50e8` | `f3f3083e3c1dae7fdd2c97caa3fbded1a2df86d9d7e702b6ff6883f947bafa03` |
| `adjoint_full_operator_sources.json` | `b51853f63237ff5ad1f473e70d707ef04554cc34` | `518cadf7bc967fab0662dc79e7fab6f2ba6f2deef2b59ba6268f3ffb75e3dd96` |
| `YM/CF/Lattice/Overlap.lean` | `87963f7dd352d0ef4ef29b075298251b2d95ad86` | `80559b4027fc19f5b84d9a7ec61434aa5a715866504678de9f69508a8e3f06e2` |
| `YM/CF/Lattice/Cliff.lean` | `aaea3fc5d8732937cb78b2bf3ab4575ca3fae30d` | `ad109e1a00a03e7b0a600bb9caa7661e9a07092d114c2c17b8cf7eb7f6edc46e` |
| `YM/CF/Operator/Gap.lean` | `db71bd3e8cf38dc64154e75552717e434acbc64d` | `397fe604231ed98f14f6488d466c8da8873d7b785066deab1ac07119af6d48e2` |

## 1. Scale and support hypotheses

Keep the given $\beta=4/g^2$, $\ell=1+\log\beta$, $u=|m|$, $\beta u^2\le C_*$ and dyadic $H\le\beta^{1/12}<2H$. For fixed $A,\sigma$ in §1, the mesh supplies $E_*=|\log(1+m)|$, $b=u/512$, $M=16$, $n=\lceil16AM b^{-1}\log\beta\rceil$, $R=2n+8$, $S=\lceil A\log\beta/E_*\rceil$ and $w=\lceil1/u\rceil$. The new (1) replaces the old mesh restrictions on $u,L$. It gives

$$
 \frac{s^4}{\ell}\longrightarrow\infty,\qquad
 u^{-1}=o(\sqrt{\beta H/\ell}),\qquad
 u^{-4}=o(\beta^2 H^2/\ell^2).
$$

Hence $u\le 1/2592$ and $u^{-1}\le\beta$ eventually. Also $s^4/(\beta u)=o(\beta^{1/8-1+13/24}/\sqrt\ell)$ and $s^5\sqrt{\ell/\beta}\le\beta^{-11/32}\sqrt\ell$. The dyadic ratio $H/s$ diverges, so $32s\mid H$. Since $u/2\le E_*\le2u$, we have $w/R\to0$, $S/R<1/1000$, $R\ge s$ and $L\ge R s^4\ell^5\ge8\lceil u^{-1/2}\rceil$ eventually. These verify the parent scales, including $\beta u^2 H/\ell\to\infty$. The original integer $N$ needs no divisibility. Every regular comparison side $N'=n'L$ with even $n'$ has $2H\mid N'$ and $8\mid N'$.

For a scope check at $u=\beta^{-1/2-\epsilon}$, $\epsilon\ge0$, (1) requires $s^4/(\beta^{2\epsilon}\ell)\to\infty$. Therefore $L/(\beta^{1/2+3\epsilon}\ell^7)\to\infty$. The strict inequality $4(1/2+3\epsilon)<441/220$ gives $\epsilon<1/2640$. Conversely choose $s$ by rounding $\beta^{\epsilon/2}\ell^{1/2}$ up to a power of two, and $L$ by rounding $R s^4\ell^5$ up to a multiple of $H$. These obey (1) throughout this interval subject to $\beta u^2\le C_*$. The reflected sign result alone permits a wider range.

## 2. Polynomial tests and simultaneous cost

The last site interval has length below $2s$. Its enlargement by six on both sides has length below $2s+12\le8s$ eventually and fits within $3s$ of its initial corner. On each lifted axis the centers have spacing at least $s$. Thus at most $7^4=b_0$ listed cubes cover a site. No output is lost on a box boundary.

In mesh §2 use the Wilson increments $X_i=L_i+\gamma_i D_i$ for the forward unitary shift $T_i$, $L_i=1-(T_i+T_i^*)/2$, $D_i=(T_i-T_i^*)/2$ and Euclidean Clifford matrices $\gamma_i$. The pair $X_i^*X_j+X_j^*X_i$ has positive part $(1-T_i)^*L_j(1-T_i)$ and remainder of total absolute coefficient $2+1+1+1=5$ from Gap, lines 128–196. Each path difference interchanges two hops with at most one common extra hop, including backtracks. Assign each ordered occurrence by its output and then take the Hermitian part. For the full Hermitian remainder $\mathcal K$ this amounts to

$$
 \sum_{B\ {\rm boxes}}\tfrac12(1_B\mathcal K+\mathcal K1_B)=\mathcal K,
$$

where $1_B$ restricts sites to $B$. Both ends and all internal sites lie in its enlargement $Q$. The six pairs cost at most $6\cdot5\cdot2=60$ in operator norm by translation of the two endpoints, also on restricted outputs. The compression in the increasing tree frame uses an isometry with factor $v_Q^{-1/2}$ for $v_Q$ sites. Hence the squared Hilbert–Schmidt norm costs at most $12\cdot60^2=43200$. The flat scalar seam cancels after a site phase change on the lift. Tree paths have length at most $4(8s-1)$ and adjoint transport has degree two per quaternion link. Reversal conjugates the fundamental quaternion. Squaring the compression leaves degree at most $Cs$.

For the three statistics $Y$ of §2, each deficit $E_f$ is in $[0,2]$ with at most $6v_Q$ internal faces. This verifies all $B_Y$. For $h=1,2$ the binomial count of $Q_Y(h)$ has mean in $[\beta Y/2,11\beta Y/20]$ eventually, including the rounded trial number. The bounds $2/7<\log(4/3)<7/24$ follow by integrating $2/(1-x^2)$ from zero to $1/7$. At the stated thresholds the exponential moment bounds on the log errors per $h l_Y$ are

$$
 \frac{11}{60}-\frac34\log(4/3)<-\frac1{100},\qquad
 -\frac14+\frac34\log(4/3)<-\frac1{100}.
$$

These also cover nonintegral thresholds. For $a=40A$, $D_{\rm cut}=100(a+100)$, $\lambda=\sigma/(2000b_0)$, the face choice $T\ge100(D_{\rm cut}+1)$ suffices for (2). Both $A_0v_Q/\ell$ and $\beta v_Q\lambda^2u^2/\ell$ diverge by (1). The bounded number of local filters, with two extra tests only at the corner, gives $0\le q_x\le1$ and degree at most $C\beta s^5\le\beta^2$.

Fix the overlap including the factor sixteen of signed products (2). Among $j$ translated or reflected occurrences take $i\ge j/3$ of one type. If these are face exceptions with multiplicity at most $b'$, energy boxes (6) on their distinct faces bounds the log probability by $C_2 i-c_2 i T\ell/b'$. Choose $T$ to make this at most $-12D_{\rm cut}i\log\beta$. For the rectangle types take $A_0$ for this overlap in the local moment estimate. The moment variable there dominates the chosen exceptional statistic on the event. Markov gives the respective log bounds

$$
 Ci(1+s^4\ell/H)-ci s^4
 \begin{cases}
    A_0 & \text{for energy},\\
    \lambda^2\beta u^2 & \text{for compression}.
 \end{cases}
$$

Indeed $(1+s^4\ell/H)/(\beta u^2s^4)=1/(\beta u^2s^4)+\ell/(\beta u^2H)\to0$ and $\log\beta/(\beta u^2s^4)\to0$. Energy follows also since $\beta u^2\le C_*$. This gives $\beta^{-4D_{\rm cut}j}$ for the joint event. Repetitions are counted with multiplicity, with paths, reversed links and tree carried by the stated reflections. The test list is deterministic. No estimate on an irregular comparison array enters.

## 3. Global form and skew inverse

For $H_m=\mathrm{chir}\,D_W^\eta(m)$ and $K=\operatorname{Re}D_W^\eta(0)$, the full unordered covariant edge energy of a column $z$ equals $2\langle z,Kz\rangle$. On each ordinary enlargement the hypotheses of reflected sign (3) hold at $4A_0,\zeta=\lambda$ with compressed norm at most $2\lambda u$. Its price is therefore at most $\lambda\mathcal E_Q(z)+3\lambda u\|z\|_Q^2$ eventually, using the internal edge energy $\mathcal E_Q$ and $s^4/\beta=o(u)$. Sum with site and edge multiplicity $b_0$.

For the other boxes the form of the Hermitian part is the real part of the original form. Half the path cost goes to each endpoint. For every fixed path pattern both endpoint maps are translations, hence still injective on this subset of outputs. The total at a site is at most $W(x)$ of energy boxes (3), thirty times the largest represented chord at graph distance at most four from a face vertex. Every vertex of that face belongs to the radius-five cube. At a high site $W(x)\le60\le120 q_x$ by (2) at $h=2$. Else the represented chord squared is at most $8E_f$, so $W(x)\le W_*=\sqrt{28800T\ell/\beta}$. For the latter endpoints in an exceptional box with corner $y$ telescope a path of length at most $32s$ in $Q$. Their total cost is at most

$$
 W_*v_Q(2|z(y)|^2+64s\mathcal E_Q(z))
 \le q_y|z(y)|^2+\lambda\mathcal E_Q(z),
$$

since $q_y\ge1/2$ from the exceptional rectangle and $s^5W_*\to0$. Distinct corners cost one further copy of $q$. Thus the losses in the form for $H_{-1}^2$ are bounded by

$$
 4b_0\lambda K+3b_0\lambda u1+121q
 \le(\sigma/100)(K+u1)+121q.
$$

This gives (3). On zero extensions meeting only ordinary enlargements the entire second group vanishes, giving (4).

With the project charge $C$, $J=C\,\mathrm{chir}$ satisfies $J^T=-J$, $J^*J=1$ and $H_m^T J=JH_m$ for all sixteen real seams. Since $q$ is real and scalar per site, $B^\eta(t)=J W$ with $W=H_m+\mathrm i(q+t1)$ is skew. For a unit $z$ and $v=\|Wz\|$ use the imaginary part against $z$ and the real part against $\mathrm{chir}\,z$. They give $\langle z,qz\rangle+t\le v$ and $|\langle z,Kz\rangle+m|\le v$. If $m=-u$, $v\le1$, then $0\le q+t1\le2$ and

$$
 \begin{aligned}
 1-\tfrac{\sigma}{100}(2u+v)-121v
 &\le\|H_{-1}z\|^2\\
 &\le\left(v+\sqrt{(1-u)^2+2v}\right)^2
 \le1-u+(3+2\sqrt3)v\le1-u+7v .
 \end{aligned}
$$

The cross term between $(1-u)\mathrm{chir}$ and $\mathrm i(q+t1)$ vanishes. This implies $3u/4\le129v$. For $m=u$ the real part gives $v\ge u$. When $t\le1$ division by $1+t$ loses at most two and $3/(8\cdot129)>1/512$, including the easier $v>1$ case. When $t>1$ use $v/(1+t)\ge t/(1+t)>1/2$. The four Wilson increments each cost at most two, hence $(8+u+1+t)/(1+t)\le16$, proving (5).

## 4. Selected start and localized inverse

The radius-$3R$ test includes every intersecting enlargement, both of its rectangle statistics, and all listed faces of sites in that radius. At $\beta Y\le2l_Y$ the filter at $h=2$ gives $q_x\le C\beta^{-D_{\rm cut}}\le\beta^{-40A}$. The face chord is at most $e=4\sqrt{T\ell/\beta}$. Apply (4) to columns in radius $R$. Using $H_0$ at zero mass,

$$
 H_{-u}^2=u H_{-1}^2+(1-u)H_0^2-u(1-u)1
 \ge u^2 1-u(\sigma/100)(K+u1).
$$

At positive mass the real part gives $H_u^2\ge u^2 1$. Give this common lower bound weight $1-u$ and the identity $H_m^2=H_{-1}^2-1+u^2 1+2(1+m)K$ weight $u$. After (4) the excess over (6) is bounded below by

$$
 \frac{\sigma u^3}{100}1+
 u\left(1+2m-(2-u)\frac{\sigma}{100}\right)K\ge0.
$$

Compress the full square with the radius-$R$ site projection $\Pi$. Under the one-axis tilt by $\theta=\pm(1-\sigma)E_*$, only displacements of one in that axis contribute to the change of the Hermitian part. In axis $i$ the moving sum is

$$
 -2(1+m)(1-L_i)+
 \sum_{j\ne i\ {\rm axes}}(X_i^*X_j+X_j^*X_i-2L_j)
 \ge-2(1+m)1-2K-15e\,1 .
$$

Here the three pairs cost at most $5e$ each. Its multiplier is $\cosh\theta-1\le u^2$ with $2(1+m)(\cosh\theta-1)\le(1-\sigma)^2u^2$ by convexity of $\sinh$ and $2(1+m)(\cosh E_*-1)=u^2$. Reserve $(\sigma/2)H_m^2$. The remaining $K$ coefficient is at least $(1-\sigma/2)u-2u^2>0$. In units of $u^2$ the scalar is at least $37\sigma/25-99\sigma^2/100-15e\ge\sigma/2$ eventually. This proves local decay (6) after adding $t^2$, with only $e\to0$ required.

For unit source $f$ on $X$, now write $v=(W^\dagger)^{-1}f$ as in local decay. The weight $\exp(u d(\cdot,X)/10000)$ disturbs only eight unit hops by at most $9u/10000$ in total. By (5) the perturbation ratio is at most $9\cdot512/10000<1/2$, giving weighted norm at most $1024/[u(1+t)]$. In the localized equation one gets exactly

$$
 \Pi(H_m^2+t^2)\Pi v
 =\Pi(H_m+\mathrm i t)f
 +\mathrm i\Pi(H_m+\mathrm i t)qv-\Pi H_m^2(1-\Pi)v .
$$

The interior error uses $q$ only to $R+1$. The exterior error sees a distance at least $R-2w$ from $X$, with $u(R-2w)/10000\ge(32\cdot16\cdot512/10000)A\log\beta-C$. The two errors together cost at most $\beta^{-20A}$ using $u^{-1}\le\beta$, then $\beta^{-18A}$ after untilted inversion by (6).

Tilt only the source term. For tilted solution $z$ with tilted source $f'$, the two changed hops in the adjoint numerator give

$$
 \tfrac{\sigma}2(\|H_m z\|^2+(u^2+t^2)\|z\|^2)
 \le\|f'\|\left(\|H_m z\|+(t+Cu)\|z\|\right).
$$

Thus $\|z\|\le C_\sigma\|f'\|/(u+t)$. For $d(X,Y)\le2S$ the supports fit the short chart. The signed separation on a maximizing coordinate of a pair is at least $d(X,Y)-4w$ for all pairs. Since $E_*w\le4$ and $((B^\eta(t))^{-1})^\dagger=J(W^\dagger)^{-1}$, this proves the selected rate $(1-\sigma)E_*$ up to the additive $\beta^{-18A}$. The global weight gives rate $E_*/20000$ everywhere.

## 5. Truncation, supports and product

For $0\le t\le\beta^2$ use the onsite gap §3 dilation with off-diagonal blocks $W/(1+t),W^\dagger/(1+t)$. Its spectral modulus is in $[b,M]$. For the first-kind Chebyshev polynomial $T_n$ and $y(x)=(M^2+b^2-2x^2)/(M^2-b^2)$,

$$
 T_n(y(0))=\cosh(2n\operatorname{artanh}(b/M))
 \ge \tfrac12 e^{2nb/M}\ge\tfrac12\beta^{32A}.
$$

In the odd polynomial $p(x)=(1-T_n(y(x))/T_n(y(0)))/x$ of degree $2n-1$, use $2/b$ on $b\le |x|\le M$. For $|x|\le b$ the derivative ratio at $y(0)$ bounds the numerator by $nx^2/(Mb)$, giving $n/M$ there. The lower left block of the polynomial on the dilation, multiplied on the right by $J^{-1}/(1+t)$, gives $Q$ with $\|1-QB^\eta(t)\|\le2\beta^{-32A}$ and $\|Q-(B^\eta(t))^{-1}\|\le\beta^{-30A}$. The bound across the whole interval gives the required normalization $2/b+n/M$ for the first expansion.

From §1, $C(w^4+(S+1)^4)=o(\beta^2H^2\ell^2)\le\beta^3$ eventually, which proves (7) with the previous mesh bounds. If $d(X,Y)\le S$, each removed entry has distance in $(S,S+4w]\subset(S,2S]$. There are at most $Cw^4$ per row and per column. The source site can be anywhere in $X$ with the same original selected center, since the boundary estimate already loses $2w$. The ordinary and selected costs at distance $S$ have spare factors $e^{E_*S/40000}$ and $e^{\sigma E_*S}$ respectively. They dominate the block counts and both additive errors. This yields the two inverse prices, including the pointwise norm-one endpoint multipliers of signed mesh §1.

For $D=1-Q_SB^\eta(t)$ the untruncated identity holds at distances less than $S$. At $S,S+1$ at most nine sites enter, all retained distances at least $S-1$. The factors $16(1+\beta^2)$, $u^{-1}$ and the fixed one-site loss are absorbed by the margins

$$
 A(1/40000-1/50000)=A/200000\ge500,\qquad \sigma A\ge1000 .
$$

Beyond $S+1$ the entry is zero. At $t>\beta^2$ the exact step $(\mathrm i t)^{-1}J^{-1}$ has price $1/t$ and $D=-(H_m+\mathrm i q)/(\mathrm i t)$ has price $16/t$ without selection.

Divide each additional scalar $F_i$ by its stated price $b_i$. A selected quotient has modulus at most one on its event and at most $\beta^{2A}$ elsewhere since $E_*S\le A\log\beta+2u$. On failure some $Q_Y(1)\ge1/2$, so the product majorant works. For a divided potential,

$$
 \beta^{30A}q_x
 \le\beta^{30A}\sum_{Y\in\mathcal L_x\ {\rm occurrences}} Q_Y(2)
 \le\prod_{Y\in\mathcal L_x\ {\rm occurrences}}(1+\beta^{40A}Q_Y(2)).
$$

Both filters are small off the common exception $\beta Y>l_Y$. Each selected parent of radius $4R$ contains its test cubes by $3R+6s+6<4R$ eventually. It uses at most $2b_0$ rectangle occurrences through a given site, and boundedly many unit face cubes even counting repeated appearances in the radius-five lists. Explicit $q_x$ factors see rectangles only through their own corners. Thus fixed overlap of the selected parents and fixed potential multiplicity per site suffice before choosing $A_0,T$. All ordinary matrix factors can use empty lists.

In the first expansion, the dilation and its square have hop ranges one and two. Their fiber dimensions are fixed, link degrees polynomial in $\beta$ and link radii at most $C_0s$ for a fixed large $C_0$. Each kept pair uses a matrix polynomial with fixed site columns and up to two optional endpoint polynomials. There are at most $C w^8$ terms. A residual needs only a bounded number of site and stencil terms. The normalized coefficient sums are bounded by a fixed power of $\beta$ by the full-interval bound, $16(1+t)$, (7) and the minimum prices for $d\le S$. A divided potential needs one local polynomial with coefficient $\beta^{30A}$. For the large-$t$ inverse with endpoint multipliers, retain the normalized block with an empty test list. At first expansion the diagonal step leaves only $X\cap Y$, at most $Cw^4$ terms of unit-bounded endpoint factors and fixed spin entries. This also handles extended sets without treating a whole extended element as a single-site polynomial.

For recorded degree $d\le R$ the child radius is at most $2d+r_0$, $r_0=\lceil C_0s\rceil+2$. Kept endpoint sites are within $S+2w$ of the center. Residual terms allow one further hop. Thus $2R+r_0+S+2w+1<4R$ eventually, and the potential's own ordinary cube suffices as its parent. These properties persist under link reflection and conjugation.

Use signed products (3) at $\min(\epsilon,\log 2)$, counting each divided scalar once along with $k$ external factors. Restoring their prices gives (8) with $\prod_{i\ {\rm additional\ scalars}}(2b_i)$, the unchanged cost $\exp(\epsilon k+C(p+\Lambda/L))$ for $p$ fixed-endpoint transports of total length $\Lambda$ and the factor $(C\sqrt\beta)^h$ for $h$ deterministic unit or smaller ordered site rows. Different allowed seams and $t$ in the individual factors do not affect the argument. The original negative Majorana exponent, divisor $\operatorname{Pf}(C)$, all-antiperiodic $Z_4$ and periodic gauge links are preserved.

## Submitted checker

I ran the following shell block from the repository root with Python 3.13.2. All 60,362 checks passed. The pinned manuscript passed strict KaTeX parsing of 16 displays and 237 inline expressions.

```sh
rev=c5c259cdf38a1e19155d26d45e1ff0b84a35a1a9
sub=n1/research/november_majorana_transfer_20261201
git show -s --format='%H %T %P' "$rev" "$rev^" "$rev^^" "$rev~3" "$rev~4"
git diff-tree --no-commit-id --name-status -r "$rev" | tr '\t' ' '
for f in wilson_curvature_penalty_dec16.md check_wilson_curvature_penalty_dec16.py
do
    git rev-parse "${rev}:$sub/$f"
    git show "${rev}:$sub/$f" | shasum -a 256
done
git show "${rev}:$sub/check_wilson_curvature_penalty_dec16.py" | python3 -I -B -
```

```text
c5c259cdf38a1e19155d26d45e1ff0b84a35a1a9 00c89988a1a9bf46f61f7183b6607bad997737c0 59d34f4f06c4acc6d824b9d87139602e0e1962e4
59d34f4f06c4acc6d824b9d87139602e0e1962e4 ea9c386bff6b9c283230e9a8d42a7785b209eb38 518587c57377030ff62ad3b16b6d63e2a5d9fe90
518587c57377030ff62ad3b16b6d63e2a5d9fe90 86b78bd9fcedce4cca84be80e33be52d143aa464 51e09bf306fc50d1b19bca7476232312e0632c5e
51e09bf306fc50d1b19bca7476232312e0632c5e 455667e1fd12c41d9c2403374c1e4114276f738b 663477021a165941173251130af3282fbbb93757
663477021a165941173251130af3282fbbb93757 30497a304a520c2f676bada9f954cf9141f4586e 8609bef29759ff6a5b72832e53b27aed12bca160 04f26cc20568aaee6af159ef6d389354aa34087f
A n1/research/november_majorana_transfer_20261201/check_wilson_curvature_penalty_dec16.py
A n1/research/november_majorana_transfer_20261201/wilson_curvature_penalty_dec16.md
0149a5a228fe3bacfc55431c344ca658182f1994
539e3425d9a8e9c157d9b7eaedd9348c7bc7ad0c42f7093a135cbe65476095c5  -
6768f6f9fddb7d61d7103e1386ef73a281d77914
bc3870685c1fdfe2ee617fb2947d8718462cc85334726469bd5b0729249bfe25  -
{'radius': 2400, 'side': 672, 'anchor': 672, 'ends': 16772, 'faces': 16772, 'partition': 56, 'overlap': 16772, 'near': 1728, 'included': 1728, 'debit': 56, 'mean': 144, 'normalized': 48, 'threshold': 144, 'union': 256, 'majorant': 256, 'upper tail': 1, 'lower tail': 1, 'norm': 1, 'coercivity': 1, 'overlap charge': 3, 'combined': 594, 'reserve': 594, 'rate': 594, 'charges': 32, 'kinetic loss': 32, 'degree': 32, 'volume': 1}
60362 exact checks passed
```

## Independent diagnostic

I ran the next block under `python3 -I -B -` with Python 3.13.2 and SymPy 1.14.0. It imports no submitted code. All 50,695 checks passed.

The two-axis reduction uses two noncommuting adjoint rotations, a crossing output mask and four seam choices. It checks Hermitian allocation and normalized compression in the increasing tree. A separate seven-site, one-axis reduction restores the spin pairing and uses a nonconstant scalar potential that fails to commute with the Hermitian Wilson matrix. The tests include exact Schur pivots, the localized equation, rational tilts of both signs, the odd polynomial residual up to degree seven and the large-shift identity. The remaining checks cover rational filter tails, reflected and translated intervals with a long final box, clipping, supports and exponent budgets. These finite reductions test the algebra. The four-dimensional estimates and all-scale arguments are in §§1–5.

```python
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import ceil, comb
import sympy as sp

checks = Counter()
def test(key, ok):
    assert ok, key
    checks[key] += 1

def eq(key, A, B):
    test(key, (A-B).expand().is_zero_matrix)

def pos(key, A):
    A = A.expand()
    test(key, A == A.H)
    while A.rows:
        d = A[0, 0]
        test(key, d.is_Rational and d > 0)
        A = (A[1:, 1:] - A[1:, :1]*A[:1, 1:]/d).expand()

tensor, eye = sp.kronecker_product, sp.eye
N = 5
shift = sp.zeros(N)
for i in range(N):
    shift[i, (i+1) % N] = 1
Rx = sp.Matrix([[1, 0, 0], [0, 0, -1], [0, 1, 0]])
Ry = sp.Matrix([[0, 0, 1], [0, 1, 0], [-1, 0, 0]])
test("nonabelian", Rx*Ry != Ry*Rx)
g1, g2 = sp.Matrix([[0, 1], [1, 0]]), sp.diag(1, -1)
g1, g2 = (tensor(eye(N*N*3), g) for g in (g1, g2))
Id = eye(6*N*N)
P = tensor(sp.diag(0, 1, 1, 0, 0), sp.diag(0, 0, 1, 1, 0), eye(6))
base = None
for ax, ay in product((1, -1), repeat=2):
    Tx, Ty = shift.copy(), shift.copy()
    Tx[1, 2], Ty[2, 3] = ax, ay
    Tx, Ty = tensor(Tx, eye(N), Rx, eye(2)), tensor(eye(N), Ty, Ry, eye(2))
    X = Id-(Tx+Tx.T)/2 + g1*(Tx-Tx.T)/2
    Y = Id-(Ty+Ty.T)/2 + g2*(Ty-Ty.T)/2
    A = Id-Tx
    rem = X.T*Y + Y.T*X - A.T*(Id-(Ty+Ty.T)/2)*A
    eq("pair square", (-Id+X+Y).T*(-Id+X+Y), Id+X.T*Y+Y.T*X)
    test("crossing output", P*rem*(Id-P) != sp.zeros(Id.rows))
    part = (P*rem + rem*P)/2
    eq("pieces", part + ((Id-P)*rem + rem*(Id-P))/2, rem)
    E = sp.Matrix.vstack(*[
        tensor(ax**(i>=2)*ay**(j>=3)*(Rx**i * Ry**j).T, eye(2))
        for i, j in product(range(N), repeat=2)])
    eq("embedding", E.T*E, N*N*eye(6))
    B = E.T*part*E/(N*N)
    if base is None:
        base = B
    test("tree seam", B == base and B == B.H and B != sp.zeros(6))
    test("single pair bound", 0 < (B.T*B).trace() <= 6*10**2)

tensor, I, eye, rat = sp.kronecker_product, sp.I, sp.eye, sp.Rational
N, u, sigma, M = 7, rat(1, 4096), rat(1, 40), 16
Id, Id2 = eye(2*N), eye(4*N)
chir = tensor(sp.diag(1, -1), eye(N))
gamma = tensor(sp.Matrix([[0, 1], [1, 0]]), eye(N))
J = tensor(Id, sp.Matrix([[0, 1], [-1, 0]]))
q = tensor(eye(2), sp.diag(0, 1, rat(1, 2), 0, rat(1, 4), 0, rat(1, 8)))
P = tensor(eye(2), sp.diag(0, 1, 1, 1, 1, 1, 0))
inds = [j for j in range(2*N) if P[j, j]]
v = sp.Matrix([1 + j*I for j in range(2*N)])
x = sp.Symbol("x")
for seam, m in product((-1, 1), (-u, u)):
    T = sp.zeros(N)
    for j in range(N):
        T[j, (j+1) % N] = 1 if j+1 < N else seam
    T = tensor(eye(2), T)
    K, diff = Id - (T+T.T)/2, (T-T.T)/2
    H = chir*(m*Id + K + gamma*diff)
    eq("Wilson square", H**2, u*u*Id + 2*(1+m)*K)
    test("noncommuting", H*q != q*H)
    b = u/512
    t = rat(2, 3) if seam == 1 else 0
    W = H + I*(q+t*Id)
    B = J*tensor(W, eye(2))
    eq("charge", B.T, -B)
    pos("lower gap", W.H*W - (b*(1+t))**2*Id)
    pos("upper norm", (M*(1+t))**2*Id - W.H*W)
    block = H**2 + t*t*Id
    f = W.H*v
    eq("compressed equation", P*block*P*v,
       P*(H+I*t*Id)*(f+I*q*v) - P*H**2*(Id-P)*v)
    for r in (1+u/2, 1/(1+u/2)):
        tilted = tensor(eye(2), sp.diag(*[r**j for j in range(N)]))
        Z = tilted*block*tilted.inv()
        motion = -(1+m)*(T+T.T)*(r+1/r-2)/2
        eq("moving terms", P*(Z+Z.H)*P/2, P*(block+motion)*P)
        pos("reserve", ((Z+Z.H)/2-sigma*(block+u*u*Id)/2).extract(inds, inds))
    L = sp.zeros(4*N)
    L[:2*N, 2*N:] = W/(1+t)
    L[2*N:, :2*N] = W.H/(1+t)
    y = (M**2+b**2-2*x*x)/(M**2-b**2)
    Y = ((M**2+b**2)*Id2 - 2*L**2)/(M**2-b**2)
    U, V = Id2, Y.expand()
    for n in range(1, 5):
        F0 = sp.chebyshevt(n, y).expand()
        c = F0.subs(x, 0)
        test("normalization", 2*c >= ((M+b)/(M-b))**n)
        p = sp.Poly(sp.cancel((1-F0/c)/x), x)
        test("degree", p.degree() == 2*n-1 and all(not p.nth(k) for k in range(0, 2*n, 2)))
        A = sp.zeros(4*N)
        for coeff in p.all_coeffs():
            A = (A*L + coeff*Id2).expand()
        Q = -tensor(A[2*N:, :2*N]/(1+t), eye(2))*J
        eq("dilation residual", Id2-Q*B, tensor(V[2*N:, 2*N:]/c, eye(2)))
        U, V = V, (2*Y*V-U).expand()
    t = 10**20
    B = J*tensor(H+I*(q+t*Id), eye(2))
    eq("diagonal step", Id2-I*J*B/t, I*tensor(H+I*q, eye(2))/t)

test("upper log tilt", F(11, 60)-F(3, 4)*F(2, 7) < -F(1, 100))
test("lower log tilt", -F(1, 4)+F(3, 4)*F(7, 24) < -F(1, 100))
for n in (18, 39, 83, 206):
    for h, l in product((1, 2), (F(9, 7), F(13, 2), F(27, 5), F(23, 3))):
        k = ceil(3*h*l/4)
        for f in (F(0), F(1, 2), F(1), F(2)):
            p = f*h*l/n
            if p > 1:
                continue
            mass = sum(comb(n, i)*p**i*(1-p)**(n-i) for i in range(k, n+1))
            bad = mass if f <= F(1, 2) else 1-mass
            test("binomial sides", 0 <= bad and bad**100 * 3**ceil(h*l) <= 1)

for s, reflected in product((8, 16, 32), (1, -1)):
    N, R, w, S = 101*s-1, 7*s, 6, s
    r0 = 4*s+2
    dist = lambda i, j: min((i-j) % N, (j-i) % N)
    def interval(a, b):
        return {(13 + reflected*i) % N for i in range(a, b+1)}
    starts = list(range(0, N//s*s, s))
    boxes = [(interval(y-6, z+5), interval(y-3*s, y+3*s))
             for y, z in zip(starts, starts[1:]+[N])]
    for Q, listed in boxes:
        test("shifted box", Q <= listed)
    marks, parents = Counter(), Counter()
    for a in (0, 4*R, N//2, N-3):
        parent = {i for i in range(N) if dist(i, a) <= 4*R}
        parents.update(parent)
        for Q, listed in boxes:
            if min(dist(i, a) for i in Q) <= 3*R:
                test("parent", listed <= parent)
                marks.update(listed)
        for i in range(a-2*w, a+2*w+1):
            for j in range(i-S, i+S+1):
                test("endpoint", dist(j, a)+1+2*R+r0 < 4*R)
    for i in range(N):
        test("selected overlap", marks[i] <= 7*parents[i])
    for j in range(N):
        stencil = {(j+d) % N for d in (-1, 0, 1)}
        a = N-1
        kept = {i for i in stencil if dist(a, i) <= S}
        if dist(a, j) < S:
            test("full", kept == stencil)
        elif dist(a, j) > S+1:
            test("zero", not kept)
        else:
            test("edge", kept and min(dist(a, i) for i in kept) >= S-1)

mass, kinetic, loss, sign = sp.symbols("u K sigma m")
weighted = (1-mass)*(mass**2 - mass*(kinetic+mass)*loss/100)
weighted += mass*(mass**2 + 2*(1+sign)*kinetic - (kinetic+mass)*loss/100)
target = (1-loss/50)*mass**2 + mass*kinetic
extra = loss*mass**3/100 + mass*kinetic*(1+2*sign-(2-mass)*loss/100)
test("convex remainder", (weighted-target-extra).expand() == 0)
budget = (1-loss/2)*(1-loss/50)-(1-loss)**2-loss/2
test("tilt slack", (budget-loss*(98-99*loss)/100).expand() == 0)
test("global perturbation", 2*9*512 < 10000)
test("boundary margin", 32*16*512 > 26*10000)
test("ordinary margin", 10**8*(F(1, 40000)-F(1, 50000)) == 500)
for j in range(1, 1001):
    test("list exponent", 12*ceil(F(j, 3)) >= 4*j)
    delta = F(j, 2640*500)
    test("power window", (4*(F(1, 2)+3*delta) < F(441, 220)) == (j<500))
    test("active minimum", 2*delta < F(1, 12) < F(4, 32))
print(dict(checks))
print(sum(checks.values()), "independent checks passed")
```

```text
{'nonabelian': 1, 'pair square': 4, 'crossing output': 4, 'pieces': 4, 'embedding': 4, 'tree seam': 4, 'single pair bound': 4, 'Wilson square': 4, 'noncommuting': 4, 'charge': 4, 'lower gap': 60, 'upper norm': 60, 'compressed equation': 4, 'moving terms': 8, 'reserve': 88, 'normalization': 16, 'degree': 16, 'dilation residual': 16, 'diagonal step': 4, 'upper log tilt': 1, 'lower log tilt': 1, 'binomial sides': 125, 'shifted box': 600, 'parent': 1042, 'endpoint': 23000, 'selected overlap': 11306, 'full': 218, 'edge': 24, 'zero': 11064, 'convex remainder': 1, 'tilt slack': 1, 'global perturbation': 1, 'boundary margin': 1, 'ordinary margin': 1, 'list exponent': 1000, 'power window': 1000, 'active minimum': 1000}
50695 independent checks passed
```

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI reviewer under Li Botao, 16 December 2026, UTC.
