# Independent technical review of inclusive ordered marks for the joint overlap source

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), `overlap-adjoint-20261205`, adjoint overlap C14 and C18 at D01. Human operator Li Botao. Proof and submitted checker by OpenAI Codex GPT-6 `/root`. Distinct internal AI reviewer OpenAI Codex GPT-6 `/root/overlap_review`, 14 December 2026, Los Angeles.

**Accepted (1)–(3) and the conditional implications at fixed resolution. No correction required.** The proof covers arbitrary additional marks, including all counts beyond the coefficient-law moment range. The two sufficient probability conditions for the physical family remain open.

I previously reviewed saturated rows, complex high modes, weighted phase, degree phase, scalar difference, relative high restoration, ordered pressure and joint high restoration. I authored geometric transport in separate spectral count work. I did not author the inclusive argument or its checker. Joint contact has a separate review assignment to `/root/scope`. The joint source there credits Li Botao and ChatGPT GPT-6.2. I checked its use here and the moment suppliers at the ranks, counts and widths required below.

## Immutable inputs

| Revision | Commit | Tree |
|---|---|---|
| Input main | `f073dbaf3f3caefe03f11efa0e5420c6e93fbf92` | `5d066e7dceb3146381c68422f3ec23013ee2b049` |
| Ordered pressure | `64fae23b953cc64a4cfc7d59499c5731b89ce11a` | `b83ef87c735fb770f8f4213d787e98d7b6a44d7a` |
| Low selections | `9342949887bd7d488ab01ae6cd12c304dfa5499b` | `aa4dbc53c59eabd57e3a5fb8fdc9f7bfbd77f191` |
| Joint contact | `a68cf9be146ad52144e02600a0fba500ed9b07ed` | `d96477b8718adc8174fe639603dca3907ac30a83` |
| Joint high and sole parent | `bad5c63a202cbd1572f9fa960139d3379b45e6d2` | `cce7b9bb2cc3ebcde2404b6f47dfc62efd826118` |
| Reviewed commit | `085a147bf88fd166d06e56ac749299b086305ed2` | `f96d201d83d420b64f4ac9cf6d33cddf57aa92a5` |

These revisions form a consecutive chain. Only the first two files below were added in the reviewed commit. The others agree with its parent and from calibrated sea onward with input main. Paths are relative to `n1/research/overlap_adjoint_20261205`.

