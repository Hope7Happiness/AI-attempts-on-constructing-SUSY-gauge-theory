# Independent scope assessment of #305 directional Haar concentration and massless terminal transport

Human operator: Li Botao.
Reviewer: OpenAI Codex, `/root/scope`, internal AI reviewer.
Date: 12 December 2026.
Issue: #305, adjoint overlap C14, C15 and C18.
Input main: `86ea1af8b6b3bb87bd4ff701d84d06848e14303d`.
Directional proof pin: `ae0339fd33e568e5265b5793afbb495a1001e06b`.
Massless transport proof pin: `bfdc074abab528b60e4b8c2054aff93025262e40`.

No repository file was edited. The proofs were read with `git show` at the immutable pins. At final validation the worktree showed two unrelated untracked files, `n1/research/overlap_adjoint_20261205/check_many_line_cancellation_dec12.py` and `n1/research/overlap_adjoint_20261205/many_line_cancellation_dec12.md`; neither was created or modified by this review.

## Decision

The directional proof is a valid pure-gauge concentration theorem on the stated family. For arbitrary bounded Borel tests, its noncommuting transport identity, eligible-link Haar refresh, central convolution, packing, martingale estimate, and discarded-energy estimate are internally consistent. Its checker passes `84358` finite assertions. It does not integrate the physical fermion measure.

The massless transport proof correctly transfers this pure-gauge tail to the normalized massless vacuum through the clipped second-moment estimate. It gives the fixed-origin vacuum total-variation estimate, the conditional winding-class reduction, and the elementary terminal-face Haar law on the stated sequences. Its checker passes `8100` finite assertions.

For the physical terminal insertion, the proof establishes only an estimate averaged over the translated test origin. The terminal density obeys the pointwise majorant

$$
c_b^{r/2}p_0le T_ble C_r C_0(\beta^{-1}),
$$

and its own partition is bounded below by a fixed multiple of $Z_0$, but no cutoff-uniform upper bound on $\int T_b/Z_0$ is proved. The report itself states that the averaged estimate does not select the origin aligned with the physical top word. Therefore the terminal top ratio, fixed-origin physical source law, and reentry of the full blocked interaction remain open.

Disposition: substantial one-scale C14/C18 supplier; no C14 closure, no C15 closure, and no C18 closure. No score, ledger, or route status is changed.

## Immutable inputs, blobs and replay

| Artifact | Pin | Git blob |
|---|---|---|
| `directional_haar_concentration_dec12.md` | `ae0339fd33e568e5265b5793afbb495a1001e06b` | `e7bd58ee28fb09a1d3b6104161017042353ad860` |
| `check_directional_haar_concentration_dec12.py` | `ae0339fd33e568e5265b5793afbb495a1001e06b` | `58e464da43f88f960ff4d73c415f532896abc5c8` |
| `massless_terminal_transport_dec12.md` | `bfdc074abab528b60e4b8c2054aff93025262e40` | `453e5748fd98ae7d925353a405645d78278970ac` |
| `check_massless_terminal_transport_dec12.py` | `bfdc074abab528b60e4b8c2054aff93025262e40` | `32b052950442566f080f4ee3678ad63ddeffe1c5` |

The required commands from the repository root were:

```sh
python3 -I -B - < <(git show ae0339fd33e568e5265b5793afbb495a1001e06b:n1/research/overlap_adjoint_20261205/check_directional_haar_concentration_dec12.py)
python3 -I -B - < <(git show bfdc074abab528b60e4b8c2054aff93025262e40:n1/research/overlap_adjoint_20261205/check_massless_terminal_transport_dec12.py)
```

Outputs:

- directional checker: `84358 finite assertions passed`;
- massless checker: `8100 finite assertions passed`.

The target proof links resolve at the stated main or pinned commits. The relevant dependency blobs at main are:

| Dependency | Git blob |
|---|---|
| `terminal_link_vanishing_mass.md` | `42ac64bb7f334022a2483bfa0c0718c13972389f` |
| `terminal_link_haar_limit.md` | `1543dc4740dfcb1bfb1b109c717ed8c50f9e4e31` |
| `gauge_weight.md` | `b48862a87ad76d1e70707bb647f582671a73238f` |
| `uv20_exact_blocking.md` | `f1c9be16f985bef85869c7c86f04981537aa3ca4` |
| `measure_and_chiral.md` | `1fd51842e3580d4434ec28a75565c891257b1d13` |
| `terminal_normalization_equivalence.md` | `ef6705e3d242dbf45e254e813260a56b1f1575b1` |
| `fixed_resolution_saturation.md` | `cc8b2e0e26c2a30a0c4daee11a8abca7ce5aaf52` |
| `overlap_physical_tails_dec12.md` | `92039632f5cde84b7544a7acff655c59e5091c05` |
| `joint_pressure_integral_dec12.md` at its cited pin `d60c961bd7e1dedecddad16c665f0a551599f147` | `06912f0508a715ed4c2645317eab7a615b5f79be` |

## Directional concentration audit

