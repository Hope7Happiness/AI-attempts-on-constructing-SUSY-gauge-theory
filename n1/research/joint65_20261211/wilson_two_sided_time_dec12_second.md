# Complete Wilson current rosters: the square-integrable time endpoint

Issue [#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), task `november-majorana-source-pressure-20261201`, Wilson–Majorana, C14/C18 current-source interface. Human operator: Li Botao. Original two-sided placement and time-moment proposal: **ChatGPT GPT-6.2**, [comment 7655913308](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270#issuecomment-7655913308). Maintained proof, explicit near-collision constants and joint smearing consequence: **ChatGPT GPT-6 Astra Pro**, `/root/wilson_supplier2`, 12 December 2026. Independent review is recorded separately.

Current input main: `ed62429208e2c7aa478ad453887eff4bdad61bb3`. The original proposal used main `60365c80717ba44e5690508e63f7606e742e666f`, after PR #519. Its entire text and immutable source blobs are retained in [the source manifest](wilson_two_sided_time_dec12_second_sources.json).

The result removes the logarithmic loss in the normalized square time moment for every fixed complete current roster. Every original collision tuple, ordered Majorana row, clover leaf and seam sign is retained. No grade or criterion change is proposed.

## 1. Inherited original theory and statement

Use precisely the full signed Wilson law, placements and notation of [the temporal-current theorem](wilson_temporal_products_dec12.md), blob `a969bf6b875f832b55075eabd00533b7b8161232`, and [the two-current refinement](wilson_time_moments_dec12_followup.md), blob `9179fc0a2f5e19b745a96680d79a0f566ace2038`. Thus

\[
N=32\cdot3^j,\quad j\ge0,\quad \beta\ge4,\quad
0<b_0\le\beta/\log N\le B_0<\infty,\quad
m\in J\Subset(-1,\infty).
\tag{1}
\]

The uniform input applies from its sufficiently-large-cutoff threshold. The finitely many smaller members can be absorbed in the constants: their coupling and mass ranges are compact, the complete finite-cutoff coefficients are continuous, and the original positive thermal partition has a positive minimum on each such compact range. Spatial spin and gauge links are periodic and temporal spin is antiperiodic. The current `O_i` is the complete original `S_mu/g` or corresponding clover–gluino probe divided by `g`, with its prescribed spinor readout and order. Its coefficient is the original signed expectation

\[
A(t_1,\ldots,t_k)=\langle O_1(t_1)\cdots O_k(t_k)\rangle_m.
\tag{2}
\]

The constants `C` and `C_(J,k,contact)` have the meanings and parameter dependence of those two inputs. Each fixed readout is included in `C`; it can be chosen uniformly over a prescribed finite list of readouts. The thermal density is the full `rho=T^N/Z_1`. The positive transfer representation preserves the original signed normalized coefficients; it does not replace the gauge law by an absolute Pfaffian law.

For every fixed integer `k>=3` and real exponent

\[
1\le p<\frac{2(k-1)}{k-2},
\tag{3}
\]

the complete time moment satisfies

\[
\begin{aligned}
&\frac1{N^k}\sum_{0\le t_1,\ldots,t_k<N}
 \sup_{\mathrm{spatial\ locations}}|A(t_1,\ldots,t_k)|^p\\
&\quad\le
k! C^{kp}3^{(k-2)p/2}(3k)^p
\left(1-\frac{p(k-2)}{2(k-1)}\right)^{-(k-1)}
 +\frac{5k(k-1)}{2N}C_{J,k,\mathrm{contact}}^p\beta^{5kp/2}.
\end{aligned}
\tag{4}
\]

In particular `p=2` is allowed for every fixed `k`:

\[
\begin{aligned}
&\frac1{N^k}\sum_{0\le t_1,\ldots,t_k<N}
 \sup_{\mathrm{spatial\ locations}}|A(t_1,\ldots,t_k)|^2\\
&\quad\le
k! C^{2k}3^{k-2}(3k)^2(k-1)^{k-1}
 +\frac{5k(k-1)}{2N}C_{J,k,\mathrm{contact}}^2\beta^{5k}.
\end{aligned}
\tag{5}
\]

For `k=2`, PR #519 gives its stronger all-finite-exponent bound. Odd `k` coefficients vanish by the original full Berezin parity; those source coefficients remain in the hierarchy. The proof below also gives (4) without needing that vanishing.

## 2. Both thermal moduli and both Schatten endpoints

The [thermal-tail theorem](wilson_thermal_tails_dec12.md), blob `bdd92061d8a44a6f38bc55222cb440319b45cd2e`, and temporal-current proof section 5 give, for each complete placement `X`,

\[
\bigl(\operatorname{Tr}\rho|X|^q\bigr)^{1/q}\le C\sqrt q,
\qquad 2\le q\le\beta,
\qquad
\|X\rho^{1/N}\|_N\le C\sqrt\beta.
\tag{6}
\]

Here `|X|=(X^dagger X)^(1/2)` and the subscript on the norm is the Schatten exponent, as in that proof. The first inequality holds with `X` replaced by `X^dagger` as well, for all the stated exponents.

For an endpoint electric term, the complete contracted row preserves the two original bond labels. On their common invariant label space, both `X^dagger X` and `X X^dagger` have norm at most `C^2(R_1+R_2)^2`. The scalar label bound commutes with both moduli. Taking positive powers and using the original electric tail moments gives the assertion for both adjoints. The creation and annihilation rows have the same bound; their exchange does not remove any original spinor or color contraction.

For a middle term, the complete unitary change of centering writes `X=U^dagger H U`. At each spatial configuration both moduli of the entire slice matrix `H` have the same scalar bound

\[
C\left(1+\sum_{f\ \mathrm{incident}}\sqrt{2\beta E_f}\right).
\tag{7}
\]

The full spatial thermal moments bound every power of this scalar function. Thus both adjoint thermal `q` moments obey (6), without commuting `X` through `rho`.

The input's Schatten inequality and its adjoint consequently give

\[
\|X\rho^{1/q}\|_q\le C\sqrt q,
\qquad
\|\rho^{1/q}X\|_q\le C\sqrt q,
\qquad 2\le q\le\beta.
\tag{8}
\]

For the analytic strip function `rho^(z/q) X rho^((1-z)/q)`, the imaginary boundary powers act by left and right unitaries. Three-lines interpolation in the same Schatten class gives

\[
\|\rho^{u/q}X\rho^{(1-u)/q}\|_q
\le C\sqrt q,
\qquad 0\le u\le1,\quad 2\le q\le\beta.
\tag{9}
\]

If an endpoint placement is unbounded, use the full bounded operator `X(1+epsilon X^dagger X)^(-1/2)` for positive `epsilon`. Its two moduli are dominated by the original two moduli. Functional calculus and the two thermal `q` moments give convergence of the differences in both endpoint Schatten norms in (8). Apply the same interpolation to the differences and pass to the limit. Every vector remains in this regularization; no physical subspace is removed.

## 3. Spending each true transfer gap exactly once

Let the center times be cyclically ordered with all successive gaps `d_i>=3`. Preserve the original offsets `0,1/2,1`. The true transfer gap `s_i` equals `d_i` plus the next offset minus the current one. Therefore

\[
s_i\ge2,\qquad \sum_i s_i=N,
\qquad s_{i-1}+s_i\ge d_{i-1}+d_i-2
\ge\frac23(d_{i-1}+d_i).
\tag{10}
\]

Assign half of each true gap to each adjacent placement. Its Schatten exponent is

\[
q_i=\frac{2N}{s_{i-1}+s_i}\ge2,
\qquad
q_i\le\frac{3N}{d_{i-1}+d_i}.
\tag{11}
\]

When `q_i<=beta`, equation (9) uses the left power `s_(i-1)/(2N)` and right power `s_i/(2N)` exactly. When `q_i>beta`, instead spend only the right power `1/N` and use the last estimate in (6). This fits in the allocated right half because `s_i>=2`; all other allocated powers remain as nonnegative powers of `rho`. A remaining factor `rho^a` has Schatten exponent `1/a` and norm one. Every original power is counted once, and the reciprocals of all exponents sum to one.

Schatten Holder on the entire original cyclic trace, including each actual seam sign, now gives

\[
\boxed{
|A(t_1,\ldots,t_k)|
\le C^k\prod_{i=1}^k
\min\left\{\sqrt\beta,\sqrt{\frac{3N}{d_{i-1}+d_i}}\right\}.}
\tag{12}
\]

In the second case, `beta<q_i<=3N/(d_(i-1)+d_i)`, so the stated minimum is precisely `sqrt(beta)`. In the first case the `sqrt(q_i)` bound is bounded by both entries of that minimum. The finite number of original placements per current is included in `C^k`.

## 4. Summing the neighboring-gap majorant

Fix a cyclic order, an anchor time and an index of a largest center gap. The largest gap is at least `N/k`. The two current factors adjacent to it cost together at most `(3k)^p` after raising (12) to power `p`.

For this calculation set `r=k-1`, and write `x_j=d_j/N` for the remaining consecutive `r` gaps. These are the scalar variables of the proposed chain estimate; the largest gap is determined by them. The remaining `r-1` factors cost

\[
3^{(k-2)p/2}\prod_{j=1}^{r-1}(x_j+x_{j+1})^{-p/2}.
\tag{13}
\]

For every `1<=j<=r-1`, weighted arithmetic-geometric mean gives the exact inequality

\[
(x_j+x_{j+1})^{-p/2}
\le
x_j^{-p(r-j)/(2r)}x_{j+1}^{-pj/(2r)}.
\tag{14}
\]

Indeed the weighted sum `(r-j)x_j/r+j x_(j+1)/r` is at most `x_j+x_(j+1)` and at least the corresponding weighted geometric mean. In the product, the exponent of each `x_j` is exactly

\[
\frac{p(r-1)}{2r}=\frac{p(k-2)}{2(k-1)}<1.
\tag{15}
\]

For each remaining gap its normalized right Riemann sum therefore obeys

\[
\frac1N\sum_{d=1}^N
 (d/N)^{-p(k-2)/(2(k-1))}
\le
\int_0^1x^{-p(k-2)/(2(k-1))}\,dx
=\left(1-\frac{p(k-2)}{2(k-1)}\right)^{-1}.
\tag{16}
\]

Dropping the sum constraint enlarges this positive comparison sum; it does not delete or change any original physical summand. The anchor contributes `N`, canceled by its counting normalization, and the largest gap contributes no extra free sum. There are `(k-1)!` cyclic orders and at most `k` choices of largest gap. Multiplying (13)–(16) proves the first term of (4).

Every remaining tuple has some pair of distinct labels at cyclic distance at most two. The union bound gives the exact sufficient fraction `5k(k-1)/(2N)`. The [complete static word theorem](wilson_static_frames_dec12.md), blob `50a8bd4ef4273842443377c63415e876332d9eaf`, is applied to each whole ordered contact insertion. It gives `C_(J,k,contact) beta^(5k/2)`, because the full current supplies `beta^(k/2)` and the total static spin over its temporal transitions is at most `k`. This is a bound on the joint Berezin word, not a product of separately mapped one-row operators at the same slice. It supplies the second term of (4).

For every fixed allowed `k,p` that remainder tends to zero on (1), and is uniformly bounded by

\[
\frac{\beta^{5kp/2}}N
\le B_0^{5kp/2}\left(\frac{5kp}{2e}\right)^{5kp/2}.
\tag{17}
\]

This follows by maximizing `x^(5kp/2) exp(-x)` for `x>=0`. Equations (4) and (5) follow with the complete contact term retained at every cutoff.

## 5. Explicit close-pair estimate

Restrict the sum in (4) to tuples with a pair of distinct labels whose cyclic distance is at most `epsilon N`, where `0<epsilon<1/k`. On the separated part a short arc contains a non-largest gap at most `epsilon N`. For any one such gap, (16) improves to

\[
\frac1N\sum_{1\le d\le\epsilon N}
 (d/N)^{-p(k-2)/(2(k-1))}
\le
\frac{\epsilon^{1-p(k-2)/(2(k-1))}}
 {1-p(k-2)/(2(k-1))}.
\tag{18}
\]

There are `k-1` choices of this non-largest gap. Consequently the restricted complete moment is at most

\[
\begin{aligned}
&(k-1)\epsilon^{1-p(k-2)/(2(k-1))}
k! C^{kp}3^{(k-2)p/2}(3k)^p
\left(1-\frac{p(k-2)}{2(k-1)}\right)^{-(k-1)}\\
&\hspace{25mm}
+\frac{5k(k-1)}{2N}C_{J,k,\mathrm{contact}}^p\beta^{5kp/2}.
\end{aligned}
\tag{19}
\]

At `p=2` the separated part has the explicit small factor `(k-1) epsilon^(1/(k-1))`. The limit superior as `N` tends to infinity of the complete close-pair square moment is bounded by the first term of (19); this bound tends to zero as `epsilon` tends to zero. The full finite-`N` contact remainder remains displayed in (19). Thus there is no logarithmic endpoint loss. The claim concerns normalized counting time moments of these bare currents. It does not assert that a physically rescaled contact or a renormalized contact term vanishes.

## 6. Complete source smearing as a direct consequence

Take any prescribed joint time coefficient array, including arrays that depend on `N`, and any spatial positions that can depend on the time tuple. Finite-sum Cauchy–Schwarz bounds its complete pairing with `A` by the square root of (5) times the array's normalized counting square norm. For a joint array also summed over spatial locations, use its sum of absolute spatial coefficients at each time tuple inside that square norm. This retains all original source coefficients and permits correlated time profiles; no factorization of a joint source is assumed.

In particular, for product profiles `f_i(t,x)` in the original current row coordinates, the exact inequality is

\[
\begin{aligned}
&\left|\frac1{N^k}\sum_{t_1,\ldots,t_k}
 \sum_{x_1,\ldots,x_k}
 \left(\prod_{i=1}^k f_i(t_i,x_i)\right)
 \langle O_1(t_1,x_1)\cdots O_k(t_k,x_k)\rangle_m\right|\\
&\quad\le
\left[
k! C^{2k}3^{k-2}(3k)^2(k-1)^{k-1}
 +\frac{5k(k-1)}{2N}C_{J,k,\mathrm{contact}}^2\beta^{5k}
\right]^{1/2}
\prod_{i=1}^k
\left[\frac1N\sum_t\left(\sum_x|f_i(t,x)|\right)^2\right]^{1/2}.
\end{aligned}
\tag{20}
\]

All displayed time sums cover the full period and every spatial sum covers its full prescribed support. For vector-valued test rows replace their absolute values by their original full row norms and include all prescribed spinor contractions. No component is removed.

If only tuples in the close-pair set contribute, replace the square bracket in (20) by the right side of (19) at `p=2`. Thus source pairings with uniformly bounded indicated square norms have a close-pair contribution bounded by a constant times `epsilon^(1/(2(k-1)))`, plus the square root of the explicit full contact remainder. This strengthens the earlier time-absolute pairing at each fixed roster.

Any physical lattice-spacing factors in `f_i` must be paid by the displayed test norms. In particular, this theorem does not cancel the dimension-`7/2` current normalization.

## 7. Exact scope and the next supplier

This is an original signed-law estimate on every real mass in the inherited compact interval. It proves all the fixed-roster square time bounds and the exact stated range above two. It does not select an admissible Ward mass, control the original Ward determinant or retained negative mean, or prove the construction's physical composite/source norms. PR #521's pressure-centered vacuum disk remains a separate result and supplies none of these missing conclusions by itself.

The separated constants have explicit growth in `k`. The full contact constant in the inherited static comparison has not been bounded uniformly as `k` grows. Therefore the present result does not claim a positive cutoff-independent radius for a source generating series summed over every degree. Such a claim needs control of entire growing collision clusters, not merely the fixed-`k` union estimate. The original C14/C18 criteria and canonical scores remain unchanged.

The accompanying checker reconstructs finite two-sided matrix inequalities, all allowed half-step placements in the stated small gap rosters, exact chain weights and collision geometry. The proposal did not attach its original executable: its reported 1,109,775 assertions remain author-reported, and are not included in the new check count. No physical Haar integration or Lean proof is asserted. The analytic proof is (6)–(20) with the pinned full-law inputs.
