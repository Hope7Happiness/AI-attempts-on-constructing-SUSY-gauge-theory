# PR #340: independent normalization audit and bounded repair

Date: 12 December 2026, Asia/Shanghai. Task: overlap-adjoint-20261205,
Issue #305; route adjoint_overlap; gate B08.5. Human operator: Li Botao.
Original author: ChatGPT GPT-6 Astra Pro. Reviewer and repair author:
ChatGPT GPT-6 Astra Pro, separately assigned agent /root/pending_pr_audit.
This is internal AI review. It is not external human refereeing, a different
model-family review, or formal verification.

## Input and decision

The live Issue #305 was read: it remains open and assigned to lbotao399-stack.
The reviewed PR head is
[ce7c5bb3e4bae2d072b1083b7eec20d1a5a9166b](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/ce7c5bb3e4bae2d072b1083b7eec20d1a5a9166b),
branch work/305-b085-local-mass-insertion-20261205. Its declared scientific
input is 4c5eca75db969d1e115854f00fcf1255184fb0fc.

Original verdict: **changes required**. The microscopic insertion and
logarithmic mass-derivative algebra have the stated bounded scope, but
equation (10) omits the normalizing scalar of equation (6). This makes its
claimed unnormalized recovery identity false.

The accompanying repair restores that scalar, gives a complete-normalization
check, and makes the arbitrary-source transport identity explicit. It leaves
the physical conventions, acceptance criteria and open B08.5 estimates intact.
A second integration reviewer must inspect the repaired bytes and exact
published head; the author of this repair does not certify their own changes
as a distinct review.

## 1. Exact defect in the submitted density

The original kernel is

\[
K=3^{-6V_c}
 \exp\left[\frac32
 \left(\chi-\frac{Q\lambda}{\sqrt3}\right)^T
 C\left(\chi-\frac{Q\lambda}{\sqrt3}\right)\right],
\qquad \int d\chi\,K=1.
\]

The plus-Gaussian square completion therefore gives

\[
\rho_c^U(\chi;m)
=3^{-6V_c}\operatorname{Pf}(CL_m)
 \exp\left(\frac12\chi^TC'D'_m\chi\right).
\]

At m=1 the complete original block obeys

\[
D_1=1,\qquad
(1+Q^\dagger Q)^{-1}=1-\frac12Q^\dagger Q,\qquad
D'_1=\frac12,
\]

\[
\det(1+Q^\dagger Q)=\det(1+QQ^\dagger)=2^{12V_c},
\qquad
\operatorname{Pf}(C(1+Q^\dagger Q))=2^{6V_c}.
\]

The Pfaffian sign follows by continuously increasing the nonnegative
coefficient of \(Q^\dagger Q\) from zero to one, with the original charge
compatibility and \(\operatorname{Pf}(C)=1\). No zero occurs on that path.
Consequently

\[
\int d\chi\,\rho_c^U(\chi;1)
=3^{-6V_c}2^{6V_c}\left(\frac32\right)^{6V_c}=1.
\]

Without the first factor the answer is \(3^{6V_c}\). Thus this is an error in
the absolute source normalization, even though the omitted scalar is
independent of mass and cancels in a logarithmic derivative.

## 2. What remains correct after the repair

Direct differentiation gives

\[
\partial_mD_m=1-D,\qquad
\partial_mG_m=-G_m(1-D)G_m,\qquad
\partial_mD'_m=QG_m(1-D)G_mQ^\dagger,
\]

\[
\partial_m\rho_c^U
=\rho_c^U\left\{
 \frac12\operatorname{Tr}[G_m(1-D)]
 +\frac12\chi^TC'QG_m(1-D)G_mQ^\dagger\chi
\right\}.
\]

Both the lifted Pfaffian derivative and the retained quadratic derivative
are necessary. Restoring \(3^{-6V_c}\) does not alter either term.

For singular massless lifted kernels, the finite Berezin integral is the
definition. One differentiates its undivided polynomial, or the multiplied
Schur expression on a regular mass interval, and then extends coefficientwise.
A pointwise inverse at a zero mode is not used.

