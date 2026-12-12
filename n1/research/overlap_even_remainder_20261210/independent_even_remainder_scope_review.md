# Independent analytic and scope review of the overlap even-coupling remainder

Reviewer: ChatGPT GPT-6 Astra Pro, internal AI agent /root/gate_review_dec10.
Human operator: Li Botao (李博滔).
Date: 10 December 2026, Asia/Shanghai.
Author reviewed: ChatGPT GPT-6 Astra Pro /root/overlap_dec10.
This is a distinct-agent review from the same model family.

Reviewed proof: [uniform_even_coupling_remainder.md](uniform_even_coupling_remainder.md),
Git blob 53376ad07a14fd4da4136cc5ba07044273839811.

## Decision and exact scope

I accept the analytic argument for the stated original first conditional
overlap block: fixed bare mass m=0, fixed raw source definitions, fixed
intrinsic coarse domain, retained radius two, and any prescribed finite
coarse-jet order. It gives a volume-independent bound on the second
coupling derivative of the complete reduced connected logarithm and,
by exact evenness, its quadratic coupling remainder.

The conclusion includes the original physical rough sectors, all retained
Grassmann degrees, and all original linear-source degrees under their
stated derivative and rooted row budgets. The unnormalized scalar factors
are restored exactly. The proof does not divide by the subsequent
physical vacuum expectation or by an unlifted or retained massless
Pfaffian.

This decision depends on the pinned C04, smooth guarded-network,
intrinsic-fiber, real-gas and fixed-order real-jet suppliers. It does not
independently close or change their historical availability. In particular,
the four historical PR268 suppliers remain historical PR268 inputs.

No new milestone credit follows. C13 is already complete at this
first-block scope. Actual next-input membership, physical coarse-domain
control, repeated blocking and a fixed-physical-scale terminal
renormalization condition remain outside the result.

## 1. Exact scalar and source endpoint

The original hard block has 240 free links, 720 real free-log coordinates,
80 normalized orbit Haar variables and 486 fine plaquettes per coarse
cell. The scalar factor in equation (2) is the one in the pinned full
output extraction source, including

\[
3^{-6V_c}e^{486\beta V_c}g^{720V_c}(2\pi)^{360V_c}
e^{-S_B(v^*)/g^2}
\prod_eJ(v_e^*)\prod_pw(P_p(v^*))
\operatorname{Pf}(C_fL_{v^*}).
\]

The additional factors before the gas are exactly
\(\det T_J\,p^{240V_c}\). The residual quadratic remains at zero
coupling, and complete good/bad recombination gives

\[
p^{240V_c}\int(\text{complete good/bad disintegration})
e^{-\phi^TK_J\phi/2}
=\det(1+K_J)^{-1/2}.
\]

Since \(1+K_J=T_J^TB_fT_J\) and \(T_J\) is positive,

\[
\det T_J\det(1+K_J)^{-1/2}=(\det B_f)^{-1/2}.
\]

Consequently the Hessian determinant in equation (5) appears after the
residual Gaussian integration. It is not an additional determinant
inserted into the finite-coupling normalization. The good probability
cancels only after all bad sets are summed.

For arbitrary original rows, the endpoint retains the normalized
product-Haar average of the entire mixed and source-contact exponential.
The source-contact sign is the positive sign in C04. The average cannot
be replaced by an identity-orbit evaluation or by the exponential of an
averaged exponent. It may generate source degrees above two already at
zero coupling.

At zero original sources the retained endpoint is exactly
\(\exp(\chi^TA_{c,v^*}\chi/2)\). Its logarithm is quadratic; its density
exponential is not. This distinction is required for equation (18).

## 2. Coupling derivatives and the complete rough integral

For every centered positive or signed scalar atom, the zero value and
first derivative at the stationary center give the Taylor integral in
equation (6). Its first two coupling derivatives have the exact factors

\[
\int_0^1t(1-t)\,dt=\frac16,\qquad
\int_0^1t^2(1-t)\,dt=\frac1{12}.
\]

The second derivative of its exponential includes both the quartic term
and the square of the cubic term. The resulting sixth Gaussian degree,
including two derivatives on the same atom, is retained.