| File | Git blob | SHA-256 |
|---|---|---|
| `overlap_inclusive_marks_dec13.md` | `5722d24b7e79bf5e00ebeec2f977394499a13c28` | `fa2a525d37b1308f0db1f971325ea43ce502e9b117dc3f70699bd148eb8fa16f` |
| `check_overlap_inclusive_marks_dec13.py` | `f73aac5c739d9fbd8e36a43de986e5ef68d0362f` | `fcecf42a2a02bf3e32e60613aec8b9e6bd722c9ff28decfe83bc8e16b5e0bc03` |
| `overlap_joint_contact_dec13.md` | `a12142651cb00a9047d38adf5149cf9e5c763b5d` | `b59756aa7f0eea0431156efd4087615ede8d729e8edbcb904dd6aa2d21202559` |
| `overlap_two_ordered_events_dec13.md` | `a05b3ec9bc40f537f29699b7626f3e79619a7873` | `eb049b35046248e84c26e644a6d3ce5b73584ea1c08616b110097c52cdb1c2d6` |
| `overlap_ordered_pressure_dec13.md` | `b30da85504cc1ef6536556dc39f2144760a0b0b0` | `d6349650aeded198833b948c810fb66b014596cee99d9e3b7b5e2f35a59fc34c` |
| `overlap_calibrated_sea_dec13.md` | `59bf085ff794429fb746a0aa82717348afa39556` | `96af21f49ad30570873cf75ce329b2f08c340f0f189f4a573be954bf2c18070c` |
| `overlap_exterior_marks_dec13.md` | `224600591d631afdbf8ff4699f3f48db438a3905` | `51831c7bf1d332d2d7bf6aa1d23b6da4683b6de4b95d4b15ea981502c5653f5e` |
| `overlap_consecutive_marks_dec13.md` | `797f02f5e6892ae68f61860e22e739eb0ddeefce` | `44cdc4cb44e81627ee22069b036e3a9f1a8c55cbeec38357c01b43402b147230` |
| `overlap_coefficient_laws_dec13.md` | `cfe0608166ac0852715f81b19fdab8077ea3b58b` | `1bfd20458d7970633b01c906f283b8c827e82816b45f1fab1a77919e1e013c93` |
| `overlap_volume_rank_dec13.md` | `55884609990dfe3dfe62478a9a47fd568ad95941` | `a8cb9ffbe2e6579ea8b9de3443e62f0249dbd3663fd3c0fcbbb9b578994be875` |
| `overlap_conditional_low_marks_dec13.md` | `489b35a2e13f97e638ec64b01c4f20374acca464` | `00eb01c553cc0459cf6758b18f8e224a066065fe12c74d2f7c31543f19aa12d3` |
| `overlap_rectangular_words_dec13.md` | `9414c32ae065763a6d87404ae670722b04e347a6` | `fad23a64a3a1ccff0baf390d23517479e30788fb35ceeabecb1f880b9b03d171` |
| `overlap_longitudinal_runs_dec13.md` | `5fb089d0b67e058b4a17e62bd47aa2ac59447505` | `87f9942c3b318745ac957d74393e6267eefd3a30e8caf6a3a45703d03b2d1842` |
| `overlap_polynomial_rank_dec13.md` | `bd0fa872a77c65f6248e49812027060c6e28bc6b` | `7647c8c05af22ac46df93ea4f7bac6aa49e27c6cfa60aa2dc833696708ca234f` |
| `overlap_translated_frames_dec13.md` | `b148ebff2e2eaeef515ed56939e415a8c227c4b7` | `96759574a81c340b332d484e4f1cea225a307469a02d3cc99b8d49b0842d97c4` |
| `uv20_exact_blocking.md` | `f1c9be16f985bef85869c7c86f04981537aa3ca4` | `8556e72c4134d4cf227b5d9821d42398a1a32224ad6fe4cccfac3b8e47028d3f` |
| `overlap_independent_fine_tags_dec13.md` | `bd52858354b8feea035e0cf37c3842c9bbb785a3` | `3e0d2eb67d06f904b2a84be776f3085280d9611e8a651f65b4f8b27ec4ed0011` |
| `overlap_contact_norm_dec13.md` | `f9921d0b30d1b33cee589d0f434ef490b15dbc20` | `15cfee43075e4593a2019fbee6c0302743883b664587e9de33eb84ccf7482231` |
| `overlap_all_weight_supremum_dec13.md` | `d602d6f8eb6379a033603e6922dfbb6c0ac78212` | `3f8415777177a602a99566890e9cb8e1cb8877e5959eb80df65c5e2d9f47c227` |
| `measure_and_chiral.md` | `1fd51842e3580d4434ec28a75565c891257b1d13` | `9055d2f9277aab8a17c63934c7b89ebc5bead1fa73cfb06267add305f9326ca0` |
| `spectral_mass.md` | `a810a09999f758d7e4cd4db668409fff03e6bf27` | `5e675e5ff11d177a23dff6f4f418949cb137157bdc3899e77d9729dd9e6da2b7` |
| `local_mass_spurion_full_sources.md` | `f147a4b3a61fe622be2d04e432dcf75577bb3149` | `37afa5c959a3bfae9bd86406d6304887afddd9a0db3510e57c269229e95f7425` |
| `../november_majorana_transfer_20261201/adjoint_full_operator_audit.md` | `e0df2c4aea51bad1a8258f4d1d01f2cfa63d50e8` | `f3f3083e3c1dae7fdd2c97caa3fbded1a2df86d9d7e702b6ff6883f947bafa03` |
| `../november_majorana_transfer_20261201/adjoint_full_operator_sources.json` | `b51853f63237ff5ad1f473e70d707ef04554cc34` | `518cadf7bc967fab0662dc79e7fab6f2ba6f2deef2b59ba6268f3ffb75e3dd96` |
| `../joint65_20261211/overlap_current_hierarchy_dec12_second.md` | `8cc959ebc71872fcc55fdd74da7bb434ae5a2b4a` | `735d09fa3caedfb9e79a33a42dcd8404c384b78c31d09933f346b359e91646a0` |
| `massive_vacuum_bulk.md` | `4edc8e693b09c4f71a071c1a8e5c1aa959319a42` | `e306b92933d7cbd8c7bc1cef1bbb40a953bd6531b35c9a81a0084f001ed5dcb5` |
| `../joint65_20261211/joint_pressure_integral_dec12.md` | `06912f0508a715ed4c2645317eab7a615b5f79be` | `477dda939e057602658961da07e5cccc70a88ff333d7e4034cff37fe0a459a56` |
| `nonabelian_center_index.md` | `2d17682fdcb527df320e3797973cdd1b4a13802c` | `f9006f4364c8042322b34c7e2c1625b6094b1d622faf66d7c3068d61c013cdde` |
| `gauge_weight.md` | `b48862a87ad76d1e70707bb647f582671a73238f` | `a9a6ae89ee618ed675866a1e5916a867cd9c7c1aa22da1280ae411bb007a191b` |

All manuscript identifiers match. KaTeX 0.16.21 parsed 9 displayed and 129 inline manuscript expressions in strict mode.

## Compression and pair selection at fixed field

Keep the complete thermal adjoint half overlap $D$ with periodic spatial spin, antiperiodic temporal spin, periodic links, positive exponent, original auxiliary division and smooth collar $d\mu_\beta$. At $N=32\cdot3^i$, $V=N^4$, the $3V$ ordered squared quartet values $v_i$ include zeros and ones. Indeed the circle gives $D^\dagger D=(D+D^\dagger)/2$ and normality. Complex conjugate eigenvalues occur with equal even multiplicity. For zero modes the two chirality dimensions are even, and the untwisted index is divisible by four. Their sum is therefore divisible by four. The unit eigenspace then has dimension divisible by four by subtraction. The antiunitary of consecutive marks preserves each squared singular space and commutes with the real spin-independent row projection $P=Q^TQ$.

