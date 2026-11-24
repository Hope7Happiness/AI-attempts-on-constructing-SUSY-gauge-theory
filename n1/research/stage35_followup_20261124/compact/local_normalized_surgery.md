# A normalized compact surgery estimate with the full fine Pfaffian

**24 November 2026. New local result for C07/C12; neither milestone is closed.**

This note removes the exterior-volume factor from one precisely specified
compact-complement estimate. It keeps the actual exterior field and every
retained Majorana degree. Its remaining restriction is a quantitative collar
energy, stated explicitly below.

The gauge field is the complete identity-coarse-edge Wilson fiber, in the
root-identity forest coordinates. The mass range is `|m| <= 1/2592`.
The fine positive weight is the complete oriented Pfaffian

\[
 \mathcal W_f(U,m)=\operatorname{Pf}(CL(U,m))/\operatorname{Pf}C,
 \qquad L=D_W(m)+Q^\dagger Q.
 \tag{1}
\]

The law used throughout is the positive *lifted* law, before integrating the
retained Majorana field. It is not relabeled as the source-free physical
gauge marginal.

## 1. The actual conditional energy and its collar

Let `I` be any set of `k` free links. Fix every other free link. From the
exact nonnegative decomposition in
[`local_positive_energy.md`](../../stage35_20261124/quartic/local_positive_energy.md),
sum precisely those interaction terms whose free-link support meets `I`.
Call this sum `S_I`. The omitted terms are independent of the integrated
links. Consequently the exact conditional probability of those links has
density proportional to

\[
 e^{-S_I(U)/g^2}\mathcal W_f(U,m)\prod_{e\in I}dH(U_e).
 \tag{2}
\]

This equality, before any inequality, cancels the complete exterior action
and its normalization. The Pfaffian in (2) still depends on all the links.

Let `B(I)` be the free links outside `I` occurring in the selected interaction
terms. The new exact incidence certificate
[`relative_collar_certificate.json`](relative_collar_certificate.json) gives

\[
 |B(I)|\le63k.
 \tag{3}
\]

For a single link, at most 42 nonnegative non-on-site terms meet it, involving
at most 58 plaquettes and 63 other free links. All collar anchors are within
seven fine edges. The bounds for a general set follow by taking the union.
Periodic identifications decrease the number of different links; incidences
are retained with their actual multiplicities.

Write `u_e` for a principal Pauli logarithm, with `|u_e| <= 2 pi`.
Nonnegativity of every term gives

\[
 S_I(U)\ge\frac1{96}\sum_{e\in I}\|1-U_e\|_{\rm fund}^2
         \ge\frac1{96\pi^2}\sum_{e\in I}|u_e|^2.
 \tag{4}
\]

There is also a useful upper bound. In each selected filling remainder,
discard its negative single-link term. The resulting positive coefficient
of each plaquette is at most two: it is a subset of the complete filling
coefficient plus its nonnegative residual coefficient, whose sum is exactly
two. The only remaining positive single-link terms are those anchored in `I`.
The inequalities

\[
 \|1-e^{u_e}\|_{\rm fund}^2\le\frac14|u_e|^2,
 \qquad
 \|1-U_p\|_{\rm fund}^2\le\sum_{e\in\partial p}|u_e|^2
 \tag{5}
\]

and the six plaquettes incident to a fine link therefore imply

\[
 \boxed{
 S_I(U)\le\frac{4609}{384}\sum_{e\in I}|u_e|^2
                  +12\sum_{e\in B(I)}|u_e|^2.}
 \tag{6}
\]

No exterior field bound has been assumed in (2)--(6). Fixed forest and
fixed last links are identity and have zero logarithm. In (5), each
plaquette product and all noncommuting transport factors remain complete;
the inequalities use unitary invariance and the four-term triangle
inequality, rather than a linearized plaquette.

## 2. Same-exterior normalization

