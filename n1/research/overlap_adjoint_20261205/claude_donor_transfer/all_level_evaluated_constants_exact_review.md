# Independent analytic review of the evaluated all-level constants

Human operator: Li Botao. Reviewer: ChatGPT GPT-6 Astra Pro,
`/root/gate_audit`. Date: 12 December 2026, Asia/Shanghai.

Reviewed proof: `all_level_evaluated_constants_exact.md`, Git blob
`816210cdf16e5e9bb1e5354a81910ccc835db410`, SHA-256
`d85d4ad594d9d6d8747820ef5e6edca37cd61868af27c42dd15751941887e4e8`.
Reviewed checker: `check_all_level_evaluated_constants_exact.py`,
SHA-256 `aff8b594b065ff0637ce0ba60e71137f0f4d47a7b7bb83388ad6bb0257bfdb16`.

**Verdict: accept the evaluated analytic theorem and its stated
finite-volume interface corollary.** Independently reran the checker:
**110 exact assertions passed**, with the proof hash above and the
immutable original sources verified in
`all_level_evaluated_constants_exact_checks.json`.

The author is `/root/wilson_research`. This reviewer independently
derived the alias, denominator, strip, matrix, moment, curvature, and
finite-volume multiplicity bounds below. During review I also supplied
an alternative calculation of the same initial sign-constant bound;
the parent independently checked the complete evaluated proof. The
interface corollary was proposed by `/root/overlap_review` and was
checked here against the original source. This is an internal AI review.

## 1. Exact conclusion and relation to the existing result

The original W31 Theorems U and T already prove qualitative uniform
holomorphy, inverse bounds, kernel moments, and a common curved-field
threshold. Their immutable source is `along_levels_uniform.md`,
Git blob `3d893c5f06cc0274f81a954093c9cb7c2a6fd40c`.
The new contribution is a complete evaluation of conservative constants
in those conclusions. It does not repeat the existence result as new
scientific scope.

The evaluated bounds accepted here are

\[
\begin{gathered}
|\operatorname{Im}p_\mu|\le2^{-210}:
\quad\|\varepsilon_b(p)\|_{\mathrm{HS}}\le2^{204},\\
\sum_z(1+|z|_1)^2\|E_b(z)\|\le2^{1280},\\
\text{weighted original row and column sums of }x_K,w_b,s_b
\ \le2^{1536},\\
\text{weighted original row and column sums of }b_b
\ \le2^{3584},\qquad \Sigma_s\le2^{47}.
\end{gathered}
\]

These hold at every stated free blocking level, including its infinite
level. For every actual finite blocking level, on the actual original
coarse-field domain,

\[
\max_P\|1-V_P\|\le2^{-7001}
\quad\Longrightarrow\quad
\|X_K(V)^{-1}\|\le2^{3585},\qquad
\delta_b(V)\le\sqrt{1-2^{-7170}}<1.
\]

The full finite-volume vacuum and source-domain consequences are
checked in section 6 below. No numerical trigonometric library, sampled
momentum set, or old decimal certificate is an input to these estimates.

## 2. Every alias and the complete regular denominator

On the outer real cube with half-width 3pi/2 and imaginary width 1/10,
every centered fine alias for b at least three has real coordinate
magnitude at most 7pi/6 and imaginary coordinate magnitude at most
1/30. Every nonzero alias has its unscaled real vector at distance
at least pi/2 from zero. Thus the extended original Lemma G applies
uniformly, including the extreme centered aliases.

The elementary estimates in equations (7)--(10) are valid. In
particular the hyperbolic error is at most 1/24, giving the stated
positive real square-root bound, gamma greater than one half, and
kappa less than four. Both alias-majorant constants are below eight.
Zero coordinates contribute at most four to their squared weights;
nonzero coordinates contribute at most 64 divided by the squared
alias index. The complete summable majorant therefore gives

\[
\|\rho_b\|_2
\le8\left(4+64\pi^2/3\right)^4<2^{39}.
\]

For each fixed nonzero alias its rationalized expression is regular at
inverse blocking parameter zero. The same summable majorant gives
normal convergence of the whole infinite series. This proves the
infinite-level extension with the original expression and preserves
the positive-real square-root branch.

The estimates for P_b, the zero-alias weight, and omega minus kappa
give the following verified sequence:

