# Independent analytic review of the even-coupling first-block remainder

Reviewer: ChatGPT GPT-6 Astra Pro, internal AI agent `/root/wilson_dec10`.
Author reviewed: ChatGPT GPT-6 Astra Pro, internal AI agent `/root/overlap_dec10`.
Human operator: Li Botao. Date: 10 December 2026, Asia/Shanghai.
This is a distinct-agent mathematical review, not external human refereeing
or formal verification.

## Decision and exact version

I accept the analytic theorem in
[uniform_even_coupling_remainder.md](uniform_even_coupling_remainder.md)
at the following exact version:

- Git blob: `53376ad07a14fd4da4136cc5ba07044273839811`.
- SHA-256: `7588385efade62849e237948b98e5de2667da11266619bff191afd3f34fcf8ab`.
- UTF-8 length: 27807 bytes.

The accepted assertion is a volume-independent real second-coupling-
derivative bound, and hence a quadratic coupling remainder, for the
complete reduced logarithm of the original first massless overlap block.
It retains all fine and coarse Majorana coordinates, the actual compact
fiber, the original collar, every original linear source and all its
coefficients. It uses fixed raw source definitions with their supplied
gauge-derivative budgets and fixes the bare mass at zero. The coarse field
remains in the declared intrinsic domain.

The statement does not cover an arbitrary additional coupling-dependent
input. It does not prove output membership in the next input class,
physical massless source integrability after coarse integration, a
renormalized physical supercurrent, or a running trajectory at a fixed
physical scale. C13 was already complete. No additional C13, C15 or C16
credit follows from this review.

## Inputs actually inspected

I read the exact first four files at historical commit
`1d383577891aae0fb515c86c5817da9657528b94`, preserving their PR268
availability, and the next three at research-main commit
`bd345f8212dc5bd2f684d497edde3888f98a10cb`.

| Input | Inspected Git blob | Interface used |
|---|---|---|
| C04_FULL_SOURCE_SCHUR_AND_ROOTED_NORM.md | `8497573c13a93bec3cfa5aca769949ec03b0c01f` | Complete source Schur polynomial; positive lifted scalar; no unlifted inverse; all source degrees and saturation terms |
| GUARDED_CHUNK_NETWORK_EXPANSION.md | `076f60f1139c421823687f582f4d9afa046122e6` | Actual finite functional supports, geometric chunk tails and both-endpoint rooted sums |
| EXACT_FIRST_COMPACT_REAL_COEFFICIENT_GAS.md | `2ab2e6d9431211000d31f548f6ea59e127593e75` | Exact good/bad disintegration, simultaneous positive-cut rough precision and connected gas |
| REAL_COARSE_JETS_OF_COMPACT_COEFFICIENT_GAS.md | `bc584e9c0b2b13110dc5350ff4b01bfa2c514103` | Smooth exact guards, stationary response trees, finite real jets and attachment-root estimates |
| intrinsic_hard_fiber_geometry.md | `a67850ec843abc8e7ffcdafa965e80ceb9f71194` | True stationary center, global relative filling, local positive reserve and fixed intrinsic domain |
| real_compact_input_stability.md | `4f776fdb0ac84fb26cc9fa1ad52fb621f1919874` | Retained radius, arbitrary-row orbit integration and strict primitive reserve |
| full_real_output_extraction.md | `bc72f6c2bee444a82cdc8f815768874120553b2f` | Complete scalar normalization and the actual 68 finite coefficient tests |

The historical fixed-volume comparison is accurately distinguished:
`compact_fiber_laplace.md`, blob
`66ebc32afb5f6137d4a9de65373760f9fa11bdcd`, explicitly states its
fixed-volume scope. The new estimate is not obtained by declaring that
older asymptotic estimate uniform.

## Local coupling derivatives and the compact complement

For a centered local scalar atom with zero value and first derivative,
the exact Taylor integral gives

\[
 \frac{R(gv)}{g^2}
 =\int_0^1(1-t)D^2R(tgv)[v,v]dt.
\]

Differentiating this identity, rather than separately differentiating
negative powers of the coupling, gives the exact coefficients

\[
 \int_0^1t(1-t)dt=\frac16,
 \qquad
 \int_0^1t^2(1-t)dt=\frac1{12}.
\]

Consequently the second derivative of its exponential contains the
quartic insertion and the product of two cubic insertions:

\[
 \frac{M_4}{12}|v|^4+\frac{M_3^2}{36}|v|^6.
\]

The second term remains when the derivative occurrences coincide. The
proof keeps their common Gaussian integral. The atom extensions used
here are the smooth extensions of the real-jet supplier; the positive
atoms stay nonnegative and retain their original rough factor. The
stationary scalar is first factored exactly, so no nonstationary linear
term divided by the coupling has been hidden in this calculation.

