# Independent AI technical review of the hierarchical terminal spectrum

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270) · Wilson–Majorana. [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305) · adjoint overlap. C14, C15 and C18.

Operator Li Botao. Author OpenAI Codex `/root`. Distinct internal AI technical reviewer OpenAI Codex `/root/overlap_review`. 12 December 2026. No external human refereeing or formal verification. No grade or status change.

**Verdict.** I accept (1)–(3), the direct compression estimate (17) in its stated mass ranges and the right singular projection bounds. I found no material defect. The two-sided bounds on transported spinors hold simultaneously at fixed terminal rank $r=12\cdot32^4$. The lower bound uses the massive operator and the upper bound uses the massless one. The improved mean in (3) uses the translation-invariant positive overlap vacuum.

## Immutable inputs

I checked [the reviewed commit](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/5d270c0db51042c63edb565d7ece876a98309219) against [its sole parent](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/e659ddde22728557566a1fc67766fb99e02210ac) with `git show -s` and `git diff --name-status`. The first two files alone were added. The scientific base is [e2c0e78b887cf0c8b8591b9bfafae6c57f13b829](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/e2c0e78b887cf0c8b8591b9bfafae6c57f13b829). I matched `git ls-tree` and `git hash-object` for these files relative to `n1/research/joint65_20261211/`.

| File | Git blob |
|---|---|
| `hierarchical_spectrum_dec12.md` | `b9089272c93ba33fa443b36bde824d34426362b8` |
| `check_hierarchical_spectrum_dec12.py` | `762f00c1ce65d0d0f03f39e58b0bff04b635567a` |
| `blocked_curl_dec12.md` | `8aea35b6e19e3a7a1830892d7bf315a8b90d18fb` |
| `wilson/inputs/04_exact_blocking.md` | `e002bf79664cbee709479407f7ae9a9728935fc1` |
| `../overlap_adjoint_20261205/uv20_exact_blocking.md` | `f1c9be16f985bef85869c7c86f04981537aa3ca4` |
| `../overlap_adjoint_20261205/terminal_row_spectrum.md` | `76f2709d4385e14f4827960f0127d8bf724b11d5` |
| `../overlap_adjoint_20261205/carry_loop_filling.md` | `5135c564f4680b6cb7ca59ad900b9872663da345` |
| `../overlap_adjoint_20261205/plaquette_low_mode_count.md` | `eabdc56e95619b72c8ac73711bea90fe9a2a365f` |
| `../overlap_adjoint_20261205/spectral_mass.md` | `a810a09999f758d7e4cd4db668409fff03e6bf27` |
| `../overlap_adjoint_20261205/terminal_spectral_probability.md` | `30c9097aafdba4f849a8025f04bd95fdcdf19177` |
| `thermal_mass_response_dec12.md` | `8ce6b397e8c87036f9fdb1c252c96a0a04980f4c` |
| `electric_thermal_law_dec12.md` | `8c04257a1db4009561a18ff25846855a63fec957` |
| `creutz_response_dec12.md` | `a9e8d13e15d12ecf0e5cbad2e574240345787795` |
| `mixed_stop_exclusion_dec12.md` | `be3290af8f3a57e7081111d2837e7074e270caee` |

The composed ternary paths give exactly $9^{-j}=b^{-2}$ per site, $b=3^j$, $N=32b$, $V=N^4$. Their adjoint matrices are orthogonal and spin independent. Hence $Q_b Q_b^*=1$ while the physical kernel mean retains the further factor $b^{-1/2}$. I used the two original measures at $\beta/\log N$ in a fixed compact positive interval, the compact Wilson mass interval $J\subset(-1,\infty)$ and the collared overlap interval $[0,1]$.

## Uniformity of (7)

At parent side $R$ the two outgoing length-$h$ rays, $h=R/3$, occur only on their respective paths to the final endpoints. The paths to the initial endpoints have already advanced by $h$ along the third axis before either selected direction can move. Thus (6) holds for every triple. For real coefficients $\xi_1,\xi_2$ and fine fillings $w_1,w_2$, the fine curl $B$ and its range projection $P$ give

$$
 \frac1R\|P(\xi_1w_1+\xi_2w_2)\|^2
 \ge \frac1{16R}\|\xi_1J_1+\xi_2J_2\|^2
 \ge \frac{\xi_1^2+\xi_2^2}{48}.
$$

