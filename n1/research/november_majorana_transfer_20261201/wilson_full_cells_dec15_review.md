# Independent review of signed Wilson products on every integer torus

[Issue 270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), `november-majorana-source-pressure-20261201`, Wilson–Majorana C14 and C18 at B08, D01 and E07. Human operator Li Botao. Manuscript and submitted checker by OpenAI Codex GPT-6 `/root`. Distinct internal AI review by OpenAI Codex GPT-6 `/root/overlap_review`, 15 December 2026, Los Angeles.

**Accepted (1)–(4) at `cf48772f298e0c4227896b15fbbacc322b0e086c` given the pinned closed-cell estimate.** No blocking defect found. I use the fixed endpoint columns of nested cuts §1 and the deterministic endpoints and intervening matrices of the path proof. Arbitrary link-dependent endpoint columns would require additional support and expansion hypotheses.

I authored neither reviewed file and supplied no part of this proof. I previously contributed upstream geometric transport and reviewed related estimates for the distinct adjoint overlap workstream. This review checks the passage from the closed-cell input to the two files added at the head. The parent theorem is under separate review. This is an internal technical review without a grade or formal verification claim.

## Immutable sources

Each revision after input main has the preceding row as sole parent. The energy-box and closed-cell files agree with their own commits. Every other project input after the reviewed pair agrees with input main. Paths are relative to `n1/research/november_majorana_transfer_20261201`. SHA-256 covers raw Git payloads. I verified the Git identifiers, every manuscript pin and the companion files in the signed pressure source manifest, including the [original coherent transfer input](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/dca73e7869c364b5a1a712f1da1ce65a6974ef6a/n1/research/stage25_20261124/source_transfer_theorem.md). For November scope I checked [Squares lines 57–106](https://github.com/yang-mills-group/OpenAI-QCD-20261104/blob/53f81cafe5cb9cd18cd0d5b49b8364cce50a0fe7/proof/YM/Massive/Finite/Squares.lean#L57-L106) against the nested cuts pin and [Runs lines 87–135](https://github.com/yang-mills-group/OpenAI-QCD-20261104/blob/53f81cafe5cb9cd18cd0d5b49b8364cce50a0fe7/proof/YM/Massive/Pressure/Runs.lean#L87-L135) against the manifest. The former has support and invariance hypotheses. The colored estimate here uses the full Wilson transfer before gauge projection. No Lean build was run.

| Revision | Commit | Tree | SHA-256 of commit | SHA-256 of tree |
|---|---|---|---|---|
| Input main | `e44ad93339fb660ee185daee73dc0e9892415fd5` | `fa27c2c80d49aba14b9c208c439d94dc134ccfa0` | `1a0f79ffb2bcb80f0e2325ce38321172cf045728ab6feeff79daff03b2c8062d` | `47aa3f0ae41ce687b8a633e9bfc22635870646cc274217b7e9ded8d70da6785e` |
| Energy boxes | `5454fbdff21cbc6b674a8e3aa45166a152ece294` | `3c0cde36108819be1bb7b195a658b5bac6ddbdab` | `c7ffd6b229da6063bf47ce955ea44b691c104522d18ac879013910a8c3bfa734` | `330084e34983ad3b0115da1a5ea344836848fe060274f5be07c4dc9d03ee8c7b` |
| Closed cells and sole parent | `f15cb09b2735b75c2099e6d97a861464c05dbfcc` | `fa2f1af7adf1f2473415dc726dc14ec9eca38391` | `9f9b67b6d69222f1d4a2e351aaf4ac4bf63b4aa966498e8f8121e9817a8eb59b` | `f8ed9c8f4fdad3a83d3c954e51ec6d3426b18744d7ae42913c784bcba41b18b1` |
| Reviewed | `cf48772f298e0c4227896b15fbbacc322b0e086c` | `19c324fa93cda1356ada305afd669dec8f6ecd5e` | `b43c165aba79acd868cf58db1adf0f9f0011c10316aa16f9ddee4aeb71765626` | `0d9e7118e967c5f9bafbf0033f209c262077602a3311107d07a9d96d7a326087` |

| Source | Git blob | SHA-256 |
|---|---|---|
| `wilson_full_cells_dec15.md` | `fb43f6125c0b54d4362ebb291d9676814ad0f26f` | `d3197319ac0c39d1c185df8bd0eeff84e5ca8f92fe6788a2b1a2d043ad389f9d` |
| `check_wilson_full_cells_dec15.py` | `7ae2a32bbf6be868162476127fc8f0a7fa42fd01` | `a47172b585065f8bb8f88d8c975839490a6c8cf384504e0c23a973105f92afd6` |
| `wilson_cell_seminorm_dec15.md` | `88274f3741579bf313441e193abba53de222231a` | `cd322d5cbaa6e928e92519b2004266a058636d89ebe54b2e5bcc24d445e9347d` |
| `wilson_nested_cuts_dec13.md` | `05f36235fcc169c28191e916c1b0561a36ad7ef3` | `1f211d88048fdc4fbfc438774514055e9bc5e518163dc95660f85c6e042894f9` |
| `wilson_shrinking_mass_dec13.md` | `7d138650ae1835598e391ad8628442637ecbe4b9` | `bb4fbfb72f2ff750b937502ea6a227918ec22d356bee504dac77394842b94dbd` |
| `../joint65_20261211/signed_surface_dec12.md` | `57d14e93a5474be5fd5cf7591344fdd4e6ce8c2f` | `17029db45de18d77045b186d473bb7edcc4501baf5297777e39c3bb290c4418c` |
| `wilson_signed_pressure_dec12.md` | `893f67f7d8ca929e450324d9ac63a467876355fd` | `95b528d18ccfca00d08a133de66112a3c13b152aaa27e42f918fafcac7ccd929` |
| `wilson_inner_propagation_dec15.md` | `580ce258c6600b0fe9d6e758fd974064726990ad` | `409614bc915a801488fc3b64746e6158d475a3096b4130deba866134a7ca67f0` |
| `wilson_random_reflections_dec12.md` | `18bf06f1fc5107f8d4afac954b0e5d38fa4f3ac8` | `43da052925d88fba254803e007f5547bf632e44a4dded136a7c5ef0ffcbcffb8` |
| `wilson_energy_boxes_dec15.md` | `b1bcef7376f87e88649e32644270481923556a33` | `ba66d52c7f9ac4c406a49c94698acd77ba4099f01bb879afa22f43e8ef2162bc` |
| `../joint65_20261211/wilson_thermal_tails_dec12.md` | `bdd92061d8a44a6f38bc55222cb440319b45cd2e` | `2d55f83fffffbeebbd82f47e1cf973fa1033ff5bc1e420502834979b804de58c` |
| `wilson_straight_reflections_dec12.md` | `d4f62c93c370f7f14c65bad77694bb991abe225d` | `6f282f5f284d948e79eea9bc5fc05bc4be63a5b8999a9ddcccd67ab00d08533d` |
| `signed_pressure_dec12_inputs/source_transfer_theorem.md` | `75324f1cb1179284b54652d2eb2dc8f16e2087a5` | `2957edc0d24f105e3a76027259bd089a6a7ae08cb2b47fe95d146829b0970de3` |
| `signed_pressure_dec12_inputs/Runs.lean` | `b12a6b350499b95c4c2f7d7b79d8650ce16da347` | `51f2e7a05eacd745997e7f80a9c1c17e237dc7e0592b9ba81044c13d31ec1c1b` |
| `wilson_signed_pressure_sources_dec12.json` | `b6e9457d6fe00806ce42fe8fd20ce63cb983b136` | `52fcdf1ffeb69e05bae7b16a28151274489a86e1d4440165b4b14d0467b7313c` |
| `../stage35_followup_20261124/sources/signed_mass_transfer_boundary.md` | `5505e61ed4326ebadd3e537e5408bbbfdee324da` | `4c9edde331c89a889dc235e0963b2a290614afae04bac08ee0ce5c687c359a0b` |
| `../wilson_temporal_clover_sources/chessboard_review.md` | `ef236c2a48934eee5ab0c626a53b3e62c9bc5ff0` | `4901f76c35b61b282c8f1f2a18221f93578485a2def934e47e1a95fa6f57d138` |
| `proof/YM/Massive/Finite/Squares.lean` | `54c559d296f3d93181a2b035994c0d4967a9f8da` | `384892b98b4c4a69a7e0fe288880bfc9801681d037ddf6179be9f6b837364132` |

## 1. Signed units and ordered cut rows

Keep the original $I^\eta$ with periodic fundamental links, any of the sixteen spin signs $\eta$, Haar mass one, Wilson deficit weight at $\beta=4/g^2$, negative exponent $-\lambda^T C D_W^\eta(m)\lambda/2$ and charge divisor $\operatorname{Pf}(C)$. Write $Z_4(N)$ for the all-antiperiodic partition on the side-$N$ torus, $V=N^4$, $\ell=1+\log\beta$. Use $\beta/\log N$ in a fixed compact positive interval,

$$
 A/\sqrt\beta\le u=|m|\le 1/2592,\quad
 r=\lceil u^{-1/2}\rceil,\quad
 \max(4r,R\ell^5)\le L\le\sqrt\beta\,\ell^{D_0},\quad
 8\mid L .
$$

Here $A$ is the fixed energy-box constant, $R\ge1$ the integer degree cap, $L$ the integer ordinary cell side in bonds and $D_0$ fixed. Thus $L/N\to0$ on either parity.

The canonical transfer applies since $m>-1$. For hopping parameter $2\kappa=(m+4)^{-1}$ and $V_s$ sites per slice the hopping density $F_\kappa$ is $(2\kappa)^{6V_s}F_m^{\rm can}$. The change $\lambda=\sqrt{2\kappa}\,\chi$ to the hopping field $\chi$ cancels the inverse square root per source in the coherent map (8). Each slab contains the entire canonical normalization for its number of transitions. Moving a seam gives site signs and Berezin Jacobian $(-1)^{12}=1$ per changed site. Rotating the transfer axis preserves the charge form and the row norms. The periodic parity operator is unitary and can be dropped in trace Hölder. Positivity of $Z_4$ comes from the original transfer trace, including temporal holonomy.

In the full gauge and Fock space the transition at fixed temporal links uses $K G(g)$ with central convolution $K$ and joint gauge action $G(g)$. This allows the colored marks before integration. The positive slice density $B_{\rm sl}$ commutes with multiplication by a scalar on the shared spatial links. Write $c_I$ for the ordered annihilation list and $c_J^\dagger$ for the ordered creation list. The two cut factors and their respective reflected gluings are

$$
 \begin{aligned}
 (c_I B_{\rm sl}^{1/2})(B_{\rm sl}^{1/2}c_J^\dagger)
   &=c_I B_{\rm sl} c_J^\dagger,\\
 (c_I B_{\rm sl}^{1/2})(c_I B_{\rm sl}^{1/2})^*
   &=c_I B_{\rm sl}(c_I)^*,\\
 (B_{\rm sl}^{1/2}c_J^\dagger)^*(B_{\rm sl}^{1/2}c_J^\dagger)
   &=(c_J^\dagger)^*B_{\rm sl}c_J^\dagger .
 \end{aligned}
$$

The adjoints reverse the lists. No generator is moved through the density. The Grassmann permutation sign has modulus one, and these formulas retain coincident contacts. Reflected coordinate labels stay in the chosen basis through any further cuts in the same axis.

## 2. Rounding and the surface term in (2)

Let $b$ range over the interval occurrences of one axis, allowing repetitions. If $N$ is divisible by $L$ there are $j=N/L$ regular intervals. Otherwise there are $j=\lfloor N/L\rfloor-1$ regular intervals and one of length $L+(N\bmod L)$. Their bond counts sum to $N$. A bounded scalar depending on the endpoints is included in the slab kernel. There is at least one transition, and the kernels are Hilbert–Schmidt at fixed cutoff. For slab operators $A_b$, trace Hölder first uses the exact exponents $N/b$ with $\sum_{b\ {\rm intervals}}b/N=1$. For $n_b=2\lfloor N/(2b)\rfloor$,

$$
 \begin{aligned}
 |\operatorname{Tr}(\text{parity}\ \prod_{b\ {\rm slabs}}A_b)|
 &\le\prod_{b\ {\rm slabs}}\|A_b\|_{N/b}
 \le\prod_{b\ {\rm slabs}}
     [\operatorname{Tr}(A_b^* A_b)^{n_b/2}]^{1/n_b},\\
 N-2b&<bn_b\le N,\qquad
 \frac bN\le\frac1{n_b}\le\frac b{N-2b}.
 \end{aligned}
$$

The second inequality uses monotonicity for **unnormalized** singular-value sequence norms. Each even power is the alternating reflected slab on period $bn_b$ with an ordinary thermal trace in that axis. The other untreated periods still equal $N$. The powers $1/n_b$ need not sum to one, so the partition division is made only after this argument.

At each node expand the rows and take a largest product of norms before moving down the tree. For the current row count $h$ let $h_b$ count the lists assigned to slab $b$, including each of the shared lists on its own side. Then

$$
 \sum_{b\ {\rm slabs}}\frac{n_b h_b}{n_b}
   =\sum_{b\ {\rm slabs}}h_b=h,\qquad
 \sum_{b\ {\rm slabs}}\frac{n_b b}{n_b}=N .
$$

These identities hold separately at every prefix. Iteration gives final weighted row count $h$ and weighted volume $N^4$. Cauchy–Schwarz on twelve coordinates costs $\sqrt{12}$ per row at each basis change, hence at most $2h\log12$ in log over the four axes.

An all-regular leaf has $n_L^4$ copies of one initial cell on side $N'=L n_L$, with power $1/n_L^4$. The parent bound applies since $n_L$ is even, $8\mid N'$, $N-2L<N'\le N$ and $\beta/\log N'$ stays in a compact positive interval. All masses, cell sides and majorant parameters are unchanged. The closed-cell price is at most $\beta^{-20}$ in log per initial active regular cell, with zero scalar price for an empty one. All their row costs fit $(C\sqrt\beta)^h$ by the weighted count.

The total weighted volume in regular leaves is exactly $(jL)^4$. Hence the volume in all other leaves satisfies

$$
 0\le N^4-(jL)^4\le4N^3(N-jL)\le8N^3L .
$$

In any repeated rectangle the exceptional slots have bounded multiplicity per site up to the fixed shared-boundary factor. Every slot costs at most $1+\beta^a$ under the parent majorant. The gauge weight and Haar mass are at most one. For rectangular volume $V'$ the fermion modulus for any number of deterministic unit rows is bounded by $9^{6V'}$. Indeed the stencil norm is at most $|m+4|+4<9$ and the charge divisor has modulus one. Exterior multiplication by the row list gives volume at most one by Gram's inequality, followed by the complementary Pfaffian bounded by the corresponding power of the stencil norm. Dependent lists vanish. This uses no inverse and includes singular fields. Thus the total exceptional log cost is bounded by $CN^3L\ell$.

