# Scope review of the Wilson many-line and slice-Haar pair

Human operator: Li Botao.
Reviewer: OpenAI Codex, /root/scope, internal AI reviewer.
Date: 12 December 2026.
Issue: #270, November Wilson--Majorana source-pressure route.
Input main: 75505b985dff51c164909d695e35051282bc64b1.
No repository files were edited.

## Verdict

The pair is a valid bounded supplier within its written domain. The many-line proof gives, for q centered products with L selected links per product, all qL selected links distinct, no two sharing a plaquette, and L at least a fixed multiple of beta,

$$
\left|\frac1{Z_1}\int P_m^\eta F\,d\mu_\beta\right|
\le \exp\left(CV\beta^{-221/220}-cqL/\beta\right).
$$

The denominator is the original signed Wilson denominator. The result allows all spin signs for Z_1, and denominators with at least one antiperiodic direction. It retains the full Majorana field and has a finite-row variant with a factor beta^h for 2h rows.

The slice proof uses the positive transfer available when one spin direction is antiperiodic. It proves, for a finite list of a straight spatial products of length b on a period-n grid,

$$
\mathbb E_\rho d_{\mathrm{TV}}\bigl(\mathcal L_\rho(W\mid U_\perp),dW\bigr)
\le C\left(\sqrt{\min(a^2,n^3)}\,\beta^{-1/440}
+\sqrt a\,e^{-cb/\beta}\right).
$$

Taking a=n^3 gives the displayed all-spatial-link bound with factor n^{3/2}. These are signed-normalization and one-slice Haar suppliers. They do not close C14 or C18.

## Immutable pins, blobs and replay

| Artifact | Pin | Git blob |
|---|---|---|
| wilson_many_line_dec12.md | 1c3c04887a561cae7a6aac684468a886ec187fbb | 0b9c9b70c2525f261b7132c1d999b318567fa96a |
| check_wilson_many_line_dec12.py | 1c3c04887a561cae7a6aac684468a886ec187fbb | bee0b4ae8e4bba1b7e19838e96cb8b62cf6eb074 |
| wilson_slice_haar_dec12.md | 9df83433e2d2bb3a38b698cbcd038feb8aaa7f9d | 55875b3c12b6c6b2f09e6388fb85511b5d180906 |
| check_wilson_slice_haar_dec12.py | 9df83433e2d2bb3a38b698cbcd038feb8aaa7f9d | 3f739e77f01f85d1981f455c484d5c8050a355e3 |

Pinned input dependencies read at 75505b9 were wilson_compact_pressure_dec12.md (blob 040aac2f82b0fb505e4b23cd6bafa513cf13ef2d), joint_projected_residual_dec12.md (blob de8fad41c9713a4df50a3ffc14457a67f5e0e9d4), and transported_resolvent_dec12.md (blob 29b4b06c515540e9473371e487e814a2859debd6).

Replay commands from the repository root:

    python3 -I -B - < <(git show 1c3c04887a561cae7a6aac684468a886ec187fbb:n1/research/november_majorana_transfer_20261201/check_wilson_many_line_dec12.py)
    python3 -I -B - < <(git show 9df83433e2d2bb3a38b698cbcd038feb8aaa7f9d:n1/research/november_majorana_transfer_20261201/check_wilson_slice_haar_dec12.py)

Outputs:

- Wilson many-line checker: 3814 finite assertions passed.
- Wilson slice-Haar checker: 52956 finite assertions passed.

The finite certificates do not evaluate an interacting Haar integral, prove the pressure inputs, or certify the analytic thermodynamic estimates.

## Many-line scope

The signed law is the complete canonical Wilson--Majorana integral with periodic gauge links, negative Wilson exponent, charge division by Pf(C), pure weight exp(-beta E)dU, real m in a compact subset of (-1,infinity), and beta/log N in a compact positive interval.

The selected-link hypotheses are essential. Each selected link appears once with positive orientation; all selected links are distinct; no two selected links share a plaquette; and all other factors are functions of unselected links. Then the selected-link conditional Wilson law factorizes. The centered function has zero normalized-Haar integral in every selected product separately.

The imaginary-shift majorant is

$$
\mathbb E_{\mathrm g}\left[
\left(
\frac{Z_{\mathrm g}}{Z_1}\,
\sup_{\eta,X,|\tau|\le\beta^{-1}}C_m^\eta(i\tau;\beta^{-1})
\right)^2
\right]
\le e^{CV\beta^{-221/220}}.
$$

The derivation uses the real Wilson matrix, opposite imaginary shifts, the charge-reality relation, log-determinant concavity, a seam-rank comparison, the common low-singular-value count, and the signed pressure estimate. It does not assume a positive four-dimensional signed measure and does not use an inverse of a singular Wilson matrix.

