# Independent AI technical review of saturation on prescribed terminal fibers

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305) · adjoint overlap · C14 and C18.

Human operator Li Botao. Derivation by OpenAI Codex GPT-6 `/root`. Distinct internal AI technical reviewer OpenAI Codex GPT-6 `/root/overlap_review`. 12 December 2026. No external human refereeing, formal verification or grade change.

**Verdict.** I accept (1)–(9) and the translated tests on the stated thermal family, uniformly in fundamental terminal products, both signs and every stated integer sector. In (4) finitely many qualifying real rays may share one parameter. A construction producing such sewn rays needs a separate proof. The pressure error still permits divergent unscaled ratios.

## Immutable inputs

[Submission](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/8e4687ae6dbbbb92b2d4be48399fc76abe91408e) `8e4687ae6dbbbb92b2d4be48399fc76abe91408e` has sole [parent](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/c7b12449a2d2d4cad2023a8558df6e7e2f7dd70e) `c7b12449a2d2d4cad2023a8558df6e7e2f7dd70e`. The first two files below are its only additions. Every other listed file agrees with [input main](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/d4db7eb9c758fc6c814b2522f24332a9de3128c5) `d4db7eb9c758fc6c814b2522f24332a9de3128c5`. I compared `git ls-tree` with `git hash-object` relative to `n1/research/joint65_20261211/`. I take the cited continuum and lattice index theorems, Dirac unique continuation and previous pressure and bounded-test theorems as inputs.

| File | Git blob |
|---|---|
| `overlap_saturation_dec12.md` | `18644d0a58b77a88735fb0717ff143724e6e7bf5` |
| `check_overlap_saturation_dec12.py` | `64661311ab0c184837fe844ba06cabb624f763b6` |
| `fan_rectangles_dec12.md` | `9e8efbf63f58b728916bc1caad30dffbe8054780` |
| `long_strip_dec12.md` | `7411edf29001ac00b3cb33d19dc6acf319ec6ba5` |
| `overlap_full_pressure_dec12.md` | `8bc165e0bf9b4ba6b79d799f3881e03383acb758` |
| `overlap_physical_tails_dec12.md` | `92039632f5cde84b7544a7acff655c59e5091c05` |
| `transported_resolvent_dec12.md` | `29b4b06c515540e9473371e487e814a2859debd6` |
| `electric_thermal_law_dec12.md` | `8c04257a1db4009561a18ff25846855a63fec957` |
| `creutz_response_dec12.md` | `a9e8d13e15d12ecf0e5cbad2e574240345787795` |
| `../overlap_adjoint_20261205/gauge_weight.md` | `b48862a87ad76d1e70707bb647f582671a73238f` |
| `../overlap_adjoint_20261205/measure_and_chiral.md` | `1fd51842e3580d4434ec28a75565c891257b1d13` |
| `../overlap_adjoint_20261205/conditional_charged_pressure.md` | `754be84beb49232604a47af6bb50bc3ee74e942b` |
| `../overlap_adjoint_20261205/charged_fiber_square_root_pressure.md` | `702313a178ef6299df22d8b8892e1bbefe774394` |
| `../overlap_adjoint_20261205/prescribed_terminal_fibers.md` | `718d246e8b1b3efb296092be155404560c2f35f7` |
| `../overlap_adjoint_20261205/full_chiral_saturation.md` | `8a588c150559a6fea12a66a8c7740a39c4cb06f9` |
| `../overlap_adjoint_20261205/chiral_terminal_zero_modes.md` | `dcb21fd9ecf04cd64ead9cc02f959d619a81972f` |
| `../overlap_adjoint_20261205/terminal_chiral_strength_and_index.md` | `fd1a1bf6106bc8a4d4a3db9e99b877132464ee90` |
| `../overlap_adjoint_20261205/terminal_normalization_equivalence.md` | `ef6705e3d242dbf45e254e813260a56b1f1575b1` |
| `../overlap_adjoint_20261205/plaquette_low_mode_count.md` | `eabdc56e95619b72c8ac73711bea90fe9a2a365f` |
| `../overlap_adjoint_20261205/smooth_thermal_singular_values.md` | `154a1450f519a8c53060da8484afc4ce9901749d` |
| `../overlap_adjoint_20261205/thermal_charge_one.md` | `0fe92b78b7991192b601a93c7a769c1a06405871` |
| `../overlap_adjoint_20261205/charge_four_terminal_detection.md` | `226c2a30984370b8a5f80438bb9a01cbb4ee9513` |
| `../overlap_adjoint_20261205/uv20_exact_blocking.md` | `f1c9be16f985bef85869c7c86f04981537aa3ca4` |
| `../overlap_adjoint_20261205/smooth_index_bridge.md` | `c8f58df9632f992f9c1404a3302be2ca14ce7ca6` |

