# Independent AI technical review of the Wilson thermal tails

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270) · Wilson–Majorana, C14 with C18 and current interfaces.

Operator Li Botao. Derivation by OpenAI Codex `/root`. Distinct internal AI technical reviewer OpenAI Codex `/root/overlap_review`. 12 December 2026. No external human refereeing or formal verification. No grade or status change.

**Verdict.** I accept (1) for $8\mid N$, $\beta\ge4$, real $m$ in a fixed compact interval $J\subset(-1,\infty)$, and (2) under the additional upper bound $\beta\le B_0\log N$. The fixed-list moment conclusion uses the stated logarithmic family and the previous thermal law. It applies separately to commuting spatial measurements on a slice and electric labels at one kinetic boundary.

## Immutable inputs

I checked [the submission](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/d59f7ea738c37cbe26752c930706c735d6f50430) `d59f7ea738c37cbe26752c930706c735d6f50430` against its sole parent [input main](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/596e349550ee9921d83db491597bdb181b0ce8cb) `596e349550ee9921d83db491597bdb181b0ce8cb`. Only the first two files below were added. I matched `git ls-tree` and `git hash-object` relative to `n1/research/joint65_20261211/`.

| File | Git blob |
|---|---|
| `wilson_thermal_tails_dec12.md` | `bdd92061d8a44a6f38bc55222cb440319b45cd2e` |
| `check_wilson_thermal_tails_dec12.py` | `538ba144399e2a722c55150ca784759d778cd328` |
| `../november_majorana_transfer_20261201/wilson_signed_pressure_dec12.md` | `893f67f7d8ca929e450324d9ac63a467876355fd` |
| `../november_majorana_transfer_20261201/signed_pressure_dec12_inputs/source_transfer_theorem.md` | `75324f1cb1179284b54652d2eb2dc8f16e2087a5` |
| `../wilson_signed_electric_flux/README.md` | `a05dd65782d515e86dafe15a0d18e70575f8b251` |
| `../stage45_wilson_signed_magnetic_20261128/signed_thermal_electric_spectrum.md` | `dcd0d43e7e1cd4db97a6b1d91143fac2a4424d17` |
| `../wilson_temporal_clover_sources/chessboard_review.md` | `ef236c2a48934eee5ab0c626a53b3e62c9bc5ff0` |
| `../wilson_spin_winding/operator_review.md` | `2880005bec5bd35c38bcb65a043be021f2619e9f` |
| `../wilson_physical_flux_current/README.md` | `c2a84bc917f15cd111be9e6de3195f445fdcfe12` |
| `../wilson_physical_flux_current/screening.md` | `b94a1c81f6fa372c762f1f9b66c21eb205e77c36` |
| `../wilson_physical_flux_current/tube_review.md` | `39562850c9a70b24a20c7101b7ab32d0d982f7fc` |
| `../team_20261124/c14/canonical_source_metric_20261125/proof.md` | `91f50ab3b1ba57f35e02bda2ca5e8f23baaf2db9` |
| `electric_thermal_law_dec12.md` | `8c04257a1db4009561a18ff25846855a63fec957` |

The supplied transfer theorem also matches [its historical tree](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/dca73e7869c364b5a1a712f1da1ce65a6974ef6a/n1/research/stage25_20261124/source_transfer_theorem.md) at `dca73e7869c364b5a1a712f1da1ce65a6974ef6a`.

## Physical trace, marks and seams

The historical transfer domain $0<\kappa<1/6$ is exactly $m>-1$ for $2\kappa=(m+4)^{-1}$. The conversion per slice contributes $(2\kappa)^{-6N^3}$ from hopping to canonical transfer in any axis. A complete trace has the common conversion $(2\kappa)^{-6V}$. Spatial spin signs and partial real cuts preserve the contraction bound on the shifts and $B_m\ge(1+m)1$.

At fixed cutoff $K$ is positive trace class by the normalized character sum and finite Fock dimension. Both bounded slice multiplication and the convolution preserve the physical subspace. The two centers are the products in opposite orders of $K^{1/2}B^{1/2}$ and its adjoint there. Thus they have the same positive trace of every integral power. The layer sum $H$ is bounded by $n^3$. For the two choices of $T_*$ in the proof,

$$
 \left.\partial_y\log\|T_*^2 e^{yH/2}\|_{2n}^{2n}\right|_{y=0}
 = n\frac{\operatorname{Tr}_{\rm phys}(H T_*^{4n})}{Z_1}=n^4P .
$$

The analytic family in the norm is bounded on every vertical strip of finite width. Right unitary multiplication on vertical lines gives the three-lines tangent (3). A spatial indicator commutes with $B$. A bond projector commutes with $K$ and with the two endpoint gauge actions. The marked convolution therefore has kernel $k+t k_S$ with $|k_S|\le p$ and $k\ge e^{-2\beta}$. The scalar multiplier $k_S/k$ is real and bounded at fixed cutoff and can have either sign.

The holonomy average in the transfer theorem (21) restricts the trace to invariant states, also for these bounded marked words. In a rotated periodic direction the ordinary coherent trace contributes the antiperiodic minus sign at closure. Fermion parity $\Pi=\Gamma(-1)$ supplies the additional $(-1)^q$ on occupation degree $q$, restoring periodicity. It commutes with the Gauss action, even slice density and all marks. The proper spin rotation preserves charge and determinant, and moving signs across a site of twelve Grassmann coordinates costs unit Jacobian.

