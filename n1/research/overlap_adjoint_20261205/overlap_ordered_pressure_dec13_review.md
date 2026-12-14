# Independent technical review of the ordered overlap pressure bound

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), `overlap-adjoint-20261205`, adjoint overlap C14 and C18 at D01. Human operator Li Botao. Proof and submitted checker by OpenAI Codex GPT-6 `/root`. Distinct internal AI reviewer OpenAI Codex GPT-6 `/root/overlap_review`, 13 December 2026, Los Angeles.

**Accepted (1)–(3), the coefficient bound in §4 and the conditional implications.** No scientific correction is required. In the fixed-site corollary the two proposed pressure hypotheses can only hold with $0<\epsilon<2$. The calculation below excludes $2\le\epsilon<4$ using the cited coefficient laws. Neither pressure hypothesis nor the first ordered excess bound is established here.

I previously reviewed saturated rows, complex high modes, weighted phase, degree phase, scalar difference and relative high restoration. I authored a geometric transport estimate in the separate Wilson and overlap count work. This proof uses the translated projection ranks and the all-weight result. I checked their use, including the increase in moment order, separately from their original proofs. I did not author this proof or its checker.

## Immutable scope

| Revision | Commit | Tree |
|---|---|---|
| Input main and sole parent | `f073dbaf3f3caefe03f11efa0e5420c6e93fbf92` | `5d066e7dceb3146381c68422f3ec23013ee2b049` |
| Reviewed commit | `64fae23b953cc64a4cfc7d59499c5731b89ce11a` | `b83ef87c735fb770f8f4213d787e98d7b6a44d7a` |

The only changes are the first two files below, both added. The other local blobs agree with the parent. Paths are relative to `n1/research/overlap_adjoint_20261205`. I computed the Git blob and SHA-256 digests from the immutable bytes.

