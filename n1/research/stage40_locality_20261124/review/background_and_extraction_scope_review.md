# Separate AI review of real background locality and conditional extraction

**24 November 2026. Human operator: Li Botao. AI reviewer: ChatGPT,
GPT-6 Astra Pro, scope-review agent. Wilson–Majorana; Issue 27.**

Input research commit: 87d00813a98f6242ccf32d16198f39d3de8b7e2f.
The authors are the separately tasked background-locality and
operator-extraction agents. I did not author the two proofs reviewed here.
This is AI review, not external human refereeing or formal verification.

I separately authored [the curvature-gap note](all_compact_curvature_gap.md).
Nothing in this review constitutes independent acceptance of that file;
its review must be attributed to another agent.

## 1. Frozen acceptance and the input score

I read the input ledger, including C07, C10, C11, C12, C13 and C14.
C12 and C13 each have weight two. Their unchanged requirements are:

| Milestone | Entire acceptance |
|---|---|
| C12 | Quantitative complement control with every needed fermionic source coefficient; compatible spatial combinatorics and scale accumulation in the joint norm; all rough and topological configurations retained. |
| C13 | Operators and extraction fixed by actual finite-cutoff symmetries; relevant/marginal coefficients and the remaining interaction bounded in the joint norm after gauge integration; every higher fermion term retained. |

At the input commit the generated assessment still records 35. Its later
proof-packet README and separately attributed final scope review support
one additional C07 point, giving 36. That is an integration/provenance
mismatch, not permission to add either remaining two-point milestone.

A uniform later-depth admissible family with a proved complete input ball
and a summable joint estimate can settle the C12 estimate before the
entire critical trajectory is constructed. Declaring the desired
gap/stability hypotheses or choosing a positive reference cannot do so.
Every reference change must retain its compensator and prove the needed
estimate for the resulting physical family.

## 2. Real background locality: accepted at its stated bounded scope

Reviewed file:
[zero_centered_compact_support.md](../background/zero_centered_compact_support.md).

The reference coordinate is the local staircase zero, and the full
linear gauge force remains. The domain is explicitly smaller:

\[
 \delta\le g^2,\qquad \delta\le(13250304\pi^2)^{-1}.
\]

It is not the previous fixed curvature rectangle. I checked:

1. Differentiating the unshifted lower bound and its curved correction
   gives \(4c-864\delta\ge2c\), where \(c=(30672\pi^2)^{-1}\);
   \(432\cdot30672=13250304\). The upper Hessian bound is below 32.
2. The finite polynomial of this local Hessian has actual finite
   background support. The residual quadratic pays its whole
   matrix-path neighborhood, including coefficients with coincident
   fluctuation endpoints. The support does not silently shrink to
   those endpoints.
3. The smallest eigenvalue of the polynomial gives
   \(c\|T_N\phi\|^2\ge(c/32)\|\phi\|^2\).
   Conversion to the complete 732-coordinate cell vector costs
   \(\sqrt{732}\). Young's inequality produces exactly
   \[
   \frac{\alpha}{2}\sum|\phi_x|^2
   -\frac{366(F+124416)^2B_T^2g^2}{\alpha}|\Gamma|.
   \]
   The negative constant is paid by the collar, not by exterior volume.
4. Every hard factor touching a bad center remains in its complete
   collar. Zero extension is therefore legitimate. The two unit costs,
   the full Grassmann decoration and the exact Gaussian integral give
   \[
   [\,2e^2(2/\alpha)^{366}\,]^{|\Gamma_B|}
                              e^{-\alpha r^2|B|/4}.
   \]
5. The degree is fixed before the coupling. Both tail errors decay
   exponentially in that degree; support factors grow polynomially
   with logarithmic factors. The resulting parameter domain is
   nonempty and independent of volume.
6. Every source degree, scalar factor and forest Haar variable remains.
   Connected grouping is used only after an exact product-reference
   and block-measure identity. Composed inverse and source atoms retain
   their real coarse-background supports.

The zero-mark coefficients consequently have genuine finite background
support in the bounded measurable-function norm. The finite-polynomial
Jacobian also has real finite-support logarithm atoms by its uniform
positive spectrum. This does not make the moving hard-domain integrals
holomorphic.

