# A full compact bad-link estimate from Ruelle's marginal bound

**24 November 2026. A probability and source-envelope result; no connected-covariance claim.**

The clean-collar estimate in
[`local_normalized_surgery.md`](local_normalized_surgery.md) leaves intermediate
halos unresolved. A different argument controls all bad-link events on the
identity-coarse-link fiber, without a collar restriction. Its external input
is D. Ruelle, *Probability Estimates for Continuous Spin Systems*,
Communications in Mathematical Physics **50** (1976), 189--194,
[author-hosted primary text](https://www.ihes.fr/~ruelle/PUBLICATIONS/%5B47%5D.pdf),
Theorem 2.2 and its proof. The geometric estimate used there is proved in
Ruelle, *Superstable Interactions in Classical Statistical Mechanics*,
Communications in Mathematical Physics **18** (1970), 127--159,
[primary text](https://www.ihes.fr/~ruelle/PUBLICATIONS/%5B28%5D.pdf),
Proposition 2.1 and Lemmas 2.2--2.4.

Only the marginal upper bound is imported. Neither paper is being invoked
as a low-temperature exponential-clustering theorem for this Wilson model.

## 1. All hypotheses on the actual compact density

Use the scaled logarithms `u_e=g phi_e` and the mass and coupling range of
[`all_compact_pfaffian_hessian.md`](all_compact_pfaffian_hessian.md), equations
(11)--(12). A coarse-cell spin consists of all 240 free-link logarithms,
and therefore has real dimension 720. At every free link its reference
measure after removing the field-independent factor `g^3` is

\[
 d\mu_g(\phi_e)=\frac1{16\pi^2}
 \left(\frac{\sin(g|\phi_e|/2)}{g|\phi_e|/2}\right)^2
 \mathbf1_{g|\phi_e|\le2\pi}\,d^3\phi_e.
 \tag{1}
\]

The reference measure for one coarse cell is the product of (1) for
its 240 free links. This is a fixed finite-dimensional product measure;
it is not a restriction to selected color components.
The energy hypotheses below are needed on the support of that measure.
The cited proof consists of integrals and comparisons of configurations
in that support; it is unchanged if the hypotheses are stated almost
everywhere for the reference product measure. In particular no global
quadratic lower bound is asserted for arbitrary logarithm representatives
outside the principal coordinate domain.

The energy is exactly

\[
 U(\phi)=\frac{S_W(g\phi)}{g^2}
     -\log\frac{\mathcal W_f(g\phi,m)}{\mathcal W_f(0,m)}.
 \tag{2}
\]

Multiplication by the canceled constants `g^(720 V_c)` and
`mathcal W_f(0,m)` recovers the original unnormalized lifted integral.
Consequently its normalized law is unchanged.

The hypotheses of Ruelle's theorem are now checked individually.

1. **Measurability and translations.** The full gauge action, fine
   Pfaffian, forest prescription, and product measure are measurable.
   They are invariant under coarse-cell translations. A temporal
   translation moves the antiperiodic seam by a unitary spinor change
   of variables; the complete Pfaffian is unchanged.
2. **Superstability on every subset.** Keep any set of coarse cells
   variable and set all other free links to identity, retaining the
   complete fine matrix. Equations (12)--(13) of the Hessian note give
   \[
    \frac1{192\pi^2}\sum_x|\phi_x|^2
       \le U(\phi)
       \le\left(12+\frac1{192\pi^2}\right)\sum_x|\phi_x|^2.
    \tag{3}
   \]
   This supplies the theorem's lower quadratic bound with additive
   constant zero.
3. **Regularity.** The exact two-region difference obeys equation
   (15) of that note, with the explicit exponentially summable
   kernel in its equation (14). Its constants are independent of
   the volume, coupling in the displayed range, and allowed mass.
4. **Reference-measure Gaussian moments.** For every `t>0`, (1) gives
   \[
    \int d\mu_g(\phi_x)e^{-t|\phi_x|^2}
     \le\left[\frac1{16\pi^2}
                         \left(\frac\pi t\right)^{3/2}\right]^{240}.
    \tag{4}
   \]
5. **A common nonzero bounded-region normalization.** On the cube
   where every real coordinate lies between minus one and one, each
   link density in (1) is at least `1/(4 pi^4)`, for `g<=1`.
   The squared cell norm is at most 720. Thus the integral over
   that cube, for any set of variable cells, is bounded below by
   \[
    \left[
      \left(\frac2{\pi^4}\right)^{240}
      \exp\left\{-720\left(12+\frac1{192\pi^2}\right)\right\}
    \right]^{\#\text{variable cells}}.
    \tag{5}
   \]

The constants in the marginal theorem depend on the common quadratic
lower bound, the summable regularity kernel, Gaussian moments, and
the bounded-region lower normalization. Equations (3)--(5) provide
common choices for the entire stated family of parameters. In
particular, the growth of the total mass of `mu_g` as `g` decreases
does not enter: the proof uses its Gaussian moments and (5), not
its unweighted total mass.

## 2. Periodic-volume version of the geometric argument

Ruelle states the theorem for finite subsets of the infinite lattice.
Here the ambient lattice is a periodic four-dimensional coarse torus.
The proof applies with the following explicit modifications.

Use periodic maximum-coordinate distance and balls in that metric.
For every integer radius `l`, their cardinality is at most `(2l+1)^4`.
For `l_2>=l_1`, the annulus cardinality is at most
`(2l_2+1)^4-(2l_1+1)^4`: choose the usual centered representatives
in each periodic coordinate, and count the corresponding subset
of the infinite-lattice annulus. The triangle inequality gives

\[
 \operatorname{dist}_\infty(x,y)
 \ge\operatorname{dist}_\infty(y,0)
                  -\operatorname{dist}_\infty(x,0).
 \tag{6}
\]

These are the counting and separation facts used in Ruelle's
largest-high-energy-box construction. Keep the same infinite-lattice
comparison numbers `(2l_j+1)^4` and the same increasing thresholds
from Proposition 2.1. The largest high-energy index is finite on
every torus: the total spin square is finite, whereas those
comparison thresholds diverge. If a selected ball already covers
the torus, its cross-boundary interaction sum is empty. Otherwise
(6) and the annulus bounds give exactly the same upper estimates
for the regularity sum. The proof's Gaussian integrals and inverse
lower normalizations can be bounded by constants at least one per
site, then by the same comparison volume. Fewer actual sites can
only improve those upper estimates.

The induction is on the number of specified spin sites and on the
number of integrated sites. It uses the energies with other sites
held at zero, all defined on the same complete fine torus as in
item 2 above. No change of fine matrix or of boundary spin
structure is required by that induction. Coarse translations put
the selected spin at the origin; no infinite-volume Gibbs state
or boundary-limit theorem is used.

Thus the constants in the marginal theorem are unchanged up to
the displayed common bounds and remain independent of every
period. This is an application of the theorem's proof to the
periodic geometry, not an identification of periodic and fixed
boundary partition functions.

## 3. Full compact simultaneous-excursion bound

Choose the quadratic coefficient `1/(384 pi^2)`, strictly smaller
than the superstability coefficient in (3). The theorem supplies
a finite nonnegative constant `delta_R`, common to the parameter
family just verified, such that the marginal density on any set
`K` of coarse cells, relative to the product measure in (1), obeys

\[
 \boxed{
 \rho_K(\phi_K)
 \le\exp\left[\delta_R|K|
                  -\frac1{384\pi^2}\sum_{x\in K}|\phi_x|^2\right].}
 \tag{7}
\]

`delta_R` is the existence constant of the cited marginal theorem
for the explicitly bounded inputs (3)--(5) and (14) of the Hessian
note. A useful numerical value is not supplied here; no numerical
coupling threshold is claimed beyond the analytic range already
displayed in that note.

Specify any `k` different free links. Let `K` consist of the coarse
cells containing them, so `|K|<=k`. Requiring `|u_e|>=r` at those
links forces the complete cell spin sum to be at least `k r^2/g^2`.
Use half of the Gaussian exponent in (7) for that event and
integrate its other half with (4). Define

\[
 B_R=\max\left\{1,
   e^{\delta_R}\left(768\sqrt3\,\pi^{5/2}\right)^{240}\right\}.
 \tag{8}
\]

Indeed the one-link integral at coefficient `1/(768 pi^2)` is
exactly `768 sqrt(3) pi^(5/2)`. The result is

\[
 \boxed{
 \mathbb P_{\rm lift}
       (|u_e|\ge r\text{ at all }k\text{ specified free links})
 \le B_R^k\exp\left[-\frac{k r^2}{768\pi^2g^2}\right].}
 \tag{9}
\]

Every compact configuration is retained, including the central
saddles. There is no clean-collar condition and no exponential
in the complete lattice volume. The law includes the full
positive fine Pfaffian at the allowed positive or negative bare
mass. The only coarse background used is identity.

The degree-63 graph from the exact collar certificate gives, for
any nonnegative `a`, the rooted estimate

\[
 \sup_{e_0}\sum_{\substack{I\ni e_0\\I\ {\mathrm{connected}}}}
 e^{a|I|}\,
 \mathbb P_{\rm lift}(|u_e|\ge r\text{ for all }e\in I)
 \le\frac{B_R e^{a-r^2/(768\pi^2g^2)}}
 {1-63^2B_R e^{a-r^2/(768\pi^2g^2)}},
 \tag{10}
\]

when its denominator is positive. For example, at `r=g^(7/8)`
the negative logarithm contributed by each bad link is exactly
`g^(-1/4)/(768 pi^2)`, which tends to infinity as `g` decreases.

## 4. Full sources and the remaining norm distinction

For any `2s` complete retained source rows, the pointwise coarse
matrix bound `||D'||<=6` gives its full Gaussian coefficient at
most `6^s` times the product of row norms. Therefore its
bad-link-weighted coefficient is bounded by

\[
 6^s\prod_{j=1}^{2s}\|v_j\|\,
 B_R^k\exp\left[-\frac{k r^2}{768\pi^2g^2}\right].
 \tag{11}
\]

This holds at physical coarse zero modes and includes every
complete alternating coefficient.

There is also a statement about all retained degrees together.
Disintegrate the actual law over the exterior of `I`. For each
fixed exterior, factor the exact reference retained Gaussian
with `U_I=1`, as in equation (16) of the surgery note. The
relative polynomial's exterior norm is at most `exp(192|I|)`.
Its conditional excursion contribution therefore has that bound
times the actual conditional probability. Integrating this norm
over the actual exterior marginal and using (9) proves

\[
 \boxed{
 \int d\mu_{\rm exterior},
  \|\text{conditional relative excursion polynomial}\|_2
 \le(e^{192}B_R)^{|I|}
            e^{-|I|r^2/(768\pi^2g^2)}.}
 \tag{12}
\]

All original fine sources remain available with the explicit
additional row-budget cost in equation (18) of the surgery note.
The Gaussian factored in (12) depends on the exterior. It cannot
be taken outside the exterior integral as though it were a
single deterministic Gaussian. Equation (12) is an exterior
integral of conditional polynomial norms, not a pointwise
conditional bound and not the logarithm of the fully integrated
coarse density.

## 5. Exact limits of this result

Equations (7)--(12) improve the previous Wilson full-compact tail
from an extensive normalization bound to a simultaneous local
probability bound. The fine Pfaffian and all specified source
coefficients are retained. The clean-collar hypothesis is absent.

The results do not prove decay between two separated Schur
response pairs. Superstability and a marginal Gaussian bound
can hold in systems with more than one thermodynamic phase;
they are not substitutes for connected integration.

To close C12, a construction must still turn the full conditional
source density into connected relative activities with actual
gauge support, handle the general coarse background ensemble,
and control their repeated-scale accumulation. In particular,
the present identity-coarse-field coercivity cannot be assumed
on the central exceptional backgrounds already exhibited in
the earlier packet. To close C07, the separated covariance of
all three quartic pairings must also be proved.

The source-free physical conditional gauge functional is obtained
only after including `Pf(CD')/Pf C` in its numerator and denominator.
Nothing in (7)--(12) silently replaces that physical functional
by the positive lifted law.
