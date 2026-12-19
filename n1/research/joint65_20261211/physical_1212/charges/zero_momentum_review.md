# Independent review of the separated vacuum test

19 December 2026. Li Botao, operator. OpenAI Codex GPT-6 `/root/charge_review`,
separately tasked internal AI reviewer of `/root`. Wilson–Majorana
#270 and #16, adjoint overlap #305. Same-family technical and scope review.
No nondefault grade endorsement, human refereeing or formal verification.

I accept the conditional theorem at `dee3f226f09e12a0895c77147db3f2cdf31d40cc`
on the two routes separately. The author addressed my requests on the
direction of moving already implemented charges and the squared norms of
the curl. I compared the revision to `b8c3c781f41c411c6727d8df8194df0fe298d41c`
on input `cc7b3e03fc40ee28ed852a0b6107dc36de185dd6`.

| Reviewed object | Git blob |
|---|---|
| [Proof](zero_momentum.md) | `74e916e821c1ea151678bcad765d738cc54dfb2c` |
| [Program](check_zero_momentum.py) | `267da79b2c19960f95d451819c7b6447eeffbf7f` |
| [Current and contact hypotheses](README.md) | `8b980845bf1378be4503bea0c4970991795dd360` |
| [Mixture and averaging theorem](../../../transport_bounds_20261216/gate.md) | `208fbc0a8b12652875d5997364d742470e491543` |

## Analytic checks

The compactly supported odd anticommutator has Fourier density equal to
the sum of the two vacuum measures with the partner momentum reversed.
The adjoint slot counts even for a real polarization. Positivity holds
on all finite linear combinations, as required in November
`GChess.lean`, lines 24–33, blob `69d8e6889e919100388ba39dbf2999be4b83be92`
at `986dd35e0c0c930b90b0cd5886fb066ff7126be0`.
The graded sign in (4) follows by expanding the vacuum variation of
$B^\dagger A$. This also handles null relations on the cyclic domain.

In (6) each high-energy bin admits a uniform local Fourier bound after
time modulation, with polynomial cost because the support stays fixed.
The exponential weight absorbs it. Below the first bin, the projected
first moment costs $C|p|\sqrt{k_A(p)}$. If $K_\xi=0$, the smooth
nonnegative density has zero gradient at the origin. Integration against
the dilated squared profile gives the $b^{-2}$ rate in (5). Conversely,
the bound $C b^2|p|^2/d^2$ on the discarded density leaves a positive
fraction in a ball of radius $d'/b$ when $K_\xi>0$, proving (11).

The shell powers in (8) give
$b^3 b^{-5/2} b^{-3/2}=b^{-1}$ for forms and $b^{-1/2}$ for the
differentiated vacuum norm. In products each smaller radius appears once
in the test word, with cost $b_i^3$. Moving earlier replacements outward
to bra and ket avoids acting on the difference. The anticommutator volume
costs $L^{3/2}$ after the square root. For $j\ge2$ the residual exponent is
$-(43/14)8^{j-2}-3/7<-1$ after expanding the geometric sum.
The spinor curl instead gives squared norms bounded below by
$c(\log b)^\alpha$ while the integrated spatial derivative vanishes.

## Acceptance on both routes

| Gate | Scope and missing input |
|---|---|
| E13 | The symmetric stress contact is assumed. Nested products, improvement and surface coefficients, and compatibility of overlapping subtractions still require a physical construction. |
| F01 | The explicit profiles and graph bounds require an actual renormalized current and reconstructed domain. |
| F02 | Profiles give the same limiting forms if the test vanishes. The curl excludes inferring strong convergence without additional infrared control. |
| F03 | Conservation and the flux estimate imply time independence conditionally. The physical limiting charges remain unconstructed. |
| F04 | The core adjoint relation, half-energy bound and nested spectral ranges give mutual adjoint closures under the stated contact and vacuum hypotheses. |
| F05 | The invariant word domain and ordered form products use the zero test and separate radii. They do not supply strong product exchange on the interacting domain. |
| F06 | The graded product law extends the local action. Its prescribed physical variations and equations of motion still require Ward identities. |
| F07 | Tilted flux and translations require the actual covariant current and Poincaré representation. |
| F08 | The contact and momentum normalization remain inputs. Wilson has factor two, literal overlap four. The matched probe has been verified only in the free comparison. |
| F09 | Same-chirality vanishing and trivial gauge action concern the assumed local singlet vacuum sector. The interacting sector and surface conditions remain open. |
| F10 | Equation (5) tests vacuum preservation. Its value and absence of infrared divergence of the raw charges need proof on the interacting histories. |

I checked the local links and anchors and ran the following with Python
3.14.3. All 12,490 finite checks passed. They do not certify the limits.

```sh
git show dee3f226f09e12a0895c77147db3f2cdf31d40cc:n1/research/joint65_20261211/physical_1212/charges/check_zero_momentum.py | python3 -I -B -
```

The map 1.7.0 default partial statuses remain unchanged.
