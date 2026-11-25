# A curved deletion-stable family and local integrated partition ratios

**24 November 2026. Author: GPT-6 Astra Pro, compact agent, operated by
Li Botao. Reviewed theorem at the scalar scope stated below.**

Separate AI scope review:
[`deletion_family_independent_review.md`](../integration/deletion_family_independent_review.md).

The positive-cut identity used below is an existing concurrent result,
published in [PR 30](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/pull/30),
input commit `b1ebb2fb92d7108ac4f4ffd577ae05acd4cd7e9a`:

- [positive_cut_decomposition.md](../../stage40_20261124/compact/positive_cut_decomposition.md);
- [nonlinear_cut_partition.md](../../stage40_20261124/compact/nonlinear_cut_partition.md).

The new result here extends that input to curved, shifted, complete compact
fields, independently weakened interactions, and optional deletion of the
hard Haar factors. It includes exponentially supported fine-Pfaffian atoms.
Its partition comparison is integrated; no conditional supremum over a
fixed rough exterior is asserted.

## 1. Relative version of the published positive identity

Use the actual 244 nonforest links and all 80 orbit Haar variables per
side-three cell. Fix an arbitrary coarse staircase `E`. For this section
write the relative field as `U_e=E_e exp(i w_e·sigma/2)`, with real `w_e`.
The vector need not be principal. For each plaquette replace the published
`s_p` by

\[
                  s_p^{\rm rel}=\|1-U_pE_p^{-1}\|^2 .        \tag{1}
\]

Every plaquette used in either certified filling has `E_p=1`. Therefore
all residual and averaged filling inequalities are unchanged by (1).
On an unused corner plaquette their two filling columns vanish. Replacing
its residual action term by (1) consequently gives the same algebraic
identity for the exact positive relative action `S_rel` of the current
[curved stability proof](../integration/curved_relative_stability.md).

To state the identity explicitly, retain the published residual squared
distance `delta_e²`, reference distance `r_e²`, boundary indicator `b_e`,
thin-path distance `t_a²`, averaged-path distance `d_ar²`, and actual
nonnegative filling counts `n_e,m_ep,ell_ar,m_ar,p`. Its plaquette weight is

\[
 w_p=2\sum_e n_em_{ep}
        +\frac{216}{81}\sum_{a,r}\ell_{ar}m_{ar,p}\le3408.
\]

Then, by exactly the published cancellations,

\[
\begin{split}
 \mathcal S_{\rm rel}(w)={}&\frac1{1704}\sum_e r_e^2\\
 &+\frac1{1704}\sum_e[2\delta_e^2+2b_et_a^2-r_e^2]\\
 &+\frac2{1704}\sum_e
              [n_e\sum_p m_{ep}s_p^{\rm rel}-\delta_e^2]\\
 &+\frac{54}{1704}\sum_a
              [\tfrac4{81}\sum_r d_{ar}^2+V_{g,a}-t_a^2]\\
 &+\frac{216}{1704\cdot81}\sum_{a,r}
              [\ell_{ar}\sum_p m_{ar,p}s_p^{\rm rel}-d_{ar}^2]\\
 &+\sum_p(2-w_p/1704)s_p^{\rm rel}
                     +\frac{275}{284}\sum_a V_{g,a}.
\end{split}                                                   \tag{2}
\]

Every term in (2) is nonnegative for every real `w`. In particular the
normalizer has not been removed from the kernel triangle bracket. One
direct check of that bracket writes the mean of `||T-P_r||²` as `A`:
the averaged squared triangle inequality gives
`||T-bar U||²<=2A+4(1-q)`, while `1-t<=A/2` and
`V_g>=4(t-q)`. Their sum gives `||T-bar U||²<=4A+V_g`.
This also covers a zero arithmetic path mean.

The equality (2) is a relative adaptation of the published identity,
not a new attribution of that identity. In particular the old statement
with general curved coarse links concerns `S_W+sum V_g`, whereas (2)
concerns `S_rel`, which vanishes at its staircase center.

## 2. A harmless wall for auxiliary full-real comparisons

The original compact integral only needs
`|w_e|<=2pi+sqrt(3)/1920<3pi` after shifting to the actual mean.
For auxiliary integrals on the entire real space, replace each on-site
term in (2) by

