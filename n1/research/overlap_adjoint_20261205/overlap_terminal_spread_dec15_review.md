# Independent review of the distinct-site marginal and the contact tail for transported rows

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), `overlap-adjoint-20261205`, adjoint overlap C14 and C18 at D01, D02 and E11. Human operator Li Botao. Manuscript and submitted checker by OpenAI Codex GPT-6 `/root`. Distinct internal AI review by OpenAI Codex GPT-6 `/root/overlap_review`, 15 December 2026, Los Angeles.

**Accepted (1)–(7) with the clarified inner limit superior at `43012b9ba869d49e1ad0ce8d0fa6927db3850178`.** No blocking defect remains. The hypotheses in (6) are additional estimates on the mixture. Their verification for the interacting measure remains open.

I authored neither reviewed file. I flagged the ambiguity in the initial statement about the iterated limit. I checked that the reviewed revision changes only the four lines of §4 specifying that limit. The checker is byte-identical. I previously reviewed the ordered positions, prescribed points, single-site occupation, contact order, terminal distances and centered minors, and contributed upstream geometric transport and observations in the local spectral law and two-sided counts. This is an internal technical review without a grade or formal verification claim.

## Immutable sources

The table follows the sole-parent chain after input main. I checked distinct sites and terminal distances at their named commits and every subsequent revision through the reviewed head. Other listed project dependencies agree with input main throughout. Paths are relative to `n1/research/overlap_adjoint_20261205`. SHA-256 covers raw Git payloads. I verified the manuscript pins and the [Overlap](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L52-L63), [Cliff](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Cliff.lean#L34-L74) and [Gap](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Operator/Gap.lean#L21-L48) donor hashes against the full-operator manifest. No Lean build was run.

| Revision | Commit | Tree | SHA-256 of commit | SHA-256 of tree |
|---|---|---|---|---|
| Input main | `8609bef29759ff6a5b72832e53b27aed12bca160` | `dfd352b9afd8a14e29809b9d0b11f3e2f07fca93` | `eea52219328d66c4ceaef9567ccb55c0683ba51a0ee19b8c768a8e0ac261d760` | `0a080e2c0fa8f841f9045565a6a09fe39022439071602d0b2f039e41b331f768` |
| Site occupation | `4c34c70862bfc82025c6ef68ffc940619ce7daf4` | `1068fd8806f505faaac3ed2177c9cadceb1c3493` | `80adb9645e64f7ea4276ef0867303d2d9a7420d5659c96d9bd8cfb7dfd2cc659` | `569e2b4e1d317ab3a53134bd44d1d1a510742d26be9454c127393b70f61acb1c` |
| Distinct sites | `93da907258df042776b5be09364ccbf1cde8d337` | `1beffb1eedd30bfcd415f7fb24eda9e19ee246e4` | `ca743b7d4e4fdecf0065c3e1895bcaade6c5f64bb31d668614a0e0d543d29745` | `a02826b79ad10450d22965137f552710c0e91105daaa5364bc3f044d376c854b` |
| Contact order | `8559b8b6f4a404d19de8111c8db56e0be763ace9` | `93fa45d42dac924f6ffb0b25d785a3568a9a9899` | `c99a555e4b18149db754f575ff336a8a3dcc4a91bc7f0a337f904d7c5b99038f` | `739119e658e70d63becab97c6f1c26c4885c4a30400b634dc2216d7357b92355` |
| Covariant variation | `0635345fb8ec9d40df364cd8c1fd797b563082e7` | `908bcb4b49a6e5f50566a504aa678156a4282de3` | `ff850001ac70aa1137628200356715e59fec54f7d9af864900f7d75e6a5a94c0` | `801b2ce006e56805e779d8f0ea2e9c9a592beb17864ac2b4752f9379dd8a84f4` |
| Terminal distances | `fc4338c7aa4071ddbacb08315db08954652b09f3` | `b6bca7023c8a13d8672513cc9eec6253b8d05683` | `352b5f8f38fdaa2fe0a9674198937e82b69ee4d8576112578366b099e9a2e529` | `a1e279587653416044e580b2e6b0248d2ad73a9dfa0db915f9fd6ba8a62e03ff` |
| Terminal contact order | `d3374ee8adaa2cd8a87c5371585d840d558a8fb8` | `f086acabd705564626abb5a54848e2aa96478eb7` | `3dd1ddff769364a84f86a6b2138e87b70b3d5392728f19d40e812fbfe0bcc70e` | `35c306ecab92d293263f14b2561877bfd9c07733b3c145596e8b3917a63c4e5e` |
| Centered minors | `d679671136c65476fb702a7b2124d01640b5ccc4` | `c79c3e3258a64ec6f4cd6905ee1d7cb85873108c` | `7b05645da08f64922ff7eeaff50922b5a3d485f8d6e8b3ab9e25f7b9bf866e52` | `a06024efb3cff664a3b9446c399640a925a2b3881b33c1ef44d742c6868c9d48` |
| Centered minors scope | `792f0251698116775eeefdae589d4a0af403343e` | `2cb132e606e8afedcda9d5be84fd469b0f69b30f` | `4fd5a264f7c36f076c505f93d2ec0469e25c69a9d2940408982518a490f1680d` | `e60ae2d166417a79267627cd2bda9de07a980b00b5cbbb7c2b5a7f7af04707ad` |
| Mixed physical rows | `8ab249bb7a3c543fd97794f6a8c81f131ba24485` | `13daf37003130473f86a4308c31528c4d14fbdfe` | `e4941ff32f8dfef23dc210e9285bcedbfb18464fef70748ba48343562a4251fa` | `93a61b38aca09295c2773fcfd821b97d6fcfea0ea45f503b87ea58aa427c25d3` |
| Initial submission and sole parent | `6513a5b7bb3ef4780f5c108f9e8fd12a57c8cfa8` | `daef2497c65cc92cd5b0c8fc086338809f2729d6` | `9e3420b19112658992d6a71300bca9263055185d9aad3e8e0be7b43dc8cee767` | `808b06590dea159736ecafdcb7bf5f253ac6d37a56556276002233ded929a1e7` |
| Reviewed | `43012b9ba869d49e1ad0ce8d0fa6927db3850178` | `2e928762b57379b69676eb37e23b5084fc4a160b` | `3a4e83bb5e4a32646655acd63f0a28b7e5937ce965325fb08d005aad4a704d99` | `80a9904e0b8ef79e826c6b1b378b71d6893ad22c61c40b4589ff8de2ece17436` |

| Source | Git blob | SHA-256 |
|---|---|---|
| Initial `overlap_terminal_spread_dec15.md` | `e350d48b54790e3169cb520aae18dfd9255585e4` | `5957487fb325a42f9eb3f1e734bbf0a140b97d9886f34df4d1aed0b6e801e614` |
| `overlap_terminal_spread_dec15.md` | `30c311c0cd65da4f14ddc1c7d890f736d5a92380` | `a7af4ffe9dde00b73c691de9cc572025fbbfb5766ba0c9703837f6534b25d8c3` |
| `check_overlap_terminal_spread_dec15.py` | `f09aa1603b0b6aa743a764b84628f39592c86501` | `8e4c1c59ca5ca0a3a43eaa9eab32d79b929514a9c6afc57d44e85a374d6d2595` |
| `overlap_distinct_sites_dec15.md` | `b32234ecea10049d93de219db08070f7c940e07b` | `b666763567ae1520d2789d0489d743fa324bfc8a98bb1e1e1b11a2e8af84c9b1` |
| `overlap_terminal_distances_dec15.md` | `139cce8ec0e65a66606bf5243763abcfa37a5f0c` | `2702c7a7ce0a41b53f2b61124be888a41d08c9028cd34f2d180f9388bf5258a7` |
| `overlap_chiral_positions_dec15.md` | `c480bc750f47d20342d9b38fca2e3aedcc6e1d87` | `b81a3889869621d8b3c00b869f7628a9c471ce29c6b06207249f17ff664e644b` |
| `separation_moment_physical_source.md` | `a34fe8964a5e2ba9e52cfbdc2a5ccd330cc7bc30` | `bb201ede997ccdd682f030606180195df12a3d9ee483213109ece93dd3ff4ed8` |
| `measure_and_chiral.md` | `1fd51842e3580d4434ec28a75565c891257b1d13` | `9055d2f9277aab8a17c63934c7b89ebc5bead1fa73cfb06267add305f9326ca0` |
| `gauge_weight.md` | `b48862a87ad76d1e70707bb647f582671a73238f` | `a9a6ae89ee618ed675866a1e5916a867cd9c7c1aa22da1280ae411bb007a191b` |
| `../november_majorana_transfer_20261201/adjoint_full_operator_audit.md` | `e0df2c4aea51bad1a8258f4d1d01f2cfa63d50e8` | `f3f3083e3c1dae7fdd2c97caa3fbded1a2df86d9d7e702b6ff6883f947bafa03` |
| `../november_majorana_transfer_20261201/adjoint_full_operator_sources.json` | `b51853f63237ff5ad1f473e70d707ef04554cc34` | `518cadf7bc967fab0662dc79e7fab6f2ba6f2deef2b59ba6268f3ffb75e3dd96` |
| `YM/CF/Lattice/Overlap.lean` | `87963f7dd352d0ef4ef29b075298251b2d95ad86` | `80559b4027fc19f5b84d9a7ec61434aa5a715866504678de9f69508a8e3f06e2` |
| `YM/CF/Lattice/Cliff.lean` | `aaea3fc5d8732937cb78b2bf3ab4575ca3fae30d` | `ad109e1a00a03e7b0a600bb9caa7661e9a07092d114c2c17b8cf7eb7f6edc46e` |
| `YM/CF/Operator/Gap.lean` | `db71bd3e8cf38dc64154e75552717e434acbc64d` | `397fe604231ed98f14f6488d466c8da8873d7b785066deab1ac07119af6d48e2` |

## 1. Stability under deletion

Write $n_x$ for the count at site $x$, $s_x$ for its original mean and $\mathcal D$ for the event of all counts at most one. The proof of (2) needs nonnegative coefficients, real stability and positive mass on $\mathcal D$. It does not require homogeneity or a bound on $s_x$.

Fix a variable $t$ to be truncated. Every intermediate polynomial retains the full part on $\mathcal D$. Real specialization preserves stability or gives the zero polynomial by the disk argument in distinct sites §2. Indeed, for approximants of degree at most $d$ nonzero on a disk of radius $r$ centered at zero, factorization gives $|p(w)|\le |p(0)|(1+|w|/r)^d$. A zero of the limiting specialization in the open upper half-planes would therefore give zero on every small complex line through the point, hence the zero polynomial.

Write $a_0,a_1$ for the constant and linear coefficients in $t$. If $a_0$ vanishes identically, divide by $t$ first and specialize at zero. Then $a_1$ is stable and nonzero since a term on $\mathcal D$ survives, so $a_1 t$ is stable. Otherwise $a_0$ is nonzero at upper half-plane arguments of the remaining variables. At these arguments all roots $\zeta_j$ in $t$ have nonpositive imaginary parts and

$$
 \operatorname{Im}\frac{a_1}{a_0}
 =\operatorname{Im}\left(-\sum_{j\ {\rm roots}}\frac1{\zeta_j}\right)
 =\sum_{j\ {\rm roots}}\frac{\operatorname{Im}\zeta_j}{|\zeta_j|^2}
 \le0 .
$$

A zero of $a_0+a_1t$ in the upper half-plane would require $a_1/a_0=-1/t$, whose imaginary part is positive. This proves stability after each deletion, including the forced-site case.

## 2. Rational sign and the marginal

Keep the variable $z$ at $x$ and another variable $t$, setting all others to one. Call the current polynomial $P(z,t)$ and put $p(t)=P(1,t)$ and $u(t)=\partial_z P(1,t)$. Both specializations of $P$ used here are nonzero polynomials since $P(1,1)>0$. For $\operatorname{Im}t>0$ the denominator $p(t)$ is nonzero. Factoring in $z$ now gives

$$
 \operatorname{Im}\frac{u(t)}{p(t)}
 =\sum_{\zeta\ {\rm roots\ in}\ z}
          \frac{\operatorname{Im}\zeta}{|1-\zeta|^2}\le0 .
$$

This remains true if the degree drops, including the empty root sum. The coefficient support of $u$ is contained in that of $p$ by nonnegativity. Hence the ratio is bounded at infinity and any zero root of $p$ cancels. Its other possible poles are negative real since $p$ is real stable with nonnegative coefficients.

At an actual pole $-\lambda$ let $c$ be the first Laurent coefficient of order $-d$, $d\ge1$. For $0<\theta<\pi$,

$$
 \lim_{r\downarrow0}r^d\operatorname{Im}
 \frac{u(-\lambda+re^{\mathrm i\theta})}{p(-\lambda+re^{\mathrm i\theta})}
 =-c\sin(d\theta)\le0 .
$$

Reality gives real $c\ne0$. Thus $d=1$ and $c>0$. This concerns the reduced ratio even when $p$ has multiple roots. For each actual pole use its residue $c_\lambda$ and write $f_\lambda=p/(t+\lambda)$. This polynomial has nonnegative coefficients since the remaining roots are real and nonpositive. With $L$ denoting the sum of the constant and linear coefficients,

$$
 \begin{aligned}
 L(p)&=\lambda L(f_\lambda)+f_\lambda(0)>0,\\
 (1+\lambda)L(f_\lambda)-L(p)&=f_\lambda'(0),\\
 \frac{L(u)}{L(p)}-\frac{u(1)}{p(1)}
 &=\sum_{\substack{\lambda>0\\-\lambda\ {\rm actual\ poles}}}
 \frac{c_\lambda f_\lambda'(0)}{(1+\lambda)L(p)}\ge0 .
 \end{aligned}
$$

The last identity follows by partial fractions, with the constant part canceling. Positivity of $L(p)$ follows independently from survival of $\mathcal D$. The two ratios are the means at $x$ after and before deleting in $t$. This proves the monotonicity through all other variables.

Finally let $f$ be the univariate polynomial at $x$ with the other variables specialized to one. If $f(0)=0$, survival forces $f'(0)>0$ and the final count is one. Otherwise

$$
 \frac{f'(0)}{f(0)}-\frac{f'(1)}{f(1)}
 =\sum_{\substack{\lambda>0\\-\lambda\ {\rm roots\ of}\ f}}
   \frac1{\lambda(1+\lambda)}\ge0 .
$$

The sum counts multiplicities. Since $f'(1)/f(1)\ge s_x$, the final probability $f'(0)/(f(0)+f'(0))$ is at least $s_x/(1+s_x)$. This proves (2), also when $x$ never occurs.

## 3. The large site weights and the tuple bound

On the $V=N^4$ sites write $A_x=E^*P_xE$ for the compressions of the site projections to the paired frame of $n$ lines, and $\tau$ for half the complex trace. Let $h_x$ be the minimizing weights of terminal distances §2, extended by zero at omitted sites. They sum to $V$. Write $B=\sum_{x\ {\rm retained\ sites}}A_x/h_x$, with $\det_{\mathbb H}$ the nonnegative square root of the complex determinant. The cited minimum is attained in the interior since $B\ge I/V$ and a retained site with vanishing weight forces an eigenvalue to diverge.

For $\widetilde A_x=B^{-1/2}A_x B^{-1/2}/h_x$ on retained sites, stationarity gives $\tau\widetilde A_x=n h_x/V$. At a maximal $h_x$, $B^{-1}\le h_x I$ gives $\tau\widetilde A_x\le\tau A_x\le1$. This bounds all new means. Determinant congruence and uniform ordering of the counts give for the original and auxiliary tuple laws

$$
 p_E(X)=\det_{\mathbb H}B\,p_{\widetilde E}(X)\prod_i h_{x_i},
$$

including repeats. Here $x_i$ is the site at physical position $X_i$. Tuples touching a zero site have zero mass under both laws. By terminal distances (6), canceling the factor $32^{4n}$ and using that proof's fixed threshold gives

$$
 \det_{\mathbb H}B
 \le 2e^n(12n^2e^n)^n\mathbb E_E\Psi_n .
$$

This threshold is independent of the freely chosen $a$ in the reviewed proof.

The auxiliary count polynomial is stable by the strictly positive imaginary part of the compressed matrix and its paired Pfaffian representation. The distinct sites estimate (2) applies since the auxiliary means sum to $n$ and each is at most one. With $H=\{x:h_x>R\}$ and $p(H)=\sum_{x\in H\ {\rm sites}} h_x/V$, uniform ordering and (2) of the reviewed paper imply

$$
 \begin{aligned}
 \Pr_{\widetilde E}(\mathcal D,x_1\in H)
 &=\frac{\Pr_{\widetilde E}(\mathcal D)}n
   \sum_{x\in H\ {\rm sites}}\Pr_{\widetilde E}(n_x=1\mid\mathcal D)\\
 &\ge\frac{e^{-n}}n
   \sum_{x\in H\ {\rm sites}}\frac{n h_x/V}{1+n h_x/V}
 \ge \frac{e^{-n}}2p(H).
 \end{aligned}
$$

For $0<a\le1$ discard entries below $a$ and distinct pairs with $h_{x_i}h_{x_j}q_{ij}^4<a^2$, where $q_{ij}$ is their squared chord. In the cited four-dimensional count the independent mass in each orientation is at most $(2+2\sqrt2)a$. The two-label bound costs $n/(n-1)$ relative to the independent law. Thus the total mass discarded from the preceding event is at most

$$
 na+10a\binom n2\frac{n}{n-1}=(n+5n^2)a\le 6n^2a .
$$

The estimate is linear for every threshold and does not count exact repetitions as bad pairs.

For the shortest squared chord $\delta=\min_{i<j}q_{ij}$, the feasible symmetric nonnegative powers $\theta_{ij}$ defining $\Psi_n$ have total at most $2n$ by summing the incident bounds of four. Consequently $\Psi_n\ge\min(1,\delta^{2n})$. On retained tuples,

$$
 \frac{\prod_i h_{x_i}}{a^n}\prod_{i<j}q_{ij}^{\theta_{ij}}
 =\prod_{i<j}\left(\frac{h_{x_i}h_{x_j}q_{ij}^4}{a^2}\right)^{\theta_{ij}/4}
   \prod_i\left(\frac{h_{x_i}}a\right)^{
      1-\sum_{j\ne i\ {\rm labels}}\theta_{ij}/4}\ge1 .
$$

This holds at the minimizing powers. If $\sqrt\delta>\rho$ with $0<\rho\le1$, then $\Psi_n\ge\rho^{4n}$ and $h_{x_1}>R$. The two lower bounds on $\Psi_n\prod_i h_{x_i}$ are $a^n$ and $R a^{n-1}\rho^{4n}$. The latter improves the former when $R\rho^{4n}>a$. The split uses its validity for all parameters, irrespective of which is larger.

Multiplying the retained and discarded estimates by $\det_{\mathbb H}B$ gives

$$
 \begin{aligned}
 \tfrac12 e^{-n}(\det_{\mathbb H} B)p(H)
 &\le 6n^2 a\det_{\mathbb H} B
 +a^{-n}\mathbb E_E[\Psi_n\mathbf1_{\{\sqrt\delta\le\rho\}}]\\
 &\quad+\frac{\mathbb E_E\Psi_n}{R a^{n-1}\rho^{4n}} .
 \end{aligned}
$$

This proves (5) with constants depending only on $n$. For any tuple set $A$, including the diagonals, Cauchy–Schwarz gives

$$
 \begin{aligned}
 \left(V^{-n/2}\sum_{X\in A\ {\rm tuples}}\sqrt{p_E(X)}\right)^2
 &\le\det_{\mathbb H} B
 \left(\sum_{X\in A\ {\rm tuples}}p_{\widetilde E}(X)\right)
 \left(\sum_{X\in A\ {\rm tuples}}\prod_i\frac{h_{x_i}}V\right)\\
 &\le\det_{\mathbb H} B\left(n p(H)+\frac{R^n|A|}{V^n}\right).
 \end{aligned}
$$

The product law uses a union bound for any label in $H$ and the pointwise bound $(R/V)^n$ elsewhere. This proves (1) without independence of the actual positions. All auxiliary choices have disappeared before integration.

## 4. Mixtures and the inner limit superior

The tuple probabilities are measurable functions of the frame by the finite paired minor expansion. For a finite positive measure $d\alpha_N(E)$ as in (6), form the square of the sum of square roots at fixed $E$ and only then integrate. At fixed $a,\rho,R$, taking the limit superior of the integrated (1) removes the term with $|A_N|/V^n$ in (7). Send $R$ to infinity, then $\rho$ to zero, then $a$ to zero. The uniform moment controls the first line, and the tail condition at fixed $a$ absorbs $a^{-n}$. Positivity gives (7) with no uniform bound on $\alpha_N(1)$.

For the neighborhoods $\sqrt\delta\le\epsilon$, the circle bound $2|\sin(\pi t)|\ge4|t|$ at shortest displacement $|t|\le1/2$ gives at most $1+N\epsilon/2$ choices per axis, including equality and the origin. The union fraction is at most $\binom n2(N^{-1}+\epsilon/2)^4$. At fixed $a,\rho,R$, first take $\limsup_{N\to\infty}$ and then let $\epsilon\downarrow0$. This removes the grid-fraction term before taking the preceding three limits. Replacing $\Psi_n$ in the hypotheses by $\delta^4$ suffices since $0\le\Psi_n\le\delta^4$.

An ordinary inner limit need not exist. Take $n=2$ and two orthogonal constant paired lines with amplitude $V^{-1/2}$ at every site. Then $A_x=I/V$, $\tau A_x=2/V$ and the count polynomial is $(\sum_{x\ {\rm sites}}z_x/V)^2$. Thus $p_E(X)=V^{-2}$ including repeats. Give this frame mixing mass one for even $j$ and two for odd $j$, with $N=32\cdot3^j$. The weighted total is at most two and the tail at most $2\rho^8$, so (6) holds. For $A_\epsilon=\{X:\sqrt\delta\le\epsilon\}$ the integral on the left of (7) equals

$$
 \alpha_N(1)\left(\frac{|A_\epsilon|}{V^2}\right)^2 .
$$

For fixed $0<\epsilon<1$ the fraction tends to the positive unit-torus volume of a chord ball. Its boundary has measure zero since fixing three coordinates leaves at most two values of the fourth on the boundary. Riemann summation therefore gives two different subsequential limits for the integral. The revised inner limit superior covers exactly this possibility.

## Submitted checker

I ran the following shell block from the repository root using Python 3.13.2. All 2,077 exact checks passed. The final manuscript passed strict KaTeX parsing of 10 displays and 97 inline expressions. The submitted tail test uses a finite algebraic chord model with disjoint groups. I separately tested physical-grid distances and positive exact contact mass.

```sh
rev=43012b9ba869d49e1ad0ce8d0fa6927db3850178
sub=n1/research/overlap_adjoint_20261205
git show -s --format='%H %T %P' "$rev" "$rev^" "$rev^^" "$rev^^^" "$rev~4" "$rev~5" "$rev~6" "$rev~7" "$rev~8" "$rev~9" "$rev~10" "$rev~11"
git diff-tree --no-commit-id --name-status -r "$rev^" | tr '\t' ' '
git diff-tree --no-commit-id --name-status -r "$rev" | tr '\t' ' '
for f in overlap_terminal_spread_dec15.md check_overlap_terminal_spread_dec15.py
do
    git rev-parse "${rev}:$sub/$f"
    git show "${rev}:$sub/$f" | shasum -a 256
done
git show "${rev}:$sub/check_overlap_terminal_spread_dec15.py" | python3 -I -B -
```

```text
43012b9ba869d49e1ad0ce8d0fa6927db3850178 2e928762b57379b69676eb37e23b5084fc4a160b 6513a5b7bb3ef4780f5c108f9e8fd12a57c8cfa8
6513a5b7bb3ef4780f5c108f9e8fd12a57c8cfa8 daef2497c65cc92cd5b0c8fc086338809f2729d6 8ab249bb7a3c543fd97794f6a8c81f131ba24485
8ab249bb7a3c543fd97794f6a8c81f131ba24485 13daf37003130473f86a4308c31528c4d14fbdfe 792f0251698116775eeefdae589d4a0af403343e
792f0251698116775eeefdae589d4a0af403343e 2cb132e606e8afedcda9d5be84fd469b0f69b30f d679671136c65476fb702a7b2124d01640b5ccc4
d679671136c65476fb702a7b2124d01640b5ccc4 c79c3e3258a64ec6f4cd6905ee1d7cb85873108c d3374ee8adaa2cd8a87c5371585d840d558a8fb8
d3374ee8adaa2cd8a87c5371585d840d558a8fb8 f086acabd705564626abb5a54848e2aa96478eb7 fc4338c7aa4071ddbacb08315db08954652b09f3
fc4338c7aa4071ddbacb08315db08954652b09f3 b6bca7023c8a13d8672513cc9eec6253b8d05683 0635345fb8ec9d40df364cd8c1fd797b563082e7
0635345fb8ec9d40df364cd8c1fd797b563082e7 908bcb4b49a6e5f50566a504aa678156a4282de3 8559b8b6f4a404d19de8111c8db56e0be763ace9
8559b8b6f4a404d19de8111c8db56e0be763ace9 93fa45d42dac924f6ffb0b25d785a3568a9a9899 93da907258df042776b5be09364ccbf1cde8d337
93da907258df042776b5be09364ccbf1cde8d337 1beffb1eedd30bfcd415f7fb24eda9e19ee246e4 4c34c70862bfc82025c6ef68ffc940619ce7daf4
4c34c70862bfc82025c6ef68ffc940619ce7daf4 1068fd8806f505faaac3ed2177c9cadceb1c3493 8609bef29759ff6a5b72832e53b27aed12bca160
8609bef29759ff6a5b72832e53b27aed12bca160 dfd352b9afd8a14e29809b9d0b11f3e2f07fca93 e44ad93339fb660ee185daee73dc0e9892415fd5 aa164e599ba4a5db65a8eb04706d309f05c5d535
A n1/research/overlap_adjoint_20261205/check_overlap_terminal_spread_dec15.py
A n1/research/overlap_adjoint_20261205/overlap_terminal_spread_dec15.md
M n1/research/overlap_adjoint_20261205/overlap_terminal_spread_dec15.md
30c311c0cd65da4f14ddc1c7d890f736d5a92380
a7af4ffe9dde00b73c691de9cc572025fbbfb5766ba0c9703837f6534b25d8c3  -
f09aa1603b0b6aa743a764b84628f39592c86501
8e4c1c59ca5ca0a3a43eaa9eab32d79b929514a9c6afc57d44e85a374d6d2595  -
{'marginal': 135, 'monotone': 1080, 'last': 270, 'simplex': 8, 'laws': 8, 'split': 288, 'product': 288}
2077 exact checks passed
```

## Independent diagnostic

I ran the next block under `python3 -I -B -` with Python 3.13.2 and SymPy 1.14.0. It imports no submitted code. All 5,605 independent checks passed.

The first test uses stable determinant pencils with positive constant matrix, nonnegative coefficient of $z$ and identity coefficient of $t$. The specialized denominator has a repeated root at $-2$, an inactive root at $-5$ and optionally a root at zero. Exact cancellation recovers the two listed residues when the rank-one perturbation is active. The next test checks every subset of prior deletions and every allowed next deletion on five sites, including nonhomogeneous laws, a forced site, an absent site and a paired noncommuting minor law. It evaluates imaginary parts by integer arithmetic.

For the tail test take $n=3$ and nine occupied sites spaced by $N/12$ along one axis. The original scalar site matrices are $h_x^2 I/\sum_{y\ {\rm sites}} h_y^2$. Cauchy–Schwarz shows that their minimizing weights are exactly $h_x$ since $\sum_{x\ {\rm sites}} h_x^2/t_x\ge V$ for positive trial weights $t_x$ on the occupied sites of sum $V$, with equality at $t_x=h_x$. The auxiliary site matrices are $h_x I/V$. This gives independent labels in these particular tests.

Among distinct occupied sites only consecutive ones have squared chord below one, equal to $2-\sqrt3$. On a distinct triple all short edges share a vertex, so if any occur the minimum product is $(2-\sqrt3)^4=97-56\sqrt3>1/200$. Otherwise it is one. The test uses the smaller rational weight $1/200$ for both the retained-event and moment calculations, and zero on repetitions. The radii $1/2$ and $3/4$ lie on opposite sides of the short chord. The tests also include tuples on the diagonal in the Cauchy–Schwarz step.

```python
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import prod
import sympy as s

counts = Counter()
def check(key,ok):
    if not ok:
        raise AssertionError(key)
    counts[key] += 1

def poles():
    z,t = s.symbols('z t')
    for forced in (0,1):
        for active in (0,1,2):
            for extra in (1,z,(1+z)**3):
                d = s.diag(2,2,3,5)
                v = s.Matrix([1,-1,2,0])
                H = active*v*v.T/12
                check('positive pencil',(d-H).is_positive_definite)
                P = extra*t**forced*(d+(z-1)*H+t*s.eye(4)).det()
                check('coefficients',min(s.Poly(P,z,t).coeffs()) >= 0)
                p = s.expand(P.subs(z,1))
                u = s.expand(s.diff(P,z).subs(z,1))
                a = s.diff(extra,z).subs(z,1)/s.sympify(extra).subs(z,1)
                target = a+active*(s.Rational(1,6)/(t+2)+s.Rational(1,3)/(t+3))
                check('residues',s.cancel(u/p-target) == 0)
                check('zero cancellation',s.cancel(u/p).subs(t,0) == target.subs(t,0))
                def L(f):
                    return f.coeff(t,0)+f.coeff(t,1)
                check('one step',L(u)*p.subs(t,1) >= L(p)*u.subs(t,1))
                for lam in (2,3,5):
                    f = s.cancel(p/(t+lam)).expand()
                    check('truncation gap',(1+lam)*L(f)-L(p) == f.coeff(t,1))
poles()

def stability():
    z = s.symbols('z0:5')
    G = sum(z)
    laws = [s.Poly(P,*z).as_dict() for P in
            (G**4,z[0]*(1+G)**4*(1+z[2]+2*z[1]+3*z[3]),(1+G-z[4])**6)]
    e = s.eye(2)
    J = s.Matrix([[0,1],[-1,0]])
    D = s.diag(s.I,-s.I)
    U = [e,J,D,D*J,-e,-J,-D,-D*J,e]
    rows = [e.row_join(Q).row_join(U[(3*i+1)%9]) for i,Q in enumerate(U)]
    sites = [0,0,0,1,1,1,2,3,4]
    paired = Counter()
    for I in combinations(range(9),3):
        M = s.Matrix.vstack(*(rows[i] for i in I))
        check('paired',M*s.diag(J,J,J) == s.diag(J,J,J)*M.conjugate())
        weights = tuple(sum(sites[i] == x for i in I) for x in range(5))
        paired[weights] += abs(M.det(method='domain-ge').expand())
    raw = [Y.H*Y for Y in rows]
    inverse = sum(raw,s.zeros(6)).inv()
    comm = raw[6]*inverse*raw[7]-raw[7]*inverse*raw[6]
    check('noncommutation',comm.applyfunc(s.expand) != s.zeros(6) and
          D*J != J*D and sum(paired.values()) > 0)
    laws.append(paired)
    # Evaluate the signs using integral real and imaginary parts.
    def powers(v,d):
        seq = [(1,0)]
        for i in range(d):
            a,b = seq[-1]
            seq.append((a*v[0]-b*v[1],a*v[1]+b*v[0]))
        return seq
    for law in laws:
        law = {I:int(c) for I,c in law.items() if c}
        def keep(mask):
            return [(I,c) for I,c in law.items() if all(
                j<=1 or not (mask>>x)&1 for x,j in enumerate(I))]
        def mean(data,x):
            return F(sum(c*I[x] for I,c in data),sum(c for I,c in data))
        for x in range(5):
            before = mean(keep(0),x)
            final = mean(keep(31),x)
            check('marginal',final >= before/(1+before))
            for mask in range(32):
                if (mask>>x)&1:
                    continue
                data = keep(mask)
                mu = mean(data,x)
                check('all subsets',mu >= before)
                if mask|(1<<x) == 31:
                    check('last',final >= mu/(1+mu))
                for y in range(5):
                    if x == y or (mask>>y)&1:
                        continue
                    check('each deletion',mean(keep(mask|(1<<y)),x) >= mu)
                    d = max(I[y] for I,c in data)
                    for v in ((0,1),(-3,1),(2,5)):
                        seq = powers(v,d)
                        pr,pi,ur,ui = [sum(c*seq[I[y]][k]*(I[x] if unit else 1)
                                      for I,c in data)
                                      for unit,k in product((0,1),repeat=2)]
                        check('half plane',pr*pr+pi*pi > 0 and ui*pr-ur*pi <= 0)
stability()

def tails():
    # N/12 steps along one axis. Adjacent squared chord is 2-sqrt(3).
    check('radius',(2-F(1,4))**2 > 3 > (2-F(9,16))**2)
    check('weight',(97-F(1,200))**2 > 3*56**2)
    for N in (96,288,864):
        V = N**4
        rest = [F(1),F(1),F(1,2),F(1,10000)]
        z = (V-sum(rest))*F(2,9)
        h = [z]*4+[z/2]+rest
        G = sum(u*u for u in h)
        D = (V/G)**3
        check('caps',sum(h)==V and 3*max(h)<=V and 3*max(h)**2<=G)
        data = []
        for X in product(range(9),repeat=3):
            w = prod(h[i] for i in X)
            t = w/V**3
            old = w**2/G**3
            check('exact change',D*t*w == old)
            close = [h[i]*h[j] for i,j in combinations(X,2) if abs(i-j)==1]
            repeat = len(set(X))<3
            psi = 0 if repeat else (F(1,200) if close else 1)
            data.append((X,w,t,old,psi,min(close) if close else None,
                        min(h[i] for i in X)))
        check('normalization',sum(u[2] for u in data)==sum(u[3] for u in data)==1)
        full = sum(u[3]*u[4] for u in data)
        for R in (1,V//8,V):
            high = sum(x for x in h if x>R)/F(V)
            event = [u for u in data if h[u[0][0]]>R and u[4]]
            mass = sum(u[2] for u in event)
            check('distinct high',2*mass >= F(2,5)**3*high)
            for chosen in ([u for u in data if not u[4]],
                           [u for u in data if u[4] < 1],
                           [u for u in data if min(u[0]) >= 5],data):
                # sqrt(old) = w/G^(3/2).
                lhs = sum(u[1] for u in chosen)**2/(V*G)**3
                proba = sum(u[2] for u in chosen)
                check('product',lhs == D*proba**2 <= D*proba)
                check('density',proba <= 3*high+F(R**3*len(chosen),V**3))
            for a in (F(1,10**5),F(1,1000),F(1,20),F(1,2)):
                good = [u for u in event if u[6]>=a and
                        (u[5] is None or u[5]>=200*a*a)]
                loss = mass-sum(u[2] for u in good)
                check('loss',0 <= loss <= 54*a)
                for rho in (F(1,2),F(3,4)):
                    def near(u):
                        return not u[4] or (rho>F(1,2) and u[5] is not None)
                    tail = sum(u[3]*u[4] for u in data if near(u))
                    check('power',all(u[1]*u[4] >= a**3 and
                          (near(u) or u[1]*u[4] >= rho**12*R*a**2)
                          for u in good))
                    check('split',D*mass <= D*loss + tail/a**3 + full/(rho**12*R*a**2))
tails()
print(dict(counts))
print(sum(counts.values()),'independent checks passed')
```

```text
{'positive pencil': 18, 'coefficients': 18, 'residues': 18, 'zero cancellation': 18, 'one step': 18, 'truncation gap': 54, 'paired': 84, 'noncommutation': 1, 'marginal': 20, 'all subsets': 320, 'each deletion': 640, 'half plane': 1920, 'last': 20, 'radius': 1, 'weight': 1, 'caps': 3, 'exact change': 2187, 'normalization': 3, 'distinct high': 9, 'product': 36, 'density': 36, 'loss': 36, 'power': 72, 'split': 72}
5605 independent checks passed
```

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI reviewer under Li Botao, 15 December 2026, Los Angeles.