For the signed partition term, the surface theorem (1) with the signed spin comparison (1), or directly surface §3, gives the common fixed-parameter density $p_\infty(\beta,m)$ with errors at most $C/N$ and $C/N'$ per site for $Z_4(N)$ and $Z_4(N')$. Its magnitude is at most $C\ell$ by surface (2). Therefore

$$
 \left|\left(\frac j{n_L}\right)^4\log Z_4(N')-\log Z_4(N)\right|
 \le |p_\infty|\,[N^4-(jL)^4]+CN^3
 \le C'N^3 L\ell .
$$

This also covers $L\mid N$ with odd quotient, when $j/n_L>1$. These estimates give (2).

## 3. Support splitting and expected cost in (3)

The $k$ scalar factors comprise the ordinary factors and the second kind with their original exceptional majorants. Keep the exponent $a$, threshold $T$ and fixed-radius polynomials $Q_i$ of closed cells §1, with multiplicity per center bounded over the full input list. In particular $Q_i\le\beta^{-100(a+100)}$ when every face deficit in its cube is at most $T\ell/\beta$. The $p$ transport entries count all $\Lambda$ traversals, including repeated bonds.

Write $D$ for the manuscript's support count. Charge each ordinary degree $d$ by $d$, each intact second kind by $C_2R$ and each elementary link entry by $1/B_0$, with $B_0$ bounding the number of links in a degree-one cube and $C_2\ge C_1+1$ for the first-expansion bound $C_1$. Initially $D\le CkR$. Each term of a split has count at most the parent count.

Indeed the coefficients of a unit-bounded polynomial in the first-kind Chebyshev basis $T_i(\cos\theta)=\cos(i\theta)$ have modulus at most two by cosine integration. For $i\ge1$,

$$
 T_{2i}=2T_i^2-1,\qquad T_{2i+1}=2T_iT_{i+1}-T_1 .
$$

For input degree $d\le2^j$ at level $j>0$, both nonconstant children have degree at most $2^{j-1}$ and their sum is at most $d$. At most $C(1+d)^4$ intermediate coordinates can contribute by fixed fiber dimension and hopping radius $r_1$. If the first degree is $i$, the second start shifts by at most $r_1 i$. Including the coefficient support radius $r_0$, the second cube therefore fits within radius $r_1 i+r_1(d-i)+r_0$ of the original start. The split costs at most $C\ell$ in log absolute coefficient sum since $d\le R\le\beta$ eventually.

A bounded fixed-cube factor or a degree-one entry uses at most $B_0$ links. For link degree cap $\beta^{C_0}$ the space $\mathcal H$ of restricted quaternion polynomials has dimension at most $(1+\lceil\beta^{C_0}\rceil)^4$. Unitary right translation makes the squared evaluation norm constant, hence equal to $\dim\mathcal H$ by Haar integration. The product Haar expansion has coefficient Euclidean norm at most one. Cauchy–Schwarz followed by normalization of each basis function as a unitary matrix entry costs at most $(\dim\mathcal H)^{B_0}$ in absolute sum and gives at most $B_0$ elementary entries. Thus the count is at most one and log cost at most $C\ell$. The first hit on the second kind costs at most $C_1\log\beta$ before splitting its at most $C_1$ ordinary factors **at the same level**. Their degrees sum to at most $C_1 R$ and all cubes stay inside the original. This works also for $R=1$ at the actual singleton.

The band widths $W_j=B_1(j+1)2^j$ start at the least $j_0$ with $2^{j_0}\ge R$. Hence $W_{j_0}\le C R\ell=o(L)$. The uniform initial translation modulo $N$ stays uniform under the successive random shifts, including the last singleton. At each expansion one pays the absolute coefficient sum and takes a largest modulus of the **uncut** integral with all waiting factors present, before drawing the next bit. An initial factor's first test thus uses its unchanged support and a uniform marginal. With at most $N/L$ planes the probability is at most $Cd\ell/L$ for the ordinary cube and $CR\ell/L$ for the second kind. With just the two opposite mirrors these bounds become $Cd\ell/N$ and $CR\ell/N$.

Conditionally on each success the next child is fixed before the refinement. Spacing at least $L$ for the grid and $N/2$ for opposite mirrors allows only one family of planes near it in the parent band. Choosing $B_1$ large gives

$$
 W_j-2W_{j-1}=B_1 2^j>2r_1 2^{j-1}+2r_0+2 .
$$

The right side bounds the diameter of the possible hit interval. Each child can be hit in at most one of the two next bands, including a retained degree-one child. The expected number of next hits is at most $2/2=1$ per ordinary success and $2C_1/2=C_1$ once per first expansion of the second kind. Children need no independence. The actual singleton test cannot increase these counts. The first-hit bounds times at most $C\ell$ levels times $C\ell$ per split yield $CD\ell^3/L$ per grid axis and $CD\ell^3/N$ per preliminary reflection.

At site planes assign elementary links whole, retaining earlier assignments on tangential links. Nested child supports preserve every completed axis. A path needs a color basis only between consecutive links in different slabs. Each change touches a plane on at least one of the two occurrences, each occurrence has probability at most $C/L$ of such incidence, and the dimension is fixed. Hence the mean log cost is at most $C\Lambda/L$ and the mean path count at most $p+C\Lambda/L$. Intervening unitary matrices can be absorbed at the split. The surviving intact cubes contain their exceptional lists, and a first expansion removes that list permanently. Thus each resulting cell obeys the closed-cell majorant. There are at most $CD$ scalar entries other than paths, so the mean active count is at most $CD+p+C\Lambda/L$. Averaging the logarithmic bound (2) gives (3),

$$
 h\log(C\sqrt\beta)+CD\ell^3/L+C\Lambda/L
 +C\beta^{-20}(D+p+\Lambda/L)+CN^3L\ell .
$$

## 4. Reflections, empty words and (4)

Make $\lceil N/L\rceil$ independent preliminary reflections per axis. The first mirror crosses a bond midpoint. Its opposite crosses another midpoint for even $N$ and a shared slice for odd $N$. The crossing transfer before projection splits for Haar half links $g_-,g_+$ by

$$
 K G(g_-g_+)=G(g_-)K^{1/2} K^{1/2}G(g_+).
$$

At the actual cut an existing elementary entry is bisected with probability at most $2/N$, at extra log cost at most $C\ell$. New elementary entries on bisected links cost this much within the fixed-cube step. Sum absolute coefficients before taking a term maximizing the product of the two half norms, then choose the side fairly. In a retained copy rejoin the two half variables by their product with one inverted and an auxiliary Haar variable. Use the **same** auxiliary variable for every occurrence of that bond. At fixed auxiliary value one copy is constant and the other contains a single link with a unitary moved into an endpoint. After the absolute integral bound one can take a supremum in that variable. Thus each bisected occurrence leaves at most one elementary entry. An unbisected occurrence leaves zero or two. The exponents $1/2,1/2$ permit division by exactly $Z_4(N)$ throughout, with automatic bounds on zero terms.

The conditional mean of $D$ cannot increase. Intact second-kind cubes miss both mirrors, so their copies occupy disjoint retained and reflected interiors with unchanged multiplicity. Conjugation and reflected link substitution on the entire stencil preserve the contraction and local degree bounds. The mean row count is unchanged by §1. Coordinates change only once per axis, costing $Ch$ in total mean log. For paths the same rejoining rule permits deterministic internal unitaries. Each ordinary occurrence survives twice or disappears, and a crossing gives one variable link. Mean length cannot increase. Each split costs bounded log and adds a bounded number of fragments before the fair side choice. Its expected incidence summed over the current path list is bounded by $C/N$ times the current length. Summing over all steps gives mean terminal counts at most $CkR$ for $D$, $p+C\Lambda/L$ for paths and $\Lambda$ for length. The total preliminary mean log cost is at most

$$
 C(kR\ell^3/L+h+\Lambda/L).
$$

Every terminal word has four antiperiodic signs. An empty word has exactly unit normalized modulus. For a nonempty one the image of the torus under the successive folds back to the input must meet an original site, recorded cube or path midpoint. This includes retained contacts on a shared slice and split crossing bonds. Maximizing a term cannot enlarge the original footprints.

In each axis reversing the order of the independent identically distributed folds preserves the law. The first image has length $N/2$. For mean arc length $z_j$ after $j$ folds, coherent gluing (6) uses

$$
 z_{j+1}\le z_j-\frac{(z_j-8)_+^2}{16N},
 \qquad z_{\lceil N/L\rceil}\le8+32L ,
$$

where the positive part is the maximum with zero. The translation law is invariant under integer shifts. An interval of length at most $CL$ therefore has hit probability at most $(8+32L+CL+1)/N$. The axes use independent mirror shifts and independent fair sides, even though the term choices use earlier cuts. Each original cube has radius at most $CL$. A path of length $l$ is covered by at most $1+l/L$ cubes of radius $2L+2$ by grouping traversals into segments of at most $L$ links. Independence across axes and the union bound give

$$
 \Pr(\text{nonempty})\le C(k+h+p+\Lambda/L)L^4/N^4 .
$$

Thus (3) charges the surface term in mean by at most $C(k+h+p+\Lambda/L)L^5\ell/N$. Since $L\le\sqrt\beta\,\ell^{D_0}$ and $\beta/\log N$ stays in a compact positive interval,

$$
 \frac{R\ell^3}{L}\le\ell^{-2},\qquad
 R\beta^{-20}\to0,\qquad
 \frac{L^5\ell}{N}\to0 .
$$

The coefficient of $k$ is eventually at most every prescribed $\epsilon>0$. The $Ch$ cost is absorbed into $h\log(C\sqrt\beta)$ and the remaining path terms into $C(p+\Lambda/L)$. This proves the conditional passage to (1) uniformly in all list sizes. It gives no constant absolute-to-signed partition ratio, mass tuning or continuum source limit.

## Submitted checker

I ran the following from the repository root with Python 3.13.2. All 17,214 exact checks passed. I separately parsed all 9 displays and 127 inline expressions of the pinned manuscript with strict KaTeX.

```sh
rev=cf48772f298e0c4227896b15fbbacc322b0e086c
sub=n1/research/november_majorana_transfer_20261201
git show -s --format='%H %T %P' "$rev" "$rev^" "$rev^^" "$rev^^^"
git diff-tree --no-commit-id --name-status -r "$rev" | tr '\t' ' '
for f in wilson_full_cells_dec15.md check_wilson_full_cells_dec15.py
do
    git rev-parse "${rev}:$sub/$f"
    git show "${rev}:$sub/$f" | shasum -a 256
done
git show "${rev}:$sub/check_wilson_full_cells_dec15.py" | python3 -I -B -
```

```text
cf48772f298e0c4227896b15fbbacc322b0e086c 19c324fa93cda1356ada305afd669dec8f6ecd5e f15cb09b2735b75c2099e6d97a861464c05dbfcc
f15cb09b2735b75c2099e6d97a861464c05dbfcc fa2f1af7adf1f2473415dc726dc14ec9eca38391 5454fbdff21cbc6b674a8e3aa45166a152ece294
5454fbdff21cbc6b674a8e3aa45166a152ece294 3c0cde36108819be1bb7b195a658b5bac6ddbdab e44ad93339fb660ee185daee73dc0e9892415fd5
e44ad93339fb660ee185daee73dc0e9892415fd5 fa27c2c80d49aba14b9c208c439d94dc134ccfa0 b3da1888b995c2c71798c42c49218e4749b12270 813cff5ddd19872102d07d029a365cad8ec14dd5
A n1/research/november_majorana_transfer_20261201/check_wilson_full_cells_dec15.py
A n1/research/november_majorana_transfer_20261201/wilson_full_cells_dec15.md
fb43f6125c0b54d4362ebb291d9676814ad0f26f
d3197319ac0c39d1c185df8bd0eeff84e5ca8f92fe6788a2b1a2d043ad389f9d  -
7ae2a32bbf6be868162476127fc8f0a7fa42fd01
a47172b585065f8bb8f88d8c975839490a6c8cf384504e0c23a973105f92afd6  -
{'holder': 560, 'even': 560, 'rounded': 560, 'regular': 560, 'exceptional': 560, 'volume': 560, 'rows': 560, 'margin': 9, 'child': 2160, 'nested': 10725, 'payment': 72, 'vanish': 72, 'mixed': 256}
17214 exact checks passed
```

## Independent diagnostic

Run the next block with isolated Python 3.13.2 and bytecode writes disabled. It imports no submitted code. All 16,721 exact checks passed.

I tested two-dimensional real noncommuting slabs, including singular examples, with both parity insertions. Raising each trace inequality to the least common multiple of the rounded powers avoids numerical roots. For identity slabs and odd integral quotient $n=N/L$, upward rounding would require $2^{n+1}\le2^n$. Downward rounding gives $2^{n-1}\le2^n$.

Two-mode Fock lists through length three test repeated labels and both adjoint orders with an even positive slice $B=H^2$ that fails to commute with an annihilator. A four-axis tree varies row assignments at every prefix and checks rational weighted counts. Doubled circle coordinates include both sites and midpoints. I tested the two possible child bands for every position and propagated exact integer multiplicities over all mirror translates and both side choices through seven steps. The small periods exercise finite identities outside the asymptotic mass and cell hypotheses. These diagnostics do not establish the closed-cell input.

```python
from collections import Counter
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product
from math import lcm,prod

hits = Counter()
def test(k,v):
    if not v:
        raise AssertionError(k)
    hits[k] += 1

def mul(A,B):
    return tuple(tuple(sum(x*y for x,y in zip(r,c)) for c in zip(*B)) for r in A)
def tr(A):
    return sum(row[i] for i,row in enumerate(A))
def word(A,*rest):
    for X in rest:
        A = mul(A,X)
    return A
def power(A,n):
    return word(*([A]*n))
def adj(A):
    return tuple(zip(*A))

def grid(N,L):
    j,r = divmod(N,L)
    sizes = [L]*j if r==0 else [L]*(j-1)+[L+r]
    return [(b,2*(N//(2*b))) for b in sizes]

# Unnormalized trace in a two-dimensional Hilbert space.
slabs = [((1,2),(0,1)),((0,-1),(2,3)),((2,2),(1,1)),((1,0),(-1,1))]
test('noncommuting',mul(*slabs[:2])!=mul(*slabs[:2][::-1]))
for L in (8,16):
    for N in range(5*L,10*L):
        parts = grid(N,L)
        M = lcm(*(n for b,n in parts))
        for seed in range(5):
            A = [slabs[(i*i+seed*i+N)%4] for i in range(len(parts))]
            rhs = prod(tr(power(mul(adj(X),X),n//2))**(M//n)
                       for X,(b,n) in zip(A,parts))
            for e in (-1,1):
                lhs = abs(tr(word(((1,0),(0,e)),*A)))**M
                test('trace',lhs<=rhs)
            test('canonical',sum(b*n*(M//n) for b,n in parts)==M*N)
        # Identity slabs. Rounding an odd number upwards fails.
        if N%L==0 and (N//L)%2:
            n = N//L
            test('wrong direction',2**(n+1)>2**n and 2**(n-1)<2**n)

# The even positive slice is B=H^2. Keep both ordered lists.
I = tuple(tuple(int(i==j) for i in range(4)) for j in range(4))
c = [((0,1,0,0),(0,0,0,0),(0,0,0,1),(0,0,0,0)),
     ((0,0,1,0),(0,0,0,-1),(0,0,0,0),(0,0,0,0))]
H = ((2,0,0,1),(0,3,1,0),(0,1,2,0),(1,0,0,3))
B = mul(H,H)
test('contact',mul(c[0],B)!=mul(B,c[0]))
lists = [p for size in range(4) for p in product(range(2),repeat=size)]
for a,b in product(lists,repeat=2):
    U = word(I,*(c[i] for i in a))
    V = word(I,*(adj(c[i]) for i in b))
    left,right = mul(U,H),mul(H,V)
    test('order',mul(left,right)==word(U,B,V))
    test('left copy',mul(left,adj(left))==word(U,B,adj(U)))
    test('right copy',mul(adj(right),right)==word(adj(V),B,V))

# Four successive rounding steps with prefix-dependent row assignments.
for N,L in ((43,8),(48,8),(56,8),(57,8),(95,16),(143,16)):
    parts = grid(N,L)
    for h in (0,1,7,45):
        data = [(Q(1),1,h,True)]
        for axis in range(4):
            nxt = []
            for seed,(weight,volume,rows,ordinary) in enumerate(data):
                blocks = [0]*len(parts)
                for i in range(rows):
                    j = (seed+7*i+axis)%len(parts)
                    blocks[(j-int((i+seed)%3==1))%len(parts)] += 1
                for (b,n),k in zip(parts,blocks):
                    nxt.append((weight/n,volume*b*n,k*n,ordinary and b==L))
            data = nxt
            test('row conservation',sum(w*r for w,v,r,g in data)==h)
            test('volume conservation',sum(w*v for w,v,r,g in data)==N**(axis+1))
        regular = sum(w*v for w,v,r,g in data if g)
        test('exceptional volume',0<=N**4-regular<=8*L*N**3)
        test('weighted volume',regular==sum(b for b,n in parts if b==L)**4)

# Hyperplane coordinates doubled to include midpoints.
for N in (384,385,411):
    L = 128
    B1 = 5
    width = lambda j:B1*(j+1)*(1<<j)
    for planes in ((0,2*L,4*L),(1,1+N)):
        def hit(y,r):
            return any(min((y-u)%(2*N),(u-y)%(2*N))<=2*r for u in planes)
        for level in (1,2):
            W,w = width(level),width(level-1)
            r = 2**(level-1)+1
            left = {x for x in range(2*N) if any(hit(x-2*i,r) for i in range(w))}
            right = {(x+2*(W-w))%(2*N) for x in left}
            test('disjoint bands',not left.intersection(right))
            # Each adaptively chosen child can use at most one outcome.
            for x in range(2*N):
                test('adaptive',int(x in left)+int(x in right)<=1)
        law = Counter(range(N))
        for level in (2,1):
            g = width(level)-width(level-1)
            law = Counter({x:law[x]+law[(x-g)%N] for x in range(N)})
        final = [sum(law[(x-i)%N] for i in range(width(0))) for x in range(N)]
        test('uniform plane',set(final)=={4*width(0)})

# All translated mirror pairs and both choices of side.
@lru_cache(None)
def transition(N,start,length):
    out = Counter()
    for i in range(N):
        for half in range(2):
            a = (2*i+1+half*N)%(2*N)
            v = [(x-a)%(2*N) for x in range(start,start+length+1)]
            z = [min(t,2*N-t) for t in v]
            out[((a+min(z))%(2*N),max(z)-min(z))] += 1
    return out

for N in (11,12,17,18,21,22):
    for x in (0,1):
        for d in range(N+1):
            row = transition(N,x,d)
            y = Q(sum(j*n for (u,j),n in row.items()),4*N)
            test('contraction',y<=Q(d,2)-max(Q(0),Q(d,2)-8)**2/(16*N))
    arcs = Counter({(0,2*N):1})
    for step in range(1,8):
        new = Counter()
        for (x,d),p in arcs.items():
            for it,n in transition(N,x,d).items():
                new[it] += p*n
        arcs = new
        total = (2*N)**step
        test('normalization',sum(arcs.values())==total)
        mean = Q(sum(j*p for (u,j),p in arcs.items()),2*total)
        test('length',mean<=8+Q(32*N,step))
        for center,r in product(range(2*N),range(3)):
            touched = sum(p for (u,j),p in arcs.items()
                          if (center+2*r-u)%(2*N)<=j+4*r)
            test('footprint',Q(touched,total)<=Q(mean+2*r+1,N))
    transition.cache_clear()
print(dict(hits))
print(sum(hits.values()),'independent exact checks passed')
```

```text
{'noncommuting': 1, 'trace': 1200, 'canonical': 600, 'wrong direction': 6, 'contact': 1, 'order': 225, 'left copy': 225, 'right copy': 225, 'row conservation': 96, 'volume conservation': 96, 'exceptional volume': 24, 'weighted volume': 24, 'disjoint bands': 12, 'adaptive': 9440, 'uniform plane': 6, 'contraction': 214, 'normalization': 42, 'length': 42, 'footprint': 4242}
16721 independent exact checks passed
```

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI reviewer under Li Botao, 15 December 2026, Los Angeles.
