# Independent review of the transfer of signed Wilson products through the opposite mass

[Issue 270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), `november-majorana-source-pressure-20261201`, Wilson–Majorana C14 and C18 at B08, D01 and E07. Human operator Li Botao. Manuscript and submitted checker by OpenAI Codex GPT-6 `/root`. Distinct internal AI review by OpenAI Codex GPT-6 `/root/overlap_review`, 16 December 2026, UTC.

**Accepted the closed-cell assertion, (1)–(7) and the conditional sparse application at `b9f68bb59aea0d4fb7a985ed37963a4fff49c24f` given the pinned inputs.** No blocking defect found. The large-cell test uses the positive-mass probability after the short folds have controlled the individual polynomials. The result concerns integrated products. Restoration of an unmodified observable is separate.

I authored neither reviewed file and supplied no part of this proof. I previously reviewed the full cells, logarithmic supports, reflected sign, sparse penalty and lower height estimates and contributed upstream geometric transport to the separate adjoint overlap workstream. This review covers the two files added at the head. This is an internal technical review without a grade or formal verification claim.

## Immutable sources

I checked the sole-parent chain from input main. Every cited manuscript pin matches. I compared each listed project input with every revision from its input main or listed branch revision through the parent. The tree-root input uses the chart clarification. Paths are relative to `n1/research/november_majorana_transfer_20261201`. SHA-256 covers raw Git payloads. I verified the manuscript pins and the [Cliff](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Cliff.lean#L34-L74) and [Gap](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Operator/Gap.lean#L21-L216) donor hashes against the full-operator manifest. No Lean build was run.

| Revision | Commit | Tree | SHA-256 of commit | SHA-256 of tree |
|---|---|---|---|---|
| Input main | `663477021a165941173251130af3282fbbb93757` | `30497a304a520c2f676bada9f954cf9141f4586e` | `f9ee7fa18b1a9b4efe58da13eedeb8bc37622f431506b16b96e0176d1a686bb4` | `80098ce563fac697ae10eb7a5fb055c737dab3c9d7166191db56e424faf61aa0` |
| Moments | `51e09bf306fc50d1b19bca7476232312e0632c5e` | `455667e1fd12c41d9c2403374c1e4114276f738b` | `832e6fa3fe530da992901182c34ea6e2052510b0754c562e296152f36daa610b` | `c04d3caf77e2edf62986fd1e4d24f4704fd722edbb583905e5f949499246c241` |
| Reflected sign | `518587c57377030ff62ad3b16b6d63e2a5d9fe90` | `86b78bd9fcedce4cca84be80e33be52d143aa464` | `0064ca47e3c6e3b8673b0914625b4d756b3d3bafbe2a3c48a06090aa89c0c2b1` | `c8747d27ab12116e4c22f603ff3a827616949b42919f1fd279359f15866a0497` |
| Products | `59d34f4f06c4acc6d824b9d87139602e0e1962e4` | `ea9c386bff6b9c283230e9a8d42a7785b209eb38` | `795c0356985019f74675256f93aab49b632dd05e713f372acec00af4b8a55f5b` | `124828e47f6c1b3c25e8a040eaa7ab98ccb60680d6fa8e57ba47995b8af82933` |
| Penalty | `c5c259cdf38a1e19155d26d45e1ff0b84a35a1a9` | `00c89988a1a9bf46f61f7183b6607bad997737c0` | `8866f21e591c38bbfc4318b8866e41f6a24348b687c475cb2d974d32942326dd` | `5200a2af613b20fe1a3bff4144de56e6a5291b913787f6a08843f4153c3cecc7` |
| Larger chart | `5874bea49aa2bddbbb845a487aa71e9b32dae49f` | `8e3f32294f60f9fe6ca1e6f13a5210452e6f69e7` | `46e3f0932f1275a18eda6de1ad89f1641ff59efd4365ff27bd5ae13e3aac6325` | `58b22b52600c0319b119fb5f7a698bf0bca5f06e3b8426f4b44da0e13529351d` |
| Chart clarification | `440eb32ca922a95ef21a5dc071ba38b8eb56fafd` | `b5cff35b2ea25a581524ca5c645d93d226da0220` | `ef97a5ef04bb75a085ca790c2405c36c8230013f15b834c559fe49a8eb26447f` | `7e78d9804dca56363c64bf7e81f5b78cc31cfcacf18d77e7db7e3dbdc3ecba6a` |
| Lower height | `990fae6c609b0439a9e66ec1758216051ed80b04` | `3bd27ba55d09b721aee278d6776f226f006dfa1c` | `33c749ed2a5215de47efba8d8a5c5457d8c4a12711102940a9e51869437a2038` | `3a210e1449d9180ca01350a7885f297824a850bde0adb0e015c16b0f32855d3f` |
| Two pressures and sole parent | `44ccc18eed07ed97dfae7d4920d5bfcf76100526` | `bf7f47d5f54fdbd684c2ff51c61b50cf87cf1238` | `d870ca39b6b9d6626fd7c820a70fa6b27a1d1f181ce5d92ab9566fcc3d797a16` | `02a3c67543393e3fecd5e767ee643558b168ef10bb444d0ab112fd372edcc5d0` |
| Reviewed | `b9f68bb59aea0d4fb7a985ed37963a4fff49c24f` | `59e29d977f7dd6a836903dedb3cbdbc9d35c5b1b` | `2c25c67b95992c3a63fdc08d4b02e9baeb710ad872b8cbb1bf9e83f75b1622e7` | `aa53b801d410f30e43dce4b9bf73deb6998f5bd25e09320541b45c9d248e215e` |

| Source | Git blob | SHA-256 |
|---|---|---|
| `wilson_curvature_transfer_dec16.md` | `0c2f0a95bdbad4add0bd7bc2590b94cad53e838c` | `291866e877795414ada61850e89ddab25ad7b99fe552d7d57bf1c90c5cf5977c` |
| `check_wilson_curvature_transfer_dec16.py` | `e3410c70af74123e31ac11ebd5c976f78d86447b` | `dbd0db85239a15ee20d4df4922818e6eb96479085d42f5f7d4caadaea272f05c` |
| `wilson_curvature_products_dec16.md` | `be703b1e86630894579f864860e28ca66d066f99` | `3bdd102f44153dc2000f1fc0829e36f266e4b1de16e4d2ed28f2ebe075b25ac2` |
| `wilson_curvature_pressure_dec16.md` | `7a066d92a54dba62e36dcca71d6b849922dc3715` | `e07074a0ea314f61beadc42662f0029784016130ee1819a6bd2c7d7d7317e698` |
| `wilson_tree_roots_dec16.md` | `9e89e8725704d20df0374de2f17a311ef8a93257` | `9e7fe32291e71d5eb175a2c3bdad78ba21c0daefb604f7b32bd8faee80d1ab92` |
| `wilson_curvature_sign_dec16.md` | `b9f9684dd23ea435779f8152d675fe1320702ab3` | `b0197ee3471251268322e6fee92d38b9a3a471b97f374bf2f8598203d9f14d1f` |
| `wilson_signed_marks_dec12.md` | `18f53ebb511168a3489498d9f172d093ce5d0adc` | `93449171400fd25e5f0b89c64a61e3e619418ceee50a2bf5631059747c423c78` |
| `wilson_cell_seminorm_dec15.md` | `88274f3741579bf313441e193abba53de222231a` | `cd322d5cbaa6e928e92519b2004266a058636d89ebe54b2e5bcc24d445e9347d` |
| `wilson_full_cells_dec15.md` | `fb43f6125c0b54d4362ebb291d9676814ad0f26f` | `d3197319ac0c39d1c185df8bd0eeff84e5ca8f92fe6788a2b1a2d043ad389f9d` |
| `wilson_curvature_penalty_dec16.md` | `0149a5a228fe3bacfc55431c344ca658182f1994` | `539e3425d9a8e9c157d9b7eaedd9348c7bc7ad0c42f7093a135cbe65476095c5` |
| `wilson_curvature_moments_dec16.md` | `ec5eb99a596247421947407c622f763b7bdd33bd` | `5caf43a42dc89eb1d084c130ec15eac5e23584ddadafc97c8e9ff9b55308ab74` |
| `wilson_energy_boxes_dec15.md` | `b1bcef7376f87e88649e32644270481923556a33` | `ba66d52c7f9ac4c406a49c94698acd77ba4099f01bb879afa22f43e8ef2162bc` |
| `wilson_lower_height_dec16.md` | `54b218aff244349d132f813600bd207c6e2c00be` | `2a729bba3fcd72c2e5b80f33ee7c6e7037a7c1e0e29d8bd3944ad13c893c63ad` |
| `wilson_logarithmic_boxes_dec15.md` | `7da12840a9d2898e0dc158ce63a32a69d49073c3` | `4fdb8abb992dacefa75f9203604b755e0afb2faabeb69cfb15b863306db5edec` |
| `wilson_nested_cuts_dec13.md` | `05f36235fcc169c28191e916c1b0561a36ad7ef3` | `1f211d88048fdc4fbfc438774514055e9bc5e518163dc95660f85c6e042894f9` |
| `wilson_random_reflections_dec12.md` | `18bf06f1fc5107f8d4afac954b0e5d38fa4f3ac8` | `43da052925d88fba254803e007f5547bf632e44a4dded136a7c5ef0ffcbcffb8` |
| `wilson_opposite_masses_dec13.md` | `9d4d97b85562a49846040a8cabb13fce82035a99` | `fe4c566de28f76a9c2482da21a0eed314fb0ba00d581062c8e718e6e39972017` |
| `wilson_signed_pressure_dec12.md` | `893f67f7d8ca929e450324d9ac63a467876355fd` | `95b528d18ccfca00d08a133de66112a3c13b152aaa27e42f918fafcac7ccd929` |
| `wilson_restricted_sign_dec12.md` | `14f86db51fda6831c02d9430ae7229d6d4124eb2` | `17f9bc63989d814890a32929ba13d7dab12f6288d50309efd6ae4222cc6f283a` |
| `adjoint_full_operator_audit.md` | `e0df2c4aea51bad1a8258f4d1d01f2cfa63d50e8` | `f3f3083e3c1dae7fdd2c97caa3fbded1a2df86d9d7e702b6ff6883f947bafa03` |
| `adjoint_full_operator_sources.json` | `b51853f63237ff5ad1f473e70d707ef04554cc34` | `518cadf7bc967fab0662dc79e7fab6f2ba6f2deef2b59ba6268f3ffb75e3dd96` |
| `wilson_many_line_dec12.md` | `0b9c9b70c2525f261b7132c1d999b318567fa96a` | `9f6a163d32048bda6fe784e376ec1f1a9cbdfd245882b52da75b684dbec97c1f` |
| `wilson_centered_pressure_dec15.md` | `88cd917fe9151d13faf73451932b27a0f8c062fe` | `87af75944dfca0c43a743829883f240f330a352d895799229ddf8f54112a60db` |
| `../joint65_20261211/signed_surface_dec12.md` | `57d14e93a5474be5fd5cf7591344fdd4e6ce8c2f` | `17029db45de18d77045b186d473bb7edcc4501baf5297777e39c3bb290c4418c` |
| `wilson_smoothed_transport_dec13.md` | `56b8bcd110ac5a454d97577885003321cd1de5c7` | `a530b16688c4888d7f30e03d2bc1ee16480defb3a36015d674f03eb26fa419dd` |
| `wilson_shrinking_mass_dec13.md` | `7d138650ae1835598e391ad8628442637ecbe4b9` | `bb4fbfb72f2ff750b937502ea6a227918ec22d356bee504dac77394842b94dbd` |
| `../joint65_20261211/wilson_thermal_tails_dec12.md` | `bdd92061d8a44a6f38bc55222cb440319b45cd2e` | `2d55f83fffffbeebbd82f47e1cf973fa1033ff5bc1e420502834979b804de58c` |
| `../joint65_20261211/wilson_clipped_rows_dec12.md` | `f734425ee6883558e5ac8af931435d0f700ccf2d` | `30d7c6cb90385b6894a3c8fe5f6e1119f13d16129c4a88f318061c0281ae8eec` |
| `wilson_local_decay_dec13.md` | `9503ad0516d3606191ee553e491ab849872e0a47` | `594f890b934404a1ab7578289c2dc23a79cd86e61cba722ff5fa786efaa7df47` |
| `wilson_onsite_gap_dec13.md` | `89c53902ee31f6907ab494645780a8e091989663` | `0d7b967ea4b2038a943eda158413b5214ca4af739a2bd5ff16f61bec3463a4ea` |
| `wilson_signed_mesh_dec15.md` | `c6c5ce14092f01d00033f3553f538102f446d31a` | `af248e90f867b9290a0442de8edef6d17646a6d90a3d416af7fbb5a75f5c21c7` |
| `wilson_sparse_penalty_dec15.md` | `eed16f661b8650a2cd661968ba8d7b10f1b909d4` | `c7202c6314a5f55974476f5bdd9cd660a8821b9986d1cefa94938716f7ba7af7` |
| `YM/CF/Lattice/Cliff.lean` | `aaea3fc5d8732937cb78b2bf3ab4575ca3fae30d` | `ad109e1a00a03e7b0a600bb9caa7661e9a07092d114c2c17b8cf7eb7f6edc46e` |
| `YM/CF/Operator/Gap.lean` | `db71bd3e8cf38dc64154e75552717e434acbc64d` | `397fe604231ed98f14f6488d466c8da8873d7b785066deab1ac07119af6d48e2` |

## 1. Reflected tests with fixed constants

Use the original negative exponent and oriented multiplier $P_m^\eta=\operatorname{Pf}(-CD_W^\eta(m))/\operatorname{Pf}(C)$ for charge $C$ and all sixteen real spin seams. The gauge links are periodic, $\beta=4/g^2$, $V=N^4$ and $\ell=1+\log\beta$. The pointwise law at $+u$ with all-antiperiodic signs uses $P_{+u}^{(4)}>0$ by the real part and continuation from large positive mass. At $-u$ the canonical transfer gives $Z_4(-u)>0$ for the integral. A pointwise sign is needed below only on repeated passage.

Let $H$ be the largest power of two at most $\beta^{1/9}$ and $L_a$ the least power of two at least $\beta^{1/3}$. For $u=|m|$ and $\rho=u\beta^{-1-1/2000}$, (1) gives

$$
 \beta^{-5/9}\sqrt{K_0\ell}\le u\le\sqrt{C_*/\beta},\qquad
 L^4=o(\beta/\rho),\quad \beta/\rho\le\beta^{2+5/9+1/2000}.
$$

Here and below the mass and length requirements of (1) replace the earlier restrictions in the signed product result. For the internal dyadic scale $s_0\le\beta^{1/32}<2s_0$, distinct from the allowed link scale $s$, and $r=\lceil u^{-1/2}\rceil$,

$$
 \begin{aligned}
 r^4&\le16u^{-2}\le16\beta H/(K_0\ell),&
 r^3&\le8\beta^{5/6},\\
 s_0/r&\le C_*^{1/4}\beta^{-7/32},&
 s_0^4/(\beta u)&\le\beta^{-7/8+5/9},&
 s_0^4&>\beta^{1/8}/16\ge H .
 \end{aligned}
$$

Eventually $8r\le16\beta^{5/18}\le L_a$, $32s_0\mid H$, $H\mid L_a$ and $L_a\le\beta$. In particular on the regular side $N'=nL$ with even $n$, $2H\mid N'$ and the $L_a$ grid also has even count per axis. The smaller rectangle form still uses $32s_0$ below the old chart scale $\beta^{1/12}/2$. The larger chart enters the moment estimate.

For a specified list of $i$ rectangle witnesses the larger chart (1) has cost $Ci(r/s_0)^4(1+s_0^4\ell/H)$, since one witness sees at most $C(r/s_0)^4$ rectangles of bounded site overlap. Choose the original small deterministic threshold $\delta$ and the moment constants first. The upper log bound becomes

$$
 -c\delta\beta i+C i r^4(s_0^{-4}+\ell/H)
 \le\left(-c\delta+\frac{32C}{K_0}\right)\beta i .
$$

Take $K_0\ge64C/(c\delta)$. Face and strip witnesses cost $-c\delta\beta i+C i(1+r^3)$ by energy boxes (6), with at most four cells sharing a face. For $j$ distinct failed cells a type has $i\ge j/3$. Choosing one witness per cell and its reflection costs at most $Cj\ell$ in log. This gives $e^{-c'\beta j}$ at the pure law. The deterministic all-pass argument of reflected sign §§3–5 still gives gap $b/2$ for masses $-b$, $u\le b\le1$, and the original positive orientation in every real seam. The test includes all sixteen coordinate reflections, even though individual path assignments and trees need not coincide under reflection.

## 2. Pressure input and the change of scale

On the $L_a$ grid put $M=(N'/L_a)^4$ temporarily. For a scalar $F$ of one closed cell, $\mathcal R F$ repeats it by alternating reflection and conjugation. The signed seminorm satisfies
$\|F\|_{\square,m}^M=|I^{(4)}[\mathcal R F]|/Z_4(m)$.
For the passage indicator $G$ at this scale, clipped moment (2) with floor $\beta^{-1}$ and pure Cauchy–Schwarz give

$$
 \|1-G\|_{\square,m}^M
 \le \exp\!\left(CM L_a^4\beta^{-221/220}-c\beta M/2\right)
 \le e^{-c'\beta M},
 \qquad 4/3-221/220<1 .
$$

The compact coupling interval is covered by the comparison in many line §§2–3. The scalar slab inequality on any chosen set of $j$ cells with the remaining factors one gives the failure estimate $e^{-c'\beta j}$ under $\mathbb P_{+u}^{(4)}$. For $d=e^{-c'\beta}$ the two directions of the triangle inequality give $1-d\le\|G\|_{\square,m}\le1+d$. On repeated passage the multiplier at either mass is positive, so these bounds control a genuine restricted integral there.

I checked the remaining uses of the mass assumptions in two pressures. Write $q=\beta^{-2/5}$ for its counting threshold. Lower height (1) covers $u\ge\beta^{-5/9}$. The interlacing and floor losses satisfy

$$
 q^4/u^2\le\beta^{-8/5+10/9},\qquad
 \frac1{Nu^2}\le\frac{\beta^{10/9}}N,\qquad
 \beta^{-2}+\ell/N=o(\rho),\qquad
 \ell^2/\beta=o(q^2).
$$

The exceptional set comparison in centered pressure §3 uses the all-field bound and the positive denominator with inactive floor. It needs no divergent witness ratio. In the lower bound, $d/L_a^4=o(\rho)$ and $\rho=o(q^2)$, so the exceptional probability $e^{-(N')^4q^2/3}$ is negligible relative to $(1-d)^M$. The sign comparison uses the upper restricted integral $(1+d)^M Z_4(-u)$ and retains the good intersection inside it for a lower bound. In particular the argument permits large $Md$. Period restoration keeps $\beta,u$ and the lower-height center fixed, with $1/N=o(\rho)$. Thus both the $p=2$ normalized moment in two pressures (1) and its positive failure bound (2) remain available under (1) here. This step uses only the $L_a$ scale.

Return to the $L$ grid with $M=n^4$, $V'=ML^4$. Reflection of a large cell permutes the $(L/L_a)^4$ small cells with their own reflections. Even on shared boundaries their grid labels remain distinct between different large cells. The event $\mathcal B$ that every large cell fails has positive-law probability at most

$$
 (L/L_a)^{4M}e^{-c\beta M}\le e^{-c'\beta M},
$$

because $\log L\le\log\beta$ eventually. This is a union over witness tuples with one failed small cell per large cell. It proves (3) without independence.

## 3. Short folds before the large-cell sign estimate

Use signed products §1 with $a\ge1$, $D=100(a+100)$ and $j$ listed occurrences on the regular torus, including translations, reflections and allowed repetitions. Assume the joint bound $\beta^{-4Di}$ for every $i$ exceptional occurrences within the enlarged site overlap. The same bound holds for any admissible sublist. At any fixed terminal word with $j'$ intact tests, $0\le Q_i\le1$ gives

$$
 \mathbb E_{\rm g}\prod_{i\ {\rm intact}}Q_i^2
 \le (\beta^{-2D}+\beta^{-4D})^{j'}
$$

by expanding the small-value bound plus the exceptional indicator. Reflections transport each event with its test.

For $L_0=\lfloor\beta^{1/5}\rfloor$ take $\lceil N'/L_0\rceil$ independently translated folds per axis. An intact cube of radius at most $C s$ meets a mirror with conditional probability at most $C s/N'$. On a hit expand the full bounded polynomial on at most $C s^4$ links. The single-link Haar polynomial space has dimension at most a fixed power of $\beta$, with coefficient vector bounded in Euclidean norm by the field supremum and evaluation norm the square root of dimension in an orthonormal basis. This costs $C s^4\ell$ in log and gives at most $B_0=\lceil C_2 s^4\rceil$ unitary entries, one per link before splitting. Gluing a bisected link costs $C\ell$ more per incident entry and leaves at most one entry per original occurrence on the rejoined link. The remaining half is a scalar of modulus at most one at fixed auxiliary Haar variable, shared across every occurrence on that link.

Choose a maximizing term before the fair side. An unhit occurrence is duplicated or lost with equal probabilities. The two retained interiors are disjoint, so intact overlap never increases. With weight one on intact cubes and $1/B_0$ on entries the count does not increase in conditional mean. Existing entries have crossing probability at most $2/N'$. The expected intact count and log cost therefore satisfy

$$
 \mathbb E j'\ge j(1-Cs/L_0),\qquad
 \mathbb E\text{ log cost}\le Cj(s^5+s^4)\ell/L_0 .
$$

The law here is the finite averaging over cuts. The image arc of coherent gluing (6) has mean length at most $8+32L_0$ in each axis and is invariant under integer translations. Enlarging this arc by $Cs$ on each side accounts for an entire starting cube, since every descendant projects into that cube. Thus independent axes give the nonempty probability at most $Cj(L_0+s+1)^4/V'\le C'jL_0^4/V'$. No extra factor for the number of elementary descendants is necessary.

An empty final word has normalized value one. On nonempty words apply the pure clipped second moment and Cauchy–Schwarz, using the squared test bound and unit moduli for the other entries. The resulting log cost is at most $C V'\beta^{-221/220}-(D-1)j'\log\beta$. Averaging the logarithms gives

$$
 Cj(s^5\ell/L_0+\beta^{-221/220}L_0^4)
 -(D-1)j(1-Cs/L_0)\log\beta\le-\tfrac D2 j\log\beta
$$

since $5/32<1/5$ and $4/5<221/220$. This proves (4) at both masses. Zero integrals satisfy the corresponding modulus inequality directly. No large-cell pressure price has entered this step.

## 4. Two moments of the majorant and the active-cell price

Let $U_B=\prod_{i\ {\rm listed}}(1+\beta^a Q_i)$ in one closed cell. Its repetition over the regular grid has overlap at most sixteen times the original bound, and at most $C M L^4$ occurrences. For each sublist of length $j$ in $B$ use (4) on $Mj$ copies and take the $M$th root. The triangle inequality of signed cells (2) gives

$$
 \|U_B\|_{\square,m}\le(1+\beta^{a-D/2})^{C L^4}\le1+\beta^{-40}.
$$

Separately the law at $+u$ is positive. For $0\le Q_i\le1$ the four nonconstant binomial terms give $(1+\beta^a Q_i)^4\le1+15\beta^{4a}Q_i$. After this pointwise bound, apply (4) once to each chosen sublist of the repeated list. There are no duplicated powers in that sublist. This yields

$$
 \mathbb E_{+u}^{(4)}(\mathcal R U_B)^4
 \le (1+15\beta^{4a-D/2})^{C M L^4}
 \le \exp(C' M L^4\beta^{4a-D/2}).
$$

Both estimates use $L^4\le\beta^3$ eventually and $4a-D/2=-46a-5000$.

Now $G$ denotes large-cell passage. For $h'$ ordered unit or smaller site rows, unitary reduction bounds their exterior volume by one. For even $h'$ the complementary skew minor costs the product of the largest $6V'-h'/2$ singular values counted once per skew pair, hence at most $\beta^{h'/2}C_m^{(4)}(\beta^{-1})$ after flooring. Odd or excessive degree vanishes. This bound survives exact zeros. In the repeated failure integral with $|F|\le U_B$, changing measure gives the upper bound in $Z_4(m)$ units

$$
 \beta^{h'/2}\mathbb E_{+u}^{(4)}\left[
 \frac{Z_4(+u)C_m^{(4)}(\beta^{-1})}{Z_4(m)P_{+u}^{(4)}}
 (\mathcal R U_B)\mathbf1_{\mathcal B}\right].
$$

The denominator $P_{+u}^{(4)}$ is everywhere positive. Hölder with $2,4,4$ uses two pressures (1), (5) here and (3) here, respectively. Beyond $\beta^{h'/2}$ the log price is at most

$$
 M\big(C\rho L^4+C L^4\beta^{4a-D/2}-c'\beta/4\big)\le-c''\beta M .
$$

This is (6) and uses precisely $\rho L^4=o(\beta)$, including at negative mass.

On repeated passage, the fermionic coefficient in modulus is bounded by $(2/u)^{h'/2}$ times the positive Pfaffian multiplier by the inverse compression determinant. This factor is at most $(C\sqrt\beta)^{h'}$ since $\beta u\to\infty$. Thus one can dominate by $\mathcal R(GU_B)$ inside this integral. The identity $GU_B=U_B-(1-G)U_B$, the signed triangle inequality and (6) give

$$
 \|GU_B\|_{\square,m}\le1+\beta^{-40}+e^{-c''\beta}.
$$

Split each active scalar into passing and failing terms before trace Hölder. A slab adjoint reverses and conjugates links. The unitary seam parity drops out in the selected axis and yields the all-antiperiodic integral after all four axes. At a shared slice the annihilation and creation lists occupy opposite sides of the positive slice density, so their counts partition before repetition. Conditional mean row count is preserved, at basis cost at most $(\sqrt{12})^{4h}=12^{2h}$ for $h$ original rows. Empty cells use the row-only bound, exactly one without rows. Taking roots and summing choices gives the active-cell factor $1+\beta^{-40}+2e^{-c''\beta}\le e^{\beta^{-20}}$. No degree bound on $F$ itself was used.

## 5. Arbitrary periods

For the second assertion keep the degree cap $R\ge s$ and $R s^4\ell^5\le L$. Hence $\log R=O(\ell)$ and the top band width $O(R\ell)$ is $o(L)$. The stopped cuts of signed products §§3–4 use $D'$ charging $\max(d,s)$ at ordinary polynomial degree $d$, $C_3R$ per intact factor and $s/B_0$ per elementary entry. Above the smallest level, the two child bands have gap $B_1 2^j$ at level $j$, larger than the possible child hit interval for fixed sufficiently large $B_1$. Selection before the next bit bounds expected child hits by one per ordinary success. At the smallest level the actual singleton determines the hit. With $T=N$ for a fold and $T=L$ for a grid, the expected number of successes is at most $CD'\ell^2/T$. A binary split increases $D'$ by at most $2s$. The initial expansion and final Haar expansion have nonincreasing count with the stated charges. Thus the conditional count multiplier is at most $1+Cs\ell^2/T$ and the mean log price at most $CD's^4\ell^3/T$.

Over $\lceil N/L\rceil$ folds per axis and four grid cuts, the mean count is at most $CkR\exp(Cs\ell^2/L)\le C'kR$ for $k$ ordinary or intact factors. The mean scalar log price is at most $CkR s^4\ell^3/L\le Ck/\ell^2$. The path argument charges bounded cost per crossing occurrence and preserves or decreases mean length. The mean fragment count is at most $p+C\Lambda/L$ for $p$ transports of total length $\Lambda$, including repeated traversals. Thus the active cell cost uses at most $C(B_0 kR+p+\Lambda/L)$ cells in mean. The scalar part is $o(k)$ for $k>0$ since $R s^4\beta^{-20}\to0$.

For an axis with slab lengths $b$, all $L$ except at most one in $(L,2L)$, trace Hölder has powers $b/N$. Use even $n_b=2\lfloor N/(2b)\rfloor$ in the Schatten norm bound. These are **unnormalized** integrals with terminal powers $1/n_b$. Then $N-2b<b n_b\le N$, the sum of powers per axis is at most $1+C L/N$ and the long slab has power at most $C L/N$. Multiplication of each retained row count by $n_b$ cancels the reciprocal power. The regular side $N'=2L\lfloor N/(2L)\rfloor$ has unchanged $\beta,u$ in the enlarged compact coupling range, with an even number of $L$-cells. Only here is the regular result needed. All long arrays together cost at most $CN^3L\ell$ by the bound $9^{6V}$ on the undivided fermionic coefficients and $O(V)$ majorant slots. The regular partition change costs the same by the surface estimate and the $O(\ell)$ density bound.

The surface cost applies only if the preliminary word survives. A fold at odd period has one shared site slice and one crossing mirror, with the same fair choice and footprint inclusion. The arc estimate with length $L$ and path coverings by at most $1+\Lambda_j/L$ cubes for each path of length $\Lambda_j$ bounds the survival probability by $C(k+h+p+\Lambda/L)L^4/N^4$. Thus the averaged surface log error is at most

$$
 C(k+h+p+\Lambda/L)\frac{L^5\ell}{N}
 =o(1)(k+h+p+\Lambda/L).
$$

Combining the row, path and scalar prices yields (2) for every fixed $\epsilon>0$. No pure exceptional-list bound at an irregular period was used.

## 6. Fixed thresholds in the sparse application

In the sparse input choose the fixed $\sigma,A$, the exponents $a=40A$, $D_{\rm cut}=100(a+100)$ and the form coefficient $\lambda=\sigma/(2000b_0)$ with $b_0=7^4$. Fix the selected overlap and explicit site multiplicity including the reflection allowance. Choose $A_0$ for the enlarged chart moment and $T$ for the individual face test. These choices precede the final $K_0,K_1$.

The extra bound $\beta u^2s^4\ge K_1\ell$ gives $s^4\ge K_1\ell/C_*$ and both binomial parameters of the rectangle tests are at least $K_1\ell\min(\lambda^2,A_0/C_*)$. Choose $K_1$ so this exceeds $100(D_{\rm cut}+1)\ell$. The tails $\exp(-h l_Y/100)$ at levels $h=1,2$ retain the same small and large values. For $i$ rectangle exceptions of one type the positive log error divided by $i\beta u^2s^4$ is at most

$$
 \frac{C}{K_1\ell}+\frac{C}{K_0}.
$$

It suffices to make both terms at most $c\min(\lambda^2,A_0/C_*)/4$ and then require
$cK_1\min(\lambda^2,A_0/C_*)/2\ge12D_{\rm cut}$. The larger $K_0$ can now depend also on these fixed sparse inputs. The face moment is unchanged. A type has at least one third of the list, giving the joint bound $\beta^{-4D_{\rm cut}j}$ for $j$ occurrences. Here $32s\mid H$ eventually for every permitted dyadic $s$. This argument requires no divergence of either threshold ratio.

The sparse mesh has $R$ bounded above and below by fixed positive multiples of $\ell/u$, $S=\lceil A\log\beta/|\log(1+m)|\rceil$ and $w=\lceil1/u\rceil$. Consequently

$$
 s\to\infty,\quad
 \frac{s^4}{\beta u}\le\beta^{-7/8+5/9},\quad
 s^5\sqrt{\ell/\beta}\le\beta^{-11/32}\sqrt\ell,\quad
 s/R\to0,\qquad
 C(w^4+(S+1)^4)\le C'\beta^{20/9}\ell^4\le\beta^3 .
$$

Thus the small-tree form, corner charges, global shift bound $u/512$, tilted estimate and both truncation prices of sparse penalty §§4–6 retain their hypotheses. The list majorants use the same radius-$4R$ parents for selected factors and bounded multiplicity of explicit potentials. The first expansions still fit by $2R+S+2w+1+\lceil C_0s\rceil+2<4R$ eventually. An ordinary high-shift inverse block with local endpoint multipliers admits an empty list and at most $C w^4$ diagonal terms. Each additional divided scalar counts once in (2) at $\min(\epsilon,\log2)$, giving precisely the price $\prod_{i\ {\rm additional\ scalars}}(2b_i)$ after restoring the sparse prices $b_i$. The original signed density is unchanged.

The length condition in (7) matters for the integrated application. Its two bounds imply

$$
 L\ge c\ell^7/(\beta u^3),\qquad
 \rho L^4/\beta\ge c\ell^{28}\beta^{-6-1/2000}u^{-11}.
$$

For pure powers $u=\beta^{-\alpha}$ the integrated sparse window therefore requires $1/2\le\alpha<12001/22000$, subject to $\beta u^2\le C_*$. Conversely in this window one can round $(K_1\ell/(\beta u^2))^{1/4}$ upward to dyadic $s$ and $R s^4\ell^5$ upward to a multiple of $L_a$. The strict exponent margins absorb both roundings and logarithms. This extra restriction belongs only to the application with (7).

## Submitted checker

I ran this shell block from the repository root with Python 3.13.2. All 17,987 checks passed. The pinned manuscript passed strict KaTeX parsing of 14 displays and 133 inline expressions.

```sh
rev=b9f68bb59aea0d4fb7a985ed37963a4fff49c24f
sub=n1/research/november_majorana_transfer_20261201
git show -s --format='%H %T %P' "$rev" "$rev^" "$rev~9"
git diff-tree --no-commit-id --name-status -r "$rev" | tr '\t' ' '
for f in wilson_curvature_transfer_dec16.md check_wilson_curvature_transfer_dec16.py
do
    git rev-parse "${rev}:$sub/$f"
    git show "${rev}:$sub/$f" | shasum -a 256
done
git show "${rev}:$sub/check_wilson_curvature_transfer_dec16.py" | python3 -I -B -
```

```text
b9f68bb59aea0d4fb7a985ed37963a4fff49c24f 59e29d977f7dd6a836903dedb3cbdbc9d35c5b1b 44ccc18eed07ed97dfae7d4920d5bfcf76100526
44ccc18eed07ed97dfae7d4920d5bfcf76100526 bf7f47d5f54fdbd684c2ff51c61b50cf87cf1238 990fae6c609b0439a9e66ec1758216051ed80b04
663477021a165941173251130af3282fbbb93757 30497a304a520c2f676bada9f954cf9141f4586e 8609bef29759ff6a5b72832e53b27aed12bca160 04f26cc20568aaee6af159ef6d389354aa34087f
A n1/research/november_majorana_transfer_20261201/check_wilson_curvature_transfer_dec16.py
A n1/research/november_majorana_transfer_20261201/wilson_curvature_transfer_dec16.md
0c2f0a95bdbad4add0bd7bc2590b94cad53e838c
291866e877795414ada61850e89ddab25ad7b99fe552d7d57bf1c90c5cf5977c  -
e3410c70af74123e31ac11ebd5c976f78d86447b
dbd0db85239a15ee20d4df4922818e6eb96479085d42f5f7d4caadaea272f05c  -
{'subdivide': 9, 'all labels': 682, 'distinct labels': 9, 'fourth': 432, 'expand once': 108, 'holder': 8748, 'witness': 90, 'markov': 90, 'height': 1001, 'length': 1001, 'subcell': 1001, 'small rectangle': 1001, 'wall': 1001, 'meshes': 1001, 'fixed conditions': 1001, 'admissible volume example': 811, 'short fold': 1}
17987 exact checks passed
```

## Independent diagnostic

I ran this block under `python3 -I -B -` with Python 3.13.2 and SymPy 1.14.0. It imports no submitted code. All 22,706 checks passed.

The folded circle uses doubled coordinates for sites and bond midpoints. The tests enumerate both parities, unhit interval copies, overlap with repeated labels, the image arc and the irregular slab powers. For the probability change the examples are six-coordinate real skew matrices with a fixed rational orthogonal congruence. I enumerate all even complementary coordinate minors, including nonvanishing minors on a singular field. The five-point law has both signs and a separate strictly positive reference multiplier. Two test occurrences have identical values. The final tests check the fixed-threshold inequalities and the power boundary of (7). These finite examples test the algebra. The required large-volume estimates are in §§1–6.

```python
from collections import Counter
from fractions import Fraction as F
from itertools import product, combinations
from math import prod
import sympy as sp

checks = Counter()
def test(key, ok):
    assert ok, key
    checks[key] += 1

# Orient the retained half by its first point on the doubled circle.
def image(point, start, N):
    d = (point-start) % (2*N)
    return (start+min(d, 2*N-d)) % (2*N)

for N in (17, 18, 27, 32):
    starts = [(2*i+1+b*N) % (2*N) for i in range(N) for b in (0, 1)]
    test("mirror parity", all((a % 2 or N % 2) for a in starts))
    for radius in range(1, 4):
        width = 2*radius
        marks = [set((2*i+j) % (2*N) for j in range(-width, width+1))
                 for i in range(N)] + [set(range(0, 2*width+1))]
        before = Counter(x for mark in marks for x in mark)
        retained = 0
        for a in starts:
            mirror = {a, (a+N) % (2*N)}
            copies = Counter()
            for mark in marks:
                if mark & mirror:
                    continue
                alive = {x for x in range(2*N) if image(x, a, N) in mark}
                test("doubled or lost", len(alive) in (0, 2*len(mark)))
                copies.update(alive)
                retained += int(bool(alive))*2
            test("overlap", max(copies.values(), default=0) <= max(before.values()))
        test("first hit", len(marks)*(1-F(4*radius+4, N)) <=
             F(retained, len(starts)) <= len(marks))
    for left in (0, 1):
        for d in range(0, N+1):
            arc = range(left, left+d+1)
            nxt = []
            for a in starts:
                ds = [min((p-a) % (2*N), (a-p) % (2*N)) for p in arc]
                test("connected", len(set(ds)) == max(ds)-min(ds)+1)
                nxt.append(F(max(ds)-min(ds), 2))
            length = F(d, 2)
            test("shortening", sum(nxt)/len(nxt) <=
                 length-max(0, length-8)**2/(16*N))
            for r in (0, 1, 2):
                hits = sum(any((x+2*i) % (2*N) <= 4*r for x in arc) for i in range(N))
                test("arc window", hits <= length+2*r+1)

for L in range(2, 13):
    for N in range(8*L, 11*L):
        lengths = [L]*(N//L-1)+[L+N % L]
        powers = [2*(N//(2*b)) for b in lengths]
        test("rounding", all(p*b <= N < (p+2)*b and p % 2 == 0
                             for b, p in zip(lengths, powers)))
        test("volume", sum(F(b, N) for b in lengths) == 1)
        b = sum(F(1, p) for p in powers)
        c = sum(F(1, p) for size, p in zip(lengths, powers) if size == L)
        test("slab weights", c <= b <= 1+F(8*L, N) and b**4-c**4 <= 32*F(L, N))
        rows = [i % 5 for i in range(len(lengths))]
        test("row weights", sum(F(p*h, p) for p, h in zip(powers, rows)) == sum(rows))

def pf(A):
    if A.rows == 0:
        return sp.Integer(1)
    answer = 0
    for j in range(1, A.rows):
        rest = [i for i in range(1, A.rows) if i != j]
        answer += (-1)**(j+1)*A[0, j]*pf(A.extract(rest, rest))
    return answer

J = sp.Matrix([[0, 1], [-1, 0]])
O = sp.eye(6)
for i, j in ((0, 3), (2, 5), (1, 4), (0, 2)):
    G = sp.eye(6)
    G[i, i] = G[j, j] = sp.Rational(3, 5)
    G[i, j], G[j, i] = sp.Rational(4, 5), -sp.Rational(4, 5)
    O = O*G
test("orthogonal", O.T*O == sp.eye(6) and O.det() == 1)
sigma = [(3, 2, 1), (1, 1, 2), (0, 2, 1), (-1, 1, 2),
         (1, 1, sp.Rational(1, 20))]
matrices = [O*sp.diag(*(x*J for x in row))*O.T for row in sigma]
beta = 8
clip = [prod(max(abs(x), sp.Rational(1, beta)) for x in row) for row in sigma]
signed = [pf(A) for A in matrices]
test("orientation", signed == [prod(row) for row in sigma])
weight, positive, fail = [2, 5, 1, 2, 3], [4, 3, 2, 1, 5], [0, 0, 1, 1, 1]
Z = sum(w*x for w, x in zip(weight, signed))
Zplus = sum(w*x for w, x in zip(weight, positive))
test("signed total", 0 < Z < sum(w*abs(x) for w, x in zip(weight, signed)))
Q = [0, 1, F(1, 3), F(2, 7), F(4, 5)]
U = [(1+2*q)**2*(1+2*q*q) for q in Q]
prob = [sp.Rational(w*x, Zplus) for w, x in zip(weight, positive)]
X = [Zplus*c/(Z*p) for c, p in zip(clip, positive)]
def mean(seq):
    return sum(w*x for w, x in zip(prob, seq))
test("normalized", mean([1]*len(prob)) == 1)
test("linearized", mean([u**4 for u in U]) <=
     mean([(1+15*2**4*q)**2*(1+15*2**4*q*q) for q in Q]))
live = 0
for h in (0, 2, 4, 6):
    for cols in combinations(range(6), 6-h):
        minors = [pf(A.extract(cols, cols)) for A in matrices]
        live += int(minors[2] != 0)
        for m, c, sign, bad in zip(minors, clip, signed, fail):
            test("zero-safe", abs(m) <= c*beta**(h//2))
            if not bad:
                test("pass compression", abs(m) <= sign)
        for phases in product((-1, 1), repeat=3):
            field = [0, 0]+[a*b for a, b in zip(phases, U[2:])]
            value = sum(w*m*f for w, m, f in zip(weight, minors, field))/Z
            rate = mean([m*f*Zplus/(p*Z) for m, f, p in zip(minors, field, positive)])
            test("change of law", value == rate)
            test("failure estimate", value**4 <= beta**(2*h)*mean([x**2 for x in X])**2
                 *mean([u**4 for u in U])*mean(fail))
test("saturated zero", live > 0 and signed[2] == 0)
alpha = F(12001, 22000)
test("mass boundary", 11*alpha == 6+F(1, 2000))
for m in (F(1, 2), F(109, 200), alpha-F(1, 220000),
          alpha, alpha+F(1, 220000), F(5, 9)):
    cell = (2+m+F(1, 2000))/4
    test("sparse window", (3*m-1 < cell) == (m < alpha))
    test("wall and form", 3*m/2 < 1 and 4*m < 3 and m < F(7, 8))
    test("subdivision", m/2 < F(1, 3) < cell < 1)
    test("height", 2*m-1 <= F(1, 9) < F(1, 8))
for s in (F(0), F(1, 36), F(1, 32)):
    test("short prices", 5*s < F(1, 5) and F(4, 5) < F(221, 220))
    test("dyadic", s < F(1, 9) and 4*s-1 < -F(5, 9))
for loss, C, a in product((F(1, 5), F(1, 1109)), (3, 51), (1, 10**8)):
    D = 100*(a+100)
    K0 = max(64*C/loss, 4*C/loss)
    K1 = max(4*C/loss, 100*(D+1)/loss)
    test("fixed witness", 32*C/K0 <= loss/2)
    test("fixed first moment", loss-C/K0-C/K1 >= loss/2)
    test("per occurrence", K1*loss/2 >= 12*D and 4*a-F(D, 2)+3 < -40)
test("cell scales", F(4, 3)-F(221, 220) < 1 <
     2+F(5, 9)+F(1, 2000)-F(221, 220))
print(dict(checks))
print(sum(checks.values()), "independent checks passed")
```

```text
{'mirror parity': 4, 'doubled or lost': 9780, 'overlap': 564, 'first hit': 12, 'connected': 9840, 'shortening': 196, 'arc window': 588, 'rounding': 231, 'volume': 231, 'slab weights': 231, 'row weights': 231, 'orthogonal': 1, 'orientation': 1, 'signed total': 1, 'normalized': 1, 'linearized': 1, 'zero-safe': 160, 'pass compression': 64, 'change of law': 256, 'failure estimate': 256, 'saturated zero': 1, 'mass boundary': 1, 'sparse window': 6, 'wall and form': 6, 'subdivision': 6, 'height': 6, 'short prices': 3, 'dyadic': 3, 'fixed witness': 8, 'fixed first moment': 8, 'per occurrence': 8, 'cell scales': 1}
22706 independent checks passed
```

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI reviewer under Li Botao, 16 December 2026, UTC.
