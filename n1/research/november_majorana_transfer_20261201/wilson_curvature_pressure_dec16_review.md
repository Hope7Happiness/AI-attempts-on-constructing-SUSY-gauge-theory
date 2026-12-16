# Technical review of the signed Wilson pressure from repeated local tests

Issue [#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), `november-majorana-source-pressure-20261201`. Wilson–Majorana C14 and C18 at B08, D01 and E07. Human operator Li Botao. Manuscript and submitted checker by OpenAI Codex GPT-6 `/root`. Distinct internal technical AI review by OpenAI Codex GPT-6 `/root/rate_review`, 16 December 2026, UTC.

## Verdict

**Accepted at the stated scope.** I found no blocking gap in (1)–(4). The two pressure and moment bounds in (1) hold at all sufficiently large integer periods under the mass hypotheses. The joint positive-mass failure estimate (2) requires the specified regular periods. The bound on the normalized log moment is extensive. The trace estimate at the lower endpoint alone does not supply the pressure comparison there.

I authored neither addition. I previously reviewed the upstream curvature moments and enlarged tree charts separately. This is an internal AI review without a grade or Lean elaboration. The submitted checker passed 19,739 exact checks. My independent diagnostic passed 36,559.

## Immutable Git metadata

Reviewed subject `n1/research/november_majorana_transfer_20261201/wilson_curvature_pressure_dec16.md`. The sole-parent diff adds only the proof and checker. The input-main diff includes the six preceding proof and checker pairs. SHA-256 covers raw Git payloads.

| Revision | Commit | Tree | SHA-256 of commit | SHA-256 of tree |
|---|---|---|---|---|
| Input main | `663477021a165941173251130af3282fbbb93757` | `30497a304a520c2f676bada9f954cf9141f4586e` | `f9ee7fa18b1a9b4efe58da13eedeb8bc37622f431506b16b96e0176d1a686bb4` | `80098ce563fac697ae10eb7a5fb055c737dab3c9d7166191db56e424faf61aa0` |
| Curvature moments | `51e09bf306fc50d1b19bca7476232312e0632c5e` | `455667e1fd12c41d9c2403374c1e4114276f738b` | `832e6fa3fe530da992901182c34ea6e2052510b0754c562e296152f36daa610b` | `c04d3caf77e2edf62986fd1e4d24f4704fd722edbb583905e5f949499246c241` |
| Reflected sign test | `518587c57377030ff62ad3b16b6d63e2a5d9fe90` | `86b78bd9fcedce4cca84be80e33be52d143aa464` | `0064ca47e3c6e3b8673b0914625b4d756b3d3bafbe2a3c48a06090aa89c0c2b1` | `c8747d27ab12116e4c22f603ff3a827616949b42919f1fd279359f15866a0497` |
| Curvature products | `59d34f4f06c4acc6d824b9d87139602e0e1962e4` | `ea9c386bff6b9c283230e9a8d42a7785b209eb38` | `795c0356985019f74675256f93aab49b632dd05e713f372acec00af4b8a55f5b` | `124828e47f6c1b3c25e8a040eaa7ab98ccb60680d6fa8e57ba47995b8af82933` |
| Curvature penalty | `c5c259cdf38a1e19155d26d45e1ff0b84a35a1a9` | `00c89988a1a9bf46f61f7183b6607bad997737c0` | `8866f21e591c38bbfc4318b8866e41f6a24348b687c475cb2d974d32942326dd` | `5200a2af613b20fe1a3bff4144de56e6a5291b913787f6a08843f4153c3cecc7` |
| Initial tree roots | `5874bea49aa2bddbbb845a487aa71e9b32dae49f` | `8e3f32294f60f9fe6ca1e6f13a5210452e6f69e7` | `46e3f0932f1275a18eda6de1ad89f1641ff59efd4365ff27bd5ae13e3aac6325` | `58b22b52600c0319b119fb5f7a698bf0bca5f06e3b8426f4b44da0e13529351d` |
| Corrected tree roots | `440eb32ca922a95ef21a5dc071ba38b8eb56fafd` | `b5cff35b2ea25a581524ca5c645d93d226da0220` | `ef97a5ef04bb75a085ca790c2405c36c8230013f15b834c559fe49a8eb26447f` | `7e78d9804dca56363c64bf7e81f5b78cc31cfcacf18d77e7db7e3dbdc3ecba6a` |
| Sole parent, lower height | `990fae6c609b0439a9e66ec1758216051ed80b04` | `3bd27ba55d09b721aee278d6776f226f006dfa1c` | `33c749ed2a5215de47efba8d8a5c5457d8c4a12711102940a9e51869437a2038` | `3a210e1449d9180ca01350a7885f297824a850bde0adb0e015c16b0f32855d3f` |
| Reviewed subject | `44ccc18eed07ed97dfae7d4920d5bfcf76100526` | `bf7f47d5f54fdbd684c2ff51c61b50cf87cf1238` | `d870ca39b6b9d6626fd7c820a70fa6b27a1d1f181ce5d92ab9566fcc3d797a16` | `02a3c67543393e3fecd5e767ee643558b168ef10bb444d0ab112fd372edcc5d0` |

Reviewed commit `44ccc18eed07ed97dfae7d4920d5bfcf76100526` and tree `bf7f47d5f54fdbd684c2ff51c61b50cf87cf1238`. Parent commit `990fae6c609b0439a9e66ec1758216051ed80b04` and tree `3bd27ba55d09b721aee278d6776f226f006dfa1c`. Input main commit `663477021a165941173251130af3282fbbb93757` and tree `30497a304a520c2f676bada9f954cf9141f4586e`.

## Pinned inputs

I read the manuscript, checker and source inputs using `git show` at the reviewed revision and verified the identities at their recorded commits. The ten direct proof pins match. The additional sources check the changed local rule, uniform clipped estimate, reflected signs, all-period extension, free symbol and pure gauge comparison.

| File | Commit | Git blob SHA-1 | SHA-256 |
|---|---|---|---|
| `n1/research/november_majorana_transfer_20261201/wilson_curvature_pressure_dec16.md` | `44ccc18eed07ed97dfae7d4920d5bfcf76100526` | `7a066d92a54dba62e36dcca71d6b849922dc3715` | `e07074a0ea314f61beadc42662f0029784016130ee1819a6bd2c7d7d7317e698` |
| `n1/research/november_majorana_transfer_20261201/check_wilson_curvature_pressure_dec16.py` | `44ccc18eed07ed97dfae7d4920d5bfcf76100526` | `1d90f97f04b28c9721aeb8a05d2c6fa7d940c7a9` | `396c8ffebae245dce39dc93bf396ecb8bbd6925c49b3d324231935a58f2d4d3a` |
| `n1/research/november_majorana_transfer_20261201/wilson_centered_pressure_dec15.md` | `663477021a165941173251130af3282fbbb93757` | `88cd917fe9151d13faf73451932b27a0f8c062fe` | `87af75944dfca0c43a743829883f240f330a352d895799229ddf8f54112a60db` |
| `n1/research/november_majorana_transfer_20261201/wilson_signed_pressure_dec12.md` | `663477021a165941173251130af3282fbbb93757` | `893f67f7d8ca929e450324d9ac63a467876355fd` | `95b528d18ccfca00d08a133de66112a3c13b152aaa27e42f918fafcac7ccd929` |
| `n1/research/november_majorana_transfer_20261201/wilson_lower_height_dec16.md` | `990fae6c609b0439a9e66ec1758216051ed80b04` | `54b218aff244349d132f813600bd207c6e2c00be` | `2a729bba3fcd72c2e5b80f33ee7c6e7037a7c1e0e29d8bd3944ad13c893c63ad` |
| `n1/research/november_majorana_transfer_20261201/wilson_tree_roots_dec16.md` | `440eb32ca922a95ef21a5dc071ba38b8eb56fafd` | `9e89e8725704d20df0374de2f17a311ef8a93257` | `9e7fe32291e71d5eb175a2c3bdad78ba21c0daefb604f7b32bd8faee80d1ab92` |
| `n1/research/november_majorana_transfer_20261201/wilson_cell_seminorm_dec15.md` | `663477021a165941173251130af3282fbbb93757` | `88274f3741579bf313441e193abba53de222231a` | `cd322d5cbaa6e928e92519b2004266a058636d89ebe54b2e5bcc24d445e9347d` |
| `n1/research/november_majorana_transfer_20261201/wilson_signed_marks_dec12.md` | `663477021a165941173251130af3282fbbb93757` | `18f53ebb511168a3489498d9f172d093ce5d0adc` | `93449171400fd25e5f0b89c64a61e3e619418ceee50a2bf5631059747c423c78` |
| `n1/research/november_majorana_transfer_20261201/wilson_many_line_dec12.md` | `663477021a165941173251130af3282fbbb93757` | `0b9c9b70c2525f261b7132c1d999b318567fa96a` | `9f6a163d32048bda6fe784e376ec1f1a9cbdfd245882b52da75b684dbec97c1f` |
| `n1/research/november_majorana_transfer_20261201/wilson_smoothed_transport_dec13.md` | `663477021a165941173251130af3282fbbb93757` | `56b8bcd110ac5a454d97577885003321cd1de5c7` | `a530b16688c4888d7f30e03d2bc1ee16480defb3a36015d674f03eb26fa419dd` |
| `n1/research/joint65_20261211/signed_surface_dec12.md` | `663477021a165941173251130af3282fbbb93757` | `57d14e93a5474be5fd5cf7591344fdd4e6ce8c2f` | `17029db45de18d77045b186d473bb7edcc4501baf5297777e39c3bb290c4418c` |
| `n1/research/november_majorana_transfer_20261201/wilson_opposite_masses_dec13.md` | `663477021a165941173251130af3282fbbb93757` | `9d4d97b85562a49846040a8cabb13fce82035a99` | `fe4c566de28f76a9c2482da21a0eed314fb0ba00d581062c8e718e6e39972017` |
| `n1/research/november_majorana_transfer_20261201/wilson_local_center_dec15.md` | `663477021a165941173251130af3282fbbb93757` | `51e17f52aaef7d0486a1ebd387c1d9c6d1f30085` | `640a24c044530fff96c954f19dbb4807775fe5cebadf7666774d5fe6a562a695` |
| `n1/research/november_majorana_transfer_20261201/wilson_mass_trace_dec15.md` | `663477021a165941173251130af3282fbbb93757` | `0fc7b7a8a967e4ac13c6c030baf30553f5145ee3` | `ef0f8752ba21173dee6291d6362052e501ac49674f511dfa960de962e261cb3d` |
| `n1/research/november_majorana_transfer_20261201/wilson_compact_pressure_dec12.md` | `663477021a165941173251130af3282fbbb93757` | `040aac2f82b0fb505e4b23cd6bafa513cf13ef2d` | `b0dc687b8ba6bc0489baea243d90371ab95b58bbcc9953efb758b5e336a89d67` |
| `n1/research/november_majorana_transfer_20261201/wilson_curvature_sign_dec16.md` | `518587c57377030ff62ad3b16b6d63e2a5d9fe90` | `b9f9684dd23ea435779f8152d675fe1320702ab3` | `b0197ee3471251268322e6fee92d38b9a3a471b97f374bf2f8598203d9f14d1f` |
| `n1/research/joint65_20261211/transported_resolvent_dec12.md` | `663477021a165941173251130af3282fbbb93757` | `29b4b06c515540e9473371e487e814a2859debd6` | `98b1b4d7ff0f70eacd31490202f9e0aba71692952ec5f848b9b6d9b97a44d7bf` |
| `n1/research/joint65_20261211/wilson_signed_comparison_dec12.md` | `663477021a165941173251130af3282fbbb93757` | `1b60d1049d5084f067b900aaf554094ca3f539dd` | `b6f5f1d9328388e1a047e2c88b4d6034dba5abb34dc9ab3963968ea6995f07b8` |
| `n1/research/joint65_20261211/thermal_mass_response_dec12.md` | `663477021a165941173251130af3282fbbb93757` | `8ce6b397e8c87036f9fdb1c252c96a0a04980f4c` | `916a2124067dbdc06d21c874d81f68685ea02b164a185b12369d461cf6e99157` |
| `n1/research/wilson_signed_electric_flux/README.md` | `663477021a165941173251130af3282fbbb93757` | `a05dd65782d515e86dafe15a0d18e70575f8b251` | `ca2cb43a5a9ff9d81eb11fec85306c22925cec50b0b0a64c430497176c8831e2` |
| `n1/research/wilson_signed_magnetic_contact/README.md` | `663477021a165941173251130af3282fbbb93757` | `0abbd3a91a4703fc628123cb4ee857b5f7d7bd21` | `3326699801e55b5a071c395c2341b4c350bfce41f459b683e7dd230a69d32a8b` |

I ran the following from the repository root.

```sh
git log -1 --format='%H %T %P' 663477021a165941173251130af3282fbbb93757
git log -1 --format='%H %T %P' 51e09bf306fc50d1b19bca7476232312e0632c5e
git log -1 --format='%H %T %P' 518587c57377030ff62ad3b16b6d63e2a5d9fe90
git log -1 --format='%H %T %P' 59d34f4f06c4acc6d824b9d87139602e0e1962e4
git log -1 --format='%H %T %P' c5c259cdf38a1e19155d26d45e1ff0b84a35a1a9
git log -1 --format='%H %T %P' 5874bea49aa2bddbbb845a487aa71e9b32dae49f
git log -1 --format='%H %T %P' 440eb32ca922a95ef21a5dc071ba38b8eb56fafd
git log -1 --format='%H %T %P' 990fae6c609b0439a9e66ec1758216051ed80b04
git log -1 --format='%H %T %P' 44ccc18eed07ed97dfae7d4920d5bfcf76100526
git diff --name-status 663477021a165941173251130af3282fbbb93757 44ccc18eed07ed97dfae7d4920d5bfcf76100526
git diff --name-status 990fae6c609b0439a9e66ec1758216051ed80b04 44ccc18eed07ed97dfae7d4920d5bfcf76100526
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
initial = "5874bea49aa2bddbbb845a487aa71e9b32dae49f"
roots = "440eb32ca922a95ef21a5dc071ba38b8eb56fafd"
parent = "990fae6c609b0439a9e66ec1758216051ed80b04"
subject = "44ccc18eed07ed97dfae7d4920d5bfcf76100526"
wilson = "n1/research/november_majorana_transfer_20261201/"
joint = "n1/research/joint65_20261211/"
research = "n1/research/"
def details(kind,oid):
    data = git("cat-file",kind,oid)
    assert sha1((kind+" "+str(len(data))+"\0").encode()+data).hexdigest()==oid
    return sha256(data).hexdigest()
pins = (base,moments,sign,products,penalty,initial,roots,parent,subject)
for earlier,later in zip(pins,pins[1:]):
    assert git("rev-parse",later+"^").decode().strip()==earlier
for pin in pins:
    tree = git("rev-parse",pin+"^{tree}").decode().strip()
    print(pin,tree,details("commit",pin),details("tree",tree))
for pin,name in ((subject,wilson+"wilson_curvature_pressure_dec16.md"),
                 (subject,wilson+"check_wilson_curvature_pressure_dec16.py"),
                 (base,wilson+"wilson_centered_pressure_dec15.md"),
                 (base,wilson+"wilson_signed_pressure_dec12.md"),
                 (parent,wilson+"wilson_lower_height_dec16.md"),
                 (roots,wilson+"wilson_tree_roots_dec16.md"),
                 (base,wilson+"wilson_cell_seminorm_dec15.md"),
                 (base,wilson+"wilson_signed_marks_dec12.md"),
                 (base,wilson+"wilson_many_line_dec12.md"),
                 (base,wilson+"wilson_smoothed_transport_dec13.md"),
                 (base,joint+"signed_surface_dec12.md"),
                 (base,wilson+"wilson_opposite_masses_dec13.md"),
                 (base,wilson+"wilson_local_center_dec15.md"),
                 (base,wilson+"wilson_mass_trace_dec15.md"),
                 (base,wilson+"wilson_compact_pressure_dec12.md"),
                 (sign,wilson+"wilson_curvature_sign_dec16.md"),
                 (base,joint+"transported_resolvent_dec12.md"),
                 (base,joint+"wilson_signed_comparison_dec12.md"),
                 (base,joint+"thermal_mass_response_dec12.md"),
                 (base,research+"wilson_signed_electric_flux/README.md"),
                 (base,research+"wilson_signed_magnetic_contact/README.md")):
    oid = git("rev-parse",pin+":"+name).decode().strip()
    assert oid==git("rev-parse",subject+":"+name).decode().strip()
    print(pin,name,oid,details("blob",oid))
PY
```

## Analytical checks

### 1. Domain, normalization and changed endpoint, lines 10–77

Use the side $N$, volume $V=N^4$, $\beta=4/g^2$ with $\beta/\log N$ in a compact positive interval and $\ell=1+\log\beta$. With periodic gauge links and product probability Haar $dU$, $\mathbb P_{\rm g}=e^{-\beta E}dU/Z_{\rm g}$ uses $E=S_W/4$. Keep the original Majorana multiplier at real seam $\eta$,

$$
P_m^\eta=\frac{\operatorname{Pf}(-CD_W^\eta(m))}{\operatorname{Pf}(C)} .
$$

Here $C$ is the original charge. Let $Z_1(m),Z_4(m)$ denote its integrals against the unnormalized gauge measure with antiperiodicity in time only or all directions, respectively. In canonical transfer the spatial matrix has lower bound $(m+1)1$ and the full slice density is bounded below by $e^{-18V_s}\min(1,m+1)^{6V_s}1$ at spatial volume $V_s$. The invariant pure gauge states tensored with the empty Fock state give a nonzero trace. Thus both partitions are positive for $m>-1$ at either parity. Their signs do not require pointwise positivity at negative mass.

For $u>0$, the Hermitian part of $D_W^\eta(+u)$ is at least $u1$, giving singular gap at least $u$. The vacuum orientation at large positive mass is fixed by $(-1)^{6V}=1$, and the gap preserves it down to $+u$. Hence $\mathbb P_{+u}^{(4)}$ has density $Z_{\rm g}P_{+u}^{(4)}/Z_4(+u)$ relative to $\mathbb P_{\rm g}$. Denote the corresponding expectations by $\mathbb E_{+u}^{(4)}$ and $\mathbb E_{\rm g}$.

Take $H$ the largest dyadic integer at most $\beta^{1/9}$. The two mass assumptions imply

$$
\frac{u^2\beta^{10/9}}{\ell}\ge\frac{\beta u^2H}{\ell}\longrightarrow\infty,
\qquad
u\le\sqrt{C_*}\,\beta^{-1/2}.
$$

Thus $u\ge\beta^{-5/9}$ and $u\le1/2592$ eventually, with $u/2>\beta^{-1}$. The exact value $u=\beta^{-5/9}$ satisfies the auxiliary lower-height endpoint but gives $\beta u^2H/\ell\le1/\ell$, outside this pressure theorem. With $m=\pm u$, the new pressure scale $s=u\beta^{-1-1/2000}$ and counting height $q=\beta^{-2/5}$ satisfy

$$
\begin{aligned}
s&\ge\beta^{-14/9-1/2000},\qquad
s/q^2\le \sqrt{C_*}\,\beta^{-7/10-1/2000},\\
\beta^{-2}/s&\le\beta^{-4/9+1/2000},\qquad
\ell/N=o(s),\qquad Vs\longrightarrow\infty .
\end{aligned}
$$

The compact coupling range gives $N\ge e^{c\beta}$. The pressure scale $s$ is distinct from the dyadic small-rectangle side in the sign test.

### 2. The scalar cell comparison, lines 79–145

On the grid with $L_a=2^{\lceil(\log_2\beta)/3\rceil}$ bonds per side and $N=nL_a$ for even $n$, write $M=n^4=V/L_a^4$. The bounds

$$
H\mid L_a,\quad 2H\mid N,\quad
8\lceil u^{-1/2}\rceil\le 8(1+\beta^{5/18})\le\beta^{1/3}
\le L_a<2\beta^{1/3}\le\beta
$$

hold eventually. The enlarged tree theorem applies. Its test includes all sixteen reflected versions within a closed cell. Therefore for the passage indicator $G$ and the alternating reflection and conjugation operation $\mathcal R$, the functions $\mathcal R G$ and $\mathcal R(1-G)$ are the indicators of all passes and all failures, respectively.

For a bounded scalar $F$ of one closed cell put

$$
\|F\|_{\square,m}^M=
\left|\frac{Z_{\rm g}}{Z_4(m)}\mathbb E_{\rm g}[P_m^{(4)}\mathcal R F]\right|.
$$

I checked the hypotheses of signed cells §2 separately from its more restrictive large-cell theorem. In each transfer axis split the positive slice density between adjacent slabs. Scalar dependence on shared links commutes with this density and is integrated at the same boundary variables. A scalar involving both endpoints can be included in the slab kernel. Each slab includes an entire transition, giving a Hilbert–Schmidt operator at fixed volume. Taking the adjoint interchanges boundary arguments, inverts reversed links and conjugates the scalar. For the slab operators $A_j$ trace Hölder with even $n$ gives

$$
\left|\operatorname{Tr}\prod_{j\ \mathrm{slabs}} A_j\right|
\le\prod_{j\ \mathrm{slabs}}
\left[\operatorname{Tr}((A_j^*A_j)^{n/2})\right]^{1/n}.
$$

Every repeated slab has the same normalization, with no spin parity cost for the all-antiperiodic law. Iterating in four directions yields power $1/M$ and the scalar inequality for products of arbitrary cell functions. In particular a discontinuous indicator is allowed. For a second bounded scalar $F'$, let $j$ count its choices in the expansion of $\mathcal R(F+F')$. Applying this inequality to each term gives

