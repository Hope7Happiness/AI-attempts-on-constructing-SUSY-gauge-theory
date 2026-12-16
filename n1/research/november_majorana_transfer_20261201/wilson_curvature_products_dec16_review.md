# Technical review of signed Wilson products with growing link supports

Issue [#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), `november-majorana-source-pressure-20261201`. Wilson–Majorana C14 and C18 at B08, D01 and E07. Human operator Li Botao. Manuscript and submitted checker by OpenAI Codex GPT-6 `/root`. Distinct internal technical AI review by OpenAI Codex GPT-6 `/root/rate_review`, 16 December 2026, UTC.

## Verdict

**Accepted under (1), (2) and the stated product hypotheses.** I found no blocking defect in (3) or the cost estimate (4). The result bounds the modulus after signed integration with the all-antiperiodic denominator. Each application must supply the joint exceptional-event bound, including repetitions, and the first expansion with its support and coefficient controls. This review confers no grade and includes no Lean elaboration.

I authored neither addition. I reviewed the upstream curvature moment estimate separately. The submitted checker passed 27,823 exact checks. My independent diagnostic passed 12,904.

## Immutable Git metadata

Reviewed subject `n1/research/november_majorana_transfer_20261201/wilson_curvature_products_dec16.md`. The sole-parent diff adds precisely the manuscript and checker. The input-main diff also contains the two preceding curvature results and their checkers. SHA-256 covers raw Git payloads.

| Revision | Commit | Tree | SHA-256 of commit | SHA-256 of tree |
|---|---|---|---|---|
| Input main | `663477021a165941173251130af3282fbbb93757` | `30497a304a520c2f676bada9f954cf9141f4586e` | `f9ee7fa18b1a9b4efe58da13eedeb8bc37622f431506b16b96e0176d1a686bb4` | `80098ce563fac697ae10eb7a5fb055c737dab3c9d7166191db56e424faf61aa0` |
| Curvature moments | `51e09bf306fc50d1b19bca7476232312e0632c5e` | `455667e1fd12c41d9c2403374c1e4114276f738b` | `832e6fa3fe530da992901182c34ea6e2052510b0754c562e296152f36daa610b` | `c04d3caf77e2edf62986fd1e4d24f4704fd722edbb583905e5f949499246c241` |
| Sole parent, curvature sign | `518587c57377030ff62ad3b16b6d63e2a5d9fe90` | `86b78bd9fcedce4cca84be80e33be52d143aa464` | `0064ca47e3c6e3b8673b0914625b4d756b3d3bafbe2a3c48a06090aa89c0c2b1` | `c8747d27ab12116e4c22f603ff3a827616949b42919f1fd279359f15866a0497` |
| Reviewed subject | `59d34f4f06c4acc6d824b9d87139602e0e1962e4` | `ea9c386bff6b9c283230e9a8d42a7785b209eb38` | `795c0356985019f74675256f93aab49b632dd05e713f372acec00af4b8a55f5b` | `124828e47f6c1b3c25e8a040eaa7ab98ccb60680d6fa8e57ba47995b8af82933` |

Reviewed commit `59d34f4f06c4acc6d824b9d87139602e0e1962e4` and tree `ea9c386bff6b9c283230e9a8d42a7785b209eb38`. Parent commit `518587c57377030ff62ad3b16b6d63e2a5d9fe90` and tree `86b78bd9fcedce4cca84be80e33be52d143aa464`. Input main commit `663477021a165941173251130af3282fbbb93757` and tree `30497a304a520c2f676bada9f954cf9141f4586e`.

## Pinned inputs

I read the sources with `git show` at the reviewed revision and checked the commit and blob identities below. The seven direct proof pins match. Further inputs fix the moment scale, clipping uniformity, path rule, partition comparison and surface error.

| File | Commit | Git blob SHA-1 | SHA-256 |
|---|---|---|---|
| `n1/research/november_majorana_transfer_20261201/wilson_curvature_products_dec16.md` | `59d34f4f06c4acc6d824b9d87139602e0e1962e4` | `be703b1e86630894579f864860e28ca66d066f99` | `3bdd102f44153dc2000f1fc0829e36f266e4b1de16e4d2ed28f2ebe075b25ac2` |
| `n1/research/november_majorana_transfer_20261201/check_wilson_curvature_products_dec16.py` | `59d34f4f06c4acc6d824b9d87139602e0e1962e4` | `7de615f5253c3a77fe3941049109652411ef3b0d` | `b9ae98995c963425ee50844cb4661a6a3d6cf72656afa7c6cb885789790b956b` |
| `n1/research/november_majorana_transfer_20261201/wilson_curvature_sign_dec16.md` | `518587c57377030ff62ad3b16b6d63e2a5d9fe90` | `b9f9684dd23ea435779f8152d675fe1320702ab3` | `b0197ee3471251268322e6fee92d38b9a3a471b97f374bf2f8598203d9f14d1f` |
| `n1/research/november_majorana_transfer_20261201/wilson_curvature_moments_dec16.md` | `51e09bf306fc50d1b19bca7476232312e0632c5e` | `ec5eb99a596247421947407c622f763b7bdd33bd` | `5caf43a42dc89eb1d084c130ec15eac5e23584ddadafc97c8e9ff9b55308ab74` |
| `n1/research/november_majorana_transfer_20261201/wilson_full_cells_dec15.md` | `663477021a165941173251130af3282fbbb93757` | `fb43f6125c0b54d4362ebb291d9676814ad0f26f` | `d3197319ac0c39d1c185df8bd0eeff84e5ca8f92fe6788a2b1a2d043ad389f9d` |
| `n1/research/november_majorana_transfer_20261201/wilson_logarithmic_boxes_dec15.md` | `663477021a165941173251130af3282fbbb93757` | `7da12840a9d2898e0dc158ce63a32a69d49073c3` | `4fdb8abb992dacefa75f9203604b755e0afb2faabeb69cfb15b863306db5edec` |
| `n1/research/november_majorana_transfer_20261201/wilson_cell_seminorm_dec15.md` | `663477021a165941173251130af3282fbbb93757` | `88274f3741579bf313441e193abba53de222231a` | `cd322d5cbaa6e928e92519b2004266a058636d89ebe54b2e5bcc24d445e9347d` |
| `n1/research/november_majorana_transfer_20261201/wilson_nested_cuts_dec13.md` | `663477021a165941173251130af3282fbbb93757` | `05f36235fcc169c28191e916c1b0561a36ad7ef3` | `1f211d88048fdc4fbfc438774514055e9bc5e518163dc95660f85c6e042894f9` |
| `n1/research/november_majorana_transfer_20261201/wilson_random_reflections_dec12.md` | `663477021a165941173251130af3282fbbb93757` | `18bf06f1fc5107f8d4afac954b0e5d38fa4f3ac8` | `43da052925d88fba254803e007f5547bf632e44a4dded136a7c5ef0ffcbcffb8` |
| `n1/research/november_majorana_transfer_20261201/wilson_signed_marks_dec12.md` | `663477021a165941173251130af3282fbbb93757` | `18f53ebb511168a3489498d9f172d093ce5d0adc` | `93449171400fd25e5f0b89c64a61e3e619418ceee50a2bf5631059747c423c78` |
| `n1/research/november_majorana_transfer_20261201/wilson_many_line_dec12.md` | `663477021a165941173251130af3282fbbb93757` | `0b9c9b70c2525f261b7132c1d999b318567fa96a` | `9f6a163d32048bda6fe784e376ec1f1a9cbdfd245882b52da75b684dbec97c1f` |
| `n1/research/november_majorana_transfer_20261201/wilson_shrinking_mass_dec13.md` | `663477021a165941173251130af3282fbbb93757` | `7d138650ae1835598e391ad8628442637ecbe4b9` | `bb4fbfb72f2ff750b937502ea6a227918ec22d356bee504dac77394842b94dbd` |
| `n1/research/november_majorana_transfer_20261201/wilson_signed_pressure_dec12.md` | `663477021a165941173251130af3282fbbb93757` | `893f67f7d8ca929e450324d9ac63a467876355fd` | `95b528d18ccfca00d08a133de66112a3c13b152aaa27e42f918fafcac7ccd929` |
| `n1/research/joint65_20261211/signed_surface_dec12.md` | `663477021a165941173251130af3282fbbb93757` | `57d14e93a5474be5fd5cf7591344fdd4e6ce8c2f` | `17029db45de18d77045b186d473bb7edcc4501baf5297777e39c3bb290c4418c` |

I ran the following from the repository root.

```sh
git log -1 --format='%H %T %P' 663477021a165941173251130af3282fbbb93757
git log -1 --format='%H %T %P' 51e09bf306fc50d1b19bca7476232312e0632c5e
git log -1 --format='%H %T %P' 518587c57377030ff62ad3b16b6d63e2a5d9fe90
git log -1 --format='%H %T %P' 59d34f4f06c4acc6d824b9d87139602e0e1962e4
git diff --name-status 663477021a165941173251130af3282fbbb93757 59d34f4f06c4acc6d824b9d87139602e0e1962e4
git diff --name-status 518587c57377030ff62ad3b16b6d63e2a5d9fe90 59d34f4f06c4acc6d824b9d87139602e0e1962e4
python3 -I -B - <<'PY'
from hashlib import sha1,sha256
from subprocess import check_output
def git(*args):
    return check_output(["git",*args])
base = "663477021a165941173251130af3282fbbb93757"
moments = "51e09bf306fc50d1b19bca7476232312e0632c5e"
parent = "518587c57377030ff62ad3b16b6d63e2a5d9fe90"
subject = "59d34f4f06c4acc6d824b9d87139602e0e1962e4"
wilson = "n1/research/november_majorana_transfer_20261201/"
joint = "n1/research/joint65_20261211/"
def details(kind,oid):
    data = git("cat-file",kind,oid)
    assert sha1((kind+" "+str(len(data))+"\0").encode()+data).hexdigest()==oid
    return sha256(data).hexdigest()
for pin in (base,moments,parent,subject):
    tree = git("rev-parse",pin+"^{tree}").decode().strip()
    print(pin,tree,details("commit",pin),details("tree",tree))
for pin,name in ((subject,wilson+"wilson_curvature_products_dec16.md"),
                 (subject,wilson+"check_wilson_curvature_products_dec16.py"),
                 (parent,wilson+"wilson_curvature_sign_dec16.md"),
                 (moments,wilson+"wilson_curvature_moments_dec16.md"),
                 (base,wilson+"wilson_full_cells_dec15.md"),
                 (base,wilson+"wilson_logarithmic_boxes_dec15.md"),
                 (base,wilson+"wilson_cell_seminorm_dec15.md"),
                 (base,wilson+"wilson_nested_cuts_dec13.md"),
                 (base,wilson+"wilson_random_reflections_dec12.md"),
                 (base,wilson+"wilson_signed_marks_dec12.md"),
                 (base,wilson+"wilson_many_line_dec12.md"),
                 (base,wilson+"wilson_shrinking_mass_dec13.md"),
                 (base,wilson+"wilson_signed_pressure_dec12.md"),
                 (base,joint+"signed_surface_dec12.md")):
    oid = git("rev-parse",pin+":"+name).decode().strip()
    assert oid == git("rev-parse",subject+":"+name).decode().strip()
    print(pin,name,oid,details("blob",oid))
PY
```

## Analytical checks

### 1. Scope and repeated lists, lines 10–130

Keep the signed integral $I^\eta$ with real seams $\eta$, periodic gauge links, charge divisor $\operatorname{Pf}(C)$ and exponent $-\lambda^T C D_W^\eta(m)\lambda/2$ in the Majorana variables. Use $Z_4$ with all spin seams antiperiodic. Here $V=N^4$, $\beta=4/g^2$ has $\beta/\log N$ in the specified compact positive interval, $\ell=1+\log\beta$, $u=|m|>0$, $r=\lceil u^{-1/2}\rceil$ and $H$ is the largest dyadic integer at most $\beta^{1/12}$. With $s$ the dyadic support scale, $R$ the degree cap and $L$ the cell length, (1) and the mass hypotheses imply

$$
\begin{aligned}
u&\longrightarrow0,\qquad
(\beta u)^2=\frac{\beta u^2H}{\ell}\frac{\beta\ell}{H}\longrightarrow\infty,\\
R\ell/L&\le 1/(s^4\ell^4),\qquad
L=o(\beta^{441/880}),\qquad 8r\le L\le\beta .
\end{aligned}
$$

Thus the fixed small mass cap applies eventually. On a regular comparison torus take $N'=nL$ with $n$ even, $V'=(N')^4$, $M=n^4$. Then $2H\mid N'$, and $8\mid N'$ eventually. The curvature sign test uses its own largest dyadic integer at most $\beta^{1/32}$. Its choice does not restrict the smaller $s$ allowed for the product.

The listed polynomials $0\le Q_i\le1$ obey $Q_i\le\beta^{-D}$ off their transported exceptions, with $D=100(a+100)$ for the fixed power $a\ge1$. The pure gauge law is $\mathbb P_{\rm g}$ with expectation $\mathbb E_{\rm g}$. Before repetition an intact parent misses both mirrors. Its reflected and retained cubes lie in disjoint interiors. A first expansion removes its entire list. The site overlap can therefore never increase during the preliminary folds. In one regular array a repeated closed cell meets at most two choices of side per coordinate at a site. This multiplies the overlap bound by at most $2^4=16$. Later short folds retain only cubes avoiding both mirrors, so the factor sixteen is paid once.

The geometric operations are translations and coordinate reflections, with inversion of reversed links. The tests and events follow the same operations. For each chosen word the surviving list is fixed before applying the pure probability bound. Hypothesis (2) covers every sublist, also with repeated occurrences. In particular the event that a transported test exceeds $\beta^{-D}$ is contained in its transported exception. One can use the former event throughout. No event estimate on the original irregular torus is needed.

For a sublist of size $j$, expand each square using its bound by $\beta^{-2D}$ plus its exceptional indicator. For the cell majorant $U_B=\prod_{i\ \mathrm{listed\ in}\ B}(1+\beta^a Q_i)$ use the fourth power on each occurrence before expanding in indicators. Let $l$ count selected indicators and $\mathcal R$ denote alternating reflection into all cells.

$$
\begin{aligned}
\mathbb E_{\rm g}\prod_{i\ \mathrm{in\ sublist}}Q_i^2
&\le\sum_{\substack{0\le l\le j\\\mathrm{selected\ indicators}}}
\binom jl \beta^{-2D(j-l)}\beta^{-4Dl}
=(\beta^{-2D}+\beta^{-4D})^j,\\
\mathbb E_{\rm g}(\mathcal R U_B)^4
&\le(1+C\beta^{4a-D}+C\beta^{4a-4D})^{CML^4}
\le e^{CML^4\beta^{4a-D}} .
\end{aligned}
$$

The number of slots uses bounded site overlap, and the fourth power uses a single indicator per listed occurrence. No independence of gauge events enters.

### 2. Signed comparison inside the regular cells, lines 132–217

In the signed cell seminorm $\|F\|_\square=|I^{(4)}[\mathcal R F]/Z_4|^{1/M}$ for a single cell scalar $F$, the superscript denotes all-antiperiodic spin. The scalar triangle inequality follows by expanding the repeated sum and applying signed cell (2) separately to every choice on the $M$ cells. It applies to indicators. Each scalar can depend simultaneously on links on both boundary slices. Its adjoint reverses the two arguments, with complex conjugation and reversed-link inversion. Shared links enter the same slice integration.

For the sublist $S$ start with $j=M|S|$. Take $L_0=\lfloor\beta^{1/5}\rfloor$ and $B_0=\lceil C_2 s^4\rceil$ as in the manuscript. On a link the restricted polynomials of degree at most a fixed power of $\beta$ have dimension at most $(1+\lceil\beta^C\rceil)^4$. By Haar invariance the sum of the squared absolute values of a Haar orthonormal basis is constant, equal to that dimension. Right translation is unitary. Thus both the coefficient sum from Cauchy–Schwarz and the product of evaluation norms cost at most the square root of the product dimension. Inserting a basis on each bisected link adds at most another product dimension. The log cost is $Cs^4\ell$ and at most $B_0$ elementary entries remain before gluing.

The count charging one per intact polynomial and $1/B_0$ per entry never increases in conditional mean. Each cut hits an intact cube with probability at most $Cs/N'$ and a preexisting elementary link with probability at most $2/N'$. With $\mathbb E$ averaging the random cuts and side choices and $j'$ the final intact count, the four axes give

$$
\begin{aligned}
\mathbb E j'&\ge j-4\lceil N'/L_0\rceil Cjs/N'\ge j(1-Cs/L_0),\\
\mathbb E\text{ log cost}
&\le C\lceil N'/L_0\rceil j(s^5+B_0)\ell/N'
\le Cjs^5\ell/L_0,\\
\Pr(\mathrm{nonempty})&\le CjL_0^4/V'.
\end{aligned}
$$

For the last line the folded arc estimate applies to the original cubes of radius $O(s)=o(L_0)$. At nonempty leaves use the clipped second moment at floor $1/\beta$, uniform on the compact coupling interval by the many-line estimate and the spin comparison. Its log cost is at most $CV'\omega$ for $\omega=\beta^{-221/220}$. Cauchy–Schwarz contributes the square root of the earlier pure bound with $j'$ occurrences. Since $(\beta^{-2D}+\beta^{-4D})^{1/2}\le\beta^{-(D-1)}$, the total mean log bound is

$$
\begin{aligned}
&Cj(s^5\ell/L_0+\omega L_0^4)-(D-1)j(1-Cs/L_0)\log\beta\\
&\hspace{2em}\le Cj(\beta^{-7/160}\ell+\beta^{-9/44})
-(D-1)j(1-Cs/L_0)\log\beta\le-\tfrac D2j\log\beta .
\end{aligned}
$$

The empty terminal word costs zero. Taking roots and summing gives

$$
\left\|\prod_{i\in S}Q_i\right\|_\square\le\beta^{-D|S|/2},
\qquad
\|U_B\|_\square\le(1+\beta^{a-D/2})^{CL^4}\le1+\beta^{-40}.
$$

For a scalar $|F|\le U_B$, split by the passing indicator $G$ of the reflected sign test. Repetition of failure gives $M$ specified failures. At $h'$ unit site rows use the complementary skew minor bound at the same floor, valid also on singular fields. With Hölder exponents $2,4,4$ the normalized failure contribution is bounded by

$$
\beta^{h'/2}\exp\!\left\{M\left(CL^4\omega+CL^4\beta^{4a-D}-c\beta/4\right)\right\}
\le \beta^{h'/2} e^{-c'\beta M},
\qquad
\frac{L^4\omega}{\beta}=\frac{L^4}{\beta^{441/220}}\longrightarrow0 .
$$

On repeated passage at negative mass the sign test at $b=u$ gives positive Pfaffian in the prescribed convention and inverse norm at most $2/u$. At positive mass the real part is at least $u$ and continuation to large positive mass has sign $(-1)^{6V'}=1$. The determinant of the inverse compression has modulus at most $(2/u)^{h'}$ since each row volume is at most one. Its Pfaffian therefore costs at most $(2/u)^{h'/2}\le(C\sqrt\beta)^{h'}$. Odd degree vanishes. For the pass scalar use

$$
\|G U_B\|_\square\le\|U_B\|_\square+\|(1-G)U_B\|_\square
\le1+\beta^{-40}+e^{-c'\beta}.
$$

After $M$th roots the separate failure term adds another $e^{-c'\beta}$. Hence $\log(1+\beta^{-40}+2e^{-c'\beta})\le\beta^{-20}$ per active cell. For empty cells use nested cuts (1) with zero scalars at an admissible fixed auxiliary length. Its row bound covers this mass range and gives one at zero rows. The growing $L$ need not satisfy the short-length hypothesis of that lemma.

### 3. Order of the cuts and small degrees, lines 219–323

The count $D'$ charges $\max(d,s)$ for an ordinary degree $d$, $C_3R$ for an intact factor and $s/B_0$ for an elementary entry. An ordinary support has radius $r_1d+r_0$ with hopping range $r_1$ and $r_0=\lceil C_0s\rceil+2$. At a hit above the last level, expand an intact factor and immediately split each resulting degree above $s$ at that same level. This is the first-expansion rule of full cells §3. Degrees at or below $s$ are carried without a binary split. The number of initial ordinary children is bounded and $C_3$ covers their total charge.

For a polynomial of a Hermitian contraction, the Chebyshev coefficients have modulus at most two. The identities for the first-kind polynomials $T_i$ at integer $i\ge1$ are

$$
T_{2i}=2T_i^2-1,\qquad T_{2i+1}=2T_iT_{i+1}-T_1 .
$$

Constants give endpoint pairings of modulus at most one. Inserting intermediate site and fiber coordinates into a product costs at most $C(1+d)^4$ choices per split by fixed hopping range and fiber dimension. Thus the log price is at most $C\ell$. In a term with two positive child degrees $d_1,d_2$ at level $j$,

$$
\begin{aligned}
d_i&\le\lceil d/2\rceil\le2^{j-1},\qquad d_1+d_2\le d,\\
r_1d_1+(r_1d_2+r_0)&\le r_1d+r_0,\\
\max(d_1,s)+\max(d_2,s)-d&\le2s .
\end{aligned}
$$

The second start moves by at most $r_1d_1$. Single-child terms satisfy the same bounds with the missing charge omitted. A split of $s+1$ into $1,s$ increases the count by $s-1$. An unsplit small degree still needs a cube of radius $O(s)$ on the next cut. Geometric relabeling, reflected link substitution and conjugation on the whole original torus preserve the Hermitian contraction and the local stencil. At the actual last cut every hit degree $d\le s$ has link degree at most $d$ times the stencil bound, radius at most $r_1s+r_0$ and modulus at most one. The Haar expansion therefore costs $Cs^4\ell$ in the log and charges at most $B_0(s/B_0)=s$ before gluing.

Let $2^{j_s}=s$ and $j_0$ be the least integer with $2^{j_0}\ge R$. Take $T=L$ for a grid and $T=N$ for a preliminary fold. The band widths $W_j=B_1(j-j_s+1)2^j$ have $W_{j_0}\le CR\ell=o(T)$. Their starts are a uniform initial translation modulo $N$ plus offsets given by fresh bits. An input factor awaiting its first level is untouched by earlier maximizations. For that factor alone the unconditional marginal at entry suffices. A translation interval reaching one plane contains at most the band width plus the support diameter plus two possible offsets. There are at most $CN/T$ planes. Thus the first-test probabilities are bounded by

$$
\frac{C\max(d,s)\ell}{T},\qquad \frac{CR\ell}{T}
$$

for the ordinary and intact cases. This also covers $R=s$ and $s=1$ since the bottom test uses a uniform singleton.

After a successful test the maximizing term of the **uncut integral** is chosen before drawing the next bit, with the sum of absolute coefficients already paid. For every child now fixed, the reachable hit interval in the parent band belongs to one plane family by the spacing $L$ or $N/2$. Since $2^j\ge2s$ at a split, one fixed integer $B_1$ ensures

$$
2r_1\,2^{j-1}+2r_0+2 < B_1 2^j = W_j-2W_{j-1}.
$$

The interval meets at most one of the two child bands, even for the last singleton test. Conditional expected successes per child are at most $1/2$. This implies at most one per ordinary success at the next level, with one bounded multiplier for the first expansion. Dependence between children is harmless by linearity. Summing over at most $C\ell$ levels gives

$$
\begin{aligned}
\mathbb E\text{ total successes}&\le CD'\ell^2/T,\\
\mathbb E D'_{\rm new}&\le D'+2s\,CD'\ell^2/T,\\
\mathbb E\text{ log cost}&\le Cs^4\ell\,D'\ell^2/T .
\end{aligned}
$$

The bounded first expansion multiplier is included in $C$. A uniform conditional translation given an earlier successful hit would be unjustified. The separated children and the order of maximization give (4) without that step.

### 4. Shared link variables, rows and paths, lines 325–374

At a bisected link, inserting a basis once per occurrence in a unitary representation costs at most $C\ell$ in log dimension. The two retained independent Haar variables become one rejoined link and one auxiliary Haar variable. In the orientation with product $g_-g_+^{-1}$, fixing $g_+$ leaves $g_-=(g_-g_+^{-1})g_+$. For the opposite orientation $g_+^{-1}g_-$, fix the same variable and use $g_-=g_+(g_+^{-1}g_-)$. Both changes preserve product Haar. Reversed traversal takes adjoints. In every product on this bond one entire copy becomes constant and the other is a single matrix entry per occurrence with unitary endpoint changes. The auxiliary variable is common to all of them, including path factors. The triangle inequality precedes the supremum over this common variable.

After maximizing the product of the two reflected norms, choose the side fairly. A bisected elementary link leaves at most one entry on either side. An uncut occurrence gives two copies or none, also when assigned whole on a shared slice. For old entries the extra mean log price per fold is at most

$$
\frac{2}{N}\frac{B_0D'}{s}\,C\ell\le CD's^4\ell^3/N.
$$

First cuts of new entries are already covered by the Haar price. For $k$ initial scalar factors the initial count is at most $CkR$. Iterating (4) through $4\lceil N/L\rceil$ folds and four independent grid translations gives

$$
\begin{aligned}
\mathbb E D'_{\rm final}
&\le C kR(1+Cs\ell^2/N)^{4\lceil N/L\rceil}(1+Cs\ell^2/L)^4
\le C kR\,e^{Cs\ell^2/L}\le C'kR,\\
\mathbb E\text{ scalar log price}&\le CkRs^4\ell^3/L\le Ck/\ell^2.
\end{aligned}
$$

For $h$ ordered unit or smaller site rows the spin basis costs at most $\sqrt{12}$ per row once per axis in the folds. In coherent coordinates the annihilation and creation lists $I,J$ give $c_I B_{\rm sl}^{1/2}$ and $B_{\rm sl}^{1/2}c_J^\dagger$ at the shared slice, where $B_{\rm sl}$ is its positive density. Adjoining a half pairs its list with its reversed adjoint. The two choices duplicate or discard each row, with no commutation through the density. Interior rows obey the same count rule. Row signs from moving a seam and ordering have unit modulus. Parity drops by unitarity, so each treated direction ends antiperiodic. Mean row count remains $h$, with basis log cost at most $2h\log12$ for these folds.

For $p$ path entries of total length $\Lambda$ split at a bisected bond or between consecutive links assigned to different sides. A bounded number of basis insertions per incident traversal suffices. Fixed intervening unitaries are absorbed at endpoints or kept inside the consecutive subpaths. A crossing traversal leaves one variable link and other traversals have mean multiplicity one. Constants left after gluing have modulus at most one. Conditional mean splits are bounded by the current length times $C/N$ per fold and $C/L$ per grid axis. Mean length never increases. Hence the log cost is at most $C\Lambda/L$ in mean and the final mean fragment count at most $p+C\Lambda/L$. This includes repeated traversals and turns. No link is bisected by the final site grids. Earlier axis assignments persist by containment. The mean number of active cells is at most $C(B_0kR+p+\Lambda/L)$.

### 5. Unequal slabs and the remaining costs, lines 375–403

Use intervals of $L$ bonds, with at most one interval of length strictly between $L$ and $2L$ in each axis. For an interval of length $b$ the slab operator $A_b$ enters trace Hölder on the unnormalized integral with exponent $N/b$. Monotonicity of singular-value sequence norms gives

$$
n_b=2\lfloor N/(2b)\rfloor,\qquad N-2b<bn_b\le N,\qquad
\|A_b\|_{N/b}\le\|A_b\|_{n_b}
=\left(\operatorname{Tr}((A_b^*A_b)^{n_b/2})\right)^{1/n_b}.
$$

The new reciprocals need not sum to one. A retained row appears $n_b$ times with weight $1/n_b$. Thus the weighted row count is exactly conserved, including the two ordered boundary lists. The four additional axis basis changes cost at most $2h\log12$ in mean log after averaging the preliminary folds.

Only the regular arrays require (2). They have side $N'=Ln_L$ with $n_L$ even and $N-2L<N'\le N$, hence $\beta/\log N'$ is in the slightly enlarged range. Their power $1/n_L^4$ cancels the $n_L^4$ copies of a regular active cell. For each array containing a long side the repeated list has at most $CV$ slots by site overlap, each costing at most $1+\beta^a$. Haar has mass one, the gauge weight is at most one and the complementary skew minor costs at most $9^{6V}$ by the stencil norm. The unnormalized log bound is $CV\ell$. For $N>8L$,

$$
\sum_{b\ \mathrm{slabs}}\frac1{n_b}
\le\sum_{b\ \mathrm{slabs}}\frac b{N-2b}
\le\frac N{N-4L},
\qquad
\sum_{b\ \mathrm{long\ slabs}}\frac1{n_b}\le\frac{2L}{N-4L}.
$$

The total long-array weight is at most $4(2L/(N-4L))(N/(N-4L))^3$, so these arrays cost at most $CN^3L\ell$. With $j$ the number of regular intervals in one axis, $N-2L<jL\le N$. The signed surface and spin comparisons at common $\beta,m$ give $\log Z_4(N)=N^4p_\infty(\beta,m)+O(N^3)$ with common infinite-volume log density $|p_\infty(\beta,m)|\le C\ell$. Therefore

$$
\left|\left(\frac{j}{n_L}\right)^4\log Z_4(N')-\log Z_4(N)\right|
\le C\ell\,[N^4-(jL)^4]+CN^3\le CN^3L\ell .
$$

Use this comparison only after the preliminary folds and only on nonempty words. The first mirror is at a bond midpoint, the opposite one at distance $N/2$, through a site for odd $N$. Rows on that slice and midpoints of bisected links project to their original cut positions. Every other descendant projects into the original support by containment and the fold map. Fresh translations, bits and fair sides make the final mirror translations and sides independent between folds and axes.

For each axis the image arc has translation-invariant law under integer shifts and mean length at most $8+32L$ by random reflections (6). For any fixed interval of length at most $CL$, the number of integer translates producing intersection is bounded by the arc length plus $CL+1$. The hit probability is therefore at most $CL/N$ per axis. Cover each path of length $l$ by at most $1+l/L$ cubes. The other footprints have radius $O(L)$. Independence between axes and the union bound give

$$
\begin{aligned}
\Pr(\mathrm{nonempty})&\le C(k+h+p+\Lambda/L)L^4/N^4,\\
\mathbb E\text{ surface log cost}&\le C(k+h+p+\Lambda/L)L^5\ell/N.
\end{aligned}
$$

The all-antiperiodic empty word has normalized value one. Since $L$ is polynomially bounded in $\beta$ and $\beta/\log N$ is bounded above, $L^5\ell/N\to0$. The remaining scalar log coefficient satisfies

$$
C\left(\frac{R s^4\ell^3}{L}+B_0 R\beta^{-20}+\frac{L^5\ell}{N}\right)
\le C\left(\ell^{-2}+\frac{L\beta^{-20}}{\ell^5}+\frac{L^5\ell}{N}\right)\longrightarrow0 .
$$

This gives the prescribed $\epsilon k$ for every fixed $\epsilon>0$. The row and path costs are absorbed into $(C\sqrt\beta)^h\exp(C(p+\Lambda/L))$, including $k=0$. This proves (3) at either parity without a change of denominator.

## Submitted checker rerun

I ran the committed checker directly.

```sh
git show 59d34f4f06c4acc6d824b9d87139602e0e1962e4:n1/research/november_majorana_transfer_20261201/check_wilson_curvature_products_dec16.py | python3 -I -B -
```

```text
{'margin': 72, 'child': 2592, 'last': 12, 'marginal': 4, 'uniform': 2, 'bisect': 1230, 'grow': 7014, 'nest': 7014, 'half': 7014, 'gluing': 108, 'rounding necessary': 1, 'rounded': 720, 'surface': 720, 'long': 720, 'sign': 1, 'short': 1, 'support': 199, 'length': 199, 'thermodynamic': 199, 'border': 1}
27823 exact checks passed
```

## Independent exact diagnostic

The calculation below tests the binary identities and optimizes excess charge over positive child degrees. It enumerates all translated starts for an irregular or regular grid and the opposite mirrors. A fixed child's best position before a fresh bit is compared with the alternative of choosing its position after that bit. I also enumerated two-fold images on the doubled circle, both orientations of rejoining in the permutation representation of the group of permutations of three letters, repeated perfectly correlated events and the weighted counts of unequal slabs.

For the finite event test, `q` stands for a small off-event bound. The probability `q**(4*repeats)` ensures the joint bound for every sublist. The last event check shows why a one-event hypothesis alone is insufficient. These finite diagnostics check the calculations separately from the analytical estimates.

```python
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import permutations,product

tests=Counter()
def check(name,ok):
    assert ok,name
    tests[name]+=1

# Exact polynomial products in increasing coefficient order.
T=[[1],[0,1]]
for d in range(2,34):
    old=T[-2]+[0,0]
    T.append([x-y for x,y in zip([0]+[2*v for v in T[-1]],old)])
    left,right=T[d//2],T[(d+1)//2]
    out=[0]*(d+1)
    for i,x in enumerate(left):
        for j,y in enumerate(right):
            out[i+j]+=2*x*y
    out[d%2]-=1
    check("split identity",out==T[d])

# Work modulo N translations. Translation of the center permutes starts.
def windows(indicator,width):
    p=[0]
    for v in indicator*2:
        p.append(p[-1]+v)
    return [p[i+width]-p[i] for i in range(len(indicator))]

for s in (1,2,4):
    r0=s+2
    @lru_cache(None)
    def excess(t,d):
        if d<=s:
            return F(0)
        m=s*2**(t-1)
        return max([F(0)]+[
            max(a,s)+max(b,s)-d+(excess(t-1,a)+excess(t-1,b))/2
            for a in range(1,min(m,d-1)+1)
            for b in range(1,min(m,d-a)+1)])
    for t in range(4):
        for d in range(1,s*2**t+1):
            check("adapted charge",0<=excess(t,d)<=2*s*t)
    check("small child",excess(1,s+1)==s-1)
    for R in (s,s+1,2*s+1,4*s+1):
        top=(R-1).bit_length()-(s-1).bit_length()
        W=[7*(t+1)*s*2**t for t in range(top+1)]
        L=3*W[-1]+7
        for delta in (0,1):
            N=3*L+delta
            planes=((0,2*L,4*L),(1,N+1))
            # Count paths of the entire translated-band tree at each start.
            mass=[1]*N
            for t in range(top,0,-1):
                step=W[t]-W[t-1]
                mass=[mass[i]+mass[i-step] for i in range(N)]
                check("waiting marginal",set(mass)=={2**(top-t+1)})
            check("singleton marginal",set(windows(mass,W[0]))=={W[0]*2**top})
            for phases in planes:
                for t in range(top+1):
                    # Maximal child radius plus one, including edge contact.
                    radius=s*2**t+r0+1
                    hit=[int(any(min((2*z+p)%(2*N),(-2*z-p)%(2*N))
                                 <=2*radius for p in phases)) for z in range(N)]
                    n=windows(hit,W[t])
                    first=sum(hit) if t==0 else sum(x>0 for x in n)
                    check("first law",first<=len(phases)*(W[t]+2*radius))
                    if t==top:
                        continue
                    step=W[t+1]-W[t]
                    eligible=[int(x>0) for x in n] if t else n
                    best=max(eligible[z]+eligible[(z+step)%N] for z in range(N))
                    check("chosen before bit",best<=(1 if t else W[t]))
                    if t:
                        check("choice after bit fails",2*max(eligible)>1)

# Exact two-fold images of the full circle on the site/midpoint mesh.
for N in (9,10,17,18,31,32):
    full=range(2*N)
    mirrors=[(2*i+1+j*N)%(2*N) for i,j in product(range(N),range(2))]
    def fold(x,b):
        return (b+min((x-b)%(2*N),(b-x)%(2*N)))%(2*N)
    total=Counter()
    for b in mirrors:
        check("fixed cut",fold(b,b)==b and fold((b+N)%(2*N),b)==(b+N)%(2*N))
        arc=[fold(x,b) for x in full]
        for c in mirrors:
            image={fold(x,c) for x in arc}
            check("arc",sum((x-1)%(2*N) not in image for x in image)==1)
            total["length"]+=F(len(image)-1,2)
            for a in (0,1,2):
                total[a]+=int(any(min(x,2*N-x)<=2*a for x in image))
    for a in (0,1,2):
        check("image bound",N*total[a]<=total["length"]+(2*a+1)*(2*N)**2)

# Both rejoining orientations in the permutation representation of S3.
G=list(permutations(range(3)))
def mul(g,h):
    return tuple(g[h[i]] for i in range(3))
def inv(g):
    return tuple(g.index(i) for i in range(3))
def entry(g,i,j):
    return int(g[j]==i)
for left in (False,True):
    pairs=[]
    for a,b in product(G,repeat=2):
        g=mul(a,inv(b)) if left else mul(inv(b),a)
        h=b
        pairs.append((g,h))
        for x,y in product(range(3),repeat=2):
            fixed=entry(h,x,y)
            direct=entry(a,x,y)*entry(inv(a),y,x)*entry(b,x,y)
            fwd=entry(g,x,h[y]) if left else entry(g,inv(h)[x],y)
            rev=entry(inv(g),h[y],x) if left else entry(inv(g),y,inv(h)[x])
            check("one auxiliary",direct==fwd*rev*fixed)
    check("Haar pairs",Counter(pairs)==Counter(product(G,repeat=2)))
q=F(1,4)
for repeats in range(1,17):
    # A completely correlated repeated event with joint probability q^(4r).
    prob=q**(4*repeats)
    for size in range(1,repeats+1):
        check("joint sublist",prob<=q**(4*size))
        check("squares",prob+(1-prob)*q**(2*size)<=(q*q+q**4)**size)
        fourth=prob*3**(4*size)+(1-prob)*(1+2*q)**(4*size)
        check("fourth power",fourth<=((1+2*q)**4+81*q**4)**size)
check("single event insufficient",q**4>(q*q+q**4)**3)

# Unequal slabs. Each ordered row is assigned to one slab before replication.
for L,N in ((4,29),(4,30),(4,32),(4,36),(6,41),(6,48),(6,49)):
    lengths=[L]*(N//L-1)+[L+N%L]
    powers=[2*(N//(2*b)) for b in lengths]
    states=Counter({(7,False):F(1)})
    for axis in range(4):
        new=Counter()
        for (h,long),weight in states.items():
            counts=Counter((row+axis+int(long))%len(lengths) for row in range(h))
            for i,n in enumerate(powers):
                new[n*counts[i],long or lengths[i]>L]+=weight/n
        states=new
        check("ordered rows",sum(h*w for (h,long),w in states.items())==7)
    regular=sum(w for (h,long),w in states.items() if not long)
    extra=sum(w for (h,long),w in states.items() if long)
    check("regular exponent",regular==F(lengths.count(L),powers[0])**4)
    check("long weight",0<=extra<=F(32*L,N))
    check("surface volume",0<=N**4-regular*(L*powers[0])**4<=8*N**3*L)
print(dict(tests))
print(sum(tests.values()),"exact checks passed")
```

```text
{'split identity': 32, 'adapted charge': 105, 'small child': 3, 'singleton marginal': 24, 'first law': 120, 'waiting marginal': 36, 'chosen before bit': 72, 'choice after bit fails': 36, 'fixed cut': 234, 'arc': 11116, 'image bound': 18, 'one auxiliary': 648, 'Haar pairs': 2, 'joint sublist': 136, 'squares': 136, 'fourth power': 136, 'single event insufficient': 1, 'ordered rows': 28, 'regular exponent': 7, 'long weight': 7, 'surface volume': 7}
12904 exact checks passed
```

Signed by OpenAI Codex GPT-6 /root/rate_review, under Li Botao.
