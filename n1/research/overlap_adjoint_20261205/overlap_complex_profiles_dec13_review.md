# Independent technical review of complex overlap profiles

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), `overlap-adjoint-20261205`, adjoint overlap C14 and C18 at D01. Human operator Li Botao. Proposal and joint diagnostic by Li Botao and ChatGPT GPT-6.2. Extended proof and submitted checker by OpenAI Codex GPT-6 `/root`. Distinct internal AI reviewer OpenAI Codex GPT-6 `/root/overlap_review`, 13 December 2026, Los Angeles.

**Accepted the final (1)–(7) and the proposed scalar and doubled estimates (1)–(3). No further correction required.** The error estimates extend to bounded gauge spectators. A nonvanishing conclusion requires a separate lower bound on the unperturbed integral. An identically zero spectator rules out that conclusion for arbitrary spectators. The submitted note respects this distinction. Ordinary blocked-field noise is outside this review.

I authored the upstream geometric transport argument and contributed the loss observation credited in local spectral law §3. I previously reviewed massless exterior, pair partition, threshold erasure, rectangle moments, logarithmic cost, exterior marks, calibrated exterior and related Wilson results. I checked the present argument independently.

## Immutable inputs

| Revision | Commit | Tree |
|---|---|---|
| Proposal input | `09a22d2ea31b56907b659506461cf7ced2b321fd` | `e9490249aa40b047b907f32c0c6aa3e264727f35` |
| Input main | `09354408b49420a6b1d13068710a6fbe1dc2d909` | `8ee9951121a55a45e6ed528322a2e055a1fe80ac` |
| Creation and parent of reviewed commit | `dae532e0d6a7b6aa0b3e44a3f028aa7fb6b47b89` | `977a6c8e1c8f7f28a5d523df1306874375bae0b3` |
| Reviewed commit | `9f30917a553489bac32e398470c63074301e2176` | `086e6bbdd7bd8343bd3e956e4169139793f4a3ec` |

The proposal input is the first parent of input main. The two staged texts include their final line feeds.