\[
 \frac1{1704}\left[
 4\sin^2(|w_e|/4)+(\max\{0,|w_e|-3\pi\})^2\right].         \tag{3}
\]

The added wall is exactly zero on the original compact integration
domain. It does not alter the actual theory. On all real vectors,

\[
 4\sin^2(|w|/4)+(\max\{0,|w|-3\pi\})^2
                  \ge\frac{2}{49\pi^2}|w|^2.                \tag{4}
\]

For `|w|<=3pi`, the chord bound from the curved proof is sufficient.
For `3pi<=|w|<=7pi/2`, its square is at least
`2-sqrt(2)>=1/2`, while the right side is at most `1/2`.
For `|w|>=7pi/2`, the wall is at least `|w|²/49`.
The resulting on-site coefficient is `1/(41748pi²)`.

Each other positive term in (2) has zero value and gradient at zero.
Its full vacuum quadratic is positive semidefinite and has the same
finite support. The quadratic of (3) is `|w_e|²/6816`.
For every non-on-site positive term, allow any combination

\[
   t\,f(w)+u\,f_2(w),\qquad t,u\ge0,\qquad t+u\le1,        \tag{5}
\]

where `f_2` is that full vacuum quadratic. On each on-site term require
`t+u=1`. Thus one may delete a non-on-site term, retain it, or replace
it by its quadratic, independently at every location. All choices
preserve the lower bound `sum_e |w_e|²/(41748pi²)`.

No global differentiability of the wall at `3pi` is required. Its
quadratic near zero is exact; the probability estimates need only
its positivity, measurability, and quadratic bounds.

## 3. Shift errors and complete Pfaffian atoms on all real fields

Use the actual complete lifted stationary vector `v`, constants `B,F`,
and force `124416` in the curved stability theorem. In particular,

\[
 \|v\|_\infty\le2B(F\delta+124416g^2),\qquad
 \|v\|_\infty\le\rho,\qquad \rho=1/1920 .                  \tag{6}
\]

In this section the second-order difference of a function at `v` means
`f(v+w)-f(v)-f'(v)w`. Keep all such terms, including every constant
and linear subtraction in this identity. The full stationary equation
ensures that their linear terms add to zero in the actual action.

The local errors which change the positive relative energy at zero
into the actual shifted gauge energy are:

1. The second-order difference of each relative plaquette or kernel
   term at `v`, minus its original zero-centered value at `w`.
2. The second-order difference of each curvature comparison term
   `-2 ReTr[(U_pE_p^{-1}-1)(E_p-1)]` at `v`.

The sum of their absolute values is bounded, for every real `w`, by

\[
 [C_{\rm shift}\|v\|_\infty+432\delta]\sum_e|w_e|^2,
 \quad
 C_{\rm shift}=2592+8K,
 \quad K=36\rho^{-2}+\rho^{-3}+3\pi\rho^{-4}.               \tag{7}
\]

The only extension beyond the earlier shifted theorem is the absence
of an upper bound on `w`. In the large case of its kernel proof,
`max |w_e^a|>=rho` implies
`max |w_e^a|<=sum_e |w_e|²/rho`. Its linear Taylor term then costs
at most `||v||_infinity sum |w_e|²/(2rho³)`. The other two large-case
costs are `36/rho²` and `1/(4rho³)`. Their total is below `K`.
In the small case the existing fixed-chart third-derivative proof
applies. The plaquette and curvature derivative bounds were already
global real bounds. Equation (7) is therefore an absolute termwise
bound, so each of these errors may independently be multiplied by
any coefficient in `[-1,1]`.

Use the exact real scalar compact atoms

\[
 \log\mathcal W_f=\sum_Y F_Y,
 \qquad\sup_x\sum_{Y\ni x}e^{a|Y|}\|F_Y\|_s\le J           \tag{8}
\]

from [the complete compact proof](global_compact_inverse_logarithm.md).
They include the absolute Pfaffian constant; a constant atom has zero
second-order difference. The radius `s` works about every real additive
Pauli center. Its complete degree-two coefficient bound gives

\[
 \left|F_Y(v+w)-F_Y(v)-F_Y'(v)w\right|
 \le\frac{\|F_Y\|_s}{s^2}
                  \sum_{e\ {\rm in\ its\ support}}|w_e|^2.
\]

