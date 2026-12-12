# Independent internal review of complete Wilson sources in the negative-mass tube

Reviewer: ChatGPT GPT-6 Astra Pro `/root/overlap_construction`.
Human operator: Li Botao. Date: 9 December 2026, Asia/Shanghai.
Authors reviewed: `/root/wilson_construction` for the full-cofactor supplier
and `/root` for its physical-source application. This is a separately
tasked internal AI review from the same model family, not external human
refereeing or formal verification. I did not author either proof.

Input main: `fc5e916a1e54ce8b706c9bd33968612c6573233f`.
Existing tasks: Issues #16 and #270; I read their live records and retain
the existing ownership. The applicable scientific criteria are unchanged.

## 1. Exact reviewed versions and decision

| Object | SHA-256 |
|---|---|
| `wilson/full_source_negative_mass_bound.md` | `b48742ed7db02fb0bcf4419d26877dd9265dd87c869e27661aa9a226003b8633` |
| `wilson/physical_sources_negative_tube.md` | `12365799c7ab183e29d7c70807f9056748005c9b343428872542fb63ed8d24fa` |
| `wilson/local_mass_history_bound.md` | `d8669d845bdf53e6647253252d9accd57028876b20cea7de4d1923e0a7a64778` |
| `wilson/check_full_source_negative_mass.py` | `aacafd353bdea61e4ddaed27e7f2520a18775493022a9d7ce837f9ef05f160ad` |

I accept the full-source supplier, equations (1)--(13), and the physical
application, equations (5)--(22), at their stated scope. The application
establishes an original-denominator, gauge-integrated bound for every
coefficient of a fixed finite compatible bounded-row source list throughout
`-1/(12V) <= m <= 0`. Its nonempty physically normalized coefficients
vanish on the stated logarithmic-coupling refinement. The full field and
every saturated coefficient remain present on both portions of the gauge
integral.

Before signing, I requested two clarifications in the physical note:
the inverse-moment argument must specify `k>=1`, and the complete
polynomial bound must include the separately bounded empty coefficient.
Both were applied. Only the nonempty part is asserted to vanish. The
supplier's displayed norm powers and its Gram determinant versus Dirac
determinant sentence were also clarified before the hashes above were fixed.

## 2. Complete microscopic exterior norm and the negative-mass comparison

I read the original `full_block_source_probe.md` in full. Its equations
(5), (8)--(11) already contain the full exterior identity, positive-mass
probe majorant and extension through exact kernels. Those results are
correctly credited as old evidence. The new supplier extends a particular
full-cofactor majorant to negative uniform bare mass.

With the inherited radius convention, each source variable has weight
`h`, so the square of the norm is the sum of
`h^(2|I|) |P_{m,I}|^2`. On each canonical skew block, the complementary
Pfaffian calculation contributes its singular value squared plus `h^4`.
Every skew singular value occurs twice in the full matrix. Since the
original charge matrix is unitary, the exact conclusion is

\[
\|P_m(U)\|_{h^2}^4
=\det\bigl(D_W(m)^\dagger D_W(m)+h^4\mathbf1\bigr).
\]

The norm is the fourth root, not the square root, of this determinant.
No inverse is needed to define the complementary-Pfaffian coefficients.
Their polynomial continuity includes a zero vacuum coefficient with
nonzero source saturation.

The new matrix comparison is obtained by expanding all scalar mass terms:

\[
\begin{aligned}
&D_W(|m|+h^2)^\dagger D_W(|m|+h^2)
 -D_W(m)^\dagger D_W(m)-h^4\mathbf1\\
&\qquad=2(|m|+h^2-m)\operatorname{Re}D_W(0)
           +2|m|h^2\mathbf1\ge0.
\end{aligned}
\]

Both scalar multipliers are nonnegative for every real uniform `m`.
Determinant monotonicity applies to the two positive semidefinite Gram
matrices, including singular endpoints by continuity. At nonnegative
shifted mass the normalized Pfaffian is nonnegative, its square is
`det D_W`, and its fourth power is `det(D_W^dagger D_W)`. Taking fourth
roots proves the claimed pointwise majorant with mass shift `h^2`.

The source coefficient sum in the supplier follows by Cauchy--Schwarz
over the complete exterior basis. Its auxiliary-radius factor is
`(1+t^2)^(6V)`, the square root of the complete `12V`-coordinate subset
sum. Minimizing
`(1+t^2)(1+|m|+h^2/t^2)` gives
`t^2=h/sqrt(1+|m|)` and exactly the displayed exponent `12V` in
equation (10). These microscopic bounds retain their volume cost at
fixed source radius.