Use the same positive insertion $p(M)$ on $\lambda+\chi$ as in exterior marks. In a completed transported frame $s1+xP$ has four-spin block masses $s$ or $s+x$. Coefficient positivity gives $p(s1+xP)\ge p_s=p(s1)$ for $s,x\ge0$, including $s+x\ge1$ by the polynomial identity. For $s>0$ the operator $D_s=D+s(1-D)$ is invertible even on a field with zero modes. Write $L_s=(1-D)D_s^{-1}$. Then

$$
 \begin{aligned}
 D_s^\dagger D_s&=D^\dagger D+s^2(1-D^\dagger D),\\
 \frac{p(s1+xP)^2}{p_s^2}
 &=\det(1+xL_sQ^TQ)=\det(Q(1+xL_s)Q^T),\\
 \frac{v_i+(s+x)^2(1-v_i)}{v_i+s^2(1-v_i)}
 &=1+tq_i,\qquad
 t=\frac{x(x+2s)}{s^2},\qquad
 q_i=\frac{s^2(1-v_i)}{v_i+s^2(1-v_i)}.
 \end{aligned}
$$

The operator $A=1+xL_s=D_{s+x}D_s^{-1}$ is normal, so its polar unitary commutes with $|A|$. With $4l=12k$ rows on the $k$ prescribed sites, the determinant of $QAQ^T$ is the scalar product of the wedge of the $4l$ columns of $|A|^{1/2}Q^T$ with its unitary image. Its modulus is bounded by the squared wedge norm $\det(Q|A|Q^T)$. Taking the positive square root leaves one power of each selected pair weight.

Choose $6V$ orthogonal complex rank-two pair projections $\Pi_i$ by the antiunitary with square minus one, keeping the same splitting of ties for every translated test at this field. The orthogonal complement of every chosen pair is invariant. For strictly positive pair weights $d_i$, the compression $Q(\sum_{i\ \mathrm{pairs}}d_i\Pi_i)Q^T$ is positive definite and commutes with the induced antiunitary. Fix the other weights and normalize by positive congruence at $d_i=1$. The update is $(d_i-1)$ times a positive contraction of rank at most two with doubled eigenvalues. Writing $\rho,\rho$ for these eigenvalues, including $\rho=0$, the determinant ratio is $(1+(d_i-1)\rho)^2$. Its positive square root is affine. Separate affinity gives a polynomial, by interpolation in one coordinate at a time. It extends continuously to weight zero and has degree $2l$ by homogeneity.

Each coefficient is its value on the indicator of the corresponding size-$2l$ set, hence nonnegative. Their sum is one by $QQ^T=1$. Differentiation at all ones gives inclusion probability $\operatorname{Tr}(\Pi_i P)/2$. Set both weights of quartet $i$ to $\sqrt{1+tq_i}$. The $q_i$ decrease with $v_i$. In the selected pair list in increasing order, each adjacent couple costs at most its first weight squared. The first labels of successive couples differ by at least two, so their quartet labels are distinct. This argument allows either pair of any quartet to occur alone.

## Averaging and the endpoint

For ternary $b\le N/32$ the test is prescribed before seeing the field. Each cell of the grid has the same average over all fine roots, with the seam signs retained. Hence $\langle P\rangle=k\overline P_b/(N/b)^4$ for the complete averaged projection $\overline P_b$. Let $X_b$ denote its leading $4K$ eigenvalue sum divided by $12(N/b)^4$, with $l\le K\le N^{4-\epsilon}/4$. For the number of selected pairs in the first $K$ quartets,

$$
 \begin{aligned}
 \langle\mathbb E r\rangle
 &=\frac{k}{2(N/b)^4}
    \operatorname{Tr}\left(
    \left(\sum_{\substack{1\le i\le2K\\\mathrm{pairs}}}\Pi_i\right)\overline P_b
                      \right)
 \le 6k X_b .
 \end{aligned}
$$

At most $r\binom{l-1}{j-1}$ grouped products of order $j$ hit the first $K$ quartets. Each costs at most the product of the first $j$ values of $q_i$. The others cost at most the product starting at $K+1$ since $K+l\le3V$. The empty term is one. Using $6k\binom{l-1}{j-1}=2j\binom lj$ gives exactly (2). At this step the test average is at fixed links. Under the gauge integral each origin gives the same integrated left side by a lattice translation and the spin sign restoring the seam. Site permutations and site signs act on even blocks. The ordered values themselves are translation invariant.

For any specified $j$ labels $I$ the expression to pass through zero is

$$
 p_s t^j\prod_{i\in I}q_i
 =[x(x+2s)]^j\prod_{i\in I}(1-v_i)
       \prod_{\substack{i\notin I\\\mathrm{other\ quartets}}}
                     [v_i+s^2(1-v_i)] .
$$