Fix a reference field having the same exterior and every link in `I`
equal to identity. Changing these `k` links gives the exact comparison
already proved in
[`local_fermion_comparison.md`](../../stage35_20261124/quartic/local_fermion_comparison.md):

\[
 25920^{-4k}\le
 \frac{\mathcal W_f(U,m)}{\mathcal W_f(U_{I=1},m)}
 \le25920^{4k}.
 \tag{7}
\]

For `0<g<=1`, restrict each integrated logarithm to the three-dimensional
coordinate cube of side `2g`. Its squared length is at most `3g^2`,
and its normalized Haar density is at least `1/(4 pi^4)`. Equations
(6)--(7) give the following lower bound for the exact conditional
normalization:

\[
 \begin{split}
 \int e^{-S_I/g^2}\mathcal W_f\,dH_I
 \ge{}&\mathcal W_f(U_{I=1},m)\,25920^{-4k}
      \left(\frac{2g^3}{\pi^4}\right)^k\\
 &\times\exp\left[-\frac{4609}{128}k
             -\frac{12}{g^2}\sum_{e\in B(I)}|u_e|^2\right].
 \end{split}
 \tag{8}
\]

The cube is only used for a lower estimate of an unchanged complete
integral. No field or source is removed from the model.

Specify a subset `J` of the links in `I`, and require `|u_e|>=r`
at each of those links. Its cardinality is `|J|`; the bare mass in
(1) and (7) remains denoted by `m`.
Use half of (4) to pay their excursion, and integrate its other half
over the full real logarithm space. The Haar upper density is
`1/(16 pi^2)`, so the required single-link Gaussian integral is exactly

\[
 \frac1{16\pi^2}\int_{\mathbb R^3}
 e^{-|u|^2/(192\pi^2g^2)}d^3u
 =96\sqrt3\,\pi^{5/2}g^3.
 \tag{9}
\]

Equations (4), (7), and (9) give an upper numerator bound. Division by
(8) cancels both the reference Pfaffian and every power of `g^3`.
Define the explicit constant, only for the next displayed estimates,

\[
 A=8\log25920+\frac{4609}{128}+\log48
                +\frac12\log3+\frac{13}{2}\log\pi.
 \tag{10}
\]

The exact conditional probability obeys

\[
 \boxed{
 \begin{split}
 &\mathbb P_{\rm lift}\bigl(|u_e|\ge r\text{ for every }e\in J
                         \mid U_{I^c}\bigr)\\
 &\quad\le
 \exp\left[A|I|+\frac{12}{g^2}\sum_{e\in B(I)}|u_e|^2
                  -\frac{|J|r^2}{192\pi^2g^2}\right].
 \end{split}}
 \tag{11}
\]

Its constants are independent of the complete lattice volume, the
exterior configuration, and the bare mass in the stated interval.
The dependence on the actual collar field is displayed, rather than
replaced by an extensive lattice supremum.

## 3. A clean-collar corollary and rooted spatial count

If the actual exterior satisfies

\[
 12\sum_{e\in B(I)}|u_e|^2
       \le\frac{|J|r^2}{384\pi^2},
 \tag{12}
\]

then (11) becomes

\[
 \mathbb P_{\rm lift}
       (|u_e|\ge r\text{ on }J\mid U_{I^c})
 \le e^{A|I|-|J|r^2/(384\pi^2g^2)}.
 \tag{13}
\]

Since (12) is an exterior event, integrating the conditional inequality
also bounds the joint event consisting of the excursion on `J` and
(12). This uses the actual full lifted law; it introduces no global
partition comparison.

For `J=I`, the sufficient pointwise collar condition obtained from (3)
is

\[
 |u_e|\le\frac{r}{\pi\sqrt{290304}}
 \quad(e\in B(I)).
 \tag{14}
\]

Join two free links when they occur in the same nonnegative interaction
term. Its maximum degree is at most 63 by the certificate. A depth-first
walk of a deterministic spanning tree counts at most `63^(2(k-1))`
connected `k`-link sets containing a fixed link. Therefore, for any
nonnegative weight parameter `a`, (13) implies