Reversing a slab reverses the Hermitian factors and swaps the kernel arguments. Conjugation and inversion of a face preserve both scalar tests. With the unmarked endpoint halves this is exactly the adjoint. Each slab is Hilbert–Schmidt by the bounded kernels and finite Fock dimension, hence belongs to Schatten class $n\ge2$. Hölder uses only $\|\Pi\|=1$. Its powered norms contain ordinary traces with alternating reflected slabs because $n$ is even. Each spatial iteration changes the spin in that axis to antiperiodic. Original time already has this sign. No positivity of a parity trace, signed multiplier or individual spacetime Pfaffian is needed.

## Replication and the one surface cost

Reflected in-plane segments have endpoints at offsets two and three. A transverse coordinate stays at one or three. Thus each selected cube gives one interior face and the neighboring opposite face in a fixed transverse direction is unmarked. The five remaining holonomies, transported in boundary order, give the missing face by edge cancellation. The squared operator chord is twice the deficit. Cauchy–Schwarz costs five and each remaining face is used at most twice, so the remaining action is at least one eleventh of the total. For spatial tests spending half the marked weight gives $p^M$ and retains at least half the action. For electric tests the kernel bound gives $p^M$ directly.

The pure comparison costs $11^{3/2}$ per changed multiplier. This follows for the trivial label from substituting $s=11t$ in the Haar deficit integral with density $(2/\pi)\sqrt{s(2-s)}$. Increasing adjacent Bessel ratios extend it to all labels. Rotating one pure orientation at a time and using eigenvalue min–max gives $11^{9V}$. Together with the full Pfaffian modulus bound and the lower bound (4) of the signed pressure proof, each occupied replicated factor costs at most $Z_4 e^{(D_J+9\log11)V}p^M$ before taking its $M$th root. Empty factors contribute $Z_4$ before that root. Consequently

$$
 |Z_1[A]|\le Z_4(C_Jp)^{|A|},\qquad
 \frac{\log(Z_4/Z_1)}{M}\le
 \frac{72N^3}{(1+m)M}=\frac{72\cdot4^4}{(1+m)N}.
$$

The sum over subsets gives the single factor $(1+tC_Jp)^M$. The seam comparison is paid once on the unmarked normalizers.

## Mass extension, tail ranges and convergence

The canonical two-row bound is in relative operator norm on the entire slice before restriction. On one bond the derivative inserts six pairs of unit rows, giving $12/(1+m)$ per unit parameter change. Each cut deletes at most four deficits of size at most two. Integration on each fixed vector gives upper and lower slice form bounds with log cost at most $(8\beta+12/(1+\min J))|I|$ for the internal bond set $I$. Congruence, compression and eigenvalue min–max preserve the required comparisons of traces of powers. In screening (25) the exterior charge is kept fixed. The two adjoint triplets give site spin at most two. The parity-preserving replacement, boundary energy estimate (26) and first suitable boundary sum then depend on the enlarged form constant and mass-independent counting. This justifies using screening (24) on $J$.

For positive integer $L$, the doubled magnetic weight has exponential moment $e^{\beta(\cosh t-1)}$ under the reference mixture. At least a quarter of the weights at label $l$ are at least $l/2$. The optimized exponent obeys

$$
 \int_0^{L/2}\operatorname{arsinh}(u/\beta)\,du
 \ge\frac L4\log(1+L/(4\beta))
 \ge\frac{d(L)}{16}.
$$

For $l\ge4\beta$ the last half of the ratios in $u_l=\log(\lambda_0/\lambda_l)$ give $u_l\ge(l/2)\log(l/\beta)\ge d(l)/4$. Thus $L>A\beta$ reaches the screening threshold after increasing $A$. Below it $d(L)\le A\beta\log(1+A)$ absorbs the $1/N$ error exponentially. Spatially the same step uses $\beta E_f\le2\beta$. Integrating the two exponential tails at smaller positive exponents proves (2).

At fixed list size, Hölder and the displayed bounds on $R,\phi_\nu,Y$ give uniform integrability of every polynomial. The compressions $0\le P_k\le1$ lie in a compact set. On any convergent subsequence of compressions the previous thermal law gives the two respective weak limits. For electric radii the product of sinc functions is the characteristic function after attaching independent uniform directions. Taking lengths recovers the radii. Gaussian moments are uniformly integrable as well. This proves the uniform comparison by subsequences for each fixed continuous test of polynomial growth.

## Independent finite evidence

I piped the pinned checker through `python3 -I -B -`. All 82,594 assertions passed. Its parity test is a matrix inequality. I separately tested the coherent seam and physical restriction as follows.

* **192 assertions.** Direct Grassmann Pfaffians for two paired coherent modes on four and eight slices matched the ordinary or parity Fock trace in 96 histories, with trivial or nontrivial rational rotation holonomy at $m=-99/100,-1/2,0,7/3$. All 96 signed scalar mark comparisons agreed, including 64 negative multipliers.
* **338 assertions.** A 16-dimensional finite model with a two-element residual gauge action and eight invariant states tested both centers, noncommuting event projections, signed crossing kernels, the group-averaged trace and reflected slabs. All 272 parity traces in the two- and four-slab Hölder checks were negative. The ordinary positive tilted traces were positive.
* **960 assertions.** On 240 noncommuting unit-quaternion cubes I checked the transported five-face product, unit norm, deficit inequality and noncommutation.
* **5,225 assertions.** Two-mode bond cuts at five masses and 33 signed strengths checked the lower bound and both relative derivative signs. Spin tensor powers through order 48 checked the Bessel coefficients, reference normalization and doubled-weight multiplicities. The large-label ratio and logarithm bounds were tested for five couplings.

These are finite identities and inequalities. The uniform estimates rely on the analytic argument. There is no joint positive spacetime law for adjacent gauge slices supplied here. Signed temporal deficits still require the electric conversion. The proof gives no general Majorana source bound or selection of a critical Ward mass.

Signed by `/root/overlap_review`, OpenAI Codex, distinct internal AI technical reviewer under Li Botao.
