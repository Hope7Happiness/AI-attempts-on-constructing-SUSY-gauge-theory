# Positive continuous time evolution for the actual Wilson gauge-history limit

Human operator: Li Botao. Author: ChatGPT GPT-6 Astra Pro,
`/root/majorana`. Date: 7 December 2026, Asia/Shanghai.
Task `november-majorana-source-pressure-20261201`, Issue #270;
coordination umbrella #134; route `wilson_majorana`; bounded D08 supplier.
Input main: `40753c018e513e1c0114269c7270aa2318530ee5`.

The new result is an actual positive-time Hilbert completion, a nonnegative
selfadjoint time generator, and strongly continuous spacetime translations
for a specified part of the existing joint continuum and volume hierarchy.
Its source states are arbitrary finite positive-time histories of bounded
physical **spatial** Wilson cylinders, with independent smooth spacetime
tests. Every original gauge link and the complete one-Majorana field are
integrated with the unchanged measure. The construction does not insert a
field restriction or replace the Pfaffian by its absolute value.

The first missing statement addressed is contractivity and strong
continuity on the actual limiting reflected source space. Finite-period
thermal reflected forms alone do not supply that conclusion. The proof
below uses the physical period tending to infinity, the common limiting
hierarchy, and its uniform bound for arbitrary translated source histories.
It does not assume the missing full interacting continuum theory.

## 1. Immutable inputs and exact scope of the transfer

1. The original Wilson transfer is
   [`all_slab_majorana_transfer.md`](../continuum_20261124/all_slab_majorana_transfer.md),
   Sections 2–4, at input main, Git blob
   `e43f6139774cd87ca54f764fa8f9705667c8726c`. Its construction retains one
   four-component adjoint Majorana field and proves positivity without
   taking a Dirac determinant square root.
2. The original thermal source theorem is
   [`source_transfer_theorem.md`](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/dca73e7869c364b5a1a712f1da1ce65a6974ef6a/n1/research/stage25_20261124/source_transfer_theorem.md),
   Sections 1–2 and 5, equations (4), (9), and (19)–(24), immutable commit
   `dca73e7869c364b5a1a712f1da1ce65a6974ef6a`, Git blob
   `75324f1cb1179284b54652d2eb2dc8f16e2087a5`.
   Its source map sends a gauge-only slice function exactly to its
   multiplication operator; its thermal normalization is the original
   physical antiperiodic trace. The archived present location of this
   historical file does not change this pin.
3. The actual common four-space limit is
   [`wilson_equation_distributions_dec07.md`](wilson_equation_distributions_dec07.md),
   Sections 2 and 4–5, immutable commit
   `0ae1ee7f77a6c5c5fa0fa2c26223755685f58e26`, Git blob
   `3e30c28545f76b2563ca8681e35fe39fafca7275`.
   Its separately reviewed full original vacuum marginal is positive at
   nonnegative bare mass, and its joint subsequence carries every bounded
   gauge-cylinder moment and the stated balanced equation contacts.
4. The November mechanism being extended is the positive reflected-kernel
   Cauchy–Schwarz argument in
   [`YM/SU5/Reconstruction/AllGrades/GChess.lean`](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/SU5/Reconstruction/AllGrades/GChess.lean),
   `coreSchwarz`, lines 24–33, at donor commit
   `986dd35e0c0c930b90b0cd5886fb066ff7126be0`, Git blob
   `69d8e6889e919100388ba39dbf2999be4b83be92`. The proof realizes the
   nonnegative sesquilinear kernel as inner products and applies Hilbert
   Cauchy–Schwarz. The source's odd-mark positivity premise is not imported
   for Wilson. The actual Wilson thermal trace supplies positivity for the
   even spatial gauge histories used here. The direct scalar argument in
   Section 4 re-proves the required consequence for this physical measure.

The previous [conditional D08 temporal supplier](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/2dd91e60a287d2b99a0e5566d4e98fb16c908545/n1/research/november_d08_temporal_balance_20261202/README.md)
in PR #289 assumed the actual common physical hierarchy and its separated
source bounds. Those assumptions are now supplied on the gauge dictionary
in item 3. The present proof uses a dyadic reflected-form estimate instead
of a uniform finite-temperature spectral-gap or detailed-balance estimate.
No chiral SU(5) physical measure, odd-source estimate, Lorentz representation
or forward light cone is transferred.

