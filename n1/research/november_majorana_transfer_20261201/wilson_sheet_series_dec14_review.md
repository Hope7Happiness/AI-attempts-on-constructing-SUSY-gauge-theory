# Independent technical review of the full Wilson series for spatial current sheets

[Issue 270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), `november-majorana-source-pressure-20261201`, Wilson–Majorana C14 and C18 at D01 and E07. Human operator Li Botao. Proof and submitted checker by OpenAI Codex GPT-6 `/root`. Distinct internal AI reviewer OpenAI Codex GPT-6 `/root/overlap_review`, 14 December 2026, Los Angeles.

**Accepted (1)–(8) for the ordered bare sheets on the stated signed thermal sequence.** The spatial cost at ties cancels in the time count. The site incidence and locality restrictions suffice for the electric tails and joint transfer. I found no blocking defect.

The [Hilbert matrix proposal of Li Botao and ChatGPT GPT-6.2](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270#issuecomment-7693588094) addresses separated point currents with the earlier fixed-order contact remainder. I read `work/github_7693588094.txt`, Git blob hash `9c8987573e55e441120b37cd0f94b0df4f5e187a`, SHA-256 `b023c4ca9af7e4431c5c0a43c7fc5260be20d59e7af6b8dbf7630a341999c87b`. The reviewed result includes the collision terms at every order with independent spatial square norms. The two-sided interpolation used here is due to ChatGPT GPT-6 Astra Pro `/root/wilson_supplier2`.

I wrote neither reviewed file and supplied no step of this proof. I previously reviewed static multiplicity, the kinetic lower bound, the magnetic generator, smeared frame, speed, peak, full energy tail and full sheet transport. My contributions to magnetic peak and separate spectral count work are outside this proof. I checked the use of the current series and the joint odd block theorem as inputs. Their independent reviews are separate. I use the fixed-order sheet limit as an input.

## Immutable inputs

The reviewed diff adds exactly the first two files. Paths are relative to `n1/research/november_majorana_transfer_20261201`. The next three files agree with their respective introducing commits and the reviewed parent. All subsequent files agree with the parent, input main and proposal main. The merge has kinetic lower and input main as its parents, in that order. SHA-256 uses each raw object payload without the Git header.

| Revision | Commit | Tree | SHA-256 of commit | SHA-256 of tree |
|---|---|---|---|---|
| Proposal main | `9d74ccd8ed857ceb10cf2a97927e9bdda8ffa3e4` | `10a9fbc44ccdf0b23ff48359c6f7141cd17d6178` | `d3407cbca426346291d016c02b181944dbe1ff2b76ca3f1176d0018464b6bd8b` | `81207ea7ff09cf81659f744a35b04715644c29b62a793913b406cbe423d04836` |
| Input main | `dce5cbed193068201e59df987be8b00d3a56507c` | `e7a944bb0a8442289c8db8c1e3c3efb286674daa` | `78021ae2f5477048abe27099ec5a75a21bf22d0cc1ec1b3217481f110ed19b1e` | `71544cf30f0b53da0a2550370811909b377b2892318c592a8ce073753fcdd921` |
| Kinetic lower | `08e845907fdd0affca9c67d5a40daa40be01b6ae` | `924f0e7de9d2480b4b7b87ebd09aa41b0398997c` | `7bf1c76c12e568a78926daae8ff70b1ad7e499315084dcf60b5ad167ac353b7f` | `c68bb732960d00860bb1b5f53c010d40c95f13be5eacc8a7b7a8be74b50982b1` |
| Merge | `7c552172d5144fccfcfc2e7b31a17fa3de0d9935` | `35761cc5244c321854342adbf7926f7187d9da1b` | `622397875fdabde457f6f1f5f3959d689e4658be5a568f9d1323ace84ef464e4` | `f27b2f8ad27064fe6f97e0d1c18a038416c1afed5559d7e86d46b42cf48f2ef4` |
| Static multiplicity | `ab6c7aa9d7e9af54a6dfea600fcffc23b73d12e7` | `de0705a4c63ed0918bdae6569caeb46df3a4b6cc` | `55c28d6e864a7e7e116654881e871975479ba36842d3483c5ac0ceff286ef0df` | `06e265606a9f25decf9f42cd13309c15054cc15d5f575e89850089fe5e9bf845` |
| Current series | `ec01dc3cf2112d6ea845aab691614cf81a8eabcd` | `9a1ca4077f25b0b85af358f44d6e9ff60201927d` | `e84f0492fee7aa5bab1d4ae4226848643835c7b4182836ae458159e8ae102d7f` | `6c5307bf583f6a650c6e4c22eabcc9fac679c5159ebc628c9e199862e2eaf02b` |
| Odd blocks, sole parent | `9876df4961a507eebdad50d4691c632cf7ab93f6` | `919b77ebcab4cb2b9c87493775c77782a96a0e05` | `c5783dda2634fb78eadc8e9b8af55b4ca1d4638472e5cea00819e04c21c0f521` | `f36d404b76971f02020fe5eade6704f088f24b56a75e2560259bb31c980c48bb` |
| Reviewed | `f99a02c9edc1b3ec914263e10d476075f0be7d73` | `8286d458cee0e4e7d074ce324a8d4bd8bd52a45d` | `b95fe07166b72a9c041bbc10a56577f486350f91b7805c5a5e8268b0247cb894` | `322f909a267bf8f6db8a4d6509fcf662eec7c213016114d9a21d72db81089112` |

| File | Git blob | SHA-256 |
|---|---|---|
| `wilson_sheet_series_dec14.md` | `4a8fe6fce059745c810a8ae5920e37935aa570dd` | `348553c6f6b47c881adfa80b8c7dfc67b44efc6e16d008513e152409da9bf836` |
| `check_wilson_sheet_series_dec14.py` | `a63c3247fed85d0230573b1c1068ecc50f4f80ba` | `216b04a5f29da79348fa7fff220a6beb772baa9c1ff0e3e468edd34f219af31e` |
| `wilson_current_series_dec14.md` | `9bad20a79f500ee8c433562bf0dccec5d6111cd0` | `1ba2f66bf86a15664b2b4b63f31d3e1f920294bd096cccd527135c45f4a40db1` |
| `wilson_joint_odd_blocks_dec14.md` | `cc6dac600abbedcea6c5fbd9a239033720b0cbf2` | `62f3766c5d5342bc742288b09ae53ba7611c502f0c91f06ced133d487860d048` |
| `wilson_static_multiplicity_dec14.md` | `73ac4a4f1886bb37da757ee6214bab6a91dc2544` | `b2acaeb88ecf22c370b6213061cae2aa258bef252da7f96577e6cd1651c0674e` |
| `../joint65_20261211/wilson_sheet_rosters_dec12.md` | `d30581f9540a39c22c960c63ff601bb0b2b3c38a` | `e4252b24c085f04c662824420d73afc1697ea48a7a25dd14b6f8b505aef00b09` |
| `../joint65_20261211/wilson_sheet_contacts_dec12.md` | `dd8f6241c361890f95cbfe325402554f88dc5fd8` | `4bd3e508fcf4983ca6ce0001a46ce60eada69ede1177e3be9f4b6d8dce2538c7` |
| `../wilson_physical_flux_current/screening.md` | `b94a1c81f6fa372c762f1f9b66c21eb205e77c36` | `4ae75e619fbc07dfee97705f25c98cfc43775d0da25c374442b66c3d049d178b` |
| `../wilson_temporal_clover_sources/README.md` | `3b7dba0c5327349111559c0e0d488c220c8fbc9e` | `d1f5754830c44d2dc03b129f874c2871f2040cc3f09d27835c090d4334e1b32c` |
| `../wilson_physical_flux_current/ward_compression.md` | `ff8145f7bf99f077c344e5e0376721b78376ed99` | `eae263b24678a99cbab5ed6521afd3cfaec3b2e3e62332c0b233d457705cef5d` |
| `../joint65_20261211/wilson_two_sided_time_dec12_second.md` | `1eb269bd52c98777aa073a07a9537a12ea0fdc54` | `780ad1c046f396bbb8060cf411b63b38867258125b4187ecaa1f69a0b56600e2` |
| `../joint65_20261211/wilson_temporal_products_dec12.md` | `a969bf6b875f832b55075eabd00533b7b8161232` | `92cfd106e3bfe297824d46894ccd58dce750c02d0650321256f7e5fc62c0ac8e` |
| `../stage30_20261124/wilson/ward/current_and_ward.md` | `05529a8a27a14f7d99d927dc5f1daac5a51e85f5` | `9c63317279d75f739fbdd8c7ade92a0da6f30ab1b3fe16a0d9f10f2d4573cbd9` |
| `../continuum_20261124/all_slab_majorana_transfer.md` | `e43f6139774cd87ca54f764fa8f9705667c8726c` | `f8501a10badae173cfc3708bfc841ac4042108e7fca0bc33caf35f2a36cd6656` |
| `signed_pressure_dec12_inputs/source_transfer_theorem.md` | `75324f1cb1179284b54652d2eb2dc8f16e2087a5` | `2957edc0d24f105e3a76027259bd089a6a7ae08cb2b47fe95d146829b0970de3` |
| `../stage35_followup_20261124/sources/wilson_source_compatibility.md` | `50b42ec89ef245ab6de16727ec9f6831679ddab8` | `7f19453568c437c36a0aaac38290764ddd7e4c3f5772f10f05c30b27b151ae7a` |
| `../team_20261124/c14/canonical_source_metric_20261125/proof.md` | `91f50ab3b1ba57f35e02bda2ca5e8f23baaf2db9` | `8d48a3edec183429c497e453ea0265a51586eef38d75eb5a9dcf188a343c2879` |
| `../joint65_20261211/wilson_static_iteration_dec12.md` | `13695565944a7c3bd656ff0c3a56404f2e8fcb4a` | `6be9398192485ea734ebca35b549a7c0b1a59267ad13e676a3dbdc4dd5dd4fa3` |
| `../wilson_temporal_clover_sources/operator_review.md` | `8b39b2633a2854968a06460b5e56ed7c710c90ba` | `c02c7ece70ec87f7adf39af530e3c8afc416869631319153f781784cf560abcd` |
| `../joint65_20261211/wilson_sheet_limit_dec12.md` | `4a02a828eed4a2d5f9a73ab9516ac700cc98cc26` | `98abeb46a189953e4942a6de9d4f967065df894c87625d90bfa111d1a7328552` |
| `../joint65_20261211/wilson_static_frames_dec12.md` | `50a8bd4ef4273842443377c63415e876332d9eaf` | `82a384c440d23b46ef261c02bab270ef02d7d8621b8519d0c618eb022a43eade` |

## Several bonds in one Schatten norm

For a static sector $R$, the unmarked transfer is $T_R=G_R^\dagger G_R$ with $G_R=B^{1/2}K^{1/2}$ for spatial multiplication $B$ and temporal convolution $K$. For the joint spin event projection $P$ in (2),

$$
 \frac{\|G_RP\|_{2N}^2}{\|G_R\|_{2N}^2}
 =\frac{\|P T_R P\|_N}{\|T_R\|_N}
 =\frac{\|T_R^{1/2}P T_R^{1/2}\|_N}{\|T_R\|_N}.
$$

This uses the equal nonzero singular squares of $P T_R^{1/2}$ on its two sides. Screening (29) is the required repeated projection estimate. For its extension from the original mass band to $m\in J\Subset(-1,\infty)$, static iteration (3) uses $B_m\ge(1+m)1$ throughout hop deletion. The cost per detached bond is at most $8\beta+C_J$ in log form units. In each exterior representation all common static factors are already counted in its trace. Static multiplicity §2 bounds an interior spin by $2+168/2=86$. At a boundary vertex the doubled exterior spin cannot exceed the sum of incident internal doubled spins. The parity-preserving replacement on each tile therefore costs at most $C\beta$ per internal bond plus $C$ times the internal boundary energy. This argument uses the incidence bound at each site.

Starting with the endpoint tiles of the $|S|$ bonds uses at most $2|S|$ seeds. At radius $r$ write $I_r$ for internal bonds, $E_r$ for their total energy and $E_{\partial,r}$ for the part incident to the boundary. Then

$$
 |I_r|\le 162|S|(2r+1)^3,\qquad
 E_{\partial,r}\le E_r-E_{r-1}\quad(r\ge1).
$$

At the first $E_{\partial,r}\le\alpha E_r$, where the boundary constant times $\alpha$ is at most $1/8$, one has $E_r\ge h(1-\alpha)^{-\max(r-1,0)}$. The $-3E_r/4$ in screening (26) permits $E_r/8$ for the boundary and $E_r/8$ for summation of the labels, at cost $[C(1+\beta)]^{|I_r|}$. The next $E_r/4$ pays this factor, the deletion and $\beta |S|(r+1)^3$ for $h\ge A_0\beta|S|$ with one sufficiently large $A_0$. Indeed $(r+1)^3(1-\alpha)^{\max(r-1,0)}$ is bounded. The last $E_r/4$ leaves $e^{-h/4}$ before the norm square root. Congruence and the positive Schatten triangle inequality sum the radii in the same sector. This gives (2) without a volume factor.

For $r=|S|$ and $R_e=(l_e+1)/\sqrt\beta$, arithmetic and geometric means applied to $l_e+1\le C(\beta+u_{l_e})$ give the stated scalar product estimate. On the upper energy shells the extra sum satisfies

$$
 \sum_{j\ge A_0\ {\rm shells}}(j+2)^r e^{-cj\beta r}
 \le\left(\sum_{j\ge A_0\ {\rm shells}}(j+2)e^{-4cj}\right)^r .
$$

This proves (3). For the product $Y$ of endpoint rows, let $w_{j,e}$ be their nonnegative scalar bounds in the fixed spin tuple, with $\sum_{e\ {\rm bonds}}w_{j,e}\le C\|g_j\|_2^2$. Both $Y^\dagger Y$ and $YY^\dagger$ are bounded by the product of the scalar bounds on each tuple. Congruence, the Schatten $N$ triangle inequality and (3) give

$$
 \begin{aligned}
 \max(\|G_RY\|_{2N}^2,\|Y G_R^\dagger\|_{2N}^2)
 &\le C^r\sum_{(e_1,\ldots,e_r)\ {\rm bond\ choices}}
       \left(\prod_{j=1}^r w_{j,e_j}\right)
       \left\|G_R\prod_{j=1}^r R_{e_j}\right\|_{2N}^2\\
 &\le(C\beta)^r\|G_R\|_{2N}^2\prod_{j=1}^r\|g_j\|_2^2 .
 \end{aligned}
$$

The supports in this calculation are disjoint across labels. This prevents a repeated bond from acquiring an arbitrarily high moment. Convergent energy shells allow the angular cutoff limit. The argument never commutes the scalar bounds through $B$.

## Spatial counting and the masks

Use the graph on nonisolated labels of §3. Fix the labels of positive degree and their positions. More than twelve original rows at a spacetime point vanish in the unsorted Grassmann polynomial. This test is available before any derivative or contraction. For $c_t$ fixed labels at time $t$, put $D_t$ equal to the number of fixed labels within two cyclic time steps. A maximal matching covers a neighbor of each unmatched vertex. For a specified left, right and unmatched split, the number of pairings is bounded by the geometric mean of the two products of $D_t$ over left and right labels. A spatial matched pair costs at most the size of the spatial ball, by Cauchy–Schwarz over displacements. An unmatched label at $t$ costs at most the square root of that size times $\sqrt{D_t}$ once the endpoints are fixed. Summing these labels first and allowing three choices of role per fixed label gives

$$
 C^{\sum_{t\ {\rm times}}c_t}
 \prod_{t:\,c_t>0}D_t^{c_t/2}
 \le (C\sqrt{5\mathrm e})^{\sum_{t\ {\rm times}}c_t}
     \prod_{t\ {\rm times}}\sqrt{c_t!}.
$$

Indeed $\sum_{t\ {\rm times}}D_t=5\sum_{t\ {\rm times}}c_t$, so weighted arithmetic and geometric means on $D_t/c_t$ give the factor $5$. The factorial estimate uses $c^c\le e^c c!$. This proves (5).

Delete positions neighboring any fixed label from the remaining profiles. Orient the edges of the **full** spacetime graph, so the retention probability stays constant after these deterministic deletions. On this torus the spatial ball contains

$$
 1+\sum_{\substack{1\le j\le10\\{\rm distance\ shells}}}(4j^2+2)=1561
$$

sites. Thus the graph degree is $5\cdot1561-1=7804$ and $p=2^{-7804}$. For distinct nonadjacent vertices even a common neighbor gives disjoint incident edge lists. Two labels at a single vertex would require different colors from the same draw. Adjacent distinct vertices cannot both be sinks. The exact survival probability of every allowed tuple with $r_t$ remaining labels per time is

$$
 p^{\sum_{t\ {\rm times}}r_t}\prod_{t:\,r_t>0}r_t^{-r_t}.
$$

For the squared profile norms, expansion gives that probability times the restricted sum of squared profile products, bounded by the same probability. Cauchy–Schwarz after dividing by the survival probability costs at most

$$
 (\mathrm e/p)^{\frac12\sum_{t\ {\rm times}}r_t}
     \prod_{t\ {\rm times}}\sqrt{r_t!}.
$$

This verifies (6), including ties. Randomization occurs in the spatial sums alone. Each realized support keeps possible incident bonds disjoint across distinct remaining labels at the same time or within two cyclic steps.

## Center derivatives, joint projection and long words

At each transition tensor all the fixed temporal matrix entries before integrating the temporal links $h$. With $\mathcal U(h)$ the site action on the gauge and Fock variables and $R(h)$ the fixed fundamental and dual legs, the middle of the two half convolutions carries

$$
 \int \mathcal U(h)\otimes R(h)\,dh=P_{\mathrm G,R}.
$$

Here $dh$ is product Haar probability and $P_{\mathrm G,R}$ is the joint invariant projector. This uses the algebra of Ward compression through (38). The old fixed-word error constant plays no role. There are at most $2\cdot7\cdot12=168$ fixed ends per site per transition. The two possible times and the center or six neighboring spatial sites exhaust all leaves incident there.

To check the endpoint rule at arbitrary temporal links, use $U,V$ for a bond on successive slices and $h_x,h_y$ for the temporal links at its tail and head. In the respective endpoint frames write $V'=h_xVh_y^{-1}$ and $W=h_x^{-1}Uh_y$. The Wilson kernel $k_\beta$ has log equal to $\beta(\operatorname{tr}(V'U^{-1})/2-1)$. Write $Q=q_0 1+2q^j T_j$ for the quaternion coordinates with $T_j=-i\sigma_j/2$ as in temporal clover §1. For the left and right derivatives with these generators,