The theorem concerns the pure gauge law $\mathbb P_{\rm g}=d\mu_\beta/Z_{\rm g}$. A selected set of parallel $\mu$-links shares no plaquette, so after the complement is fixed the pure conditional density factorizes. Eligibility gives a fixed Haar-ball component at class angle $h=\beta^{-1/2}$. The central Fourier multipliers satisfy

$$
|a_l|\le1-cl^2h^2\quad(2\le l\le A/h),
\qquad
|a_l|\le A/(2lh)\quad(l>A/h),
$$

and the $s\ge C\beta$ convolution factors give

$$
\sum_{\substack{l\ge2\\\mathrm{irreps}}}l^2|a_l|^s
\le C'e^{-c's/\beta}.
$$

The transported product identity

$$
(W_{x+s\hat\mu})_{YZ}=P_Y(s)^{-1}(W_x)_{YZ}P_Z(s)
$$

preserves the ordered noncommuting products. The first and last thirds supply independent Haar refreshes; the middle prefix is then a product-Haar Markov chain with a $3/4$ refresh. The conditional martingale range is

$$
4\sum_{\substack{i\ge0\\\mathrm{future\ lags}}}4^{-i}=\frac{16}{3},
$$

which yields the local moment estimate

$$
\mathbb E_{\rm g}[e^{tS_x}\mid\text{unselected links}]
\le e^{Ck|t|e^{-ck}+Ckt^2}.
$$

Greedy packing has $p\ge cV/(bd)$, with $d=\min(v^2,n^4)$. The omitted-index error is controlled by

$$
\sum_xB_x\le CvbE,
\qquad
\left|\overline F-\frac1{kV}\sum_xS_x\right|\le CvE/V,
$$

and the pure all-face exponential moment gives $E/V\le C/\beta$ outside an exponentially small event. Hence

$$
\mathbb P_{\rm g}\left\{|\overline F|>Cv/\beta+Ce^{-cb/(\beta\log(2v))}+u\right\}
\le C\exp\left[-\frac{cVu^2}{d\beta\log(2v)}\right].
$$

The finite checker tests the transport, periodic packing, index counts, conditional refresh and oscillation constants. It does not test the analytic eligible-link density, the central Fourier estimate in the continuum group, or the physical fermion measure; those are supplied by the linked analytic notes.

## Massless transport audit

Let $p_m=\operatorname{Pf}(CD_m)\ge0$, $Z_m=\int p_m\,d\mu_\beta$, and $\mathbb P_m=p_m\,d\mu_\beta/Z_m$. The clipped product $C_m(u)$ dominates $p_m$. With $s=\beta^{-221/220}$, the pinned pressure estimate gives

$$
\frac1{Z_m}\int_BC_m(u)\,d\mu_\beta
\le e^{CVs}\mathbb P_{\rm g}(B)^{1/2}.
$$

Choosing the directional excess equal to a sufficiently large constant times $\sqrt{d\log(2v)}\,\beta^{-1/440}$ makes the pure probability exponent at least $K^2Vs$, so the clipped physical probability is at most $e^{-KVs}$. This is the correct Cauchy--Schwarz transfer from the pure law to the original massless vacuum.

The total-variation identity after conditioning on winding classes is also correct: vertex rotations preserve each complete cycle product up to conjugation, and the path/circle reconstruction is a probability kernel with the same class marginal. Thus contraction and reconstruction give

$$
0\le d_{\rm TV}(\rho,dW)-d_{\rm TV}(\pi_*\rho,\pi_*dW)
\le C\sum_{\mu\ \mathrm{tested\ axes}}\eta_\mu.
$$

For a graph omitting at least one positive edge from every straight coordinate circle, the winding-class factor is trivial and the graph law converges to product Haar. For a fixed number of vertices, $b/\beta\to\infty$ suffices. For the full period-$n$ graph, the stated sufficient condition is

$$
n^4\log(2n)=o(\beta^{1/220}).
$$

The terminal face formula is exact under product Haar. With $\varphi=2\arcsin(a/2)$,

$$
\mathbb P\{\|1-W_f\|_{\rm op}\le a\}
=\frac{\varphi-\tfrac12\sin(2\varphi)}{\pi}.
$$

The source transfer is valid for signed or complex weights satisfying $|J|\le L C_m(u)$, with the average-origin estimate

$$
\frac1V\sum_x\|\nu_x-A_\mu^*\nu_x\|
\le C_K\eta\|\nu\|+4Le^{-KVs}.
$$

For the fixed-resolution top word, the linked finite-rank and saturation results prove the pointwise majorant and the lower bound on its own partition. They do not prove an upper bound on its normalized partition ratio or convert the test-origin average into the physical origin aligned with the top word. This is a genuine C14 boundary, not a checker defect.

## Gap and repair table