Indeed its second derivative in two scalar-supremum directions costs
at most `2||F_Y||_s/s²`, and the integral Taylor factor is `1/2`.
The estimate is valid along every real segment, because each center
still gives unitary compact links. Summing a surviving atom through
the tail of each link proves

\[
 \sum_Y\left|F_Y(v+w)-F_Y(v)-F_Y'(v)w\right|
                         \le\frac J{s^2}\sum_e|w_e|^2.       \tag{9}
\]

Every Pfaffian second-order difference can consequently also be
multiplied independently by a coefficient in `[-1,1]`. This is a
termwise support bound. A bound on only the Hessian of their total
sum would not have justified these independent deletions.

## 4. The complete interpolation family and common stability rectangle

Form the auxiliary action by adding a choice (5) for every positive
gauge atom, a permitted coefficient for each local error in (7), and
`-g²` times the independently weighted differences in (9). On-site
choices retain their full convex pair. All terms have zero value and
gradient at `w=0`.

The physical endpoint uses every nonlinear positive term, every
actual shift/curvature error, and every full Pfaffian difference.
On its original compact domain its action is exactly
`H(v+w)-H(v)`. The wall is zero there. The Gaussian endpoint uses
every positive vacuum quadratic and deletes all errors. The choices
between them are explicitly auxiliary positive scalar laws.

Keep the earlier existence rectangle for `v`, and additionally impose

\[
\begin{split}
 \delta&\le\min\left\{1,
 \frac1{166992\pi^2(2BF C_{\rm shift}+432)}\right\},\\
 g^2&\le
 \frac1{166992\pi^2(2B\cdot124416 C_{\rm shift}+J/s^2)}.
\end{split}                                                   \tag{10}
\]

These are positive and independent of volume. Equations (6)–(10)
make the complete absolute error at most
`sum |w_e|²/(83496pi²)`. Every allowed interpolation therefore obeys

\[
 \boxed{
 \frac1{83496\pi^2}\sum_e|w_e|^2
 \le H_{\rm int}(w)
 \le\left(\frac{217}{9}+\frac1{1704}
                    +\frac1{83496\pi^2}\right)\sum_e|w_e|^2.}
                                                               \tag{11}
\]

For the upper bound, any positive mixture is at most the sum of the
complete nonlinear positive action and its complete vacuum quadratic.
Each has upper coefficient `217/18`; the wall costs at most
`sum |w_e|²/1704`. All omitted errors are dominated by their full
absolute bound. Equation (11) holds on all real fields and when any
subset is set to zero.

## 5. Exact Haar deletion and the uniform marginal theorem

Set `w=g phi`. At each nonforest link allow an independent number
`0<=tau_e<=1` and use the positive measure

\[
 \frac1{16\pi^2}\left[
  (1-\tau_e)J(v_e)
  +\tau_e J(v_e+g\phi_e)
               \mathbf1_{|v_e+g\phi_e|\le2\pi}\right]d^3\phi_e,
 \qquad J(u)=\left[\frac{\sin(|u|/2)}{|u|/2}\right]^2.       \tag{12}
\]

The product of (12) at `tau=1` is the actual shifted Haar measure.
At `tau=0` it is constant Lebesgue density with the exact retained
factor `J(v_e)/(16pi²)`. All Gaussian moments have the same upper
bound as the actual shifted measure. On the fixed cube with every
scalar component of `phi_e` in `[-1,1]`, its density is at least
`1/(4pi^4)` for every `tau`, because `g<=1` and `|v_e|<=sqrt(3)/1920`.
Thus optional removal of a hard factor has not been treated as a
change to a normalized probability without its exact density.

Here are explicit regularity constants for the whole family. They are
deliberately conservative, to avoid inferring a support count from a
matrix-endpoint bound. Every filling word has length at most 22. Its
swap prefixes and plaquette factors lie within 24 fine edges of its
anchoring coarse root. A connected cell support of maximum-coordinate
diameter at most 20 therefore suffices. This larger bound also covers
all local shift and curvature errors. Write

\[
 b=41^4,\qquad
 Q_{\rm loc}=b\,[6000+(209952+4K)\rho+34992].                \tag{13}
\]

