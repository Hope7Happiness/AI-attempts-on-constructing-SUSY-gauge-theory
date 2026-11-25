# Complete density transport for the new compact gauge kernel

**24 November 2026. Exact normalization and source compatibility; no critical
trajectory or normalized ultraviolet-induction claim.**

The gauge kernel is the product over coarse links of the normalized SU(2)
kernel in [averaged_compact_block.md](../gauge/averaged_compact_block.md).
The fermion kernel is the same complete Majorana kernel used there. This
note proves which full-density norm statement survives this change of
auxiliary gauge variables. Its normalization is explicit; the new gauge
marginal is not silently equated to product Haar measure.

## 1. The reference gauge marginal at every finite depth

Start with product normalized Haar measure on the original gauge links.
Denote its density by \(\pi_0=1\). If \(K_j(\bar U\mid U)\) is the complete
normalized gauge kernel at step \(j\), define recursively the scalar density
relative to product coarse Haar by

\[
 \pi_{j+1}(\bar U)=\int dU\,\pi_j(U)K_j(\bar U\mid U).
 \tag{1}
\]

The denominator of each link kernel is strictly positive, including at a
vanishing arithmetic path average. Compactness therefore gives
\(\pi_j>0\), continuity at every finite \(j\), and

\[
 \int dU\,\pi_j(U)=1.
 \tag{2}
\]

No assertion of a uniform pointwise bound for \(\pi_j\) is made.
The exact backward conditional gauge law is

\[
 d\nu_j(U\mid\bar U)
   =\frac{\pi_j(U)K_j(\bar U\mid U)}{\pi_{j+1}(\bar U)}\,dU.
 \tag{3}
\]

It is a probability measure, although it need not factor over coarse cells.
All variables and all gauge histories remain in (1)–(3).

## 2. The contact Gaussian and complete conditional fermion integral

Use exactly the normalized reference Gaussian of the established C10 proof,

\[
 d\gamma_0(\lambda)
  =2^{-6V}d_C\lambda\,e^{-\lambda^TC\lambda}.
 \tag{4}
\]

Here \(V\) is the number of current sites and \(d_C\lambda\) is the already
fixed oriented Berezin measure. Its covariance is \(C^{-1}/2\).
For each actual gauge field, \(Q(U)\) is the full normalized cell average,
so \(QQ^\dagger=\mathbf1\) and \(QC^{-1}Q^T=C^{-1}\).

The normalized Majorana block has mean \(Q\lambda/\sqrt3\) and covariance
\(C^{-1}/3\). Completing the full fine-variable Gaussian proves that its
image of (4) is again (4), on the coarse sites. Its conditional fine mean
and covariance are exactly

\[
 \lambda=\frac{Q^\dagger\chi}{\sqrt3}+\zeta,\qquad
 \mathbb E(\zeta\zeta^T)
   =\left(\frac12\mathbf1-\frac16Q^\dagger Q\right)C^{-1}.
 \tag{5}
\]

The covariance in (5) is nonsingular and has norm at most \(1/2\).
It includes every original Majorana variable. This identity holds for
every compact gauge field and uses no physical Dirac inverse.

Consequently the joint reference measure at depth \(j\) is exactly
\(\pi_j(U)dU\,d\gamma_0(\lambda)\). Gauge and reference fermion variables
factor at this stage because the image of (4) is independent of the
particular coisometry \(Q(U)\).

## 3. The full physical density and a uniform algebra norm

In the canonical Wilson convention the complete initial density relative
to the joint reference is

\[
 \rho_0(U,\lambda;\eta)
 =2^{6V}\exp\!\left[-\frac{S_W(U)}{g^2}
  -\frac12\lambda^TC(D_W(m;U)-2\mathbf1)\lambda
  +\eta^TF(U)\lambda\right].
 \tag{6}
\]

The factor \(2^{6V}\) cancels that in (4), so multiplying (6) by (4)
recovers the original oriented Wilson–Majorana measure and its complete
source polynomial. Every prescribed gauge spectator may multiply (6).
The alternative hopping convention uses precisely the already established
constant and source-row conversion; no conversion is changed here.

The exact new density is defined by the complete conditional integral

\[
 \rho_{j+1}(\bar U,\chi;\eta)
 =\int d\nu_j(U\mid\bar U)\,
      \mathbb E_\zeta\,
       \rho_j\!\left(U,\frac{Q^\dagger\chi}{\sqrt3}+\zeta;\eta\right).
 \tag{7}
\]

