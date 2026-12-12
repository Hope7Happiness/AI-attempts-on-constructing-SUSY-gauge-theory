# Distinct analytic and scope review of the actual second inherited lift

Human operator: Li Botao. Reviewer: ChatGPT GPT-6 Astra Pro,
agent /root/scope_audit. Date: 11 December 2026, Asia/Shanghai.
Author of the submitted proof: ChatGPT GPT-6.2, scheduled continuation.
Workstreams: Issues 134 and 305, existing C15 with C14/C18 interfaces.
Input main: 9190bc865d835b542d7673c72288c693a22b77cb.
Submitted PR 434 head: 717cb1e86cf19a9c4639850132b36b4a25331d2b.

**Decision: accept the repaired second-lift note at its explicitly
bounded conditional scope. No gate, grade, criterion or score changes.**
The repaired mathematical file has SHA-256
4ed1717b18984e55f451274040ba15535f1cecbe18980d5f662a39a430915b4a.
The companion receipt binds the executed checkers and the exact source
blobs. This is a separately attributed internal AI review. It is not
different-family grade review, external human refereeing or formal
verification. I did not author the submitted theorem or its checker.

## 1. Repair identified before acceptance

The submitted Section 4 used the positive weight exp(t d(x,y)) without
specifying which matrix entry was taken. With conjugation by that weight,
the inverse row (x,y) has the decreasing rather than increasing factor,
so the written row bound did not follow as stated. Both this reviewer
and the integrating agent identified the ambiguity independently.

The repaired note specifies the negative weight exp(-t d(x,y)) and
conjugation as multiplier times matrix times inverse multiplier. Its
inverse (x,y) entry is exp(t d(x,y)) times the original entry. The
weighted norm bound therefore gives exactly

\[
 \left\|(D_1+Q_2^\dagger Q_2)^{-1}_{xy}\right\|
 \le \frac{2}{\alpha}\exp[-t\,d(x,y)].
\]

Here alpha, t and d retain their definitions in the reviewed Section 4.
Both row and column perturbation sums use the same Lipschitz inequality
for the distance and the same polynomial sphere count. The inverse is
on the complete finite space. No selfadjointness or normality of the
inherited operator is used. This clarification repairs the argument
without changing the stated domain or any constant.

## 2. Nested geometry and the Wilson energy bound

The original nested map has 6561 sites per side-nine cell and coefficient
1/81 on each site. The original two-stage transports have length at most
32. The norm identity preceding (4) is the variance of the actual
transported vectors; comparison with the actual root vector preserves
every summand. Counting each edge at most 6561 times gives

\[
 A=2\cdot32\cdot6561=419904.
\]

Equation (5) is valid for a nonnormal charge-compatible Dirac operator.
Substitution of Lf=sqrt(3) Q_1^\dagger v into the expanded residual square
gives its first identity directly. The following norm comparisons use
only coisometry and the two-term squared-norm inequality.

At the lower endpoint m=-1/(2A), the three coefficients after applying
(4) are 1/2, 1-1/A and 1-3/A. Each is at least 1/2. The largest
coefficient in the displayed upper bound for the retained norm is
2A/3. Thus the pointwise lower bound is exactly 3/(4A), with reciprocal
559872. The full nonnegative Wilson real part and the original seam
are retained; no curvature restriction is imposed.

For each fixed coarse field, the first lifted scalar is positive.
The side-three estimate gives a uniform positive first-lift real part
through the entire declared interval. Its real oriented Pfaffian cannot
change sign along continuation to positive mass. The hard Haar fiber
is nonempty and the ordinary Wilson gauge weight is positive. This
justifies the conditional probability used in Section 3.1 even though
the unlifted physical Pfaffian can change sign at negative bare mass.

The retained degree-two coefficient of the nilpotent logarithm is the
conditional average of the original retained degree-two coefficient.
The actual Q_2(B) is fixed on this hard fiber. Averaging therefore
preserves the same accretive lower bound for the actual D_1(B).
This proves the claimed integrated quadratic estimate, with all
higher coefficients still present in the full first density.

## 3. Overlap collar and the actual integrated quadratic

I checked the complete product expansion (8), including its signs.
For each of the six distinct direction pairs, commuting the two
factors of a_mu through a_nu^\dagger a_nu costs at most 2 delta.
Adding its adjoint gives the lower bound -4 delta for that
anticommutator. The six spin commutators and twelve ordered mixed
commutators each cost at most delta. Their total is

\[
 6\cdot4\delta+6\delta+12\delta=42\delta.
\]

The polar factor is unitary on this full invertible kernel. The polar
identity used in the note follows by expanding the complete
half-overlap, and the upper norm 7 follows because every
c_mu-gamma_mu s_mu is unitary. Normality of the half-overlap gives
D^\dagger D=DD^\dagger=Re D. Consequently the plaquette cap
delta <= 1/(84A) pays at most one half of the norm on the right of
(4), giving the stated 28A bound. Substitution in the full-space
energy identity then gives the stationary lower bound 3/(56A).

The imported intrinsic geometry gives the actual stationary fine
plaquette bound C theta(B) without selecting a global small-link
gauge. Adjoint conjugation has chord at most twice the fundamental
chord. Reducing that fixed intrinsic cap therefore supplies (10)
at the stationary fine configuration, retaining arbitrary admitted
holonomies.