\[
 \begin{split}
 &\sup_{e_0}\sum_{\substack{I\ni e_0\\I\ {\mathrm{connected}}}}
 e^{a|I|}\,
 \mathbb P_{\rm lift}\left(
 |u_e|\ge r\ (e\in I),\ \text{condition (12) with }J=I\right)\\
 &\qquad\le
 \frac{\exp[a+A-r^2/(384\pi^2g^2)]}
 {1-63^2\exp[a+A-r^2/(384\pi^2g^2)]},
 \end{split}
 \tag{15}
\]

whenever the denominator is positive. This is a rooted count of the
specified clean-collar events, not a count of every complementary
configuration.

## 4. Every retained Majorana degree, without a volume-dependent factor

Keep the exact reference retained Gaussian at `U_{I=1}` outside the
conditional integral as a Grassmann-polynomial factor. The ratio to
that factor at any interior field is the complete finite polynomial

\[
 \exp\left[-\frac12\chi^TC
        \{D'(U)-D'(U_{I=1})\}\chi\right].
 \tag{16}
\]

It is well defined even when a physical coarse Dirac eigenvalue
vanishes, since the constant coefficient of each Gaussian is one.
The finite-rank comparison for the full matrices gives its exterior
norm at retained radius two at most `exp(192|I|)`. Consequently the
conditional excursion contribution after factoring the reference
Gaussian obeys

\[
 \boxed{
 \|\text{complete relative excursion polynomial}\|_2
 \le\exp\left[(A+192)|I|
          +\frac{12}{g^2}\sum_{e\in B(I)}|u_e|^2
          -\frac{|J|r^2}{192\pi^2g^2}\right].}
 \tag{17}
\]

No upper bound growing with the number of retained lattice sites
appears. Equation (17) bounds all retained spinor and color variables
and every Grassmann degree together. For specified original fine
source rows, the complete relative source polynomial additionally
costs

\[
 \exp\left[288\sqrt3\sum_j\rho_j\sup_U\|F_j(U)\|_2
   +2592\left(\sum_j\rho_j\sup_U\|F_j(U)\|_2\right)^2\right],
 \tag{18}
\]

using the already proved full mixed mean and contact comparison.
Its row budget is an explicit hypothesis; physical scaling of a
growing source family is not inferred from finiteness at one cutoff.

Replacing `A` by `A+192` in (15) gives the corresponding rooted sum
of the relative retained-polynomial bounds on these clean-collar
events. This is an all-degree norm statement about the stated
relative polynomial. The reference Gaussian and the relative
coefficients retain exterior gauge dependence; the deterministic
connected inverse representation is still needed to assign them
actual connected supports.

## 5. What remains, and why no milestone is closed

The former normalized estimate lost an exponential in the full
volume. Equations (11) and (17) replace that loss by the size of the
integrated region and its actual finite collar energy. This is a
strictly local improvement.

The clean-collar event is not a partition of the compact complement.
A connected component of links exceeding `r` only has a collar
below `r`; it need not have the much smaller collar required by
(12) or (14). One cannot apply (15) to all bad components. Enlarging
the region can increase its entropy cost and import many intermediate
links, and no volume-independent summation of those intermediate
halos has been proved here.

The exact nonnegative decomposition used in (4) is for identity
coarse links. It does not settle conditional integration in arbitrary
coarse backgrounds, including the known central coarse-link
configuration with a noncentral minimum and rotational zero
directions. Nor do the clean-collar estimates by themselves supply
separated connected covariance, which C07 needs.

Finally, (2) is the lifted law. To turn a result into a claim about
the source-free physical conditional gauge functional one must keep
the full extra factor `Pf(CD')/Pf C` in numerator and denominator.
That factor is not inserted by calling (17) a probability estimate.
The normalization and all-degree results proved here are useful
new C07/C12 inputs, with zero closure credit on their own.