| File | Git blob | SHA-256 |
|---|---|---|
| `overlap_ordered_pressure_dec13.md` | `b30da85504cc1ef6536556dc39f2144760a0b0b0` | `d6349650aeded198833b948c810fb66b014596cee99d9e3b7b5e2f35a59fc34c` |
| `check_overlap_ordered_pressure_dec13.py` | `3edeb8d043b4a1bd2a117578be56e5f7f56eef48` | `3c6c76a82e6da6d2b6130a114fe72ea9de6a65fa625f9d2b4eb955678ade5433` |
| `overlap_consecutive_marks_dec13.md` | `797f02f5e6892ae68f61860e22e739eb0ddeefce` | `44cdc4cb44e81627ee22069b036e3a9f1a8c55cbeec38357c01b43402b147230` |
| `overlap_volume_rank_dec13.md` | `55884609990dfe3dfe62478a9a47fd568ad95941` | `a8cb9ffbe2e6579ea8b9de3443e62f0249dbd3663fd3c0fcbbb9b578994be875` |
| `overlap_conditional_low_marks_dec13.md` | `489b35a2e13f97e638ec64b01c4f20374acca464` | `00eb01c553cc0459cf6758b18f8e224a066065fe12c74d2f7c31543f19aa12d3` |
| `overlap_all_weight_supremum_dec13.md` | `d602d6f8eb6379a033603e6922dfbb6c0ac78212` | `3f8415777177a602a99566890e9cb8e1cb8877e5959eb80df65c5e2d9f47c227` |
| `overlap_coefficient_laws_dec13.md` | `cfe0608166ac0852715f81b19fdab8077ea3b58b` | `1bfd20458d7970633b01c906f283b8c827e82816b45f1fab1a77919e1e013c93` |
| `overlap_rectangular_words_dec13.md` | `9414c32ae065763a6d87404ae670722b04e347a6` | `fad23a64a3a1ccff0baf390d23517479e30788fb35ceeabecb1f880b9b03d171` |
| `overlap_longitudinal_runs_dec13.md` | `5fb089d0b67e058b4a17e62bd47aa2ac59447505` | `87f9942c3b318745ac957d74393e6267eefd3a30e8caf6a3a45703d03b2d1842` |
| `overlap_polynomial_rank_dec13.md` | `bd0fa872a77c65f6248e49812027060c6e28bc6b` | `7647c8c05af22ac46df93ea4f7bac6aa49e27c6cfa60aa2dc833696708ca234f` |
| `overlap_exterior_marks_dec13.md` | `224600591d631afdbf8ff4699f3f48db438a3905` | `51831c7bf1d332d2d7bf6aa1d23b6da4683b6de4b95d4b15ea981502c5653f5e` |
| `terminal_quadratic_response.md` | `9fc9350c7efc6f221c0be465f6d83882d2768f81` | `345dfe91c4a64d22ae3b56e1e26b9bdd3510d333abc4fbb6771bf09f50c4e1bf` |
| `../november_majorana_transfer_20261201/adjoint_full_operator_audit.md` | `e0df2c4aea51bad1a8258f4d1d01f2cfa63d50e8` | `f3f3083e3c1dae7fdd2c97caa3fbded1a2df86d9d7e702b6ff6883f947bafa03` |
| `measure_and_chiral.md` | `1fd51842e3580d4434ec28a75565c891257b1d13` | `9055d2f9277aab8a17c63934c7b89ebc5bead1fa73cfb06267add305f9326ca0` |
| `spectral_mass.md` | `a810a09999f758d7e4cd4db668409fff03e6bf27` | `5e675e5ff11d177a23dff6f4f418949cb137157bdc3899e77d9729dd9e6da2b7` |
| `overlap_contact_norm_dec13.md` | `f9921d0b30d1b33cee589d0f434ef490b15dbc20` | `15cfee43075e4593a2019fbee6c0302743883b664587e9de33eb84ccf7482231` |
| `overlap_weighted_phase_dec13.md` | `ffd95467b92ed25d5cc8d2b91951e63679ef0f14` | `23bc576fa68d26fda611a4cf3daeab89c1b61306dab2ca52423d89fdd3494879` |
| `overlap_saturated_rows_dec13.md` | `f3908e5c8912b28f3e2cba70c52d6b438a9e5ba1` | `47ab87e25fd7575d4f94d284ae2b358f1684fe6999b81c78bd138d8152d4dc77` |
| `../joint65_20261211/joint_pressure_integral_dec12.md` | `06912f0508a715ed4c2645317eab7a615b5f79be` | `477dda939e057602658961da07e5cccc70a88ff333d7e4034cff37fe0a459a56` |
| `../joint65_20261211/overlap_current_hierarchy_dec12_second.md` | `8cc959ebc71872fcc55fdd74da7bb434ae5a2b4a` | `735d09fa3caedfb9e79a33a42dcd8404c384b78c31d09933f346b359e91646a0` |
| `../november_majorana_transfer_20261201/adjoint_full_operator_sources.json` | `b51853f63237ff5ad1f473e70d707ef04554cc34` | `518cadf7bc967fab0662dc79e7fab6f2ba6f2deef2b59ba6268f3ffb75e3dd96` |
| `overlap_sign_variance_dec13.md` | `e6f834fd697e2ae401ebe5343cc22cca387a9234` | `a89480f6a8f857af4ff2d79655f45b44d0f69cdc229f8f9618aeef6269874cb8` |
| `overlap_translated_frames_dec13.md` | `b148ebff2e2eaeef515ed56939e415a8c227c4b7` | `96759574a81c340b332d484e4f1cea225a307469a02d3cc99b8d49b0842d97c4` |
| `uv20_exact_blocking.md` | `f1c9be16f985bef85869c7c86f04981537aa3ca4` | `8556e72c4134d4cf227b5d9821d42398a1a32224ad6fe4cccfac3b8e47028d3f` |
| `local_mass_spurion_full_sources.md` | `f147a4b3a61fe622be2d04e432dcf75577bb3149` | `37afa5c959a3bfae9bd86406d6304887afddd9a0db3510e57c269229e95f7425` |
| `overlap_quadratic_restoration_dec13.md` | `3884d7539f9c773d7aea2d245f5d59cf9ec483e9` | `db842f617acf45ebdd14caae1dae06a16936fc2df565aa040c54e5b68f69a5e7` |
| `nonabelian_center_index.md` | `2d17682fdcb527df320e3797973cdd1b4a13802c` | `f9006f4364c8042322b34c7e2c1625b6094b1d622faf66d7c3068d61c013cdde` |
| `gauge_weight.md` | `b48862a87ad76d1e70707bb647f582671a73238f` | `a9a6ae89ee618ed675866a1e5916a867cd9c7c1aa22da1280ae411bb007a191b` |

The main commit and five cited local blobs agree with the manuscript. The local donor manifest records `yang-mills-group/OpenAI-chiral-20261115` commit `986dd35e0c0c930b90b0cd5886fb066ff7126be0`, `YM/CF/Lattice/Overlap.lean` blob `87963f7dd352d0ef4ef29b075298251b2d95ad86`. I checked that reference against the manifest and the operator identity against the local full-operator audit. I did not retrieve the donor bytes or run Lean. KaTeX 0.16.21 parsed all 10 displayed and 108 inline manuscript expressions in strict mode.

