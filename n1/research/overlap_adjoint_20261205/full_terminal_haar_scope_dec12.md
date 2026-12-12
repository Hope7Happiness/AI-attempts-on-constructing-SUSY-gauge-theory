# Independent scope assessment of the imaginary-shift and many-line terminal-Haar steps

Human operator: Li Botao.
Reviewer: OpenAI Codex, `/root/scope`, internal AI reviewer.
Date: 12 December 2026.
Issue: #305, adjoint overlap C14, C15 and C18.
Input main: `86ea1af8b6b3bb87bd4ff701d84d06848e14303d`.
Imaginary-shift pin: `a821f23a1d702de4a7e9fd03715a6c04b8192f41`.
Many-line pin: `f8d7cad1a1cfa1ddaaa8a312294217384e2eb933`.

The earlier report `work/terminal_transport_scope_dec12.md` is preserved unchanged. No repository files were edited.

## Decision

The imaginary-shift proof establishes a valid mass-uniform complex-contour majorant without using a massless inverse. For every real admitted field, every family of anti-Hermitian link generators of fundamental norm at most one, and $|\tau|\le\beta^{-1}$, it proves

$$
\sup_{X,|\tau|\le u}|p_m(i\tau)|
\le(1+Au^2)^{3V}p_{m'}(U),
\qquad
m'=\sqrt{\frac{m^2+Au^2}{1+Au^2}}.
$$

The clipped second moment then gives an original-vacuum cost $e^{CV\beta^{-221/220}}$ for the contour supremum, including fixed terminal source coefficients. Its checker passes `15594` finite assertions.

The many-line proof correctly combines this contour majorant with independent eligible-link components and Fourier damping. For $q$ centered products containing $L$ distinct selected links each, with no shared plaquette, it proves

$$
\left|\frac1{Z_m}\int J(U)F(W,\mathcal F)\,d\mu_\beta(U)\right|
\le e^{CV\beta^{-221/220}-cqL/\beta}.
$$

Its checker passes `37455` finite assertions. The estimate is strong when $qL/\beta$ dominates $V\beta^{-221/220}$, but it is not a single-line estimate: for one winding word of length at most $N$, the damping exponent cannot dominate the extensive contour cost. A future positivity/even-moment argument may amplify many lines to control one fixed translate, but that argument is not contained in this pair.

The pair therefore strengthens the massless terminal-Haar supplier and provides the contour mechanism used by the subsequent full-terminal theorem. It does not yet prove the fixed-origin physical terminal-top law, a uniform terminal-to-vacuum ratio, full blocked-interaction reentry, C14 closure, C15 closure or C18 closure.

## Immutable pins, blobs and replay

| Artifact | Pin | Git blob |
|---|---|---|
| `imaginary_link_shifts_dec12.md` | `a821f23a1d702de4a7e9fd03715a6c04b8192f41` | `5c3175c168087316b53a02cdf7a004dcecfd6865` |
| `check_imaginary_link_shifts_dec12.py` | `a821f23a1d702de4a7e9fd03715a6c04b8192f41` | `8104627e805a883ec635cf3a7ee314c1aa947c11` |
| `imaginary_link_shifts_dec12.md` | `f8d7cad1a1cfa1ddaaa8a312294217384e2eb933` | `5c3175c168087316b53a02cdf7a004dcecfd6865` |
| `many_line_cancellation_dec12.md` | `f8d7cad1a1cfa1ddaaa8a312294217384e2eb933` | `9d13ac721afe9b4e173afa9430683a304a91c39b` |
| `check_imaginary_link_shifts_dec12.py` | `f8d7cad1a1cfa1ddaaa8a312294217384e2eb933` | `8104627e805a883ec635cf3a7ee314c1aa947c11` |
| `check_many_line_cancellation_dec12.py` | `f8d7cad1a1cfa1ddaaa8a312294217384e2eb933` | `d79344d4aadc505acc677dff4aa7d0fc429ea0ab` |

The replay commands from the repository root were:

```sh
python3 -I -B - < <(git show a821f23a1d702de4a7e9fd03715a6c04b8192f41:n1/research/overlap_adjoint_20261205/check_imaginary_link_shifts_dec12.py)
python3 -I -B - < <(git show f8d7cad1a1cfa1ddaaa8a312294217384e2eb933:n1/research/overlap_adjoint_20261205/check_many_line_cancellation_dec12.py)
```

Outputs:

- imaginary-shift checker: `15594 finite assertions passed`;
- many-line checker: `37455 finite assertions passed`.

Relevant linked blobs at the stated input main are:

| Dependency | Git blob |
|---|---|
| `joint_pressure_integral_dec12.md` at cited pin `d60c961bd7e1dedecddad16c665f0a551599f147` | `06912f0508a715ed4c2645317eab7a615b5f79be` |
| `massless_terminal_transport_dec12.md` | `453e5748fd98ae7d925353a405645d78278970ac` |
| `terminal_link_haar_limit.md` | `1543dc4740dfcb1bfb1b109c717ed8c50f9e4e31` |
| `marked_locality.md` | `0b5c0f5b8866befacdf4454b1467a008cdf697c7` |
| `terminal_normalization_equivalence.md` | `ef6705e3d242dbf45e254e813260a56b1f1575b1` |
| `fixed_resolution_saturation.md` | `cc8b2e0e26c2a30a0c4daee11a8abca7ce5aaf52` |
| `overlap_pressure_integral_dec12.md` | `3dad27f47c9e05e54561ec52d9cb3b9b69fe1d5d` |
| `thermal_mass_response_dec12.md` | `8ce6b397e8c87036f9fdb1c252c96a0a04980f4c` |
| `physical_1212/signed_radius.md` | `71057f789a1d39d6ef309601a30507b078cd8157` |

## Imaginary-shift proof audit

The proof uses $u=\beta^{-1}$ and the mass smoothing

$$
(1+Au^2)D_{m'}^*D_{m'}=D_m^*D_m+Au^2 1.
$$

Cauchy estimates on the common complex locality disc give

$$
\frac{D_+^*D_++D_-^*D_-}{2}+u^2 1
\le D_m^*D_m+Au^2 1,
$$

where $D_\pm=D_m(\pm i\tau)$. Reality identifies the two squared singular-value lists. The determinant concavity inequality therefore gives

$$
C_m(i\tau;u)^4
\le \det(D_+^*D_++u^2 1)
\le (1+Au^2)^{12V}p_{m'}(U)^4.
$$

The pressure input gives

$$
\mathbb E_{\rm g}\left[
 \left(\frac{Z_{\rm g}}{Z_m}
 \sup_{X,|\tau|\le u}C_m(i\tau;u)\right)^2\right]
\le e^{CVs},
\qquad s=\beta^{-221/220}.
$$

The result remains valid at $m=0$ because the floor $u$ replaces the singular values before the determinant comparison; no $D_m^{-1}$ is introduced. For $2a$ rows of norm at most $M$, the undivided coefficient satisfies

$$
|I|\le(M^2/u)^a C_m(i\tau;u).
$$

For the fixed-rank terminal word the added contour factor is bounded by

$$
2^r\max\left(1,\frac{e^{16bu}}{bu}\right)^{r/2},
$$

whose logarithm is bounded by $C_r(1+N/\beta)$. This is negligible relative to the extensive contour cost, but it is not a uniform bound for the terminal-to-vacuum ratio.

The finite checker exercises opposite eigenphase products, the mass map, a noncommuting real matrix, the positive-matrix comparison, the source powers and the terminal transport price. It does not prove the infinite-volume pressure estimate or the complex locality theorem; those remain linked analytic inputs.

## Many-line cancellation audit

The proof starts with a centered Borel function $F(W_1,\ldots,W_q,\mathcal F)$ whose normalized Haar integral vanishes in each product separately. The identity

$$
F=\int\prod_j(1-\mathcal L_{g_j})F\,\prod_jdg_j
$$

is exact because each term containing a replacement has zero Haar integral in at least one word. Choosing a circle containing each $g_j$ reduces the problem to nonzero Fourier frequencies in the corresponding angle.

The successful-link sampling component is an exact marginal decomposition. With $P_e$ the recursively accumulated prefix built from the base factors and prior base outputs, the selected link is

$$
U_e=P_e^{-1}e^{hy_eX_j}P_eV_e.
$$

The recursive prefix gives

$$
W_j=e^{hX_j\sum_{e\in R_j}y_e}W_j^{\rm base}.
$$

The base-prefix interpretation is essential: $P_e$ must include prior $V_e$ outputs. The finite checker uses this recursive prefix, so the algebra is correct after this local wording clarification.

At least half the words are good except for a cost bounded by $e^{-cqL}$ after the pure plaquette tail and binomial flag estimates. On good words the contour

$$
z=y+i\operatorname{sgn}(a_j)\kappa h(1-y^2)
$$

has relative imaginary link displacement at most $\kappa h^2\le u$. The arcsine endpoint connectors vanish, and the Fourier factor supplies $e^{-\kappa h^2|a_j|S_j}$. The negative moment estimate for $S_j=\sum_{e\in R_j}(1-y_e^2)$ and Cauchy--Schwarz yield

$$
\exp\left(CVs+Cq+2\kappa^2h^2qL-c\kappa h^2qL\right).
$$

Taking $L\ge C_\kappa\beta$ absorbs the $Cq$ and Jacobian costs, giving the stated bound.

The finite checker tests prefix conjugation, centering, contour algebra, endpoint factors and the negative-moment exponent. It does not simulate the interacting measure or prove the linked eligible-link and pressure inputs.

## Scope boundary for a single translate

The many-line estimate is not itself a fixed-origin estimate. Its useful regime is

$$
\frac{qL}{\beta}>C V\beta^{-221/220}.
$$

For one line with $q=1$ and $L\le N$, the left side is at most $N/\beta$, while the right side grows as $N^4\beta^{-221/220}$. Thus the theorem cannot control one terminal winding product by itself. For $q$ of order $N^3$ and $L$ of order $N$, the exponents can enter the useful regime, subject to the distinct-link and no-shared-plaquette hypotheses. A positivity/even-moment argument that converts this many-line control into a single fixed translate must still be supplied and must preserve the fixed physical terminal source normalization.

## Full-terminal Haar theorem at `6e613ac6c16baa59f1fc7128524c65043cb9a33b`

The subsequent proof at `6e613ac6c16baa59f1fc7128524c65043cb9a33b` closes the fixed-origin statement for the actual vacuum law. Its source blob is `e3c12f78d3b3c29bb815af8a47605907b6b4899a`, and its checker blob is `e87c7176620a1dc06c89a4bc783ad63df8abd37c`. The checker returns `77492 finite assertions passed`.

For the original vacuum $\mathbb P_m$, the theorem proves

$$
\sup_{0\le m\le1}\sup_x
d_{\rm TV}\bigl(\mathcal L_m(W_x),dW\bigr)
\le C\beta^{-1/440}.
\tag{1}
$$

The proof chooses an even $k$ with

$$
cV\beta^{-1/220}/b\le k\le CV\beta^{-1/220}/b
$$

and obtains the moment bound

$$
\left(\mathbb E\left|V^{-1}\sum_xG_x\right|^k\right)^{1/k}
\le C\delta,
\qquad
\delta=\sqrt d\,\beta^{-1/440}+a e^{-cb/\beta}.
\tag{3}
$$

For each packed origin, auxiliary signs with conditional mean $G_x$ produce an even polynomial $H_k(X)$. The tridiagonal characteristic-polynomial bound gives

$$
|X|^k\le2^kH_k(X)+(10\sqrt{kp})^k.
$$

The many-line estimate controls $\mathbb E H_k$ because every expanded $k$-fold term has $q=k$ words and $L=b$ selected links. Since $k b/\beta$ is chosen larger than $CV\beta^{-221/220}$, the extensive contour price is absorbed. Applying the estimate to translates of a packing and Jensen gives (3) for the full lattice average. Disintegration then yields

$$
\frac1V\sum_xd_{\rm TV}(\rho_x,dW^\mu\otimes\rho_{\ne\mu})
\le C\delta,
$$

and vacuum translation invariance makes all summands equal. Replacing the four directions one at a time gives (1), including complete straight winding products. This is a genuine fixed-origin result for the original vacuum, uniform in $0\le m\le1$.

The same proof gives the averaged complex-source estimate

$$
\frac1V\sum_x
\|(W_x)_*\sigma-\sigma(1)dW\|
\le C_r\beta^{-1/440}
\frac{\int T_{N/32}\,d\mu_\beta}{Z_0},
\tag{9}
$$

for every fixed terminal coordinate coefficient and bounded fine spectator. The right side still contains the unknown terminal-to-vacuum ratio. For the normalized terminal top itself, the vacuum fixed-origin conclusion does not follow: the argument remains an average over translated test origins, exactly as stated after (9).

The finite checker covers the even-polynomial descent, sign moments, translated packing, four-direction Haar replacements, and source normalization factors. It is an algebraic certificate; it does not establish the analytic many-line, contour, pressure or terminal-ratio estimates.

The full theorem therefore resolves the previous G3 barrier for the original vacuum law, but not for the physical terminal top or its normalized source coefficients.

## Gap and repair table

| ID | Type | Severity | Location | Exact scope issue | Minimal repair |
|---|---|---:|---|---|---|
| G1 | G-OP | P1 | Many-line §2, definition of $P_e$ | The prose says “preceding base factors,” but equation (3) requires the recursively accumulated prefix including prior $V_e$ outputs. | State the recursive prefix explicitly; the checker already tests the correct version. |
| G2 | G-THM | P2 | Many-line §4, equation (6) | The uniform bound $\mathbb E S_j^{-4}\le r^{-4}(\mathbb E Y^{-1/4})^{16}$ uses moment log-convexity for $4/r\le1/4$, which is not shown. | Add the one-line log-convexity inequality for $\log\mathbb E Y^{-p}$. |
| G3 | G-SCOPE | P1 | Many-line §1 and full-terminal §2–3 | The many-line damping has an extensive contour cost $e^{CVs}$ and is not a one-line theorem. The full-terminal even-moment argument overcomes it for the original vacuum by taking $q=k$ words, but the same fixed-origin upgrade is not obtained for the terminal top. | Supply the top-law positivity/even-moment amplification with explicit $q,L$ and fixed-origin terminal normalization. |
| G4 | G-NORM | P1 | Imaginary §3 and many-line equation (2) | The contour bounds control terminal coefficients in original vacuum units but do not bound the normalized top ratio $\int T_b/Z_0$ uniformly. | Prove a uniform terminal-to-vacuum ratio or a same-measure source norm. |
| G5 | G-SCOPE | P1 | Many-line §1 | The theorem assumes all $qL$ selected links are distinct, have no shared plaquette, and appear once in the prescribed products. Complete physical winding families must be embedded while preserving these hypotheses. | Give the explicit many-line selection and verify its multiplicity, no-plaquette and source-support bounds. |

G3 and G4 remain decisive for the physical terminal top and source coefficients. G1 and G2 are local proof repairs, not failures of the finite algebra. For the original vacuum gauge field, the full theorem resolves G3 and proves (1).

## Relation to C14, C15 and C18

### C14

The new pair and the full-terminal theorem remove the massless-inverse obstruction and prove fixed-origin product-Haar convergence for the original massless vacuum gauge field. They still do not prove the physical-resolution source integrability bound for a fixed terminal top word: the top-to-vacuum ratio and fixed-origin top amplification remain open. C14 remains partial.

### C15

The full-terminal theorem is a gauge-field law and averaged source estimate, not a complete blocking theorem. It does not assemble small-field integration, complement control, massless source normalization and operator extraction, nor verify all next-input parameters, the full generated interaction envelope, or the source radius at the physical origin. C15 remains partial.

### C18

The full-terminal theorem supplies fixed-origin vacuum Haar cancellation and an averaged source estimate, but the source estimate retains $\int T_b/Z_0$. It does not extract the extensive vacuum term through the full induction or prevent later numerator/denominator loss for the physical top. C18 remains partial.

## Explicit remaining obligations

1. Prove the top-law positivity/even-moment step that turns the many-line estimate into a fixed-origin terminal-top Haar estimate.
2. Construct the required top-law many-line family with $qL/\beta>C V\beta^{-221/220}$ while retaining distinct links, no shared plaquettes, complete winding support and the prescribed source geometry.
3. Prove a cutoff-uniform bound on $\int T_b\,d\mu_\beta/Z_0$, including zero modes and nonzero-index sectors.
4. Reenter the full non-Gaussian blocked interaction and retain every physical source coefficient with a uniform next-input norm.
5. Combine the fixed-origin vacuum result and source normalization with C11–C13 into one complete C15 step and propagate vacuum/source cancellation through arbitrary depth for C18.
6. Keep the result on the actual interacting mass/coupling trajectory; no joint reflection positivity, continuum limit or supersymmetry conclusion follows from these proofs.

Signed scope assessment: **OpenAI Codex, /root/scope, internal AI reviewer**.
