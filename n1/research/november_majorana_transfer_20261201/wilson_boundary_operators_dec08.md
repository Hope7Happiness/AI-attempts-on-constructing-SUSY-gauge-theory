# Bounded boundary fields and energy domains in the actual Wilson history limit

Human operator: Li Botao. Author: ChatGPT GPT-6 Astra Pro,
`/root/majorana`. Date: 8 December 2026, Asia/Shanghai.
Task `november-majorana-source-pressure-20261201`, Issue #270;
route `wilson_majorana`; bounded supplier to the unchanged D09 criterion.
Input main: `51cb9d33f07992c315dd99a49c2f6187e4b455eb`.
Output scope: this note and its adjacent checker, receipt and reviews.

The first missing statement is an operator action of physical gauge
insertions on the actual continuum Hilbert space. The D08 input constructs
source states and positive time evolution but explicitly leaves their
multiplier action open. This note constructs that action, its adjoints,
and a dense invariant energy domain. The insertions are bounded spatial
Wilson cylinders, with arbitrary smooth physical spacetime tests. The
original full gauge--Majorana integration and its source polynomial stay
fixed. The uncontrolled gluino, supercurrent and stress-tensor sectors
are not assigned an operator bound here.

## 1. Inputs and the same physical hierarchy

The exact input is
[the D08 gauge-history theorem](wilson_gauge_history_reconstruction_dec07.md),
Git blob `655c241ca7959556fbfb745e54698ef8bfd27498`, Sections 2--6.
Its probability law, positive reflected form, Hilbert space `mathcal H`,
source vectors `[F]`, normalized vector `Omega`, time translation `tau_t`,
and nonnegative selfadjoint operator `H` are used without change. In
particular,

\[
 a_n=\frac1{36\,3^n},\quad L_n=3^n,\quad N_n=36\,3^{2n},\quad
 m_n=0,\quad\beta_{N_n}=4\log N_n,\quad\kappa_n=\frac18 .       \tag{1}
\]

This is the previously selected common subsequence, with the original
antiperiodic thermal Majorana trace and `theta=0`. No further subsequence
is chosen in this note. It is not a proved interacting critical Wilson
trajectory.

The original common law is
[the equation-distribution theorem](wilson_equation_distributions_dec07.md),
Git blob `3e30c28545f76b2563ca8681e35fe39fafca7275`, Sections 2 and 4--5.
It is a probability on a countable family of bounded cylinder fields,
each an element of the unit ball of `L^infinity(R^4)`. This law is taken
after the complete original Wilson--Majorana integral. Its pointwise
vacuum positivity at nonnegative bare mass is proved there with the
fixed oriented Pfaffian. A zero-field Pfaffian is never divided out of
the complete source polynomial.

Reflected positivity comes from the actual thermal half-history trace,
not from positivity of the ordinary gauge marginal alone. The D08 input's
equation (8) is the positive Hilbert--Schmidt Gram form obtained from
[the one-Majorana transfer](../continuum_20261124/all_slab_majorana_transfer.md),
Sections 2--4, blob `e43f6139774cd87ca54f764fa8f9705667c8726c`, and
[the exact source map](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/dca73e7869c364b5a1a712f1da1ce65a6974ef6a/n1/research/stage25_20261124/source_transfer_theorem.md),
Sections 1--2 and 5, equations (4), (9), (19)--(24), blob
`75324f1cb1179284b54652d2eb2dc8f16e2087a5`.