**Verdict:** accepted as a real one-step complete-source support theorem
on its stated coupled domain. It does not supply the C13 analytic norm,
fixed-exponent scale accumulation for this new coordinate family, or the
later-depth C12 application.

## 3. Operator extraction: accepted as a conditional theorem

Reviewed file:
[covariant_complete_extraction.md](../extraction/covariant_complete_extraction.md).

Its premise is the **entire** logarithm in a gauge-covariant,
background-supported analytic joint norm, including every external
classical, determinant, Gaussian and scalar factor. A bound only for the
small connected correction would not satisfy this premise.

The fundamental normalization is
\(\operatorname{tr}[(\sigma_a/2)(\sigma_b/2)]=\delta_{ab}/2\).
I checked the radial test connection's factor one half and its resulting
linearized plaquette. A constant color rotation eliminates a scalar
linear tensor and fixes the quadratic color tensor to the invariant
inner product.

For support cardinality \(n\), curvature radius \(2\rho/n\) makes each
substituted link-coordinate norm at most \(\rho\). The complete quadratic
coordinate sum is bounded by \(n^2/(4\rho^2)\) times the input norm.
Each curvature-pair coefficient contributes three equal-color terms of
size one half its magnitude. This gives \(n^2/(6\rho^2)\), and then
\(\epsilon/(3b^2\rho^2)\) in the rooted coefficient sum.

The Majorana transpose identities give six constant bilinears and ten
first-derivative spinor matrices in each of four derivative directions.
No microscopic coordinate symmetry of the asymmetric forest is imposed.
The finite derivative has the actual symbol \(i\sin p_\mu\); the exact
difference from its first Taylor term remains, with
\(|p-\sin p|\le|p|^3/6\).

The scalar family includes all 21 curvature pairs and orientation-odd
combinations. Coefficients are determined activity by activity before
periodic summation. An integrated perturbative topological cancellation
is not used to delete a local coefficient. The count is exactly

\[
                        1+6+40+21=68.
\]

These source-free operators exhaust engineering dimension at most four
under the stated actual symmetries. This does not classify all marked
source counterterms by the same 68 coefficients: marked terms remain in
the complete exact remainder with their own declared norm.

The local representatives use one, at most three, and at most seven
sites in the respective sectors. I checked the resulting norm constant:

\[
 \left[
 865e^{b/2}
 +\frac{17280}{b}e^{3b/2+3\rho/2}
 +\frac{14}{3b^2\rho^2}e^{7b/2+6\rho}
 \right]\epsilon.
\]

The exact remainder adds one copy of the original norm. Every higher
fermion degree, original mark, winding activity and thermal sign remains.

**Verdict:** accepted as a complete conditional extraction mechanism with
its displayed radius losses. Its full analytic/local premise is not
proved by the real measurable result in section 2. The two results
cannot yet be composed to award C13.

## 4. Independently replayed exact finite verification

I ran the author's unmodified program:

    python3 -I -B n1/research/stage40_locality_20261124/extraction/verify_covariant_curvature_jet.py

The observed complete quadratic scalar count is

\[
                           171=63+108,
\]

with 63 nonzero and 108 zero monomials. There are 84 ordered matrix
coefficients differing from the exponential of the Abelian sum.
The reversed-word trace identity passed. Arithmetic is exact
Gaussian-integer/rational arithmetic.

This checks the complete finite nonplanar-loop curvature jet and its
normalization. It does not verify the missing analytic locality theorem
or volume-uniform cluster estimates.

## 5. Exact remaining composition problem

Construct the whole compact source density as analytic
background-supported activities in a fixed joint norm, including the
boundary contribution and every external factor. For C12, the relevant
later reference family must also carry each exact compensator through
the same full gauge/fermion connected estimates and scale accumulation.

A corrected positive reference and a finite source-polynomial bound are
useful inputs. They do not imply that separate rough collars factor after
their common fermion integration.

At this review's scope, C12 and C13 remain partial. No points are awarded
for a conditional composition, bookkeeping or the finite certificate.

## 6. Additional independent review: analytic soft weights

Reviewed subsequently:
[analytic_soft_partition.md](../background/analytic_soft_partition.md).
The background agent authored this proof; the coordinating agent
suggested the mechanism. I did not author either part.

