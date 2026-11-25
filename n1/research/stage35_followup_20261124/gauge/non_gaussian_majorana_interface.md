# Complete non-Gaussian Majorana integration in a connected analytic norm

**24 November 2026. Uniform operator input for the averaged gauge block.**

This note treats every even interaction, including induced higher Majorana
degrees. No step replaces such an interaction by a quadratic action.
The reference is the actual free blocked Wilson family already proved in
[free_blocked_fermion_family.md](../../stage35_20261124/sources/free_blocked_fermion_family.md).

## 1. The reference and its complete source identity

At step \(j\), let \(D_j\) be that free operator and \(Q_3\) the complete
81-site forest coisometry. In forest coordinates it is constant. Put
\[
 L_j=D_j+Q_3^\dagger Q_3,\qquad G_j=L_j^{-1},\qquad
 M_f=4374\pi^2.
\]
The earlier proof establishes \(\|G_j\|\le M_f\) and, with its explicit
positive constant \(\theta\),
\[
 \|G_j(x,y)\|\le2M_f e^{-\theta|x-y|_1}.
                                                               \tag{1}
\]
These are complete spinor-color blocks; all twelve field coordinates at
each site are present. Periodic spatial and antiperiodic temporal
boundary conditions, including flat unitary holonomies, remain in the
periodized kernels.

For a complete polynomial interaction \(V(u,\lambda)\), normalized Gaussian
completion gives exactly
\[
\begin{aligned}
 &\int d_C\lambda\,3^{-6V_c}
 e^{-\frac32(\chi-Q_3\lambda/\sqrt3)^TC(\chi-Q_3\lambda/\sqrt3)}
 e^{-\lambda^TCD_j\lambda/2+\eta^T\lambda+V(u,\lambda)}\\
 &=3^{-6V_c}\frac{\operatorname{Pf}(CL_j)}{\operatorname{Pf}C}
 e^{-\chi^TCD_{j+1}\chi/2+
       \sqrt3\,\eta^TG_jQ_3^\dagger\chi-
       \eta^TG_jC^{-1}\eta/2}
 \int d\mu_j(\xi)\,
       e^{V(u,\xi+\sqrt3G_jQ_3^\dagger\chi-G_jC^{-1}\eta)} .
\end{aligned}                                                     \tag{2}
\]
The odd source is placed to the left. The sign of the last mean is fixed by
that convention: \(\langle\lambda\rangle=-G_jC^{-1}\eta\).
The normalized Majorana Gaussian \(d\mu_j\) has covariance
\(G_jC^{-1}\): its two-field Wick coefficient is that matrix, while its
left-placed odd-source exponential is \(\exp[-\eta^TG_jC^{-1}\eta/2]\).
All subsequent norm estimates use this same complete covariance. Formula (2) is an identity of every coefficient. In
particular the scalar factor and all source-free normalization terms remain.

## 2. An explicit stronger companion to the C10 norm

A support is a connected set of lattice sites containing every fine gauge
coordinate and fermion endpoint on which a coefficient depends. A connecting
path of matrix-kernel endpoints is included in its support. Assign an
interaction to such sets \(Y\), writing \(V=\sum_Y V_Y\). A general input is
allowed to have every even Grassmann degree.

For \(s>0\), take the absolute Taylor-coefficient norm of every bosonic
coordinate at radius \(s\). For fermions, use the sum of the absolute
coefficients in the canonical exterior basis, weighted by \(h\) to the
degree, and then that bosonic coefficient norm. Denote this finite norm
by \(\|V_Y\|_{h,s}\). It dominates the C10 projective exterior norm at the
same radius: canonical basis vectors are unit Hilbert rows, so each
canonical monomial is an admissible wedge decomposition there.
No converse bound uniform in support size is asserted.
The canonical exterior coefficient norm is not invariant under an arbitrary
unitary change of the field basis. For a chart retaining compact forest and
root-orbit variables, take the supremum of this norm over all those compact
parameters before taking the support sum and before the final Haar
contraction. Every estimate below uses that supremum. Thus a change of compact
gauge frame is controlled by the declared norm, not by a false assertion of
canonical-basis invariance.

For \(a>0\), define the connected input norm
\[
 \epsilon=\sup_x\sum_{Y\ni x}e^{8a|Y|}\|V_Y\|_{h,s}.
                                                               \tag{3}
\]
The sum over all supports is a representation norm; an infimum over exact
representations is allowed. Pure bosonic terms can be included and simply
factor out of the fermionic Gaussian integral. All source marks with declared
finite radii are included in the coefficient norm. An arbitrary original
linear source list is recovered from the universal source in (2) by its exact
linear substitution, with its actual induced norm.
If an original source row depends on the gauge field, its full analytic
coefficient dependence belongs to this marked norm. A pointwise norm of a
unitary source row alone does not bound that analytic dependence.

