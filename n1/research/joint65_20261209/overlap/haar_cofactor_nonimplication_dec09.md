# Positive Haar integration and logarithmic control do not bound the two-pair cofactor

Human operator: Li Botao. Author: ChatGPT GPT-6 Astra Pro,
`/root/overlap_proof`. Date: 9 December 2026, Asia/Shanghai.
Input main: `ce301a0aa5a4d3428e4f948e7f7bd04e8845f23d`.
This is an exact logical nonimplication. It is not a configuration, ensemble,
or counterexample for the native lattice gauge regulator and changes no score.

## The existing algebraic control with an actual Haar variable

Use the eight-coordinate algebraic control already defined in
[`terminal_normalization_equivalence.md`](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/ce301a0aa5a4d3428e4f948e7f7bd04e8845f23d/n1/research/overlap_adjoint_20261205/terminal_normalization_equivalence.md),
whose Git blob is `ef6705e3d242dbf45e254e813260a56b1f1575b1`:

\[
X=\gamma_4\otimes J,\qquad X^*=-X,\qquad X^2=-1,
\qquad D=(1+uX)^{-1}.
\tag{1}
\]

Here the spin matrix, real two-dimensional factor, charge matrix, chirality,
and positive Pfaffian orientation are exactly those of that source. Its
eight-coordinate matrix satisfies the full Ginsparg--Wilson identity and
the Majorana skewness identity. Adjoin identity blocks to give the same
total matrix size \(12V\), with \(V=N^4\), as in the previously recorded
algebraic control. These identity spectators specify a control matrix,
not the thermal free lattice operator.

Let \(U\) be one element of \(\mathrm{SU}(2)\), integrated against its
normalized Haar measure \(dU\). Choose the original scalar parameter in
(1) to be the nonconstant conjugation-invariant function

\[
u(U)=N^2\left(2+\tfrac12\operatorname{Tr}U\right),
\qquad N^2\le u(U)\le3N^2.
\tag{2}
\]

The bounds follow from \(-2\le\operatorname{Tr}U\le2\). This is a real
analytic matrix family on the whole compact group. Direct multiplication
gives, on its eight-coordinate block,

\[
D=\frac{1-uX}{1+u^2},\qquad
D^*D=\frac1{1+u^2}\,1,
\qquad \operatorname{Pf}(CD)=(1+u^2)^{-2}.
\tag{3}
\]

The last equality includes the identity spectators and uses the fixed
positive orientation. In particular,

\[
0<(1+9N^4)^{-2}
\le\operatorname{Pf}(CD)
\le(1+N^4)^{-2}.
\tag{4}
\]

There is no exact kernel or zero-density stratum anywhere in this example.

## The original cofactor expression already diverges

Use the ordered Takagi-pair singular values \(a_i\) of the complete
skew form, as in
[`b02_soft_only_cofactor_majorant_0642.md`](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/c00e63881732625403e39923349dc2ddadba3383/n1/research/openai_november_reproduction_20261201/overlap_physical_gates_20261205/b02_soft_only_cofactor_majorant_0642.md),
whose Git blob is `d32d138ef032a8cf75c8ae00aa064fa1d1f2a596`.
In (1)--(3), precisely four pairs have value \((1+u^2)^{-1/2}\);
the remaining pairs have value one. Thus the complete, unmodified
cofactor ratios in that source have the exact expressions

\[
\frac{\int\prod_{i>1}a_i\,dU}{\int\prod_i a_i\,dU}
=\frac{\int(1+u^2)^{-3/2}\,dU}
       {\int(1+u^2)^{-2}\,dU},
\tag{5}
\]
\[
\frac{\int\prod_{i>2}a_i\,dU}{\int\prod_i a_i\,dU}
=\frac{\int(1+u^2)^{-1}\,dU}
       {\int(1+u^2)^{-2}\,dU}.
\tag{6}
\]

