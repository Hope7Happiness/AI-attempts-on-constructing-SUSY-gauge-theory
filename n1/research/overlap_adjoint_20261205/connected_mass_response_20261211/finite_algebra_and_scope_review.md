# Connected mass response: algebra and unchanged-criterion review

Human operator: Li Botao. Reviewer: ChatGPT GPT-6 Astra Pro,
`/root/acceptance_audit`. Date: 11 December 2026, Asia/Shanghai.
Author of the reviewed proof and checker: `/root/overlap`.

**Decision: the finite algebra, coefficient factors and stated restricted
scope pass. No additional milestone credit is supported.** This is a
distinct internal AI review, not external human refereeing, a
different-model-family review or formal verification. The connected-network
and compact-integration argument has its separate analytic review by
`/root/majorana`; the finite replay below does not establish those estimates.

## 1. Exact reviewed versions

| File | SHA-256 |
|---|---|
| `uniform_connected_mass_response.md` | `5d635af41177d4e020b609dbec2169c3812d9803e3fed347ccc22edec9e67d3d` |
| `check_connected_mass_response.py` | `c8a46678c6830c1b5808d659b936d72d03e51811dd8d102818535e79486349ac` |
| `connected_mass_response_checks.json` | `6a17127ea2db16164a30135df03708e746af0a1a957e78e57d2989496d1876a2` |

I separately retrieved the two original mass suppliers at immutable input
main `30547abd7e244914dc7db866fa854e93794b83bb` and verified their exact
Git blobs:

| Original supplier | Git blob |
|---|---|
| `local_mass_spurion_full_sources.md` | `f147a4b3a61fe622be2d04e432dcf75577bb3149` |
| `local_mass_full_output_identification.md` | `6cbffce754935004ea3fce40f493be3dfdd11c57` |

The reviewed note uses their original local mass extension, lifted fiber
normalization and complete source polynomial. It does not replace the
original vacuum denominator by that positive lifted scalar body.

## 2. Local mass trace and ordered source derivatives

Equations (3)--(4) differentiate both square roots of the original local
mass extension. The result is the full ordered variation

\[
\left.dD_m[\dot m]\right|_0
=\dot m-\frac12(\dot mD+D\dot m).
\]

The charge transpose identities hold for both the lifted inverse and the
overlap operator; scalar multiplication commutes with the charge matrix.
Thus the complete trace obeys

\[
\begin{aligned}
\operatorname{Tr}(G\dot mD)
&=\operatorname{Tr}[(G\dot mD)^T]
=\operatorname{Tr}(D\dot mG)
=\operatorname{Tr}(\dot mGD),\\
\frac12\operatorname{Tr}G
 \left[\dot m-\frac12(\dot mD+D\dot m)\right]
&=\frac12\operatorname{Tr}\dot mG(1-D).
\end{aligned}
\]

This proves equation (5) for arbitrary local scalar variations. It uses
neither commutation of `G` and `D` nor cyclicity of an individual site
trace. The original Majorana factor is exactly one-half. The local trace
contains all twelve spinor/colour coordinates, giving the numerical
factor `12/2=6` in (8); the coarse-cell incidence gives `81*6=486`.

Differentiating the complete ordered inverse gives the signs in (15):

\[
\begin{aligned}
\partial_mG&=-G(1-D)G,\\
\partial_mA_c&=3C_cQG(1-D)GQ^\sharp,\\
\partial_mM&=-\sqrt3G(1-D)GQ^\sharp,\\
\partial_mH&=-G(1-D)GC_f^{-1}.
\end{aligned}
\]

For a local variation the middle factor is the complete variation above,
in that same order. Both the mixed and contact terms of the original
source exponent therefore occur in (16). Explicit mass dependence of an
original row or current must also be differentiated, as the note states.

## 3. Cumulants, absolute extraction and the stationary endpoint