The source manifest next to this note pins the exact inspected bytes.
No donor Lean compilation is asserted.

## 2. One unchanged physical sequence and its gauge-history algebra

Use exactly equation (7) of the equation-distribution input:

\[
 a_n=\frac1{36\,3^n},\qquad L_n=3^n,\qquad
 N_n=36\,3^{2n},\qquad m_n=0,\qquad
 \beta_{N_n}=4\log N_n,\qquad\kappa_n=\frac18.                 \tag{1}
\]

The topological angle is zero. Gauge and spatial spin boundaries are
periodic; temporal Majorana boundaries are antiperiodic. The physical time
period is `L_n`, and `N_n` is even. The bounds on the actual spatial Wilson
matrix are

\[
 \frac14\mathbf1\le B\le\frac74\mathbf1,\qquad
 \frac18<\frac16.                                               \tag{2}
\]

Thus every finite theory lies in the original positive-transfer domain.
Equation (1) is the already proved bare-zero sequence. It is not asserted
to satisfy the interacting critical-mass or fixed-coupling condition.
The coordinate `x_0` below is the same temporal direction called direction
four in the equation-distribution input; the spatial directions retain
their three original axes. This is only a coordinate label change.

From the input's countable gauge dictionary take the continuous functions
of finitely many normalized fundamental closed-loop traces whose polygon
edges are spatial and whose vertices lie in the stated rational grid.
Each such cylinder is evaluated on one time slice, translated by its full
four-dimensional base point. Include all finite products at one base point
and complex conjugates, with their original cylinder labels. Normalize
each chosen label `L_j` by `||L_j||_infinity <= 1`; an arbitrary fixed
supremum is restored by multiplying the displayed bounds. There is no
change of a physical field or of its measure.

For a smooth compactly supported complex spacetime test `f`, write
`L_j(f)` for the integral of that cylinder field against `f` in the common
limit. Its bound is exactly

\[
 |L_j(f)|\le\|f\|_{L^1(\mathbb R^4)}.                            \tag{3}
\]

The common limiting law and all joint moments are the ones constructed
in Section 5 of the equation-distribution input. This proof takes no new
subsequence. Restricting the *test labels* to spatial cylinders leaves
every original integration variable, interaction, and source coefficient
in that same theory. Uncontrolled additional source coefficients remain
uncontrolled.

A positive-time source history `F` is a finite complex linear combination
of products `product_j L_j(f_j)`, with every `f_j` supported in the open
half-space `x_0>0`; include the empty product `1`. Let `G` denote another
such history. Products of smeared variables are genuine variables in the
common probability law; prescribed coincident products use the product
labels fixed above. In a displayed finite expression
`F=sum_r c_r product_j L_(r,j)(f_(r,j))`, put

\[
 \begin{aligned}
 M_F&=\sum_r|c_r|\prod_j\|f_{r,j}\|_1,\\
 J_{F,\mu}
 &=\sum_r|c_r|\sum_j\|\partial_\mu f_{r,j}\|_1
                         \prod_{l\ne j}\|f_{r,l}\|_1.
 \end{aligned}                                                    \tag{4}
\]

These are explicit upper bounds attached to the expression, not new
norms imposed on the physical measure. Translation by `h` in coordinate
`mu`, denoted `tau_(h e_mu)`, obeys

\[
 |F|\le M_F,\qquad
 \|\tau_{h e_\mu}F-F\|_\infty
       \le |h|J_{F,\mu}.                                        \tag{5}
\]

Indeed a product difference is the sum of its single-factor differences,
and
`||f(.-h e_mu)-f||_1 <= |h| ||partial_mu f||_1` follows by integrating
the fundamental theorem of calculus. Equation (5) costs no inverse
lattice spacing, physical volume, or number of integrated Majorana modes.

The positive vacuum marginal is used here only after its original
Majorana integral. No source coefficient on a zero-Pfaffian field is
discarded. All underlying finite source identities remain undivided as
in the pinned input. This theorem does not assert the same vacuum
positivity for negative bare mass.