The local chord uses the exact operator-norm convention
\(\|1-U\|^2=2-\operatorname{Tr}_{\mathrm{fund}}U\) for SU(2).
Only the 108 boundary-crossing nonforest links involve the four
outgoing coarse links; their twelve coordinates supply the Cauchy
factor \(2^{12}\). No global stationary field enters the weight.

I checked the complex scalar estimate by its two actual cases.
For \(x\ge2k\epsilon\), the argument bound makes
\(\operatorname{Re}z^k\ge0\); for \(x<2k\epsilon\), one has
\(|z|\le1\). The zero argument is immediate separately. Both give
the claimed uniform exponential bound and polynomial bad-weight
majorant.

The moment transfer pays all three gauge coordinates of each link and
all 244 nonforest links of each cell. The displayed Cauchy radius
gives a change of the normalized chord argument exactly
\(1/(2t_0r^2)\). With
\(k=\lfloor t_0r^2/2\rfloor\), this satisfies the scalar lemma and
the factorial/binomial sum is bounded by \(e4^{-k}\). The full result
is therefore

\[
 \mathbb E\prod_{x\in K}\|w_x^{\rm bad}\|_\sigma
 \le[\,2^{12}e^2(eB)^{244}4^{-k}\,]^{|K|},
 \qquad
 \sigma=\frac13\log\!\left(1+\frac{g^2}{432t_0}\right)>0.
\]

Every Taylor coefficient of the local weight is included. This does
not mean that every Taylor coefficient of the normalized expectation
has been controlled: the integral here uses the real lifted law at the
fixed center. The proof correctly distinguishes those statements.
Source decorations may be added only with the full pointwise canonical
and coarse coefficient envelope that the statement explicitly requires.

The weights are a partition of one, but are not idempotent. I checked
the exact discrepancy in equation (19). It prevents substituting these
weights into the earlier hard-label grouping without retaining further
terms. The radius above also depends on the coupling; the theorem does
not claim a fixed-radius ultraviolet sequence.

**Verdict:** accepted as a local analytic-weight and simultaneous
complete-coefficient tail lemma. An exact connected factorization,
normalization control for its marked activities, and the relevant
scale-compatible analytic norm remain open. The C12/C13 verdict in
section 5 is unchanged.

## 7. Additional independent review: the complete strong source bound

Reviewed file:
[complete_strong_source_bound.md](../compensator/complete_strong_source_bound.md),
authored by the coordinating agent. I did not author this compensator
argument. Its new covariance input is the reference theorem I authored;
independent review of that input remains the coordinating agent's
separate responsibility.

The complete Gaussian shift uses the same original-source convention as
the existing interaction algebra. The finite coefficient Gram estimate
applies at the full radius stated there. For a unitary four-spinor charge
matrix, its absolute entry sum is at most eight; the adjoint identity
multiplies this by three, and the bilinear's factor one half gives
exactly \(12h^2\) times the multiplier norm. Submultiplicativity bounds
the full finite exponential, including all saturated terms.

I also checked the sharper local curvature-coefficient estimate used
here. At each real compact center its constant term is at most eight.
All nonconstant coefficients together have norm at most
\(8(e^{12s}-1)\). Their complete sum is thus at most \(8e^{12s}\).
This justifies the factor 48 in the multiplier bound, 576 in the
fine-site collar bound and 46656 for complete side-three cells.
These constants are finite and do not depend on exterior volume or
repeated free-reference depth. They are not claimed small.

The resulting object is a single-collar attachment estimate. Its
covariance attachments can extend the support, and it is not a
factorization of several collars under the common Gaussian. The note
states this essential limitation and retains each exact compensator.

I independently ran the unmodified finite verifier:

    python3 -I -B n1/research/stage40_locality_20261124/compensator/verify_complete_compensator.py

It passed every source subset for three complete twelve-component
controls:

| Physical quadratic form | Source subsets checked | Nonzero source coefficients | Normalized scalar coefficient |
|---|---:|---:|---:|
| Positive | 4096 | 324 | 1 |
| Singular | 4096 | 100 | 0 |
| Indefinite | 4096 | 144 | 9 |

The total is \(12288\) checked source subsets. In the singular control
the full source polynomial survives the vanishing scalar coefficient.
The separate two-site control verifies

\[
       (3/8)^6-(5/8)^{12}
          =-\frac{53037649}{68719476736}.
\]