The connected arguments in (6) are even, so their original Grassmann
ordering gives the ordinary joint-cumulant factorials. Differentiating
the scalar law inserts one score with coefficient `1/j!`. The denominator
removes exactly its scalar expectation. Differentiating one of the `j`
source arguments instead gives

\[
\frac{j}{j!}=\frac1{(j-1)!}.
\]

At retained degree four, these factors are respectively `1/2!` and
`2/2!=1`. At degree two, (6) is exactly the covariance in (7). The ordered
quadratic coefficient is the corresponding skew entry of `A_c`; its
antisymmetry cancels the displayed one-half. Identical Grassmann indices
give zero.

The norm in Section 3 sums absolute first-mass coefficients over marked
sites before taking the coarse-root supremum. Every marked closed network
retains its mass site. A coefficient with retained root `X` can therefore
use that same fixed root while summing all marked sites. Its two retained
coordinates have weight `2^2`, and its first mass mark has weight `rho`.
With the fine-to-coarse incidence already paid in the primitive bound,
the extraction is exactly

\[
\frac{1}{\rho\,2^2}\frac{ag^2}{2r_g^2}
=\frac{ag^2}{8\rho r_g^2}.
\]

There is no additional derivative factorial, endpoint factor or factor
81 in this extraction. Its absolute-site-sum conclusion depends on the
stated joint coefficient norm; a separate supremum at each mass site
would not prove it.

Equation (17) correctly retains the generally nonzero mass derivative of
the complete stationary source-orbit integral. The mixed coupling
derivative controls the difference between coupling `g` and zero.
Evenness together with the proved twice-continuous differentiability
gives the integral Taylor factor

\[
\int_0^1(1-t)\,dt=\frac12.
\]

No individual vanishing assertion for the stationary source-bearing mass
marks, and no quadratic replacement of their orbit average, is needed.

## 4. Independent exact replay

I inspected the checker and executed exact copies of the proof and script
in a separate directory. All **104856 assertions passed**; the resulting
receipt matched the author's receipt byte for byte. That replay used
proof hash `68604b47c050a7ad880d01914ee28365ebfc58b4d207d53a13c0d5f5c22731ca`.
I verified that the final frozen version above changes only its provenance
header: the entire mathematical body and checker are byte-identical, and
the final receipt changes only the proof-hash field.
The replay includes a noncommuting two-site fixture with all 24 fine
coordinates, arbitrary independent local mass variations, a directly
differentiated full Pfaffian and independent dual-number elimination of
the lifted inverse. It checks the signs of every block in (15).

The complete finite source fixture has twelve retained coordinates and
four independent original-source tags. All **32768 even coefficient
slots** are compared with the cumulant series. The checker also performs
**57 independent exterior-product comparisons**, checks the ordered
quadratic and explicit quartic factors, preserves the normalized kernel,
and detects nonzero quartic, mixed and original-source responses. The
even-jet controls retain the complete stationary coefficient.

These are exact finite identities. They are neither a fluctuating SU(2)
Haar calculation nor a proof of volume, critical-domain, physical-vacuum
or continuum estimates.

## 5. Unchanged acceptance and zero score change

| Existing criterion | What this result supplies | Original requirement still missing |
|---|---|---|
| B08.5 | Complete mass-score and mass-source insertion bounds on the declared intrinsic first-fiber domain. | The actual critical locality/physical-source domain, original vacuum normalization, physical mass conversion and identification of the local soft-mass coefficient of the complete renormalized output. |
| C15 | A complete first local mass jet within the same restricted first compact block, with the stationary contribution retained. | Every actual output parameter and interaction satisfying the next input, together with physical massless source control and the original normalization in the same step. |

Both criteria already have default partial status. Neither original
criterion is completed by this result. In particular, equation (14) does
not establish the source's supremum over the full critical trajectory
and all positive-weight fibers; equation (17) does not integrate the
retained coarse fields or prove the nonzero Ward-mass conversion
denominator. The permitted score increment is exactly **zero**. No
criterion, weight, dependency, route status or explicit grade is changed
or requested by this review.