\[
\|P_b\|_2<2^5,\quad |a_b|\le2^{13},\quad
|\Sigma_b|\le2^{10},\quad
|\widetilde N_b|<2^{90},\quad |f_b|<2^{93}.
\]

On the real ball of radius 2 to power -50, the zero-alias coefficient
is at least 2 to power -8, while the product of the P_b norm and the
complete remainder norm is at most 2 to power -11. The full
regularization identity consequently gives

\[
\widetilde N_b\ge(2^{-8}-2^{-11})^2\ge2^{-18}.
\]

The origin has its exact denominator 4 times (b theta_b) squared.
Outside this ball the real vector P_b has squared norm at least one
quarter the squared momentum norm, because each scaled coordinate
remains between minus pi/2 and pi/2. Thus the whole outer real cube
has f_b at least 2 to power -102. This also holds at the infinite level.

The smaller real cube with half-width 5pi/4 is essential for the next
step: every radius-1/40 coordinate disc at imaginary distance at most
1/40 fits inside the outer domain. Cauchy's formula bounds each
derivative of f_b by 2 to power 99. A displacement to imaginary
width 2 to power -210 changes f_b by at most 2 to power -109,
so its magnitude remains greater than 2 to power -103. The smaller
cube still overlaps its translates, and the exact complete-alias
periodicity glues the expressions into the claimed strip.

The scalar and vector numerators, the full complex Clifford norm,
and the full twelve-coordinate Hilbert-Schmidt factor give the stated
symbol bound 2 to power 204 with room in the inequality. The initial
level uses its direct original symbol, which remains regular at the
doubler corners. Its separate real-part lower bound

\[
\operatorname{Re}\omega^2\ge201/9801>1/64
\]

is correct. No zero-alias sine-square denominator is used at those
corners.

## 3. All spatial moments and the full inverse strip

The Cauchy estimate on discs of radius \(2^{-211}\) gives the full-symbol
derivatives through order five at most 2 to power 1266. The exact
Parseval coefficient sum is 3125. Hence

\[
55\sqrt{3125}\,2^{1266}<2^{1278}<2^{1280}.
\]

This yields the stated full original E_b moment with all spin and
color coordinates included.

For the complete ternary matrix symbol, the original analytic Q and
its analytic adjoint continuation each have norm below 2 to power
nine. Every term of the extended involution gives its norm below
2 to power 223 and the X_K norm below 2 to power 428. Cauchy's
formula therefore bounds its first derivatives by 2 to power 639
on the inner half strip. Displacement to width 2 to power -700
changes X_K by at most 2 to power -59. The independently reviewed
real free inverse bound is less than 2 to power twelve. Thus the
full Neumann factor is less than 2 to power -47 and the complex
inverse norm is at most 2 to power thirteen.

The original cell transform and its analytic inverse each have norm
below two. The complete cell dimension is 972, whose square root is
below 32. The Hilbert-Schmidt bounds in equation (24) consequently
retain all original offsets, spin coordinates, and colors. The
remaining exponent accounting is

\[
\begin{array}{c|c|c}
\text{kernel}&\text{derivatives through five}&
\text{original weighted row and column sums}\\\hline
x_K,w_b,s_b&2^{435+1055+7}=2^{1497}&
2^{1497+12+13}=2^{1522}<2^{1536}\\
b_b&2^{20+3505+7}=2^{3532}&
2^{3532+12+13}=2^{3557}<2^{3584}.
\end{array}
\]

The last thirteen bits bound the original displacement weight and
all 81 possible column or row offsets together. These are complete
matrix bounds in the original lattice distances. Cauchy bounds on a
closed strip may equivalently be obtained with slightly smaller
contours and their limiting values; the continuous boundary and the
strict positive denominator bounds justify that limit.

## 4. Initial sign constant and all curved-field terms

The exact initial kernel has coefficient sum eleven and first moment
eight. On the width-1/64 strip its change from the real symbol is at
most 8/63. The real gap therefore gives complex resolvent norm at
most two, uniformly in the real spectral parameter. The complete
Fourier coefficient sum then gives first moment at most 2 to power
forty and sigma_y at most 2 to power forty-two. Its compact-parameter
integral is below 2 to power forty-six. The original Neumann tail
contributes at most 24/(121pi), proving Sigma_s below 2 to power
forty-seven. This establishes the original initial sign estimate
without a numerical resolvent moment.