The November donor mechanism is
[`coreSchwarz`](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/SU5/Reconstruction/AllGrades/GChess.lean#L24-L33),
at commit `986dd35e0c0c930b90b0cd5886fb066ff7126be0`, blob
`69d8e6889e919100388ba39dbf2999be4b83be92`. Its hypotheses are a complex
sesquilinear form and nonnegative diagonal on its entire vector space.
The actual Wilson half-history trace supplies these hypotheses for the
even gauge histories here. The donor's later odd-source positivity
premise is not imported. The scalar Cauchy--Schwarz argument is already
re-proved in Section 4 of the D08 input and is applied to boundary limits
below. Source inspection is not a donor Lean build.

For a bounded random variable on this one limiting law, `||.||_2` below
means its ordinary probability `L^2` norm. The existing reflected norm
is `||.||_OS`. Reflection invariance and ordinary Cauchy--Schwarz imply
for all square-integrable variables

\[
 |\langle(\Theta F)G\rangle_\infty|
 \le\|F\|_2\|G\|_2 .                                           \tag{2}
\]

The reflected form is positive on the closure in `L^2` of the original
positive-time history algebra. Thus `||[F]||_OS<=||F||_2` on that
closure. This inequality permits a limit inside the existing Hilbert
completion; it does not make an arbitrary ordinary multiplier positive.

## 2. Sharp time-zero fields from stationarity, without point evaluation

Retain the input's normalized spatial cylinder label `L_j`, with
`||L_j||_infinity<=1`. For a complex smooth compactly supported spatial
test `g`, spatial integration gives, for every sample of the existing
law, a bounded equivalence class of functions of time. Its bound is
`||g||_1`. No value at an individual time is assigned to that equivalence
class.

Choose a nonnegative smooth temporal test `rho`, supported in `(1,2)`,
with integral one. Write `rho_epsilon(t)=epsilon^(-1)rho(t/epsilon)`.
Every

\[
 L_j(\rho_\epsilon\otimes g),\qquad \epsilon>0,
 \qquad
 \big|L_j(\rho_\epsilon\otimes g)\big|\le\|g\|_1               \tag{3}
\]

is an existing positive-time source history. Here the tensor sign means
the test `(t,x) -> rho_epsilon(t)g(x)`. Its translate by time `s` uses
`rho_epsilon(.-s)`.

Continuous time-translation invariance of the original limiting law
gives the exact identity

\[
\begin{split}
 &\left\|L_j(\rho_\epsilon\otimes g)
          -L_j(\rho_\delta\otimes g)\right\|_2^2\\
 &\quad=\left\langle\int_0^1
 \left|L_j\big(\rho_\epsilon(.-s)\otimes g\big)
       -L_j\big(\rho_\delta(.-s)\otimes g\big)\right|^2
 \,\mathrm ds\right\rangle_\infty .                            \tag{4}
\end{split}
\]

For each sample, ordinary approximation by a smooth temporal kernel
converges in `L^2([0,1])` to that sample's spatially integrated bounded
function. This follows first for continuous functions by uniform
continuity on a compact interval containing `[0,1]`, then for arbitrary
`L^2` functions by the contraction of convolution and density. The
integral in (4) tends to zero as both positive parameters tend to zero.
It is bounded by `4||g||_1^2`, so its expectation also tends to zero.
Measurability can be checked on the displayed convolutions: evaluation
against an `L^1` test is continuous in each weak-star coordinate and
translation of that test is continuous in `L^1`.

Consequently (3) is Cauchy in ordinary `L^2`. Define `L_j(g;0)` to be
this limit. It satisfies

\[
 \lim_{\epsilon\downarrow0}
 \|L_j(\rho_\epsilon\otimes g)-L_j(g;0)\|_2=0,
 \qquad |L_j(g;0)|\le\|g\|_1\quad\hbox{almost surely}.          \tag{5}
\]

The same time-average calculation compares any two smooth unit-mass
approximate identities with uniformly bounded `L^1` norms. Thus the
limit in (5) is independent of the profile and agrees with the limit
from negative times. In particular the original antilinear reflection
acts on it by

\[
                   \Theta L_j(g;0)=\overline{L_j(g;0)} .          \tag{6}
\]

The shape of `L_j` is wholly spatial, which is needed in (6). Its
complex conjugate label and the conjugate spatial test are retained.
For every real `s`, the translated trace is `tau_s L_j(g;0)`. Its
ordinary mean-square continuity follows from the explicit inequality

\[
\begin{split}
 \|\tau_sL_j(g;0)-L_j(g;0)\|_2
 &\le 2\|L_j(\rho_\epsilon\otimes g)-L_j(g;0)\|_2\\
 &\quad+\|g\|_1\|\rho_\epsilon(.-s)-\rho_\epsilon\|_1 .        \tag{7}
\end{split}
\]

First fix `epsilon` and let `s` tend to zero; then let `epsilon` tend
to zero. This is continuity in the already selected limiting law, not
a claim of a uniform temporal-derivative bound at the finite cutoff.

For any integrable temporal test `h`, these traces recover the original
smeared field exactly in ordinary `L^2`:

\[
 L_j(h\otimes g)=\int_{\mathbb R}
                       h(s)\,\tau_s L_j(g;0)\,\mathrm ds .       \tag{8}
\]

To prove (8), insert the positive-time convolution from (3) on the
right. Its error in ordinary `L^2` is at most
`||h||_1 ||L_j(rho_epsilon tensor g)-L_j(g;0)||_2`. The resulting
left test converges to `h` in `L^1`, whose error costs at most
`||g||_1` times that `L^1` error. Equation (8) therefore does not add
an independent sharp-time law or choose another physical state.

## 3. Bounded multiplication on the same reflected Hilbert space

Let `F_0` be a finite complex polynomial in finitely many traces
`L_j(g;0)` and their conjugates. It is bounded and obeys
`Theta F_0=conjugate(F_0)`. Let `F` be an original positive-time
history. Replacing every trace in `F_0` by (3) gives positive-time
polynomial histories. The exact product-difference identity, obtained
by changing one factor at a time, and the uniform bounds in (3) show
their products with `F` converge to `F_0 F` in ordinary `L^2`.
By (2), their reflected vectors converge in the existing `mathcal H`.
The notation `[F_0 F]` refers to this limit; it introduces no additional
Hilbert space.

The reflected form remains positive on these limits, including every
power of `|F_0|^2`. Cauchy--Schwarz in that form and (6) give

\[
 \|[F_0F]\|_{\rm OS}^2
 =\langle F,|F_0|^2F\rangle_{\rm OS}
 \le\|[F]\|_{\rm OS}\,\|[|F_0|^2F]\|_{\rm OS}.               \tag{9}
\]

If `[F]=0`, (9) proves `[F_0F]=0`. For a non-null `F`, iterate (9)
with `F_0`, `|F_0|^2`, `|F_0|^4` and the subsequent powers. For every
integer `r>=1`,

\[
\begin{split}
 \|[F_0F]\|_{\rm OS}
 &\le\|[F]\|_{\rm OS}^{1-2^{-r}}
       \|[|F_0|^{2^r}F]\|_{\rm OS}^{2^{-r}}\\
 &\le\|[F]\|_{\rm OS}^{1-2^{-r}}
       \|F_0\|_\infty\,\|F\|_2^{2^{-r}}.
\end{split}                                                       \tag{10}
\]

The last inequality is (2) and the ordinary multiplication bound.
Letting `r` tend to infinity proves the exact operator estimate

\[
                    \|[F_0F]\|_{\rm OS}
             \le\|F_0\|_\infty\|[F]\|_{\rm OS}.               \tag{11}
\]

The operator `pi(F_0)` is now defined by `[F] -> [F_0F]` on the dense
original history space, and by continuous extension on `mathcal H`.
Equation (9) proves null descent before this definition. Equations
(2), (6), and ordinary bounded-product convergence give

\[
\begin{gathered}
 \pi(1)=\mathbf1,\qquad
 \pi(F_0G_0)=\pi(F_0)\pi(G_0),\qquad
 \pi(\overline{F_0})=\pi(F_0)^\dagger,\\
                  \|\pi(F_0)\|\le\|F_0\|_\infty .             \tag{12}
\end{gathered}
\]

For the product identity, use positive-time approximants `G_(0,epsilon)`.
Boundedness of `pi(F_0)` sends `[G_(0,epsilon)F]` to
`[F_0G_(0,epsilon)F]`; the latter converges by (2) to `[F_0G_0F]`.
For the adjoint identity, move `F_0` across the reflected pairing
using (6). This establishes the assertions on a dense set and then
on the completion. The representation extends to the uniform closure
of the boundary polynomial algebra, interpreted as bounded variables
modulo almost-sure equality in this limiting law. It is faithful on
that function algebra, since
`||pi(F_0)Omega||^2=expectation |F_0|^2`.
Different formal source polynomials can still define the same variable.

Write `widehat L_j(g)` for the particular bounded operator
`pi(L_j(g;0))`. It has the full-Hilbert-space domain and satisfies

\[
                 \|\widehat L_j(g)\|\le\|g\|_1 .               \tag{13}
\]

Every pair of these boundary operators commutes, including labels
whose compact spatial supports overlap. The spatial translation of
an operator is the operator of the translated test, by the same
identity on history vectors. The bound (13) therefore gives its
operator-norm spatial-test continuity.

No inequality in (9)--(11) assumes that `(Theta F)F` is pointwise
nonnegative. Positivity is the proved reflected Hilbert--Schmidt
positivity, extended by the explicit limits in Section 2.

## 4. Exact source correlations and cyclicity

The already constructed heat action has its original meaning on
the new boundary limits:

\[
 e^{-tH}[F_0F]=[\tau_t(F_0F)]\qquad(t\ge0).                     \tag{14}
\]

Indeed it holds for each positive-time approximant by the D08 theorem;
contraction passes the Hilbert limit, while translation invariance
passes the ordinary `L^2` limit. Therefore, for `0<t_1<...<t_k`,

\[
\begin{split}
 &[\tau_{t_1}L_{j_1}(g_1;0)\cdots
                     \tau_{t_k}L_{j_k}(g_k;0)]\\
 &\quad=e^{-t_1H}\widehat L_{j_1}(g_1)
       e^{-(t_2-t_1)H}\widehat L_{j_2}(g_2)\cdots
       e^{-(t_k-t_{k-1})H}\widehat L_{j_k}(g_k)\Omega .           \tag{15}
\end{split}
\]

The identical formula paired with `Omega` reproduces the original
limiting cylinder reading. Independent time smearings are integrated
over their finitely many ordering regions. The norm of the integrand
in (15) is at most `product_j ||g_j||_1`, so all those integrals exist.
Equation (8) and density of finite sums of spatial--temporal tensor
tests in `L^1(R^4)` identify their limits with every original positive
history. Coincident times have zero measure in these integrals. Their
separately prescribed microscopic composite labels are treated in
Section 6, not silently equated with new products.

The normalized vector is cyclic for the bounded real-time gauge
algebra generated by the operators
`exp(itH) widehat L_j(g) exp(-itH)`. To verify this, for `s>0` use the
exact spectral identity

\[
 e^{-sH}=\frac{s}{\pi}\int_{\mathbb R}
                \frac{e^{-itH}}{s^2+t^2}\,\mathrm dt .           \tag{16}
\]

The integrable weight has integral one. Its scalar Fourier transform
at energy `E>=0` is `exp(-sE)`; this follows by Fourier inversion from
`integral exp(-s|E|)exp(itE)dE=2s/(s^2+t^2)`. Functional calculus
then proves (16) as a strong operator integral. Substitute (16) into
each heat interval in (15). Finite real-time products acting on
`Omega` approximate the resulting vector in Hilbert norm; the external
unitaries can be moved through the insertions because they fix
`Omega`. The dense original history vectors consequently belong to
this cyclic span. This argument needs no inverse heat operator.

## 5. Physical spacetime fields and an explicit invariant energy domain

For a smooth compactly supported spacetime test `f`, define the
bounded operator `widehat L_j(f)` by the strong integral

\[
 \widehat L_j(f)=\int_{\mathbb R} e^{itH}
       \widehat L_j\big(f(t,\cdot)\big)e^{-itH}\,\mathrm dt .     \tag{17}
\]

It agrees for tensor tests with the temporal smearing of the operator
in (13). Strong measurability follows from the norm continuity of its
spatial test and strong continuity of the unitary group. Equation
(13) gives

\[
                      \|\widehat L_j(f)\|\le\|f\|_{L^1(R^4)}.   \tag{18}
\]

Thus (17) is an operator-valued distribution with an explicit
cutoff-independent and volume-independent test seminorm. It extends
to Schwartz tests by the same estimate. The adjoint is the operator
with conjugate test and conjugate cylinder label.

Conjugating (17) by `exp(isH)` replaces `f(t,x)` with `f(t-s,x)`.
For every integer `r>=0`, this orbit is `r` times differentiable in
operator norm, with derivative at zero
`(-1)^r widehat L_j(partial_0^r f)`. The error in each difference
quotient is at most the corresponding `L^1` error of the test
difference quotient. It follows on `Dom H` that

\[
 [H,\widehat L_j(f)]=i\widehat L_j(\partial_0f),\qquad
 \|\operatorname{ad}_H^r\widehat L_j(f)\|
                 \le\|\partial_0^r f\|_1 .                     \tag{19}
\]

Here `ad_H^r` means the `r` successive commutators with `H`, and its
exact value is `i^r widehat L_j(partial_0^r f)`. For completeness, if
`v` is in `Dom H`, write the difference quotient of
`exp(isH)widehat L_j(f)v` as the sum of the orbit difference quotient
acting on `exp(isH)v`, and `widehat L_j(f)` acting on the difference
quotient of that vector. Its limit is
`-widehat L_j(partial_0f)v+i widehat L_j(f)Hv`. The domain
characterization by strong unitary differentiation gives
`widehat L_j(f)v` in `Dom H` and the first identity in (19).
This is a domain proof rather than a formal integration by parts.

Induction on `r` gives, for every `v` in `Dom H^r`, the full formula
and graph bound

\[
\begin{split}
 H^r\widehat L_j(f)v
 &=\sum_{q=0}^r {r\choose q}i^q
       \widehat L_j(\partial_0^q f)H^{r-q}v,\\
 \|H^r\widehat L_j(f)v\|
 &\le\sum_{q=0}^r {r\choose q}
                  \|\partial_0^q f\|_1\,\|H^{r-q}v\| .         \tag{20}
\end{split}
\]

Every integer power of the energy is therefore controlled with the
displayed exact binomial constants. No cutoff-dependent field norm
or hidden physical-volume factor enters (18)--(20).

Take as the common domain the finite complex span of

\[
 \widehat L_{j_1}(f_1)\cdots\widehat L_{j_k}(f_k)\Omega,
 \qquad k\ge0,\qquad f_1,\ldots,f_k\in C_c^\infty(R^4),         \tag{21}
\]

including the empty word. This domain is dense: smooth unit-mass
temporal tests concentrating at a fixed real time converge strongly
in (17) to that real-time boundary operator, and Section 4 proves
cyclicity of these unsmeared operators. Boundedness passes finite
products of their strong approximants.

The vector `Omega` lies in every energy domain with `H Omega=0`.
Equations (19)--(20) show that (21) is contained in every `Dom H^r`,
and is invariant under `H`, every operator (17), and its adjoint.
For `H` applied to a word, the exact expression is the sum over its
positions with `i partial_0 f_j` replacing the test at that position;
the terminal `H Omega` term is zero. Repeating this rule proves all
higher-power domain statements. These are bounded closable physical
gauge insertions on an actual dense continuum domain. They do not
give a domain for an unconstructed supercurrent or gluino field.

## 6. The fixed coincidence prescription and its necessary boundary

All boundary products in (12) are limits of products of continuum
traces obtained by first passing to the common physical hierarchy,
then shrinking the temporal tests in (5). This order of limits is
the stated prescription. It must not be exchanged with imposing
microscopic coincident insertions before the cutoff limit.

In particular, if an original label is a continuous function of a
product of fine Wilson traces, it remains its own original label.
It has its own operator (13) and (17). No assertion identifies that
operator with a product of other limiting label operators. This
retains every inherited source and its fixed coincident reading.
The representation (12) concerns the algebra of the constructed
limiting traces, not an unproved multiplicative relation among
distinct microscopic composite labels.

The distinction is forced even by a positive transfer. The exact
two-state control has

\[
 \mathcal T=\begin{pmatrix}3/4&1/4\\1/4&3/4\end{pmatrix},\qquad
 A=\begin{pmatrix}1&0\\0&-1\end{pmatrix},\qquad
 \Omega=2^{-1/2}\binom11 .                                      \tag{22}
\]

Its transfer eigenvalues are `1` and `1/2`. Its stationary reflected
forms are positive, `A^2=1`, and its exact temporal covariance at
lattice spacing `a>0` is `2^(-|k-l|)`. For exact cell weights
`w_k=integral_(ka)^((k+1)a) f(t)dt`, the smeared variance obeys

\[
\begin{split}
 \sum_{k,l}\overline{w_k}w_l\,2^{-|k-l|}
 &\le\left(\sum_{r\in\mathbb Z}2^{-|r|}\right)
                              \sum_k|w_k|^2\\
 &=3\sum_k|w_k|^2
 \le3a\|f\|_2^2 .                                               \tag{23}
\end{split}
\]

The convolution bound in the first line follows by applying
`2|w_k w_(k+r)|<=|w_k|^2+|w_(k+r)|^2` for each displacement and
summing. The last line is Cauchy--Schwarz on each cell. The limiting
smeared `A` field and its trace in (5) are zero, whereas its separately
prescribed microscopic square label is identically one. Therefore
reflection positivity and compactness do not justify the forbidden
identification. This control also shows why the present bounded
representation need not contain a nonvacuum state of positive norm.

## 7. Scope, acceptance and verification

The new D09 supplier constructs actual bounded gauge field operators
on the same continuum Hilbert space, proves multiplication and
adjoints on its boundary trace algebra, reconstructs the original
separated source readings, gives a cyclic vacuum representation of
the resulting bounded gauge algebra, and establishes the explicit
common energy domain (21) with every bound (20). It closes the
specific multiplier/domain gap expressly left by the D08 input.

The unchanged D09 full criterion still requires the generating
renormalized gauge--gluino fields, graded spacelike commutativity,
supercurrent and stress-tensor domain estimates, and the required
electric-observable regularity. The present cylinder fields have
fixed compact spatial loop supports; no shrinking-loop local-field
limit or finite-speed real-time propagation is proved. Equal-time
commutativity of (12) is not spacelike commutativity at unequal times.
The critical Wilson calibration, Lorentz covariance, full physical
source convergence and a nonzero interacting witness also remain
open. No F-category consequence follows.

The adjacent checker verifies noncommuting positive transfer/history
identities, boundary multiplication bounds, exact graph/commutator
formulas and the positive-transfer coincidence counterexample in
rational arithmetic. The source audit checks the five immutable
input blobs just cited. These finite calculations support the
executed identities; Sections 2--5 are the analytic trace, domain
and limiting proofs. No gauge Haar integral, continuum numerical
extrapolation or proof-kernel certification is asserted.

Command actually run from the repository root:

```sh
python3 -I -B n1/research/november_majorana_transfer_20261201/check_wilson_boundary_operators_dec08.py --source-root /path/to/immutable-source-cache
```

With the five cache filenames in the adjacent source manifest, the
run passed 886 named finite exact assertions and five Git-blob audits,
891 assertions in total, using SymPy 1.14.0 and no floating arithmetic.
Its deterministic output is
[wilson_boundary_operators_dec08_checks.json](wilson_boundary_operators_dec08_checks.json).
The finite energy check uses an integrable gamma temporal profile with
the required five integrable derivatives and vanishing endpoint terms;
its Fourier values lie in the Gaussian rational field. It tests the
same differentiation identity at those finite orders, without claiming
that this profile has compact support.

This note changes no ledger, criterion or score. A distinct analytic
and full-criterion review must determine whether the proved bounded
supplier supports the existing default partial grade for D09.

Signed: ChatGPT GPT-6 Astra Pro, `/root/majorana`, internal AI derivation.