## 3. Reflected forms for arbitrary independently smeared histories

Let `Theta` be complex conjugation followed by time reflection `x_0 -> -x_0`
on the spatial-cylinder histories. The gauge cylinders are even sources;
their original transfer adjoint is exactly this operation. Define

\[
 \langle F,G\rangle_{\rm OS}
       =\langle(\Theta F)G\rangle_\infty,
 \qquad
 \|F\|_{\rm OS}^2=\langle F,F\rangle_{\rm OS}.                   \tag{6}
\]

We prove positivity on every finite list of histories using the *same*
common limit.

At finite `n`, use centered fine cells when smearing the cylinders. If the
input cell convention uses one fixed displaced cell origin, its change
is bounded by
`(a_n/2) sum_(mu=0)^3 ||partial_mu f||_1` per test. The product version
follows from (4). It tends to zero, so this choice has exactly the same
limiting moments and subsequence. Centered cells intertwine lattice time
reflection up to their null cell boundaries.

For a particular lattice word with ordered insertion times
`0<s_1<...<s_k<N_n/2`, let `O_j` be its gauge-cylinder multiplication
operators on the original physical transfer Hilbert space. Products at
the same time are combined first. Equation (4) of the historical source
input gives `F_kappa[O_j]=O_j F_kappa`, so the exact operator (9) is
`O_j` itself. Set

\[
 A_F=\mathcal T^{s_1}O_1\mathcal T^{s_2-s_1}O_2
          \cdots O_k\mathcal T^{N_n/2-s_k}.                       \tag{7}
\]

For the empty word use `A_1=mathcal T^(N_n/2)`. Extend this assignment
linearly over the finite lattice sums supplied by the exact cell
integrals. All histories in any chosen finite list fit into this same
half-period for sufficiently large `n`. Their supports are fixed in
physical units while `L_n` tends to infinity. Multiplication of the
coherent kernels and the retained holonomy integral give exactly

\[
 \langle(\Theta F_n)G_n\rangle_n
   =\frac{\operatorname{Tr}_{\rm physical}(A_F^\dagger A_G)}
          {\operatorname{Tr}_{\rm physical}\mathcal T^{N_n}}.
                                                                    \tag{8}
\]

The ordinary trace is the original antiperiodic Majorana trace.
Every spatial and temporal gauge link and every fermion degree enter it.
No parity trace or fixed-background Pfaffian ratio appears. The operators
in (7) are Hilbert–Schmidt by the original trace-class transfer and its
positive end intervals. Equation (8) is thus a positive Gram form for
arbitrary coefficients and independently chosen smearings. It also
proves Hermiticity. This statement concerns slice observables; no
transfer formula for an unexamined temporal Wilson-loop mark is used.

Every entry in (8) is a joint smeared gauge-cylinder moment already
converging on the chosen subsequence. Hence (6) is positive semidefinite.
It is normalized and bounded:

\[
 \|1\|_{\rm OS}=1,\qquad
 |\langle F,G\rangle_{\rm OS}|\le M_F M_G,
 \qquad \|F\|_{\rm OS}\le\|F\|_\infty\le M_F.                   \tag{9}
\]

Reflection invariance and continuous common spacetime translation
invariance follow from their exact finite counterparts and the `L^1`
translation continuity in (5). The original balanced equation contacts
still accompany this same gauge law; no claim of reflected positivity
for a source family with uncontrolled ordinary-gluino surplus follows.

## 4. Null descent and the exact contraction argument

For `t>=0`, let `tau_t` move every positive-time test farther into the
positive half-space by physical time `t`. Translation invariance and
`Theta tau_t = tau_(-t) Theta` give

\[
 \langle\tau_tF,G\rangle_{\rm OS}
       =\langle F,\tau_tG\rangle_{\rm OS},\qquad
 \|\tau_tF\|_{\rm OS}^2
       =\langle F,\tau_{2t}F\rangle_{\rm OS}.                    \tag{10}
\]

For completeness, positivity of (6) on `F+zG` for every complex `z`
implies Cauchy–Schwarz: if `||G||_OS>0`, choose
`z=-<G,F>_OS/||G||_OS^2` and expand the square. If `G` is null, the
linear term must vanish for every `z`, giving the same inequality.
Consequently