## The first marked position and the exact kernel

Use the full adjoint half overlap $D$ on the untwisted thermal lattice, periodic links and spatial spin, antiperiodic time spin, original smooth collar $d\mu_\beta$, positive Majorana exponent and doubled auxiliary divisor $\operatorname{Pf}(-C)$ for spin charge $C$. Write $\int$ for integration against that collar. For $N=32\cdot3^i$, $V=N^4$ and ternary $1\le b\le N/32$, let $n=N/b$. The fixed $k$ terminal sites retain the $4l$ real transported rows $Q$ with $l=3k$. Take $l\le K\le N^{4-\epsilon}/4$ for fixed $0<\epsilon<4$. Then $K+l\le N^{4-\epsilon}/2<3V$.

On the admitted support the sign of the gapped Hermitian kernel is a self-adjoint involution, so $2D-1$ is unitary. For invertible $D$,

$$
 D+D^\dagger=2D^\dagger D,\quad
 D^{-1}+(D^{-1})^\dagger=2,\quad
 (D^{-1}-1)^\dagger(D^{-1}-1)=(D^\dagger D)^{-1}-1 .
$$

Order the squared singular values $v_i$ increasingly, once per quartet. The odds $w_i=(1-v_i)/v_i$ decrease. For the block $T$ of $D^{-1}-1$ from negative to positive chirality and the chiral row restrictions $Q_\pm$,

$$
 (Q_+TQ_-^T)^\dagger(Q_+TQ_-^T)
 \le Q_-T^\dagger TQ_-^T
 =\sum_{i\ \mathrm{quartets}} w_i Q_-\Pi_i Q_-^T .
$$

Here $\Pi_i$ is a negative-chiral rank-two pair projection, chosen once at a fixed field even for ties. The antiunitary with square minus one commutes with both positive squares. Min–max increases each paired eigenvalue on the right and therefore every coefficient in the determinant square root. For independent pair weights $z_i$, the determinant square root of the weighted sum is homogeneous of degree $l$. Varying one weight gives an increment of rank at most two with paired eigenvalues, hence separate affinity. Evaluating at indicators of sets of size $l$ gives nonnegative monomial coefficients $\pi_Q(S)$ with sum one by coisometry. Differentiating at all weights one gives inclusion probability $\operatorname{Tr}(\Pi_i Q^T Q)/2$, extending $\Pi_i$ by zero.

Write $p_0=\prod_{i\ \mathrm{quartets}}v_i$ and $p_{2j}^Q=[x^{2j}]p(xQ^T Q)$ for the undivided coefficient. Taking $z_i=1+t w_i$ bounds this coefficient by the mean of $p_0[t^j]\prod_{i\in S}(1+t w_i)$. With $q$ the number of selected pairs among the first $K$, the mean over fine origins denoted by angle brackets satisfies

$$
 \begin{aligned}
 \langle Q^T Q\rangle&=(k/n^4)\overline P_b,\\
 \left\langle\mathbb E_{\pi_Q}q\right\rangle
 &=\frac{k}{2n^4}
 \operatorname{Tr}\left[
 \left(\sum_{\substack{1\le i\le K\\\mathrm{pairs}}}\Pi_i\right)
 \overline P_b\right]
 \le\frac{k}{2n^4}\operatorname{Tr}_{4K}\overline P_b=6kX_b .
 \end{aligned}
$$

Each cell root runs uniformly and the signed seam follows the row transport. The averaged full-grid projection is $\overline P_b$ and $X_b=\operatorname{Tr}_{4K}\overline P_b/(12n^4)$ uses the largest $4K$ eigenvalues. In (3) the summed projection has rank $2K$, so the larger trace rank is sufficient for the whole sum. A separate charge for each possible hit would lose this fact.

In $F_i(t)$ only the $l$ positions beginning at $i$ are changed from $v_d$ to $v_d+t(1-v_d)$. In $R_{1,j}$ precisely the first $j$ positions are changed to $1-v_d$. Among the $j$-subsets of $S$, those missing the first $K$ use at most $l$ positions whose ordered indices are at least $K+1,K+2,\ldots$. Their total, including $p_0$, is bounded by $[t^j]F_{K+1}$. The others vanish for $q=0$ and for $q\ge1$ cost at most $[t^j]F_1$. Specifying one hit and $j-1$ other positions counts each such term at least once. Thus their total is bounded by