To verify the number 6000, a positive atom is bounded by a nonnegative
coefficient times the sum of squared link coordinates in its support.
The seven lines of (2), with the wall added to the first, admit the
following per-atom coefficient bounds and per-cell anchor counts:

| Type | Coefficient bound | Anchor count |
|---|---:|---:|
| On-site, including wall | 1 | 244 |
| Link/thin triangle | 1 | 244 |
| Residual filling bracket | 2 | 244 |
| Averaged kernel triangle | 1 | 4 |
| Averaged filling bracket | 3 | 324 |
| Residual plaquette | 8 | 486 |
| Remaining kernel | 1 | 4 |

Their sum is `5844<6000`. For example, a four-factor chord square is
at most four times the sum of squared coordinates of its distinct
link variables; filling lengths are at most 18. These give
`2·18²·4/1704<2` and `216·18²·4/(1704·81)<3` for the two filling
rows. A kernel has the complete upper bound `sum |w_e|²/18`.
The vacuum quadratics obey the same bounds by taking the limit at zero.

The plaquette shift error costs `432rho` per plaquette and the kernel
shift error costs `K rho` per kernel. The curvature error costs 72
per plaquette when `delta<=1`. Their anchor sums are respectively
`209952rho`, `4K rho`, and `34992`. Multiplying by the possible
`b` anchoring cells proves (13) as a rooted coefficient bound.

For two disjoint cell regions, a local cross term's three evaluations
cost at most twice its quadratic bound. A Pfaffian atom whose support
meets two cells at maximum-coordinate distance `r` has fine support
cardinality at least `r`. Summing through the 81 possible fine roots
in one cell gives a sufficient common regularity kernel

\[
 \Psi_{\rm int}(r)=
       \left[4Q_{\rm loc}e^{20a}+\frac{324J}{s^2}\right]e^{-ar}.
                                                               \tag{14}
\]

This uses `g²<=1`; it includes all independently weighted long
Pfaffian atoms. The factor 324 is `4·81`, where four pays the
three-evaluation bound and the `1/2` regularity convention.
Equation (14) is decreasing and summable. The common lower bound,
cube upper bound and measures are (11)–(12). The uniform-family
Ruelle theorem, with the finite-torus terminal replacement explicitly
proved in [the reviewed marginal note](../integration/curved_compact_marginals.md),
therefore applies to every member of this family.

Let `delta_int` denote its finite common exponential constant. It is
an existence constant for the displayed common data; it is not a
numerically evaluated number. Set

\[
 \begin{split}
 t_0&=\frac1{333984\pi^2},\\
 B_{\rm int}&=\max\left\{1,e^{\delta_{\rm int}}
             (584472\sqrt{426}\,\pi^{5/2})^{244}\right\}.
 \end{split}                                                  \tag{15}
\]

The one-link Gaussian integral in (15) is exact. Half of the lower
coefficient in (11) gives marginal exponent `1/(166992pi²)`;
halving again gives `t_0`. Thus for every specified set of links,
every interpolation, and every choice of Haar factors,

\[
 \boxed{
 \mathbb E_{\rm int}\exp[t_0\sum_{e\in I}|\phi_e|^2]
              \le B_{\rm int}^{|I|},\qquad
 \mathbb E_{\rm int}|\phi_e|^2
              \le333984\pi^2\log B_{\rm int}.}              \tag{16}
\]

All exterior fields are integrated. No conditional exterior statement
is needed or obtained.

## 6. Local integrated partition ratios

Let `D` be any set of whole coarse cells. Change only interaction
coefficients whose declared support meets `D`, and only Haar factors
at links in `D`. For the interaction part assume the total coefficient
variation of each original positive atom and its quadratic is at most
two; each error coefficient varies by at most two. This includes
deleting every cross interaction or moving between any two of the
allowed endpoints by a straight interpolation.

There are at most `244b` link variables in any local declared support.
Summing a changed local atom through a cell of `D` bounds its
coefficient times support size by `244b Q_loc |D|`. For the Pfaffian
atoms, each fine support has at most `4|Y|` link variables. Equation
(8), and `|Y|e^{-a|Y|}<=1/a`, give the size-weighted bound