$$
 \begin{aligned}
 \frac2\beta L_U^j\log k_\beta &=q^j(V'U^{-1}),&
 \frac2\beta R_U^j\log k_\beta &=q^j(U^{-1}V'),\\
 -\frac2\beta L_V^j\log k_\beta &=q^j(VW^{-1}),&
 -\frac2\beta R_V^j\log k_\beta &=q^j(W^{-1}V).
 \end{aligned}
$$

The second-argument minus sign is absorbed by Haar integration by parts, yielding a generator acting to the right. Both leaf placements cost $1/(g\beta)=1/(2\sqrt\beta)$ before the generator. The algebra is local to one transition, with temporal links held fixed. It extends over $J$ by the same coherent identity. No free time strip is needed.

Keep the generator on the center side of the site action. It commutes with the half convolution on that side. Across the same transition two private derivatives at opposite ends differentiate distinct bond kernels, so the mixed derivative of their log weight is zero. Equal bonds would give a contact and remain among the fixed positions. A spatial link differentiated at time $t$ can occur in a fixed leaf only from center times $t-1,t,t+1$. Each clover leaf and each plaquette incident to the private bond stays within two spatial steps of its center. The extra hopping pair lies on that bond. The exclusion radius ten and the time window two separate all these lists, including across the seam. No derivative reaches another private coefficient or a fixed leaf entry.

For $d=D/\sqrt\beta$ and the joint slice matrix $C_*$ use

$$
 C_*d=dC_*-[d,C_*],\qquad dC_*=C_*d+[d,C_*].
$$

Move the generator to the annihilator side for an annihilator, to the creator side for a creator. Stable sorting of like-type rows introduces only their permutation signs. A generator on its own need not preserve the invariant subspace. Contract it with the matching row before applying the static restriction. The sum over color is an intertwiner because both indices rotate by the same real orthogonal adjoint action. It can therefore meet the joint projector on that cut. Repeated generator moves have independent commutator choices since the private derivatives commute on distinct bonds. In the commutator the scalar derivative $d\log v$ costs $C\sqrt\beta$. Differentiating the Fock density instead inserts the differentiated local quadratic hopping term, with coefficient bounded by $C_J/\sqrt\beta$, in the original coherent integral.

The result on each slice has order

$$
 Y_{\rm left}\,G_{\rm left}^\dagger H G_{\rm right}\,Y_{\rm right}.
$$

Use (4) at both ends. The middle $H$ is one joint relative matrix, with odd blocks of length one or three, and all fixed rows in their actual order. Joint odd blocks (4)–(5) bounds it by the product of profile norms times one constant per row after extracting the scalar scales. Its change of frame is unitary on the entire relative matrix, after all differentiation. With each type fixed, the permutations depend only on the row types, times and labels, so the sums over the remaining positions are independent inside this ordered expression. Finite leaf, readout, color and derivative choices cost only a constant per label.

The normalized cost of each pair of halves across a transition is $\|T_R\|_N/\|T_1\|_N$. The number of added static pairs over all transitions is at most the number $a$ of nonisolated labels. Taking exponent $\delta/4$ in static multiplicity (1) gives the extra factor $(C_\delta\beta^{\delta/4})^a$. Each endpoint or middle occurrence costs at most $C\sqrt\beta$ times its profile norm, with unit point profiles on fixed rows. This proves (7). Proper interval boundaries are neutral. If the intervals fill the circle there are $2N$ half factors of exponent $2N$. The ordinary fermion trace keeps antiperiodic time. For even $k$, moving $r$ original odd rows through the other $k-r$ gives $(-1)^{r(k-r)}=(-1)^r$, matching continuation through the seam. Odd orders vanish by parity.

## Time count and constants

The choices of the split cost at most $2^a$, and $c_t!r_t!\le n_t!$ for $n_t=c_t+r_t$. Each isolated placement has offset $0,1/2$ or $1$. With gap $d_i\ge3$ between two isolated centers, reserve $d_i/3$ on both ends, using $2d_i/3\le d_i-1$. Next to a nonisolated interval reserve only the isolated end, using $d_i/3\le d_i-2$. Together with the reciprocal exponent $1/(2N)$ per interval half, the remaining neutral powers exhaust the thermal period. The isolated exponent is $q_i=3N/(d_{i-1}+d_i)\ge3$. Sheet rosters (2) and two-sided time (8)–(9) give $C\sqrt{q_i}$ up to $\beta$. Above $\beta$ a single reserved step on the right suffices for $C\sqrt\beta$. Squaring gives (8).

Anchor just after a largest gap. This gap is positive, including the single gap $N$ at complete coincidence. For the time multiplicities $m_t$, a prescribed anchored time list gives

$$
 \frac{k!}{\prod_{t\ {\rm times}}m_t!}
       \prod_{t\ {\rm times}}n_t!=k!.
$$

Every repeated time has all labels nonisolated. When $m_t\le1$, both factorials are one. Different possible largest gaps only overcount the enlarged positive sum. This is the full cancellation of the new spatial cost.

Any isolated factors incident to the largest gap cost together at most $(3k)^2$ in the square bound. Remaining long-gap runs have kernel $3/(d+e)$ in integer gap coordinates. The current series Schur bound gives $3\pi$ per edge, or $3\pi/\sin(\pi\theta)$ with a restriction to a short fraction of the period, paying $\epsilon^{1-2\theta}/(1-2\theta)$ there. For $h$ gaps of length zero, one or two among the first $k-1$ gaps, $a\le2h$. Even when the last gap is short all gaps are short and $k\le2(k-1)$. With $b=3\beta^{2+\delta}/N$ as in current series §4, the collision sum after extracting $k!C_\delta^k(3k)^2$ is bounded by

$$
 \sum_{\substack{1\le h\le k-1\\{\rm short\ gap\ counts}}}
   \binom{k-1}{h} b^h(3\pi)^{k-1-h}
 \le (k-1)b(3\pi+b)^{k-2}.
$$

Here $b$ is bounded on the logarithmic sequence. The polynomial in $k$ costs at most another exponential. This includes $k>N$. The same separated estimates as current series (2) follow. Cauchy–Schwarz in the center times leaves precisely the product of the time-averaged spatial square norms. For complex $z$,

$$
 \sum_{\substack{k\ge2\\{\rm current\ orders}}}
     \frac{|z|^k}{k!}\sqrt{M_k({\rm all})}
 \le
 \left(\sum_{\substack{k\ge0\\{\rm series\ orders}}}2^{-k}\right)^{1/2}
 \left(\sum_{\substack{k\ge0\\{\rm series\ orders}}}
           \frac{(2C_\delta |z|^2)^k}{k!}\right)^{1/2}
 =\sqrt2\,e^{C_\delta |z|^2}.
$$

Sheet rosters (1) at power two and zero difference order applies to the same supremum inside the time sum for each fixed $k$. Its limit and this summable bound on every disk give the last assertion of (1). The result concerns the bare coefficient units. It leaves the inverse-spacing powers, Ward sign and renormalized source normalization open.

## Reproduction

The following commands ran inside the repository with Python 3.13.2. Strict KaTeX 0.16.21 parsed the manuscript’s 14 displays and 96 inline formulas.

```sh
rev=f99a02c9edc1b3ec914263e10d476075f0be7d73
sub=n1/research/november_majorana_transfer_20261201
base=dce5cbed193068201e59df987be8b00d3a56507c
git show -s --format='%H %T %P' "$rev" "$rev^" "$rev~2" "$base"
git diff-tree --no-commit-id --name-status -r "$rev" | tr '\t' ' '
for f in wilson_sheet_series_dec14.md check_wilson_sheet_series_dec14.py
do
    git rev-parse "$rev:$sub/$f"
    git show "$rev:$sub/$f" | shasum -a 256
done
git show "$rev:$sub/check_wilson_sheet_series_dec14.py" | python3 -I -B -
```

```text
f99a02c9edc1b3ec914263e10d476075f0be7d73 8286d458cee0e4e7d074ce324a8d4bd8bd52a45d 9876df4961a507eebdad50d4691c632cf7ab93f6
9876df4961a507eebdad50d4691c632cf7ab93f6 919b77ebcab4cb2b9c87493775c77782a96a0e05 ec01dc3cf2112d6ea845aab691614cf81a8eabcd
ec01dc3cf2112d6ea845aab691614cf81a8eabcd 9a1ca4077f25b0b85af358f44d6e9ff60201927d ab6c7aa9d7e9af54a6dfea600fcffc23b73d12e7
dce5cbed193068201e59df987be8b00d3a56507c e7a944bb0a8442289c8db8c1e3c3efb286674daa 9d74ccd8ed857ceb10cf2a97927e9bdda8ffa3e4 62382d1ed1054c889f39468c44ad5ae1071cc76b
A n1/research/november_majorana_transfer_20261201/check_wilson_sheet_series_dec14.py
A n1/research/november_majorana_transfer_20261201/wilson_sheet_series_dec14.md
4a8fe6fce059745c810a8ae5920e37935aa570dd
348553c6f6b47c881adfa80b8c7dfc67b44efc6e16d008513e152409da9bf836  -
a63c3247fed85d0230573b1c1068ecc50f4f80ba
216b04a5f29da79348fa7fff220a6beb772baa9c1ff0e3e468edd34f219af31e  -
Wilson sheet series: 70,204 exact checks passed
```

## Independent exact diagnostic

Run with `python3 -I -B -`. The checks use noncommuting positive transfer and spin projection matrices, several seed sets on periodic tiles, and arbitrary rational unit quaternions on one transition. The quaternion basis in the program is $1,-i\sigma_1,-i\sigma_2,-i\sigma_3$, so the infinitesimal directions in the kernel tests are twice the Wilson generators. The Haar calculation integrates products of adjoint entries up to degree six in the quaternion coordinates. For the uniform unit quaternion, odd moments in any coordinate vanish. An even moment has numerator the product of descending odd factors in each coordinate and denominator $4\cdot6\cdots(4+\text{degree}-2)$, by radial integration of four independent real standard Gaussians.

The two Haar projections act on an adjoint bond with zero or one gluino and a static fundamental times its dual in scalar and adjoint coordinates. Only the full contracted row intertwines. The derivative test expands every commutator choice using matrix elements in a common eigenbasis of the private generators. The spatial tests use actual cyclic distances at $N=96$ with all exterior orientation choices integrated exactly. On retained vertices, dividing by $p$ cancels the exterior edge probability and leaves two to the induced degree. The matching test uses at most three candidate positions per time. Small periods in the last test exercise combinatorics only. These finite examples do not evaluate the interacting gauge integral.

```python
from collections import Counter
from fractions import Fraction as F
from itertools import product, combinations, combinations_with_replacement
from math import prod, factorial

counts = Counter()
def test(tag,ok):
    if not ok:
        raise AssertionError(tag)
    counts[tag] += 1

def matrix(I,J,f):
    return [[f(i,j) for j in J] for i in I]

def tr(A):
    return sum(row[i] for i,row in enumerate(A))

def transpose(A):
    return list(map(list,zip(*A)))

def mm(A,B):
    return [[sum(a*b for a,b in zip(row,col)) for col in zip(*B)] for row in A]

def power(A,n):
    B = A
    for _ in range(1,n):
        B = mm(B,A)
    return B

# A repeated mark on noncommuting finite spin blocks.
labels = list(product(range(2),repeat=3))
I = range(len(labels))
G = matrix(I,I,lambda i,j: (3*i+2*j)%5-2+3*(i==j))
T = mm(transpose(G),G)
for n in (3,4,7):
    for mask in range(1,8):
        E = [sum((i+2)*v for i,v in enumerate(l) if mask>>i&1) for l in labels]
        for h in range(1,max(E)+1):
            P = matrix(I,I,lambda i,j:int(i==j and E[i]>=h))
            GP = mm(G,P)
            test('repeated',mm(P,T)!=mm(T,P))
            test('repeated',tr(power(mm(GP,transpose(GP)),n)) ==
                            tr(power(mm(mm(P,T),P),n)))

# Multi-seed tile boundaries for scalar nonnegative energies.
for n in (8,10,12):
    pts = list(product(range(n),repeat=3))
    bonds = [(x,tuple((v+(j==i))%n for i,v in enumerate(x)))
             for x in pts for j in range(3)]
    def tile(x):
        return tuple(i//2 for i in x)
    def dist(x,y):
        return sum(min(abs(i-j),n//2-abs(i-j)) for i,j in zip(x,y))
    for ids in ([0,5,17],[1,3*n*n,2*n*n+9],range(0,len(bonds),23)):
        seeds = {tile(x) for i in ids for x in bonds[i]}
        reach = {v:min(dist(v,w) for w in seeds) for v in set(map(tile,pts))}
        costs = [1+(7*i+1)%23 for i in range(len(bonds))]
        h = sum(costs[i] for i in ids)
        prev = 0
        for r in range(max(reach.values())+1):
            inside = {x for x in pts if reach[tile(x)]<=r}
            cut = {x for e in bonds if not inside.issuperset(e) for x in e}
            I0 = [i for i,e0 in enumerate(bonds) if inside.issuperset(e0)]
            E = sum(costs[i] for i in I0)
            bd = sum(costs[i] for i in I0 if cut.intersection(bonds[i]))
            test('boundary',bd<=E-prev and len(I0)<=48*len(ids)*(2*r+1)**3)
            if 4*bd<=E:
                test('boundary',E>=h*F(4,3)**max(0,r-1))
                break
            prev = E
        else:
            raise AssertionError('no radius')

# Quaternions in the real basis 1, -i sigma_j.
def mul(u,v):
    a,b,c,d = u
    e,f,g,h = v
    return (a*e-b*f-c*g-d*h, a*f+b*e+c*h-d*g,
            a*g+c*e+d*f-b*h, a*h+d*e+b*g-c*f)

def bar(q):
    a,b,c,d = q
    return a,-b,-c,-d

U = range(4)
J = range(1,4)
e = [tuple(int(i==j) for j in U) for i in U]
def transport(x,v,y):
    return mul(mul(x,v),bar(y))

def kernel(u,v,x,y):
    return mul(transport(x,v,y),bar(u))[0]

def q(a,b,c):
    t = a*a+b*b+c*c
    return tuple(F(i,1+t) for i in (1-t,2*a,2*b,2*c))

for u,v,x,y in product((q(1,2,3),q(-2,3,0),q(2,1,-1)),repeat=4):
    V,W = transport(x,v,y),transport(bar(x),u,bar(y))
    test('temporal',kernel(u,v,x,y)==mul(v,bar(W))[0])
    for j in J:
        test('temporal',kernel(mul(e[j],u),v,x,y)==mul(V,bar(u))[j])
        test('temporal',kernel(mul(u,e[j]),v,x,y)==mul(bar(u),V)[j])
        test('temporal',-kernel(u,mul(e[j],v),x,y)==mul(v,bar(W))[j])
        test('temporal',-kernel(u,mul(v,e[j]),x,y)==mul(bar(W),v)[j])

# Exact Haar projector with an adjoint bond, zero or one gluino,
# and a static fundamental times its dual in scalar and vector coordinates.
def entry(i,j):
    if i*j==0:
        return {():int(i==j)}
    return {(a,b):transport(e[a],e[j],e[b])[i] for a,b in product(U,repeat=2)
            if transport(e[a],e[j],e[b])[i]}

def moment(idx):
    ns = [idx.count(j) for j in U]
    if any(n%2 for n in ns):
        return 0
    return F(prod(prod(range(1,n,2)) for n in ns),prod(range(4,4+len(idx),2)))

def average(i,j):
    return sum(prod(c for a,c in word)*moment(sum((a for a,c in word),()))
               for word in product(*(entry(r,s).items() for r,s in zip(i,j))))

out = list(product(J,U))
ins = list(product(J,J,U))
P,Q = [matrix(v,v,average) for v in (out,ins)]
for A,t in ((P,1),(Q,2)):
    test('Haar',A==transpose(A)==mm(A,A) and tr(A)==t)
def row(i,j,k):
    return (i[1]==j[2] and (k==0 or j[1]==k))*mul(e[j[1]],e[j[0]])[i[0]]
for k in U:
    X = matrix(out,ins,lambda i,j:row(i,j,k))
    test('Haar',(mm(P,X)==mm(X,Q)) == (k==0))
    test('Haar',(mm(Q,transpose(X))==mm(transpose(X),P)) == (k==0))
    test('Haar',any(any(line) for line in mm(P,X)))

# Test all initial and requested derivative sides. Each commutator
# multiplies a matrix element by the difference of the generator entries.
for start,finish in product(range(16),repeat=2):
    cross = [j for j in U if (start^finish)>>j&1]
    for left,right in (([1,2,-1,4],[-1,1,3,0]),([2,5,7,-3],[4,2,9,1])):
        sides = [left,right]
        target = prod(sides[(start>>j)&1][j] for j in U)
        got = 0
        for bits in product(range(2),repeat=len(cross)):
            bracket = {j for j,bit in zip(cross,bits) if bit}
            got += prod((left[j]-right[j])*(1 if finish>>j&1 else -1)
                        if j in bracket else sides[(finish>>j)&1][j] for j in U)
        test('order',got==target)

# Real seam distances, with all edges outside a small support integrated.
sites = {0:(0,8,23),95:(95,14,40),1:(7,35,53)}
vertices = [(t,x) for t in sites for x in sites[t]]
times = [0,95,0,1]
ids = range(len(times))
support = [[v for v in vertices if v[0]==t] for t in times]
def near(v,w):
    return all(min((a-b)%96,(b-a)%96)<=h for a,b,h in zip(v,w,(2,10)))

def wt(i,v):
    return (-1)**(i+v[1])*(1+(v[1]+2*i)%7)

edges = [(v,w) for v,w in combinations(vertices,2) if near(v,w)]
deg = Counter(v for edge in edges for v in edge)
sinks = Counter()
for arrows in product(*edges):
    sinks[tuple(v for v in vertices if v not in arrows)] += 1
truth = Counter()
fixed_sets = {}
for vs in product(*support):
    fixed = tuple((i,v) for i,v in enumerate(vs)
                  if any(i!=j and near(v,w) for j,w in enumerate(vs)))
    rest = [i for i in ids if (i,vs[i]) not in fixed]
    fixed_sets.setdefault(tuple(i for i,v in fixed),set()).add(fixed)
    for power_ in (1,2):
        truth[fixed,power_] += prod(wt(i,vs[i])**power_ for i in rest)

for group,configs in fixed_sets.items():
    c = Counter(times[i] for i in group)
    D = {t:sum(c[(t+j)%96] for j in range(-2,3)) for t in c}
    cost = sum(prod(abs(wt(i,v)) for i,v in fix) for fix in configs)
    test('matching',cost**2 <= 27**len(group)*prod(
        D[times[i]]*sum(wt(i,v)**2 for v in support[i]) for i in group))
    test('matching',prod(D[t]**n for t,n in c.items()) <=
                    5**len(group)*prod(n**n for n in c.values()))
    rest = [i for i in ids if i not in group]
    colors = {v:[i for i in rest if times[i]==v[0]] for v in vertices}
    r = Counter(times[i] for i in rest)
    for fix in configs:
        total = Counter()
        for active,count in sinks.items():
            kept = [v for v in active if colors[v] and
                    not any(near(v,w) for _,w in fix)]
            den = prod(len(colors[v]) for v in kept)
            for choice in product(*(colors[v] for v in kept)):
                for power_ in (1,2):
                    # Removing the outside edge penalty after dividing by p
                    # gives 2^deg(v) at each chosen vertex.
                    total[power_] += F(count,den)*prod(r[times[i]]*
                        sum(2**deg[v]*wt(i,v)**power_ for v,j in zip(kept,choice)
                            if i==j) for i in rest)
        for power_ in (1,2):
            test('masks',total[power_]==2**len(edges)*truth[fix,power_])
        test('masks',truth[fix,2]<=prod(sum(wt(i,v)**2 for v in support[i])
                                       for i in rest))
test('masks',truth[(),2]>0)

# Cyclic counts, including k>N, simultaneous ties and a full circle.
for n in range(5,9):
    for k in range(2,10):
        number = 0
        for t in combinations_with_replacement(range(n),k):
            gaps = [b-a for a,b in zip(t,t[1:]+(n+t[0],))]
            crowded = [min(gaps[i-1],gaps[i])<=2 for i in range(k)]
            mult = Counter(x for x,b in zip(t,crowded) if b)
            ways = factorial(k)//prod(factorial(y) for y in Counter(t).values())
            number += ways
            test('ties',ways*prod(factorial(y) for y in mult.values())==factorial(k))
            h = sum(d<=2 for d in gaps)-(max(gaps)<=2)
            test('ties',sum(crowded)<=2*h and max(gaps)*k>=n)
            slices = [{(t[i]+j)%n for j in (-1,0,1)} for i in range(k)]
            bad = set().union(*(a for a,b in zip(slices,crowded) if b))
            if k%2==0:
                moved = sum(x<n//2 for x in t)
                test('seam',(-1)**(moved*(k-moved))==(-1)**moved)
            for i,b in enumerate(crowded):
                if not b:
                    test('slices',not (bad & slices[i]))
                    for j,d in ((i-1,gaps[i-1]),((i+1)%k,gaps[i])):
                        test('slices',d<=3*(d-2) if crowded[j] else 2*d<=3*(d-1))
        test('ties',number==n**k)
print(dict(counts))
print(sum(counts.values()),"independent checks passed")
```

```text
{'repeated': 216, 'boundary': 44, 'temporal': 1053, 'Haar': 14, 'order': 512, 'matching': 24, 'masks': 163, 'ties': 85486, 'seam': 15368, 'slices': 5004}
107884 independent checks passed
```

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI reviewer under Li Botao, 14 December 2026, Los Angeles.
