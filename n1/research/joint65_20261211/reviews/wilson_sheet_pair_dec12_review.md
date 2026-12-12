# Independent AI technical review of the Wilson current pair on every time sheet

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270) · Wilson–Majorana · C14 with C18 and current interfaces.

Human operator Li Botao. Derivation by OpenAI Codex GPT-6 `/root`. Distinct internal AI technical reviewer OpenAI Codex GPT-6 `/root/overlap_review`. 12 December 2026. No external human refereeing, formal verification or grade change.

**Verdict.** I accept (1)–(5) at the submitted pin. The comparison is uniform in both complex spatial profiles, time and real mass on the stated compact interval, including $m=0$ when present. The free reference retains the joint clover and ordered thermal fermion contraction at the same cutoff. The estimate is absolute in the stated sheet units. It gives no relative accuracy for a vanishing coefficient.

## Immutable inputs

[Submission](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/a7da9e8990881faf99d4100a041da7cc3f6e57a2) `a7da9e8990881faf99d4100a041da7cc3f6e57a2` adds the first two files to its sole [parent](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/6e3952499c9c7de555dab31db2e1e9c9b807f720) `6e3952499c9c7de555dab31db2e1e9c9b807f720`. The [joint sheet contact proof](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/5ec54f28f853fb993318368092c85a306177ab19) is `5ec54f28f853fb993318368092c85a306177ab19`. The remaining references agree with [input main](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/f05edd12652ce05f09b14cd6e60ed7b399e4714e) `f05edd12652ce05f09b14cd6e60ed7b399e4714e`. I compared `git ls-tree` and `git hash-object` on the files relative to `n1/research/joint65_20261211/`.

| File | Git blob |
|---|---|
| `wilson_sheet_pair_dec12.md` | `6a195ee55020dc33c5fabce790c204b240dff301` |
| `check_wilson_sheet_pair_dec12.py` | `719a063ba4db5e7475ad4c1dfedafff52d85ffb7` |
| `wilson_sheet_contacts_dec12.md` | `dd8f6241c361890f95cbfe325402554f88dc5fd8` |
| `wilson_sheet_limit_dec12.md` | `4a02a828eed4a2d5f9a73ab9516ac700cc98cc26` |
| `wilson_odd_spectrum_dec12.md` | `1636635cdf20454b26a61d527e62a8ed91c01581` |
| `wilson_patch_limit_dec12.md` | `626607a1cbf3dc60934ca61aba658e8ec6a4ce16` |
| `wilson_all_periods_dec12.md` | `8440d56b7047d69a404e39a63de49972ff562650` |
| `wilson_slice_limit_dec12.md` | `f3c7dcc0c2942c6a53b9fbcdb10d286c8c4a0ea5` |
| `wilson_mixed_moments_dec12.md` | `aba50ca419663d79fbac18cbc42ea8bcfc620948` |
| `thermal_mass_response_dec12.md` | `8ce6b397e8c87036f9fdb1c252c96a0a04980f4c` |
| `../november_majorana_transfer_20261201/signed_pressure_dec12_inputs/source_transfer_theorem.md` | `75324f1cb1179284b54652d2eb2dc8f16e2087a5` |
| `../wilson_temporal_clover_sources/README.md` | `3b7dba0c5327349111559c0e0d488c220c8fbc9e` |
| `../stage30_20261124/wilson/ward/current_and_ward.md` | `05529a8a27a14f7d99d927dc5f1daac5a51e85f5` |
| `../team_20261124/c14/canonical_source_metric_20261125/proof.md` | `91f50ab3b1ba57f35e02bda2ca5e8f23baaf2db9` |

## Order, times one and two, and the spectral expression

Translation invariance gives the multiplier at $p$ tested by the two waves $N^{-3/2}e^{-ip\cdot x}$ and $N^{-3/2}e^{ip\cdot y}$. For general complex profiles the bilinear Fourier sum pairs opposite momenta. The sum of the absolute products of profile coefficients is at most one by Parseval and Cauchy–Schwarz. At $p=0$ the normalized two-wave sum equals a full spatial sum with the other endpoint fixed. For $t>N/2$ interchanging the two odd rows contributes $-1$, and the continuation by one spin period contributes $-1$. This transports the pair to the opposite order at $N-t$, with the profiles interchanged. No such interchange is used at $t=0$.