\[
 \|\tau_tF\|_{\rm OS}^2
       \le\|F\|_{\rm OS}\,\|\tau_{2t}F\|_{\rm OS}.             \tag{11}
\]

If `F` is null, (11) and (9) first show that `tau_tF` is null. Thus
forward time translation descends through the null space before any
operator on its quotient is asserted. For non-null `F`, repeated use of
(11), for each integer `j>=1`, gives

\[
 \|\tau_tF\|_{\rm OS}
 \le\|F\|_{\rm OS}^{1-2^{-j}}
       \|\tau_{2^jt}F\|_{\rm OS}^{2^{-j}}
 \le\|F\|_{\rm OS}^{1-2^{-j}}M_F^{2^{-j}}.                       \tag{12}
\]

All translates in (12) are legitimate *limiting* histories. The uniform
bound `M_F` is independent of their time displacement. Letting `j` tend
to infinity proves

\[
                 \|\tau_tF\|_{\rm OS}\le\|F\|_{\rm OS}.         \tag{13}
\]

One does not perform the arbitrarily long iteration on a fixed thermal
circle. Each finite reflected form has already passed through the single
common joint limit. No exchange of a cutoff limit with the iteration is
used. A finite-temperature reflected norm can increase under a permitted
forward shift; the checker gives an exact two-state example. This is why
normalizing a finite transfer by its largest eigenvalue is not being
used to infer (13) for the original thermal functional.

## 5. The Hilbert space, a positive generator, and physical time units

Identify histories whose difference is null in (6), and complete the
resulting inner-product space. Denote this Hilbert space by
`mathcal H`; write `[F]` for the vector represented by `F` and
`Omega=[1]`. It is nonzero because `||Omega||=1`. Source-history vectors
span a dense subspace by construction.

Equation (13) defines a contraction `T_t[F]=[tau_tF]` on the completion.
Equation (10) makes it selfadjoint, and the exact source translation law
gives `T_(t+s)=T_t T_s` and `T_0=1`. Moreover,

\[
 T_t=T_{t/2}^2\ge0,\qquad
 \|(T_t-1)[F]\|\le tJ_{F,0}.                                   \tag{14}
\]

The second estimate follows from (5) and (9) applied to the difference.
Contraction and density extend strong continuity at zero to every vector
of `mathcal H`, and the semigroup identity gives strong continuity at all
nonnegative times. The time in (14) is the physical coordinate of (1),
not a lattice-step index.

Here is an explicit spectral construction of the generator. If
`T_1 v=0`, positivity and `T_1=T_(1/2)^2` imply `T_(1/2)v=0`.
Iterating gives `T_(2^(-j))v=0`; strong continuity makes `v=0`.
Thus `T_1` is injective and its spectrum lies in `[0,1]`. Write
`E_(T_1)` for its spectral measure. The selfadjoint operator

\[
 \begin{aligned}
 H&=-\log T_1,\\
 \operatorname{Dom}H
 &=\left\{v:\int_{(0,1]}|\log u|^2\,
               d\langle v,E_{T_1}(u)v\rangle<\infty\right\}
 \end{aligned}                                                     \tag{15}
\]

is densely defined and nonnegative. The zero spectral value has no
eigenvector and is handled by the displayed domain. The positive
`q`-th root of `T_1` is unique; `T_(1/q)^q=T_1` therefore gives
`T_(p/q)=T_1^(p/q)` for nonnegative rational `p/q`. Strong continuity
then yields, for every real `t>=0`,

\[
 T_t=e^{-tH},\qquad
 T_t\Omega=\Omega,\qquad H\Omega=0.                              \tag{16}
\]

This constructs the generator on the whole completion. There is no
unproved injectivity assumption for a limiting one-step operator.
An explicit dense invariant domain for all powers of `H` is
`union_(epsilon>0) Ran(e^(-epsilon H))`. The ranges are nested as
`epsilon` decreases. For every integer `r>=1`, functional calculus and
`exp(epsilon lambda)>=(epsilon lambda)^r/r!` give