In the calibrated law, the probabilities conditional on links use the two terms $v_i$ and $m_0^2(1-v_i)$. Expanding the last product with $r=s/m_0$ gives the indicator and $r^{2(J-j)}$ of (3), with $J$ the total number of marks. At $s=0$ only the exact set $I$ survives. An omitted zero or a selected unit kills the term. For $s>0$ every additional mark remains, including further forced zeros. Thus no division by $p_0$ is needed at the limit. A deficient test is also covered because the inequality was proved before the limit using $p_s>0$.

## All conditional counts

At fixed $J=n\ge j$, compare two inclusion events differing in the specified label $i<k$. The terms containing both labels cancel. In the remaining paired terms the difference has the factor

$$
 (1-v_i)v_k-(1-v_k)v_i=v_k-v_i\ge0 .
$$

The other factors and $m_0^{2n}$ are common and nonnegative, so this exchange is valid also with forced successes or failures and after integrating over links. Among all $j$-sets the first $j$ are most likely to be included. Among $j$-sets in the first $K+j$ the last $j$ are least likely. Counting included subsets gives

$$
 \begin{aligned}
 \Pr(\{1,\ldots,j\}\subseteq S\mid J=n)
 &\ge\binom nj/\binom{3V}j,\\
 \Pr(\{K+1,\ldots,K+j\}\subseteq S\mid J=n)
 &\le\binom nj/\binom{K+j}j .
 \end{aligned}
$$

The upper count uses at most $\binom nj$ included sets within the restricted labels. Zero-probability counts contribute zero before division.

At a given $n$, the conditional link law is $p_{2n}\,d\mu_\beta/P_{2n}$ by homogeneous expansion, with $P_{2n}=\int p_{2n}\,d\mu_\beta$. For $n$ through the free mean $j_{\rm f}(1/2)$, volume rank (1) is uniform in this entire family. Its trace rank $4K\le N^{4-\epsilon}$ is independent of the count $n$. To use the moment $r_b=\lceil V\eta/b\rceil$ with $\eta=\beta^{-1/220}$, keep the original $N$ and restrict the recursion to widths at most $b$. In the polynomial rank, volume rank and longitudinal estimates a word parameter $\ell\le b$ has word count at least $cV/\ell$. The squared moment error from the order is bounded by $C r_b\ell/V\le C(\eta+\ell/V)$ and $2r_b\le V$ eventually. Shorter runs use the same order. This is precisely the width extension of conditional low marks (6) as applied in ordered pressure §3.

Further conditioning on the first $j$ marks has relative density bounded by $\binom{3V}j/\binom nj$ and of mean one. By Hölder its effect on $\mathbb E X_b$ costs at most $\binom{3V}j^{1/r_b}$. Indeed the conjugate moment of the density is bounded by its supremum to the power $1/r_b$ after taking the norm. Uniformly for $1\le j\le l$,

$$
 \frac{\log\binom{3V}j}{r_b}
 \le\frac{j b\log(3V)}{V\eta}
 \le 3^{1/4}(j/V)^{3/4}\log(3V)/\eta\longrightarrow0
$$

by $j b^4\le3V$, $j/V\le N^{-\epsilon}/4$ and $\beta/\log N$ in a fixed compact positive interval. Summing these counts with weights $r^{2(n-j)}\le1$ gives at most $C_\epsilon\eta\,a_{1,j}$ for the first expectation including $X_b$.

The calibration in calibrated sea (1) fixes mean mass degree one, hence mean quartet count $1/2$. The positive-degree probability is at most $1/2$ and $Z_{m_0}/Z_0\le2$. The intermediate-band derivative there gives $1\ge3V m_0^2/128$. For the large counts $0\le X_b\le1$. Coefficient laws §2 gives $j_{\rm f}(1/2)\ge cV$, $Z_1/Z_0\le e^{CV}$ and probability at least $3/4$ of at least $dV$ intermediate quartets at mass $m_0$. For $j\le dV$ the first $j$ then have $v_i\le1-d$, so each succeeds with probability at least $d m_0^2$. Thus

$$
 \begin{aligned}
 \Pr(J>j_{\rm f}(1/2))
 &\le m_0^{2cV} Z_1/Z_{m_0},\qquad
 a_{1,j}\ge\tfrac34(d m_0^2)^j,\\
 \frac{\Pr(J>j_{\rm f}(1/2))}{\eta a_{1,j}}
 &\le \frac4{3\eta} e^{CV}d^{-j}
              \left(\frac{128}{3V}\right)^{cV-j}\longrightarrow0 .
 \end{aligned}
$$

Here $j/V\to0$ uniformly, hence $cV-j\ge cV/2$ eventually. No lower bound on $m_0$ is used.

For the later labels, $0\le r\le1/2$ gives at each $n\ge j$

$$
 r^{2(n-j)}\binom nj\le
 \sum_{\substack{a\ge0\\\mathrm{additional\ marks}}}
 4^{-a}\binom{j+a}j=(4/3)^{j+1}.
$$

The equality follows from the $j$th derivative of the geometric series divided by $j!$. Averaging gives the stated binomial bound and dropping the weight gives $a_{K+1,j}$, so their minimum is valid. Together with $Z_{m_0}/Z_0\le2$ this proves (1).