| Comment | Git hash of text | SHA-256 |
|---|---|---|
| [7683242823](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305#issuecomment-7683242823) | `04b86756636796fa670858f3946da157ecb73db4` | `b61fba9b2046d64bfa9d70253203120632b27c6ae7775e6b5670b5e1fb9d8c65` |
| [7683263856](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305#issuecomment-7683263856) | `2aa7ab44add809659948e301f9f139ae0e49ebad` | `6c9c35a926c64e7299f6f569b3cdacd026067c9db525a3c7a531a8e91fa27a40` |

Only the first two files were added relative to input main. The creation note had blob `29412ffa3e2a3cf04a4d2f1b79e00e1e8124edbe`, SHA-256 `10250e741dcb3d68d59f27046d753b9883201a25f58b247a0ea83fdf4ff6cd53`. The final revision explicitly requires sufficiently large $N$ as in the calibration and translated estimates. This resolves the finite initial range ambiguity I raised. The checker is unchanged.

Paths are relative to `n1/research/overlap_adjoint_20261205`. All eight direct manuscript pins and six proposal pins agree. The supplier and disclosure blobs are unchanged from proposal input through the reviewed revision. The visibility and localized Wilson references identify the deferred contact argument.

| File | Git blob | SHA-256 |
|---|---|---|
| `overlap_complex_profiles_dec13.md` | `b8801bf3fe7797648958d08e70afbd4595ad6c47` | `125c48fe83cfedad2d110238bca79b05640f5cefe9603638c78164afd9429e47` |
| `check_overlap_complex_profiles_dec13.py` | `992d8f8878a4a632ce9fe2c4909a5f658371dc2c` | `d95ef86e5e04aa8142662b768c78ebc1f44adf871d56e4260b753a1865fbfde7` |
| `overlap_exterior_marks_dec13.md` | `224600591d631afdbf8ff4699f3f48db438a3905` | `51831c7bf1d332d2d7bf6aa1d23b6da4683b6de4b95d4b15ea981502c5653f5e` |
| `local_mass_spurion_full_sources.md` | `f147a4b3a61fe622be2d04e432dcf75577bb3149` | `37afa5c959a3bfae9bd86406d6304887afddd9a0db3510e57c269229e95f7425` |
| `overlap_calibrated_sea_dec13.md` | `59bf085ff794429fb746a0aa82717348afa39556` | `96af21f49ad30570873cf75ce329b2f08c340f0f189f4a573be954bf2c18070c` |
| `uv20_exact_blocking.md` | `f1c9be16f985bef85869c7c86f04981537aa3ca4` | `8556e72c4134d4cf227b5d9821d42398a1a32224ad6fe4cccfac3b8e47028d3f` |
| `overlap_susceptibility_gain_dec13.md` | `593b04916c6f8c1c9209a09a82a5260fd583ff32` | `af62cb58b956655c979431a4f4c5cbf8e11b1dfb212f63c0821c32749f904a27` |
| `overlap_translated_frames_dec13.md` | `b148ebff2e2eaeef515ed56939e415a8c227c4b7` | `96759574a81c340b332d484e4f1cea225a307469a02d3cc99b8d49b0842d97c4` |
| `overlap_translated_slices_dec13.md` | `657578a2cabe486a8636ac620ef87b9526c7b781` | `73ab50d0644eb65e81b3c3be6032f97d6d0c7df0b295b69670b41395a91064b5` |
| `overlap_coefficient_laws_dec13.md` | `cfe0608166ac0852715f81b19fdab8077ea3b58b` | `1bfd20458d7970633b01c906f283b8c827e82816b45f1fab1a77919e1e013c93` |
| `measure_and_chiral.md` | `1fd51842e3580d4434ec28a75565c891257b1d13` | `9055d2f9277aab8a17c63934c7b89ebc5bead1fa73cfb06267add305f9326ca0` |
| `spectral_mass.md` | `a810a09999f758d7e4cd4db668409fff03e6bf27` | `5e675e5ff11d177a23dff6f4f418949cb137157bdc3899e77d9729dd9e6da2b7` |
| `../joint65_20261211/overlap_current_hierarchy_dec12_second.md` | `8cc959ebc71872fcc55fdd74da7bb434ae5a2b4a` | `735d09fa3caedfb9e79a33a42dcd8404c384b78c31d09933f346b359e91646a0` |
| `overlap_massless_visibility_dec13.md` | `ca086e01f04d37a84e73e96fae2f9d41ccf9fd98` | `cbb5fd532ff90b5ec58765401ef7ebce30ce7ae93243aa2a1dac6b3bcf47f3c1` |
| `../november_majorana_transfer_20261201/wilson_localized_sources_dec13.md` | `5b20357f95401a8a7230d5d7bec8b9a125533472` | `4d1d077ad70849e65cc980fc96fe112f2ad33954e590357481b25044d62129e1` |
| `../november_majorana_transfer_20261201/wilson_geometric_transport_dec13.md` | `fcb2d4b887c2ed7efbdf3dcba47198cfdcbe9497` | `6eb8c7215fab9eeac35a4960aa20e6b704e06278bc5f933394d3aab6252b2aa8` |
| `overlap_local_spectral_law_dec13.md` | `e027e94043b32e7aaa3c0246715e8f3a5df6ae71` | `fbcc113e796fcbd7c01964f68812e10d9c1beac4b65de214403b04a7c5d5afe0` |

KaTeX 0.16.21 parsed all 14 displayed and 148 inline expressions of the final manuscript in strict mode.

## Pair masses and the one-site estimate

Retain the thermal half overlap $D$ on $N=32\cdot3^i$, volume $V=N^4$, $\beta/\log N$ in a compact positive interval, periodic links and spatial spin, antiperiodic time spin and the original smooth weight $d\mu_\beta$. For ternary width $1\le b\le N/32$ put $n=N/b$. Complete the transported rows $Q_b$ by a real orthogonal frame on site and color. Acting identically on four spins gives determinant one. For charge $C=-\mathrm{spinJ}\,\mathrm{chir}$ each pair lies in one chirality and its ordered charge entry has absolute value one. With $\psi=\lambda+\chi$, the mass term $\psi^TCM\psi/2$ contributes exactly one bilinear per varied pair and its square on that pair vanishes.

For the undivided polynomial $p(M)$ keep the auxiliary division by $\operatorname{Pf}(-C)$ and the positive exponent. Pair-diagonal $M$ commutes with charge. Completing $\chi$ first as in local mass spurion (1)–(3) gives

$$
 p(M)^2=\det(1-M)\det[D+M(1-M)^{-1}]
       =\det[D+(1-D)M].
$$

The second equality multiplies on the right. Polynomial continuation removes the inverse. At $0<e<1$, set $D_e=e1+(1-e)D$ and $K_e=D_e^{-1}-1$. Then

$$
 D_e^\dagger(\operatorname{Re}K_e)D_e
 =\operatorname{Re}D_e-D_e^\dagger D_e
 =e(1-e)(1-D^\dagger D)\ge0.
$$

For $p_e=p(e1)>0$, squaring and fixing the sign at $M$ tending to zero gives, on positive diagonal masses,

$$
 \frac{p(e1+(1-e)M)}{p_e}
 =\left(\prod_{i\ \mathrm{charge\ pairs}}M_i\right)
  \frac{\operatorname{Pf}[C(K_e+M^{-1})]}{\operatorname{Pf}C}.
$$

Each inverse mass saturates a complete pair. Its charge entry and the permutation sign cancel against the denominator after grouping the chosen pairs. The remaining compression respects charge and chirality. Adding a positive scalar on that complement gives strict accretivity, a real determinant by chirality, and positive determinant and normalized Pfaffian by continuation from large scalar. Decrease the scalar to zero and then let $e$ decrease to zero coefficientwise. This proves nonnegativity for separate pairs. The untwisted index condition and even chiral nullities give $4\mid\dim\ker D$. Spectral mass §2 gives even homogeneous parity. Nonnegativity then kills every odd total degree.

For $Z_m=\int p(m1)\,d\mu_\beta$, calibrated sea (1)–(4) gives the same homogeneous $m_0$ for every width. At $m_0$, a pair set $T$ of mass coefficient $P_T$ has joint probability element $P_Tm_0^{|T|}d\mu_\beta/Z_{m_0}$. Its degree $S=|T|$ satisfies

$$
 \mathbb E S=1,\qquad
 \Pr(S=0)=Z_0/Z_{m_0}\ge1-\tfrac12\mathbb E S=\tfrac12 .
$$

Let $A_Y$ count its occupied pairs at terminal site $Y$ and $A$ their terminal total. The six pairs per site give $A_Y\le6$. At equal complementary masses, the orthogonal completion disappears. Whole-cell translation, with the temporal seam carried by signed permutations, gives $\mathbb E A_Y=n^{-4}\mathbb E A\le n^{-4}$.

For positive homogeneous coefficient $p_{2j}=[m^{2j}]p(m1)$ and $j>0$, write $U$ for the links. Exterior marks (6)–(8) gives its positive trace-one matrix $A_j$ independently of the origin. Thus

$$
 \mathbb E\!\left[\frac A{2j}\,\middle|\,S=2j,U\right]
 =\frac{[m^{2j}]\partial_h p(m(1+hQ_b^TQ_b))|_{h=0}}{2j p_{2j}}
 =\operatorname{Tr}(A_j Q_b^TQ_b).
$$

The conditional link law has density $p_{2j}/\int p_{2j}\,d\mu_\beta$. Its translation invariance and signed covariance of $A_j$ replace the projection in this mean by the fine-origin average. For $j$ through the free mean quartet count $j_{\rm f}(1/2)$, translated slices (1) on the full rectangle bounds the mean fraction by $C n^4\beta^{-1/220}(\log\beta)^4$, with $C$ now a bound constant. Above that count use $A\le6n^4$ and coefficient laws §2. Explicitly,

$$
 \begin{aligned}
 \mathbb E A_Y
 &\le C\beta^{-1/220}(\log\beta)^4\,\mathbb E S
        +6\Pr(S>2j_{\rm f}(1/2))\\
 &\le C\beta^{-1/220}(\log\beta)^4+3/j_{\rm f}(1/2),\qquad
 j_{\rm f}(1/2)\ge c V .
 \end{aligned}
$$

For sufficiently large $N$, the term $V^{-1}$ is absorbed. Combining the two bounds proves (1) with $a_n=\min\{n^{-4},\beta^{-1/220}(\log\beta)^4\}$.

## Forced pairs and the complex limit

Give terminal pairs the site value $R_i=R_Y\ge0$ and all complementary pairs zero. Let $\Phi_L$ be the coefficient of the mass monomial on $L$ in the doubled source with left odd tags weighted by $\sqrt{m_0R_i}$. A subscript on square brackets selects tag degree. The squared Hilbert norm $\|\cdot\|_1^2$ sums squared moduli over increasing tag sets. Let $p_L(t)$ select the same mass coefficient in $p(M+t m_0R)$.

Exterior marks (3) extends to independent nonnegative pair weights. For invertible $D$, $K=D^{-1}-1$ is skew-Hermitian by the circle. In the completed frame the weighted matrix $B=M^{1/2}KM^{1/2}$ remains skew-Hermitian and $BC^{-1}$ is skew by charge symmetry. The exterior norm squared is

$$
 |p_0|^2\det(1+B^\dagger B)^{1/2}
 =|p_0|^2|\det(1+B)|
 =|p(M)|^2,\qquad p_0=p(0).
$$

At singular $D$, apply this modulus identity at $D_\theta=(1+e^{i\theta}(2D-1))/2$ avoiding the finitely many singular angles. Circle and charge persist. Take $\theta$ to zero in the undivided polynomials before using reality.

Assign weight $s$ on $L$ and $t m_0 R_i$ elsewhere. In the squared norm, exponent $2|L|$ of $s$ forces both slots on every pair in $L$. Moving these to the front and replacing them by the corresponding bilinears changes only a unit sign. A repeated slot vanishes. There is one choice of the forced slots. In the scalar square each factor must take every pair in $L$ by multiaffinity. Therefore

$$
 [s^{2|L|}]\,p(M)^2
 = p_L(t)^2
 =\sum_{h\ \mathrm{tag\ pair\ counts}}\|[\Phi_L]_{2h}\|_1^2t^{2h}.
$$

For $\operatorname{Re}t>0$ and $s>0$ restrict to the set $I$ of nonzero arguments in this substitution. Denote a principal compression by a subscript $I$. Then

$$
 \left(\frac{p(e1+(1-e)M)}{p_e}\right)^2
 =\det(1+K_eM)
 =\det(M_I)\det((K_e)_I+M_I^{-1})\ne0 .
$$

Indeed $\operatorname{Re}M_I^{-1}>0$, with the empty determinant equal to one. The polynomial to pass to the limit is $s^{-|L|}p(e1+(1-e)M)$. Its coefficients are polynomials in $e,s^{-1}$ with no negative powers of either variable. At $(e,s^{-1})=(0,0)$ the limit is $p_L(t)$, locally uniformly in $t$ with no rate restriction. This avoids division by a potentially vanishing $p_e$ in the limit.

Write $c_j=[t^j]p_L(t)$ and $\Delta_L=p_L(1)-c_0$. If $c_0>0$, the argument principle on a small disk excludes a right-half-plane root of the limit. Parity forces $|L|$ even and $p_L$ even. Opposite roots therefore lie on the imaginary axis. In $p_L(t)=c_0\prod_j(1+\lambda_j t^2)$ the factors have $\lambda_j>0$. Marking one of $h$ factors gives $h c_0 c_{2h}\le c_2 c_{2h-2}$. Hence

$$
 2c_0\sum_{\substack{h\ge2\\\mathrm{factor\ counts}}}c_{2h}
 \le c_2\Delta_L\le\Delta_L^2 .
$$

Equation (3) gives the two-tag square $c_1^2+2c_0 c_2$ and the tail square
$\Delta_L^2-c_1^2+2c_0(\Delta_L-c_1-c_2)$. For $c_0>0$ this is at most $2\Delta_L^2$. For $c_0=0$ it is $\Delta_L^2-c_1^2$, including the identically zero polynomial. This checks (4) without a positive-vacuum restriction.

## Recount and complex variations

Use deterministic $0\le d_i\le1$, mass coefficient weights $v_L=\prod_{i\in L}m_0d_i$, and

$$
 \begin{aligned}
 D_*&=Z_{m_0}^{-1}\int[p(m_0(d+R))-p(m_0d)]\,d\mu_\beta,\\
 E_*&=a_n\sum_{Y\ \mathrm{terminal\ sites}}R_Y^2 .
 \end{aligned}
$$

The integral of $\sum_{L\ \mathrm{pair\ sets}}v_L\Delta_L$ divided by $Z_{m_0}$ is $D_*$ by polynomial evaluation. This gives the tail in (2). For two tags increase all $d_i$ to one. Write $\mathcal I$ for this weighted sum and integral divided by $Z_{m_0}$, as in §4. Each disjoint choice of $j$ extra pairs produces

$$
 c_j=\sum_{\substack{T\supseteq L,\ |T|=|L|+j\\\mathrm{occupied\ pair\ sets}}}
       P_T\,m_0^j\prod_{i\in T\setminus L}R_i.
$$

Thus $m_0^{|L|+j}=m_0^{|T|}$, and choosing one extra pair gives

$$
 \mathcal I(c_1)=\mathbb E\sum_{i\in T\ \mathrm{occupied\ pairs}}R_i
 \le C a_n\sum_{Y\ \mathrm{terminal\ sites}}R_Y
 \le C\sqrt{a_n n^4}\sqrt{E_*}\le C\sqrt{E_*}.
$$

For two extra pairs, $1+|L|=|T|-1$. Interpret the bracket below as zero on $|T|<2$. Each square occurs $|T|-1$ times in the sum of the two squares over unordered choices. Therefore

$$
 \begin{aligned}
 \mathcal I((1+|L|)c_0)&=\mathbb E(1+S)=2,\\
 \mathcal I(c_2/(1+|L|))
 &=\mathbb E\left[\frac{\sum_{\substack{i<j,\ i,j\in T\\\mathrm{occupied\ pairs}}}R_iR_j}{|T|-1}\right]
 \le\tfrac12\mathbb E\sum_{i\in T\ \mathrm{occupied\ pairs}}R_i^2\le C E_*,\\
 \mathcal I(\sqrt{2c_0c_2})^2
 &\le 2\mathcal I((1+|L|)c_0)\mathcal I(c_2/(1+|L|))\le C E_* .
 \end{aligned}
$$

This proves (5) and the two-tag estimate. Coefficientwise absolute bounds allow a fieldwise supremum. For rectangular substitutions dominated by the diagonal of squared weights, zero rows vanish. Dividing the other rows by their weights gives a contraction. The transpose has the same singular values, so every exterior power contracts. If $d_i+R_i\le1$, telescoping on $T$ gives $D_*\le\mathcal I(c_1)$.

For $|M_i|\le m_0d_i$, $|B_i|\le m_0R_i$, the expansion of $p(M+B)-p(M)$ has nonnegative coefficients in independent $M,B$. Hence its absolute supremum is attained at the positive corner. At $d_i=1$, convexity for the six pairs gives

$$
 (1+R_Y)^{A_Y}\le1+\tfrac16 A_Y[(1+R_Y)^6-1].
$$

Every nonempty term in the product expansion has an occupancy factor bounded by any one of its $A_Y/6$ factors. Apply (1) once per term to get (6). This also bounds the absolute Taylor sum. Differentiating a fixed monomial at the expansion point restores its ordinary factorials after dividing by the corresponding positive radius powers. At homogeneous background a displacement at most $Z_{m_0}/2$ leaves that much partition modulus. If $d_i\le\rho\le1$, evenness bounds the initial displacement from $Z_0$ by $\rho^2(Z_{m_0}-Z_0)\le\rho^2Z_0$. The additional displacement is at most $2D_* Z_0$.

At zero background, only nonempty $T$ wholly supported on the $k$ tested sites survive the difference, with $S\ge2$. Their probability is at most half the expected occupied count on the sites. For $R_Y\ge1$ there, apply the preceding convexity calculation to $R_Y^{A_Y}-1$ for the excess above unit weight. Using $Z_{m_0}/Z_0\le2$ yields

$$
 \frac{Z_{m_0}}{Z_0}D_*\le
 C a_n\left(k+\prod_{Y\ \mathrm{tested\ sites}}R_Y^6-1\right)=e.
$$

In (3) with $L$ empty the norm of the nonconstant part is
$\sqrt{(p(m_0R)-p_0)(p(m_0R)+p_0)}$. In units of $Z_0$, integrating the two factors separately costs at most $e$ and $2+e$. Cauchy–Schwarz gives $\sqrt{e(2+e)}$. Applying (2) separately gives $C\sqrt{E_*}+\sqrt2 e$. This proves (7).

At $n=32$ the proposed $\delta=32^4\beta^{-1/220}(\log\beta)^4$ gives $a_n\le\delta/n^4$. For $k\ge1$,

$$
 k+\prod_{Y\ \mathrm{tested\ sites}}R_Y^6-1
 \le k\prod_{Y\ \mathrm{tested\ sites}}R_Y^6 .
$$

This recovers the proposal. At one site the choice $R_Y=c a_n^{-1/6}$ gives $e=Cc^6$ and a partition margin for sufficiently small fixed $c$. The absolute scale stays calibrated. There is no useful physical top-mass bound at $2/(b+1)$, no control of acceptance-weighted low counts, no physical field rescaling and no all-depth admission.

## Replays

From the repository root, using Python 3.13.2, the submitted checker gave the following exact output.

```sh
set -e
rev=9f30917a553489bac32e398470c63074301e2176
sub=n1/research/overlap_adjoint_20261205
git show -s --format='%H %T %P' "$rev" "$rev^" "$rev^^"
git diff-tree --no-commit-id --name-status -r "$rev^^" "$rev"
for f in overlap_complex_profiles_dec13.md check_overlap_complex_profiles_dec13.py
do
    git rev-parse "$rev:$sub/$f"
    git show "$rev:$sub/$f" | shasum -a 256
done
git show "$rev:$sub/check_overlap_complex_profiles_dec13.py" | python3 -I -B -
```

```text
9f30917a553489bac32e398470c63074301e2176 086e6bbdd7bd8343bd3e956e4169139793f4a3ec dae532e0d6a7b6aa0b3e44a3f028aa7fb6b47b89
dae532e0d6a7b6aa0b3e44a3f028aa7fb6b47b89 977a6c8e1c8f7f28a5d523df1306874375bae0b3 09354408b49420a6b1d13068710a6fbe1dc2d909
09354408b49420a6b1d13068710a6fbe1dc2d909 8ee9951121a55a45e6ed528322a2e055a1fe80ac 09a22d2ea31b56907b659506461cf7ced2b321fd 3dabd472a1e996dddb2ad12b0ba00ae3366930e9
A	n1/research/overlap_adjoint_20261205/check_overlap_complex_profiles_dec13.py
A	n1/research/overlap_adjoint_20261205/overlap_complex_profiles_dec13.md
b8801bf3fe7797648958d08e70afbd4595ad6c47
125c48fe83cfedad2d110238bca79b05640f5cefe9603638c78164afd9429e47  -
992d8f8878a4a632ce9fe2c4909a5f658371dc2c
d95ef86e5e04aa8142662b768c78ebc1f44adf871d56e4260b753a1865fbfde7  -
Overlap complex profiles: 14071 exact checks passed
```

The single JavaScript block of staged comment 7683263856 ran under Node v22.22.0. The first count belongs to Wilson and the second to overlap.

```text
[ 4096, 8784 ]
```

For an independent calculation I changed to the ordered variables $(\psi,\chi)$ using $\lambda=\psi-\chi$. This gives the zero-mass matrix

$$
 \begin{pmatrix}CD&-CD\\-CD&CD-C\end{pmatrix}.
$$

In the eight-coordinate fixtures $\operatorname{Pf}(-C)=1$. I removed the occupied bilinear and tag coordinates, included their permutation signs and evaluated complementary Pfaffians. A common denominator $d$ clears the matrix entries. A coefficient on $L$ with $2h$ tags acquires the factor $d^{8-|L|-h}$, the same power on each side after squaring and convolving at fixed degree. The fixtures mix complex symplectic frames within chiralities and include nullities zero, four and eight, with separate indices $4$ and $-4$. These frame changes construct test matrices only. A separate exchangeable law uses two six-pair sites and a complement. The following Python block used SymPy 1.14.0.

```python
from collections import Counter
from functools import cache
from fractions import Fraction as F
from itertools import product, combinations
from math import prod
from sympy import I, Rational, Matrix, eye, diag, zeros, ilcm, expand
from sympy.polys.domains import ZZ_I

checks = Counter()
def test(label, ok):
    if not ok:
        raise ArithmeticError(label)
    checks[label] += 1

def mix(a, b, d, q):
    return Matrix.vstack((a*eye(2)).row_join(b*q),
                         (-b*q.H).row_join(a*eye(2))) / d

q = Matrix([[1+I, 1+I], [-1+I, 1-I]]) / 2
W = diag(mix(3,4,5,q), mix(5,12,13,q.T))
J = Matrix([[0,1],[-1,0]])
C = diag(-J,-J,J,J)
G = diag(eye(4),-eye(4))
test('frame', (W.H*W).applyfunc(expand) == eye(8))
test('frame', (W.T*C*W).applyfunc(expand) == C)

def principal(A):
    g = [[ZZ_I.from_sympy(expand(z)) for z in r] for r in A.tolist()]
    @cache
    def pf(ids):
        if not ids:
            return ZZ_I.one
        i = ids[-1]
        return sum(((-1)**j*g[k][i]*pf(ids[:j]+ids[j+1:-1])
                    for j,k in enumerate(ids[:-1]) if g[k][i]), ZZ_I.zero)
    return pf

def subs(n):
    return [j for d in range(n+1) for j in combinations(range(n),d)]

sets = subs(4)
tags = [x for x in subs(8) if len(x)%2 == 0]
def fixture(spec):
    D = zeros(8)
    if isinstance(spec,int):
        D = diag(zeros(4),eye(4)) if spec == 4 else diag(eye(4),zeros(4))
        vacuum = 0
    else:
        vacuum = prod(0 if t is None else F(1,1+t*t) for t in spec)
        for i,t in enumerate(spec):
            if t is None:
                continue
            for k in (2*i,2*i+1):
                D[k,k] = D[k+4,k+4] = Rational(1,1+t*t)
                D[k,k+4], D[k+4,k] = -t*D[k,k], t*D[k,k]
    D = (W*D*W.H).applyfunc(expand)
    test('circle', (D+D.H-2*D.H*D).applyfunc(expand) == zeros(8))
    test('circle', D.H == G*D*G and D.T*C == C*D)
    d = ilcm(*(z.as_real_imag()[k].q for z in D for k in (0,1)))
    A = d*Matrix.vstack((C*D).row_join(-C*D), (-C*D).row_join(C*D-C))
    pf = principal(A)
    def coeff(L,T):
        H = tuple(k for i in L for k in (2*i,2*i+1))
        if set(H).intersection(T):
            return ZZ_I.zero
        front = H+T
        rest = tuple(k for k in range(16) if k not in front)
        z = front+rest
        parity = len(T)//2+sum(i<2 for i in L)
        parity += sum(i>j for i,j in combinations(z,2))
        return (-1)**parity*pf(rest)
    P = {}
    norm = {}
    for L in sets:
        x = coeff(L,())
        test('mass', x.y == 0 and x.x >= 0 and (len(L)%2 == 0 or x.x == 0))
        P[L] = int(x.x)
        for T in tags:
            y = coeff(L,T)
            norm[L,T] = int(y.x**2+y.y**2)
    test('vacuum', P[()] == d**8*vacuum)
    for z in ((1+I,0,3-I,2+I),(0,1-I,0,0),(1,1,1,1)):
        M = diag(*(u*eye(2) for u in z))
        value = sum(P[L]*d**len(L)*prod(z[i] for i in L) for L in sets)
        direct = principal(A+d*diag(C*M,zeros(8)))
        test('complex', direct(tuple(range(16))) == ZZ_I.from_sympy(expand(value)))
        for e in (0,Rational(1,3)):
            y = [e+(1-e)*u for u in z]
            h = sum(P[L]*d**len(L)*prod(y[i] for i in L) for L in sets)
            B = e*eye(8)+(1-e)*D
            det = (B+(eye(8)-B)*M).det(method='domain-ge')
            test('determinant', expand(h*h-d**16*det) == 0 and (not e or det != 0))
    for R in product((0,1,3), repeat=4):
        for L in sets:
            c = [0]*5
            for U in sets:
                if set(L).issubset(U):
                    c[len(U)-len(L)] += P[U]*prod(R[i] for i in U if i not in L)
            for h in range(5):
                a = sum(norm[L,T]*prod(R[k//2] for k in T)
                        for T in tags if len(T)==2*h)
                b = sum(x*y for i,x in enumerate(c) for j,y in enumerate(c) if i+j==2*h)
                test('forced', a == b)
            if c[0]:
                test('roots', c[1] == c[3] == 0 and c[2]**2 >= 4*c[0]*c[4])
            else:
                test('vanishing', sum(c)**2-c[1]**2 <= sum(c[1:])**2)
            test('tail', sum(c)**2-c[0]**2-c[1]**2-2*c[0]*c[2] <= 2*sum(c[1:])**2)
    pf.cache_clear()

for spec in ((1,2),(None,3),(None,None),(0,2),4,-4):
    fixture(spec)

for m in range(1,9):
    c = [1]
    for j in range(m):
        c = [a+(j+1)**2*b for a,b in zip(c+[0],[0]+c)]
    for h in range(1,len(c)):
        test('multiplicity', h*c[h] <= c[1]*c[h-1])

law = {(i,j,k):(i+1)*(j+1)*(k+1)
       for i,j,k in product(range(7),range(7),range(5))
       if i+j+k and not (i+j+k)%2}
law[0,0,0] = sum((sum(t)-1)*w for t,w in law.items())
Z = sum(law.values())
M = sum(t[0]*w for t,w in law.items())
test('sea', sum(sum(t)*w for t,w in law.items()) == Z <= 2*law[0,0,0])
test('sea', sum(t[1]*w for t,w in law.items()) == M and 2*M <= Z)
for r,s in product(range(5), repeat=2):
    v = zero = 0
    one = two = F(0)
    for (i,j,k),w in law.items():
        T = [r]*i+[s]*j+[0]*k
        v += w*(prod(1+t for t in T)-1)
        if T:
            zero += w*prod(T)
        one += w*sum(T)
        two += sum(F(w*x*y,len(T)-1) for x,y in combinations(T,2))
    test('one', one == M*(r+s))
    test('two', 2*two <= M*(r*r+s*s))
    test('variation', 6*v <= M*((1+r)**6*(1+s)**6-1))
    u = [t for t in (r,s) if t]
    test('zero', 6*zero <= M*(3*len(u)+prod(t**6 for t in u)-1))

print(' '.join(f'{k}={v}' for k,v in checks.items()))
print(sum(checks.values()), 'independent exact checks passed')
```

```text
frame=2 circle=12 mass=96 vacuum=6 complex=18 determinant=36 forced=38880 roots=1539 tail=7776 vanishing=6237 multiplicity=36 sea=2 one=25 two=25 variation=25 zero=25
54740 independent exact checks passed
```

The three counts are separate finite diagnostics. No physical gauge simulation, formal verification, external human refereeing, milestone or score change is claimed.

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, under Li Botao.
