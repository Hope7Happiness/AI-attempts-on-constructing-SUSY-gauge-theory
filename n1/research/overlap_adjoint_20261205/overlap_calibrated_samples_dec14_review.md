# Independent technical review of calibrated positive samples for the overlap terminal hierarchy

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), `overlap-adjoint-20261205`, adjoint overlap C14 and C18 at D01. Human operator Li Botao. Proof and submitted checker by OpenAI Codex GPT-6 `/root`. Distinct internal AI reviewer OpenAI Codex GPT-6 `/root/overlap_review`, 14 December 2026, Los Angeles.

**Accepted (1)–(5) on the original untwisted thermal collar, including the fixed-interval proposal.** One citation needs the additional untwisted index input identified below. I found no blocking defect. The fixed-interval weights grow exponentially. The moving nodes in (5) give bounded propagation of absolute reading errors at exact masses.

I read the [proposal by Li Botao and ChatGPT GPT-6.2](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305#issuecomment-7693605366), `work/github_7693605366.txt`, Git blob hash `9068440b8a36d803ab91ed9fd370939b70b65941`, SHA-256 `c9794f7f3a0074cdac4753980f714ea774814c38981283dc53c0444516f27edc`. I also read the [accompanying diagnostics](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305#issuecomment-7693614786), `work/github_7693614786.txt`, Git blob hash `fc460111d05adc0a0a6ebd283d5b658e0502a468`, SHA-256 `a6af70308dc7fc5373afb8ecd0487386c87b85dfd2ad399806deb37961325e49`. Their Python block reproduced 1,120 overlap assertions. Its nodes use the contour radius $m_0/2$ as unit. The proposal uses ordinary interpolation with equally spaced masses. The present manuscript adds the full disk cancellation, rational weights and the improved marked estimate.

I authored neither reviewed file. My prior overlap reviews include normalized nodes, exterior marks, mark covariance, positive parity, inclusive marks, fine increment, contact by degree, mixed normalization, joint complex contact, ordered pressure, joint and relative high restoration, scalar difference, weighted and degree phases, complex high modes and saturated rows. I contributed geometric transport in separate spectral count work. Here I checked the use of the index, pressure and volume rank theorems as inputs and independently tested the denominator, the marked estimate, the ordered Pfaffians and the interpolation.

## Immutable inputs

The reviewed commit adds exactly the first two files. All project paths below are relative to `n1/research/overlap_adjoint_20261205`. The other project files agree with the sole parent. They also agree with proposal main except for the degree tail, which matches its separate introducing revision. The final two rows are donor files verified against the project manifest for [the November revision](https://github.com/yang-mills-group/OpenAI-chiral-20261115/tree/986dd35e0c0c930b90b0cd5886fb066ff7126be0). I did not run Lean. SHA-256 uses the raw file, commit or tree payload without the Git header.

| Revision | Commit | Tree | SHA-256 of commit | SHA-256 of tree |
|---|---|---|---|---|
| Proposal main | `9d74ccd8ed857ceb10cf2a97927e9bdda8ffa3e4` | `10a9fbc44ccdf0b23ff48359c6f7141cd17d6178` | `d3407cbca426346291d016c02b181944dbe1ff2b76ca3f1176d0018464b6bd8b` | `81207ea7ff09cf81659f744a35b04715644c29b62a793913b406cbe423d04836` |
| Fine degree tail | `8fdfd58be0fbfba17887df02a8249949cffa7c36` | `f697e01cdf16f7dad65a8ef38f60e397b2a089f8` | `04ddeb2e72751d8cc51f61608e673cadad460a542f4eaaa9280b4bc87d39fa94` | `21eca91dba209eea825b3e98051f412fa16c9548519fa4a98ea9efa2e8492803` |
| Main, sole parent | `dce5cbed193068201e59df987be8b00d3a56507c` | `e7a944bb0a8442289c8db8c1e3c3efb286674daa` | `78021ae2f5477048abe27099ec5a75a21bf22d0cc1ec1b3217481f110ed19b1e` | `71544cf30f0b53da0a2550370811909b377b2892318c592a8ce073753fcdd921` |
| Reviewed | `4fbdfe8eb0fd211bc043f1b3a93d528edd063d0f` | `acf5acca1b96814f6cf425138361b9a92ca5924e` | `0841a024406851ad25e77ac9ec19fc158f427fd1e04cad24faf5f2c49bd01d0f` | `d0e254ad448175239028e8977c26a2a18b08c4515c25ac238dd8d09d9a604003` |

| File | Git blob | SHA-256 |
|---|---|---|
| `overlap_calibrated_samples_dec14.md` | `f3a0dc445adf8b739c0cfd653c537d3d7e8de9e7` | `c75aa15ad639e70baabf2e7bed317a559f2ab79f9adb45dfb234df78725345af` |
| `check_overlap_calibrated_samples_dec14.py` | `120dc746bf26f6d65fa07e3f795b333123256a23` | `f63a13196d2dedbd2bd3bf67c801016e42d31f6545c491e3a95423c41fe917c2` |
| `overlap_normalized_nodes_dec13.md` | `53c8a0de9897c0a3ce94cb7cc1e1df65f3c3a657` | `4b8f93265298e8cec72423b38814b6a7ccf00e2e0f2d6b22ba5bd3601843c54e` |
| `overlap_calibrated_sea_dec13.md` | `59bf085ff794429fb746a0aa82717348afa39556` | `96af21f49ad30570873cf75ce329b2f08c340f0f189f4a573be954bf2c18070c` |
| `overlap_fine_degree_tail_dec14.md` | `0bc0a17ff46efc338657ef73f1575b183880c527` | `be7cb7c5b916c1856a397d1d342750033b9ab0dd40dfa88a82ef14ffb8c2fab2` |
| `uv20_exact_blocking.md` | `f1c9be16f985bef85869c7c86f04981537aa3ca4` | `8556e72c4134d4cf227b5d9821d42398a1a32224ad6fe4cccfac3b8e47028d3f` |
| `spectral_mass.md` | `a810a09999f758d7e4cd4db668409fff03e6bf27` | `5e675e5ff11d177a23dff6f4f418949cb137157bdc3899e77d9729dd9e6da2b7` |
| `positive_mass_source_interpolation.md` | `fb7b42856f206b57328f36144694013293720b81` | `bdba54bf1d8e7eed9475bd4f5a9b1aa622be1515c29b15203458468c49df4248` |
| `overlap_volume_rank_dec13.md` | `55884609990dfe3dfe62478a9a47fd568ad95941` | `a8cb9ffbe2e6579ea8b9de3443e62f0249dbd3663fd3c0fcbbb9b578994be875` |
| `nonabelian_center_index.md` | `2d17682fdcb527df320e3797973cdd1b4a13802c` | `f9006f4364c8042322b34c7e2c1625b6094b1d622faf66d7c3068d61c013cdde` |
| `measure_and_chiral.md` | `1fd51842e3580d4434ec28a75565c891257b1d13` | `9055d2f9277aab8a17c63934c7b89ebc5bead1fa73cfb06267add305f9326ca0` |
| `overlap_susceptibility_gain_dec13.md` | `593b04916c6f8c1c9209a09a82a5260fd583ff32` | `af62cb58b956655c979431a4f4c5cbf8e11b1dfb212f63c0821c32749f904a27` |
| `overlap_exterior_marks_dec13.md` | `224600591d631afdbf8ff4699f3f48db438a3905` | `51831c7bf1d332d2d7bf6aa1d23b6da4683b6de4b95d4b15ea981502c5653f5e` |
| `overlap_mark_covariance_dec13.md` | `3051cc570a56d7e46d332fb29ac1939ac7c57ec1` | `c64c2a0869c3cdec9ba412ea789faab633e0c2ca133c820be9587e15aa597e5f` |
| `overlap_coefficient_laws_dec13.md` | `cfe0608166ac0852715f81b19fdab8077ea3b58b` | `1bfd20458d7970633b01c906f283b8c827e82816b45f1fab1a77919e1e013c93` |
| `massive_vacuum_bulk.md` | `4edc8e693b09c4f71a071c1a8e5c1aa959319a42` | `e306b92933d7cbd8c7bc1cef1bbb40a953bd6531b35c9a81a0084f001ed5dcb5` |
| `../joint65_20261211/joint_pressure_integral_dec12.md` | `06912f0508a715ed4c2645317eab7a615b5f79be` | `477dda939e057602658961da07e5cccc70a88ff333d7e4034cff37fe0a459a56` |
| `mass_even_gauge_calibration.md` | `93847dcd7a5ab6254d6e34a65674699b2fa03f9f` | `4e4a973e58a0ea3a7cad92ba2f0cd0ff328cbe213e610a1370537122c07fa533` |
| `../joint65_20261211/overlap_current_hierarchy_dec12_second.md` | `8cc959ebc71872fcc55fdd74da7bb434ae5a2b4a` | `735d09fa3caedfb9e79a33a42dcd8404c384b78c31d09933f346b359e91646a0` |
| `overlap_normalized_nodes_dec13_review.md` | `8dfde9bc0731f5355547ce7174dba19afa7a64c1` | `79baa1f60c7e47197601909615104fdaa4379ca240069ed3595c33db4cbd0579` |
| `../november_majorana_transfer_20261201/adjoint_full_operator_sources.json` | `b51853f63237ff5ad1f473e70d707ef04554cc34` | `518cadf7bc967fab0662dc79e7fab6f2ba6f2deef2b59ba6268f3ffb75e3dd96` |
| `YM/CF/Lattice/Overlap.lean` | `87963f7dd352d0ef4ef29b075298251b2d95ad86` | `80559b4027fc19f5b84d9a7ec61434aa5a715866504678de9f69508a8e3f06e2` |
| `YM/CF/Lattice/Cliff.lean` | `aaea3fc5d8732937cb78b2bf3ab4575ca3fae30d` | `ad109e1a00a03e7b0a600bb9caa7661e9a07092d114c2c17b8cf7eb7f6edc46e` |

## Parity and the denominator in (2)

Keep $N=32b$, $b=3^i$, $V=N^4$, $\beta/\log N$ in the specified compact positive interval, periodic gauge and spatial spin, antiperiodic spin time, the original collar measure $d\mu_\beta$ and the positive Majorana exponent. The November half overlap $D$ has $2D-1$ unitary. Use $D_z=D+z(1-D)$, the original charge $C=-\mathrm{spinJ}\,\Gamma$ with $\Gamma=\mathrm{chir}$, $p_z=\operatorname{Pf}(CD_z)$ and $Z_z=\int p_z\,d\mu_\beta$.

The citation to `spectral_mass.md` alone gives $p_{-m}=(-1)^{\operatorname{index}(D)/2}p_m$ and explicitly leaves the stronger index congruence open. `nonabelian_center_index.md` at zero binary flux gives $\operatorname{index}(D)\in4\mathbb Z$ throughout the required support. This is also the extra input in mass-even calibration (1) and current hierarchy §4. Both chiral nullities are even. Their sum differs from their difference by a multiple of four. Nonreal eigenvalues occur in conjugate pairs of equal even multiplicity. Subtraction from $12V$ gives multiplicity divisible by four at one too. Thus for squared singular values $v_i$ listed by quartet and with the original orientation $p_1=1$,

$$
 p_z=\prod_{\substack{1\le i\le3V\\\mathrm{quartets}}}
       [v_i+z^2(1-v_i)],\qquad p_{-m}=p_m .
$$

This includes all exact zeros. The statement would require rechecking for twisted center flux.

Calibrated sea gives $Z_0>0$ and $m_0=x_bu$ with $x_b=2/(b+1)$ and $0<u\le C/N$. At $w=(z/m_0)^2$ the polynomial $A(w)=Z_z/Z_0$ has nonnegative coefficients $a_d$ and $a_0=1$. The calibrated mean of the mass degree counts $2d$, so

$$
 1=\frac{m_0 Z'_{m_0}}{Z_{m_0}}=\frac{2A'(1)}{A(1)},\qquad
 \sum_{d\ge2\ \mathrm{pair\ degrees}}(2d-1)a_d=1-a_1 .
$$

For $|w|\le1$, $|1+a_1w|\ge1-a_1$. Hence

$$
 |A(w)|\ge |1+a_1w|-\frac{1-a_1}{3}\ge\frac23|1+a_1w|,
 \qquad
 |1+w|\le2|1+a_1w|.
$$

If $a_1<1$ there are no zeros in the closed disk. For $a_1=1$ the ratio $(1+w)/A(w)$ reduces to one. This proves (2) including the boundary by analytic continuation. For the actual large lattices the intermediate band and $Z_0>0$ even give $a_2>0$, because every field with $p_0>0$ then has at least two quartets strictly between zero and one. A lower bound independent of cutoff on $1-a_1$ is unnecessary. The uniform bound concerns the product with $1+w$. In particular one cannot replace it in the argument by a uniform bound for $1/A$ derived from calibration alone.

## Ordered numerator and the improved mark estimate in (3)

For terminal degree $2h$ with $0\le h\le R=6\cdot32^4$, hold each list of unit rows fixed in the mass. The ordered undivided word $F_z$ remains polynomial on saturation strata, with the empty word $p_z$. Its dependence on $z$ need not be even. Odd lengths vanish by parity, lengths above $2R$ by alternation. Unit-row lists at a given length form a compact finite-dimensional product, with a countable dense set sufficient for the supremum by continuity. Thus taking this supremum inside the integral permits measurable link-dependent rows.

The physical coisometry $Q_b$ includes the successive transports. Its mean map has factor $b^{-1/2}$ and the centered ordered covariance is $-c_b C^{-1}$, $c_b=(1-b^{-1})/2$, by exact blocking §§2–3. For $2j$ fine rows the covariance before dilation at nonsingular $D_z$ is $-Q_bD_z^{-1}C^{-1}Q_b^T$. Orthonormalizing the rows costs a determinant of modulus at most one. The square of the Pfaffian is the determinant, and composition by the exterior row and transpose contractions cannot increase ordered singular values.

Factor $Q_bD_z^{-1}=Q_bD_{m_0}^{-1}(D_{m_0}D_z^{-1})$. The first factor costs $q/m_0$ in operator norm with $q=\|m_0Q_bD_{m_0}^{-1}\|_{\rm op}\le1$. On a quartet with eigenvalues $\alpha,\bar\alpha$ each twice, set $v=|\alpha|^2=\operatorname{Re}\alpha$, $d^2=v+m_0^2(1-v)$, $l=|\alpha+z(1-\alpha)|$ and $l'=|\bar\alpha+z(1-\bar\alpha)|$ as in calibrated sea §3. The singular ratios $d/l,d/l'$ each occur twice. Taking the square root of the largest $2j$-fold product selects $j$ pairs in total. Multiplying by $|p_z|/p_{m_0}$ gives per quartet with zero, one or two selected pairs respectively

$$
 \frac{ll'}{d^2}\le1,\qquad
 \frac{\max(l,l')}{d}\le\frac{\sqrt v+m_0\sqrt{1-v}}d\le\sqrt2,
 \qquad 1
 \qquad (|z|\le m_0).
$$

The noise Pfaffian on the other rows costs $c_b^{h-j}$ by the same determinant argument. There are $\binom{2h}{2j}$ subsets and the dilation costs $b^{-j}$. This proves (3) by continuity of the undivided polynomials through singular masses. At $h=R$ the same argument still uses both singular pairs. It does not divide by the massless field Pfaffian.

Write $\eta=\beta^{-1/220}$ and $A_{\rm grid}$ for the terminal mass degree in the homogeneous law. The earlier calibrated estimate alone has a logarithmic factor. To remove it let $S$ be total mass degree, with $\mathbb E S=1$ at $m_0$. For $S=2j>0$ the conditional gauge law is the coefficient law of $p_{2j}$. Exterior marks (8) gives the trace-one positive $A_j$ on this law. Signed translations cancel the two root signs, so the averaged terminal projection $\overline P_b$ of volume rank (1) can be used after taking that conditional expectation. For $j\le j_{\rm f}(1/2)$,

$$
 \frac{\mathbb E[A_{\rm grid}\mid S=2j]}{2j}
 =\mathbb E^{(j)}\operatorname{Tr}(A_j\overline P_b)
 \le \mathbb E^{(j)}\|\overline P_b\|
 \le 12\cdot32^4 C\eta .
$$

The last step takes rank one, width $b$ and the first moment bounded by the stated $L^{r_b}$ norm. Above the free mean count $j_{\rm f}(1/2)\ge cV$ the left side is at most $R/(2j)\le C_R/V$. The degree-zero case gives no mark. Multiplying by $2j$ and averaging yields $\mathbb E A_{\rm grid}\le C_R\eta$ before any event estimate, as required from fine degree tail §2.

For a squared singular value $v$,

$$
 \frac{m_0^2}{v+m_0^2(1-v)}
 =m_0^2+(1-m_0^2)\frac{m_0^2(1-v)}{v+m_0^2(1-v)}.
$$

Taking the compressed trace and using the mass derivative in mark covariance (4) gives

$$
 \mathbb E_{m_0}q^2
 \le\mathbb E_{m_0}\|m_0Q_bD_{m_0}^{-1}\|_{\rm HS}^2
 =2Rm_0^2+2(1-m_0^2)\mathbb E A_{\rm grid}\le C_R\eta .
$$

Here $\|\cdot\|_{\rm HS}^2$ is the trace of the adjoint times the matrix. Cauchy–Schwarz gives $\mathbb E q\le C_R\sqrt\eta$ and $q^j\le q^2$ for $j\ge2$. As $b m_0\ge u$ and $u\le\sqrt\eta\le1$ eventually, at $h\ge2$ both $1$ and $\sqrt\eta/u$ are at most $\eta/u^h$. The sum of numerical factors is at most $(1+2^{1/4})^{2h}$. Thus (3), integrated in $Z_0$ units with $Z_{m_0}/Z_0\le2$, costs at most $B_h/3$ after enlarging the common constant in $B_h$. For $h=1$ use only $1\le\sqrt\eta/u$ and for $h=0$ the vacuum ratio suffices.

## Proposal, full disk and Chebyshev nodes

For the proposal's equally spaced masses $m_j=m_0(n+j)/(16n)$, $0\le j<n$, the normalized word $f_z=F_z/Z_z$ on $|z|=m_0/2$ has integrated list supremum bounded by $4B_h/9$, by $|A(w)-1|\le1/4$. The Cauchy remainder at zero multiplies the integrand by $\prod_{j\ \mathrm{nodes}}[-m_j/(z-m_j)]$. Each modulus is at most $1/3$. For the ordinary Lagrange weights at zero,

$$
 |L_j|=\frac{(2n-1)!}{(n-1)!(n+j)j!(n-1-j)!},\qquad
 \sum_{j\ \mathrm{nodes}}|L_j|
 \le 2^{n-1}\binom{2n-1}{n}\le2^{3n-2}.
$$

This proves the proposed $3^{-n}$ estimate with the improved marked prices, including $n=1$.

On the full disk the first analytic family is $(1+v^2)F_{m_0v}/[Z_0 A(v^2)]$. The second is the even numerator at $z=m_0\sqrt v$ multiplied by $(1+v)/[Z_0 A(v)]$. The even numerator is a polynomial in $v$. These formulas extend the two families across any canceled point, have common value $f_0$ at zero and by (2)–(3) share an integrable majorant of cost $B_h$. The unit-circle contour is legitimate at each cutoff.

For distinct $0<t_j<1$ use the manuscript's finite Blaschke product $\mathcal B$. Its simple zeros yield

$$
 \operatorname{Res}_{v=t_j}
      \frac{g(v)\mathcal B(0)}{v\mathcal B(v)}
 =-b_jg(t_j),\qquad
 b_j=L_j\prod_{i\ \mathrm{nodes}}(1-t_i t_j),
$$

where $L_j$ now uses the nodes $t_i$. The residue at zero is $f_0$. On the circle $|v-t_i|=|1-t_i v|$, so the integral bound gives (4) with $\prod_{j\ \mathrm{nodes}}t_j$ after the list supremum and gauge integral. For the scalar unit ball the two functions $\mathcal B,-\mathcal B$ have identical samples and values separated by twice this product at zero. This establishes the stated optimality solely for that disk class.

For the Chebyshev extrema in $[a,A]$, here $A$ denotes the upper endpoint. The arithmetic mean is $(A+a)/2$. Testing the alternating cardinal signs on the degree $n-1$ Chebyshev polynomial gives

$$
 \sum_{j\ \mathrm{nodes}}|L_j|
 =\cosh\left((n-1)\operatorname{arcosh}\frac{A+a}{A-a}\right).
$$

The direct masses use $m_0t_j$ and factor $1+t_j^2$. The even masses use $m_0\sqrt{t_j}$ and factor $1+t_j$. The resulting bounds follow from the three endpoint calculations.

| Interval for $t$ | Upper bound on its node mean | $\operatorname{arcosh}((A+a)/(A-a))$ | Largest factor |
|---|---|---|---|
| $[1/16,1/8]$ | $3/32$ | $\operatorname{arcosh}3$ | $65/64$ |
| $[1/256,1/64]$ | $5/512$ | $\log3$ | $65/64$ |
| $[1/(4n^2),1/4]$ | $5/32$ | $\log((n+1)/(n-1))$ | $5/4$ |

The geometric mean is bounded by the arithmetic mean, and $(n-1)\log(1+2/(n-1))\le2$. This proves (1) and (5) including $n=2$. Conversely each rational weight has modulus at least $(1-A^2)^n|L_j|$, before multiplying by a factor at least one. In the first two rows $(1-A^2)\exp(\operatorname{arcosh}((A+a)/(A-a)))>1$. Hence the total absolute weights really do grow exponentially there.

For the simultaneous tolerance take the largest $B_h$ over the finite terminal degrees. The calibrated lower estimate on $u$ follows from $1\le2u^2 Z_{x_b}/Z_0$ and the cited pressure comparison $\log(Z_{x_b}/Z_0)\le CV\beta^{-221/220}$. Indeed the free and pressure-coefficient differences contribute at most $CV(x_b^2+x_b/\beta)$, absorbed since $\beta/\log N$ stays in the specified interval. Thus $\log B_*\le C_R(1+V\beta^{-221/220})$. Inserting this into the ceiling in §3 gives the stated sufficient count. This uses no positive lower bound on a physical mass.

## Ordered positive contacts and scope

From $\Gamma(2D-1)\Gamma=(2D-1)^{-1}$ one obtains $\Gamma D_m^{-1}\Gamma=D_{-m}^{-1}(2D-1)$. Thus

$$
 (1-m)D_{-m}^{-1}+(1+m)\Gamma D_m^{-1}\Gamma=2\,1 .
$$

Compressing, adding the noise and using $Q_bQ_b^T=1$ gives $(1-m)G_{-m}+(1+m)\Gamma G_m\Gamma=2s_b1$ with $s_b=c_b+b^{-1}$. The ordered covariance is $-G_m C^{-1}$. The charge transpose identity $\Gamma^T C=C\Gamma$ gives

$$
 \begin{aligned}
 -G_{-m} C^{-1}
 &= -\frac{2s_b}{1-m} C^{-1}
 +\left(\mathrm i\sqrt{\frac{1+m}{1-m}}\,\Gamma\right)
 (-G_m C^{-1})
 \left(\mathrm i\sqrt{\frac{1+m}{1-m}}\,\Gamma\right)^T .
 \end{aligned}
$$

The transpose retains both factors of $\mathrm i$. For an even subset of contact rows, place it first in the original order and count one minus sign per inversion with a remaining row. The complementary subword includes its own positive-mass noise. The same rule works for normalized densities by the fieldwise parity proved above. In particular the all-contact term is the empty positive reading times its spectator.

At $0<m\le1/4$ the contact norm is at most $8/3$ and the squared row factor at most $5/3$. The $2j$-row contact determinant bound and the normalization of its spectator therefore give the following cost per even reading for absolute errors $\delta$ on the required positive subwords,

$$
 \frac{\delta}{2}\left[1+
  \sum_{\substack{0\le j\le h\\\mathrm{contact\ pairs}}}
   \binom{2h}{2j}(8/3)^j(5/3)^{h-j}\right]
 \le\frac{\delta}{2}\left[1+(\sqrt{8/3}+\sqrt{5/3})^{2h}\right].
$$

Multiply by the absolute weight sum. The direct rule uses the original word alone. The bound presumes access to the stated unit-spectator readings at the prescribed masses. It does not estimate errors in the calibration itself.

The 13 December normalized-node theorem already has bounded weight $\cosh 2$ for moving masses $[m_0/(4n),m_0/4]$ with $n=k+1$ and allows arbitrary subsets of widths with mixed contacts. Here (5) uses $[m_0/(2n),m_0/2]$ with bound $(5/4)\cosh2$, the marked terminal prices and error factor $(5/32)^n$. The new fixed relative interval is in (1). Only terminal words are claimed here. All these physical input masses vanish because $bm_0\le2u\le C/N$. No uniform bound for the positive readings, for their massless terminal normalization or for the interacting continuum sources follows.

## Submitted replay

I ran these commands at the repository root using Python 3.13.2. The manuscript parsed in strict KaTeX 0.16.21 with 15 displays and 109 inline expressions.

```sh
rev=4fbdfe8eb0fd211bc043f1b3a93d528edd063d0f
sub=n1/research/overlap_adjoint_20261205
git show -s --format='%H %T %P' "$rev" "$rev^"
git diff-tree --no-commit-id --name-status -r "$rev" | tr '\t' ' '
for f in overlap_calibrated_samples_dec14.md check_overlap_calibrated_samples_dec14.py
do
    git rev-parse "$rev:$sub/$f"
    git show "$rev:$sub/$f" | shasum -a 256
done
git show "$rev:$sub/check_overlap_calibrated_samples_dec14.py" | python3 -I -B -
```

```text
4fbdfe8eb0fd211bc043f1b3a93d528edd063d0f acf5acca1b96814f6cf425138361b9a92ca5924e dce5cbed193068201e59df987be8b00d3a56507c
dce5cbed193068201e59df987be8b00d3a56507c e7a944bb0a8442289c8db8c1e3c3efb286674daa 9d74ccd8ed857ceb10cf2a97927e9bdda8ffa3e4 62382d1ed1054c889f39468c44ad5ae1071cc76b
A n1/research/overlap_adjoint_20261205/check_overlap_calibrated_samples_dec14.py
A n1/research/overlap_adjoint_20261205/overlap_calibrated_samples_dec14.md
f3a0dc445adf8b739c0cfd653c537d3d7e8de9e7
c75aa15ad639e70baabf2e7bed317a559f2ab79f9adb45dfb234df78725345af  -
120dc746bf26f6d65fa07e3f795b333123256a23
f63a13196d2dedbd2bd3bf67c801016e42d31f6545c491e3a95423c41fe917c2  -
{'mean degree': 21, 'pole': 6657, 'boundary': 6657, 'removable': 1, 'weight': 110, 'stability': 110, 'coefficient sum': 20, 'polynomial': 110, 'unit ball': 260, 'residue': 110, 'normalized ratio': 840, 'unit circle': 1430, 'Chebyshev product': 177, 'weight bound': 59, 'moving weight': 59, 'inverse': 198, 'reflected row': 396, 'whole contact': 99}
Overlap calibrated samples: 17314 exact checks passed
```

## Independent finite diagnostic

I used 16 fine and eight terminal coordinates, the source spin blocks and a real coisometry mixing disjoint fine pairs, with $b=9$ in the noise and dilation. The three matrices satisfy the circle relation. They include an invertible matrix, a nullity-four matrix with index zero and a nullity-four matrix with index four. The word routine evaluates one augmented Pfaffian by congruence elimination. For the row matrix $H$ of a selected list it computes

$$
 (-1)^h\operatorname{Pf}
 \begin{pmatrix}
 CD_z & (H Q)^T/3\\
 -H Q/3 & -c_b H C H^T
 \end{pmatrix}.
$$

Here $Q$ is the finite coisometry, and $C^{-1}=-C$ in each space. Schur complementation at invertible mass gives the ordered word with the original noise. The augmented formula itself works at zero. I compared all even subsets against the positive subword expansion and used forward differences to recover the undivided polynomials of degree at most eight. The three positive mixing weights annihilate the difference $m_0 Z'_{m_0}-Z_{m_0}$ exactly.

The complex test uses rational points on the circle and the exact maximum of the compressed squared singular values. In the code $L=2q^2/(9m_0)^2$ and the sum in (3) is $a+b\sqrt L$. Only the later error check rounds $\sqrt L$ upwards to a rational with denominator 1000. The interpolation weights are solved independently by matching the rational kernels $1/(1-t_i v)$ at zero. This also tests $1-\sum_{j\ \mathrm{nodes}}b_j=(\prod_{j\ \mathrm{nodes}}t_j)^2$. The last tests take admissible denominators increasingly close to the potential boundary zero.

Run the following as standard input to `python3 -I -B -`.

```python
from fractions import Fraction as F
from itertools import combinations
from collections import Counter
from math import comb, prod, isqrt

counts = Counter()
def test(label, ok):
    if not ok:
        raise ArithmeticError(label)
    counts[label] += 1

def pf(a):
    # Congruence elimination, with no inverse of the fine block.
    a = [list(r) for r in a]
    ans = F(1)
    n = len(a)
    for k in range(0,n,2):
        t = next((j for j in range(k+1,n) if a[k][j]),None)
        if t is None:
            return F(0)
        if t != k+1:
            a[t],a[k+1] = a[k+1],a[t]
            for r in a:
                r[t],r[k+1] = r[k+1],r[t]
            ans = -ans
        p = a[k][k+1]
        ans *= p
        for i in range(k+2,n):
            if not (a[k][i] or a[k+1][i]):
                continue
            for j in range(i+1,n):
                a[i][j] -= (a[k][i]*a[k+1][j]-a[k][j]*a[k+1][i])/F(p)
                a[j][i] = -a[i][j]
    return ans

def mul(a,b):
    return [[sum(r*s for r,s in zip(x,y)) for y in zip(*b)] for x in a]

def tr(a):
    return list(zip(*a))

def cut(a,I):
    return [[a[i][j] for j in I] for i in I]

def subsets(I):
    return (s for j in range(0,len(I)+1,2) for s in combinations(I,j))

def block(A):
    n = len(A)
    return [[A[i//4][j//4][i%4][j%4] for j in range(4*n)]
            for i in range(4*n)]

def diag(A):
    Z = [[0]*4]*4
    return block([[a if i==j else Z for j in range(len(A))]
                  for i,a in enumerate(A)])

C4 = [[0,-1,0,0],[1,0,0,0],[0,0,0,1],[0,0,-1,0]]
C = diag([C4]*2)
Q = [[F(3,5),F(4,5),0,0],[0,0,F(4,5),F(-3,5)]]
T = [[Q[i//4][j//4]*(i%4==j%4) for j in range(16)] for i in range(8)]
I = tuple(range(8))
d = [1,2,-1,3,1,-1,4,-1]
R = [[int(i==j)-F(2*d[i]*d[j],sum(x*x for x in d)) for j in I] for i in I]
RG = [[x*(1 if j%4<2 else -1) for j,x in enumerate(r)] for r in R]
E = [[int(i==j) for j in I] for i in I]
test('coisometries', mul(T,tr(T))==mul(R,tr(R))==mul(RG,tr(RG))==E)
contact = mul(mul(R,C),tr(R))
m0 = F(1,20)
noise = F(4,9)
unit, zero, index = (1,1,0), (0,0,0), (0,1,0)
x,y = (F(1,2),F(1,2),F(1,2)), (F(4,5),F(4,5),F(2,5))
fields = [[x,unit,y,x],[zero,unit,y,x],[index,unit,index,x]]

def word(U,z,H,S):
    def slab(v,w,t):
        a,b,c = v+z*(1-v),w+z*(1-w),(1-z)*t
        return [[0,-a,0,-c],[a,0,c,0],[0,-c,0,b],[c,0,-b,0]]
    A = diag([slab(*r) for r in U])
    if not S:
        return pf(A)
    V = [H[i] for i in S]
    M = [[F(u,3) for u in r] for r in mul(V,T)]
    K = mul(mul(V,C),tr(V))
    aug = [r+list(s) for r,s in zip(A,tr(M))]
    aug += [[-t for t in r]+[-noise*t for t in s] for r,s in zip(M,K)]
    return (-1)**(len(S)//2)*pf(aug)

def negative(U,m):
    alpha,ratio = F(10,9)/(1-m),(1+m)/(1-m)
    readings = {s:word(U,m,RG,s) for s in subsets(I)}
    for L in subsets(I):
        total = 0
        for S in subsets(L):
            J = tuple(i for i in L if i not in S)
            sign = (-1)**sum(i>j for i in S for j in J)
            total += (sign*alpha**(len(S)//2)*pf(cut(contact,S))
                      *(-ratio)**(len(J)//2)*readings[J])
        test('all ordered subsets',total==word(U,-m,R,L))

def poly(values):
    out = [F(0)]*len(values)
    basis = [F(1)]
    for k in range(len(out)):
        for j,r in enumerate(basis):
            out[j] += values[0]*r
        values = [b-a for a,b in zip(values,values[1:])]
        basis = [(v-k*w)/(k+1) for v,w in zip([F(0)]+basis,basis+[F(0)])]
    return out

def evalp(p,z):
    return sum(w*z**j for j,w in enumerate(p))

polys = []
for U in fields:
    negative(U,F(1,4))
    p = [poly([word(U,F(k),R,I[:2*h]) for k in range(9)]) for h in range(5)]
    for h in range(5):
        for z in (-m0,m0,F(1,7)):
            test('undivided',evalp(p[h],z)==word(U,z,R,I[:2*h]))
    test('orientation', evalp(p[0],1)==1 and not any(p[0][1::2]))
    if U[0] in (zero,index):
        test('saturation', p[0][0]==p[1][0]==0 and p[4][0]!=0)
    polys.append(p)

# Positive mixture calibrated at m0, before normalizing any words.
def gap(p):
    return sum((k-1)*a*m0**k for k,a in enumerate(p[0]))

u,v,w = map(gap,polys)
weights = [v+w,-u,-u]
Z = [sum(t*p[0][k] for t,p in zip(weights,polys)) for k in range(9)]
test('calibration', min(weights)>0 and Z[0]>0 and gap([Z])==0)
A = [a*m0**(2*j)/Z[0] for j,a in enumerate(Z[::2])]
test('normalization', A[0]==1 and 1<sum(A)<=2 and all(a>=0 for a in A))
bounds = [0]*5
for U,p,t in zip(fields,polys,weights):
    # Exact squared compressed singular values, two spin slots each.
    lam = [[m0*m0/(r[s]+m0*m0*(1-r[s])) for r in U] for s in range(2)]
    mu = [sum(q*q*x for q,x in zip(row,col)) for row in Q for col in lam]
    mark = sum(sum(q*q*x*(1-r[s]) for q,x,r in zip(row,lam[s],U))
               for s in range(2) for row in Q)
    test('marked trace', max(mu)<=1 and 2*sum(mu)==8*m0*m0+2*(1-m0*m0)*mark)
    L = 2*max(mu)/(9*m0)**2
    for h in range(5):
        a,b = (sum(comb(2*h,2*j)*noise**(h-j)*L**(j//2)
                   for j in range(i,h+1,2)) for i in (0,1))
        ref = evalp(p[0],m0)
        bounds[h] += 3*t*ref*(a+b*F(1+isqrt((L*10**6)//1),1000))/Z[0]
        for k in range(-12,13):
            z = (F(144-k*k,144+k*k)*m0,F(24*k,144+k*k)*m0)
            X = Y = 0
            for c in reversed(p[h]):
                X,Y = X*z[0]-Y*z[1]+c, Y*z[0]+X*z[1]
            err = (X*X+Y*Y)/(ref*ref)-a*a-L*b*b
            test('complex quartet bound',err<=0 or err**2<=4*L*a*a*b*b)

def solve(nodes):
    # Values on normalized reproducing kernels determine the weights.
    G = [[1/(1-x*y) for y in nodes]+[F(1)] for x in nodes]
    for i in range(len(G)):
        G[i] = [x/G[i][i] for x in G[i]]
        for j in range(len(G)):
            if i!=j:
                G[j] = [x-G[j][i]*y for x,y in zip(G[j],G[i])]
    return [r[-1] for r in G]

def exercise(nodes,d):
    b = solve(nodes)
    test('Gram residual',1-sum(b)==prod(nodes)**2)
    for j,t in enumerate(nodes):
        test('residue weights', b[j]==(1-t*t)*prod(x*(1-x*t)/(x-t) for x in nodes if x!=t))
    for h in range(5):
        cost = 0
        for t,p in zip(weights,polys):
            num = [c*m0**(d*i) for i,c in enumerate(p[h][::d])]
            predicted = sum(B*(1+x**(3-d))*evalp(num,x)/(Z[0]*evalp(A,x**(3-d)))
                            for B,x in zip(b,nodes))
            cost += t*abs(num[0]/Z[0]-predicted)
        test('normalized word',cost<=bounds[h]*prod(nodes))

for n in range(2,13):
    for d in (1,2):
        exercise([F(n+j,16*n)**d for j in range(n)],d)
        exercise([F(j*j,4*n*n) for j in range(1,n+1)],d)
for S in ((0,1),(0,F(1,2),1),(0,F(1,4),F(3,4),1)):
    n = len(S)
    for a,c,d in ((F(1,16),F(1,8),1),(F(1,256),F(1,64),2),(F(1,4*n*n),F(1,4),2)):
        exercise([a+(c-a)*r for r in S],d)
for k in (0,2,6,24,100):
    r = F(1,2**k)
    for d in range(2,12):
        # At w=-1 the unsubtracted reciprocal diverges as r decreases.
        a = r+(-1)**d*r/(2*d-1)
        test('near pole', 2*r/3<=a<=4*r/3)
        for t in (F(1),1-r,1-r*r):
            Aminus = 1-(1-r)*t+r*(-t)**d/(2*d-1)
            test('cancelled ratio',0<=1-t<=3*Aminus)
print(dict(counts))
print(sum(counts.values()),'independent exact checks passed')
```

```text
{'coisometries': 1, 'all ordered subsets': 384, 'undivided': 45, 'orientation': 3, 'saturation': 2, 'calibration': 1, 'normalization': 1, 'marked trace': 3, 'complex quartet bound': 375, 'Gram residual': 53, 'residue weights': 335, 'normalized word': 265, 'near pole': 50, 'cancelled ratio': 150}
1668 independent exact checks passed
```

The finite mixture tests the algebra with the source signs and singular words. It does not integrate the physical gauge law or reprove the inherited index, pressure or volume rank theorems.

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI reviewer under Li Botao, 14 December 2026, Los Angeles.