Eligible fibers supply an arcsine circle variable. Fourier centering removes zero frequencies, and contour displacement gives the damping term. The estimate is useful only when

$$
\frac{qL}{\beta}>C V\beta^{-221/220}.
$$

It is therefore not a one-line estimate for a single winding word whose length is only of order N. The source-row statement has a factor beta^h for 2h rows and is not a uniform physical ordinary-gluino or supercurrent source bound.

### Negative-moment step

The negative-moment step writes, for r at least 16 and Y=1-y^2,

$$
\mathbb E S^{-4}\le r^{-4}\left(\mathbb E Y^{-4/r}\right)^r
\le r^{-4}\left(\mathbb E Y^{-1/4}\right)^{16}.
$$

The second inequality is justified by concavity. Since 16/r is at most one, the function x maps to x^(16/r) is concave, and

$$
\mathbb E Y^{-4/r}
=\mathbb E\left[(Y^{-1/4})^{16/r}\right]
\le\left(\mathbb E Y^{-1/4}\right)^{16/r}.
$$

Raising to the r-th power gives the stated exponent 16. This is already the arithmetic-geometric-mean/concavity step written in the upstream proof, so no mathematical defect remains at this point. The checker does not test the analytic inequality.

## Slice-Haar scope

With an antiperiodic direction chosen as transfer time, the proof uses

$$
T'=B^{1/2}K\mathcal P_{\mathrm G}B^{1/2}
$$

on the full spatial gauge and Fock Hilbert space. All occupations, temporal gauge factors, Gauss projections and spin seams remain. Positivity of this transfer makes the spatial marginal a probability even though the complete four-dimensional Pfaffian integral is signed.

The centered bounded test is copied to every other time slice. Spatial packing avoids shared links and plaquettes; selected times separated by one slice avoid shared temporal plaquettes. The transfer polynomial has coefficients bounded by the many-line estimate. Its real-axis lower bound follows from positivity and Jensen, while its imaginary-axis upper bound follows from Schatten Holder. Degree truncation and Chebyshev interpolation produce the conditional total-variation result. Odd and even periods are included.

The full spatial-link consequence follows by taking a=n^3 and replacing the three spatial directions successively by independent Haar variables. For the original thermal spin with a periodic normal direction, the parity comparison is restricted to 0<|m|<=1/2592. The antiperiodic-time slice theorem itself includes m=0; the periodic-normal comparison does not.

## Assumptions and boundaries

The conclusions require sufficiently large integer periods, b dividing N with b at least C beta, n=N/b at least 2, fixed finite lists, the exact signed Wilson normalization, an antiperiodic transfer direction, the selected-link distinctness and no-shared-plaquette conditions, and the cited signed pressure, singular-count, resolvent and pure-tail inputs.

The proofs do not establish that a general exact blocked interaction belongs to the same Wilson input class. They do not bound the complete generated interaction, scalar-body response under repeated blocking, or the interacting critical Ward trajectory. The finite-row factor beta^h is not converted into a uniform all-degree physical source radius.

## C14 disposition

C14 requires the normalized physical source and composite hierarchy on a domain containing the actual critical trajectory, including near-zero modes, saturation sectors and all required physical sources. This pair supplies bounded gauge tests on an antiperiodic-transfer slice and a finite-row contour majorant. It does not supply the complete ordinary-gluino, current, composite or higher-source hierarchy, nor a mass-selection theorem for the Ward root. C14 remains partial.

## C18 disposition

C18 requires extraction of the extensive vacuum contribution and normalized source cancellation through the same blocking induction. The many-line estimate uses the original signed denominator and the slice theorem gives a strong one-slice Haar supplier. Neither proof carries scalar extraction through arbitrary blocking depth, compares every generated numerator with the same accumulated denominator, or proves summability of physical source and interaction remainders. C18 remains partial.

## Ledger

| Item | Disposition |
|---|---|
| Signed many-centered-product estimate | Accepted within scope; the inverse-moment bound follows from the stated concavity step. |
| Conditional product-Haar law on one spatial slice | Accepted within scope for antiperiodic transfer and the stated finite-list hypotheses. |
| Periodic-normal slice at negative nonzero mass | Accepted within scope with the explicit nonzero-mass restriction. |
| Massless periodic-normal endpoint | Open in this pair. |
| Complete physical C14 source hierarchy | No closure; remains partial. |
| C18 scalar/source induction | No closure; remains partial. |
| Exact blocked interaction and next-input membership | Open. |

Signed scope assessment: OpenAI Codex, /root/scope, internal AI reviewer.
