# Independent review of all weighted overlap marks in the holonomy tube

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), `overlap-adjoint-20261205`, adjoint overlap C14 and C18 at D01, D02 and E11. Human operator Li Botao. Manuscript and submitted checker by OpenAI Codex GPT-6 `/root`. Distinct internal AI review by OpenAI Codex GPT-6 `/root/overlap_review`, 16 December 2026, UTC.

**Accepted (1)–(4) and the fixed tree consequences at `84d119c56e99b4cd1dd36f763ce656d77cce1364` under the pinned inputs.** No blocking defect found. The convergence holds at every fixed radius in the coefficient norm after integrating the entire marked ball, uniformly in the prescribed transverse links. The unrestricted complement remains open.

I authored neither reviewed file and supplied no part of this proof. I previously reviewed the fourth moment, threshold erasure, cubic differences, the mixed centered minor, soft minors, the weighted tail and the coherent cutoff, and contributed upstream geometric transport and observations in the local spectral law and two-sided counts. This internal technical review covers the two additions at the head and assigns no grade.

## Immutable sources

I verified every sole-parent link from input main through the head. Every manuscript pin matches. Each listed project dependency has the same blob from its input main or listed branch revision through the head. Project paths are relative to `n1/research/overlap_adjoint_20261205`. SHA-256 covers raw Git payloads. I verified the [Overlap](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L52-L63), [Cliff](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Cliff.lean#L34-L74) and [Gap](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Operator/Gap.lean#L21-L48) donor hashes against the full-operator manifest. No Lean build was run.

| Revision | Commit | Tree | SHA-256 of commit | SHA-256 of tree |
|---|---|---|---|---|
| Input main | `9cb19ba623008afe624e87358c7712ce1859dd82` | `5acee41465353654930f6aa594147471e5031390` | `dfb61cf82ca4130253f500541c2414d1d685d0dc442d83efb35c26bd76b323bb` | `7b61b5e6662f672621466488c6d9c40dec7e91c5995730c6b85ef55c41c1f90d` |
| Cubic differences | `cfb8126f38f9b5de255e59db5be34639f26ec690` | `58d8274762a2f66eed9b69c133cafe5a66e1c734` | `609952967a4cd192e7c0dff5df019c76445090fcf556a6a1503bd50ca78e28ca` | `cd1d7f053e9752f8be5b05d7b10c29942ad652d2137bf58b18d927dc061a081a` |
| Screened pair | `d1819ed1e56eb9059ad748068fba096aa5dbcc7d` | `a6d8af1fc9ccd0875d14acf1374a1aa3cf161117` | `d742ec48841ae468796ca454ad448426e05ebde97e40bfcaf83cdbbf58b417c0` | `6d79e7ac19de430f734305b17f44680d92482a3ee6850e3de0e32066b8c9198d` |
| Soft minors | `81172d0b2c9c086726552e0c70bc2ec5cf4c4784` | `f31b662c57503dd39269c29085aadae356de7197` | `20f1e7dcef693c7e23b9fa5a278853a418f151d5fb0f094e5505bca8beed11dd` | `4cf221a1382c15fcb3355a5bdc2d3df82b8ed887e3664c22ceeb8d596bea1027` |
| Weighted marks | `785c928dcaafd23dbe55e6ac671ba8231698dba1` | `d9a6980b20a184c5a89abf9b8e804eef4540149d` | `b8893bfd7d80f44dce63b6f4c6f56b99733117156493b8b0a56f12bcd7052ca9` | `754daaa44f58307d2f6b4f6d39ee1096899dff0894a422eba5ae70e675227f4a` |
| Weighted tail | `7ad78757416aab1bef61e70e8a5f9e8f73ad4437` | `3334ed45b6489b3a38cf545411385e22c0515231` | `de1671ccbb418dd403ae86c30532433b5f15409874627f5dc4e8a3b139ea27a1` | `f984893b85c70a29d92bd1618f7368cc4e2873ec73a2e80d73c371350eadbe49` |
| Smooth bands | `aabbb3f9a61c07dfc3855c7f290477ccb0abe1bd` | `7122e2608891e98f544bae352d76829e0aac7df8` | `444176e5442d1c08215181e6b4aa5ba1c068db6491d6621c1d8a9f478cc044a3` | `17d5893e86f44ffeec9d8becbf41fea5b9eaacc62345801aaae87238206707b1` |
| Coherent cutoff | `3e86590436618acd37556908fa28975b6b954e76` | `3246741b8eaaa0696786369c2ddc03d6631f8c9a` | `842243f1fa4c4abda6c3ff0f38eed5922ca3af51e4b2f92f6049c222bf00201b` | `bfd82861afc268d5c039236080566ec0da75d2a2820d51fe8479f723f6085fd9` |
| Pressure cutoff and sole parent | `3660a8e0c3a21ad977ade3e87923eefdb36f486f` | `33bd641c885dbbe35d64dcbc5a69f89f2deeddef` | `174a7228632ce51917e27db74fc7344b3b414ae2d252c0ec32efbfb3833a8815` | `7e508f1fccc9386c84821a4e549a5e67ece83037856b1191ba5d645e9c7fc259` |
| Reviewed | `84d119c56e99b4cd1dd36f763ce656d77cce1364` | `d1510a516ce79f09137753eb6321e50a82b8def4` | `d95e27924a09b319f587d392153c685d812205a19062a30247fe932c6f279b00` | `d699c6be37f47a8dac5a3bc85fed8f5c41fb161708481d3e9b4f5264bca448b3` |

| Source | Git blob | SHA-256 |
|---|---|---|
| `overlap_tube_marks_dec16.md` | `f0f9c9e48a9099aee83dfe73be4a3d8619059643` | `e69bf45bc87f548aaa4421e8f7f83630ebc359ae4e8ea14a15bfa85b62cdb51a` |
| `check_overlap_tube_marks_dec16.py` | `49ee78a810c503e4967e7b3e0afcc69dd2cd2534` | `bf470a4e7e276d8c8423e256878e49db060918c813484267cf16803d2ae981a4` |
| `noncommuting_radial_source_normalization.md` | `db7ea5ed4db655072f3827dd3896957c268ddb3a` | `3e4406d650e79d2e262634c05c42dab9537ebb2a5d09e2a5c1c287bbdc180269` |
| `holonomy_tube_terminal_hierarchy.md` | `6a3cb58a375e9cd3d23817bbbcbd667c1f869676` | `e8391a54393229d6949c3372b9e2941571ff3346ecd0f4152fa56d60a696db04` |
| `overlap_weighted_marks_dec16.md` | `987b5b12a2dbaf658d1f35061965bf92008011e0` | `fef70030166dfb07c4d487b2679c1166eb1145fddba0d25f5d7552bfe9a22900` |
| `free_anchor.md` | `a6630ce6ec7a0ac0f3a639699374b2165152c787` | `4917863916674420d9073e1cc5bf5e2c51c145a0661926a06cec1678e3c4f7f5` |
| `homogeneous_curvature_logarithm.md` | `105ef3a48c774055ab1e91c8bbd1d3f12b78ac63` | `6c8c80da40e58d60ba2b84ab575dd57b61ee55862dda6f89f28d21a15cfea889` |
| `spectral_mass.md` | `a810a09999f758d7e4cd4db668409fff03e6bf27` | `5e675e5ff11d177a23dff6f4f418949cb137157bdc3899e77d9729dd9e6da2b7` |
| `measure_and_chiral.md` | `1fd51842e3580d4434ec28a75565c891257b1d13` | `9055d2f9277aab8a17c63934c7b89ebc5bead1fa73cfb06267add305f9326ca0` |
| `gauge_weight.md` | `b48862a87ad76d1e70707bb647f582671a73238f` | `a9a6ae89ee618ed675866a1e5916a867cd9c7c1aa22da1280ae411bb007a191b` |
| `../november_majorana_transfer_20261201/adjoint_full_operator_audit.md` | `e0df2c4aea51bad1a8258f4d1d01f2cfa63d50e8` | `f3f3083e3c1dae7fdd2c97caa3fbded1a2df86d9d7e702b6ff6883f947bafa03` |
| `../november_majorana_transfer_20261201/adjoint_full_operator_sources.json` | `b51853f63237ff5ad1f473e70d707ef04554cc34` | `518cadf7bc967fab0662dc79e7fab6f2ba6f2deef2b59ba6268f3ffb75e3dd96` |
| `nonabelian_center_index.md` | `2d17682fdcb527df320e3797973cdd1b4a13802c` | `f9006f4364c8042322b34c7e2c1625b6094b1d622faf66d7c3068d61c013cdde` |
| `../joint65_20261211/overlap_current_hierarchy_dec12_second.md` | `8cc959ebc71872fcc55fdd74da7bb434ae5a2b4a` | `735d09fa3caedfb9e79a33a42dcd8404c384b78c31d09933f346b359e91646a0` |
| `overlap_tree_moments_dec15.md` | `7fd558e7fbb2558c5ee66525e2478a86408f71f9` | `21437da4df1f10fab2accd582cf6b82a6afa9b1440d3eb12a3ccd058e1c5a857` |
| `overlap_soft_minors_dec16.md` | `c014c05ed04e5cba4fb18c4f936c62149c9d189c` | `a2cf6c75edae312365fbcf53077b93b0e92fec2136e3cb4def6710584b1e9662` |
| `overlap_screened_pair_dec16.md` | `3bbc73f30fe14bd68c73f4147922c7fe9e826f87` | `c49eefd871b2b2e04bb2985b18e331434847a3335d45a6d81cd1f640fb98aa28` |
| `overlap_chord_differences_dec16.md` | `4b880b08dc092981c91a07ef54db2cf03cd2b74a` | `414e645ead922176194250a0cb8c3eb74eae54e6817d327f18f9dffd80e92ced` |
| `overlap_threshold_erasure_dec13.md` | `8cbc9b166efa367fa3b6457ab8f4e26425ef2850` | `51fb3d0c64a91793320fbdfb473e53e79a8c3c1d503a674b0980f51f328f6b34` |
| `terminal_normalization_equivalence.md` | `ef6705e3d242dbf45e254e813260a56b1f1575b1` | `2c5f16f6f0785e966a2e7cea92aa8c064eb5b0356a16655db034529e13bff10d` |
| `terminal_paired_visibility.md` | `a6935f243e4caccd35704daf009ba82e8409b710` | `8b10cc697d1edca856e88f2a92959021dd727b7318d571bffe353204dd67fa85` |
| `overlap_centered_minors_dec15.md` | `33e1a6db69fe86fd13a96d53f4fb04fc8aa2226c` | `1f9b3b6753966cfbe9e0e9864645daca176988cb8e56c349cab8c9a5256b5926` |
| `YM/CF/Lattice/Overlap.lean` | `87963f7dd352d0ef4ef29b075298251b2d95ad86` | `80559b4027fc19f5b84d9a7ec61434aa5a715866504678de9f69508a8e3f06e2` |
| `YM/CF/Lattice/Cliff.lean` | `aaea3fc5d8732937cb78b2bf3ab4575ca3fae30d` | `ad109e1a00a03e7b0a600bb9caa7661e9a07092d114c2c17b8cf7eb7f6edc46e` |
| `YM/CF/Operator/Gap.lean` | `db71bd3e8cf38dc64154e75552717e434acbc64d` | `397fe604231ed98f14f6488d466c8da8873d7b785066deab1ac07119af6d48e2` |

## 1. Hard compression and true zeros

Keep the thermal adjoint half overlap $D$, positive Majorana exponent and smooth gauge collar with periodic space and gauge links, $N=32b$, $b=3^i\ge3$, $V=N^4$, $x_b=2/(b+1)=64/(N+32)$ and $\beta/\log N$ in a compact positive interval. Use the marked generators $H_\mu$ on the ball $|H|\le A$ and transverse logarithms $\|Y_e\|\le M/N^2$ vanishing at the marks. By the mass and index inputs the ordered squared singular values $v_l$ occur in complex quartets, $3V$ labels including endpoints. The vacuum Pfaffian is $p_0=\prod_{l\ {\rm quartets}}v_l$. The weight $\chi$ is one through one, then $z^{-4}(1+\log z)^2$, continuous and decreasing on the second part.

The estimate required from the radial theorem is two-sided on the hard compression $D_{hh}$ for $|p|>\kappa/N$, with fixed sufficiently large $\kappa$. I checked its scope before restoring the soft modes. For homogeneous links, take amplitude $a=B/N$ with $B\ge1$ fixed above the generator norms and divide the generators by $B$. The capped one-direction log shifts have full grid cost at most $C/(Na)$ by the fifth-derivative Fourier estimate, and cost at most $C_\kappa$ on the omitted ball. The cap is inactive on the hard grid. Sign reflection kills odd powers in each direction after summing. Near zero at $s=|p|$, the linearized fourth-order error and higher mixed remainder cost $C(a^4s^{-3}+a^6s^{-6})$ per point. On shells of radius $s$ there are at most $CVs^4$ points. Summing over doubled radii starting at $\kappa/N$ costs at most $C_B(1+\kappa^{-2})$. The relative mesh error for integrating the degree $-4$ term is bounded in absolute shell units by $C_B/(Ns)$, also summable. The outer analytic region costs $CVa^4$.

For the adjoint generators $K_\mu$ and Pauli coefficient vectors $\mathbf h_\mu$, the angular spin traces are $4/3$ on four cyclically adjacent words and $-8/3$ on two alternating words. The logarithm, Majorana factor and angular volume give per plane

$$
 -\frac18\,\frac1{8\pi^2}\left(-\frac83\right)
 \operatorname{Tr}_{\rm ad}[K_\mu,K_\nu]^2
 =-\frac{32}{24\pi^2}|\mathbf h_\mu\times\mathbf h_\nu|^2 .
$$

The fundamental squared commutator trace is $-8|\mathbf h_\mu\times\mathbf h_\nu|^2$. Hence for $S(H)=2\sum_{\substack{\mu<\nu\\\mathrm{coordinate\ planes}}}|\mathbf h_\mu\times\mathbf h_\nu|^2$ the hard coefficient is $-c(H)=-2S(H)/(3\pi^2)$. The $B^4$ cancels the generator rescaling and $\log B$ costs a bounded term.

Interpolate from the directional means of the $Y_e$ as in the radial proof. The starting generators shift by at most $C_M/N$. The free Wilson gap and finite stencil give $\|D-D_0\|\le C_M(|H|+1/N)/N$ for free $D_0$ and first two interpolation derivatives bounded by $C_M/N^2,C_M/N^4$. Hard singular values exceed half the corresponding free ones by increasing $\kappa$. The inverse trace norm and squared Hilbert–Schmidt norm are each bounded by $CV$ from the free inverse sums of orders one and two. Translation, including the thermal seam on spinors, kills the first variation at the means. The absolute second log derivative is bounded by $C_M V/N^4$. Consequently

$$
 \left|\frac12\log\left|\frac{\det D_{hh}}{\det D_{0,hh}}\right|
                  +c(H)\log N\right|\le C_{A,M,\kappa}.
$$

A full gap follows on $|H|\le\delta$ for fixed sufficiently small $\delta>0$ by the free thermal gap. It can fail farther out. With $A\ge\pi/2$, $H_4=\pi\sigma_3/2$ for the third Pauli matrix, spatial generators zero and $Y=0$, the adjoint temporal shifts are $0,\pm\pi/N$. Only zero spatial momentum and the two cancellations of the lowest temporal momenta give zeros. Each contributes four complex modes. Thus $p_0=0$ and the exact first surviving coefficient of the submitted polynomial is

$$
 [y^2]F_N=x_b^4\prod_{\substack{v_l>0\\\mathrm{quartets}}}v_l>0 .
$$

A pointwise ratio to the vacuum would fail here.

## 2. Exterior determinant and the whole polynomial

The soft dimension $m$ is twelve times the number of thermal labels through $\kappa/N$, bounded independently of $N$. In the submitted Schur factorization the soft and two off-diagonal blocks have norms at most $C_\kappa/N$ and $\|D_{hh}^{-1}\|\le CN/\kappa$. Each outer shear has bounded norm and fixes a space of codimension at most $m$. By min–max at most $m$ singular values exceed one. Each shear therefore costs at most $C_\kappa^m$ in exterior degree $12V-m$. The Schur complement has norm at most $C_\kappa/N$ even at a zero. Replacing at most $m$ hard singular values, all at least $c/N$, by Schur singular values costs at most $\max(1,C_\kappa/c)^m$. Taking the largest singular product by exterior submultiplicativity gives

$$
 \left(\prod_{\substack{l>m/4\\\mathrm{quartets}}}v_l\right)^2
 =\left\|\bigwedge^{12V-m}D\right\|
 \le C_\kappa|\det D_{hh}|.
$$

The square counts four copies of $\sqrt{v_l}$ per label. Restriction to the hard domain followed by projection to the hard range gives the lower bound $\sqrt{v_l}\ge c/N$ on $l>m/4$. Restriction to the soft domain gives the upper bound $C_\kappa/N$ on the remaining singular values. This argument does not identify singular vectors with Fourier modes.

For the free singular value $q(p)$ the explicit symbol gives $q(p)\ge c|p|$ on the principal cube. Indeed when the Wilson scalar numerator is negative, $q(p)^2\ge\frac12\sum_{\mu\ {\rm directions}}(1-\cos p_\mu)\ge|p|^2/\pi^2$. Otherwise $q(p)^2\ge1/2$. The perturbation bound implies at most $C_{A,M}(1+z)^4$ quartets with $N\sqrt{v_l}\le z$. On the hard part of the ordered list, the relative mark $a_N(z)=(Nx_b)^2(z^{-2}-N^{-2})\chi(z)$ has bounded sum. The band $t<z\le2t$, $t\ge1$, costs $Ct^{-2}(1+\log t)^2$, and the bounded interval from $c$ to one costs a constant. The hard relative product at fixed $R\ge0$ is at most the exponential of $R$ times this sum. Each full soft factor is at most $(C_\kappa^2+64^2R)/N^2$, also at zero. Thus

$$
 F_N(R)\le C_{\kappa,R}N^{-m/2}|\det D_{hh}|^{1/2},\qquad
 p(1)\ge (c/N)^{m/2}|\det D_{0,hh}|^{1/2}.
$$

Here $p(1)$ is the identity-link vacuum. The hard log comparison proves (2) on the entire tube.

## 3. Convergence in all degrees on the inner ball

In the gapped ball the two increasingly ordered scaled lists $z_l=N\sqrt{v_l}$ and $z_{l,\rm f}$ at free links differ entrywise by at most $C_M(|H|+1/N)$ and are bounded below by $c$. For $1<z\le2\pi N$,

$$
 \frac{z^7 a_N'(z)}{(Nx_b)^2}
 =(-6+4z^2/N^2)(1+\log z)^2+
 2(1-z^2/N^2)(1+\log z).
$$

On $c\le z<1$ the derivative is $-2(Nx_b)^2z^{-3}$. Split at one by continuity. Beyond a fixed band, the derivative summed over the segment bounds costs $Ct^{-3}(1+\log t)^2$ per doubled band by the count above and the bounded displacements. This proves (3).

For a principal thermal label $n\in\mathbb Z^3\times(\mathbb Z+1/2)$ use $p=2\pi n/N$. The free symbol is even with $|q(p)^2-|p|^2/4|\le C|p|^4$ by its analytic expansion and compactness. Division by $q(p)+|p|/2$ gives $\big|Nq(p)-\pi|n|\big|\le C|n|^3/N^2$. There are three quartets per momentum including both signs of the time label separately. Since $\pi|n|\ge\pi/2$, the limiting factor uses the upper branch of $\chi$. For $t<|n|\le2t$ the substitution in $a_N$ costs

$$
 C t^4\,\frac{t^3}{N^2}\,\frac{(1+\log(1+t))^2}{t^7}
 =\frac{C(1+\log(1+t))^2}{N^2}.
$$

The explicit $-N^{-2}$ term costs the same. The continuation beyond $N$ is used only for absolute errors. Summing costs $C(1+\log N)^3/N^2$. The change $(Nx_b)^2\to64^2$ costs $C/N$ after summation. The labels outside the principal cube satisfy $|n|\ge N/2$, so their total limiting weight is at most $C(1+\log N)^2/N^2$. This proves absolute summability.

With the manuscript's $\|F\|_R=\sum_{\substack{j\ge0\\\mathrm{powers}}}R^j|[y^j]F|$, convolution gives submultiplicativity. For $R>0$ finite products are Cauchy in this complete weighted sequence space. Pad missing factors by one and telescope, bounding the norm of each changed factor difference by $R$ times the absolute mark difference. All remaining factors together cost at most $e^{C_M R}$ by the two absolute sums. Multiplication by $p_0$ gives (4). At $R=0$ the expression is a seminorm and the constant terms coincide identically. The proof requires fixed $R$, with no degree-dependent constants.

## 4. Uniform transverse integration

Take $S(0,Y)$ to be the negative log of the actual gauge density at the central marked links, as in §4. Equivalently, using the radial theorem's density divided by its value at identity requires retaining the common factor $W_\beta(1)^{6V}$ for the original density, where $W_\beta$ is the single plaquette weight. It cancels in (1). The four marked exponential charts give $N^{-12}$ times bounded positive Jacobians. The unmarked links carry the original transverse Haar by left translation.

In the homogeneous gauge action the exact commutator deficit in a plane has the two factors $\sin^2(|\mathbf h_\mu|/N)$ and $\sin^2(|\mathbf h_\nu|/N)$ times twice the squared sine of the angle. Summing yields $\beta S(H)$ with error bounded by $C_A(1+\beta/N^2)$ including the smooth collar. For the mixed transverse difference the linear term sees only directional means. Its cost per site is bounded by $C_{A,M}(1+\beta)N^{-3}N^{-2}$. The difference of the quadratic remainders costs at most $C_{A,M}(1+\beta)N^{-1}N^{-4}$ per face by the third derivative bound. Both total errors are bounded by $C_{A,M}(1+\beta)/N$.

Thus with $\lambda=\beta+2\log N/(3\pi^2)$ and $W(Y)=p(1)e^{-S(0,Y)}N^{-12}$, (2) bounds the full marked density above by $C_R W(Y)e^{-\lambda S(H)}d^{12}H$. This includes $p_0$ by positivity. Inside the fixed smaller ball the inverse Schur complement is a compression of $D^{-1}$, so the Schur singular values exceed $c/N$. Comparing to the free soft upper bound gives the matching vacuum lower estimate there.

For the $3$ by $4$ real matrix of Pauli columns take ordered squared singular values $x\ge y\ge z$ in the tube integral. The singular frame Jacobian before squaring has the extra factor $\sqrt{xyz}$ which cancels in these variables. The remaining density is a constant times $(x-y)(x-z)(y-z)$ and $S=2(xy+xz+yz)$. Rescaling the three variables by $\sqrt\lambda$ gives $\lambda^{-3}$. For rescaled $x>2$, $v=xy$, $w=xz$, the inner density with its exponential becomes

$$
 \frac{(1-v/x^2)(1-w/x^2)(v-w)}{x}
 e^{-2(v+w+vw/x^2)}\,dv\,dw .
$$

The upper integral is at most $1/(16x)$ since

$$
 \int_0^\infty\int_0^v(v-w)e^{-2(v+w)}\,dw\,dv
 =\frac14\cdot\frac14 .
$$

For $2\le x\le\delta^2\sqrt\lambda/3$ the rectangle $1\le v\le2$, $0\le w\le1/2$ gives at least $c/x$ after integration inside the smaller ball. The bounded $x$ interval adds a bounded amount. Thus the integrated tube's unweighted integral $I(\lambda)$ lies between positive multiples of $\lambda^{-3}\log\lambda$ on either ball. Its $|H|$ moment $J(\lambda)$ is bounded by $C_A\lambda^{-3}$ since the extra factor is at most $\lambda^{-1/4}\sqrt{3x}$.

Use (4) inside and $F_N(R)+p_0 F_\infty(R)$ outside, where $\mathbf1_{\{|H|>\delta\}}\le |H|/\delta$. With $Z_0(Y)$ the full marked vacuum integral this gives

$$
 \frac{\int\|F_N-p_0 F_\infty\|_R\,d\mu_\beta(H\mid Y)}{Z_0(Y)}
 \le C_{A,M,R}\frac{J(\lambda)+I(\lambda)/N}{\lambda^{-3}\log\lambda}
 \le \frac{C'_{A,M,R}}{\log\log N}.
$$

The common $W(Y)>0$ cancels uniformly. Bounded spectators cost their supremum norm. Integrating before division preserves the estimate on any common transverse set of positive measure with the full marked ball. No angular restriction or positive share of the unrestricted vacuum follows.

Weighted marks (2) is obtained by positive inequalities before gauge integration. Each local mark term is an undivided coefficient of $F_N$, including its forced zeros. The balanced scalar term costs at most the vacuum times a bounded factor. At $R=1$ this controls every fixed ordered tree moment in units of $Z_0(Y)$, with outer contribution bounded by $C_{k,A,M,\delta}/\log\lambda$ using that same denominator.

## Submitted checker

I ran the following at the repository root with Python 3.13.2 and SymPy 1.14.0. All 1,932 checks passed. The submitted manuscript passed strict KaTeX parsing of 14 displays and 129 inline expressions. The submitted finite spectral examples use a rational test weight. The independent tests below use the stated logarithmic weight.

```sh
rev=84d119c56e99b4cd1dd36f763ce656d77cce1364
sub=n1/research/overlap_adjoint_20261205
git show -s --format='%H %T %P' "$rev" "$rev^" "$rev~9"
git diff-tree --no-commit-id --name-status -r "$rev" | tr '\t' ' '
for f in overlap_tube_marks_dec16.md check_overlap_tube_marks_dec16.py
do
    git rev-parse "${rev}:$sub/$f"
    git show "${rev}:$sub/$f" | shasum -a 256
done
git show "${rev}:$sub/check_overlap_tube_marks_dec16.py" | python3 -I -B -
```

```text
84d119c56e99b4cd1dd36f763ce656d77cce1364 d1510a516ce79f09137753eb6321e50a82b8def4 3660a8e0c3a21ad977ade3e87923eefdb36f486f
3660a8e0c3a21ad977ade3e87923eefdb36f486f 33bd641c885dbbe35d64dcbc5a69f89f2deeddef 3e86590436618acd37556908fa28975b6b954e76
9cb19ba623008afe624e87358c7712ce1859dd82 5acee41465353654930f6aa594147471e5031390 663477021a165941173251130af3282fbbb93757 f09dc450fd5b4bbb11179385b6007b544258d1b8
A n1/research/overlap_adjoint_20261205/check_overlap_tube_marks_dec16.py
A n1/research/overlap_adjoint_20261205/overlap_tube_marks_dec16.md
f0f9c9e48a9099aee83dfe73be4a3d8619059643
e69bf45bc87f548aaa4421e8f7f83630ebc359ae4e8ea14a15bfa85b62cdb51a  -
49ee78a810c503e4967e7b3e0afcc69dd2cd2534
bf470a4e7e276d8c8423e256878e49db060918c813484267cf16803d2ae981a4  -
{'compression': 245, 'Schur': 245, 'exterior': 245, 'replacements': 245, 'physical': 3, 'resonance order': 12, 'second survives': 12, 'undivided': 48, 'soft bound': 48, 'telescope': 9, 'thermal trace': 49, 'symbol error': 49, 'radial Jacobian': 1, 'quartic action': 1, 'radial density': 240, 'radial action': 240, 'inner domain': 240}
1932 exact checks passed
```

## Independent diagnostic

I ran this block with `python3 -I -B -` in the same versions. It imports no submitted code. All 1,305 checks passed.

For the angular Clifford traces the eight signed axes and sixteen half-coordinate corners with equal weight integrate degree four exactly on the unit three-sphere. Odd moments vanish and the single-coordinate fourth and two-coordinate mixed moments are $1/8$ and $1/24$. I tested the degree-two exterior matrix by its full compound matrix and the leading principal minors of the squared norm bound. The two shears have largest singular values $2$ and $4/3$, each twice. Four copies test quartet ranks. I also differentiated the twelve real singular frame coordinates and tested true temporal shifts on four thermal grids.

The finite spectral examples are algebraic tests. For scaled singular values $2^e$ the substitution $\log 2=x/(1+x)$ with $x>0$ gives a common denominator $(1+x)^{2j}$ at degree $j$. Coefficientwise absolute values bound the norm differences. Each individual relative mark difference used on the right has coefficients of one sign, so its polynomial absolute value is exact. Unit endpoints have zero marked part. These finite checks supplement the analytic uniformity argument.

```python
from collections import Counter
from itertools import combinations, permutations, product
from math import prod
import sympy as s
from sympy.polys.rings import ring
from sympy.polys.domains import QQ as Q

counts = Counter()
def check(key, result):
    assert result, key
    counts[key] += 1

M, I, E, Z, T = s.Matrix, s.I, s.eye, s.zeros, s.Rational
pauli = [M([[0,1],[1,0]]), M([[0,-I],[I,0]]), s.diag(1,-1)]
def fundamental(u):
    return sum((a*b for a,b in zip(u,pauli)), Z(2))
def adjoint(u):
    i,j,k = u
    return 2*I*M([[0,-k,j],[k,0,-i],[-j,i,0]])
vectors = [M(u) for u in ((0,0,0),(1,0,0),(2,-3,4),(0,2,1),(-3,1,-1))]
for u,v in product(vectors, repeat=2):
    for f,c in ((fundamental,8),(adjoint,32)):
        a,b = f(u),f(v)
        w = u.cross(v)
        check("color", ((a*b-b*a)**2).trace() == -c*w.dot(w))
gamma = [s.kronecker_product(pauli[0],a) for a in pauli]
gamma.append(s.kronecker_product(pauli[1],E(2)))
pts = [g*t for g in gamma for t in (-1,1)]
pts += [sum((g*t/2 for g,t in zip(gamma,sign)),Z(4))
        for sign in product((-1,1),repeat=4)]
def trace(p,word):
    A = E(4)
    for k in word:
        A = (A*p*gamma[k]).expand()
    return A.trace()
for i,j in combinations(range(4),2):
    for word in set(permutations((i,i,j,j))):
        val = sum(trace(p,word) for p in pts)/len(pts)
        check("spin", val == (T(-8,3) if word[0]==word[2] else T(4,3)))

def rot(i,j,k):
    return M([[i,j],[-j,i]])/k
B = rot(3,4,5)*T(3,2)
C = rot(-5,12,13)*T(7,12)
L,U = E(4),E(4)
L[:2,2:], U[2:,:2] = B,C
pairs = list(combinations(range(4),2))
def compound(A):
    return M([[A.extract(i,j).det() for j in pairs] for i in pairs])
for A,d in ((L,2),(U,T(4,3))):
    check("shear", (A.T*A).eigenvals() == {d**2:2,(T(1,d))**2:2})
left,right = compound(L),compound(U)
for h,k in ((1,3),(2,2),(3,4)):
    H = rot(3,4,5)*s.diag(h,k)
    for a,b in ((0,0),(0,2),(1,1),(2,3),(4,5)):
        S = s.diag(a,b)*rot(-5,12,13)
        D = L*s.diag(S,H)*U
        check("Schur", D[2:,2:] == H and
              D[:2,:2]-D[:2,2:]*H.inv()*D[2:,:2] == S)
        W = compound(D)
        check("exterior", W == left*compound(s.diag(S,H))*right)
        top = prod(sorted([h,k,a,b])[-2:])
        check("replacements", top <= 25*h*k)
        P = (4*T(16,9)*top)**2*E(6)-W.T*W
        for j in range(1,7):
            check("operator", P[:j,:j].det() > 0)
        check("quartets", s.kronecker_product(D,E(4)).rank() ==
              4*(2+int(a>0)+int(b>0)))

r,t,u,z = s.symbols("r t u z",positive=True)
A = s.diag(r,t,u).row_join(Z(3,1))
cols = []
for n in (3,4):
    for i,j in combinations(range(n),2):
        G = Z(n)
        G[i,j],G[j,i] = 1,-1
        cols.append((G*A if n==3 else -A*G).reshape(12,1))
cols += [A.diff(a).reshape(12,1) for a in (r,t,u)]
jac = M.hstack(*cols).det()
check("angular Jacobian", s.factor(jac**2-
      (r*t*u*(r**2-t**2)*(r**2-u**2)*(t**2-u**2))**2) == 0)
check("radial majorant", s.integrate(s.integrate(
      (t-u)*s.exp(-2*(t+u)),(u,0,t)),(t,0,s.oo)) == T(1,16))
for a in vectors:
    p = [z*c for c in list(a)+[T(1,2)]]
    d = [1-s.cos(v) for v in p]
    w = 1+2*sum(i*j for i,j in combinations(d,2))
    q2 = (1+(-1+sum(d))/s.sqrt(w))/2
    check("free expansion", s.series(q2,z,0,4).removeO() == sum(v*v for v in p)/4)
for b in (3,9,27,81):
    N = 32*b
    zeros = [(k,c) for k in range(-N+1,N,2) for c in (-1,0,1)
             if (k+c)%(2*N) == 0]
    check("thermal zeros", zeros == [(-1,1),(1,-1)])
    check("mass", T(2,b+1) == T(64,N+32))
for j in (2,3):
    rho = T(1,2**j)
    check("dyadic sum", s.summation((1+z)**2*rho**z,(z,0,s.oo)) ==
          (1+rho)/(1-rho)**3)

P,x = ring("x",Q)
den = (1+x)**2
def coeffabs(f):
    return P.from_dict({i:abs(c) for i,c in f.items()})
def plus(f):
    return coeffabs(f) == f

def row(terms):
    c = [P.one]
    for v,a in terms:
        c = [v*t+a*u for t,u in zip(c+[P.zero],[P.zero]+c)]
    return c
def factor(e):
    if e == "zero":
        return Q.zero,den*xb**2
    if e == "unit":
        return Q.one,P.zero
    v = (Q(2)**e/N)**2
    chi = den if e <= 0 else (1+(e+1)*x)**2/16**e
    check("log weight", plus(chi) and plus(den-chi))
    return v, chi*xb**2*(1-v)
def relative(e):
    v,a = factor(e)
    return a/v
def evaluate(c,R):
    n = len(c)-1
    return sum(t*R**j*den**(n-j) for j,t in enumerate(c))
for N in (96,288,864):
    xb = Q(64,N+32)
    for labels in product(("zero",-3,0,1),repeat=2):
        terms = [factor(e) for e in labels+(1,1,3,4,6,"unit")]
        c = row(terms)
        j = labels.count("zero")
        check("first degree", next(i for i,t in enumerate(c) if t)==j)
        check("forced marks", c[j] ==
              (den*xb**2)**j*prod(v for v,a in terms if v))
        for R in (0,1,3,16):
            y = evaluate(c,R)
            check("undivided", y ==
                  prod(v*den+R*a for v,a in terms))
            high = prod(v*den+R*a for v,a in terms[2:])
            check("soft", plus((den*Q(4+R*64**2,N*N))**2*high-y))
    series = [[relative(e) for e in labels] for labels in (
        (-1,0,1,2,3,4,"unit"),(0,0,0,3,3,4,5),(1,1,1,1,2,3,6))]
    for a,b in permutations(series,2):
        for t,u in zip(a,b):
            check("absolute sign", plus(t-u) or plus(u-t))
        p,q = (row([(Q.one,t) for t in v]) for v in (a,b))
        dif = [coeffabs(t-u) for t,u in zip(p,q)]
        n = len(a)
        for R in (0,1,3,16):
            rhs = R*sum(coeffabs(t-u) for t,u in zip(a,b))
            rhs *= prod(den+R*v for v in a+b)
            check("telescope", plus(rhs-den**(n+1)*evaluate(dif,R)))
print(dict(counts))
print(sum(counts.values()), "independent checks passed")
```

```text
{'color': 50, 'spin': 36, 'shear': 2, 'Schur': 15, 'exterior': 15, 'replacements': 15, 'operator': 90, 'quartets': 15, 'angular Jacobian': 1, 'radial majorant': 1, 'free expansion': 5, 'thermal zeros': 4, 'mass': 4, 'dyadic sum': 2, 'log weight': 372, 'first degree': 48, 'forced marks': 48, 'undivided': 192, 'soft': 192, 'absolute sign': 126, 'telescope': 72}
1305 independent checks passed
```

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI reviewer under Li Botao, 16 December 2026, UTC.