This uses $B^*P=B^*$ and the Fourier bound $\|B\|^2\le16$. Multiplying a standard three-by-two Gaussian on the right by the covariance square root gives a uniformly positive expectation for the clipped squared least singular value $f$. A ball of radius $1/2$ about the first two unit columns suffices.

The growing paths require their own bounds. In each dyadic sweep of side $s$, monotonicity limits the source edges near a given face to $Cs$. With $Cs$ sweep positions and maximal displacement atom $Cs^{-4}$, the expected multiplicity has supremum at most $C/s^2$ and sum at most $CRs$. The terminal sorted filling has sum at most $CR^2$ and supremum at most $C/R^2$ after translation. The Euclidean norms sum to at most $C\sqrt R$. The contractions stay within distance $CR$ and use only unitarity and ordered connector cancellation. The $R$-spaced roots have bounded overlap. Linearization inside each retained box therefore bounds both stacked projected maps after division by $\sqrt R$.

With $\ell=\lfloor\beta^{1/12}\rfloor$ and $\eta=(1+\log\beta)/\ell$, the common-frame chart error per vector is $CR^{3/2}/\ell$. On the same retained list the open and periodic maps differ by rank at most $CV/\ell$ before precision correction. Coupling by common Gaussians costs at most $C|z|\sqrt{V_R V/\ell}$ in the centered exponent for $f/2$, where $V_R=V/R^4$ and $z$ is the marker. This fits $C(V_R z^2+V\eta)$. The cell fraction $32^{-4}$ stays fixed and $R^2\sqrt\eta\le\eta^{1/6}$ in (4). The union over at most $C32^4(1+\log\beta)\eta^{-1/2}$ tests preserves any requested exponent in (2) by increasing the individual constants. The event uses only the gauge field. The mixed-stop word count costs $C_qV\eta$ in log at each fixed polynomial exponent $q$. This argument needs no signed temporal Wilson expectation.

## All directions and localization

In each common parent frame the sum of the two squared adjoint differences has minimum eigenvalue four times the smaller squared singular value of the unscaled color columns. Indeed the matrix is four times the trace of their three-dimensional color Gram operator times the identity minus four times that operator. This Hermitian inequality holds on each complex spin component. Equation (7) therefore gives, per terminal cell $X$ and level, at least

$$
 \frac{4R}{\beta b^4}\frac{c_1 b^4}{R^4}(R/9)^3|u(X)|^2
 =\frac{4c_1}{729\beta}|u(X)|^2.
$$

The number of levels is $(\log\beta)/(72\log 3)+O(\log\log\beta)$ for $d$ the first ternary power at least $C_0\log\beta$. The 3-adic valuation of the interface coordinate identifies its level. Endpoint residues $0,d-1$ distinguish the two sides. The transverse interior residues separate different axes since $2(d/10+4)<d/3-1$ eventually. For the same axis one counts distinct neighborhood sites once.

The $20d$ mask has size at most $CVd^{-11}$ by the geometric sum of $d/R$ over (4). A small positive single-face tilt on this mask has Gaussian rank at most $3|\mathcal S|$, norm at most $1/2$ and log cost $C(|\mathcal S|+V\eta)$ including clipping and charts. This proves (9) by exponential Markov since $\eta d^{11}\to0$. Sorting inside a side-$d$ cell uses at most $Cd^2$ interchanges. Squaring and counting at most $Cd^4$ sites per cell gives $Cb^{-4}d^8 Vd^{-11}/\beta=C32^4/(\beta d^3)$ per squared terminal norm. This controls the deleted derivatives in (10).

The complementary spin projections at the two endpoints recover one full squared forward jump. Equality of projected norms after color transport gives the mass cross term $m$ times that jump. Thus the coefficient $1+m$ stays positive throughout $J$. The discarded norm is smaller than the retained lower bound by a factor at most $C(d^3\log\beta)^{-1/2}$.

For overlap the left polar factor $X=(H_0H_0^*)^{1/2}$ obeys $H_0+1=2XD+1-X$. The one-axis terms in $X^2-1$ cancel. In every remaining ordered product one direction is transverse. Interchanging shift differences alone preserves spin order and adds one plaquette commutator, with the seam signs cancelling. Its total squared cost uses (9) with bounded multiplicity. The transverse differences use (10) at the original or neighboring site. This proves (13). The Taylor disk lies in $\operatorname{Re}x\ge1/4$, the ratio is $98/99$ and $2\lfloor d/25\rfloor\le d/10$. Taking $C_0>50/\log(99/98)$ makes the polynomial remainder at most $\beta^{-2}$ eventually. Hence (11) passes to $D$ by $\|2X\|\le14$, then to $D_m$ by $D_m^*D_m=m^2+(1-m^2)D^*D$. No low-mode inversion enters.