Take \(0<2a<\theta\). Equation (1) gives the scalar-entry weighted covariance
row and column bound
\[
 \Lambda_f(2a)=24M_f
 \left(\frac{1+e^{-(\theta-2a)}}{1-e^{-(\theta-2a)}}\right)^4 .
                                                               \tag{4}
\]
The factor twelve bounds the complete internal row sum by its block norm.
Define
\[
 B_f=\frac{18\Lambda_f(2a)}{a^2h^2},\qquad
 A_f=32e^{2a}\left(\frac{1+e^{-a}}{1-e^{-a}}\right)^4 .
                                                               \tag{5}
\]

First regard the external shift in (2) as independent fields \(\zeta_x\)
at the original fine sites, with radius \(h_{\rm ext}\). Require
\[
 h_{\rm ext}+\sqrt{M_f}\le h,\qquad 8B_f\epsilon<1.
                                                               \tag{6}
\]

## 3. The complete connected Gaussian logarithm

Under (3)–(6), including its scalar part, the exact logarithm
\[
 \log\int d\mu_j(\xi)\,e^{V(u,\xi+\zeta)}
                                                               \tag{7}
\]
has a connected support representation with weight \(e^{a|X|}\) and norm
at most
\[
 \boxed{\frac{A_f\epsilon}{1-8B_f\epsilon}.}                       \tag{8}
\]
Its Taylor series in the interaction converges absolutely in that norm.
The scalar term is not subtracted.