Use the C10 exterior decomposition norm: a linear odd form
\(f^T\lambda+\sum_i c_i\eta_i\) has size
\(2\|f\|_2+\sum_i\rho_i|c_i|\); take the infimum over wedge
decompositions, sum all degrees, and take the supremum over compact gauge
arguments. The source weights \(\rho_i\) in this definition are fixed
positive numbers, not the densities in (6)–(7).

The complete Pfaffian Gram estimate from C10 and (5) give

\[
 \left\|\mathbb E_\zeta
   F\!\left(\frac{Q^\dagger\chi}{\sqrt3}+\zeta;\eta\right)\right\|_{2,\rho_i}
 \le
 \|F\|_{\,2/\sqrt3+1/\sqrt2,\rho_i}
 \le\|F\|_{2,\rho_i},
 \tag{8}
\]

because \(2/\sqrt3+1/\sqrt2<39/20<2\).
Integration against the probability (3) also has norm at most one.
Thus the exact full-density operator satisfies

\[
 \boxed{\ \|\rho_{j+1}\|_{2,\rho_i}\le\|\rho_j\|_{2,\rho_i}\ }
 \tag{9}
\]

at every finite step, independently of volume and step label.
All scalar and higher Grassmann degrees are included. A vanishing scalar
coefficient does not cause a division, and source saturation is retained.
The known extensive initial envelope remains extensive; (9) does not
turn it into a bound on physically normalized critical observables.

## 4. Exact equality of all normalized original coefficients

Equations (1), (3), (5), and (7) give the identity of entire finite source
polynomials

\[
 \int d\bar U\,\pi_{j+1}(\bar U)\int d\gamma_0(\chi)\,
                         \rho_{j+1}(\bar U,\chi;\eta)
 =
 \int dU\,\pi_j(U)\int d\gamma_0(\lambda)\,
                         \rho_j(U,\lambda;\eta).
 \tag{10}
\]

Iterating (10) returns the original Wilson source polynomial (6).
In particular its empty coefficient is the original \(Z_m\), not a new
auxiliary partition function. On the thermal mass domain for which the
previous transfer theorem proves \(Z_m>0\), division by that same \(Z_m\)
identifies every normalized original source coefficient.

At a fixed list of gauge histories the forward repeated fermion mean and
contact covariance are

\[
 3^{-j/2}Q_j\lambda,\qquad
 \frac{1-3^{-j}}2\,C^{-1},
 \tag{11}
\]

where \(Q_j\) denotes the product of the actual successive coisometries.
With reference (4), the corresponding conditional original mean and
covariance are

\[
 3^{-j/2}Q_j^\dagger\chi,\qquad
 \left(\frac12\mathbf1-\frac{3^{-j}}2Q_j^\dagger Q_j\right)C^{-1}.
 \tag{12}
\]

These follow by completing the joint covariance, whose coarse marginal
remains \(C^{-1}/2\). All intermediate gauge variables must be integrated
with their exact laws in (1)–(3). Equations (11)–(12) do not identify
the product \(Q_j\) with a direct original-link path average.

## 5. Physical identities and the boundary of this theorem

The kernels contain no original source tags. Their complete integration
therefore commutes coefficientwise with differentiation in those tags.
All original contact coefficients, including coincident insertions, are
the same coefficients on the two sides of (10). Original gauge spectators,
counterterms already present in the physical density, and prescribed
center backgrounds stay in that density throughout. The group of each
auxiliary link remains SU(2).

For a reflected original source word, first form its reflected polynomial
using the established physical reflection operation, and then apply (7).
Its integrated value is exactly the original reflected expectation by
(10); the existing positivity assertion on the original physical source
algebra is consequently unchanged. This does not identify the physical
reflection with an unverified naive reflection of the auxiliary coarse
variables or their path choices.

The same equality preserves each already derived original gauge, axial,
and supersymmetry Ward identity when all its source insertions are
transported. It does not erase the Wilson breaking terms. If a
coupling-dependent kernel is differentiated inside a partial integral,
its derivative is retained; after complete auxiliary integration it
vanishes by differentiating its pointwise normalization. No derivative
of a kernel is dropped from a claimed partial Ward identity.

The reference (3) generally fails the cell factorization used by the old
C10 local-polymer theorem. Thus that local theorem cannot be copied from
the deterministic thin-path block. A complete C11 integration estimate for
the new map must supply the connected local bound in its own Gaussian
chart and verify its relation to the declared norm. Equations (9)–(10)
settle full-density normalization and compatibility, not that local
integration problem.

Finally, exact equality at each cutoff does not provide the unknown
critical bare-mass trajectory, source-weighted normalized ultraviolet
induction, or continuum comparison. Those remain relevant to the full
B10 acceptance statement and its recorded dependencies. This note does
not claim B10 completion from finite identities alone.