Each quotient is the average of, respectively, \((1+u^2)^{1/2}\)
and \(1+u^2\) with positive density proportional to
\((1+u^2)^{-2}\). Therefore positivity of Haar integration proves
both sides of the bounds

\[
\sqrt{1+N^4}
\le\frac{\int\prod_{i>1}a_i\,dU}{\int\prod_i a_i\,dU}
\le\sqrt{1+9N^4},
\tag{7}
\]
\[
1+N^4
\le\frac{\int\prod_{i>2}a_i\,dU}{\int\prod_i a_i\,dU}
\le1+9N^4.
\tag{8}
\]

This also evaluates the exact two-pair pressure diagnostic of the cited
source. For \(m=1/N\), all four small pairs satisfy \(a_i<m\), while
only its first two factors are floored in that diagnostic. Hence

\[
\frac{\int\prod_{i\le2}\max(a_i,1/N)
                  \prod_{i>2}a_i\,dU}
     {\int\prod_i a_i\,dU}
=\frac1{N^2}
\frac{\int(1+u^2)^{-1}\,dU}
     {\int(1+u^2)^{-2}\,dU}
\in[N^2+N^{-2},\,9N^2+N^{-2}].
\tag{9}
\]

The operator, its Pfaffian, and the cofactor in (5)--(8) have not been
altered. Formula (9) only evaluates the already proposed auxiliary
inequality. With the same scale \(\beta=4\log N/K_0\), \(K_0>0\),
division of (9) by \(\beta\) gives the lower bound

\[
\frac{K_0(N^2+N^{-2})}{4\log N}\ge\frac{K_0N}{4}
\qquad(N\ge2).
\tag{10}
\]

It therefore fails the required vanishing pressure divided by \(\beta\)
by an explicit divergent lower bound.

## The logarithmic and squared spectral errors still vanish

Use the identity control as the reference in this algebraic example.
Exactly eight of the \(12V\) singular values differ from one. Without
averaging, (3) gives

\[
\frac1{12V}\sum_i|\log\sigma_i|
=\frac{\log(1+u^2)}{3N^4}
\le\frac{\log(1+9N^4)}{3N^4},
\tag{11}
\]
\[
\frac1{12V}\sum_i|\sigma_i-1|^2
=\frac{2}{3N^4}
 \left(1-\frac1{\sqrt{1+u^2}}\right)^2
\le\frac{2}{3N^4}.
\tag{12}
\]

These inequalities survive every positive normalized reweighting,
including the complete vacuum and complete terminal-source laws of the
control. Its integrated pressure also obeys the exact bounds

\[
0\le\frac1V\log\frac1{\int\operatorname{Pf}(CD)\,dU}
\le\frac{2\log(1+9N^4)}{N^4}.
\tag{13}
\]

All right sides in (11)--(13) tend to zero. Thus even pointwise
logarithmic and squared spectral control, positive real analyticity,
strictly positive vacuum density, and genuine compact Haar averaging
do not imply the \(N\)- and \(N^2\)-scale cofactor bounds. This statement
does not assert that (11)--(13) satisfy the native regulator's geometric,
thermal, or physical-source hypotheses; the identity reference is
explicitly different.

## The native input still required

For the actual one-pair reflected source, the existing neutral-index
reduction and local first- and second-variation small-ball bounds remain
available on their proved sets. They require quantitative opening of
the low quaternionic directions, control of the remaining spectrum,
and their stated Haar collars and source rows. In the control above,
for example, the fifth singular value satisfies

\[
2N\sigma_5\le\frac{2N}{\sqrt{1+N^4}}\le\frac2N,
\tag{14}
\]

so a uniform positive fifth-mode threshold is absent. Multiple-quartet
estimates still require their own quantitative opening hypotheses.
The unresolved native task is to control the complement of those
proved sets in the original vacuum-normalized cofactor integral, with
the actual physical row factors retained. Haar-nullness of exact
neutral kernels, even if separately proved, would not supply that
regular near-zero estimate. The logarithmic endpoint does not remove
this requirement. No gate completion follows from this note.
