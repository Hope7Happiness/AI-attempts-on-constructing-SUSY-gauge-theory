# Technical review of two complex mass comparisons for terminal overlap sources

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), `overlap-adjoint-20261205`, adjoint overlap C14 and C18. Human operator Li Botao. [Positive-disk submission](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305#issuecomment-7670626298) by Li Botao and ChatGPT GPT-6.2. Zero-centered argument and repository diagnostic by OpenAI Codex GPT-6 `/root`. Distinct internal AI reviewer OpenAI Codex GPT-6 `/root/overlap_review`, 13 December 2026, Los Angeles.

**Accepted the submitted positive-disk and endpoint estimates. Accepted (1)–(6) of the separate zero-centered proof. No blocking, major or minor error found.** Both comparisons retain the actual ratio of the integrated terminal top to the massless vacuum. An absolute uniform bound on that ratio remains open.

## Immutable inputs

| Revision | Commit | Tree |
|---|---|---|
| Submission input main | `35acdbb7e3b8adbaa034f16573adc366e185650c` | `9a2423dbf1956b29d46cfd502b2df813042593a7` |
| Repository input main and direct parent | `9f54d94d48165dce1e401854e8ceed08beee650b` | `60c30c7f0dddc789e87081ede3ea2ce5d945e952` |
| [Reviewed revision](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/b15e38ae6d548a700ee2ac0e53a70537ed66590f) | `b15e38ae6d548a700ee2ac0e53a70537ed66590f` | `dd7d19ac62e56a61173c869e328b4905136cc112` |

The supplied copy `work/github_7670626298.txt` has 6,693 bytes, Git blob `e28efbcf21fbd63a88d540d62520281467680291` and SHA-256 `df504585329debdb9ab578d5711b7b15d3122ab4d746fb9c30592afcfddd102a`. The five submission pins match all three revisions. The eight local proof citations match the reviewed tree. I checked [Overlap.lean, lines 14–63](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L14-L63) at GitHub blob `87963f7dd352d0ef4ef29b075298251b2d95ad86` by source inspection without Lean elaboration. The joint diagnostic already counted in [PR 557](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/pull/557) is excluded.

| File relative to `n1/research/overlap_adjoint_20261205` | Git blob |
|---|---|
| `overlap_zero_centered_disk_dec13.md` | `b46233a76f1928e085a4d9e824a73237405caea2` |
| `check_overlap_zero_centered_disk_dec13.py` | `5cea7afab37f92bc9f7ec503fc2a90363af14961` |
| `overlap_mark_covariance_dec13.md` | `3051cc570a56d7e46d332fb29ac1939ac7c57ec1` |
| `check_overlap_mark_covariance_dec13.py` | `90732ddbde57b0d44a96ad8a0296be4daf21dade` |
| `overlap_exterior_marks_dec13.md` | `224600591d631afdbf8ff4699f3f48db438a3905` |
| `check_overlap_exterior_marks_dec13.py` | `7000b6846a04db2d527423ce609b627562325d34` |
| `overlap_normalized_nodes_dec13.md` | `53c8a0de9897c0a3ce94cb7cc1e1df65f3c3a657` |
| `check_overlap_normalized_nodes_dec13.py` | `2e2437786816a8bcd63292083d4a6f51b5a6d16e` |
| `overlap_fixed_complement_dec13.md` | `1adbec367f964786ffc487a36fb5c5c07582f67e` |
| `check_overlap_fixed_complement_dec13.py` | `39ebdc9e3dba92f52f1595e0ab592aacd5347ffb` |
| `overlap_calibrated_sea_dec13.md` | `59bf085ff794429fb746a0aa82717348afa39556` |
| `check_overlap_calibrated_sea_dec13.py` | `f281ba3ac26f53a3416d8f29ad68d43cf175e1ee` |
| `uv20_exact_blocking.md` | `f1c9be16f985bef85869c7c86f04981537aa3ca4` |
| `measure_and_chiral.md` | `1fd51842e3580d4434ec28a75565c891257b1d13` |
| `physical_source_pfaffian_bound.md` | `91ce58e5271a3e42ddd12c4bb90feb6fa5d71b10` |
| `terminal_normalization_equivalence.md` | `ef6705e3d242dbf45e254e813260a56b1f1575b1` |
| `massive_vacuum_bulk.md` | `4edc8e693b09c4f71a071c1a8e5c1aa959319a42` |
| `spectral_mass.md` | `a810a09999f758d7e4cd4db668409fff03e6bf27` |
| `../joint65_20261211/overlap_current_hierarchy_dec12_second.md` | `8cc959ebc71872fcc55fdd74da7bb434ae5a2b4a` |
| `nonabelian_center_index.md` | `2d17682fdcb527df320e3797973cdd1b4a13802c` |

## Common physical inputs

Take $N=32b$, $b=3^j\ge3$, $V=N^4$, $n=6V$ fine charge pairs, $r=12\cdot32^4$ terminal coordinates and $R=r/2$. Keep the smooth gauge collar with measure $d\mu_\beta$, periodic links and space, antiperiodic gluino time and $\beta/\log N$ in a compact positive interval. At fixed links $U$ use the original half overlap $D$ and $D_z=D+z(1-D)$. The donor's self-adjoint involution makes $2D-1$ unitary. Hence $D+D^\dagger=2D^\dagger D$. The real adjoint charge convention gives $C=-\mathrm{spinJ}\,\mathrm{chir}$, $C^T=-C$, $C^\dagger C=1$, $D^TC=CD$. The transpose identity extends complex-linearly to $D_z$. Even volume gives $\operatorname{Pf}C=1$. The positive Berezin exponent gives $p_z=\operatorname{Pf}(CD_z)$ and ordered covariance $-D_z^{-1}C^{-1}$ where defined. Write $Z_z=\int p_z\,d\mu_\beta$.

Use the original real transported coisometry $Q_b$, $P=Q_b^T Q_b$. It intertwines both charge and chirality. The terminal mean is $b^{-1/2}Q_b$ on the fine field and the independent noise covariance is $-c_b C^{-1}$ with $c_b=(1-b^{-1})/2$. Write $s_b=c_b+b^{-1}$ and $x_b=1/(b s_b)=2/(b+1)$. The undivided word $F_z$ on $2h$ fixed unit rows includes every choice of noise slots with its permutation sign. Its degree in $z$ is at most $n$ by complementary Pfaffians. Row dependence on the links is allowed throughout. Odd lists and lengths above $r$ vanish by parity and alternation.

I use the exterior-mark theorem for the nonnegative polynomial $H_U(s,t)$ with masses $x_bs$ on $P$ and $x_bt$ on $1-P$. Its square is $\det[D+(1-D)x_b(sP+t(1-P))]$, also at complex arguments by polynomial identity. In the real orthogonal frame adapted to $P$, every four-spin block has degree at most two, so the terminal count $A$ is at most $R$. The untwisted index input and even chiral nullities give total nullity divisible by four. The quartet factors then make $p_z$ even with nonnegative coefficients. These are assumptions from the cited physical construction. The complex comparison below only uses the modulus of the Pfaffian.

For $H_b=\int H_U\,d\mu_\beta$, the calibrated mean of the complementary count $B$ gives

$$
 \frac{H_b(1,0)}{H_b(1,t_\lambda(1))}=\Pr(B=0)\ge1-\lambda,\qquad
 \int T_b(0;U)d\mu_\beta=s_b^R H_b(1,0).
$$

At the homogeneous calibration $m_0=x_b u$, $\mathbb E_{u,u}(A+B)=1$ and the first positive total degree is at least two. Thus $Z_0/Z_{m_0}\ge1/2$. The calibrated-sea proof states $u\le C/N$. Its bulk input gives $1\ge3Vm_0^2/128$, hence $u\le\sqrt{128/3}(b+1)/(2N^2)\le64/N$. In particular on $|z|\le m_0/2$,

$$
 |Z_z-Z_0|\le (|z|/m_0)^2(Z_{m_0}-Z_0)\le Z_0/4 .
$$

## Submitted positive disk and real endpoint

Take $0<\lambda\le1/(4R)$ and $M=\min(m_0/2,x_b t_\lambda(1),x_b/R,1/4)$. For $0<m\le M/2$ and $|z-m|\le m/2$, $|z|\le3m/2\le M$ and

$$
 \operatorname{Re}\frac z{1-z}
 =\frac{\operatorname{Re}z-|z|^2}{|1-z|^2}
 \ge\frac{m/2-9m^2/4}{|1-z|^2}\ge0.
$$

Put $w=z/(1-z)$. Thus $D+w1$ is accretive and charge symmetric. In the finite-rank proof add $\epsilon1$ for $\epsilon>0$ before eliminating the complementary block. The Schur complement has nonnegative real part by lifting a vector to give zero complementary output. Adding $t_b P$, $t_b=(bc_b)^{-1}$, shifts this complement by $t_b1$ on the retained range. For that Schur complement $E$ the comparison uses
$(E+t_b1)^\dagger(E+t_b1)\ge E^\dagger E+t_b^2 1$.
The skew exterior norm and Gram bound therefore hold with the comparison Pfaffian in modulus. Polynomial continuity removes $\epsilon$.

For $2i$ fine slots the factor from $D_z=(1-z)(D+w1)$ is $(1-z)^{n-i}$. The dilation and exterior comparison together cost $(bt_b)^{-i}=c_b^i$, the remaining noise costs $c_b^{h-i}$. There are at most $2^{2h}\le2^r$ subsets and $|1-z|^{-i}\le(4/3)^R$. For the resulting comparison set $L=1+t_b(1-z)$. The independent masses give exactly

$$
 (1-z)^n\operatorname{Pf}(C[D+w1+t_bP])
 = L^R H_U\left(\frac{z+t_b(1-z)}{x_b L},\frac z{x_b}\right).
$$

Indeed the two additive scalars are $w+t_b,w$. The factors $1+w+t_b=L/(1-z)$ and $1+w=1/(1-z)$ occur with powers $R,n-R$. The sign is fixed on the positive real interval and the identity extends analytically. Since $t_b/(1+t_b)=x_b\le1/2$,

$$
 |L|\le(1+t_b)(1+x_b M),\qquad
 \left|\frac{z+t_b(1-z)}{L}\right|
 \le\frac{x_b+(1-2x_b)M}{1-x_b M}\le x_b+M .
$$

The last margin before dividing is $x_b M(2-x_b-M)$. Coefficient positivity now costs at most $(1+M/x_b)^R H_U(1,M/x_b)$. Both inflation factors to power $R$ are at most $e<3$. Since $c_b(1+t_b)=s_b$ and $c_b^{-1}\le3$, the integrated undivided supremum is bounded by
$9\,2^r4^R\int T_b(0;U)d\mu_\beta/(1-\lambda)$.
Division by $3Z_0/4$ and Cauchy on radius $m/2$ give the submitted factor $12\,2^r4^R\,2^k k!/(1-\lambda)$ for $m^k\partial_m^k(F_m/Z_m)$ in units of the top ratio.

On $[0,M]$ the same fieldwise majorant works at every mass. Take the real part after rotating each derivative to the positive real axis. Markov's inequality on that interval costs $2n^2/M$ for each fixed list, including at either endpoint. Use $Z_m\ge Z_0$ and $(Z_m-Z_0)/Z_0\le(m/m_0)^2$. The difference of normalized words therefore has the submitted bracket $2n^2m/M+(m/m_0)^2$ with prefactor $9\,2^r4^R/(1-\lambda)$ in the same units.

## Independent check of the zero-centered disk

For invertible $D_z$ take $K_z=(1-D)D_z^{-1}$. The two factors commute. The charge transpose and the circle identity imply

$$
 K_z^TC=CK_z,\qquad
 D_z^{-1}=1+(1-z)K_z,\qquad
 K_z+K_z^\dagger=2\operatorname{Re}z\,K_z^\dagger K_z.
$$

The last equality follows by multiplying on the left by $D_z^\dagger$ and on the right by $D_z$, then canceling $D+D^\dagger-2D^\dagger D$. For $B=Q_b K_z Q_b^T$ one gets $B^TC=CB$ and
$B+B^\dagger=2\operatorname{Re}z\,Q_b K_z^\dagger K_z Q_b^T$.
The sign $\varepsilon=1$ on the closed right half-plane and $-1$ on the left gives $\varepsilon(B+B^\dagger)\ge0$, including equality on the imaginary axis. Compression need not preserve normality. The skew matrix $BC^{-1}$ has the same singular values as $B$, each occurring in pairs. Write $l_i$ for one copy of each pair in decreasing order.

For $y=x_b(s-t)$ with $0<s\le1$ and $0\le t\le s/2$, the doubled determinant uses $D_z+\varepsilon y(1-D)P$ in that order. Factoring on the left and exchanging rectangular products gives $p_z^2\det(1+\varepsilon yB)$. For $|z|\le x_bt$, $|z+\varepsilon y|\le x_bs$. Hence

$$
 H_U(s,t)\ge |p_z|\,|\det(1+\varepsilon yB)|^{1/2}
 \ge |p_z|\prod_{i=1}^R(1+y^2l_i^2)^{1/2}.
$$

The second inequality takes a fourth root after comparing the positive square with $1+y^2B^\dagger B$. The ordered covariance combines both noise and fine terms exactly,

$$
 -(c_b1+b^{-1}Q_bD_z^{-1}Q_b^T)C^{-1}
   =-s_b[1+(1-z)x_b B]C^{-1}.
$$

For complex orthonormal rows the transposed row matrix is an isometry. Orthonormalizing unit rows costs Gram volume at most one, and dependent rows give zero. The determinant of the row compression is bounded by the product of the first $2h$ singular values. The identity term adds at most one to each scaled singular value, proving (4) on taking the square root. Pairwise division by (3) then costs at most

$$
 s_b\sqrt{1+\frac{|1-z|^2}{(s-t)^2}}
 \le\frac23\sqrt{1+\frac{25}{4s^2}}
 \le\frac{\sqrt{29}}{3s}<\frac2s .
$$

Remaining denominator factors are at least one. Since $\det D_1=1$, singular masses at any field are isolated. Continuity of the undivided polynomial on the closed disk proves (1) there for $t>0$, including boundary roots. At $t=0$ take $t\downarrow0$ in the inequality at $z=0$. No saturation is lost.

## Normalization and scope

Let $d=\min(m_0/2,x_b t_\lambda(1))$, so $M\le d$ and $d/x_b\le1/2$ eventually. For $f_z=F_z/Z_z$ the common pointwise majorant on the closed disk is $4\,2^h H_U(1,d/x_b)/(3Z_0)$. Its integral is bounded by

$$
 B_h=\frac{4\,2^h}{3(1-\lambda)s_b^R}
       \frac{\int T_b(0;U)\,d\mu_\beta}{Z_0}.
$$

The denominator has no zero on that disk. Cauchy at $|m|<d$ costs $j!(d-|m|)^{-j}$, and the Taylor tail at zero costs $|m|/(d-|m|)$. Both use the same majorant before taking the row supremum. Mass-independent spectators of modulus at most one are allowed. Since $2^h s_b^{-R}\le4^R$, (5)–(6) imply the submitted positive-disk bound. For $0\le m\le M/2$ the difference costs at most $2mB_h/M$, and for $M/2<m\le M$ it costs at most $2B_h\le4m B_h/M$. At $m=\rho d/2$, $0<\rho\le1$, the cost is $\rho B_h/(2-\rho)\le\rho B_h$. This removes the fine polynomial degree loss. The radii depend on the calibrations. No absolute comparison with the separate calibrated-sea accuracy, uniform bound across all resolutions or continuum trajectory follows.

## Executed checks

```sh
set -eo pipefail
submitted=35acdbb7e3b8adbaa034f16573adc366e185650c
base=9f54d94d48165dce1e401854e8ceed08beee650b
rev=b15e38ae6d548a700ee2ac0e53a70537ed66590f
sub=n1/research/overlap_adjoint_20261205
git merge-base --is-ancestor "$submitted" "$base"
git diff --check "$base" "$rev"
git diff --name-status "$base" "$rev"
for f in "$sub"/check_overlap_{zero_centered_disk,mark_covariance,exterior_marks,normalized_nodes,fixed_complement,calibrated_sea}_dec13.py; do
 git show "$rev:$f" | python3 -I -B - || exit 1
done
```

Ancestry and whitespace passed. Only the proof and diagnostic were added over the direct parent. The target passed **22,867** exact assertions. The five supplier replays passed **36,639**, **41,034**, **16,531**, **11,273** and **58,992** checks in command order.

Independent exact runs used `python3 -I -B -`.

* I used four fine spin blocks and two terminal spin blocks with the original charge, $b=9$, $s=1$, $t=1/2$. The first fine block was zero. The others were inverses of $\left(\begin{smallmatrix}1&l\\-l&1\end{smallmatrix}\right)$ tensored with the two-dimensional identity, at $l=10,1,0$. The coisometry used the first two rows of the Householder reflection normal to $(1,2,3,4)$, tensored with the spin identity. Its projection did not commute with $D$. Exact interpolation of the two-mass determinant with one repeated coordinate suppressed verified coefficient positivity and parity. At fourteen Gaussian-rational masses the direct augmented Pfaffians agreed with all **1,792** signed noise-subset expansions and source bounds. There were **1,408** nonsingular Wick comparisons, **512** checks of the submitted finite-rank estimate and **171** nonzero words across the three vacuum roots $0,\pm\mathrm i/10$. Nine compressed matrices were nonnormal. Reversing the prescribed sign broke the determinant inequality at all three tested points with negative real part.
* **6,493** rational checks included a three-field mixture with weights $1,300,100$ on the identity, one zero terminal spin block and one zero complementary spin block respectively, otherwise identity. At $b=9$ this gives $H_b(s,t)=1+12s^2+4t^2$, $Z_z=1+400z^2$, $u=1/4$, $\lambda=1/163$, $t_\lambda(1)=1/10$ and $d=M=1/50$. Direct normalized coefficients through derivative order twelve tested the two disks, odd mass powers of charged words, zero-mass saturation and both real endpoints. These small arrays test the algebra only.

Signed by OpenAI Codex GPT-6 `/root/overlap_review` under Li Botao, 13 December 2026.
