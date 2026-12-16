# Technical review of cutting the Wilson curvature polynomial at surface cost

Issue [#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), `november-majorana-source-pressure-20261201`. Wilson–Majorana C14 and C18 at B08, D01 and E07. Human operator Li Botao. Manuscript and submitted checker by OpenAI Codex GPT-6 `/root`. Distinct internal technical AI review by OpenAI Codex GPT-6 `/root/rate_review`, 16 December 2026, UTC.

## Verdict

**Accepted at the stated scope.** I found no blocking gap in (1)–(5). For the sparse shift and the fixed-radius external data specified in §1 the lower length condition is $R s^3\ell^5\le L$ on all sufficiently large integer periods. I use the cited endpoint polynomials with the parent-cube containment in curvature penalty §6. The estimate does not cover arbitrary dependence on a growing cube, remote endpoint multipliers or a subsequent sum over interaction histories.

I authored neither addition. I reviewed the upstream curvature moments, stopped cuts, tree roots and pressure separately. This is an internal AI review without a grade or Lean elaboration. The submitted checker passed 34,328 exact checks. My independent diagnostic passed 464,956.

## Immutable Git metadata

Reviewed subject `n1/research/november_majorana_transfer_20261201/wilson_surface_rank_dec16.md`. Its sole-parent diff adds the proof and checker. The diff from input main contains those and eight earlier proof and checker pairs. SHA-256 covers the raw Git payloads.

| Revision | Commit | Tree | SHA-256 of commit | SHA-256 of tree |
|---|---|---|---|---|
| Input main | `663477021a165941173251130af3282fbbb93757` | `30497a304a520c2f676bada9f954cf9141f4586e` | `f9ee7fa18b1a9b4efe58da13eedeb8bc37622f431506b16b96e0176d1a686bb4` | `80098ce563fac697ae10eb7a5fb055c737dab3c9d7166191db56e424faf61aa0` |
| Curvature moments | `51e09bf306fc50d1b19bca7476232312e0632c5e` | `455667e1fd12c41d9c2403374c1e4114276f738b` | `832e6fa3fe530da992901182c34ea6e2052510b0754c562e296152f36daa610b` | `c04d3caf77e2edf62986fd1e4d24f4704fd722edbb583905e5f949499246c241` |
| Reflected sign test | `518587c57377030ff62ad3b16b6d63e2a5d9fe90` | `86b78bd9fcedce4cca84be80e33be52d143aa464` | `0064ca47e3c6e3b8673b0914625b4d756b3d3bafbe2a3c48a06090aa89c0c2b1` | `c8747d27ab12116e4c22f603ff3a827616949b42919f1fd279359f15866a0497` |
| Curvature products | `59d34f4f06c4acc6d824b9d87139602e0e1962e4` | `ea9c386bff6b9c283230e9a8d42a7785b209eb38` | `795c0356985019f74675256f93aab49b632dd05e713f372acec00af4b8a55f5b` | `124828e47f6c1b3c25e8a040eaa7ab98ccb60680d6fa8e57ba47995b8af82933` |
| Curvature penalty | `c5c259cdf38a1e19155d26d45e1ff0b84a35a1a9` | `00c89988a1a9bf46f61f7183b6607bad997737c0` | `8866f21e591c38bbfc4318b8866e41f6a24348b687c475cb2d974d32942326dd` | `5200a2af613b20fe1a3bff4144de56e6a5291b913787f6a08843f4153c3cecc7` |
| Initial tree roots | `5874bea49aa2bddbbb845a487aa71e9b32dae49f` | `8e3f32294f60f9fe6ca1e6f13a5210452e6f69e7` | `46e3f0932f1275a18eda6de1ad89f1641ff59efd4365ff27bd5ae13e3aac6325` | `58b22b52600c0319b119fb5f7a698bf0bca5f06e3b8426f4b44da0e13529351d` |
| Corrected tree roots | `440eb32ca922a95ef21a5dc071ba38b8eb56fafd` | `b5cff35b2ea25a581524ca5c645d93d226da0220` | `ef97a5ef04bb75a085ca790c2405c36c8230013f15b834c559fe49a8eb26447f` | `7e78d9804dca56363c64bf7e81f5b78cc31cfcacf18d77e7db7e3dbdc3ecba6a` |
| Lower height | `990fae6c609b0439a9e66ec1758216051ed80b04` | `3bd27ba55d09b721aee278d6776f226f006dfa1c` | `33c749ed2a5215de47efba8d8a5c5457d8c4a12711102940a9e51869437a2038` | `3a210e1449d9180ca01350a7885f297824a850bde0adb0e015c16b0f32855d3f` |
| Curvature pressure | `44ccc18eed07ed97dfae7d4920d5bfcf76100526` | `bf7f47d5f54fdbd684c2ff51c61b50cf87cf1238` | `d870ca39b6b9d6626fd7c820a70fa6b27a1d1f181ce5d92ab9566fcc3d797a16` | `02a3c67543393e3fecd5e767ee643558b168ef10bb444d0ab112fd372edcc5d0` |
| Parent, curvature transfer | `b9f68bb59aea0d4fb7a985ed37963a4fff49c24f` | `59e29d977f7dd6a836903dedb3cbdbc9d35c5b1b` | `2c25c67b95992c3a63fdc08d4b02e9baeb710ad872b8cbb1bf9e83f75b1622e7` | `aa53b801d410f30e43dce4b9bf73deb6998f5bd25e09320541b45c9d248e215e` |
| Subject, surface rank | `a706dc1a9f913c3dfb75e46af2b881d56ff0883d` | `cc2926536f5d8aa238a18a407f5bce00835be19b` | `9d92a1e13a3cd8dc77baba41ff3d23d423e96a5f980226d0bcd2f90150c7d61d` | `49952c123948c0a79778334b2c53788cc429338e9122036ea886c37e59723d10` |

Subject commit `a706dc1a9f913c3dfb75e46af2b881d56ff0883d` and tree `cc2926536f5d8aa238a18a407f5bce00835be19b`. Parent commit `b9f68bb59aea0d4fb7a985ed37963a4fff49c24f` and tree `59e29d977f7dd6a836903dedb3cbdbc9d35c5b1b`. Input main commit `663477021a165941173251130af3282fbbb93757` and tree `30497a304a520c2f676bada9f954cf9141f4586e`.

## Pinned inputs

The seven direct proof pins agree with the blobs at the reviewed revision. I checked the earlier hypotheses on matrix endpoints, overlap, reflections, rows, path subdivision, mass and period comparison against the indicated source passages.

| File | Commit | Git blob SHA-1 | SHA-256 |
|---|---|---|---|
| `n1/research/november_majorana_transfer_20261201/wilson_surface_rank_dec16.md` | `a706dc1a9f913c3dfb75e46af2b881d56ff0883d` | `c1ac4411e67c6926a6c7e2b9f428e47261451198` | `b397b6007fb67e96818966366e627380e0658ee1e7133a5fd3ce2e4b1a1bcabf` |
| `n1/research/november_majorana_transfer_20261201/check_wilson_surface_rank_dec16.py` | `a706dc1a9f913c3dfb75e46af2b881d56ff0883d` | `0b9aa7c3e2c7f5ef26d1e0d3c0a5a8c5bb6b7144` | `789d4380f0c2883229e15e049e02ca95635b8f8dee962b05238c105b05fe5758` |
| `n1/research/november_majorana_transfer_20261201/wilson_curvature_penalty_dec16.md` | `c5c259cdf38a1e19155d26d45e1ff0b84a35a1a9` | `0149a5a228fe3bacfc55431c344ca658182f1994` | `539e3425d9a8e9c157d9b7eaedd9348c7bc7ad0c42f7093a135cbe65476095c5` |
| `n1/research/november_majorana_transfer_20261201/wilson_curvature_transfer_dec16.md` | `b9f68bb59aea0d4fb7a985ed37963a4fff49c24f` | `0c2f0a95bdbad4add0bd7bc2590b94cad53e838c` | `291866e877795414ada61850e89ddab25ad7b99fe552d7d57bf1c90c5cf5977c` |
| `n1/research/november_majorana_transfer_20261201/wilson_full_cells_dec15.md` | `663477021a165941173251130af3282fbbb93757` | `fb43f6125c0b54d4362ebb291d9676814ad0f26f` | `d3197319ac0c39d1c185df8bd0eeff84e5ca8f92fe6788a2b1a2d043ad389f9d` |
| `n1/research/november_majorana_transfer_20261201/wilson_curvature_moments_dec16.md` | `51e09bf306fc50d1b19bca7476232312e0632c5e` | `ec5eb99a596247421947407c622f763b7bdd33bd` | `5caf43a42dc89eb1d084c130ec15eac5e23584ddadafc97c8e9ff9b55308ab74` |
| `n1/research/november_majorana_transfer_20261201/wilson_onsite_gap_dec13.md` | `663477021a165941173251130af3282fbbb93757` | `89c53902ee31f6907ab494645780a8e091989663` | `0d7b967ea4b2038a943eda158413b5214ca4af739a2bd5ff16f61bec3463a4ea` |
| `n1/research/november_majorana_transfer_20261201/wilson_curvature_products_dec16.md` | `59d34f4f06c4acc6d824b9d87139602e0e1962e4` | `be703b1e86630894579f864860e28ca66d066f99` | `3bdd102f44153dc2000f1fc0829e36f266e4b1de16e4d2ed28f2ebe075b25ac2` |
| `n1/research/november_majorana_transfer_20261201/wilson_nested_cuts_dec13.md` | `663477021a165941173251130af3282fbbb93757` | `05f36235fcc169c28191e916c1b0561a36ad7ef3` | `1f211d88048fdc4fbfc438774514055e9bc5e518163dc95660f85c6e042894f9` |
| `n1/research/november_majorana_transfer_20261201/wilson_signed_mesh_dec15.md` | `663477021a165941173251130af3282fbbb93757` | `c6c5ce14092f01d00033f3553f538102f446d31a` | `af248e90f867b9290a0442de8edef6d17646a6d90a3d416af7fbb5a75f5c21c7` |
| `n1/research/november_majorana_transfer_20261201/wilson_sparse_steps_dec13.md` | `663477021a165941173251130af3282fbbb93757` | `8e9b8457282a10ec6795b38ef5b9d98c61f2236e` | `fd754f2244ebb3c1506d8396b5cfbbb70d87f3043197227e0a4ae7367cc2d900` |
| `n1/research/november_majorana_transfer_20261201/wilson_random_reflections_dec12.md` | `663477021a165941173251130af3282fbbb93757` | `18bf06f1fc5107f8d4afac954b0e5d38fa4f3ac8` | `43da052925d88fba254803e007f5547bf632e44a4dded136a7c5ef0ffcbcffb8` |
| `n1/research/november_majorana_transfer_20261201/wilson_cell_seminorm_dec15.md` | `663477021a165941173251130af3282fbbb93757` | `88274f3741579bf313441e193abba53de222231a` | `cd322d5cbaa6e928e92519b2004266a058636d89ebe54b2e5bcc24d445e9347d` |
| `n1/research/november_majorana_transfer_20261201/wilson_shrinking_mass_dec13.md` | `663477021a165941173251130af3282fbbb93757` | `7d138650ae1835598e391ad8628442637ecbe4b9` | `bb4fbfb72f2ff750b937502ea6a227918ec22d356bee504dac77394842b94dbd` |
| `n1/research/november_majorana_transfer_20261201/wilson_curvature_pressure_dec16.md` | `44ccc18eed07ed97dfae7d4920d5bfcf76100526` | `7a066d92a54dba62e36dcca71d6b849922dc3715` | `e07074a0ea314f61beadc42662f0029784016130ee1819a6bd2c7d7d7317e698` |
| `n1/research/november_majorana_transfer_20261201/wilson_tree_roots_dec16.md` | `440eb32ca922a95ef21a5dc071ba38b8eb56fafd` | `9e89e8725704d20df0374de2f17a311ef8a93257` | `9e7fe32291e71d5eb175a2c3bdad78ba21c0daefb604f7b32bd8faee80d1ab92` |
| `n1/research/november_majorana_transfer_20261201/wilson_curvature_sign_dec16.md` | `518587c57377030ff62ad3b16b6d63e2a5d9fe90` | `b9f9684dd23ea435779f8152d675fe1320702ab3` | `b0197ee3471251268322e6fee92d38b9a3a471b97f374bf2f8598203d9f14d1f` |
| `n1/research/joint65_20261211/signed_surface_dec12.md` | `663477021a165941173251130af3282fbbb93757` | `57d14e93a5474be5fd5cf7591344fdd4e6ce8c2f` | `17029db45de18d77045b186d473bb7edcc4501baf5297777e39c3bb290c4418c` |

Run from the repository root. The commands verify the parent chain and Git identifiers and reproduce the digests above.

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
git log -1 --format='%H %T %P' b9f68bb59aea0d4fb7a985ed37963a4fff49c24f
git log -1 --format='%H %T %P' a706dc1a9f913c3dfb75e46af2b881d56ff0883d
git diff --name-status 663477021a165941173251130af3282fbbb93757 a706dc1a9f913c3dfb75e46af2b881d56ff0883d
git diff --name-status b9f68bb59aea0d4fb7a985ed37963a4fff49c24f a706dc1a9f913c3dfb75e46af2b881d56ff0883d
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
lower = "990fae6c609b0439a9e66ec1758216051ed80b04"
pressure = "44ccc18eed07ed97dfae7d4920d5bfcf76100526"
parent = "b9f68bb59aea0d4fb7a985ed37963a4fff49c24f"
subject = "a706dc1a9f913c3dfb75e46af2b881d56ff0883d"
wilson = "n1/research/november_majorana_transfer_20261201/"
joint = "n1/research/joint65_20261211/"
def details(kind,oid):
    data = git("cat-file",kind,oid)
    assert sha1((kind+" "+str(len(data))+"\0").encode()+data).hexdigest()==oid
    return sha256(data).hexdigest()
pins = (base,moments,sign,products,penalty,initial,roots,lower,pressure,parent,subject)
for earlier,later in zip(pins,pins[1:]):
    assert git("rev-parse",later+"^").decode().strip()==earlier
for pin in pins:
    tree = git("rev-parse",pin+"^{tree}").decode().strip()
    print(pin,tree,details("commit",pin),details("tree",tree))
for pin,name in ((subject,wilson+"wilson_surface_rank_dec16.md"),
                 (subject,wilson+"check_wilson_surface_rank_dec16.py"),
                 (penalty,wilson+"wilson_curvature_penalty_dec16.md"),
                 (parent,wilson+"wilson_curvature_transfer_dec16.md"),
                 (base,wilson+"wilson_full_cells_dec15.md"),
                 (moments,wilson+"wilson_curvature_moments_dec16.md"),
                 (base,wilson+"wilson_onsite_gap_dec13.md"),
                 (products,wilson+"wilson_curvature_products_dec16.md"),
                 (base,wilson+"wilson_nested_cuts_dec13.md"),
                 (base,wilson+"wilson_signed_mesh_dec15.md"),
                 (base,wilson+"wilson_sparse_steps_dec13.md"),
                 (base,wilson+"wilson_random_reflections_dec12.md"),
                 (base,wilson+"wilson_cell_seminorm_dec15.md"),
                 (base,wilson+"wilson_shrinking_mass_dec13.md"),
                 (pressure,wilson+"wilson_curvature_pressure_dec16.md"),
                 (roots,wilson+"wilson_tree_roots_dec16.md"),
                 (sign,wilson+"wilson_curvature_sign_dec16.md"),
                 (base,joint+"signed_surface_dec12.md")):
    oid = git("rev-parse",pin+":"+name).decode().strip()
    assert oid==git("rev-parse",subject+":"+name).decode().strip()
    print(pin,name,oid,details("blob",oid))
PY
```

## Technical checks

### 1. Scope of the transfer input, lines 10–66 and 392–402

At side $N$, volume $V=N^4$, $\beta=4/g^2$ with $\beta/\log N$ in a compact positive interval and $\ell=1+\log\beta$, keep periodic gauge links and the signed Majorana integral $I^\eta$ for every real spin seam $\eta$. Its vacuum multiplier is $\operatorname{Pf}(-CD_W^\eta(m))/\operatorname{Pf}(C)$ with the original charge $C$. The denominator $Z_4(m)$ has all four antiperiodic signs. The shift enters only the insertions.

For $m=\pm u$, $u>0$, the chart side $H$ is the largest dyadic integer at most $\beta^{1/9}$, and $L_a$ is the least dyadic integer at least $\beta^{1/3}$. From (1), with sufficiently large fixed $K_0,K_1$,

$$
\begin{aligned}
\beta^{-5/9}&\le u,\qquad u^2\le C_*/\beta,\qquad
K_1\ell/C_*\le s^4\le \beta^{1/8},\\
s^4/(\beta u)&\le\beta^{-7/8+5/9},\qquad
s^5\sqrt{\ell/\beta}\le\beta^{-11/32}\sqrt\ell,\\
\rho&=u\beta^{-1-1/2000},\qquad L^4=o(\beta^{2+5/9+1/2000}).
\end{aligned}
$$

Thus $32s\mid H\mid L_a\mid L$ eventually. For the degree cap $R$ from penalty §1, $c\ell/u\le R\le C\ell/u$, so $s/R\to0$, $\log R=O(\ell)$ and $R\ell/L\le1/(s^3\ell^4)$. The imposed upper length gives $L\le\beta$ eventually.

The fixed lower thresholds in (1) need transfer §2 because the pressure statement itself assumes divergence. For the sign test use its internal dyadic size $s_0=2^{\lfloor(\log_2\beta)/32\rfloor}$ and $r=\lceil u^{-1/2}\rceil$. Then $s_0^4\ge H$, $r^3\le8\beta^{5/6}$, $8r\le L_a$ eventually, and

$$
r^4(s_0^{-4}+\ell/H)\le
\frac{16\beta H}{K_0\ell}\left(\frac1H+\frac\ell H\right)
\le\frac{32\beta}{K_0}.
$$

This leaves the strictly negative fixed multiple of $\beta$ in each witness exponent of tree roots §5 after choosing $K_0$ large. The remaining pressure argument uses $L_a^4\beta^{-221/220}=o(\beta)$, the gap, the sign and $u\ge\beta^{-5/9}$. For the actual shift rectangles the additive term in the chart estimate divided by the scale of the negative exponent satisfies

$$
\frac{1+s^4\ell/H}{\beta u^2s^4}\le\frac1{K_1\ell}+\frac1{K_0}.
$$

Transfer §5 thus supplies the pure joint estimate with the prescribed overlap, including the factor sixteen from shared sites. At the small cut scale $\lfloor\beta^{1/5}\rfloor$ the full expansion in transfer §3 costs $Cs^5\ell/\lfloor\beta^{1/5}\rfloor=o(1)$ per listed test. The argument there does not require the former lower bound on $L$.

For an even number $n$ of regular $L$-slabs per axis, use $M=n^4$ cells. Simultaneous large-cell failure requires a failed $L_a$-subcell per cell, so its positive-mass probability is at most $(L/L_a)^{4M}e^{-c\beta M}$. With $a=40A$ the price exponent of the shift, $D_{\rm cut}=100(a+100)$ and $Q_i\in[0,1]$ a listed test, $(1+\beta^a Q_i)^4\le1+15\beta^{4a}Q_i$ keeps each occurrence single in the positive fourth moment. Hölder with exponents $2,4,4$ leaves, besides the ordered rows, log cost

$$
CM L^4\rho+CM L^4\beta^{4a-D_{\rm cut}/2}-c'\beta M/4
\le -c''\beta M .
$$

On repeated passage the sign is positive and the gap at least $u/2$. The factor per row from exterior compression is at most $\sqrt{2/u}\le C\sqrt\beta$. Hence transfer §§2–4 give the regular-cell log price $\beta^{-20}$ per active cell. This use of the regular-array result precedes the change to the cut argument.

### 2. Bounded factors on both sides, lines 68–106

Fix disjoint sets of original links with assignments $x,y$. Their domains are compact products of $SU(2)$, including the one-point empty product. If the polynomial $F$ has a presentation by $D$ products, the dimension $d$ of the span of the sections $F(\cdot,y)$ is at most $D$. The zero-dimensional case contributes nothing. For $d>0$ choose $d$ independent sections. Their value vectors span $\mathbb C^d$ since a nonzero linear functional annihilating every value would give a dependence. Thus some $d$ evaluations have nonzero determinant.

Choose $x_i,y_j$ maximizing the absolute determinant. For $B_j(y)$ use the column replacement in (3). For every $y$,

$$
|B_j(y)|=
\frac{\left|\det\big(F(x_i,y_1),\ldots,F(x_i,y),\ldots,F(x_i,y_d)\big)_{i}\right|}
     {\left|\det\big(F(x_i,y_j)\big)_{i,j}\right|}\le1 .
$$

Only column $j$ varies, so the $y$-degree is at most the original one. The determinant in the denominator is a nonzero number fixed before integration. Cramer's rule gives equality on the $d$ evaluations and their restriction map on the section span is injective. The other factors $A_j(x)=F(x,y_j)$ have the original $x$-degree bound and modulus at most one. This proves (3) pointwise even for very large coefficients in the original presentation. Conjugation preserves rank in real quaternion coordinates. Sums concatenate the lists of products and multiplication pairs their terms.

### 3. What the boundary records determine, lines 108–194

For a lifted rectangle $Q$ of side lengths between $s$ and $8s$ sites, the joining links number at most $(8s)^3$. A strip of six layers on either side contains at most $14(8s)^3$ sites. For a site cut assign the shared slice with its tangential links to one side. A joining link belongs to its off-slice side. For a bond cut partition each whole link once before any bisection.

Call the side containing the root the first side. A root path to a vertex there stays there. A root path to the other side reaches one last first-side vertex. By the tree rule the prefix ending there is exactly that vertex's tree path. Its transport is recorded. In order, the rest of the path consists of the joining edge and a path entirely on the second side. A joining edge assigned to the first side occurs in the recorded strip. This also covers a root on the slice, a reversed path, and a reflected coordinate order.

For $E_Q$ the sum of first-side internal deficits and the strip links suffice, together with the second-side variables. For the compressed matrix use the two $v_Q^{-1/2}$ factors of the constant-column embedding on $v_Q$ sites, giving $1/v_Q$. Split the path differences into their individual signed terms before adding the adjoint. The sum of all wholly first-side terms with their endpoint transports is one $12$ by $12$ matrix. Each remaining path has at most three hops. A path meeting both sides has every first-side endpoint and edge inside the strip, even with backtracking. A path entirely on the second side may use two distinct recorded tree prefixes. Both endpoint transports are available in their original order. Taking inverses uses conjugation on unit quaternions and adjoints on the represented links.

Consequently the compressed entries have bounded degree in at most $Cs^3$ real first-side functions, irrespective of the degree of those functions themselves. Scalar coefficients on the other side are polynomials in its links. Hermitian symmetrization and then $v_Q\|\overline{\mathcal K}_Q\|_{\rm HS}^2$, the scaled squared Hilbert–Schmidt norm, preserve bounded degree in the recorded functions. The monomial count for degree $\le\beta^{C_1}$ is at most

$$
(1+\lceil\beta^{C_1}\rceil)^{Cs^3}\le \exp(C's^3\ell).
$$

A missed rectangle uses at most one product. This argument uses the rectangle's prescribed tree and does not choose an integration-field-dependent frame.

### 4. Repeated powers in one walk, lines 196–261

The external ordinary factors have fixed link radius for each stencil entry or scalar and deterministic single-site columns. For the extra scalars retain the prices $b_i$, selected $4R$-cube overlap and potential multiplicity of penalty §6. A divided inverse block has at most $Cw^8$ terms for $w=\lceil1/u\rceil$, each with at most two fixed-radius endpoint multipliers. This uses the bounded multipliers of inverse mesh §1 within the recorded supports of penalty §6. In a residual only a bounded number of site terms enter. The divided coefficient sum is bounded by a fixed power of $\beta$ by transfer §5. For $t>\beta^2$ the onsite inverse and single stencil residual use the prices $1/t$ and $16/t$.

Before the last cut, binary Chebyshev splitting preserves the underlying contraction. The dilation in onsite gap §3 has fixed hopping range, and its quadratic contraction has range at most two. A power of degree at most $s$ has at most $C^{s+1}$ walks and local choices after expanding the bounded sums in a step, with at most $Cs$ local factors and $Cs$ site scalars $q_x$ per product. The binomial filters remain intact in this count. Because each side of the walk's lifted cube is at most $Cs$ and the initial corners are spaced by at least $s$, at most $(2+\lceil C\rceil)^4$ different corners can occur in it. A common reflection preserves these spacings even across the torus seam.

At any one corner the actual scalar is $1-\prod_{Y\in\mathcal L_x\ {\rm occurrences}}(1-Q_Y(2))$ for the local list $\mathcal L_x$ of individual faces and two rectangle statistics. A product of at most $Cs$ copies, including conjugates, uses exactly that list. Each binomial degree is at most $C\beta s^4$ in its statistic, so the repeated product has degree at most $C'\beta s^5$ in the statistics, still a fixed power. Its degree in original links is bounded by $C''\beta s^6$. The rank bound for one corner applies once to the entire power. Other local factors contribute log rank at most $Cs\ell$ by fixed radius. Hence for the polynomial entry,

$$
\log\operatorname{rank} F\le
(s+1)\log C+Cs\ell+C's^3\ell\le C''s^3\ell
$$

when nonzero. The unit supremum for (3) is that of the normalized ordinary entry, prior to expanding it into powers. No bound on the absolute sum of the power coefficients enters.

### 5. Partial Haar expansion and rejoining, lines 263–321

Each last-level support has diameter $Cs=o(L)$ and $Cs=o(N/2)$, so a hit meets at most one plane. Equation (3) costs at most $Cs^3\ell$ in the logarithm. On site cuts whole assigned links already lie in the corresponding closed halves. The scalar on a shared slice commutes with its spatial and Fock density in coherent gluing §3.

For a midpoint cut expand each side in its assigned bisected links only. For one bounded side polynomial, let $z$ denote those $j$ links, $y$ its uncut links and $\phi$ a product orthonormal basis element in the link polynomial spaces of nested cuts §2. The coefficient of $\phi$ satisfies

$$
\left|\int \overline{\phi(z)}F(y,z)\,dz\right|^2
\le \int|\phi(z)|^2\,dz\int|F(y,z)|^2\,dz\le1
$$

for probability Haar $dz$ and each fixed $y$. Its degree in $y$ does not grow. Finite expansion gives pointwise equality by continuity and full support. If $D$ bounds one-link dimension, then $D\le(1+\lceil\beta^{C_1}\rceil)^4$. Translation invariance gives evaluation norm at most $\sqrt D$ per link. At most $D^j$ coefficients, $D^{j/2}$ for evaluation and $D^j$ for splitting the entries cost at most $(5j/2)\log D$ in log. Over both sides $j$ sums to at most $Cs^3$.

On a fixed bond let $g_1,g_2$ be the two retained Haar variables after reflected adjunction. In one orientation the rejoined link is $g=g_1g_2^{-1}$, so

$$
dg_1\,dg_2=dg\,dg_2,\qquad g_1=g g_2,\qquad
g_1^{-1}=g_2^{-1}g^{-1}.
$$

All occurrences on the bond, including paths, use the same $g_2$. At fixed $g_2$ one copy is constant and the other has one unitary endpoint change. Apply the triangle inequality before taking the auxiliary supremum. The opposite orientation exchanges the roles or inverts the rejoined link. Thus each crossing occurrence produces at most one elementary entry per outcome. For an unbisected factor the two counts are two and zero, also for the chosen side of a tangential link. Choose the term maximizing the product of reflected norms before the fair choice of side.

Each term has at most two bounded pieces on clipped rectangles, in addition to the elementary entries. They use no new link coordinates. A later hit of one piece expands its full link set of at most $B_0=\lceil C_2 s^4\rceil$ original links for sufficiently large fixed $C_2$. The same argument costs $Cs^4\ell$ and leaves only elementary entries. Its degree bound follows from the one varying column in (3) and the partial Haar integral. No second rank estimate is needed. The clipped supports preserve earlier grid assignments, including at edges of shared slices.

### 6. Conditional charges and all integer periods, lines 323–409

Write $k'$ for $k$ ordinary factors plus the count of additional scalars. Charge $D'$ as in §6, initially at most $Ck'R$. For a cut take $T=N$ at a fold and $T=L$ at a grid. In stopped cuts §3 use $2^{j_s}=s$ and band widths $W_j=B_1(j-j_s+1)2^j$. With fixed hopping range $r_1$ and entry radius $r_0=O(s)$,

$$
W_j-2W_{j-1}=B_1 2^j>2r_1 2^{j-1}+2r_0+2
\qquad (j>j_s).
$$

Every band's marginal translation is uniform. Higher levels maximize the uncut integral before drawing the next bit. Only one family of planes can reach a child in the parent band. A given child can meet at most one next band, so two ordinary children give mean at most one next success. The bounded initial expansion is used once per initially intact factor. First tests for degree $d$ and intact parents cost probabilities at most $C\max(d,s)\ell/T$ and $CR\ell/T$, respectively. Summing over $O(\ell)$ levels yields mean successes at most $CD'\ell^2/T$, conditional on the word entering this cut.

The binary count increase is at most $2s$ since the sum of child degrees is no larger than the old degree. At the final singleton the new mean charge per ordinary hit is at most $2s^2+Cs^3(s/B_0)\le C's^2$. For pieces and elementary entries already present, the expected costs use the fresh translation and their locations on entry. They require no independence among hits in the same word. In particular,

$$
\begin{aligned}
B_0(s/B_0)&=s\le s^2,\\
\frac{D'}{s^2}\frac{Cs}{T}\,Cs^4\ell
+\frac{B_0D'}{s}\frac{C\ell}{T}&\le C'D's^3\ell/T.
\end{aligned}
$$

Adding $Cs^2$ in mean count and $Cs^3\ell$ in log price per success gives (5). At most $4\lceil N/L\rceil$ preliminary folds and four grid axes then give

$$
\mathbb E D'\le Ck'R e^{Cs^2\ell^2/L}\le C'k'R,\qquad
\mathbb E[\text{scalar log price}]\le C k'R s^3\ell^3/L\le C k'/\ell^2 .
$$

The final site grid does not duplicate factors. From shrinking mass §2, $p$ path entries with total length $\Lambda$ have mean fragment count at most $p+C\Lambda/L$, with mean log price $C\Lambda/L$. Ordered deterministic unit or smaller site rows have mean count $h$ and mean log basis cost $Ch$. The mean active cell count is at most $C(B_0 k'R+p+\Lambda/L)$. The intact parent cubes missed the mirrors, so the doubled interiors have the original overlap bound.

For odd $N$ the second mirror at distance $N/2$ from a bond midpoint is a site plane. The shared slice uses the closed-side rule above. Each retained point projects to a point of its original footprint, with the midpoint fixed for a rejoined link. The independent final translations and fair sides on successive folds give the mean image-arc bound $8+32L$ per axis by random reflections (6). Enlarging the arc by the radius of an initial cube costs $O(L)$ more. Each path of length $l$ needs at most $1+l/L$ such cubes. Therefore

$$
\Pr(\text{nonempty})\le C(k'+h+p+\Lambda/L)L^4/N^4.
$$

The empty word has normalized value one after all axes. On nonempty words use full cells §2 on **unnormalized** slabs of lengths $b$ between $L$ and $2L$ with at most one longer interval per axis. The rounded even exponents $n_b=2\lfloor N/(2b)\rfloor$ satisfy $N-2b<bn_b\le N$. Each retained row has weight $n_b/n_b=1$. The regular side $N'=2L\lfloor N/(2L)\rfloor$ uses unchanged $\beta,u$ and an even count of $L$-slabs. Arrays involving a long slab have total weight $O(L/N)$ and crude log cost $CV\ell$. Signed surface (1) and the regular slab weights give the same order $CN^3L\ell$ for the partition comparison.

Consequently the mean surface cost is at most $C(k'+h+p+\Lambda/L)L^5\ell/N$. Here $L^5\ell/N\to0$ and $B_0R\beta^{-20}\le C\ell\beta^{1/8+5/9-20}\to0$. Take the small cost per initial scalar to be at most $\min(\epsilon,\log 2)$. Restoring the divided prices gives (2) with $e^{\epsilon k+C(p+\Lambda/L)}$, $(C\sqrt\beta)^h$ and $\prod_{i\ {\rm additional}}(2b_i)$.

## Submitted checker rerun

I ran the committed checker directly.

```sh
git show a706dc1a9f913c3dfb75e46af2b881d56ff0883d:n1/research/november_majorana_transfer_20261201/check_wilson_surface_rank_dec16.py | python3 -I -B -
```

```text
{'independent': 4, 'cramer': 24, 'section': 144, 'identity': 144, 'one crossing': 11880, 'prefix': 5304, 'suffix': 5304, 'layer': 5304, 'prefix count': 66, 'surface': 66, 'power': 2500, 'intermediate': 108, 'elementary': 108, 'later hit': 768, 'replacement': 768, 'previous entries': 768, 'overlap': 768, 'fair': 300}
34328 exact checks passed
```

## Independent exact diagnostic

The first tests use complex polynomial sections with ill-conditioned coefficients and check the recombination as a polynomial identity after selecting a maximizing minor on a finite grid. A second test counts repeated powers in a common set of recorded variables. The directed path test compares unreduced edge lists, including reversals, in a lifted four-dimensional rectangle. It tests site planes through either adjacent slice and both assignments of midpoint bonds.

The 24 unit Hurwitz quaternions give the exact degree-two Haar moments needed for the linear coefficient test. The noncommuting rejoining tests use two appearances of the same bond in opposite orientations. The last enumeration treats retained pieces, further folds and grids, the two parities and irregular slab exponents. These are finite diagnostics. The analytic estimates above control arbitrary sizes.

Run the following block with Python 3 and SymPy.

```python
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from sympy import I, Matrix, Poly, conjugate, expand, symbols

tests = Counter()
def check(label, ok):
    if not ok:
        raise AssertionError(label)
    tests[label] += 1

# Complex sections, with near-dependence and lower true rank.
x, y = symbols('x y', real=True)
values = (-2,-1,0,1,2)
for d in range(4):
    f = sum((x+I)**i*(1-I*y)**i/10**(2+11*i) for i in range(d))
    f = expand(f)
    A = Matrix([[f.subs({x:u,y:v}) for v in values] for u in values])
    check("rank", A.rank()==d)
    check("unit", all(expand(z*conjugate(z))<=1 for z in A))
    if not d:
        continue
    options = list(combinations(range(5),d))
    def volume(r,c):
        z = A.extract(r,c).det()
        return expand(z*conjugate(z))
    v,r,c = max((volume(r,c),r,c) for r,c in product(options,repeat=2))
    D = A.extract(r,c)
    lhs = [f.subs(y,values[j]) for j in c]
    rhs = []
    for j in range(d):
        B = D.copy()
        B[:,j] = Matrix([f.subs(x,values[i]) for i in r])
        z = expand(B.det()/D.det())
        rhs.append(z)
        check("one column", Poly(z,y).degree()<=d-1)
        for t in values:
            u = z.subs(y,t)
            check("unit section", expand(u*conjugate(u))<=1)
    check("identity", expand(sum(a*b for a,b in zip(lhs,rhs))-f)==0)

# A repeated real filter with a conjugated complex entry.
a,b = symbols('a b', real=True)
z = a*x+I*b*y
q = 1-(1-a-y)**2*(1-expand(z*conjugate(z)))**2
for h in range(1,7):
    p = Poly(q**h,a,b,x,y)
    degrees = {(i,j) for i,j,_,_ in p.monoms()}
    check("repeated filter", len(degrees)<=(6*h+1)**2)
    if h>1:
        check("shared powers", len(degrees)<len(first)**h)
    else:
        first=degrees

# Directed edge words, including immediate reversals, without reduction.
dims = (16,3,2,2)
box = list(product(*(range(n) for n in dims)))
def step(v,j,delta):
    return v[:j]+(v[j]+delta,)+v[j+1:]
neighbors = {v:[step(v,j,d) for j in range(4) for d in (-1,1)
                if 0<=v[j]+d<dims[j]] for v in box}
def tree(r,v,order):
    p=[r]
    for j in order:
        while p[-1][j]!=v[j]:
            p.append(step(p[-1],j,1 if p[-1][j]<v[j] else -1))
    return p
def edges(p):
    return tuple(zip(p,p[1:]))
def reverse(w):
    return tuple((v,u) for u,v in w[::-1])
for root,order in [((0,0,0,0),(0,1,2,3)),((15,2,1,1),(3,2,0,1)),
                   ((7,1,1,0),(2,1,3,0))]:
    paths={v:tree(root,v,order) for v in box}
    words={v:edges(p) for v,p in paths.items()}
    for plane,left in [(14,False),(15,False),(15,True),(16,True)]:
        # Doubled plane coordinate. The partition is 0..7 and 8..15.
        def inside(v):
            return (v[0]<8)==(root[0]<8)
        def near(v):
            return abs(2*v[0]-plane)<=12
        def assigned(u,v):
            return inside(u) if inside(u)==inside(v) else left==(root[0]<8)
        # At a site the joining link is assigned away from the shared slice.
        prefixes={v:words[v] for v in box if inside(v) and near(v)}
        local={(u,v) for u in box for v in neighbors[u]
               if not assigned(u,v) or (near(u) and near(v))}
        frames=dict(prefixes)
        for v,p in paths.items():
            if inside(v):
                check("inside", all(assigned(*e) for e in words[v]))
                continue
            i=next(j for j,u in enumerate(p) if not inside(u))
            tail=edges(p[i-1:])
            check("tail", set(tail)<=local)
            frames[v]=prefixes[p[i-1]]+tail
            check("frame", frames[v]==words[v])
        for v in box:
            todo=[(v,)]
            for length in range(1,4):
                todo=[p+(u,) for p in todo for u in neighbors[p[-1]]]
                for p in todo:
                    if all(inside(u) for u in p):
                        continue
                    w=edges(p)
                    check("path", set(w)<=local)
                    joined=frames[v]+w+reverse(frames[p[-1]])
                    check("ordered transport", joined==words[v]+w+reverse(words[p[-1]]))

# The 24 norm-one Hurwitz quaternions, in doubled coordinates.
G=[q for q in product(range(-2,3),repeat=4) if sum(x*x for x in q)==4]
def inv(q):
    a,b,c,d=q
    return (a,-b,-c,-d)
def mul(p,q):
    a,b,c,d=p
    x,y,z,w=q
    u=(a*x-b*y-c*z-d*w,a*y+b*x+c*w-d*z,
       a*z-b*w+c*x+d*y,a*w+b*z-c*y+d*x)
    assert all(t%2==0 for t in u)
    return tuple(t//2 for t in u)
check("nonabelian", len(G)==24 and any(mul(p,q)!=mul(q,p) for p,q in product(G,repeat=2)))
# This finite average integrates the degree-two Haar moments exactly.
basis=Matrix([(1,)+g for g in G])
check("Haar moments", basis.T*basis==24*Matrix.eye(5))
for y in G:
    f=Matrix([F(1+mul(y,g)[0],3) for g in G])
    c=basis.T*f/24
    check("partial coefficients", max(map(abs,c))<=1 and basis*c==f)
for a,g in product(G,repeat=2):
    h=mul(g,a)
    check("rejoin", h in G and mul(h,inv(a))==g)
    check("reverse", inv(h)==mul(inv(a),inv(g)))
    # Two occurrences in opposite orientations share the same variable.
    for p in G:
        w=mul(mul(h,p),inv(h))
        r=mul(mul(a,p),inv(a))
        check("same auxiliary", w==mul(mul(g,r),inv(g)))

# A first actual fold through a four-dimensional cube, then a fresh cut.
for s in (1,2,4,8):
    L=4*s
    for N in (9*L-1,9*L,9*L+1):
        B0=4*(2*s+1)**4
        folds=[{2*j+1,(2*j+1+N)%(2*N)} for j in range(N)]
        grid=[{2*((j+L*i)%N) for i in range(N//L)} for j in range(N)]
        def recut(points):
            for fam,T in [(folds,N),(grid,L)]:
                hits=sum(bool(P & points) for P in fam)
                check("recut", hits*T<=6*s*N)
                check("later cost", F(hits,N)*s**4<=F(6*s**3,T)*s**2)
        for P in folds:
            cut=P.intersection(range(4*s+1))
            check("unique",len(cut)<=1)
            if not cut:
                continue
            t,=cut
            first=[(0,t-t%2),(t+t%2,4*s)]
            crossing=(2*s+1)**3*(t%2)
            totals=[]
            for lo,hi in first:
                links=((hi-lo)//2)*(2*s+1)**3+3*(1+(hi-lo)//2)*2*s*(2*s+1)**2
                check("later count", F(links*s,B0)<=s**2)
                pts=set(range(lo,hi+1))
                mirror={(2*t-v)%(2*N) for v in pts}
                check("projection", {(2*t-v)%(2*N) for v in mirror}==pts)
                for interval in (pts,mirror,set(range(4*s+1))):
                    recut(interval)
                totals.append(2*s**2+F(crossing*s,B0))
            check("fair count",sum(totals)/2<=2*s**2+1)
        for j in range(2*N):
            check("prior entries",sum(j in P for P in folds)<=2)
        for n in range(N,N+2*L):
            widths=[L]*(n//L)
            widths[-1]+=n%L
            powers=[2*(n//(2*b)) for b in widths]
            check("periods",all(n-2*b<b*t<=n for b,t in zip(widths,powers)))
            check("row weights",all(t*F(1,t)==1 for t in powers))
            regular=2*L*(n//(2*L))
            check("regular",regular%(2*L)==0 and n-2*L<regular<=n)
            check("surface",sum(F(1,t) for t in powers)<=1+F(8*L,n))
print(dict(tests))
print(sum(tests.values()),"exact checks passed")
```

```text
{'rank': 4, 'unit': 4, 'one column': 6, 'unit section': 30, 'identity': 3, 'repeated filter': 6, 'shared powers': 5, 'inside': 1152, 'tail': 1152, 'frame': 1152, 'path': 217344, 'ordered transport': 217344, 'nonabelian': 1, 'Haar moments': 1, 'partial coefficients': 24, 'rejoin': 576, 'reverse': 576, 'same auxiliary': 13824, 'unique': 1620, 'later count': 376, 'projection': 376, 'recut': 2256, 'later cost': 2256, 'fair count': 188, 'prior entries': 3240, 'periods': 360, 'row weights': 360, 'regular': 360, 'surface': 360}
464956 exact checks passed
```

Signed by OpenAI Codex GPT-6 /root/rate_review, under Li Botao.
