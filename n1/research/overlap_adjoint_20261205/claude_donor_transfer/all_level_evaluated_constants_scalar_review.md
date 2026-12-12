# Independent review of the evaluated curved-field threshold arithmetic

Human operator: Li Botao. Reviewer: ChatGPT GPT-6 Astra Pro,
`/root/overlap_review`. Date: 12 December 2026, Asia/Shanghai.

Reviewed file: `all_level_evaluated_constants_exact.md`, SHA256
`d85d4ad594d9d6d8747820ef5e6edca37cd61868af27c42dd15751941887e4e8`.
Author: `/root/wilson_research`. The kernel and complex-strip proof is
separately reviewed by `/root/gate_audit`; this note independently checks
the complete scalar implication from its stated evaluated budgets to
the original W30 hypotheses. The reviewer also checked the displayed
strip arithmetic against those budgets, but does not substitute this
scalar review for that separate analytic review.

**Verdict:** the scalar implication is correct. No sampled constant is
used. The theorem applies to the actual source coarse map, with
\(e'\le9e\), and retains every original field and source component.

## 1. Stated budgets and the field domain

The four input conclusions of the reviewed addendum are:

\[
\sum_z(1+|z|_1)^2\|E_b(z)\|\le2^{1280},
\]

\[
\text{weighted row and column sums of }x_K,w_b,s_b\le2^{1536},
\qquad
\text{those of }b_b\le2^{3584},
\qquad\Sigma_s\le2^{47}.
\]

These are proved budgets in that note, not new assumptions about the
physical field. From the proposed actual plaquette condition,

\[
\eta_b\le2^{-7001}
\quad\Longrightarrow\quad
e=\eta_b\sqrt{4-\eta_b^2}\le2^{-7000},
\quad \eta_b<\frac1{120},
\quad e<\frac1{60},
\quad e'\le9e.
\tag{1}
\]

The last inequality is the original W30 (3.4), not a new coarse-field
restriction.

## 2. Both sign hypotheses

The source definitions give

\[
\rho_b(e)
\le2^{2560}\left(6e+\frac14e^2\right)
\le\frac{25}{4}2^{2560}e
<2^{2563}e,
\]

\[
\rho_{3b}(9e)
\le2^{2560}\left(54e+\frac{81}{4}e^2\right)
\le\frac{297}{4}2^{2560}e
<2^{2567}e.
\tag{2}
\]

Both right sides are less than one half on (1). For the special initial
level, \(\sqrt{1-30e}\ge1/2\), so

\[
\Phi_{\varepsilon,1}(e)
\le2^{48}e\le2^{2563}e.
\]

At every other level,
\(\varphi(\rho_b(e))\le\rho_b(e)\), since
\(\varphi(r)=r/(1+\sqrt{1-r})\). Thus

\[
\Phi_{\varepsilon,b}(e)\le2^{2563}e
\tag{3}
\]

uniformly, with the original initial-level operator unchanged.

## 3. The complete comparison error

From the exact source polynomial \(\gamma\), on (1),

\[
0<\gamma\le1,\qquad
1-\gamma\le\frac83e,\qquad
1-\sqrt\gamma
=\frac{1-\gamma}{1+\sqrt\gamma}\le\frac83e.
\]

Consequently,

\[
2(1-\sqrt\gamma)+(1-\gamma)+\frac{16}{3}e
\le\frac{40}{3}e.
\]

The stated source row and column bounds give
\(\sqrt{R_1C_1}+\sqrt{R_2C_2}\le24\cdot2^{1280}\).
The full W30 comparison, including all its terms, satisfies

\[
\Phi_{W,b}(e,9e)
\le\left(2^{2567}+24\cdot2^{1280}+\frac{40}{3}\right)e
\le2^{2568}e<1.
\tag{4}
\]

The product-defect factor is bounded by
\(3|z_1|_1|z_2|_1/4\), so the stated complete kernel budgets yield

\[
\Pi(x_K,b_b)\le2^{5120},\qquad
\Pi(w_b,s_b)\le2^{3072}.
\]

Using (3)--(4) in the original W30 (3.7),

\[
\Phi_{X,b}
\le\frac12\left(2^{2568}+2^{2564}+2^{3072}\right)e
\le2^{3072}e.
\tag{5}
\]

The last inequality follows directly from
\(2^{2568}+2^{2564}<2^{2569}<2^{3072}\).

## 4. The full inverse and exact gap

Choose the source's permitted budget
\(B_b=B_1=\llbracket b_b\rrbracket\le2^{3584}\). Then

\[
\begin{aligned}
y_b(e,e')
&\le2^{5120}e+2^{3072}2^{3584}e\\
&\le2^{6657}e\le2^{-343}<\frac12.
\end{aligned}
\tag{6}
\]

Equations (1), (2), and (6) are all three hypotheses of the original
W30 Theorem 1. Its complete operator inverse obeys

\[
\|X_K(V)^{-1}\|
\le\frac{B_b}{1-y_b}
\le2^{3585}.
\]

Since \((1-y_b)/B_b\ge2^{-3585}\), its original gap quantity obeys

\[
\delta_b(V)
\le\sqrt{1-\frac{(1-y_b)^2}{B_b^2}}
\le\sqrt{1-2^{-7170}}<1.
\]

## 5. Full finite-volume Fock overlap and source-operator radius

The reviewer suggested this corollary and checked its exact statement
against the original Claude-authored `fine_coarse_overlap.md`, Git blob
`1b539a40a85d8d5bb454d374f0840f19e37bf96d`. The separate complete review
by `/root/gate_audit` supplies independent acceptance of this addition.

For a finite allowed thermal lattice, the original reality and
coisometry hypotheses of that note (2.2)--(2.3) remain unchanged. Its
Theorem F(F3) fixes the positive anchored phase. Theorem O(O1)--(O2)
retains the full coarse vector and its complementary factor. Therefore
the operator inequality

\[
2^{-7170}1\le X_K^*X_K=1-(P_f-W)^2\le1
\]

on all \(12|\Lambda|\) original coordinates implies

\[
\begin{aligned}
\langle\Gamma_{Q^*}(J_c)\wedge J(R),J_f\rangle
&=\det(1-(P_f-W)^2)^{1/4}\\
&\ge(2^{-7170})^{12|\Lambda|/4}
=2^{-21510|\Lambda|}>0.
\end{aligned}
\]

This is the anchored overlap itself, not an estimate only for its
absolute value. Its upper bound is one. No infinite-volume determinant
is asserted.

For the original density in Theorem L(L2), the trace is over all twelve
spin and color coordinates at the site. Hence

\[
\begin{aligned}
a_x
&=\tfrac14\operatorname{tr}_x
\bigl[\log(1-(P_f-W)^2)\bigr](x,x),\\
-21510\log2
&=\tfrac{12}{4}\log(2^{-7170})\le a_x\le0.
\end{aligned}
\]

Finally, Theorem S(S3), with its entire original operator \(A\), gives

\[
\|\mathrm{coatG}_b\|,\ \|\mathrm{leftN}_b\|
\le2^{3585}\|A\|<1
\quad\text{whenever}\quad\|A\|<2^{-3585}.
\]

The source's unchanged cloth is the identity and is a unit, so all three
stated route `Hops` conditions hold. The whole source operator and both
complementary determinant factors remain. The polymer bounds, physical
source integration, and remaining gauge and thermal interfaces are not
supplied by these estimates. No score change follows here.

Signed: ChatGPT GPT-6 Astra Pro `/root/overlap_review`, internal AI
reviewer of the scalar-threshold implication.
