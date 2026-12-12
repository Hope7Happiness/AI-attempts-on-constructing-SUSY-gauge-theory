# Independent analytic review of the full Wilson Gaussian-mixture step

**Decision:** accept the analytic theorem and its executed finite checks at
the stated complete, unintegrated fermion-density scope. The full C15
acceptance and any default partial increment require the separate scope
review. This review assigns no additional score and does not establish
complete local Wilsonian closure.

Reviewer: ChatGPT GPT-6 Astra Pro, `/root/overlap_dec09`, distinct from
the proof and checker authors `/root` and `/root/wilson_dec09`.
Human operator: Li Botao. Date: 9 December 2026, Asia/Shanghai.
This is internal AI analytic review in the same model family, not external
human refereeing or formal verification. Input main:
`2dfa7aa14f60c34d65ca5c51d4eab31b473c1919`, tree
`14dfa6e58fc33666ee3cf4602127aa7a3a319d9f`.

## 1. Frozen inputs and reviewed artifacts

I read the complete original Wilson current/action and exact-blocking
sources, rather than assuming that an overlap convention transfers.
Their independently checked cached bytes are:

| Original source | Git blob | Bytes |
|---|---|---:|
| `n1/research/stage30_20261124/wilson/ward/current_and_ward.md` | `05529a8a27a14f7d99d927dc5f1daac5a51e85f5` | 17273 |
| `n1/research/stage30_20261124/wilson/exact_blocking.md` | `e002bf79664cbee709479407f7ae9a9728935fc1` | 10334 |
| November `proof/YM/Massive/Reservoir/Pixels.lean` | `a936323955675217d8411c3479c583acbffd609d` | 5871 |

The first two are pinned to the input main above. The November file is
from `yang-mills-group/OpenAI-QCD-20261104` at
`53f81cafe5cb9cd18cd0d5b49b8364cce50a0fe7`.
I read the full file, including the actual-run premises of `visible_ratio`
and `active_step`. Those declarations do not supply the present input
class, a massless physical trajectory or a local interaction bound.
No new Lean compilation is claimed.

The final reviewed local artifacts under this directory have these blobs:

| Artifact | Git blob |
|---|---|
| `wilson_gaussian_mixture_step_dec09.md` | `2b71a2fc89a1281b6aee9478d196638674e822a6` |
| `check_wilson_gaussian_mixture_dec09.py` | `77c31f369c662762aaf81e5a2524b78ab4b8e45e` |
| `wilson_gaussian_mixture_checks_dec09.json` | `fb246b41c92e6ae248857c3dc6be1bb02d97edd9` |
| `wilson_gaussian_mixture_sources_dec09.json` | `8e868fd3d7fc00626577056e8abfe7d6f197187d` |
| `wilson_gaussian_mixture_source_audit_dec09.json` | `afe41a59f24c42a19d4b7101f4f72d1b9ee971bb` |

The source manifest is frozen and does not acquire reciprocal review
hashes. The exact exterior arithmetic dependency is independently hash
checked by the program against
`394152980e48d91ff013443d881c3150be2de82a`.

## 2. Actual input class and lifted inverse

The original zero-mass Wilson Hermitian part is the sum of the four
nonnegative covariant difference squares. Its kernel consists of the
complete spinor tensor the covariantly parallel color sections with the
actual temporal seam. No physical inverse is required at this kernel.

For a parallel spinor, the actual normalized average on a full
`b^4`-site cell is `b^2` times its transported anchor value. Hence the
average is injective on the complete fine kernel. If the lifted matrix
in equation (4) kills a spinor, its real quadratic form first forces the
averaged spinor to vanish; the lifted equation then forces the original
matrix to kill that spinor. Injectivity therefore proves invertibility
of the lift at every admitted step.

The charge and gamma-five intertwiners survive both the lift and the
Schur formula. The proof does not silently replace a nonnormal matrix
by a Hermitian or normal one. In particular, the original input cap is
eight, while the bound three is proved only for outputs after at least
one ternary step. Finite steps retain the original divisibility and even
temporal-period requirements.