This is a concrete obstruction to replacing the joint strong-factor
expectation by the product of its individually normalized expectations.
It also explains why a bound for the complete unnormalized polynomial
does not furnish a positive lower bound for its scalar normalization.

**Verdict:** accepted as a complete finite-support source/attachment
estimate, given the independently reviewed reference inputs. It does not
establish the required joint rough-region connected expansion or change
the C12/C13 verdict.

## 8. Final independent review: weighted product contraction and packet scope

Reviewed before the publication freeze:
[weighted_product_contraction.md](../background/weighted_product_contraction.md)
and the [packet README](../README.md). The background agent authored the
weighted proof; the coordinating and extraction agents supplied its
allocation idea. I did not author that argument.

The theorem now explicitly requires a genuine product reference and
reference weights independent of every formal mark included in the
coefficient norm. These are essential hypotheses. A fixed real background
may parameterize the reference, but this does not make it a contraction
for derivatives of that reference.

I checked the complete incidence and normalization calculation. Each
selected label uses a power \(1/(2M)\), while at most \(M\) selected
weighted labels meet a cell. Therefore the integral retains at least
one half of its good weight:

\[
 \int G_x^{\,1-d_x/(2M)}\,d\mu_x
       \le Z_x(1/2),\qquad 0\le d_x\le M.
\]

Dividing by the actual \(Z_x(1)\) gives precisely the ratio appearing
in equation (5), without setting that normalization to one. Its bound
by \(e^\nu\) per union cell is dominated by the product of
\(e^{\nu|A|}\) over selected labels. Globally bounded long labels do not
consume any of the allocated good powers. The count is a label count,
including different labels on identical supports.

The exact Mayer factors remain \(e^{V_A}-1\). Expansion and grouping
over support overlaps therefore give the original component integrals;
no hard-indicator identity is used for a non-idempotent weight. The two
tree bounds use the effective elementary majorant
\(e^{\nu|A|}m_A\). The stated condition

\[
 \sup_x\sum_{A\ni x}e^{(3b+\nu)|A|}m_A\le b/4
\]

thus gives the complete logarithm bound in equation (9). The singleton
sum of the exact \(\log Z_x(1)\) remains in the full scalar logarithm.
Actual background supports must be included in the declared supports;
this bookkeeping does not supply an analytic measure-valued or
inverse-normalizer estimate.

For the 732-dimensional product Gaussian, I checked its exact radial
density and all normalizing factors:

\[
 \frac{s^{365}e^{-s/2}}{2^{366}365!},\qquad
 \mathbb E|\phi_x|^{2k}
       =2^k\,366\cdot367\cdots(365+k).
\]

The conditions \(k\ge366\) and \(r^2\ge8k\) imply
\(1-Z_x(1)\le2^{-k}\). The displayed integer threshold then gives both
\(Z_x(1/2)/Z_x(1)\le e^{b/16}\) and
\(|\log Z_x(1)|\le b/16\). This is an actual local normalization bound
for the auxiliary example, not a normalization claim for the correlated
compact Wilson law.

Differentiating the two scalar functions in equation (17) gives the
stated maximizing powers and both exact maxima. Splitting the allocated
exponent into two equal parts proves equation (18), including its
\(|A|\), \(M\), \(r\), \(p\), \(k\) and interaction-strength factors.
Its global growth hypothesis is stronger than a Taylor estimate on a
bounded good chart and must be checked in an actual application.

The note correctly preserves the remaining bad-weight obstruction:
\((1-G_x)G_x^{-(1-1/(2M))}\) is unbounded as \(G_x\) tends to zero.
The bad region consequently needs its own integrated strong-block
estimate and exact joining identity. The product hypothesis also has
not been verified for the actual correlated compact reference.

**Verdict:** accepted as an abstract complete-coefficient product-reference
contraction theorem, with the stated uniform normalization and weighted
polynomial examples. It is not an application proving C12 or C13.

The README correctly records the supported Wilson score as 36 rather
than the requested 40, distinguishes publication of the prior C07 point
from new milestone credit, and identifies the remaining joint analytic
and compensated connected estimates. Its descriptions of the real
support theorem, conditional 68-operator extraction, all-compact
reference, source saturation and finite verification counts agree with
the reviewed scopes. No additional correction is required by this final
review.