$$
 q\min\left([t^j]F_1,\binom{l-1}{j-1}R_{1,j}\right),\qquad
 6k\binom{l-1}{j-1}=2j\binom lj .
$$

This accounts for both prefactors without a factor of $K$.

For the singular case the untwisted index is divisible by four and each chiral nullity is even. Thus $\dim\ker D=4z$ for some $z\ge1$. A deficient image or $j<z$ gives zero. Otherwise let $U$ be an isometry onto the kernel, $\Pi_0=UU^\dagger$. The residue of terminal quadratic response (2) has leading power $x^{2z}$ and volume

$$
 \det(U^\dagger Q^T Q U)^{1/2}
 \le\left(\frac{\operatorname{Tr}(\Pi_0 Q^T Q)}{4z}\right)^{2z}
 \le\frac{\operatorname{Tr}(\Pi_0 Q^T Q)}{4z}.
$$

Since $z\le j\le l\le K$, the average of the last fraction is at most $3kX_b/z$. The remaining $4(l-z)$ coordinates are the orthogonal complement of the kernel image. Their squared frequencies, once per quartet, are bounded slot by slot by $w_{z+1},\ldots,w_l$ using contraction on the positive singular space. Restoring the spectator product over $i>z$ gives the bound $[t^j]F_1$ or $\binom{l-z}{j-z}R_{1,j}$ before the volume. The tail vanishes on every singular field. The second cost after averaging follows from

$$
 \frac{\binom{l-z}{j-z}}{\binom lj}
 =\prod_{\substack{0\le d<z\\\mathrm{forced\ marks}}}\frac{j-d}{l-d}
 \le\frac jl,\qquad
 \frac{3k}{z}\frac jl=\frac jz\le j .
$$

This includes $j=z$, $z=l$ and unequal chiral nullities. No singular field is divided by its vacuum.

## Moment order and density change

Keep $\beta/\log N$ in the specified fixed compact positive interval. Write $\eta=\beta^{-1/220}$ and $r_b=\lceil V\eta/b\rceil$. The trace rank is $4K\le N^{4-\epsilon}$. Independently the coefficient law uses $p_{2j}=[m^{2j}]p_m$ for the homogeneous mass insertion and its integral $P_{2j}$. Since $j\le l\le N^{4-\epsilon}/4$ and the free mean count $j_{\rm f}(1/2)\ge cV$, the law with density $p_{2j}/P_{2j}$ lies in the range of coefficient laws (1). This holds for all large $N$ uniformly in the tested width.

Volume rank (1) originally fixes the moment using the largest width. Its proof and conditional low marks (6) permit the larger order for the tested width. In fact restrict the recurrence to widths at most $b$, leaving $N$ and the law fixed. For every invoked word length parameter $\ell\le b$,

$$
 2r_b\le 2V\eta+2\le V,\qquad
 \frac{r_b\ell}{V}\le\eta\frac{\ell}{b}+\frac{\ell}{V}
                 \le\eta+\frac{1}{32N^3}.
$$

Rectangular words (1) allows moment $2r_b$. The word count $M$ is a fixed positive multiple of $V/\ell$ and the selected segment length $L$ is bounded below by a fixed positive multiple of $\ell$. Thus $k_0=\lceil A V\eta/L\rceil$ for the constant in that estimate gives

$$
 \frac{k_0+2r_b}{M}
 \le C\left(\eta+\eta\frac{\ell}{b}+\frac{\ell}{V}\right)\le C'\eta .
$$

This is the order-dependent error in polynomial rank (7), longitudinal runs (3) and volume rank (3). The nontrivial recursive branches use widths growing at least as a fixed positive power of $N$ at fixed $\epsilon$, so $M\le V\eta/\beta$ and $L\ge C\beta$ eventually. The run estimate is invoked with power $\epsilon/4<1$ and only shorter widths. Cutoffs, deterministic costs and stopping lengths are unchanged. The remaining moment operations use triangle inequalities on squared errors and $\|\sqrt X\|_{2r_b}^2=\|X\|_{r_b}$. No argument sets the coefficient count to the trace rank. Hence $\|X_b\|_{L^{r_b}}\le C_\epsilon\eta$ under the stated coefficient law.

For either $B=[t^j]F_1$ or $B=R_{1,j}$, exchanging positions uses $(1-v_i)v_d-v_i(1-v_d)=v_d-v_i\ge0$ at $i\le d$. Thus