Here is a direct proof, to state explicitly the Majorana and vacuum
interfaces. Use the positive tree interpolation of fermionic Gaussian
convolutions; its algebraic version and determinant estimate are given in
Salmhofer–Wieczerkowski,
[arXiv:math-ph/9909002](https://arxiv.org/pdf/math-ph/9909002),
Theorem 3 and Sections 3.5–3.6. We use the tree identity, not an assertion
that their scalar-free seminorm already controls vacuum terms.

For a skew covariance \(C_j=G_jC^{-1}\), polar factorization gives a Gram
representation with both vector norms at most \(\sqrt{M_f}\).
The interpolation matrix of vertex labels is positive semidefinite with
diagonal one. Tensoring its Gram vectors with the preceding vectors
preserves this constant for every interpolated covariance.
A full residual Majorana Wick coefficient is a Pfaffian. Its square is the
determinant of the same complete skew matrix; the Gram determinant bound
therefore bounds a residual coefficient of degree \(n\) by
\(M_f^{n/2}\). This includes odd-degree zero coefficients and all spin/color
directions. No Dirac doubling is needed.

After a tree chooses one contracted fine field at each end of every tree
edge, the Gaussian expectation of all remaining fields, with their
external shifts, has coefficient norm at most
\((\sqrt{M_f}+h_{\rm ext})^{n-d}\) at a vertex of original fine-field degree
\(n\) and incidence \(d\). Each connected support contains at most
\(12|Y|\) independent fine Majorana variables. The derivative choices cost
at most
\[
 (n)_d(\sqrt{M_f}+h_{\rm ext})^{n-d}
 \le h^n(12|Y|/h)^d.
\]
Pay \(4a|Y|\) from (3). The elementary exponential-series inequality gives
\[
 (12|Y|/h)^d e^{-4a|Y|}
 \le d!\left(\frac3{ah}\right)^d.                \tag{9}
\]
Every tree edge carries the actual covariance with its distance weight
\(e^{2a\,{\rm dist}}\). Leaf summation uses (4). A factor two per edge in
(5) safely accounts for the two derivative orderings of the Majorana
cross-contraction. The residual determinant is kept intact; its individual
pairings are not summed absolutely.

For \(p\ge2\) vertices, the tree incidence sum is exactly
\[
 \sum_{T\text{ labelled tree}}\prod_{v=1}^p d_v!
 =(p-2)!\binom{3p-3}{p-2}
 \le(p-2)!\,8^{p-1}.                             \tag{10}
\]
To see the equality, use the tree count
\((p-2)!/\prod_v(d_v-1)!\), and extract the coefficient of \(z^{p-2}\)
in \((1-z)^{-2p}\). The factor \(1/p!\) in the logarithm and a choice of a
root vertex give at most \(8^{p-1}/(p-1)\) for the rooted sum. Thus it is
bounded by the geometric series in (8).

Supports are the union of the original supports and the chosen connecting
paths. Their weight \(e^{2a|X|}\) is paid by the remaining vertex weights and
the tree-edge weights. If a declared root lies on a newly inserted path,
assign one endpoint on an original support and spend one further exponent
\(a\) on its distance to that root. The sum over possible endpoint positions
is at most \(((1+e^{-a})/(1-e^{-a}))^4\). Choosing either endpoint and its
incident vertex, with the at most unit midpoint displacements and finite
field/link types, is bounded by the conservative factor \(A_f\) in (5).
This proves (8) with the final support weight \(e^{a|X|}\).

More explicitly, rooting on a newly inserted tree path does not require
an additional vertex-count or incidence-factorial loss. For a tree with
\(p\ge2\) vertices, distinguish an oriented edge whose path contains the
declared root and use its already contracted endpoint as the anchor. There
are \(2(p-1)\) such oriented-edge choices, whereas rooting on an original
interaction support already used \(p\) root-vertex choices. Their ratio is
\[
 \frac{2(p-1)}p\le2.
\]
The anchor is the contracted field already selected for that edge; no
additional incident field is chosen. Its derivative choice is therefore
already paid in \((n)_d\) and (9). Summing its possible positions with
the reserved \(e^{-a\,{\rm dist}}\) factor and its at most twelve internal
coordinates costs at most \(24((1+e^{-a})/(1-e^{-a}))^4\), in addition to
the original-support case. The displayed \(A_f\) bounds their sum, including
the stated unit endpoint displacements. For \(p=1\) there is no tree path.
This count is separate from rooting on a background-dependent residual
covariance support, whose number of possible legs is bounded and paid in
analytic_majorana_gram.md.

The same proof includes the terms with no external Grassmann fields:
anchor an input support instead of an external field, and sum the other
positions along the tree. This incurs the same root-vertex factor used
above. Therefore the scalar logarithm is a sum of bounded local terms;
it is retained in (7). Discarding it because an external-field seminorm
does not see it would invalidate the later gauge integration.

## 4. Substitution of all retained and original source fields

Apply the preceding lemma with parameter \(4a\), requiring explicitly
\(8a<\theta\). Its input support weight is \(e^{32a|Y|}\), its output
weight before source substitution is \(e^{4a|X|}\), and its constants are
\(A_f(4a)\) and \(B_f(4a)\). Reserve the remaining exponents for the mean
in (2).
The mean kernels have exponentially weighted row and column bounds uniform
in \(j\), because of (1) and the fixed coisometry \(Q_3\).
One explicit choice for the mean at exponent \(3a<\theta\) is
\[
 K_G=24M_f\left(\frac{1+e^{-(\theta-3a)}}
                     {1-e^{-(\theta-3a)}}\right)^4,\qquad
 K_Q=9e^{24a},\qquad
 h_{\rm ext}=K_G(\sqrt3 K_Qh_\chi+h_\eta).         \tag{11}
\]
The factor nine bounds both scalar-entry row and column sums of the
81-site coisometry; its paths have length at most eight.
Convolution of these bounds controls both kernels in (2).
Keep the exact non-small universal Gaussian source factor outside the
interaction logarithm. It is independent of the gauge coordinates only
while the universal source itself is independent of them. After substituting
an original gauge-dependent row, every resulting gauge-dependent marked
coefficient stays inside the subsequent gauge integration and its analytic
norm. In particular such a substituted source Gaussian is not pulled out of
the gauge integral. The substitution preserves every original coefficient.

Each substituted leg is assigned its own shortest connecting path.
Its exponential cost is paid in (11). To root a support on such a path,
use a spare support exponent and the same endpoint-distance argument.
The number of possible external legs is at most \(12|X|\), since the
intermediate polynomial uses only the complete fine-site variables
\(\zeta_x\); the unused exponential pays this factor through
\(12|X|e^{-a|X|}\le12/a\). Thus a sufficient further norm factor is
\[
 A_{\rm sub}=\frac{32}{a}e^{2a}
       \left(\frac{1+e^{-a}}{1-e^{-a}}\right)^4.                  \tag{12}
\]
The substitution first produces support weight \(3a\); the unused original
support exponent pays the leg count, and the decrease from \(3a\) to \(2a\)
pays the endpoint-distance sum. A sufficient final bound at support weight
\(e^{2a|X|}\) is
\[
 A_{\rm sub}(a)\,\frac{A_f(4a)\epsilon}
                         {1-8B_f(4a)\epsilon}.
\]
This supplies a finite explicit bound after the full substitution to the
C10 exterior coefficient norm at \(h_\chi=2\) and any fixed positive
universal source radius \(h_\eta\). The required input fermion radius is explicitly
\(h\ge K_G(\sqrt3K_Qh_\chi+h_\eta)+\sqrt{M_f}\); it is larger than the
output radius two. No iteration of that radius loss is claimed.
Its constants are independent of volume,
step number and the dimension of any additionally substituted finite source
list. The list's actual linear substitution norm remains explicit.

## 5. Meaning of the hypotheses

The smallness condition concerns the current complete interaction in (3),
with an input fermion radius large enough for (6) and (11). It includes
induced fourth, sixth and every higher degree. This theorem does not assert
that the interacting renormalization trajectory satisfies that condition
forever; that is a separate induction and parameter-tuning problem.

The full determinant is part of (2) and (7). For a bilinear perturbation,
the same expression is exactly its full perturbed Pfaffian and source
Gaussian. For a non-Gaussian perturbation, it is the full finite Grassmann
integral rather than a determinant surrogate. No physical zero-mode
coefficient has been divided out or discarded.