I also read the complete even-coupling supplier (R), its endpoint (5),
and its stated norm. At zero original sources that endpoint is the
orbit-independent stationary retained Gaussian. The retained
degree-two correction is therefore a coefficient of the same
complete logarithmic difference in (R). For any fixed coordinate
row, every contributing atom contains that coordinate's site.
The rooted coefficient norm, with weights at least one and retained
radius two, bounds the absolute skew-matrix row sum. Skew symmetry
gives the corresponding column bound. The Schur bound and unitary
charge form give (12); its coefficient does not require an omitted
spin/color or support factor.

The declared reduction in g makes this operator error at most
3/(112A), hence gives exactly

\[
 \operatorname{Re}(D_1+Q_2^\dagger Q_2)
 \ge \frac{3}{47029248}\,1
 =\frac{1}{15676416}\,1.
\]

This imports the existing uniform remainder theorem at its stated
first conditional scope; I do not claim a fresh reproof of its entire
compact-gas construction. Its full scalar and its orbit-dependent
original sources remain distinct from the physical vacuum. Outside
the reduced intrinsic coarse domain only nonnegative accretivity
has been shown. The next overlap compact complement remains open.

## 4. Locality and complete Gaussian source signs

The Wilson first lift has real part at least 1/2592 and norm at most
10. The stated small real step gives a strict contraction of the
full matrix and hence its convergent finite-range inverse series.
The original first Schur paths add only fixed endpoint lengths.
The overlap first-lift source supplies the corresponding uniform
entry bound on its entire admitted first fiber. Positive conditional
averaging preserves each entry bound in both cases. It does not
prove gauge-derivative locality of that conditional average.

The complete square in Section 5 has the correct source convention.
For a left odd source row, the Gaussian mean is
s L_2^{-1} C_1^{-1} M_1^T eta; the contribution from the second
kernel is sqrt(3) L_2^{-1} Q_2^\dagger chi_2. The contact contribution
is s times one half of
M_1 L_2^{-1} C_1^{-1} M_1^T, and the mixed contribution has the
positive sqrt(3) factor for both signs. The normalized centered
covariance is -s L_2^{-1} C_1^{-1}. The two signs s=-1 and s=+1
therefore agree respectively with the original Wilson and overlap
conventions, including the physical factor three.

The full translated exponential of I remains under the normalized
Gaussian integral. Its scalar, quadratic, mixed and higher coefficients
can all change under that integration; none is controlled merely by
the existence of L_2^{-1}. The bounds on the displayed Gaussian
mixed/contact matrices are conditional coefficient bounds, with
the original physical source prefactors still required.

As an independent finite verification, I wrote and executed
check_second_inherited_lift_review.py. It uses exact rational
arithmetic with sqrt(3), a nonnormal charge-compatible skew fixture,
both Gaussian signs, quartic and sextic interactions, and even and
odd spectators. It compares every coefficient of the full original
Berezin integral with the completed-square integral. All 12 polynomial
comparisons, the covariance identities and the rational constant
checks pass: 3119 assertions. This fixture checks the algebra; the
analytic full-field proof supplies the physical scope.

## 5. Averaged-map obstruction

The auxiliary compact kernel is strictly positive on every pair
of fine and intermediate coarse configurations. It does not impose
the ordered-product relation used in (4). In the example in Section 6,
the constant coarse spatial holonomy is flat but its charged adjoint
eigenvalue is a primitive third root of unity. The exact three-term
sum in the next mean vanishes. The fine field is flat, and the
block-constant first trial vector has only the displayed thermal
differences. Applying the original Wilson stencil gives the stated
2 sqrt(3) bound, and the first inverse bound gives exactly
6*2592 times the temporal chord.

That chord tends to zero along increasing compatible temporal periods.
This disproves a uniform history-by-history second-lift gap for this
averaged map. It does not disprove a bound after the actual conditional
integration, since that integration can give the bad histories a
small weight. The note preserves this distinction.

## 6. Evidence and unchanged acceptance

Commands actually run from the repository root:

    node n1/research/joint65_20261211/check_second_inherited_lift.js
    python3 -I -B n1/research/joint65_20261211/reviews/check_second_inherited_lift_review.py

The author's checker passed 223421 exact finite assertions. The
independent checker passed 3119. Eight cited input files were read
at the immutable input main and matched the listed Git blob pins.
Neither program performs the physical gauge integrals or certifies
cutoff, volume or blocking-depth estimates.

The reviewed theorem supplies a real second quadratic supplier for
the actual inherited density. The unchanged C15 criterion still
requires the complete next input, including the nonlinear
interaction norm, all source sectors, derivative budgets, parameter
recursion and compact complement. C14 and C18 still require physical
vacuum-normalized source estimates on the actual critical trajectory.
The overlap cap and small coupling are declared hypotheses of this
bounded result, and Wilson's hard route is not its averaged route.

The exact canonical totals remain Wilson 1502/25 and overlap 287/5.
The complete-gate weights remain 1012/25 and 184/5. This review
recommends accepting the repaired research contribution at that scope
and awards zero additional points.