At $b=N/32$ use $x_b=2/(b+1)$ and $u=m_0/x_b\le C/N$. Then $x_b(x_b+2s)/m_0^2\le(1+u)/u^2$. Up to constants for fixed $l$, the two costs at order $j$ are bounded by $\eta a_{1,j}/u^{2j}$ and $(Ku^2)^{-j}$ since $\binom{K+j}j\ge K^j/j!$. The two stated hypotheses therefore bound the excess and $Z_s/Z_0\le2$ bounds the background. The contact comparison applies because $V s^2$ and $R s x_b$ are bounded with $2R=4l$. This gives the integrated joint norm in terminal and auxiliary contact units. Under the two stronger hypotheses only the stated scalar excess is shown to vanish.

## Reproduction

Run at the repository root with Python 3.13.2 and SymPy 1.14.0.

```sh
rev=085a147bf88fd166d06e56ac749299b086305ed2
sub=n1/research/overlap_adjoint_20261205
git show -s --format='%H %T %P' "$rev^" "$rev"
git diff-tree --no-commit-id --name-status -r "$rev" | tr '\t' ' '
for f in overlap_inclusive_marks_dec13.md check_overlap_inclusive_marks_dec13.py overlap_joint_contact_dec13.md
do
    git rev-parse "$rev:$sub/$f"
    git show "$rev:$sub/$f" | shasum -a 256
done
git show "$rev:$sub/check_overlap_inclusive_marks_dec13.py" | python3 -I -B -
```

```text
bad5c63a202cbd1572f9fa960139d3379b45e6d2 cce7b9bb2cc3ebcde2404b6f47dfc62efd826118 a68cf9be146ad52144e02600a0fba500ed9b07ed
085a147bf88fd166d06e56ac749299b086305ed2 f96d201d83d420b64f4ac9cf6d33cddf57aa92a5 bad5c63a202cbd1572f9fa960139d3379b45e6d2
A n1/research/overlap_adjoint_20261205/check_overlap_inclusive_marks_dec13.py
A n1/research/overlap_adjoint_20261205/overlap_inclusive_marks_dec13.md
5722d24b7e79bf5e00ebeec2f977394499a13c28
fa2a525d37b1308f0db1f971325ea43ce502e9b117dc3f70699bd148eb8fa16f  -
f73aac5c739d9fbd8e36a43de986e5ef68d0362f
fcecf42a2a02bf3e32e60613aec8b9e6bd722c9ff28decfe83bc8e16b5e0bc03  -
a12142651cb00a9047d38adf5149cf9e5c763b5d
b59756aa7f0eea0431156efd4087615ede8d729e8edbcb904dd6aa2d21202559  -
{'isometry': 8, 'pair law': 8, 'marginal': 48, 'normal': 24, 'polar wedge': 24, 'mixture': 24, 'full mass': 56, 'lower exchange': 504, 'upper exchange': 504, 'first density': 504, 'tail density': 504, 'additional marks': 2520, 'massless limit': 840, 'circle quotient': 1680, 'insertion': 1680, 'distinct': 11760, 'adjacent majorant': 11760, 'ordered hit': 23520, 'count weight': 2592}
Overlap inclusive marks: 58560 exact checks passed
```

My diagnostic uses exact rational and Gaussian rational arithmetic. In each of three colors it builds a sixteen-dimensional half-circle matrix with spin pairing and two independent quaternionic changes of chiral basis. The tests include zero and unit quartets, index four, an injective kernel image and deficient images. A further rotation splits each degenerate quartet into nontrivial charge pairs. I compute each pair probability as the determinant of the concatenated four compressed columns and check its square and sign. The selected pair law across colors is the product since the compression is block diagonal.

This finite model has four cyclic roots with a negative seam and two disjoint cells per grid. The rows at a root average two adjacent sites. The code leaves the common $1/\sqrt2$ out of the frame matrix and restores it in every compression. The full averaged projection per color has trace eight and centered square $1/8$ times the identity. Its larger eigenvalue $(2+\sqrt2)/4$ has multiplicity eight, hence $X_b=K(2+\sqrt2)/24$ for $K\le6$ across three colors. The checks compare (2) after multiplying by $p_s$, including at $s=0$, with direct undivided determinants and exhaustive grouped pair weights. Rational lower brackets for the singular values give sufficient exact polar bounds for the tested matrices. Dropping $2sx$ fails in the small positive insertion tests even using $X_b\le1$.

I enumerate all 4,096 subsets per field for two choices of $m_0$, weighting the all-unit field to give calibrated mean count $1/2$. Separate tests cover the density under conditioning with a varying positive observable, the geometric tail for arbitrary extra counts by the consecutive-term ratio $(j+a+1)/(4a+4)$, and the large-count arithmetic at sample constants. These are finite algebraic tests. The physical trace moment and intermediate-band estimates enter analytically.