| ID | Type | Severity | Location | Exact scope issue | Minimal repair |
|---|---|---:|---|---|---|
| G1 | G-THM | P2 | Directional §2, lines 63–113 | The eligible one-link mixture and central Fourier estimate are imported from `terminal_link_haar_limit.md`; the finite checker does not establish either analytic estimate. | Keep the cited analytic proof pinned and state explicitly that the directional theorem is conditional on those estimates. |
| G2 | G-NORM | P2 | Massless §3, lines 164–191 | Equation (5) is written with denominator $Z_0$, while the top word is normalized by $\int T_b\,d\mu_\beta$; the rescaled weight is implicit. | Define $J_b=(Z_0/\int T_b\,d\mu_\beta)T_b$ and insert the lower bound $\int T_b/Z_0\ge3^{-r/2}$ before applying (5). |
| G3 | G-SCOPE | P1 | Massless §3, lines 187–191 | The result is averaged over translated test origins; this does not give the origin aligned with the fixed physical terminal top word. | Prove fixed-origin terminal transport or a uniform comparison of every translated top partition to $Z_0$. |
| G4 | G-NORM | P1 | Massless §3 and linked terminal normalization | $T_b\le C_rC_0(u)$ gives only an extensive clipped-pressure upper cost; no cutoff-uniform bound on $\int T_b/Z_0$ is obtained. | Prove a uniform terminal-to-vacuum ratio, or replace it with a same-measure source norm that remains uniform at physical resolution. |
| G5 | G-THM | P2 | Massless §2, lines 124–133 | Translation invariance through the antiperiodic seam is asserted using scalar site signs and even block permutations but not expanded for every allowed $N=32\cdot3^j$. | Display the seam conjugation, coordinate permutation, and Pfaffian determinant signs. |
| G6 | G-SCOPE | P1 | Massless §4, lines 193–253 | The all-direction winding reduction is a vacuum gauge-law result; it does not imply the full massless top interaction reentry. | Apply the same comparison to the fixed-origin non-Gaussian blocked density with a uniform source normalization. |

G3, G4 and G6 are the decisive unresolved obligations. They are exactly the physical normalization and reentry conditions that the source text itself records as open.

## Relation to C14, C15 and C18

### C14

The proofs supply a massless one-scale gauge-product/Haar law and preserve exact zero-mode saturation in the finite terminal polynomial. They do not supply the required physical-resolution infrared/source integrability estimate because the terminal top ratio and fixed-origin source law remain open. C14 stays partial.

### C15

The proofs do not combine small-field integration, complement control, physical source normalization and operator extraction into one actual blocking theorem. They do not verify all output parameters, the complete next-input interaction envelope, source weight, or next-input radius. C15 stays partial.

### C18

The pure and massless vacuum estimates control a one-scale directional gauge distribution, but they do not extract the extensive vacuum contribution through the full induction or prevent a normalized source numerator/denominator loss at later scales. C18 stays partial.

## Verification spot checks

1. For the terminal-face law, Haar class angle has density $2\sin^2\theta/\pi$ on $0\le\theta\le\pi$. Since $\|1-U\|_{\rm op}=2\sin(\theta/2)$,

   $$
   \int_0^{2\arcsin(a/2)}\frac{2\sin^2\theta}{\pi}\,d\theta
   =\frac{\varphi-\tfrac12\sin(2\varphi)}{\pi}.
   $$

2. For the physical transfer, Cauchy--Schwarz gives

   $$
   \frac1{Z_m}\int_BC_m\,d\mu_\beta
   =\mathbb E_{\rm g}\left[\frac{Z_{\rm g}C_m}{Z_m}\mathbf1_B\right]
   \le\left(\mathbb E_{\rm g}\left[\frac{Z_{\rm g}C_m}{Z_m}\right]^2
                   \mathbb P_{\rm g}(B)\right)^{1/2},
   $$

   which is equation (3) of the massless proof.

3. For the all-direction reduction, if $\rho_0=\rho$ and $\rho_j=A_{\mu_j}^*\rho_{j-1}$, then

   $$
   d_{\rm TV}(\rho,\rho_q)
   \le\sum_{j=1}^q d_{\rm TV}(\rho_{j-1},A_{\mu_j}^*\rho_{j-1})
   \le C\sum_{j=1}^q\eta_{\mu_j},
   $$

   by contraction of total variation under the preceding kernels. This proves the telescoping step, but not the terminal normalization step.

## Explicit remaining obligations

1. Establish a cutoff-uniform bound on $\int T_b\,d\mu_\beta/Z_0$ at fixed physical terminal resolution, including all zero-mode and nonzero-index sectors.
2. Upgrade the averaged-origin estimate for $T_b$ to the fixed physical origin or prove translation-independent terminal normalization.
3. Reenter the full non-Gaussian blocked interaction and retain every source coefficient with a uniform next-input norm.
4. Assemble the resulting estimate with the existing C11–C13 data into one complete C15 step, including output admission and source normalization.
5. Carry vacuum extraction and normalized source cancellation through arbitrary blocking depth for C18.
6. Preserve these estimates on the actual interacting mass/coupling trajectory; no joint reflection positivity, continuum limit, or supersymmetry conclusion follows from the two proofs.

Signed scope assessment: **OpenAI Codex, /root/scope, internal AI reviewer**.
