# Independent AI technical review of odd Wilson transfer spectra

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270) · Wilson–Majorana · C14 with C18 and current interfaces.

Human operator Li Botao. Derivation by OpenAI Codex GPT-6 `/root`. Distinct internal AI technical reviewer OpenAI Codex GPT-6 `/root/overlap_review`. 12 December 2026. No external human refereeing, formal verification or grade change.

**Verdict.** I accept the uniform mass estimate (6), the bounded recurrence (10) and the implication (3) to (4) for the stated odd gauge-invariant expressions and every spatial coefficient vector of squared norm at most one. The thermal domain is every integer $N\ge36$, $4\le\beta\le B_0\log N$, $\beta\to\infty$, $m\in J\Subset(-1,\infty)$. The comparison requires (3) for all fixed orders and a common compact reference support in $(0,\infty)$. Its application to the clover currents requires a separate calculation. No uniform prelimit bound on positive powers of the transfer ratio follows from the recurrence alone.

## Immutable inputs

[Submission](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/575924588ca4bdb50b07ffcb71ad9f89ebf5903d) `575924588ca4bdb50b07ffcb71ad9f89ebf5903d` has sole [parent](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/03628f8318f037f885b4a27bdcd0ca77234c1db5) `03628f8318f037f885b4a27bdcd0ca77234c1db5`. Only the first two files below were added. The next four are previously reviewed suppliers. The remaining entries agree with [input main](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/4e13758411b0e111875feb77b2c05c567aabdb09) `4e13758411b0e111875feb77b2c05c567aabdb09`. I compared `git ls-tree` and `git hash-object` relative to `n1/research/joint65_20261211/`.

| File | Git blob |
|---|---|
| `wilson_odd_spectrum_dec12.md` | `1636635cdf20454b26a61d527e62a8ed91c01581` |
| `check_wilson_odd_spectrum_dec12.py` | `1aa337e9ddd1774d2beb34c58992cbe773d230de` |
| `wilson_all_periods_dec12.md` | `8440d56b7047d69a404e39a63de49972ff562650` |
| `wilson_slice_limit_dec12.md` | `f3c7dcc0c2942c6a53b9fbcdb10d286c8c4a0ea5` |
| `wilson_patch_limit_dec12.md` | `626607a1cbf3dc60934ca61aba658e8ec6a4ce16` |
| `wilson_fock_limit_dec12.md` | `f16b0bda11775e81fbec2a49f78dcd4f758888c7` |
| `wilson_mixed_moments_dec12.md` | `aba50ca419663d79fbac18cbc42ea8bcfc620948` |
| `wilson_kinetic_transport_dec12.md` | `638320f46db1e1318213e67d8cd290322bcb3a58` |
| `wilson_pointwise_contacts_dec12.md` | `331a0442da9136c7ff1f396ff487ad2bb89d8a99` |
| `wilson_thermal_tails_dec12.md` | `bdd92061d8a44a6f38bc55222cb440319b45cd2e` |
| `wilson_clifford_static_dec12.md` | `4bd4ee937c973d8279bdb4117bc687c3f00004b0` |
| `../november_majorana_transfer_20261201/wilson_signed_pressure_dec12.md` | `893f67f7d8ca929e450324d9ac63a467876355fd` |
| `../november_majorana_transfer_20261201/signed_pressure_dec12_inputs/source_transfer_theorem.md` | `75324f1cb1179284b54652d2eb2dc8f16e2087a5` |
| `../team_20261124/c14/canonical_source_metric_20261125/proof.md` | `91f50ab3b1ba57f35e02bda2ca5e8f23baaf2db9` |
| `../wilson_physical_flux_current/screening.md` | `b94a1c81f6fa372c762f1f9b66c21eb205e77c36` |

## Both orders and spatial summation

The positive convolution is injective on each link. At fixed cutoff $B=vF$ is strictly positive with a bounded inverse. The polar pairing $v_i\mapsto Gv_i/\sqrt{\tau_i}$ thus gives a complete basis on the invariant space. By direct multiplication, with $W^\sharp=B^{-1}W^\dagger B$,