At positive separation the two full marked steps give entries $\sqrt{\tau_i\tau_j}R_{ij}$ and $\sqrt{\tau_j\tau_i}Y_{ji}$. With $t-1$ and $N-t-1$ empty transfers their weight is

$$
 \frac{\tau_i^{N-t}\tau_j^t}{Z_1}
    =(w_i+w_j)\frac{r^t}{1+r^N}.
$$

At $t=2$ the closest temporal leaves act on two kernels separated by exactly one unmarked spatial density. The future derivative acts on the first kernel's initial argument and the past derivative on the second kernel's final argument, with the input integration-by-parts sign. Their central slice arguments belong to different marks. Even for the same spatial bond these differentiations leave the intermediate density intact. The two end halves on each transition multiply to the actual convolution. Thus there is no missing contribution at $t=2$.

At $t=1$ a shared transition in the product carries the mixed derivative of a single kinetic kernel. On distinct bonds the mixed derivative of its log vanishes and the product gives exactly the two leaves. On a common bond the mixed derivative of the log must be retained. For example in the same frame and color the central correction before the two $1/g$ factors is $q_0/(4\beta)$ per shared bond, as in the temporal clover calculation. The proof uses the complete physical difference at all nearby pairs. Beyond distance ten the leaves have distinct bonds, so this difference has finite support. The same-site formula need never be applied in different endpoint frames.

## Equal-time joint insertion

At $t=0$ the spectral weight reduces to $w_i$. Completeness between the full invariant marks gives $\Phi(W_xW_y)$ since each centered mark is conjugated by $B^{1/2}$ on the left and $B^{-1/2}$ on the right. Both adjoint orders have bounded thermal quadratic readings. Smooth thermal vectors and the product bound justify the composition. Individual colored factors in its expansion are multiplied on the unrestricted space.

At distance greater than ten retain the two factors $L_x,H_x$ and $L_y,H_y$ of each term of the submission. The direct coherent integral keeps annihilators in the original order to the left of $B$, creators in the original order to its right. The only odd crossing is the creator at $x$ moving past the annihilator at $y$. The two temporal derivatives act on private kernels, and commuting the left or right placements into their respective lists introduces no hit on the opposite mark. Thus the joint term before the inverse $B$ is exactly (4). In the difference of the spectral term and the true term, use the identity

$$
 B^{-1} L_x L_y B=(B^{-1}L_xB)(B^{-1}L_yB)
$$

on smooth vectors, including the derivative of the inverse in operator composition. Subtracting (4) now gives the graded commutator of (5) in the stated direction. In particular a creator followed by an annihilator gives an anticommutator. It can be nonzero at different sites.

The spatial Wilson log derivative is a finite sum of transported scaled spatial face coordinates. The inverse Fock conjugations and the coherent pair in $F^{-1}(dF)$ use the spatial inverse Wilson expansion with total step ratio at most $3/(4+\min J)<1$. A term of walk length $b$ in $B^{-1}L_y B$ retains its parity and has support within $C(1+b)$ of $y$. Disjoint support from $H_x$ makes its graded commutator zero. Otherwise $b\ge c'\,{\rm dist}(x,y)-C'$. Differentiating the path products costs only a fixed polynomial in the lengths. The mixed moment product estimate applies with the electric and magnetic tails for all periods. Summation over the remaining lengths at $y$ and the independent lengths at $x$ gives the exponential bound (3). At bounded distance the two spectral masses and the joint spacetime comparison give boundedness, including the true same-bond terms. This reasoning localizes the difference of the two readings without requiring a separate summable bound for either vacuum order.

## Polarization and the small-energy region

For opposite external waves, $Y(h)^\dagger$ carries the same wave as $R(f)$. On an electric plane the centered mark has the two exterior factors $B^{-1/2}$ with the symmetrized derivative and coherent source between them. Taking its adjoint exchanges $cB$ and $Bc^\dagger$, reverses the derivative sign and conjugates the coefficients. The magnetic plane has a real clover coefficient. The two rows are therefore in the allowed span of individual plane and spin components. The mixed product required by (2) is $R(f)_{ij}\overline{(Y(h)^\dagger)_{ij}}$. Polarization with the positive imaginary coefficient on the difference of the two squared norms for the $+i$ and $-i$ combinations gives precisely this order.