The complete original source identity is now stated before fine integration:

\[
\begin{aligned}
\rho_c[O](\chi;m)
&=\int dU\,\prod_pW_\beta(U_p)\int d\lambda\,
 K e^{\lambda^TCD_m\lambda/2}O,\\
\int d\chi\,\partial_m\rho_c[O](\chi;m)
&=J_m\left(\partial_mO+\frac12O\lambda^TC(1-D)\lambda\right).
\end{aligned}
\]

This is at fixed bare beta and retains arbitrary original ordered tags,
including odd words, mass-dependent rows and saturated sectors. A fixed
coarse-gauge output uses the original Haar fiber before the retained-link
integration. The source-free retained density alone is not asserted to
recover arbitrary fine source coefficients.

The review also checked the plus-exponent sign, Majorana factor one half,
the Ward quotient derivative, the fixed-output-coupling chain rule and
the original physical conversion \(m_{\rm phys}=N\mathfrak m/\ell\).
The all-degree logarithm is only used on the nonzero scalar-body domain.
The microscopic axial selection rule is retained at the stated imported A09
scope; it is not promoted to a new local coarse symmetry.

## 3. Source pins checked

All inputs below were read at 4c5eca75db969d1e115854f00fcf1255184fb0fc in
n1/research/overlap_adjoint_20261205/.

| Input | Git blob |
|---|---|
| uv20_exact_blocking.md | f1c9be16f985bef85869c7c86f04981537aa3ca4 |
| measure_and_chiral.md | 1fd51842e3580d4434ec28a75565c891257b1d13 |
| marked_locality.md | 0b5c0f5b8866befacdf4454b1467a008cdf697c7 |
| ward_mass_response.md | bfeb3590a2e32586bb552a71563ea9ea547b0acd |
| onsite_axial_sources.md | 39d638ac8608e7137b3beb9999f097246f63d3ce |
| nonabelian_center_index.md | 2d17682fdcb527df320e3797973cdd1b4a13802c |

The original two file blobs were matched locally before editing:

| File | Original blob | Repaired blob |
|---|---|---|
| b085_local_mass_insertion.md | 924347ff3c21a195987b923452004688dba031b9 | cf87a5ca8f4c0271ce23ba1b0eaa12414444ee57 |
| check_b085_local_mass_insertion.py | 5c65e011634fa6c74d1d2421013d52171c5124bd | c5e8b26c3010709f7eb105a11c1356cd57e371d1 |

## 4. Executed check

Command:

    python3 -I -B n1/research/overlap_adjoint_20261205/check_b085_local_mass_insertion.py

Observed output:

    normalized physical kernel: density = 2/3 + chi_1*chi_2; integral = 1; missing-factor control = 3
    regular block parameter values: 4/4 passed
    singular undivided derivative coefficients: (Fraction(58, 75), Fraction(58, 75), Fraction(2, 3), Fraction(2, 3))
    connected four-fermion coefficient: 108/28561

The added check independently multiplies the full four-variable exterior
polynomial over exact rational coefficients with sqrt(3), integrates the fine
pair, and keeps both retained coefficients. It does not start with the Schur
density. The missing-factor negative control gives 3 instead of 1. It also
checks the literal 81-site averaging normalization and the complete m=1
scalar identity at coarse volumes 16, 32 and 54.

These finite checks do not evaluate the interacting SU(2) gauge integral,
prove an analytic locality estimate, or certify any uniform physical limit.

## 5. Unchanged scientific boundary

No score or status change is requested. B08.5 remains partial. The following
are still required on the same interacting critical trajectory:

- Uniform locality of the actual lifted inverse and all induced local terms.
- Complete physical-source and gauge/mass-response estimates through refinement.
- Nonzero coarse scalar-body control wherever a logarithmic action is used.
- Identification of the physical Ward zero with the renormalized local
  soft-mass coefficient, including its actual transversality.

The correction establishes the normalized finite identity that the earlier
submission intended. It does not supply these missing estimates.