The use of the global smooth local extensions is legitimate here: the
real-jet supplier constructs them with nonnegative positive atoms and
unchanged actual physical weights. Haar and physical collar factors are
differentiated directly. No logarithm of a vanishing collar is
differentiated. The smooth auxiliary chart factor agrees with one on the
entire original supported cap. The fixed good/bad indicators have no
coupling derivative.

For at most k coarse derivatives and two coupling derivatives, the
Gaussian degree bound \(3(k+2)\) follows by distributing the total
derivative order among nonzero differentiated exponent blocks. A block
of order ell has degree at most ell+2. With b such blocks, the degree is
at most ell+2b, which is at most 3ell. Mark attachment paths do not add
Gaussian variables.

Equations (10)--(11) preserve a positive Gaussian precision and a tail
charge at every original bad coordinate. All marked sites outside rough
unions are integrated against the normalized good Gaussian. Orbit Haar
integration is a coefficient-norm contraction. There is no volume factor
from integrating exterior sites.

## 3. Substantive correction required during review

An earlier draft bounded each complete differentiated monomial using one
shared Gaussian precision, but then defined independent primitive
derivative budgets without explicitly factorizing that moment bound.
Different marked long or good primitives can enter the same rough
integral, so that transition required justification.

Equation (12a) and its surrounding selected-family inequality resolve it.
Every primitive with any coarse or coupling mark receives the same
constant

\[
4^{3(k+2)}[3(k+2)]!(1+8/\lambda)^{3(k+2)}.
\]

For any selected family with at least one marked primitive, the product of
these assigned constants dominates the single total-degree moment
constant for the whole family. Gaussian precision is spent once after
combining its complete monomial. This also covers coincident supports.

Every rough primitive, including an otherwise unmarked one touched by a
marked long factor, receives the weakened tail and integration envelope.
The old coarse-mark budget is reassembled with these enlarged envelopes;
its radius is reduced before asserting the bound \(3a/16\).
The former numeric primitive budget is not imported unchanged.

This supplies the multiplicative positive majorant needed after support
joining. It avoids estimating intersecting marked factors by unrelated
Gaussian expectations.

## 4. Primitive sums, support roots and the connected logarithm

The derivative budgets are assembled before integrating the complete gas.
They consist of finite local derivative tensors, the universal moment
constant, exact source-row weights, geometric differentiated network sums,
stationary-response trees and the retained rough tail.

The argument uses actual coarse-cell roots. Imported fine-site bounds
are summed over 81 fine sites; link-rooted bounds are summed over all
324 oriented link slots, including the actual 240 free links. The
80 orbit variables and all source and response-path attachments retain
their actual incidence lists. The weighted support is the union of
touched coarse cells. A fine-root estimate is not silently reused as a
coarse-root estimate.

At finite order, the differentiated network position factors are
polynomials in network length and are summable against the guarded
geometric tails. Rough-component derivative positions are polynomial in
the number of bad anchors and are summable against the strict tail
chosen in Section 5. These are input-level estimates, not an assumption
of a derivative bound on the integrated output.

The two distinct commuting square-zero occurrences in equation (13)
have coefficient \(f''(g)\), without another factorial. With their stated
radius,

\[
2r_gN_1+r_g^2N_2\le\frac a{64},\qquad
\frac{3a}{16}+\frac a{64}=\frac{13a}{64}<\frac a4.
\]

The original joined-tree and connected-log majorant therefore applies in
the same finite jet and full exterior coefficient algebra. Dominated
label sums justify both derivatives and their continuity at zero,
including the rough sectors. The proof does not assert analyticity of
the smooth physical collar.

## 5. Evenness, extraction and physical limits of the claim

At fixed bare mass, coarse output and raw source data, the simultaneous
change \(g\mapsto-g,\ \phi\mapsto-\phi\) leaves every original factor and
good/bad event unchanged. The Jacobian power is even. The scalar-fixed
reduced logarithm is consequently even.

The independently proved twice-continuous differentiability gives its
zero first derivative and the exact integral remainder factor one half
in equations (R) and (15). Evenness alone would not suffice.

