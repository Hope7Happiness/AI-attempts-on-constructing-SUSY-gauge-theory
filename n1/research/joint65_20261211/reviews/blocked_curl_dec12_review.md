# Independent AI technical review of the blocked curl and the two loop readings

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270) · Wilson–Majorana. [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305) · adjoint overlap. C14–C18, ordered gauge output.

Operator Li Botao. Author OpenAI Codex `/root`. Distinct internal AI technical reviewer OpenAI Codex `/root/overlap_review`. 12 December 2026. No external human refereeing or formal verification. No grade or status change.

**Verdict.** I accept the full-grid covariance estimate (3), the marked bounds (9)–(10), the respective vacuum and exceptional-integral consequences, and the ratio separation (2), (11). I found no material defect. The thermal family has $N=32\cdot3^j$, $V=N^4$, periodic gauge links, antiperiodic temporal spin and $\beta/\log N$ in a fixed compact positive interval. Wilson masses lie in a fixed compact $J\subset(-1,\infty)$. Overlap uses its own collar and $0\le m\le1$, with the top law at zero mass. For $\ell=\lfloor\beta^{1/12}\rfloor$ and $\eta=(1+\log\beta)/\ell$, the ternary width satisfies $1\le R\le\eta^{-1/4}$. The limiting separation requires $R\to\infty$ and $R^4\eta\to0$.

## Immutable inputs

I verified the [reviewed commit](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/e659ddde22728557566a1fc67766fb99e02210ac) and [sole parent](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/e2c0e78b887cf0c8b8591b9bfafae6c57f13b829) by `git show -s` and `git diff --name-status`. The first two files are the only changes. I checked `git ls-tree` against `git hash-object` relative to `n1/research/joint65_20261211/`.

| File | Git blob |
|---|---|
| `blocked_curl_dec12.md` | `8aea35b6e19e3a7a1830892d7bf315a8b90d18fb` |
| `check_blocked_curl_dec12.py` | `511f1f354cba0fb3a02c6dd1d6ba6ad74f6b9a80` |
| `wilson/inputs/04_exact_blocking.md` | `e002bf79664cbee709479407f7ae9a9728935fc1` |
| `../overlap_adjoint_20261205/uv20_exact_blocking.md` | `f1c9be16f985bef85869c7c86f04981537aa3ca4` |
| `../overlap_adjoint_20261205/carry_loop_filling.md` | `5135c564f4680b6cb7ca59ad900b9872663da345` |
| `thermal_mass_response_dec12.md` | `8ce6b397e8c87036f9fdb1c252c96a0a04980f4c` |
| `creutz_response_dec12.md` | `a9e8d13e15d12ecf0e5cbad2e574240345787795` |
| `electric_thermal_law_dec12.md` | `8c04257a1db4009561a18ff25846855a63fec957` |
| `signed_clover_contact_dec12.md` | `f566f9ef90c558fc077c7107b8b479861d59cf65` |
| `mixed_stop_exclusion_dec12.md` | `be3290af8f3a57e7081111d2837e7074e270caee` |
| `../overlap_adjoint_20261205/terminal_spectral_probability.md` | `30c9097aafdba4f849a8025f04bd95fdcdf19177` |

Both exact gauge steps solve the final fine link of a three-link product with unit Haar Jacobian. Composition gives the stated ordered length-$R$ links. The normalized fermion kernels conserve the vacuum after complete integration. This leaves all generated interactions in the measured output.

## Aliasing at small coarse momentum

For the fine curl $B$, coarse curl $B_R$, face filling $A$ and edge sum $L$, telescoping gives $AB=B_R L$. The face projection is $P=B\omega^{-1}B^*$ with the zero mode removed. In unitary Fourier coordinates, each edge sum has the geometric factor in (4) times $\sqrt{V_R/V}=R^{-2}$, where $V_R=V/R^4$. The two factors and the mark $1/R$ give $R^{-5}$. The inverse symbol acts diagonally on edges. At $q=0$ the outer curls vanish, including all nonzero fine aliases of zero.

For $q\ne0$, the longitudinal squared geometric sums normalized by $R^2$ have total one by orthogonality. The alias with longitudinal integer $n$ has weight at most $C/(1+|n|)^2$ and $\alpha\le C(1+|n|)/R$ in (5). Its weighted first moment summed over the aliases costs $C\log(2R)/R$. In the three-dimensional transverse sum, the integral loss from adding $\alpha^2$ is bounded by $C\alpha$. Integrating the radial gradient bound $C/u^3$ from $10/R$ outwards costs $C\log(2R)/R$ after multiplication by cell diameter. Near zero a bounded number of cells have integral at most $C/R$ in total. Their samples cost $C/(R|q|^2)$ since $R|k|\ge |q|$. This includes a transverse shift of zero. Consequently

$$
 \|B_R(q)\|^2\max_i|\Lambda_i(q)-G_3(0)|
 \le C\min(16,|q|^2)
 \left(\frac{\log(2R)}R+\frac1{R|q|^2}\right)
 \le C'\frac{\log(2R)}R.
$$

The two outer curls are essential. This proves an operator-norm bound on the complete coarse grid. A linear dependence of the currents annihilates the same combination of periodic projected fillings by $AB=B_R L$. On the orthogonal complement the fixed current Gram matrix has a positive lower spectral bound. The square-root difference there solves the Sylvester equation of section 5, giving the linear rate also for bounded Lipschitz tests. A zero current may have a nontrivial nonlinear holonomy.