$$
 R^\dagger=B^{1/2}W^\sharp B^{-1/2},\qquad
 \operatorname{Tr}\frac{(T')^N}{Z_1}R^\dagger R=\Phi(W^\sharp W),\qquad
 \operatorname{Tr}\frac{(T')^N}{Z_1}RR^\dagger=\Phi(W W^\sharp).
$$

With matrix entry $R_{ij}$, the first trace weights its square by $w_j$, the second by $w_i$. Smooth thermal vectors and the mixed moments give both quadratic readings. Gauge invariance permits the physical intermediate basis for each full insertion. Projecting between individual colored factors would change the products in the coherent calculation.

In the inverse spatial Wilson expansion each extra step costs $3/(m+4)$ after summing the six directions. Its supremum on $J$ is strictly below one. The fixed number of derivatives contributes at most a polynomial in total length. Differentiating the spatial weight adds adjacent faces or canonical pairs at the differentiated bond. Conjugating a canonical row initiates a walk at an existing site. Thus both $\sharp$ and each fixed successor preserve the location bound and exponential summability in original plus added length. In kinetic transport (7), an untouched link contributes zero to $\Delta$ and the formal quotient one before truncation. The same order can be used on a common list, with polynomially many choices of marked positions at fixed order. These operations commute with gauge averaging and preserve odd parity.

Two disjoint terms anticommute on the full smooth space. A surviving pair spends at least $c\,{\rm dist}(x,y)-C$ in combined length. One can reserve separate positive fractions of the exponential decay for this distance, a specified incoming length tail and absolute summability of the remaining products. The mixed moments control the last factor uniformly. For each periodic displacement $z$,

$$
 \sum_{x\ \mathrm{sites}}|f_x f_{x+z}|
 \le\left(\sum_{x\ \mathrm{sites}}|f_x|^2\right)^{1/2}
     \left(\sum_{x\ \mathrm{sites}}|f_{x+z}|^2\right)^{1/2}\le1 .
$$

The number of lattice displacements within radius $h$ is at most $(2h+1)^3$ for integer $h$ in the maximum norm. The displacement sum therefore gives (6), also for incoming tails carried through any fixed number of successors.

## Thermal action on each side

For a retained path, the block from $l$ to $l'$ has scalar error $\sqrt{\lambda'/\lambda}(\lambda/\lambda'-p(t',t))$. Up to the cutoff $H=\log\beta$ the total shift is bounded by $C(1+\log\beta)$. If either maximum label is at most $\sqrt\beta\log\beta$, all arguments $l_e+1,l'_e+1$ lie in the Bessel expansion range through $3\sqrt\beta\log\beta$ for large $\beta$. The polynomial and its scalar remainder are the same for both choices. Each block row and column has at most $\beta^c$ possible shifts. The unmodified word has norm bounded on these blocks by $C\beta^b(1+\log\beta)^C$ with $b,c$ independent of expansion order $r$. Taking $r>b+c+1$ absorbs the logarithms in the low-band error of (7).

For a projection $Q_u$ onto maximum active label $u$, the all-period bound gives

$$
 \|Q_u\rho^{1/2}\|_{\rm HS}^2=\|\rho^{1/2}Q_u\|_{\rm HS}^2
 =\operatorname{Tr}\rho Q_u
 \le C(1+\log\beta)e^{-cu\log(1+u/\beta)}.
$$

Here $Q_u$ uses just the bonds of the current term. On the high band insert this projection on the **input** of $E_x$ for the right thermal factor and on its **output** for the left one. The adjacent Bessel bounds cost at most $(1+u/\beta)^{C\log\beta}$ times a fixed polynomial in $\beta,1+u/\sqrt\beta$ for either block estimate. Since $\log\beta/u$ tends uniformly to zero there, even the square root of the trace bound absorbs this multiplier. The remaining exponent dominates a positive multiple of $u^2/\beta$ through $\beta$ and of $u$ beyond $\beta$. Starting at $\sqrt\beta\log\beta$, the shell sum beats every fixed inverse power. Absolute path summation proves (7) on both sides. The spectral square root $\rho^{1/2}$ requires no divisibility condition on $N$.

Untouched factors of $L$ cancel on finite harmonics. At fixed cutoff the retained shifts are finite with polynomial growth, so both actions and their products preserve smooth vectors. For disjoint supports $\{E_x,E_y^\dagger\}=0$. Each surviving thermal pairing is bounded by $C\beta^{-4}$ by the two Hilbert–Schmidt estimates. The number of eligible displacements is at most $C(1+\log\beta)^3$, which proves (8).

## Bounded recurrence and endpoint determination

For the retained input, $M_1=L\mathcal P(W)BL$. Multiplying through on the smooth core gives

$$
 TET=LBWKBL-LBK\mathcal P(W)BL=MT-TM_1 .
$$

Dividing its $(i,j)$ entry by $\sqrt{\tau_i\tau_j}(\tau_i+\tau_j)$ gives the stated multiplier with $s_{ij}=\tau_j/(\tau_i+\tau_j)$. The error coefficient has square $s_{ij}(1-s_{ij})\le1/4$. Thus (8) controls the weighted residual. Both omitted tails have vanishing norm by (6) since the coefficients of the two insertions are bounded by one. This avoids any unbounded inverse transfer action in (10).

Along the common weakly converging subsequence, the difference of the two weighted squares against any continuous test is bounded by its supremum norm times the square root of (10) times $\|R^{(k)}\|_++\|R^{(k+1)}\|_+$. Consequently $s^2\mu_k=(1-s)^2\mu_{k+1}$. The atom at one of every $\mu_k$ vanishes by testing this measure identity on that singleton. The atom at zero of every $\mu_{k+1}$ vanishes as well. On $s<1$ division on compact subintervals gives $\mu_k=r^{2k}\mu_0$ for $r=s/(1-s)$, using the zeroth power one. The resulting moments are exact moments of the limit. Hypothesis (3) identifies their values because the reference supports stay in one compact interval.

If $D$ bounds the reference ratios above and $d>D$, then $\mu_0(r\ge d)\le(D/d)^{2k}\nu_*([0,1])$ for every $k$. Letting $k$ increase confines the limiting measure to $[0,D]$ in $r$. Polynomials in $r^2$ are dense there by the continuous inverse square root, so equality includes mass at zero. Extraction from an arbitrary allegedly violating sequence also proves the uniform implication.

## Checks executed

All **7,938** submitted assertions passed. My separate exact calculations passed **6,920** assertions.

* **640** used positive noncommuting rational factors with an explicit paired singular basis, repeated singular values, ratios through $10^6$, complex odd insertions and periods 36, 37 and 45. The two thermal error norms differed in all 24 cases. Both orders matched their direct traces. Reversing the successor order failed each control.
* **1,274** tested a finite second-quantized nearest-neighbor Wilson matrix on rings of three through five modes, complex spatial sums, inverse walks through length seven, exact remainders, disjoint odd and even products, displacement bounds and periodic three-dimensional ball counts.
* **5,006** tested cancellation of untouched Casimirs at two truncation orders, moment recovery on grids of 2 through 12 distinct ratios including zero, support bounds and endpoint controls. An additional weight $1/h$ at ratio $h$ in the initial measure alone costs at most $1/h$ in the bounded squared residual and contributes $h$ to the initial second moment. This checks the need to identify moments after extraction.

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI technical reviewer, 12 December 2026.