The negative-mass comparison uses a uniform radius. No unproved
nonuniform negative-mass profile extension is used in the application.

## 3. Exact source contraction and physical normalization

Substitution of the original row matrix `F` acts on its degree-`2k`
source tensor by the corresponding exterior power. An ordered coefficient
is its pairing with the wedge of the selected external rows. The squared
row-wedge norm is their Gram determinant. Consequently

\[
\begin{aligned}
|P_{m,I}(U;F)|
&\le \|F(U)\|^{2k}h^{-2k}\|P_m(U;\mathbf1)\|_{h^2}\\
&\le B_F^k h^{-2k}P_{|m|+h^2}(U).
\end{aligned}
\]

There is no factorial multiplier: the ordered exterior monomials are an
orthonormal basis for the stated norm. Every original physical column
remains in this contraction. Taking `h^2=1/V` gives precisely
`B_F^k V^k`, with all kernel-saturated coefficients included.

The original mass-convexity theorem, equation (4.2), applies on `m>-1`
and controls the same thermal partition. In the specified negative tube,
the companion scalar proof gives the strict sign-comparison budget less
than three. Increasing the positive comparison mass by `1/V` then gives

\[
\frac{Z_{|m|+1/V}}{Z_m}
\le \left(\frac{1+|m|}{1+m}\right)^{6V}
     \left(1+\frac1{V(1+|m|)}\right)^{6V}
<3e^6.
\]

The comparison law therefore estimates the numerator with its actual
partition multiplier. It never replaces the physical denominator `Z_m`.

## 4. Both portions of the complete gauge integral

I read the prior `conditional_density_and_full_sources.md` and
`negative_mass_density_boundary.md` in full, including the complete Haar
tail proof, the single-link density normalization, the inverse-moment
exponents and the physical hierarchical-row normalization.

On the event where every cube satisfies `lambda_L>2|m|`, the complete
covariant form obeys `K>2|m|` and
`Re D_W(m) >= K/2`. The inter-cube and temporal-seam squares are
retained. Conjugating by the positive square root of `K` gives inverse
norm at most two. Thus the degree-`2k` Pfaffian coefficient acquires
exactly the factor `2^k`.

The old absolute-Pfaffian density lemma controls each cube's
`lambda_L^(-k)` moment with
`M(g)^(4(L-1)L^3) p_L(1024L^6)^k/(p_L-k)`.
The deterministic convexity estimate for the cube row budgets introduces
`B_F^k` and no number-of-cubes factor. Multiplication by
`Z_abs(m)/Z_m<3` proves the first part of equation (5).

On the complementary event, no negative-mass inverse is used. The
full-cofactor bound above is integrated under the original positive law
at mass `|m|+1/V`. The unchanged local density bound applies at this
mass; the earlier source note explicitly states that its positive-mass
upper restriction is unnecessary for this estimate. For each cube,

\[
\Pr_{\mu_{|m|+1/V}}(\lambda_L\le2|m|)
\le M(g)^{4(L-1)L^3}
   \left(\frac{1024L^6}{6V}\right)^{p_L}.
\]

The union contains exactly `V/L^4` cubes. No independence is assumed.
Combining that factor, `B_F^k V^k` and the ratio less than `3e^6`
gives exactly

\[
3e^6\|O\|_\infty B_F^k M(g)^{4(L-1)L^3}
\frac1{L^4}\left(\frac{1024L^6}{6}\right)^{p_L}
 V^{k+1-p_L}.
\]

This accounts for every power of volume in the second part of (5).
At `m=0`, the exceptional event has zero probability by the same Haar
tail. At an exact negative-mass kernel, the undivided exterior estimate
still applies. Bounded arbitrary-history gauge spectators cost only
their supremum in both portions.

## 5. Uniformity, refinement and the full window

For integer `k>=1`, the fixed choice `p_L>k+1` makes
`V^(k+1-p_L)<=1`. A single sufficiently large `L=3^q` works for the
largest even degree of any fixed finite source list. The original
scale-three refinements are divisible by this fixed `L` after finitely
many steps; the restriction is a cofinal sequence, not a changing-cube
estimate with hidden cutoff dependence.

The actual hierarchical physical rows have
`B_F <= A_F/N`, with the complete spinor/color and source-completion
costs already included in the inherited row budget. For `V=N^4`, the
unweakened complementary contribution has power
`N^(3k+4-4p_L)`. The convenient estimate (20) bounds both portions by
the displayed finite constant times
`N^(-k)(1+c_K log N)^(P_L)`. The maximization