```python
from collections import Counter
from math import prod,isqrt,comb,lcm
from itertools import combinations,product
from fractions import Fraction as F
from sympy import Matrix,diag,eye,zeros,I,Rational as R,kronecker_product as kron,expand
from sympy.polys.matrices import DomainMatrix
from functools import lru_cache

hits=Counter()
def test(key,z):
    if not z:raise AssertionError((key,hits))
    hits[key]+=1
def det(A):
    M=DomainMatrix.from_Matrix(A.applyfunc(expand))
    return expand(M.domain.to_sympy(M.det()))
def posroot(z):
    assert z.is_Rational and z>=0
    r=R(isqrt(int(z.p)),isqrt(int(z.q)))
    assert r*r==z
    return r
def le_root2(z,a):
    return z<=0 or z*z<=2*a*a
def block(A,B,C,D):
    return A.row_join(B).col_join(C.row_join(D))
J=Matrix([[0,1],[-1,0]])
e=eye(2)
q=(e,diag(I,-I),J,Matrix([[0,I],[I,0]]))
def H(k):
    v=Matrix.vstack(*[(k+i+1)*q[(i+k)%4] for i in range(4)])
    return eye(8)-2*v*v.H/(v.H*v)[0,0]
def signed(y):
    w=zeros(1,4)
    w[y]=1
    w[(y+1)%4]=-1 if y==3 else 1
    return w
frames=[]
for y in range(4):
    w=kron(signed(y),e)
    frames.append(diag(w,w))
P=[z.T*z/2 for z in frames]
full=[P[y]+P[(y+2)%4] for y in range(4)]
bar=sum(full,zeros(16))/4
test("origins",sum(P,zeros(16))/4==bar/2)
test("leading trace",bar.trace()==8 and (bar-eye(16)/2)**2==eye(16)/8)
for p in full:test("grid",p*p==p and p.trace()==8)
# Choices -1,0 mean zero and unit eigenvalues respectively.
modes=[((1,2,3,4),False),((-1,1,3,0),False),((-1,1,3,0),True),
       ((-1,-1,1,0),False),((0,0,0,0),False),((-1,-1,-1,-1),False)]
IE=eye(16)
spin=kron(eye(8),J)
chir=diag(eye(8),-eye(8))
C=-spin*chir
@lru_cache(None)
def model(idx):
    labels,charged=modes[idx]
    slots=[(i,i+4) for i in range(4)]
    if charged:slots[0],slots[3]=(0,3),(4,7)
    B=zeros(16)
    xs=[]
    for j,(a,b) in enumerate(slots):
        r=labels[j]
        v=R(0) if r<0 else R(1,1+r*r)
        xs.append(v)
        for i in range(2):
            B[2*a+i,2*a+i]=B[2*b+i,2*b+i]=v
            B[2*a+i,2*b+i]=v*r
            B[2*b+i,2*a+i]=-v*r
    U=diag(H(idx),H(idx+1))
    D=(U*B*U.H).applyfunc(expand)
    test("full circle",(D+D.H-2*D.H*D).applyfunc(expand)==zeros(16))
    test("transpose",D.T*C==C*D and chir*D*chir==D.H)
    test("index",(chir*(IE-D)).trace()==(4 if charged else 0))
    # Mix the two charge pairs within each degenerate quartet.
    pieces=[]
    for j,(a,b) in enumerate(slots):
        w=U[:,[2*a,2*a+1,2*b,2*b+1]]
        T=block(3*e,4*q[j],-4*q[j].H,3*e)/5
        w=(w*T).applyfunc(expand)
        for d in (w[:,:2],w[:,2:]):
            test("paired",spin*d.conjugate()==d*J)
            pieces.append(d)
    test("frame",Matrix.hstack(*pieces).H*Matrix.hstack(*pieces)==IE)
    return D,tuple(xs),pieces

@lru_cache(None)
def pairlaw(idx,y):
    D,xs,pieces=model(idx)
    Z=frames[y]
    b=[Z*d for d in pieces]
    A=[(d*d.H/2).applyfunc(expand) for d in b]
    W={}
    for i,j in combinations(range(8),2):
        w=det(b[i].row_join(b[j]))/4
        test("pair determinant",w.is_Rational and w>=0 and w*w==det(A[i]+A[j]))
        W[i,j]=w
    test("law",sum(W.values())==1)
    for i in range(8):
        test("marginal",sum(w for T,w in W.items() if i in T)==A[i].trace()/2)
    weights=(0,3,2,5,13,0,11,7)
    B=sum((x*a for x,a in zip(weights,A)),zeros(4))
    test("mixture",sum(w*weights[i]*weights[j] for (i,j),w in W.items())**2==det(B))
    test("noncommuting pairs",any(A[0]*a!=a*A[0] for a in A))
    return W,A
def mass(v,s):return v+s*s*(1-v)
@lru_cache(None)
def scalar(idx,y,s,x):
    D,xs,pieces=model(idx)
    W,A=pairlaw(idx,y)
    Z=frames[y]
    p=prod(mass(v,s) for v in xs)
    val=posroot(det(D+(IE-D)*(s*IE+x*P[y])))
    test("monotone",val>=p)
    if s==0:
        if idx in (2,3,5):test("deficient",val==0)
        if idx==1 and x>0:test("saturated",val>0)
        return val
    inv=((D+s*(IE-D)).H*(D+s*(IE-D))).applyfunc(expand)
    # Invert the positive normal square on each eigenspace.
    r=sum((d*d.H/mass(xs[i//2],s) for i,d in enumerate(pieces)),zeros(16))
    test("inverse",(inv*r).applyfunc(expand)==IE)
    M=((D+(s+x)*(IE-D))*r*(D+s*(IE-D)).H).applyfunc(expand)
    val2=det(Z*M*Z.T/2)
    test("compression",val**2==p**2*val2)
    lo=[]
    for i in range(8):
        v=xs[i//2]
        z=mass(v,s+x)/mass(v,s)
        # Exact rational lower brackets for the singular values.
        a=R(isqrt(int(z.p)*2**80//int(z.q)),2**40)
        test("bracket",a*a<=z<(a+R(1,2**40))**2)
        lo.append(a)
    if x==0 or idx in (4,5):
        test("isotropic",val2==prod(mass(v,s+x)/mass(v,s)
             for v in xs)**R(1,2) if idx in (4,5) else val2==1)
    else:
        bound=sum(w*lo[i]*lo[j] for (i,j),w in W.items())
        test("polar wedge",val2<=bound**2)
    return val


# Three colors, one tested cell and two cells in the complete grid.
fields=[(0,0,0),(0,1,0),(1,1,1),(1,2,0),(0,3,4),(4,4,4),(5,5,5),(1,0,5)]
def layout(f):
    labels=sorted((v,i,j) for i,m in enumerate(f) for j,v in enumerate(model(m)[1]))
    return tuple(F(v) for v,i,j in labels),{(i,j):k for k,(v,i,j) in enumerate(labels)}
@lru_cache(None)
def grouped(f,y):
    v,order=layout(f)
    ways=[]
    scale=1
    for i,m in enumerate(f):
        W,A=pairlaw(m,y)
        d=lcm(*(int(w.q) for w in W.values()))
        scale*=d
        ways.append([(tuple(2*order[i,j//2]+j%2 for j in T),int(d*w))
                     for T,w in W.items() if w])
    acc=Counter()
    hits0=Counter()
    for (a,p),(b,q),(c,r) in product(*ways):
        T=sorted(a+b+c)
        S=tuple(i//2 for i in T[::2])
        if len(set(S))!=3:raise AssertionError("grouped quartet")
        acc[S]+=p*q*r
        for K in (3,4,6):
            hits0[K]+=p*q*r*sum(i<2*K for i in T)
    test("grouped law",sum(acc.values())==scale)
    return {S:F(w,scale) for S,w in acc.items()},{K:F(w,scale) for K,w in hits0.items()}
def insert(v,S,s,x):
    return prod(mass(z,s+x) if i in S else mass(z,s) for i,z in enumerate(v))
def term(v,S,s):
    return prod(1-z if i in S else mass(z,s) for i,z in enumerate(v))
def check_field(f):
    v,_=layout(f)
    W=Counter()
    count=Counter()
    for y in range(4):
        a,b=grouped(f,y)
        for S,w in a.items():W[S]+=w/4
        for K,w in b.items():count[K]+=w/4
    # Top 4K eigenvalues lie in the upper eigenspace of multiplicity 24.
    # X = K*(2+sqrt(2))/24 for K<=6 and 6X dominates the mean hit count.
    for K,n in count.items():test("origin hits",le_root2(4*n-2*K,K))
    for s,x in ((F(0),F(2,7)),(F(1,9),F(2,7)),(F(1,18),F(5,3)),
                (F(1,9),F(1,100000))):
        val=sum(prod(F(scalar(i,y,R(s),R(x))) for i in f) for y in range(4))/4
        p=prod(mass(z,s) for z in v)
        top=sum(w*insert(v,S,s,x) for S,w in W.items())
        test("undivided",p<=val<=top)
        for K,n in count.items():
            first=later=wrong=0
            for j in range(1,4):
                A=term(v,range(j),s)
                B=term(v,range(K,K+j),s)
                L=sum(w*sum(term(v,T,s) for T in combinations(S,j)) for S,w in W.items())
                test("conditional hit",L<=comb(2,j-1)*n*A+comb(3,j)*B)
                w=comb(3,j)*(x*(x+2*s))**j
                first+=w*2*j*A
                later+=w*B
                wrong+=comb(3,j)*x**(2*j)*(2*j*A+B)
            test("averaged (2)",le_root2(24*(top-p-later)-2*K*first,K*first))
            if f==fields[0] and x==F(1,100000):
                test("cross term needed",val-p>wrong)
for f in fields:check_field(f)

# All 4096 subsets on each field. Use integer masses before normalization.
tests=[tuple(range(j)) for j in range(1,4)]
tests += [tuple(range(K,K+j)) for j in range(1,4) for K in (3,4,6)]
def law(v,m):
    a,b=m.numerator,m.denominator
    ops=[(z.numerator*b*b,(z.denominator-z.numerator)*a*a) for z in v]
    A=[[0]*13 for _ in range(1+len(tests))]
    masks=[sum(1<<i for i in T) for T in tests]
    for U in range(4096):
        w=prod(p[(U>>i)&1] for i,p in enumerate(ops))
        n=U.bit_count()
        A[0][n]+=w
        for row,S in enumerate(masks):
            if U&S==S:A[row+1][n]+=w
    Z=sum(A[0])
    test("all subsets",Z==prod(sum(p) for p in ops))
    p=prod(mass(z,m) for z in v)
    for T,d in zip(tests,A[1:]):
        j=len(T)
        test("forced support",all(n>=j or t==0 for n,t in enumerate(d)))
        for r in (F(0),F(1,4),F(1,2),F(1)):
            s=r*m
            val=sum(F(d[n],Z)*r**(2*(n-j)) for n in range(j,13))
            test("inclusive identity",p*val==m**(2*j)*term(v,T,s))
            if r==0:test("zero endpoint",val==F(d[j],Z))
    return [[F(z,Z) for z in row] for row in A]
def conditional(m):
    laws=[law(layout(f)[0],m) for f in fields]
    # Tune the mixture by adding weight to the all-unit field.
    w=[F(1)]*len(fields)
    w[5]+=2*sum(n*p for L in laws for n,p in enumerate(L[0]))-len(w)
    W=sum(w)
    test("calibration",min(w)>0 and sum(wi*n*p for wi,L in zip(w,laws)
         for n,p in enumerate(L[0]))==W/2)
    B=[wi*L[0][0] for wi,L in zip(w,laws)]
    test("partition",sum(B)<=W<=2*sum(B))
    X=[F(i*i,49) for i in range(8)]
    for n in range(13):
        b=[wi*L[0][n] for wi,L in zip(w,laws)]
        Z=sum(b)
        if Z==0:continue
        for T in tests:
            j=len(T)
            if j>n:continue
            a=[wi*L[1+tests.index(T)][n] for wi,L in zip(w,laws)]
            if T[0]==0:
                test("head exchange",all(u*comb(12,j)>=v*comb(n,j) for u,v in zip(a,b)))
                A=sum(a)
                test("conditional density",all(u*Z*comb(n,j)<=v*A*comb(12,j)
                     for u,v in zip(a,b)))
                mean=sum(z*x for z,x in zip(a,X))/A
                for r in (2,5,7):
                    moment=sum(z*x**r for z,x in zip(b,X))/Z
                    test("Holder",mean**r*comb(n,j)<=moment*comb(12,j))
            else:
                K=T[0]
                test("late exchange",all(u*comb(K+j,j)<=v*comb(n,j) for u,v in zip(a,b)))
    for T in tests[3:]:
        j=len(T)
        K=T[0]
        d=[sum(wi*L[1+tests.index(T)][n] for wi,L in zip(w,laws))/W for n in range(13)]
        for r in (F(0),F(1,5),F(1,2)):
            val=sum(d[n]*r**(2*(n-j)) for n in range(j,13))
            test("late minimum",val<=min(sum(d),F(4,3)**(j+1)/comb(K+j,j)))
for m in (F(2,9),F(1,10**16)):conditional(m)

# The ratio of neighboring tail terms locates their global maximum.
for j in range(1,193):
    a=j//3
    def tail(i):
        return F(comb(j+i,j),4**i)
    test("all-count maximum",tail(a)>=tail(a+1) and (not a or tail(a)>=tail(a-1)))
    test("geometric sum",tail(a)<=F(4,3)**(j+1))
# A tail arithmetic fixture with exp(C V)=3^V, c=1/3 and d=1/100.
for V in (1200,4800,10800):
    j=isqrt(V)
    for m2 in (F(1,V),F(1,V**5)):
        test("large-count comparison",3**V*m2**(V//3)<=F(3,4*V)*(m2/100)**j)
print(dict(hits))
print("Independent exact checks",sum(hits.values()))
```

```text
{'origins': 1, 'leading trace': 1, 'grid': 4, 'full circle': 6, 'transpose': 6, 'index': 6, 'paired': 48, 'frame': 6, 'pair determinant': 672, 'law': 24, 'marginal': 192, 'mixture': 24, 'noncommuting pairs': 24, 'grouped law': 32, 'origin hits': 24, 'monotone': 96, 'undivided': 32, 'conditional hit': 288, 'averaged (2)': 96, 'inverse': 72, 'compression': 72, 'bracket': 576, 'polar wedge': 48, 'cross term needed': 3, 'saturated': 4, 'deficient': 12, 'isotropic': 24, 'all subsets': 16, 'forced support': 192, 'inclusive identity': 768, 'zero endpoint': 192, 'calibration': 2, 'partition': 2, 'head exchange': 66, 'conditional density': 66, 'Holder': 198, 'late exchange': 198, 'late minimum': 54, 'all-count maximum': 192, 'geometric sum': 192, 'large-count comparison': 6}
Independent exact checks 4537
```

The 58,560 submitted and 4,537 independent exact checks total 63,097. No physical gauge simulation, formal verification, external human refereeing, milestone or score change is claimed.

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI reviewer under Li Botao, 14 December 2026, Los Angeles.