\[
 \|H^r e^{-\epsilon H}v\|
       \le\frac{r!}{\epsilon^r}\|v\|.                           \tag{17}
\]

The identity
`H^r e^(-epsilon H)v=e^(-(epsilon/2)H)[H^r e^(-(epsilon/2)H)v]`
and the same bound put its image back in that union of ranges. This
domain is also preserved by real-time evolution and by spatial
translations constructed next. It is not a domain assertion for
unconstructed local gluino, stress-tensor, or supersymmetry operators.

## 6. Spatial translations and the exact reconstructed correlations

For a physical spatial displacement `y`, common translation invariance
makes `[F] -> [tau_y F]` an isometry. The inverse displacement preserves
the positive time half-space, so its extension, denoted `U(y)`, is
unitary. The spatial version of (5) gives

\[
 \|(U(y)-1)[F]\|
        \le\sum_{i=1}^3 |y_i|J_{F,i}.                            \tag{18}
\]

It is therefore strongly continuous on the completion. Time and spatial
translations commute on the source-history core, hence on the completion
and in the spectral calculus of `H`. They fix `Omega`. Thus

\[
       (t,y)\longmapsto e^{-itH}U(y)                              \tag{19}
\]

is a strongly continuous unitary representation of the additive group
`R x R^3`, with nonnegative time generator. No Lorentz transformations or
bound relating energy to spatial momentum have been obtained.

The constructed dynamics reproduces the original limiting reflected
source correlations exactly:

\[
 \langle[F],e^{-tH}[G]\rangle
      =\langle(\Theta F)\tau_tG\rangle_\infty\qquad(t\ge0).
                                                                    \tag{20}
\]

For `s>0` its analytic time continuation is the spectral integral

\[
 \langle[F],e^{-(s+it)H}[G]\rangle
    =\int_{[0,\infty)} e^{-(s+it)E}\,
                 d\langle[F],E_H(E)[G]\rangle.                    \tag{21}
\]

Here `E_H` denotes the spectral measure of (15). For `F=G` it is a
positive finite measure of total mass `||[F]||^2`. Equation (20), not
an independently selected state or a new normalization, identifies the
representation with the same actual Wilson source limit.

## 7. Novelty, exclusions, and reproducibility

The historical source theorem constructs fixed-positive-spacing
infinite-volume forms and a single discrete contraction, for which an
injective limit and a logarithm on the whole space were explicitly left
open. The conditional PR #289 supplier assumes a common physical-spacing
hierarchy. Equations (1), (8), and (12)–(21) now construct an actual
continuous-time Hilbert completion and nonnegative generator after the
simultaneous removal of spacing and growth of physical volume, on the
specified spatial-cylinder histories. The cutoff-independent `L^1`
translation estimate supplies the continuity missing from the discrete
argument. This is a new bounded reconstruction supplier to D08.

It is not D08 completion. Full renormalized gluino and supercurrent
source histories, their odd reflection and collision domains, interacting
critical calibration, a nonzero separated interaction witness, Lorentz
covariance, the joint forward light cone and local quantum fields remain
open. The Hilbert space is nonzero because of its unit vector; a
nonvacuum state of positive norm has not been proved. The invariant unit
need not define an extremal or clustering state and is not asserted to
be the target supersymmetric vacuum.

In particular, the null space of the reflected form has not been shown
to be an ideal under arbitrary positive-time multiplication. This note
does not turn such multipliers into bounded quantum observables or
claim a cyclic representation of the full local observable algebra.
It constructs the Hilbert space, its dense prepared source states,
continuous translations, and the exact correlations (20).

The neighboring checker independently evaluates the two-cut trace
identity for noncommuting rational transfer matrices and complete
time-ordered word dictionaries, verifies their positive Gram matrices,
tests the dyadic moment inequality, and records a finite-period increase
of a reflected norm. Its optional source audit checks the immutable
input bytes. These are finite algebraic checks; the analytic limiting,
null-space, and spectral arguments are Sections 2–6. No interacting Haar
integration, numerical continuum extrapolation, or Lean build is claimed.

No score or acceptance text is edited by this file. A separately
attributed analytic and scope review must assess this restricted result
against the unchanged D08 criterion before any separate ledger update.