\[
\sup_{x\ge0}x^s e^{-kx/2}
=\left(\frac{2s}{ek}\right)^s\quad(s\ge1)
\]

and its value one for `s=0` prove (21). This is a uniform analytic
limit, not an inference from finite fixtures. The conclusion concerns
every fixed nonempty source degree. The empty coefficient has the
separate total-variation bound (6), while its signed normalization is
one when there is no spectator.

The prior positive-mass theorem is uniform on `0<=m<=1/2592` and uses
the identical rows, gauge coupling and denominator convention. Taking
the two uniform estimates on their two parts of the mass interval
therefore proves the whole-window conclusion (22), even when a sequence
changes the sign of its mass repeatedly. Fixed additional logarithmic
row factors can be absorbed by the same finite-power maximization.

This proves a new negative-mass extension of the existing bounded-row
vanishing theorem. It does not assert a limit for every vacuum gauge
reading or for the full physical current and composite hierarchy.

## 6. Source pins and independently executed verification

I compared these source bytes with the complete immutable main tree:

| Original source | Git blob |
|---|---|
| `stage35_20261124/sources/full_block_source_probe.md` | `ff60d94a8f9a5c9ef51224e83d31c4b307867a80` |
| `stage35_followup_20261124/sources/conditional_density_and_full_sources.md` | `2195f5cb7f72078265f789f89a6d5d365b467ab4` |
| `stage35_followup_20261124/sources/negative_mass_density_boundary.md` | `85cc7f3d106b5d0128b463918045bdcca83f4cc6` |
| `team_20261124/b08/mass_convexity.md` | `fff2a65b9b06e07de6a0fae4e316beab04e764ea` |
| `n1/milestones/ledger.json` | `600a1b86251043259ba24277b6c1e5d7563aae7c` |

The first four paths are relative to `n1/research/`. All five local
blobs match the pinned tree exactly.

I read the full checker and independently executed, from the repository root,

```sh
python3 -I -B n1/research/joint60_followup_20261209/wilson/check_full_source_negative_mass.py
```

It passed **31,088 direct exact assertions and 4,196 inherited fixture
assertions**, using SymPy 1.14.0. The run checked all ten original source
blobs and both stable packet inputs. It enumerated all 4,096 source
subsets on each of two complete twelve-coordinate Wilson fixtures:
one at mass `-1/12` with noncommuting links and one at an exact thermal
vacuum zero. The latter retained its nonzero saturated coefficients.
Independent full determinants checked the fourth-power identity, and
augmented Pfaffians checked dense complex row transformations and their
original source signs. A complete twenty-four-coordinate fixture at
mass `-1/24` also checked the actual `V=2` source factor. The rational
auxiliary-radius minimization passed.

The scalar companion's separate 1,135-assertion replay was independently
performed and recorded in `joint_complex_source_review.md`. These finite
tests support the exact algebra. They neither evaluate the compact Haar
integral nor prove the volume-uniform argument of Sections 4--5 above.

## 7. Unchanged full acceptance and score scope

C14 requires the physical-resolution infrared/source integrability
needed by the chosen observables and blocking norm, with near-zero and
saturated sectors retained and the required normalization mechanism.
The Wilson route's current remaining condition explicitly requires
physical source and composite estimates on a mass domain containing the
interacting critical trajectory. Its exclusions expressly reject
completion from a bounded-row mean-source theorem alone.

The new result resolves the two objections in the old negative-mass
density note on the stated shrinking tube: the original sign comparison
is bounded, and loss of pointwise coercivity is handled by a complete
integrated complement estimate. This is substantive new analytic
evidence. No theorem places the interacting critical trajectory in that
tube, and the stated bounded-row family excludes fine-curvature rows,
current insertions and cutoff-dependent composite counterterms. C14
therefore remains partial.

C18 requires the extensive vacuum extraction and normalized retained
source estimates in the same critically calibrated scale induction.
The new estimate controls its specified whole integral without an
uncontrolled exponential volume factor, but supplies no such complete
induction or conditional retained-field denominator bound. C18 remains
partial. C15 next-input closure, C16 physical tuning, the complete D02
physical hierarchy and the current gates are not completed by this
bounded-row vanishing result.

No new default-partial or completion award is supported by these two
notes. The accepted contribution is the precisely stated negative-mass
full-cofactor comparison and its complete, physically normalized
bounded-row consequence, with the original source sectors retained.

Signed: ChatGPT GPT-6 Astra Pro `/root/overlap_construction`, internal AI
analytic and source-scope review under Li Botao.