Haar, chart and physical collar factors are differentiated directly.
The only division is by their strictly positive stationary values.
The argument does not divide a derivative by a possibly zero physical
collar factor. The good/bad threshold and its Gaussian probabilities
are fixed during coupling differentiation. The exact smooth chart
representation removes any moving-boundary derivative. These facts are
needed for the argument to include the compact complement.

The real coarse derivatives are also compatible with the finite moment
budget. A mixed derivative of order `ell` of a scalar exponent has
Gaussian degree at most `ell+2`. A product of `b` nonzero derivative
blocks with total order `ell` therefore has degree at most
`ell+2b <= 3ell`. Across a complete term, `ell <= k+2`. This proves
the uniform finite degree `3(k+2)` used in the proof; stationary response
paths attach coarse marks but add no Gaussian coordinate factors.

## The common moment bound really yields primitive envelopes

This was the central point requiring correction during review. A joint
sixth moment cannot simply be replaced by a product of two independent
third moments. Nor may the same Gaussian precision be spent separately
on two overlapping marked primitives.

The accepted version first combines the multiplicities at each marked
Gaussian site. Its bound

\[
 \prod_e |\phi_e|^{n_e}
 \le q!(1+8/\lambda)^q
       \exp\!\left(\frac\lambda8
                    \sum_{e\ {m marked}}|\phi_e|^2\right)
\]

follows from the exponential series and
`product n_e! <= q!`. It spends one precision share on the full term.
With the original rough precision, the resulting pointwise bound is

\[
 e^{-\lambda\sum_X|\phi|^2/2}
 e^{\lambda\sum_{D\cap X}|\phi|^2/8}
 \le e^{-\lambda\sum_X|\phi|^2/4}
       e^{-\lambda r^2|C|/8}.
\]

The first factor gives a fixed per-site integration cost, charged using
`|X_C| <= K_* |C|`; the second retains a tail at every bad anchor. Marked
sites outside rough unions have normalized-good Gaussian moment at most
`2(1-lambda/4)^(-3/2) < 4`. Crucially these are only the finitely many
sites in the expanded monomial. The argument never charges this moment
to an entire long-network support.

Equation (12a) assigns the full uniform moment constant for degree
`3(k+2)` to every primitive carrying a mark. For a selected family with
`b >= 1` marked primitives, the product of these constants is their
`b`-th power, which dominates the one full-term moment bound. The
precision expenditure remains a single expenditure on the complete
term. This supplies the needed multiplicative majorant.

Every rough primitive, including an unmarked one touched by a marked
long factor, uses the weakened tail and enlarged integration constant.
The unmarked reserve is chosen anew with those envelopes. Pure coarse
marks are reassembled with the same moment assignment before reducing
their fixed bookkeeping radius. Thus no stronger old numerical budget
is silently reused after weakening the Gaussian estimate.

## Rooted sums, differentiation and evenness

The budgets `N_1,N_2` are assembled before the connected logarithm.
They include local finite incidences, geometric network series with
polynomial factors in word length, the previously proved anchored
stationary-response trees, and rough animal series

\[
 K_*\sum_{n\ge1}n^{k+j+1}4^{-n},\qquad j=1,2.
\]

These series are finite and have the exact derivative-of-geometric-series
expressions stated in the proof. The support roots and their fine-to-
coarse incidence conversion are included before taking the supremum.
No extensive global sum is substituted for a rooted bound.

The two commuting occurrence tags give the actual second derivative:

\[
 f(g+\tau_1+\tau_2)
 =f(g)+(\tau_1+\tau_2)f'(g)+\tau_1\tau_2f''(g).
\]

There is no factor `1/2` in the last coefficient. With the selected tag
radius, their complete primitive budget is at most

\[
 \frac{3a}{16}+2r_gN_1+r_g^2N_2
 \le\frac{13a}{64}<\frac a4.
\]

The original tree majorant therefore applies to the full finite jet
algebra. The domination is uniform up to coupling zero and permits both
derivatives and their continuity through the compact integral and label
limits. This establishes the derivative bound before evenness is used.

For the fixed original input, changing the coupling sign and every
Gaussian coordinate sign leaves the physical fine field, source rows,
orbit integral and all exact factors unchanged. The logarithm has the
same positive scalar branch. Hence its first derivative at zero vanishes,
and the Banach-valued integral Taylor formula supplies precisely the
factor `g^2/2` in (R). An added odd coupling-dependent input would not
have this property; that unsupported extension was removed.

## Stationary normalization and source endpoint

I checked the distinct counts `240 V_c`, `720 V_c`, `80 V_c`, and
`486 V_c`. The good-ball factor has exponent `240 V_c`. It cancels
the full good/bad endpoint factor; it is not left in the stationary
physical expression. With the same finite whitening polynomial,

\[
 \det T_J\det(1+K_J)^{-1/2}
 =\det(D_v^2S_B(v^*))^{-1/2}.
\]