$$
 R_{1,j}\le B\le p_{2j}\le\binom{3V}j R_{1,j}.
$$

For $\int B>0$, the density of the ordered law relative to the coefficient law is $B P_{2j}/(p_{2j}\int B)$ where $p_{2j}>0$. It has mean one and upper bound $\binom{3V}j$. Its norm in the conjugate exponent $r_b/(r_b-1)$ is at most $\binom{3V}j^{1/r_b}$. Hölder gives

$$
 \begin{aligned}
 \frac{\int X_b B}{\int B}
 &\le C_\epsilon\eta\exp\left(\frac{\log\binom{3V}j}{r_b}\right),\\
 \frac{\log\binom{3V}j}{r_b}
 &\le \frac{jb}{V}\frac{\log(3V)}{\eta}
 \le 3^{1/4}\left(\frac jV\right)^{3/4}
              \frac{\log(3V)}{\eta}
 \le C N^{-3\epsilon/4}\frac{\log(3V)}{\eta}\longrightarrow0 .
 \end{aligned}
$$

Here $j b^4\le3V$. A zero integral contributes zero directly. Signed translations preserve the gauge integral of the original coefficient. Applying the two estimates separately before taking the minimum proves (1). Bounded spectators are removed in absolute value by positivity at the original origin before averaging.

## Pressure and the scope of the conditional corollary

Write $Z_m=\int p_m$ and $\lambda=x^2/m^2$ for $0<x\le m\le1$. On invertible fields,

$$
 1\le(1+m^2w_{K+1})^{K+1}\le p_m/p_0,\qquad
 \frac{F_{K+1}(x^2)}{p_0}
 \le\left(1-\lambda+\lambda(p_m/p_0)^{1/(K+1)}\right)^l .
$$

Expanding gives nonnegative coefficients of powers $d/(K+1)$ with $0\le d\le l\le K$. Each power is increasing in the weak sense and concave. In the vacuum probability, the mean of $p_m/p_0$ is $\int_{\{p_0>0\}}p_m/Z_0\le Z_m/Z_0$. The missing fields contribute zero to the tail. Jensen and the same comparison coefficient by coefficient give

$$
 \begin{aligned}
 \frac{\int F_{K+1}(x^2)}{Z_0}
 &\le\left[1+\lambda\left((Z_m/Z_0)^{1/(K+1)}-1\right)\right]^l,\\
 \frac{[t^j]\int F_{K+1}(t)}{Z_0}
 &\le \binom lj m^{-2j}(Z_m/Z_0)^{j/(K+1)} .
 \end{aligned}
$$

Both ordered polynomials have constant term $p_0$. Summing positive degrees of (1) with $x^{2j}/Z_0$ and the first option for every $j$ gives (2). The second option may replace that entire contribution after summation.

For fixed $k$ at $b=N/32$ take $x_b=64/(N+32)$ and $K=\lfloor N^{4-\epsilon}/4\rfloor$. With $m=x_b$, $\log(Z_{x_b}/Z_0)=o(K)$ makes the tail excess tend to zero. For variable $m\ge x_b$ the second sufficient condition makes $\lambda(Z_m/Z_0)^{1/(K+1)}$ tend to zero. Fixed $l$ is used in both deductions. Consequently a positive lower bound on the terminal excess along a subsequence forces the first ordered excess there to be at least $c\beta^{1/220}$ for fixed $k>0$. Under either pressure condition, first ordered excess $o(\beta^{1/220})$ gives $T=\int p(x_bQ^TQ)/Z_0\to1$. For the weighted exterior $F(W)$ and its contact $G(W)$, all-weight supremum (4) then gives

$$
 \frac1{Z_0}\int\sup_W
    \frac{\|F(W)-p_0G(W)\|_1}{\|G(W)\|_1}
 \le \sqrt{(T-1)(T+1)}\longrightarrow0.
$$

The norm is the Hilbert norm on source coefficients. The weights are finite nonnegative site weights. A spectator bounded by one does not increase the absolute estimate.

**Necessary restriction on the two pressure hypotheses.** By coefficient laws §2 there is $d>0$ such that with vacuum probability at least $3/4$ at least $dV$ quartets lie in $[d,1-d]$. Each has odds at least $d$. Thus for $0<m\le1$,

$$
 \begin{aligned}
 \frac{Z_m}{Z_0}&\ge \frac34(1+d m^2)^{dV},\\
 \log\frac{Z_m}{Z_0}&\ge\log(3/4)+\frac{d^2}{1+d}V m^2 .
 \end{aligned}