For fixed $t$ the test $r^t/(1+r^N)$ differs from $r^t\mathbf1_{\{r<1\}}$ by at most $e^{-(N-t)u}$ off $|\log r|\le u$. At $t=0$ the limiting test has value one at zero. A continuous interpolation through the band gives a test on the compactified spectrum. Both mixed masses on the band are bounded by the geometric mean of the two corresponding diagonal masses. Their upper limits cost $C_Ju^4$ by the sheet result and its free measure. First take the spectral limit with $u$ fixed, then let $u$ decrease. Only the vacuum-to-pair term remains. For convergent momenta and masses, its integrand converges away from the two exceptional spatial loop momenta and is bounded uniformly there, giving a continuous limiting multiplier. For $t\to\infty$ with $t\le N/2$, both sides outside the band cost at most $e^{-tu}$. The total masses are bounded uniformly, so the spectral contribution vanishes.

## Shifted grids and complete uniformity

The independent loop sums have weights $N^{-3},N^{-1},N^{-1}$. Spatial conservation pairs $k$ and $p-k$. The gauge curl projector and clover phases are bounded. The Wilson singular value satisfies $q_m^2\ge m^2+c_J|(p-k,v)|^2$ on the principal torus by the exact expansion in the mass-response proof. The shifted time coordinate has absolute value at least $\pi/N$. The number of four-dimensional fermion grid points in a ball of radius $\eta$ is zero below that threshold and otherwise at most $C N^4\eta^4$. Summing dyadic shells with the inverse radius gives $C_J\eta^3$ after normalization. This is uniform in $p$ by the permutation $k\mapsto p-k$, also for odd periods and $m=0$. Outside that ball the gauge ball has cost at most $C_J\eta^{-1}(\eta+1/N)^4$. Continuous cutoffs leave uniformly continuous symbols on compact parameters. The Riemann sums therefore converge uniformly at every fixed time.

For divergent times, approximate the cut symbol before its time phases by a trigonometric polynomial of fixed degree. The temporal average of a mode is zero unless its frequency is a multiple of $N$. For that multiple the antiperiodic grid gives the sign $(-1)$ to the power of the multiple. Once $t$ and $N-t$ exceed the degree, neither choice of phase sign permits any multiple. The approximation error stays uniform in time, and the two ball errors vanish after sending $\eta$ to zero.

For fixed $t$ the continuous spectral limit determines every fixed-displacement limit by spatial inverse Fourier summation. The local spacetime comparison gives the corresponding actual coefficient with its joint clover. Their difference thus has a continuous fixed-displacement limit in $m$. At $t=0$ its exponential tail in (3) permits a uniform finite-radius approximation, and at $t=1$ the support is already bounded. Hence the actual multiplier has a continuous limit on the sampled grid. Its Fourier coefficients agree at every fixed displacement with the free ones. Fejér uniqueness gives equality for every $p$. This avoids summing the unweighted local errors over a growing volume. A subsequence with time fixed or tending to infinity in the chosen half period exhausts all cases, establishing the uniform claim.

## Checks executed

All **27,620** submitted assertions passed. My independent exact calculations passed **36,773** assertions.

* **730** checked a direct two-mode exterior integral and mixed first derivatives in two parameters. They covered both row orders, all choices of magnetic or left and right temporal placements, the joint sign and commutator, vanishing on decoupled modes and explicit nonzero offsite corrections.
* **3,283** checked rational quaternion derivatives in both endpoint frames and two finite commuting convolutions. A shared link required the mixed correction at $t=1$. Distinct links factored at $t=1$, and the full intermediate multiplication was retained at $t=2$.
* **23,222** checked complex opposite Fourier waves, adjoint polarization, full odd matrix products, both spectral orders, thermal reversal and off-band bounds at even and odd periods.
* **8,118** checked the Wilson singular-value identity and lower bound across both mass signs and zero, four-dimensional periodic and shifted shell sums, loop permutations and exact cyclotomic cancellation of both time phases.
* **1,420** checked inverse spatial Wilson walks in a constant transverse mode with two holonomies. Exact finite matrices verified the support bound, geometric tail and offsite decay.

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI technical reviewer, 12 December 2026.