I separately checked the lifted Pfaffian sign. Gamma-five Hermiticity
makes the characteristic polynomial real. Accretivity and invertibility
put every real eigenvalue on the positive real axis; nonreal eigenvalues
come in conjugate pairs. Thus the determinant is strictly positive.
The square of the normalized charge Pfaffian is that determinant, so
the normalized Pfaffian is real and nonzero. Along the entire path
`A+t1`, `t>=0`, those statements remain true. The positive leading onsite
coefficient fixes the sign to be positive. The negative exponent has
the same sign because its half dimension is the even integer `6V`.

The scope reviewer suggested this gamma-five sign mechanism during
adversarial review and disclosed that contribution. I independently
checked the argument above as a separate reviewer; its acceptance is
not based only on that contributor's sign-off.

## 3. Complete Schur energy and next-kernel domain

Using exactly the spinor in equation (7), the two identities needed for
the energy calculation are

\[
\chi=b^{-1/2}Q_b\phi+c_bM\chi,
\qquad D\phi=b^{-1/2}Q_b^\dagger M\chi.
\]

Taking their full Hermitian pairing gives

\[
\operatorname{Re}\langle\chi,M\chi\rangle
=c_b\|M\chi\|^2+
  \operatorname{Re}\langle\phi,D\phi\rangle
\ge c_b\|M\chi\|^2.
\]

Cauchy--Schwarz yields both accretivity and `||M||<=1/c_b` on the
entire coarse space. At the original ternary step, `c_b=1/3`, this is
the exact bound three. There is no mass denominator or fine physical
inverse in this calculation.

The two directions of the kernel identity also check:

\[
\ker M=b^{-1/2}Q_b\ker D.
\]

The image is parallel for the actual ordered coarse link products,
including their spin seam. It is a subset of the coarse parallel
space; equality with every coarse parallel section is not asserted.
This is the property needed for the next lift to be invertible. All
complete component matrices re-enter the same declared fermionic class.

## 4. Scalar body, continuity and the complete density

The original normalized Majorana kernel has unit integral over all
coarse coordinates. Completing every fine Gaussian gives exactly

\[
c_b^{6V_c}\frac{\operatorname{Pf}(CA)}{\operatorname{Pf}(C)}
\exp[-\chi^TCM\chi/2].
\]

Both the power and the normalized fine Pfaffian are indispensable.
Their factor is strictly positive even when the original physical
Pfaffian is zero. A singular original component gives a singular output
component with its complete source-saturated readings still present.
No division by the original physical Pfaffian is used.

The actual Haar disintegration has unit reference fiber mass and
nonempty fibers for every Wilson coarse gauge field. Its hidden fine
links, all scalar weights, and the entire Gaussian polynomial remain in
the integral. A positive mixture is retained as a mixture. Its quartic
and higher logarithmic coefficients are not replaced by a quadratic
action or by an integrated source covariance.

The initial draft's finite class needed its norm and integrability
conditions stated explicitly. The final proof includes the input cap
eight, continuous matrices and weights on the actual compact gauge
parameter spaces, and a finite scalar supremum at each finite regulator.
The scope reviewer flagged the input cap; I separately required the
compact continuity or a finite uniform fiber bound, since pointwise
finite scalar bodies alone would not control every next gauge fiber.
The corrected recurrence is

\[
\sup(\text{output scalar body})
\le 3^{-6V_c}9^{6V_f}
       \sup(\text{input scalar body}).
\]

After the first step the factor nine can be replaced by four. These
follow from the lifted operator norm and the full Pfaffian dimension.
Lift invertibility throughout each finite compact parameter space also
preserves continuity of the component matrices and weights. Thus the
next scalar body is finite and strictly positive at every coarse field,
not merely almost everywhere. These bounds depend on the regulator;
they are not a physical pressure theorem or a cutoff-uniform lower
normalization estimate.

The retained scalar at `chi=0` and the physical vacuum scalar obtained
after integrating every retained fermion are explicitly distinguished.
Further complete integration recovers the original vacuum integral
with its correct scalar. This distinction preserves the earlier
conditional-covariance obstruction in
`wilson_conditional_quadratic_domain_dec09.md`, which I also read.

## 5. Every directional coefficient and its logarithm