## Seed and normalization

With $r=12\cdot32^4$ terminal complex coordinates, injectivity on the full kernel forces each chiral dimension to be at most $r/2$. Thus $|\nu|=4|k|\le r/2$. The smooth construction at charge $k$ needs $2|k|$ quaternionic readings out of $3\cdot32^4$, including equality. Disjoint clutches retain a flat thermal cylinder, and the small unwanted curvature preserves Weyl coercivity. Unique continuation on each flat test subcube removes one residual quaternionic dimension per successful reading. The independent rotation construction has mean the specified matrix and squared Hilbert–Schmidt error bounded by $C_E L^{-4}$ at the auxiliary period $L$. Fix the successful rotations first.

Each final auxiliary edge on a prescribed straight line leaves its cell and is absent from the within-cell auxiliary paths. Relative logarithms have norm at most $\pi$ even at the negative central element. At fixed auxiliary grid and longitudinal tube length $\tau$, the $L^4$ perturbation is bounded by $C_L(\delta/\tau)^{3/4}$ for transverse radius $\delta$. The lower averaging paths hit only a fraction bounded by $4(2\tau L+C L/N)$. Taking $\tau$ small before $\delta/\tau$ preserves the spectral projection and reading margins. The finite closed logarithm balls give a compact smooth family. In common site frames the operator difference after multiplying by $N$ costs $C\|A_N-A\|_\infty$ for connections converging to $A$. This transfers the fixed-connection spectral result and the next gap uniformly. The vacuum starts from the thermal gap. With next gap $c_r/N$, the plaquette count $C_r(1+Vh^4)$ reduces on positive modes to $C'_r Vh^4$ by splitting at that gap.

For $|k|=1$ the specified two quaternionic color lines give four ordered Weyl rows. The two charge entries have product one. Their excess is $b^{-2}B(W)$ before vacuum normalization and $b^{-2}B(W)/Z_{B,0}(W)$ after it. The comparison with the strength $x_b=2/(b+1)$ costs $1\le b^2 x_b^2\le4$.

## Complementary minors and common parameter

Replacing the last $j$ singular values of $1+Y$ by one changes $Y$ by rank at most $j$ and trace norm at most $3j$. The new matrix $\widetilde Y$ has norm at most five. Telescoping powers in $\mathcal T$ costs at most $3j(1+5+25)$. Also
$$
 \|\widetilde Y\|_4^4\le 8\|Y\|_4^4+648j .
$$
The regularized determinant estimate therefore gives (3), with a retained zero automatic. No normality enters.

At $q=4|k|$ exact zeros, the contact-subtracted coefficient of degree $q/2$ deletes at most $q$ matching rows and columns. For a deletion of $j$ coordinates the square of the Pfaffian modulus is at most
$$
 \|\wedge^{n-j}(1+Y_0)\|\,|\det B_*|\,d^{-j},\qquad n=12V.
$$
This uses unitary charge and chirality factors and the seed lift $B_*$ at $d=C_1\beta^{-1/4}$. In the continuation, inverse hops and ordinary transposes preserve holomorphy. The $4b$ path bound and polynomial term count cost at most $C_r(bd+\log V)$ in log. The detected volume at zero is at least $c_r^q$ for a fixed least singular bound $c_r$, and the positive lift loss is at most $CVd^4/4$ by integrating the count. The lifted kernel factors in the denominator help. These give both sides of (5).

The disk argument costs at most $CH$ zeros, each costing $C+6\log\beta$ on the interval $I$. With $s=\beta^{-2}$ the shifted trace costs $CVs/d$. The transported resolvent lower bound and $\log|f|\le H$ give a nonnegative upper bound for twice the positive log loss. For any fixed finite collection of such rays the mean of the sum of these losses is at most the sum of their individual bounds. This suffices for common-parameter selection, including after integrating the nonnegative losses against a common finite reference law. A lower bound on the mean of each density alone would not give this conclusion.

## Haar and pressure