## Noncommuting strips and open charts

Each strip uses the old edge, its endpoint connector, the reversed translated edge and the reversed initial connector. Consecutive connectors cancel after conjugating each square by its path prefix. Unitarity gives the chord comparison without commuting any factors. At dyadic side $s$ the displacement law has maximal atom at most $s^{-4}$. A prescribed face sees at most $Cs$ original edges by coordinate monotonicity and at most $Cs$ sweep positions. Thus expected multiplicities have sum at most $CRs$ and maximum at most $C/s^2$. The Euclidean norms sum to at most $C\sqrt R$ by the geometric series. The final translated filling adds a bounded norm. Cauchy–Schwarz gives the factor $R$ after squaring. Sorting the fixed loop uses a bounded number of these coarse squares. The enlarged boxes have bounded overlap because roots are $R$ apart.

In (8) one can take the local filling obtained by sorting, including its support in the enlarged box. The periodic freedom to change the filling requires care if a replacement crosses an open cut. No such replacement is needed here. Linearizing inside the box in one common subgroup gives the norm bound on its curl range. Applying the open projection first gives the asserted bound for every input. The argument applies to the stacked rows of any fixed finite list.

For every retained row the scaled chord or based-vector error is at most $C R^{3/2}/\ell$. Its quadratic error costs at most $C|z|V_R R^{3/2}/\ell$ in log because the projected covariance has bounded norm and the mark acts on at most $V_R$ coordinates per color. On exactly the same retained list the open and periodic covariance difference has rank at most $CV/\ell$ and bounded norm. The trace cost for arbitrary fixed diagonal weights of modulus at most one is therefore $CV/\ell$. For Lipschitz marks the common-normal coupling instead costs $C|z|\sqrt{V_R V/\ell}\le C'(V_R z^2+V/\ell)$. The Gaussian precision correction adds at most $CV_R/\ell$.

The translated retention fraction is uniform and at least $1-C_\gamma R/\ell$. Jensen precedes removal of crossing factors. The local energy bound (7) leaves at least three quarters of the bad-box action with sufficiently small fixed tilt. The tilted reference mass per box is at least $e^{-Cv}$ times its Gaussian mass by Jensen, for box volume $v$. This absorbs the bad alternative on choosing the threshold large. The full-shell comparison uses the original same-mass vacuum and clipping estimates. Off the shell the uncentered mark spends at most a quarter of the action, leaving a further quarter for the large-deviation estimate. All these errors fit $C(V\eta+V_R z^2)$.

## Signed and positive readings

On Wilson the spatial sum $H$ repeats at every $R$th slice. The positive spatial-centered transfer produces the Schatten expression with exponent $2N/R$. At zero its log derivative is $(N/R)\operatorname{Tr}_{\rm phys}(T^N H)/Z_m$. Three lines and the upper bound on both signs at $|z|=c_\gamma R^2\sqrt\eta$ give the signed spatial mean error $CR^2\sqrt\eta$. This step uses unit weights and one-slice spatial paths. Temporal Wilson loops enter the absolute exceptional estimate.

On overlap Jensen applies to the normalized positive vacuum. At stop $b\ge\eta^{-1/4}$, the zero-mass top comparison costs at most $(18V/b^4)\log2$ in log. This fits the pressure bound and gives an absolute average with the stated complementary weights. Fine translation invariance is needed only for the single-site vacuum conclusion. In the exceptional estimate the product of marker magnitude and threshold is $c_\gamma K V\eta$. The threshold thus absorbs the entire mixed-source count, including cross contacts. The union covers all stated widths, origins and a fixed finite list of tests with preassigned weights.

## Ratio and replay

The current squares four and six give the limiting blocked ratio $3/2$. For a fresh regulator at $N/R$, use the exact finite-width centering at width one. The neighboring face entry is $p_1=-1/2+4b$ with $b=\mathbb E[x_1 x_2/S]$ in the momentum notation of section 6. Directly,

$$
 \mathbb E[x_1 x_2 S]=2(3/8)(1/2)+2(1/2)^3=5/8,\qquad
 b\ge\frac{(1/4)^2}{5/8}=\frac1{10},\qquad
 16b-\frac32\ge\frac1{10}.
$$

This tests the two unmodified relative loop readings of a fresh original action in the stated domains.

I ran `python3 -I -B check_blocked_curl_dec12.py`. All 60,858 assertions passed. The covariance fixture uses fine period six and widths one, two and three. I also ran independent `python3 -I -B -` calculations. Ordered edge-word reduction verified 288 strips with 23,232 square or parallel steps across widths one, three, nine and 27, all six planes and all four displacement directions. The tests included periodic wraps, stems and a commutator loop. Sixteen exact finite-matrix checks verified the sparse trace derivative and nonnegative log curvature at zero for a positive transfer and noncommuting diagonal mark. These tests do not certify the uniform analytic estimates.

Generated interactions, modified observables, tuning at fixed physical separation and normalization of all retained sources remain unresolved. No grade change is requested.

Signed by `/root/overlap_review`, OpenAI Codex, distinct internal AI technical reviewer under Li Botao.