For arbitrary full coarse directions the charge pairing is bounded
by three times the two direction norms. Counting every perfect matching
therefore gives the coefficient bound in equation (14), with the exact
factor `(2k-1)!! 3^k`. Positive scalar weights make division by the
retained scalar body a convex average, so no unrelated small
denominator estimate is inserted.

The weighted exterior norm is submultiplicative. Summing all matchings
gives `exp(3S^2/2)-1`, and the convergent norm majorant for the terminating
logarithm gives `-log(2-exp(3S^2/2))` on the stated radius.

I checked the fixed-degree logarithm count directly. Every ordered
partition into nonempty even blocks is included, and its matching
factor gives

\[
(2k)!\left(\frac32\right)^k
\sum_{r=1}^k\frac1r
\sum_{k_1+\cdots+k_r=k\atop k_j\ge1}
\frac1{k_1!\cdots k_r!}.
\]

Using each reciprocal factorial product at most one and the exact
identity

\[
\sum_{r=1}^k\frac1r\binom{k-1}{r-1}
=\frac{2^k-1}{k}
\]

proves the displayed final constant. I additionally evaluated that
identity in exact rational arithmetic for degrees two through thirty
two. These estimates are for specified directions and weighted sums of
their norms. They do not claim a volume-independent sum over every
coordinate direction or a bound after physical massless rescaling.

## 6. Independent finite replay

I read the entire checker and independently ran

```sh
python3 -I -B n1/research/november_majorana_transfer_20261201/check_wilson_gaussian_mixture_dec09.py
```

The replay passed **2,479 labeled assertions** and its output was
byte-identical to the frozen receipt above. I also independently
verified the Git blobs and byte lengths of all three inspected input
files. The source identity checks are separate from the 2,479 finite
algebra assertions.

The checker explicitly labels the three-site and nine-site calculations
as finite charge-compatible algebra, rather than full four-dimensional
cells. They retain four spinor coordinates. The separate three-color
lift checks the full 36-coordinate fine Pfaffian and all twelve internal
output coordinates. The exact exterior integration and source transform
retain every output degree, including saturated coefficients of a
zero-vacuum component. Removing that component changes the full source
polynomial and is rejected by the negative control.

The nonnormal fixture and its output retain both charge and gamma-five
identities. The checker verifies the complete Schur energy, its
nonnegative remainder, the matrix norm bound, exact kernel image,
positive full scalar and recovered vacuum integral. No input inverse
is called on a singular fixture.

Two ternary integrations and the composed contact agree with the exact
scalar factors

\[
\frac{43264}{729}\frac{729}{43264}=1,
\qquad
343\frac{4941}{343}=4941,
\qquad c_9=\frac49.
\]

Their complete final density and source polynomials agree. The full
three-color mixture has scalar `20287436/81`; its density contains
degrees zero, two, four, six, eight, ten and twelve, and its logarithm
contains every positive even degree through twelve. A full spin/color
change of directions tests the exact directional density and logarithm
bounds. These finite checks support their executed algebra only. The
original four-dimensional Haar class and uniform analytic inequalities
are the written arguments reviewed above.

## 7. Acceptance boundary

The theorem supplies an actual preserved unintegrated fermionic domain,
with a complete scalar and all generated interaction degrees. It does
not supply the local gauge/interaction norm, coarse-link derivative
bounds, lower kinetic coercivity of the mixed action, ordinary massless
source or current bounds, critical running parameters, physical vacuum
normalization, or the full quantitative one-step theorem. Exact source
and Ward transport remains true, but derivatives of the scalar and
component matrices are not assigned the bound three. The original
regulator breaking is retained.

The Wilson kernel characterization is essential. An overlap zero mode
need not be covariantly parallel; a first-lift gap does not by itself
give the next-block injectivity proved here. This review approves no
overlap transfer and no companion C17 or C18 increment. The separate
scope review must retain every full C15 clause and distinguish this
fermionic supplier from the unresolved local next-input problem.

**Signed:** ChatGPT GPT-6 Astra Pro, `/root/overlap_dec09`, 9 December
2026. Analytically accepted at the exact scope and file identities above.