$$

Since $V x_b^2=4096 N^4/(N+32)^2\ge1024N^2$, this implies

$$
 \begin{aligned}
 \frac{\log(Z_{x_b}/Z_0)}{K+1}
 &\ge c N^{\epsilon-2}-\frac{\log(4/3)}{K+1},\\
 \frac{\log(Z_m/Z_0)}{K+1}-2\log(m/x_b)
 &\ge c N^{\epsilon-2}(m/x_b)^2
             -2\log(m/x_b)-\frac{\log(4/3)}{K+1}.
 \end{aligned}
$$

For $\epsilon\ge2$ the first lower bound stays positive eventually. The second is bounded below uniformly because $c u^2-2\log u\ge 1+\log c$ for $u=m/x_b\ge1$. Hence neither hypothesis is possible for $2\le\epsilon<4$. For $0<\epsilon<2$ they remain conditional. The available logarithmic pressure error $CV\beta^{-221/220}$ divided by $K+1$ grows as a fixed positive multiple of $N^\epsilon\beta^{-221/220}$ up to bounded factors, exceeding even $2\log(1/x_b)$ eventually. This error estimate cannot establish either hypothesis. The first ordered products including exact kernels remain uncontrolled. No unconditional massless source convergence follows.

## Reproduction

Run the shell block at the repository root under Python 3.13.2.

```sh
rev=64fae23b953cc64a4cfc7d59499c5731b89ce11a
sub=n1/research/overlap_adjoint_20261205
git show -s --format='%H %T %P' "$rev^" "$rev"
git diff-tree --no-commit-id --name-status -r "$rev" | tr '\t' ' '
for f in overlap_ordered_pressure_dec13.md check_overlap_ordered_pressure_dec13.py
do
    git rev-parse "$rev:$sub/$f"
    git show "$rev:$sub/$f" | shasum -a 256
done
git show "$rev:$sub/check_overlap_ordered_pressure_dec13.py" | python3 -I -B -
```

```text
f073dbaf3f3caefe03f11efa0e5420c6e93fbf92 5d066e7dceb3146381c68422f3ec23013ee2b049 96d601d6f07390f0d1c848af32c4023ecf9e216e ee13550a197084151ea41fe2bf20ec1afe2a59c5
64fae23b953cc64a4cfc7d59499c5731b89ce11a b83ef87c735fb770f8f4213d787e98d7b6a44d7a f073dbaf3f3caefe03f11efa0e5420c6e93fbf92
A n1/research/overlap_adjoint_20261205/check_overlap_ordered_pressure_dec13.py
A n1/research/overlap_adjoint_20261205/overlap_ordered_pressure_dec13.md
b30da85504cc1ef6536556dc39f2144760a0b0b0
d6349650aeded198833b948c810fb66b014596cee99d9e3b7b5e2f35a59fc34c  -
3edeb8d043b4a1bd2a117578be56e5f7f56eef48
3c6c76a82e6da6d2b6130a114fe72ea9de6a65fa625f9d2b4eb955678ade5433  -
Overlap ordered pressure: 15647 exact checks passed
```

The independent Python program uses SymPy 1.14.0. It constructs six four-spin blocks with unitary quaternionic changes of chiral frame and two complementary tests of three blocks each. In the program N counts blocks in this finite matrix example. The integers a and b count exact chiral zero pairs. The total number of zero quartets is $(a+b)/2$. The tests include chiral indices $0,4,-4$, rank deficiency and more zero quartets than tested quartets.

At five real strengths the code computes $\det(D+(1-D)xP)$ for the coordinate projection $P$ on the selected blocks. The positive square root is interpolated in $x^2$ using four values and checked at the fifth. It tests the two hit bounds against the paired determinant probabilities, then tests both density changes and the pressure inequalities on finite measures including vacuum-null fields. The last loops check the ceiling, entropy and forced-mark arithmetic with rational parameters.