\[
 \sum_{Y:\,Y\ {\rm meets}\ D}
        \frac{g^2\|F_Y\|_s}{s^2}\,4|Y|
              \le\frac{324J}{a s^2}|D| .                    \tag{17}
\]

Use the moment (16) in the exact thermodynamic derivative
`d log Z/dt=-E[d H_int/dt / g²]`. The energy is already written
in shifted variables; every quadratic bound contributes `g²|phi|²`,
which cancels this denominator. For the interaction changes this proves

\[
 |\log Z_1-\log Z_0|
 \le 2\cdot333984\pi^2\log B_{\rm int}
       \left[244b Q_{\rm loc}+\frac{324J}{a s^2}\right]|D|.
                                                               \tag{18}
\]

The same family also controls removal of a hard Haar factor. For an
interior parameter `tau_e<1`, differentiate (12) directly, not its
possibly singular logarithm. The absolute difference of its two
bracketed densities is at most one. The marginal density of the
cell containing that link is bounded by
`exp(delta_int-|phi_x|²/(166992pi²))`. Integrating its full 244-link
Gaussian gives a derivative bound at most `B_int`. The endpoint
`tau_e=1` follows by dominated convergence. At most 244 links per
changed cell consequently contribute the additional logarithmic
ratio bound `244B_int |D|`.

Combining the two changes gives the explicit local constant

\[
\begin{split}
 C_{\rm part}={}&667968\pi^2\log B_{\rm int}
       \left[244b Q_{\rm loc}+\frac{324J}{a s^2}\right]
                    +244B_{\rm int},\\
 \boxed{e^{-C_{\rm part}|D|}\le Z_1/Z_0
                          \le e^{C_{\rm part}|D|}.}
\end{split}                                                   \tag{19}
\]

The constant is independent of the total torus, the shape of `D`,
and its possibly rough exterior. It concerns two complete integrated
partition functions on the same variable space, with exactly specified
coefficient changes. It is not a bound on their conditional integrands
at each exterior field.

In particular remove **all** interactions, including long Pfaffian
differences, whose support meets both `D` and its complement. Retain
the product shifted Haar measures. At the deleted endpoint the action
and measure factor exactly, so

\[
          Z_0=Z_D Z_{D^c},\qquad
 e^{-C_{\rm part}|D|}\le\frac{Z_1}{Z_DZ_{D^c}}
                              \le e^{C_{\rm part}|D|}.       \tag{20}
\]

Every variable in both regions is still integrated. At the physical
endpoint the common factors outside `Z_1` are exactly
`K_0^(4V_c) exp[-H(v)/g²] g^(732V_c)` in the original normalization.
They have not been discarded or replaced by vacuum estimates. The
auxiliary endpoint can be assigned that same common factor when
forming the ratio. Its regional potentials have zero value at zero;
no hidden extensive constant from a discarded Pfaffian atom remains.

## 7. Source interface and what remains open

The full retained/source density is the exact one in
[global_compact_sources_and_surgery.md](global_compact_sources_and_surgery.md).
It is kept when the scalar laws above are used to estimate its
coefficients. The interpolated scalar laws away from the physical
endpoint are auxiliary; their weights are not asserted to be physical
Pfaffians. The physical endpoint contains the entire fine Pfaffian,
and the retained coarse Pfaffian remains necessary before calling a
scalar gauge marginal physical.

Equations (19)–(20) give a new all-compact, curved, integrated local
normalization bridge, together with stability under explicitly permitted
quadratic replacements and hard-factor deletions. They do not yet
factor the activity of two separated bad regions or bound the full
connected source logarithm. A positive one-copy polymer construction
must still prove that its exact defect products and their connected
support sums obey the required Banach norm. Scale propagation is
also separate: this theorem uses the actual first bare Wilson gap
and the displayed compact atom family.

## Verification record

The displayed rational coefficients, the anchor sum `5844`, the two
filling-coefficient bounds, the wall coefficient, and the Gaussian
radical in (15) were checked with exact Python `Fraction` arithmetic.
A byte-level scan found and removed a serialization control character;
the proof files contain no such remaining character. These finite checks
verify only those arithmetic and file-integrity statements. The analytic
claims above are the proof and the separately attributed scope review.