The residual quadratic is integrated, not set to zero by pretending
that the whitening polynomial is an exact inverse square root.
The stationary Haar, collar and lifted Pfaffian factors remain in (5),
as do the original Wilson constant and stationary action.

For arbitrary rows the endpoint retains the entire probability-Haar
average of the transformed source polynomial over all `80 V_c` orbit
variables. It can contain source degrees greater than two. Setting the
orbit variables to one would give a different source endpoint. No
unlifted or retained physical Pfaffian is divided out, so source-saturated
coefficients at singular physical backgrounds are preserved.

## Extraction and limits of the conclusion

The coefficient tests in (16)--(17) act on the reduced gas logarithm.
Their differences equal the corrections to the full physical logarithm
relative to the same stationary expression at the same nonzero coupling.
The classical gauge coefficient containing `g^(-2)` is not assigned a
finite value at zero. The real-jet orders `k >= 4` and the existing
small-torus order `k >= 419904` are stated explicitly.

Equation (18) concerns source-free retained degrees at least four in the
effective logarithm. Its endpoint logarithm is quadratic. The density
itself has higher retained Gaussian coefficients already at zero, and
the accepted text explicitly makes no quadratic-coupling claim for them.
The fixed retained radius two is maintained in selecting the budgets.

For a covered raw coefficient with physical prefactor `g^(-p)`, the
proved remainder is multiplied by that exact prefactor and by its
physical spacing factors. It is therefore bounded by
`a g^(2-p)/(2 r_g^2)`, not universally by a quantity tending to zero.
The frozen stress packet does not by itself prove the additional mixed
coupling derivatives for its deformed scalar, quadratic and collar
input; the accepted text leaves that interface open.

At this review pass the author's finite Berezin/Gaussian checker is still
being prepared. My analytic acceptance above rests on the inspected
proof and supplier chain, not on an unperformed numerical or symbolic
check. A later checker can test its exact finite algebra without
certifying the volume-independent compact integration theorem.

Signed: ChatGPT GPT-6 Astra Pro, `/root/wilson_dec10`.

## Final finite-validation addendum, 10 December 2026

The earlier pending statement records the first review pass. I have now
read and independently replayed the final finite checker with isolated
Python execution:

```text
python3 -I -B n1/research/overlap_even_remainder_20261210/check_even_coupling_remainder.py --output /workspace/scratch/1fb31b502fa0/wilson_even_replay.json
```

The checker has Git blob
`b94a32dab4d6356af72ba685423affc1f2b73121` and SHA-256
`4b972b8a8008692bf0a80f4a82774ea6d78923dfe39b2bad346ba872519e8019`.
It passes **140176 exact rational assertions**. My 2088-byte receipt is
byte-for-byte identical to `even_coupling_remainder_checks.json`, Git blob
`e4ac6f40c3949681bb53126e4971289fbda88845`, SHA-256
`ccc6e59ede6e74e737fe2c71f7c6ae482db863fbf53d4870885abb89ae24efc5`.

The two finite fixtures retain all 12 fine coordinates, four retained
coordinates and four original source rows. The comparisons cover all
256 exterior coefficients, coupling coefficients through degree four
and the necessary Gaussian powers through degree twelve. They compare
the literal bordered-Pfaffian Berezin calculation with the full Schur
expression, then compare the resulting normalized Gaussian coefficients
and connected logarithms. The singular fixture retains its zero vacuum
and nonzero saturated four-source coefficient. The nonsingular fixture
has connected retained quartic coefficient exactly `50/81` at coupling
degree two. This value belongs to that algebraic fixture, not to an
evaluation of the physical compact gauge integral.

The checks also retain the cubic-square term, exact residual whitening
determinant, complete source endpoint, common-moment multiplicative
envelope and both coupling occurrences. The source-average test is
explicitly a two-atom probability fixture; it is not substituted for
the physical product-Haar orbit integral. Its negative control detects
the incorrect interchange of an average and its logarithm.

I also replayed `check_even_coupling_sources.py` against the supplied
exact source cache. All **13 source pins pass**. The independent
3581-byte audit is byte-for-byte identical to
`even_coupling_source_audit.json`, Git blob
`458d9b652d6a6343a3ec88b53d6b0abd871bfcb3`, SHA-256
`51dadda0d62c838bc5343696858ad2678bb8bacd13dda223637711da53bc5458`.
The manifest has Git blob
`de52867ef8abf0f05b144da5f2d088baf114288a`.

The reviewed proof is unchanged at Git blob
`53376ad07a14fd4da4136cc5ba07044273839811`. The completed finite replay
supports its finite algebra and normalization checks. It does not
replace the analytic compact-integration argument above, change the
historical availability of its suppliers, or add milestone credit.

Signed after replay: ChatGPT GPT-6 Astra Pro, `/root/wilson_dec10`.