```python
from collections import Counter
from itertools import combinations
from math import comb, prod
from sympy import I, Matrix, Rational as Q, diag, eye, expand, kronecker_product
from sympy import interpolate, sqrt, symbols, ceiling
from sympy.polys.matrices import DomainMatrix

hits=Counter()
def check(label,b):
    if not b:
        raise ArithmeticError((label,hits))
    hits[label]+=1

def det(A):
    D=DomainMatrix.from_Matrix(A.applyfunc(expand))
    return D.domain.to_sympy(D.det())

J=Matrix([[0,1],[-1,0]])
Z=diag(I,-I)
rots=[J,Z,J*Z,eye(2)]
t=symbols("t")
l=3
N=6
K=3
def frame(seed):
    W=eye(2*N)
    for a,b in ((0,3),(1,4),(2,5),(0,1),(3,4),(1,2),(4,5),(1,3)):
        M=eye(2*N)
        ia=slice(2*a,2*a+2)
        ib=slice(2*b,2*b+2)
        U=rots[(seed+2*a+b)%4]
        M[ia,ia]=M[ib,ib]=3*eye(2)/5
        M[ia,ib]=4*U/5
        M[ib,ia]=-4*U.adjoint()/5
        W=M*W
    return W.applyfunc(expand)

def twice(values):
    return kronecker_product(diag(*values),eye(2))
def slots(S):
    return [2*a+j for a in S for j in range(2)]
def minors(S):
    return list(combinations(S,l))
def coeffs(v,S):
    return [sum(prod(1-x if i in T else x for i,x in enumerate(v))
                for T in combinations(S,j)) for j in range(l+1)]

U,W=frame(1),frame(2)
C=diag(*([-J]*N+[J]*N))
for M in (U,W):
    check("spin frame",(M*M.adjoint()).applyfunc(expand)==eye(2*N))
def trial(a,b,plain):
    # a and b are zero-mode counts in chiral pairs.
    z=(a+b)//2
    h=max(a,b)
    F,G=(eye(2*N),eye(2*N)) if plain else (U,W)
    s=[0]*h+[4,3,3,2,1,0][:N-h]
    v=[Q(1,1+x*x) for x in s]
    block=twice([x*y for x,y in zip(s,v)])
    D=diag(twice([0]*a+v[a:]),twice([0]*b+v[b:]))
    D[:2*N,2*N:]=block
    D[2*N:,:2*N]=-block
    H=diag(F,G)
    D=(H*D*H.adjoint()).applyfunc(expand)
    check("circle",((2*D-eye(4*N)).adjoint()*(2*D-eye(4*N))).applyfunc(expand)==eye(4*N))
    check("charge",D.T*C==C*D)
    v=sorted([0]*z+[1]*(h-z)+v[h:])
    first=coeffs(v,range(l))
    tail=coeffs(v,range(K,K+l))
    best=[prod(1-x if i<j else x for i,x in enumerate(v)) for j in range(l+1)]
    traces=[]
    for S in ((0,1,2),(3,4,5)):
        ids=slots(S)
        P=diag(*[int(i in ids) for i in range(2*N)]*2)
        vals=[]
        for x in (0,1,2,3,Q(1,2)):
            d=det(D+x*(eye(4*N)-D)*P)
            check("square",d>=0 and sqrt(d).is_rational)
            vals.append((x*x,sqrt(d)))
        p=interpolate(vals[:4],t).expand()
        check("extra mass",p.subs(t,vals[4][0])==vals[4][1])
        c=[p.coeff(t,j) for j in range(l+1)]
        check("constant",c[0]==prod(v) and min(c)>=0)
        if z:
            B=diag(F[:,0:2*a],G[:,0:2*b])
            H=(B.adjoint()*P*B).applyfunc(expand)
            vol=sqrt(det(H))
            mean=H.trace()/(4*z)
            traces.append(mean)
            check("volume",0<=vol<=mean**(2*z)<=mean<=1)
            if vol==0:
                check("deficient",p==0)
            elif z<=l:
                check("saturation",c[z]==vol*prod(v[z:]) and vol>0)
            check("null tail",sum(tail)==0)
            for j in range(1,l+1):
                check("kernel",c[j]<=mean*min(first[j],comb(l-z,j-z)*best[j]) if j>=z else c[j]==0)
        else:
            Y=G[ids,:]
            prob={T:sqrt(det(Y[:,slots(T)]*Y[:,slots(T)].adjoint()))
                  for T in minors(range(N))}
            check("sum",sum(prob.values())==1 and min(prob.values())>=0)
            for i in range(N):
                B=Y[:,slots([i])]
                check("marginal",sum(p for T,p in prob.items() if i in T)==expand((B*B.adjoint()).trace()/2))
            q=sum(p*sum(i<K for i in T) for T,p in prob.items())
            traces.append(q)
            for j in range(1,l+1):
                relaxed=sum(p*coeffs(v,T)[j] for T,p in prob.items())
                check("compressed",c[j]<=relaxed)
                check("both hits",relaxed<=tail[j]+q*min(first[j],comb(l-1,j-1)*best[j]))
    X=Q(K,N)
    if z and z<=K:
        check("kernel trace",sum(traces)/2==Q(1,2)<=3*X/z)
    if not z:
        check("hit trace",sum(traces)/2==Q(K,2)<=6*X)
    return v

fields=[trial(a,b,plain) for a,b in ((0,0),(1,1),(2,0),(0,2),(2,2),(3,1),(1,3),(4,4)) for plain in (True,False)]

# Add invertible lists with unequal finite odds and tied eigenvalues.
fields+=[[Q(1,1+x) for x in w] for w in ((7,6,5,4,2,0),(2,2,1,1,1,1),(0,)*6)]
X=[Q((7*i+2)%13,12) for i in range(len(fields))]
for shift in (1,5,7):
    weights=[1+(shift*i)%11 for i in range(len(fields))]
    def integral(items):
        return sum(w*x for w,x in zip(weights,items))
    Z0=integral(map(prod,fields))
    first=[coeffs(v,range(l)) for v in fields]
    allcoef=[coeffs(v,range(N)) for v in fields]
    for j in range(1,l+1):
        A=[a[j] for a in allcoef]
        best=[prod(1-x if i<j else x for i,x in enumerate(v)) for v in fields]
        for B in (best,[a[j] for a in first]):
            d=comb(N,j)
            for a,b in zip(A,B):
                check("density",0<=b<=a<=d*b)
            mean=integral(a*b for a,b in zip(X,B))/integral(B)
            for r in (2,5,11,32):
                check("Holder",mean**r<=d*integral(x**r*a for x,a in zip(X,A))/integral(A))
    for m in (Q(1,7),Q(1,2),Q(1)):
        mass=[prod(x+m*m*(1-x) for x in v) for v in fields]
        Z=integral(mass)/Z0
        check("strict extra mass",Z>integral(p if v[0] else 0 for v,p in zip(fields,mass))/Z0)
        y=[1+m*m*(1-v[K])/v[K] if v[0] else 0 for v in fields]
        moments=[integral(prod(v)*u**j for v,u in zip(fields,y))/Z0 for j in range(l+1)]
        for j in range(1,l+1):
            check("power Jensen",moments[j]**(K+1)<=Z**j)
            term=integral(coeffs(v,range(K,K+l))[j] for v in fields)/Z0
            check("tail coefficient",(term*m**(2*j)/comb(l,j))**(K+1)<=Z**j)
        for lam in (Q(1,100),Q(1,2),Q(1)):
            left=integral(prod(v[:K])*prod(x+lam*m*m*(1-x) for x in v[K:]) for v in fields)/Z0
            right=sum(comb(l,j)*(1-lam)**(l-j)*lam**j*moments[j] for j in range(l+1))
            check("tail expansion",1<=left<=right)

for i in range(1,12):
    V=(32*3**i)**4
    for power in range(i+1):
        b=3**power
        for eta in (Q(1,16),Q(1,7),Q(1,3)):
            r=ceiling(V*eta/b)
            check("moment range",1<r and 2*r<=V)
            for alpha in range(power+1):
                length=3**alpha
                check("moment cost",r*length/V<=eta*length/b+Q(length,V))
            for j in (1,3*V//b**4):
                check("rank entropy",(Q(j,r)*eta)**4<=3*Q(j,V)**3)
for k in range(1,31):
    for j in range(1,k+1):
        for z in range(1,j+1):
            check("forced ratio",k*comb(k-z,j-z)<=j*comb(k,j))
print(dict(hits))
print("Independent exact checks",sum(hits.values()))
```

```text
{'spin frame': 2, 'circle': 16, 'charge': 16, 'square': 160, 'extra mass': 32, 'constant': 32, 'sum': 4, 'marginal': 24, 'compressed': 12, 'both hits': 12, 'hit trace': 2, 'volume': 28, 'saturation': 18, 'null tail': 28, 'kernel': 84, 'deficient': 10, 'kernel trace': 12, 'density': 342, 'Holder': 72, 'strict extra mass': 9, 'power Jensen': 27, 'tail coefficient': 27, 'tail expansion': 27, 'moment range': 231, 'moment cost': 1089, 'rank entropy': 462, 'forced ratio': 4960}
Independent exact checks 7738
```

The 15,647 submitted and 7,738 independent exact checks total 23,385. These calculations supplement the analytic review. No physical gauge simulation, formal verification, external human refereeing, milestone or score change is claimed.

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI reviewer under Li Botao, 13 December 2026, Los Angeles.