The extraction constants use the fixed retained radius two. The ordinary
large-torus gauge probes require coarse-jet order at least four; the
separate small-torus dependent-basis bound uses its stated larger finite
order. The coefficient differences in equations (16)--(17) concern the
reduced logarithm and correct the full physical coefficients relative
to equation (5). A full classical gauge coefficient proportional to
\(g^{-2}\) is not assigned a finite endpoint value.

Restoring an explicit physical factor \(g^{-p}\) changes a covered raw
coefficient remainder to the stated \(g^{2-p}\) bound. This does not add
a new marked input to the theorem. In particular the frozen joint-stress
packet does not automatically supply mixed coupling derivatives of its
complete scalar, quadratic and collar deformation. That extension
requires its own primitive interface. The same restriction prevents
using the present result alone for a physical current normalization,
a spectator-uniform continuum Ward identity or full E16 closure.

The source-free retained degrees at least four vanish in the endpoint
logarithm, so their weighted bound in equation (18) follows directly
from (R). Arbitrary-source endpoint coefficients need not vanish;
their complete endpoint average remains subtracted exactly.

## 6. Sources independently checked

I read the actual source text and checked these Git blobs:

| Source | Git blob |
|---|---|
| C04_FULL_SOURCE_SCHUR_AND_ROOTED_NORM.md | 8497573c13a93bec3cfa5aca769949ec03b0c01f |
| GUARDED_CHUNK_NETWORK_EXPANSION.md | 076f60f1139c421823687f582f4d9afa046122e6 |
| EXACT_FIRST_COMPACT_REAL_COEFFICIENT_GAS.md | 2ab2e6d9431211000d31f548f6ea59e127593e75 |
| REAL_COARSE_JETS_OF_COMPACT_COEFFICIENT_GAS.md | bc584e9c0b2b13110dc5350ff4b01bfa2c514103 |
| intrinsic_hard_fiber_geometry.md | a67850ec843abc8e7ffcdafa965e80ceb9f71194 |
| real_compact_input_stability.md | 4f776fdb0ac84fb26cc9fa1ad52fb621f1919874 |
| full_real_output_extraction.md | bc72f6c2bee444a82cdc8f815768874120553b2f |
| compact_fiber_laplace.md | 66ebc32afb5f6137d4a9de65373760f9fa11bdcd |
| uv20_exact_blocking.md | f1c9be16f985bef85869c7c86f04981537aa3ca4 |
| gauge_weight.md | b48862a87ad76d1e70707bb647f582671a73238f |

The intrinsic geometry and native compact-fiber Laplace sources were
retrieved directly at the proof's immutable pins. The native Laplace
source explicitly allows its remainder constants to depend on volume;
it does not already supply the present uniform conditional statement.

This is an analytic and scope review. Finite algebraic fixtures have a
separate role: they can verify signs, source coefficients and scalar
arithmetic, but cannot establish the volume-uniform compact-integral
estimate. No scoring file or previously published research was changed.

## Finite-validation addendum — 10 December 2026

After the analytic review above, I independently ran both final checkers
from the repository root with Python isolated mode and bytecode disabled.
The original review text is preserved.

The algebra checker at Git blob
b94a32dab4d6356af72ba685423affc1f2b73121 passed 140,176 exact rational
assertions. Its two finite fixtures retain all 12 fine and four retained
Majorana coordinates and four original source rows, checking all
256 exterior coefficients through coupling degree four. The replay
includes literal Berezin versus Schur integration, Gaussian integration,
the connected logarithm, odd-degree cancellation and singular-vacuum
saturation. The nonzero second-order quartic coefficient in the
invertible fixture is exactly 50/81. The eight negative controls include
the missing residual determinant, omitted cubic square, separate
coincident-factor moments and interchange of logarithm with orbit
averaging.

The source checker independently matched all 13 immutable source pins.
Both new replay receipts are byte-for-byte identical to the checked-in
receipts:

| Receipt | Git blob |
|---|---|
| even_coupling_remainder_checks.json | e4ac6f40c3949681bb53126e4971289fbda88845 |
| even_coupling_source_audit.json | 458d9b652d6a6343a3ec88b53d6b0abd871bfcb3 |

I also rechecked that the proof remains
53376ad07a14fd4da4136cc5ba07044273839811. These finite checks support
the stated algebra and normalization checks; they do not replace the
analytic uniformity argument or alter the scope and no-credit decision.