## Intermediate links and the dense mean

For (14), the actual composition $Q_b^*=Q_R^*(Q_{b/R}^{(R)})^*$ splits a crossing discrepancy at the neighboring root. The two error paths reach the same site on the periodic lift with identical spin sign. Their lengths are at most $5R$. The local strip bound costs $CR$ times the nearby energy. The normalized column trace contributes $12b^{-4}/r=1/V$. Counting $CR^4$ edges per cell and bounded overlap gives $CR^5 E/V$. For the remaining coarse discrepancy the squared multiplicity is $R^3(R^{-2})^2=R^{-1}$. Squaring the sum gives the stated $2/R$.

At ternary parent side $s$ in the intermediate grid the two bounds are $C/s$ and $Cs^4 E_R/V_R$. Their geometric sums split at $(V_R/E_R)^{1/5}$, with zero internal cost when $E_R=0$. Terminal boundaries add $CR/b$. Taking the largest ternary $R\le\eta^{-1/4}$ uses only the bounded upper tail on all six orientations at $R^2\sqrt\eta\le1$. It gives (15). The one-direction Wilson identity and the spectral estimate on chiral columns with $|H|\ge1/\sqrt2$ give the operator bound at fixed $r$.

For (16) all fine translates are included. Each face is used at most $R^2$ times in the squared chord bound with prefactor $R^2$. The tilt $c/R^4$ therefore leaves at least three quarters of the bad-box action for small $c$. On good charts the scaled chord error $CR^2/\ell$ costs $CV/\ell^2$ after squaring and tilting. The periodic trace $CVR$ follows by separating four sides and averaging the inverse Laplacian in three transverse dimensions. The open correction costs $CVR^4/\ell$ by rank. After tilting, the quadratic norm is at most $Cc$ and the trace at most $CVc(R^{-3}+\ell^{-1})$. The resulting log determinant and pressure comparison prove (16).

Translation invariance and positivity now give $\beta\mathbb E_m E_\square\le C(R^4\eta+R)\le CR$ for $R\le\eta^{-1/3}$. The sorted filling on the intermediate grid costs $Cs^4R/\beta$ per marked edge including repetitions. The marked fraction is at most $C/s$, giving the crossover $(\beta/R)^{1/4}$. The two optimized upper bounds use

$$
 \begin{aligned}
 R\le\beta^{1/48}&:\quad R^5/\beta\le\beta^{-43/48}\le(\eta/\beta)^{1/5},\\
 R\le\beta^{1/36}&:\quad R^5/\beta\le\beta^{-31/36}\le(\eta/\beta)^{1/4}.
 \end{aligned}
$$

The largest ternary choices lose only fixed factors. The dense argument uses the vacuum only. The anchored zero-mass overlap top law obtains the exceptional estimate by the clipped comparison and its lower normalization. Wilson uses absolute exceptional integrals in the original signed vacuum units.

## Compression and finite replay

For Wilson the real part of the direct compression at mass zero is half the compressed squared gradient, bounded below by (8). This yields (17) for $m\ge-M/\beta$ in $J$ with fixed $M$. On overlap $\operatorname{Re}D=D^*D$ gives (17) throughout $[0,1]$. For the right singular projection $\Pi_t$ one uses $D_m^*D_m\le t^2\Pi_t+C_J^2(1-\Pi_t)$ and $t^2(1-\Pi_t)\le D_m^*D_m$. The inverse in (17) acts on $Q_bD_mQ_b^*$. The Schur operator in the terminal probability criterion includes the complementary space. Its uniform gap probability, physical source normalization and the critical Wilson trajectory remain open.

I ran `python3 -I -B check_hierarchical_spectrum_dec12.py`. All 22,369 assertions passed. Independent `python3 -I -B -` checks with noncommuting signed permutation transports tested 9,072 fine crossings, including 756 temporal wraps, on a period-54 fixture with $b=27$ and $R=3,9$. All 24 coarse edges had the exact squared multiplicity $1/R$ after scaling. For $d=81,243,729,2187$ I checked 366,876 transverse residue and offset pairs, 2,160 separation pairs and 48 interface planes. These finite tests check identities and do not certify the uniform estimates.

Signed by `/root/overlap_review`, OpenAI Codex, distinct internal AI technical reviewer under Li Botao.