Solve the last edge by $P^{-1}W$ for the ordered prefix $P$. Holding the other links fixed gives Haar translation with unit Jacobian. All its vertices are reserved. The free prefix exponents are at most $N^{-4}$, so both solved directions differ from their seeds by at most $C N^{-3}$ on the disk. Site frames depend on the input and stay fixed along a ray. At terminal roots they are identity, fixing the output frames of the prescribed rows.

The aligned scale divides $b$ with even box count. The reserved volume is at most $C_r(NL^3+N^3L)$ including the optional layers. The ordinary good-set and bin estimates, conditional Haar balls, and this volume give log cost at most $C_r V\varepsilon_\beta$. Half coupling makes the excluded energy contribution exponentially small by choosing $A$ large. In ordinary interiors the total displacement has two-input Lipschitz bound $C_rRL(N^{-1}+\beta^{-6})$ even across different components. The same bound in translated tangent bases gives the log Jacobian cost after multiplication by $C V$. The other diagonal blocks have Haar factor $z[\sin(z|X_e|)/\sin |X_e|]^2$. Interior dependence of crossings is below the diagonal. All wraps cross boxes, and restored roots are reserved. The exceptional face cost $C_r(1+\beta)(N^3+NL^3+N^3L)$ is bounded by $C_r V/\beta$ eventually. This justifies (6)–(8), change of variables at each fixed parameter, and Jensen on the common reference set.

## Marked upper bounds

After the fermion estimate, the combined crossing factors are at most one for large $\beta$ even with the doubled all-face mark. Removing them eliminates every solved edge. A largest marked boundary bin, $16$ reflected boxes and the even $2L$ torus give the pure transfer bound. The concavity exponent $8C\varepsilon_\beta$ is eventually at most one. Each probability uses its own denominator.

For actual kernel dimension $q'$ on a positive top, remove the full detection volume. The remaining compression acts on $r-q'$ complex coordinates. For each of the first $r-q'$ positive singular values $\lambda_i$,
$$
 \lambda_i^{1/2}(1+x_b^2/\lambda_i^2)^{1/4}
   =(\lambda_i^2+x_b^2)^{1/4}\le 2^{1/4}\max(\lambda_i,u)^{1/2}.
$$
The factor $x_b^{q'/2}$ is at most $u^{q'/2}$. This accounts for the first $r/2$ skew pairs even with accidental mixed kernels. The remaining pairs are clipped exactly by the loss in (2). The chiral case removes precisely $2|k|$ pairs. Truncation on null loci followed by monotone convergence gives the added volume loss. Every pair through $1/N$ left after the deletion costs at least $\log(N/\beta)$, giving (9).

Subdividing each terminal cell with side lengths in $[\ell,2\ell]$ keeps all solved edges crossing. Dropping the affected tests costs $C|s|V/\ell$. The pure estimate and Cauchy–Schwarz with the doubled density mark give the stated error by taking both signs of $s=\sqrt{(1+\log\beta)/\ell}$. Integrating the face tail to $2\beta$ gives bounded $p$th moments for $1<p<2$. Truncation then controls products of total degree below four. This uses one independent uniform translation of the pattern. Uniform pointwise fiber estimates pass to normalized Haar restriction on any positive-volume terminal set.

## Finite attacks

The pinned checker passed **68,605** exact assertions. Independent rational fixtures passed **5,683** additional assertions.

* **404** used two distinct complex Householder factors, nonnormal spectra including zeros and every coordinate minor in dimension four. The replacement determinants, ranks and three trace terms obeyed the bounds.
* **1,083** used exact Pfaffian recursion and interpolation on four spin blocks, both chiralities, mixed accidental zeros, hidden directions and three coisometric compressions. The nontrivial two-row color matrix had rows $(1,2,4,10)/11$ and $(-2,1,-10,4)/11$. The contact coefficients, ordered excess, top lower bound and joint volume and clipping inequalities held.
* **4,196** used quaternion first derivatives on a periodic $4$ by $4$ square with two reserved and two moving-frame boxes. One four-link product was fixed at central and noncentral targets. All $93$ independent tangent directions preserved the ordered product after solving. At $z=1023/1024$ and $4095/4096$ the full free Jacobian equaled the ordinary $24$-dimensional block determinant times $z^{69}$, with nonzero lower off-diagonal block. Reversing the solved order failed for the noncentral target.

These fixtures test finite algebra and the moving-frame derivative. They supply no large-volume estimates independently of the proof.

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI technical reviewer, 12 December 2026.