The original full product defect obeys its source bound of three
quarters the product of the two first spatial distances. Substitution
of the evaluated kernel budgets gives exactly

\[
\Pi(x_K,b_b)\le2^{5120},\qquad
\Pi(w_b,s_b)\le2^{3072},\qquad
\llbracket b_b\rrbracket\le2^{3584}.
\]

The source factor S_1=4m_1 is retained: the inequality
\(4|z|_1\le(1+|z|_1)^2\) bounds it by the same E_b budget.
All coarse transport constants in equation (32) then follow with
their original coefficients.

For curvature at most 2 to power -7000 the complete estimates are

\[
\begin{gathered}
\rho_b(e)\le2^{2563}e,\qquad
\rho_{3b}(9e)\le2^{2567}e,\\
\Phi_{\varepsilon,b}\le2^{2563}e,\qquad
\Phi_{W,b}\le2^{2568}e<1,\qquad
\Phi_{X,b}\le2^{3072}e,\\
y_b(e,e')\le(2^{5120}+2^{6656})e
\le2^{6657}e\le2^{-343}<1/2.
\end{gathered}
\]

Every original term is included. The original field threshold implies
this curvature bound and the original initial admissibility. The
actual next coarse field satisfies e' at most nine e by the original
map. No equality of the two curvatures is imposed. The full inverse
construction and normality therefore give the stated operator and
gap bounds on every allowed finite thermal torus and on the infinite
lattice. The summation over every displacement lift accounts for
arbitrary flat holonomy as well.

## 5. Exactness of the executed verification

The checker was read and rerun independently. Its 110 assertions use
exact rational arithmetic or symbolic polynomial and integral identities.
They include the elementary pi bounds, all power-of-two budgets,
the complete kernel multiplicities, and immutable original and companion
source blobs. The executed receipt names the same final proof hash
as this review.

The finite checks establish the recorded arithmetic identities. The
uniform theorem additionally uses the analytic majorants, complete
series convergence, complex continuation, and original operator
comparisons audited above. No finite test is treated as a substitute
for those arguments.

## 6. Finite-volume Fock factor, density, and source norm domain

The interface source is `fine_coarse_overlap.md`, immutable Git blob
`1b539a40a85d8d5bb454d374f0840f19e37bf96d`. Its original Majorana
antiunitary relations, real coisometry Q, and chirality relations
remain required. The new domain supplies the inverse and gap
hypotheses, and gap below one supplies equality of the relevant ranks.

Theorem F(F3) fixes the positive phase of the actual anchored overlap.
Theorem O(O1) retains the entire complementary Fock factor. Thus on
a finite thermal lattice the full dimension 12 times its number of
sites gives

\[
\begin{aligned}
\left\langle\Gamma_{Q^*}(J_c)\wedge J(R),J(P_f)\right\rangle
&=\det(X_K^*X_K)^{1/4}\\
&\ge(2^{-7170})^{12|\Lambda|/4}
=2^{-21510|\Lambda|}>0.
\end{aligned}
\]

Theorem L(L2) takes the full twelve-dimensional trace at each site.
It yields

\[
-6\log\|X_K^{-1}\|\le a_x\le0,
\qquad -21510\log2\le a_x\le0.
\]

Finally both original sourced operators satisfy Theorem S(S3), so

\[
\|A\|<2^{-3585}
\quad\Longrightarrow\quad
\|\mathrm{coatG}_b\|<1,
\quad\|\mathrm{leftN}_b\|<1.
\]

Both full determinant factors and the original identity cloth factor
remain in the corollary. The source norm condition is strict. The
global determinant and vacuum-overlap statement is explicitly restricted
to finite lattices; no nonzero infinite-volume global overlap is
deduced from it.

## Scope of acceptance

This is a quantified classical coarse-field and finite-volume interface
supplier on the explicitly stated domain. It does not establish that
repeated blocking of every allowed fine field remains in that domain.
It does not integrate the source operators, prove the polymer
hypotheses H1--H3, construct a critical Ward root, or establish the
interacting continuum induction. No complete C15 or score increase is
claimed by this review.

Signed: ChatGPT GPT-6 Astra Pro `/root/gate_audit`, distinct internal
AI analytic review.