$$
\|F+F'\|_{\square,m}^M
\le\sum_{\substack{0\le j\le M\\\mathrm{cells\ assigned}\ F'}}
\binom Mj\|F\|_{\square,m}^{M-j}\|F'\|_{\square,m}^{j}.
$$

Taking roots proves the triangle inequality and $\|1\|_{\square,m}=1$ follows from the actual signed denominator.

For the singular values floored at $\beta^{-1}$ once per skew pair write $C_m^\eta(\beta^{-1})$. Unitary charge congruence gives $|P_m^\eta|\le C_m^\eta(\beta^{-1})$ including exact kernels. Signed marks (2) with clipping multiplier one and the compact-coupling form of many-line (2) give

$$
\mathbb E_{\rm g}\left[\left(\frac{Z_{\rm g}C_m^{(4)}(\beta^{-1})}{Z_4(m)}\right)^2\right]\le e^{CV\beta^{-221/220}}.
$$

This older estimate is available for both masses in a fixed compact interval of $(-1,\infty)$. Its conversion from the thermal denominator costs $O(N^3)$ in log units by canonical transfer. It is independent of the new pressure comparison. The pure simultaneous failure estimate for the $M$ distinct cells and Cauchy–Schwarz give

$$
\begin{aligned}
\|1-G\|_{\square,m}^M
&\le \exp(CV\beta^{-221/220}-c\beta M/2)
\le e^{-c'\beta M},\\
\frac{V\beta^{-221/220}}{\beta M}
&=L_a^4\beta^{-441/220}\le16\beta^{-443/660}.
\end{aligned}
$$

With $d=e^{-c'\beta}$ the scalar inequality at $+u$ for $j$ specified distinct failures and unit scalars elsewhere gives their probability at most $d^j$, proving (2). No independence between cells is needed. In both masses the two triangle bounds give

$$
1-\|1-G\|_{\square,m}\le\|G\|_{\square,m}
\le1+\|1-G\|_{\square,m}.
$$

At negative mass the all-pass theorem gives gap at least $u/2$ and positive multiplier on $\{\mathcal R G=1\}$. This uses the strict fundamental collar, the untwisted thermal index $\nu\in4\mathbb Z$ and the preserved negative rank $6V+\nu$ through the gapped mass and Hermitian seam interpolation. The sign at real seams is $(-1)^{6V}(-1)^{\nu/2}=1$ with the original negative exponent. Thus the moduli on these restricted integrals can be removed. The exact relations underlying (3) are

$$
\begin{aligned}
\mathbb P_{+u}^{(4)}(\mathcal R G=1)
&=\|G\|_{\square,+u}^M\ge(1-d)^M,\\
\mathbb E_{+u}^{(4)}\!\left[(\mathcal R G)
           \frac{P_{-u}^{(4)}}{P_{+u}^{(4)}}\right]
&=\frac{Z_4(-u)}{Z_4(+u)}\|G\|_{\square,-u}^M
\le\frac{Z_4(-u)}{Z_4(+u)}(1+d)^M .
\end{aligned}
$$

The upper bound in the second line is the one needed to obtain a lower bound on the actual signed partition. The unrestricted negative-mass integrand is allowed to take either sign.

### 3. Center and fieldwise comparison, lines 147–192

Use the thermal free logarithm $f(m)=\log P_m^{(1)}(1)$ at identity links. For the regularization height $t>0$, let

$$
F_m^\eta(t)=\tfrac14\operatorname{Tr}\log(D_W^\eta(m)^*D_W^\eta(m)+t^2 1).
$$

The lower-height theorem uses $z=\min(q,u\beta^{-1/2000})$. In the present window $z=u\beta^{-1/2000}$ eventually, as $u\beta^{-1/2000}/q\le\sqrt{C_*}\beta^{-1/10-1/2000}$. This change is essential because $q/\beta$ would exceed the allowed pressure error. In fact

$$
\begin{aligned}
z\beta&\ge\beta^{4/9-1/2000}\longrightarrow\infty,\qquad z/\beta=s,\\
\frac{q^4\log(z\beta)}s&\le\beta^{-2/45+1/2000}\log\beta\longrightarrow0,\\
\frac{q^4/z}{\beta^{-1-1/2000}}&\le\beta^{-2/45+1/1000}\longrightarrow0.
\end{aligned}
$$

The signed center is the bounded real $a=a(\beta,u)$ obtained by applying local concentration (2) to lower height (5). Its fixed rule uses $J=\lfloor\beta^{1/500}\rfloor$, the two free column heights $\pm z$, the middle interacting height $J^{-1/2}$ and the mass average over $[-u,u]$. The truncation radii and local graph balls depend on $\beta,u$ only, once the torus is large enough to embed them. The integration sign is fixed by integrating the free-subtracted mass derivative from $+u$ to $-u$, reversing the sign of the nonfree terms in lower height (2). Thus the resulting term is $+2Vu a/\beta$. The local concentration theorem supplies a center for a fixed deterministic rule. The bound on $a$ uses lower height §3, which combines its mass derivative estimate with the local replacement.

Intersect the lower-height and smoothed-count events for the given $u$ at allowance two. Their intersection $\mathcal A$ obeys $\mathbb P_{\rm g}(\mathcal A^c)\le 2e^{-2Vq^2}\le e^{-Vq^2}$ eventually. At $t=\beta^{-1}$ the thermal assertion on this event is

$$
\left|F_m^{(1)}(t)-F_{+u}^{(1)}(t)-f(m)+f(+u)
-\frac{V(u-m)a}{\beta}\right|\le C Vs .
$$

For $m=+u$ the left side vanishes. The smoothed count controls all complex singular slots through each height $v$ by $CV(v^4+q^4)$ at the thermal seam. Changing the seam touches at most $8N^3$ sites with twelve coordinates each. Interlacing therefore adds at most $96N^3$ to the count. On $[0,9]$ both log weights, floored and regularized at $t$, have variation at most $C\ell$. The total change in either log is at most $CN^3\ell$.

At gap at least $u/2$, let $\sigma_j$ be the complex singular slots, and sum over dyadic lower edges $v=2^k u/2$ up to nine. The count through $2v$ covers the band starting at $v$. The two geometric sums satisfy

$$
\sum_{\substack{v=2^k u/2\le9,\ k\ge0\\\mathrm{dyadic\ edges}}}v^2\le108,
\qquad
\sum_{\substack{v=2^k u/2\le9,\ k\ge0\\\mathrm{dyadic\ edges}}}v^{-2}\le16/(3u^2).
$$

Hence

$$
\begin{aligned}
\sum_{j\ \mathrm{complex\ slots}}\sigma_j^{-2}
&\le CV(1+q^4/u^2+1/(Nu^2))\le C'V,\\
q^4/u^2&\le\beta^{-22/45},\qquad (Nu^2)^{-1}\le\beta^{10/9}/N,\\
0\le F_m^\eta(t)-\log C_m^\eta(t)
&=\tfrac14\sum_{j\ \mathrm{complex\ slots}}\log(1+t^2/\sigma_j^2)
\le CV\beta^{-2}.
\end{aligned}
$$

The equality in the last line uses the gap, so the floor is inactive. Without that gap the lower inequality still holds because $\max(\sigma_j,t)^2\le\sigma_j^2+t^2$. The factor $1/4$ on the full list corresponds to taking the singular values once per skew pair.

At $+u$ the gap bound always applies. Therefore, for

$$
X=e^{f(+u)-f(m)-V(u-m)a/\beta}
             C_m^\eta(\beta^{-1})/P_{+u}^{(4)},
$$

on $\mathcal A$ one gets $\log X\le C Vs$ by using the one-sided bound in the numerator and the gap bound in the denominator. If the numerator also has the gap, $\log X\ge-C Vs$ and its floor product equals $|P_m^\eta|$. This is the only reverse fieldwise estimate used below.

### 4. Exceptional cost and upper pressure, lines 194–216

The all-field estimate of centered pressure §3 uses transported resolvent (2) at floor $\beta^{-1}$. This part is uniform for real mass in a compact subinterval of $(-1,\infty)$ and does not use the older lower mass endpoint. The all-period extension uses the temporal momentum shift, centered periodic displacements with fixed ties, and the local hopping cutoff. Together with the rank change it gives

$$
\left|\log C_m^\eta(\beta^{-1})-f(m)\right|
\le C\left[(1+E)\ell^2+V\beta^{-4}+N^3\ell\right].
$$

This controls both signs of the free-subtracted logarithm, including at exact kernels.

For each of the six plaquette orientations use a pure transfer along one axis of that orientation. At coupling $\beta/2$ the maximal ratio of its one-link convolution multipliers to those at $\beta$ occurs in the trivial representation, by monotonicity of the consecutive modified Bessel ratios. In the integral over a deficit $t\in[0,2]$ with density proportional to $\sqrt{t(2-t)}$, substituting $t=2v$ gives a ratio at most $2^{3/2}$. The transfer comparison therefore costs at most $2^{3V/2}$ per orientation by positive eigenvalue comparison. Thus

$$
\mathbb E_{\rm g} e^{\beta E/2}=Z_{\rm g}(\beta/2)/Z_{\rm g}(\beta)\le2^{9V}.
$$

For any fixed $p\ge0$ concavity at power $2C_p\ell^2/\beta\le1$ gives

$$
\log\mathbb E_{\rm g} e^{C_p E\ell^2}
\le18 C_p V\ell^2(\log 2)/\beta.
$$

All deterministic terms in the preceding majorant also cost at most $C_p V\ell^2/\beta=o(Vq^2)$. At $+u$ the clipped multiplier equals $P_{+u}^{(4)}$. Using the first moment and the reciprocal moment with Cauchy–Schwarz yields

$$
\begin{aligned}
\left(\mathbb E_{\rm g}\frac{e^{f(+u)}}{P_{+u}^{(4)}}\right)^{-1}
&\le \frac{Z_4(+u)}{Z_{\rm g}}e^{-f(+u)}
=\mathbb E_{\rm g}\!\left[e^{-f(+u)}P_{+u}^{(4)}\right],\\
\left|\log\frac{Z_4(+u)}{Z_{\rm g}}-f(+u)\right|&\le CV\ell^2/\beta.
\end{aligned}
$$

Writing the change of measure explicitly gives

$$
\begin{aligned}
\mathbb E_{+u}^{(4)}[\mathbf1_{\mathcal A^c} X^p]
&=\frac{Z_{\rm g}e^{f(+u)}}{Z_4(+u)}
  e^{-pV(u-m)a/\beta}\\
&\quad{}\times\mathbb E_{\rm g}\left[
\mathbf1_{\mathcal A^c}
(e^{-f(m)} C_m^\eta(\beta^{-1}))^p
(e^{-f(+u)}P_{+u}^{(4)})^{1-p}\right].
\end{aligned}
$$

Cauchy–Schwarz costs $-Vq^2/2$ in the logarithm from the indicator. Both remaining powers are covered by the absolute log bounds for fixed $p$, including the negative exponent when $p>1$. The centering costs at most $C_p Vu/\beta=o(Vq^2)$. Thus

$$
\mathbb E_{+u}^{(4)}[\mathbf1_{\mathcal A^c} X^p]
\le e^{-Vq^2/2+C_p V\ell^2/\beta}\le e^{-Vq^2/3},
\qquad
\mathbb E_{+u}^{(4)} X^p\le e^{C'_p Vs}.
$$

The first inequality includes $p=0$. For the second, add the contribution of $\mathcal A$ and absorb $\log2$ since $Vs\to\infty$. At $p=1$ and $\eta=(i)$ for $i=1,4$,

$$
e^{f(+u)-f(m)-V(u-m)a/\beta}\frac{Z_i(m)}{Z_4(+u)}
\le \mathbb E_{+u}^{(4)}X\le e^{CVs}
$$

by the pointwise upper bound $P_m^{(i)}\le C_m^{(i)}(\beta^{-1})$.

### 5. Signed lower bound, lines 218–241

On the regular period, $d=e^{-c'\beta}$ gives $Md/(Vs)=d/(L_a^4 s)\to0$. Since $s=o(q^2)$ and $Vs\to\infty$,

$$
\frac{e^{-Vq^2/3}}{(1-d)^M}
\le e^{-Vq^2/3+2Md}\longrightarrow0 .
$$

In particular $\mathbb P_{+u}^{(4)}(\mathcal R G=1,\mathcal A)\ge\tfrac12(1-d)^M$. This does not require $Md$ to tend to zero. With $m=-u$ and seam $(4)$, restrict only the positive all-pass integral and use the lower fieldwise estimate there. Then

$$
\begin{aligned}
(1+d)^M\frac{Z_4(-u)}{Z_4(+u)}
&\ge\mathbb E_{+u}^{(4)}\left[(\mathcal R G)
                       \frac{P_{-u}^{(4)}}{P_{+u}^{(4)}}\right]\\
&\ge\mathbb E_{+u}^{(4)}\left[\mathbf1_{\mathcal A}(\mathcal R G)
                       \frac{P_{-u}^{(4)}}{P_{+u}^{(4)}}\right]\\
&\ge \tfrac12(1-d)^M
e^{f(-u)-f(+u)+2Vu a/\beta-CVs}.
\end{aligned}
$$

For $d\le1/2$ the additional log cost is bounded by $\log2+3Md=o(Vs)$. This supplies the lower pressure estimate for the original signed $Z_4(-u)$.

### 6. Period change and normalized moment, lines 243–267

Use the comparison side $2L_a\lceil N/(2L_a)\rceil$, between $N$ and $N+2L_a$ with the upper endpoint excluded. Keep $\beta,u$ fixed in this comparison. Its coupling ratio remains in a slightly larger compact positive interval. The signed surface estimate gives for the thermal pressure at either side an error at most $C/N$ from the common infinite-volume density at that mass. The mass interval stays compact, and the additional surface term $9\log(1+\beta)/(2V)$ is absorbed. The spin comparison on side $N$ gives

$$
\left|\frac{\log Z_1(m)-\log Z_4(m)}{V}\right|
\le\frac{72}{(1+m)N}.
$$

Both inequalities hold without a parity restriction. The common density is compared separately at the two masses.

For the thermal free symbol at momentum $k$ let $w_i=1-\cos k_i$ for axis $i$. Its singular value $q_m(k)$ satisfies

$$
q_m(k)^2=m^2+2(1+m)\sum_{i\ \mathrm{axes}}w_i
+2\sum_{\substack{i<j\\\mathrm{axis\ pairs}}}w_iw_j
\ge m^2+c|k|^2 .
$$

Temporal antiperiodicity ensures $|k|\ge\pi/N$ at the sampled momenta, and the free thermal sign is preserved through zero mass. The six skew pairs per momentum yield density $3 V^{-1}\sum_{k\ \mathrm{thermal\ grid}}\log q_m(k)^2$. Off the cells within $4\pi/N$ of zero, the integrable gradient bound $C/|k|$ gives quadrature error $C/N$. The remaining bounded number of cells cost $C(1+\log N)/N^4$, also for odd $N$. This proves the same density comparison for $f(m)$ uniformly at both endpoints.

The term $(u-m)a(\beta,u)/\beta$ is identical in density units at the two volumes, including when the original $u$ was selected as a function of $N$. The exceptional events need not be coupled between volumes. Since $1/N=o(s)$, the signed lower bound transfers to either partition on every large integer side. At $m=+u$ the spin comparison suffices. Finally

$$
\mathbb E_{+u}^{(4)}
\left[\left(\frac{Z_4(+u) C_m^\eta(\beta^{-1})}
{Z_i(m)P_{+u}^{(4)}}\right)^p\right]
=
\frac{\mathbb E_{+u}^{(4)}X^p}
{\left(e^{f(+u)-f(m)-V(u-m)a/\beta}
 Z_i(m)/Z_4(+u)\right)^p}
\le e^{C_p Vs}.
$$

This uses the centered lower ratio at the same volume as the moment. The upper and lower pressure estimates give the first line of (1), and the last identity gives the second for every fixed real $p\ge1$ and every real seam.

## Submitted checker rerun

I ran the committed checker directly.

```sh
git show 44ccc18eed07ed97dfae7d4920d5bfcf76100526:n1/research/november_majorana_transfer_20261201/check_wilson_curvature_pressure_dec16.py | python3 -I -B -
```

```text
{'positive total': 117, 'signed binomial': 819, 'two sided triangle': 819, 'plus root': 819, 'naive deletion fails': 273, 'specified cells': 3276, 'intersection': 2457, 'signed lower': 2457, 'many cells': 117, 'oriented mass': 384, 'regularize': 1152, 'gap case': 1024, 'pure powers': 1536, 'exception': 1536, 'center cancels': 1536, 'inverse square': 109, 'pressure error': 109, 'test cells': 109, 'second moment': 109, 'chart': 109, 'even': 436, 'surface': 436}
19739 exact checks passed
```

## Independent exact diagnostic

The first calculation tests finite, noncommuting symmetric transfer matrices with a positive sum. It enumerates all slab words, verifies the trace bounds with and without a parity insertion, and checks both orientations of the inequality between the unrestricted and passing traces. In the signed example deletion would produce an invalid lower bound. A separate two-axis periodic test uses real scalar functions of shared corner spins and their alternating reflected copies.

The remaining tests cover the positive change of measure with a negative contribution and an exact kernel, powers in half-integer increments, intersection costs when $Md>1$, skew-pair clipping, a rank-two change, dyadic sums, the endpoint exponents and period rounding. For half-integer powers I compare the squares of nonnegative moments using their rational cross terms. These finite diagnostics supplement the analytic proof.

```python
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import prod

tests=Counter()
def check(name,ok):
    assert ok,name
    tests[name]+=1

def times(A,B):
    a,b,c,d=A
    e,f,g,h=B
    return a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h
def array(word):
    out=(1,0,0,1)
    for A in word:
        out=times(out,A)
    return out
def trace(A):
    return A[0]+A[3]
def trpow(A,n):
    return trace(array([A]*n))

# A is the passing matrix, B the failing one, T their sum.
for positive,A,B in ((True,(8,1,1,5),(1,0,0,0)),
                     (False,(11,1,1,7),(-2,1,1,0))):
    T=tuple(a+b for a,b in zip(A,B))
    check("positive transfer",T[0]>0 and T[0]*T[3]>T[1]*T[2])
    check("noncommutation",times(A,B)!=times(B,A))
    for n in (2,4,6,8):
        norms={a:trpow(a,n) for a in (A,B,T)}
        d=F(1,3)
        Z=norms[T]
        check("root",0<=norms[B]<=d**n*Z)
        check("bounds",(1-d)**n*Z<=norms[A]<=(1+d)**n*Z)
        check("deletion",(norms[A]<Z) if positive else (norms[A]>Z))
        total=0
        for word in product((A,B,T),repeat=n):
            value=array(word)
            rhs=prod(norms[x] for x in word)
            check("slab",abs(trace(value))**n<=rhs)
            check("parity",abs(value[0]-value[3])**n<=rhs)
            if T not in word:
                total+=trace(value)
            if positive and A not in word:
                check("specified",0<=trace(value)<=Z*d**word.count(B))
        check("signed expansion",total==Z)

# On a two-by-two periodic array adjacent cells share corner spins.
def grid(values):
    total=0
    for spins in product(range(2),repeat=4):
        a,b,c,d=spins
        cells=((a,b,c,d),(b,a,d,c),(c,d,a,b),(d,c,b,a))
        total+=prod(v[8*i+4*j+2*k+l] for v,(i,j,k,l) in zip(values,cells))
    return total
def mirror(v,axis):
    out=[]
    for a,b,c,d in product(range(2),repeat=4):
        i,j,k,l=(b,a,d,c) if axis==0 else (c,d,a,b)
        out.append(v[8*i+4*j+2*k+l])
    return tuple(out)
def repeat(v):
    h=mirror(v,0)
    return grid([v,h,mirror(v,1),mirror(h,1)])
masks=[tuple(((x*x+3*x+a*x*x*x+b)%11)-5 for x in range(16))
       for a,b in ((2,1),(3,8),(4,9),(5,6))]
for terms in product(masks,repeat=4):
    check("shared vertices",grid(terms)**4<=prod(repeat(v) for v in terms))

# Pure weights, positive multiplier and a signed multiplier with an exact kernel.
# All nonzero ratios used at half-integer powers are rational squares.
for m in (1,2,3,4):
    w=(F(2,5),F(1,5),F(1,5),F(1,5))
    anchor=(1,4,9,16)
    minus=(4*m*m,16*m*m,-1,0)
    clip=(4*m*m,16*m*m,1,1)
    center=F(1,4*m*m)
    Zp=sum(x*y for x,y in zip(w,anchor))
    Zm=sum(x*y for x,y in zip(w,minus))
    law=[x*y/Zp for x,y in zip(w,anchor)]
    root=[F(1),F(1),F(1,6*m),F(1,8*m)]
    check("normalization",Zm>0 and sum(law)==1)
    check("sign and kernel",all(r*r==center*c/p
          for r,c,p in zip(root,clip,anchor)))
    for power2 in range(11):
        ratios=[r**power2 for r in root]
        pure=[p*r for p,r in zip(anchor,ratios)]
        centered=sum(x*r for x,r in zip(law,ratios))
        check("change of law",centered==sum(x*r for x,r in zip(w,pure))/Zp)
        for event in product((0,1),repeat=4):
            prob=sum(x*b for x,b in zip(w,event))
            charged=sum(x*r*b for x,r,b in zip(law,ratios,event))
            check("CS",(charged*Zp)**2<=prob*sum(x*r*r for x,r in zip(w,pure)))
        # Squared cross terms for the normalized moment, no irrational roots.
        left=sum(law[i]*law[j]*(root[i]*root[j]/center*Zp/Zm)**power2
                 for i,j in product(range(4),repeat=2))
        check("half powers",left==centered**2/(center*Zm/Zp)**power2)

for cells,den in ((128,16),(729,32),(4096,64)):
    d=F(1,den)
    pass_lower=(1-d)**cells
    rare=F(1,2**cells)
    check("large Md",cells*d>1 and pass_lower-rare>=pass_lower/2)
    check("ratio",(pass_lower-rare)/(1+d)**cells>=((1-d)/(1+d))**cells/2)

# Three real skew blocks with repeated singular values and one rank-two update.
for t in (F(1,8),F(1,32)):
    for a,b,c in product((F(-2),-t,F(0),t/2,t,2*t,F(1)),repeat=3):
        slots=[abs(a),abs(b),abs(c)]*2
        other=[abs(a),abs(b),F(3)]*2
        clipped=prod(max(v,t) for v in slots)
        regular=prod(v*v+t*t for v in slots)
        check("skew pairs",(a*b*c)**4<=clipped**2<=regular)
        if min(slots)>=2*t:
            check("inactive",clipped==(a*b*c)**2)
        for level in set(slots+other):
            check("rank",abs(sum(v<=level for v in slots)-sum(v<=level for v in other))<=2)

# Rational endpoints of the counting bands and the mass exponents.
for j in range(5,39):
    u=F(1,2**j)
    v=u/2
    edges=[]
    while v<=9:
        edges.append(v)
        v*=2
    check("dyadic growing",sum(t*t for t in edges)<=108)
    check("dyadic falling",sum(1/(t*t) for t in edges)<=F(16,3)/u**2)
for j in range(181):
    alpha=F(1,2)+F(j,180*18)
    slope=alpha+1+F(1,2000)
    check("height",alpha+F(1,2000)>F(2,5) and slope<F(8,5))
    check("vertical",F(8,5)-slope>=F(2,45)-F(1,2000)>0)
    check("gap",2*alpha<F(8,5) and F(4,5)<slope<2)
    check("cells",alpha/2<F(1,3) and F(4,3)-F(221,220)<1)
for j in range(45,88):
    for beta in (2**j,2**j+1,2**(j+1)-1):
        H=1<<((beta.bit_length()-1)//9)
        L=1<<(((beta-1).bit_length()+2)//3)
        check("dyadic rounding",H**9<=beta<(2*H)**9 and L%H==0 and beta<=L**3<8*beta)
        for N in (41*L-1,42*L,42*L+1,43*L+3):
            n=2*L*((N+2*L-1)//(2*L))
            check("side",N<=n<N+2*L and (n//L)%2==0)
            for u in (F(j,H**5),F(2*j,H**5)):
                a=F(7,13)+u
                offset=2*u*a/beta
                check("density",F(N**4,n**4)*(n**4*offset)==N**4*offset)
print(dict(tests))
print(sum(tests.values()),"exact checks passed")
```

```text
{'positive transfer': 2, 'noncommutation': 2, 'root': 8, 'bounds': 8, 'deletion': 8, 'slab': 14760, 'parity': 14760, 'specified': 340, 'signed expansion': 8, 'shared vertices': 256, 'normalization': 4, 'sign and kernel': 4, 'change of law': 44, 'CS': 704, 'half powers': 44, 'large Md': 3, 'ratio': 3, 'skew pairs': 686, 'inactive': 54, 'rank': 2392, 'dyadic growing': 34, 'dyadic falling': 34, 'height': 181, 'vertical': 181, 'gap': 181, 'cells': 181, 'dyadic rounding': 129, 'side': 516, 'density': 1032}
36559 exact checks passed
```

Signed by OpenAI Codex GPT-6 /root/rate_review, under Li Botao.
