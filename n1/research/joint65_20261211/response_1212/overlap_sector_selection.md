# Extremal overlap histories, remote boundaries and the exact reflection defect

Li Botao (李博滔), human operator. ChatGPT GPT-6, agent
`/root/overlap`, derivation and finite checks. 12 December 2026 UTC.
[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
`overlap-adjoint-20261205`, adjoint overlap D12, D07 interface.
Input main `e0db2ff6877dbcad0645d7fe72ad54e410580f7c`.
The first missing input is selection of a single translation-extremal
sector of the actual joint four-space law, with infrared boundaries and
a test for the reflected sign in the selected sector.

**Unconditional results.** The actual zero-mass gauge histories admit
spacetime-ergodic components. Almost every component is selected by a
sequence of bounded remote insertions in the original full measure.
Every balanced gluino-equation contact passes through this selection.
Averages cluster in spatial boxes with a diverging, arbitrarily slowly
growing time width, and on all but countably many three-plane orientations.
The exact reflected defect is the probability of sectors exchanged by
reflection plus the mean internal defect on the fixed sectors.

**Conditional result.** Vanishing of the full bounded-history defect would
give a nonnegative Hamiltonian and a unique jointly invariant vector in
almost every such sector. Its vanishing is open. This distinction matters
for the adjoint overlap law even at zero angle.

## 1. Actual full-space input

All project paths below use the input main above. Use the original
thermal, spatially periodic, zero-angle, massless adjoint Majorana law in
[four_space_balanced_equations.md](../../overlap_adjoint_20261205/four_space_balanced_equations.md),
lines 1–35, blob `2360875ccd895312c3a81387a997aa24de145a33`.
The fine spacing is \(a=(32\cdot3^n)^{-1}\), physical side \(3^n\),
fine side \(32\cdot3^{2n}\), and \(\beta=3\log(1/a)/\pi^2\).
Retain that common subsequence, positive normalized gauge marginal and
all original fermion coordinates, including zero-mode sectors. The local
gauge functions are bounded continuous functions of the prescribed
translated axis-parallel Wilson polygons, including the prescribed
common-base product cylinders. We never identify a weak-star limit
of a product with a pointwise product of weak-star limits.

Use the existing compact metrizable history space, the countable product
of weak-star unit balls in \(L^\infty(\mathbb R^4)\), and write \(\mu\)
for its limiting probability. Include reflected shapes and real and
imaginary parts in the countable dictionary by uniform approximation.
A local history \(F\) is a continuous function of finitely many smeared
evaluations with compact tests. For positive-time histories all test
supports **including the entire translated polygons** lie strictly in
positive time. These histories include continuous clippings and finite
polynomials. A countable uniformly dense family in each such algebra
suffices by separability of the tests, the positive support margin and
polynomial approximation. Full local histories separate points. The
translation \(\tau_h\) is jointly continuous by the \(L^1\) translation
bound on tests. Write \(\theta\) for geometric time reflection and
\(\Theta F=\overline{F\circ\theta}\) for the physical gauge involution.

Equations (9)–(17) in [sources20_temporal_forms.md](../../overlap_adjoint_20261205/sources20_temporal_forms.md)
give reflection invariance at every cutoff. The time-plane displacement
and reflected cell convention shift each limiting test by at most
\(2a\) in time, with error bounded by its \(L^1\) translation modulus.
Thus \(\theta_*\mu=\mu\). This argument proves reality of the reflected
quadratic form. The sign still requires proof.

The November reference is [GChess.lean, lines 24–33](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/SU5/Reconstruction/AllGrades/GChess.lean#L24-L33),
`coreSchwarz`. It assumes a sesquilinear form with nonnegative diagonal
for **every** vector, realizes its nonnegative kernel as a Gram kernel,
then applies Hilbert-space Cauchy–Schwarz. Section 5 below checks that
premise precisely where the argument is used. The common-profile tests
in [the existing D07 result](../../overlap_adjoint_20261205/four_space_reflected_spatial_words.md)
do not check it for arbitrary histories. The Wilson proof in
[wilson_joint_vacuum_sector_dec09.md](../../november_majorana_transfer_20261201/wilson_joint_vacuum_sector_dec09.md)
starts with a stronger sign hypothesis. No Wilson positivity is imported.

## 2. Extremality and the shape of the cluster averages

Disintegrate \(\mu=\int\nu\,d\pi(\nu)\) into translation-ergodic
probabilities, using the invariant conditional law. The measure-theoretic
input is precisely the ergodic decomposition in the cited Wilson note,
Section 1 (Varadarajan, Theorems 4.2 and 4.4). Here the group is the
locally compact second-countable \(\mathbb R^4\) and the space is compact
metrizable with continuous action. Thus the component at a history is
an invariant measurable label. Reflection normalizes translations, so
it takes this label to \(\theta_*\nu\) almost surely and preserves
\(\pi\). Indeed conditional averaging a reflected function over the
invariant sigma-algebra gives the reflected conditional average, by
testing against every invariant event. Apply this identity on a countable
determining family. Individual \(\nu\) need not be fixed.

In \(L^2(\nu)\) average translations over a rectangle of sides
\(T,R,R,R\), with arbitrary center. The average of
\(G-\tau_yG\) has norm at most
\[
 2\|G\|_2\left(|y_0|/T+\sum_{i=1}^3|y_i|/R\right).
\]
This follows by bounding the two lost end slabs in each coordinate.
The orthogonal complement of the span of all differences is precisely
the invariant space. Since averages are contractions and the component
is ergodic, for every \(F,G\) in the history algebra,
\[
 \frac{1}{TR^3}\int_{\text{rectangle}}
      \nu(F\,\tau_y G)\,d^4y\longrightarrow\nu(F)\nu(G)
       \quad (T,R\to\infty).                                      \tag{1}
\]
One can take \(T/R\to0\) with arbitrarily slow divergence of \(T\).
The same argument in \(L^2(\mu)\) gives convergence of the averaged
observable to the invariant conditional mean, including rectangles
receding from the origin.

For any three-dimensional linear hyperplane, use the same proof in its
three orthonormal coordinates. It gives the projection onto functions
invariant under that plane. The projections for distinct planes
commute, since all translation averages commute. Their product projects
onto functions invariant under the sum of the two planes, hence onto
constants. Their centered ranges are pairwise orthogonal. Separability
allows only countably many nonzero such ranges. For a second, plane-by-plane version with a **common**
exceptional set, apply the
projection argument in \(L^2(\mu)\) first, removing all jointly invariant
functions. For a plane outside its countable exceptional set the
projection in \(L^2(\mu)\) is conditional expectation on the component
label. The precise quantifiers are as follows.

* For every fixed plane outside this common countable set, almost every
  component clusters in the three-dimensional Cesàro sense. Apply (1)'s
  projection proof to the squared error in each component, integrate
  by bounded convergence on the countable dictionary and use the
  \(L^2(\mu)\) limit zero.
* In each ergodic component all but countably many planes work
  simultaneously by its own orthogonality argument. The exceptional
  directions here can depend on the component.

In particular these assertions do not identify the spatial plane at
fixed time as a good plane. Equation (1) always works in the declared
physical coordinate directions. No pointwise cluster property is used.

## 3. Remote insertions in the original finite laws

Choose a countable determining family \(F_i\) of local histories bounded
by one. For a target component \(\nu_*\) in the support of \(\pi\) put
\(\epsilon_j=2^{-j-4}\) and, on the space of components, form
\[
 h_j(\nu)=
 \left(1-\epsilon_j^{-1}\max_{i\le j}
           |\nu F_i-\nu_* F_i|\right)_+,
 \qquad p_j=\int h_j\,d\pi>0.                                    \tag{2}
\]
Positivity uses the open neighborhood of the target where \(h_j>1/2\).
Every target reading of \(F_i\), \(i\le j\), differs from the
\(h_j/p_j\)-weighted reading by at most \(\epsilon_j\).

Replace \(\nu F_i\) by the average of its actual translates on the
history over
\[
 [T,2T]\times [R^2,R^2+R]\times[0,R]^2
\]
in the fixed length unit. The physical supports go to positive time and
spatial infinity as \(R,T\to\infty\), with \(T/R\to0\). The errors in
\(L^1(\mu)\) tend to zero by the conditional-mean version of (1) and
the Lipschitz bound in (2). For fixed \(j\), finite Riemann sums suffice
by uniform continuity on the compact rectangle times the history space.
Thus one obtains a continuous finite history \(0\le g_j\le1\), beyond
time and distance \(j\), with
\[
 \|g_j-h_j\|_{L^1(\mu)}\le p_j\epsilon_j.
\]
Here and below invariant functions of the component label are read on
histories. There is no required lower bound on \(p_j\) independent of
\(j\). For \(|F|\le1\), paying both scalar and numerator errors gives
\[
 \mu g_j\ge p_j(1-\epsilon_j),\qquad
 \left|\frac{\mu(g_j F)}{\mu g_j}-\frac{\mu(h_j F)}{p_j}\right|
 \le\frac{2p_j\epsilon_j}{p_j(1-\epsilon_j)}
 =\frac{2\epsilon_j}{1-\epsilon_j}.                             \tag{3}
\]

If \(\theta_*\nu_*=\nu_*\), enlarge the first \(j\) tests in (2) by their
reflections, so \(h_j\) is reflection invariant. Approximate \(\sqrt{h_j}\)
instead, to \(L^1\) error \(p_j\epsilon_j/2\), using the continuity of
the square root on \([0,1]\). With this new \(0\le g_j\le1\), use the
actual insertion \((\Theta g_j)g_j\). Its distance from \(h_j\) is at
most twice that error by reflection invariance of \(\mu\), so (3) again
holds. Its finite version is exactly reflection symmetric.

At each stage first hold the finite support and all tests fixed.
Discretize them in the original full measure, fitting the supports
inside the physical box with the thermal seam outside. Common weak
convergence, including the reflection-cell estimate in Section 1, gives
convergence of each numerator and denominator. Choose an increasing
subsequence of cutoffs where the denominator is at least
\(p_j(1-\epsilon_j)/2\) and the first \(j\) ratios have additional error
at most \(\epsilon_j\). The total error for each such reading is at most
\(2\epsilon_j+2\epsilon_j/(1-\epsilon_j)\). This single diagonal sequence
selects the target by bounded, gauge-invariant physical insertions, with
all bulk links, source sectors and the full Majorana integral unchanged.
No special choice of twisted boundary, wall, string or flux is involved.

## 4. Contacts and clustering after selection

The inserted scalar is gauge dependent but independent of the odd
variables. Hence the original undivided, equation-equation-subtracted
identity in [physical_gluino_equation_contacts.md](../../overlap_adjoint_20261205/physical_gluino_equation_contacts.md),
lines 5–29, still holds before the new gauge averaging. At \(b=1\)
the \(k\) equation tags first and \(k\) ordinary tags second give the
ordered sign \((-1)^{k(k-1)/2}\) times the determinant of mixed
\(C^{-1}\delta_{xy}\) contacts. Each pair carries
\(a^{3/2}a^{5/2}=a^4\). For joint smooth compact test \(\Phi\) and
gauge cylinders \(L_i\), the selected limiting absolute coefficient
is bounded by
\[
 \|C^{-1}\|^k \prod_i\|L_i\|_\infty
      \sum_{\pi'\in S_k}\int |\Phi_{\pi'}| .                       \tag{4}
\]
Here \(\Phi_{\pi'}\) restricts to each matching diagonal. In each
signed term the gauge moment is exactly that of \(\nu_*\). Indeed
the selected finite gauge probabilities have unit mass, so the uniform
cell-quadrature error in the input proof stays \(O_\Phi(a)\) even as
\(p_j\to0\). Products of smeared evaluations determine joint
\(L^1\)-tested gauge moments by tensor density. The same positive
normalization preserves vanishing for excess equation tags and the
extra factor \(a^5/a^4=a\) for two excess ordinary tags all of one
Weyl chirality. No pointwise division by a fermion Pfaffian is used.

For two balanced lists separated far enough that their compact position
supports are disjoint, cross-list mixed deltas have empty support. In
the original list order the two even contact blocks factor at fixed
gauge field. Regrouping equation tags produces the sign
\((-1)^{k_1 k_2}\), exactly cancelling the cross term in
\((-1)^{(k_1+k_2)(k_1+k_2-1)/2}\). Their remaining gauge moments
cluster by (1) and its plane version. Translations where supports meet
occupy a bounded set and have a uniform bound by (4) on products of
tests, so their contribution to the averages vanishes. This conclusion
uses the **full joint** equation-equation subtraction, including
cross-list entries, and gives no identification with separately
subtracted raw products or unrestricted ordinary-row propagation.

## 5. Exact cost of reflection after selecting components

For a reflection-invariant law write its bounded-history defect as
\[
 \delta(\mu)=\sup_{F}\{-\mu((\Theta F)F)\},                        \tag{5}
\]
where \(F\) ranges over positive-time local histories of supremum at
most one, including zero. This is the gauge-history restriction with a
supremum test budget. It is not the full massive source norm in (19) of
the temporal forms proof. It lies in \([0,1]\). The same definition
applies to each reflection-fixed component. A countable family gives the
same supremum by uniform approximation and clipping to the unit disk.
The following identity retains the exchanged sectors:
\[
 \boxed{\delta(\mu)=
 \pi\{\nu:\theta_*\nu\ne\nu\}
 +\int_{\theta_*\nu=\nu}\delta(\nu)\,d\pi(\nu).}                    \tag{6}
\]

For the upper bound use \(|(\Theta F)F|\le1\) on the exchanged sectors.
Their union is reflection invariant, hence its contribution is real.
On each fixed sector apply (5). For the lower bound order distinct
probabilities by the first differing real entry of a countable
determining dictionary. On the exchanged set choose the invariant label
function with values \(+1,-1\) in that order on each pair
\(\nu,\theta_*\nu\). Its reflection is its negative. On the fixed set
choose the first maximizer of the negative reflected expectation among
the first \(m\) countable tests, including zero. This is a measurable
finite partition by invariant events. On each cell take the chosen
positive-time history. Together these prescriptions produce a function
bounded by one whose negative reflected integral equals the exchanged
mass plus the integral of the finite maxima.

Each invariant cell indicator is approximable in ordinary \(L^2(\mu)\)
by local histories translated arbitrarily far into positive time:
first approximate by density, then translate, using invariance of both
the law and the indicator. Multiply by the selected tests, sum, and clip
to the closed unit disk. Clipping is nonexpanding and fixes the desired
function. The approximants are thus admissible in (5). For two functions
bounded by one, the difference of their reflected integrals costs at most
twice their \(L^2(\mu)\) distance. Passing to the limit and then using
monotone convergence in \(m\) proves (6). Each witness at any fixed
accuracy is a finite history, so its expectation is the limit of the
actual lattice readings with strictly positive-time support.

In particular for \(0<t\le1\) the probability of exchanged sectors
plus fixed sectors of defect at least \(t\) is at most
\(\delta(\mu)/t\). If the defect is zero, almost every component is
fixed and has the full gauge-history sign. The converse follows from
(6). Small average defects alone do not prove the existence of any
exactly positive sector.

For a fixed sector with zero defect, the positive-time histories have
positive semidefinite reflected form by scaling. Use the
`coreSchwarz` implication verified above and take the Hilbert completion
modulo its null space. The unit has norm one. Time translation by
\(s\ge0\) is symmetric in this form, and
\[
 \|[\tau_s F]\|^2
 =\langle[F],[\tau_{2s}F]\rangle
 \le\|[F]\|\,\|[\tau_{2s}F]\|.
\]
Iteration gives
\(\|[\tau_s F]\|\le\|[F]\|^{1-2^{-l}}\|F\|_\infty^{2^{-l}}\)
for every positive integer \(l\). This preserves null vectors, gives
contractions, and yields strong continuity by test translation.
Each time translation is the square of a symmetric contraction at
half its time. Thus the commuting time semigroup is generated by a
nonnegative Hamiltonian with the usual negative exponential, and spatial
translations act unitarily. In the averages over \([0,T]\times[0,R]^3\)
the time semigroup converges in mean to its zero-energy projection by
spectral calculus, while the spatial mean converges to the invariant
projection. They commute. By (1) applied to \(\Theta F,G\), the product
of projections has matrix elements \(\overline{\nu F}\nu G\), so its
range is precisely the unit line. This is conditional joint vacuum
uniqueness within one such sector.

## Scope and tests

The D12 contributions are the unconditional averaged cluster and
extremality statement, selected physical infrared boundaries and the
quantitative reflection criterion. D12 still needs the actual
positive-energy physical representation with renormalized gluino and
current fields and the infrared conditions for charges. The hypothesis
\(\delta(\mu)=0\) is open even for the full bounded-history algebra.
An interacting calibration, nonconstant limiting Wilson variables,
spatial-only clustering at the prescribed time and control of
nonvacuum wall or string representations are not established.

Run `python3 -I -B n1/research/joint65_20261211/response_1212/check_sector_selection.py`.
Its finite tests exercise the defect identity including exchanged
components, the importance of remote selectors, the weighted ratio
estimate, contact signs and plane projections. They make no inference
of reflection positivity or ergodicity from a finite simulation.
