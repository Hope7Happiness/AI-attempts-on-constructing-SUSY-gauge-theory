# The original opposite-Weyl read, support and rarity

Use [Spokes](spokes.md) and [Spectrum](spectrum.md).
Here the kinetic operator is invertible at the indicated fields.
The conditional covariance below is always multiplied by the
original Pfaffian when it enters the gauge integral. We will
also state a bound on the exceptional integral which does not
use a conditional inverse.

## 1. Two-row comparison on the actual sharp window

For a real spin-blind row map $F$ equal to $Q$ or $N$ consider
the opposite-Weyl part of
$$
    K_F=-b^{-1} F E (D^{-1}-1) E C^{-1} F^T .\tag{1}
$$
For $Q$ this is the centered two-field contribution to the
**original** ordered covariance at fixed gauge with the sharp
low window on both sides. Indeed in field order the positive
exponent gives $-D^{-1}C^{-1}$, and the
[measured composition](../overlap_adjoint_20261205/uv20_exact_blocking.md)
supplies $b^{-1/2}$ at each endpoint and the independent
on-site contact. The contact and the subtraction of the
identity have no opposite-Weyl part since $E$ commutes with
chirality and the spin charge preserves the two Weyl spaces.
Equivalently take the transpose of the projection on the
second field. The relation $E^T C=C E$ follows by transposing
$D^*D$, using the skew charge compatibility and normality
(or $D^*D=(D+D^*)/2$). If using the normalized centered
ket convention of [the actual chain](../overlap_adjoint_20261205/overlap_occupied_chain_dec24.md),
the further row normalization replaces $1/b$ by
$2/(b+1)$. Multiply the estimates here by $2b/(b+1)$.
For $N$, (1) uses the prescribed smooth multiplier $1/\sqrt b$
at both endpoints. It tests a prospective replacement, with
no change of observables in the actual integral.

For clarity, on invertible fields $D+D^*=2D^*D$ gives
$D^{-1}+D^{-*}=2$, while $\Gamma D\Gamma=D^*$.
Thus $D^{-1}-1$ anticommutes with $\Gamma$. A band of
$H$ commutes with $\Gamma$, so the centered same-Weyl
pair is zero in each band. The uncentered band has just
the projected identity contact there. This recovers
[the same-Weyl calculation](../overlap_adjoint_20261205/chiral_two_point_spectral_variation.md).
It leaves the opposite-Weyl part unchanged. At a vacuum
zero the two-row integral is evaluated by exterior
saturation. With more than two zero directions it vanishes,
and with exactly two they must be in the same chirality
by even quaternionic multiplicity in each grading.
Opposite-Weyl rows cannot fill that kernel. No inverse
formula is required on a zero stratum. The full retained
output with further rows is a different statement, as in
[Mixed rows](../mass_gap_d01_sharp_lines_20261229/mixed_rows.md).

Let $P_c$ be the isometric constant embedding of the charged
spin-color plane into the coarse space, and use $M=\gamma_1 J$
on that plane. On a visible family, (7) of Spectrum and the
constant embeddings give
$$
 K_F=2 b^3 |\lambda_F|^2 P_c M P_c^* C^{-1}+O_B(b^2).
 \tag{2}
$$
In fact the two real phase matrices act on $J$ by a left
multiplication and its transpose, yielding exactly
$|\lambda_F|^2 J$. The term in (2) is entirely opposite-Weyl.
For an invisible family the much better estimate is
$$
 \|K_F\|\le b^{-1}\|F E\|^2\|(D^{-1}-1)E\|
                       \le C_B b^{-2}. \tag{3}
$$
Use $FP=0$, $\|E-P\|=O_B(b^{-5/2})$ and $\|F\|\le1$.
The charge can be moved past $F^T$ since that map is
spin blind. The high contribution has norm at most $C_B$
for either map by the high gap. Thus a physical lower bound
of order $b^3$ and a smooth contribution of order $b^{-2}$
can coexist on the same low window in family A. The direction
of the failure reverses in B. This comparison applies below
any sharp height between the large and small groups of singular
values. In particular the eight modes are inside every fixed
positive physical window for all sufficiently large $b$.

## 2. A gauge-invariant separated example

In A take the coarse sites $0$ and $5e_1$ and contract the two
adjoint indices in the block entry of (1) with the adjoint
matrix $T$ of the five original ordered coarse links from
the later site back to the earlier one. The measured
smearing cells $[0,b-1]^4$ are disjoint. So are the supports
of the two smooth rows, since each four-box displacement has
$|z_i|\le2b-2$ and $5b-2(2b-2)=b+4$. At coarse distance three
the smooth supports would overlap. Both separations are positive
in physical units for fixed coarse spacing. The color contraction of the matrix of
two fields is $\sum_{a,d} T_{ad} K_{ad}$ at each spin entry.
Both matrices transform at the same two endpoints, so this
is gauge invariant. This observable retains the specified
connecting gauge path. It is not an assertion of a lower
bound on a pair of independently gauge-singlet local
point fields.

On the displayed fields $T$ rotates the charged plane by
$\vartheta=5(2a+b\tau_1)$. All five steps avoid the seam.
Its entrywise pairing with $J$ is $2\sin\vartheta$.
Since $a=\pi/4$, $\sin\vartheta\to1$. Hence the resulting
matrix of the measured sharp pair is
$$
 \frac{4b^3}{B^4}|\lambda_Q|^2\sin\vartheta\,
                \gamma_1 C^{-1}+O_B(b^2).\tag{4}
$$
Any fixed nonzero opposite-Weyl entry of $\gamma_1 C^{-1}$
gives a lower bound in modulus for large $b$.
The exact same gauge spectator applied to $K_N$ gives
$O_B(b^{-2})$. Contributions from outside this window are
bounded as above. No current, mass or generator coefficient
was fitted to the example.

In the undivided law write $p_>$ for the product of square
roots of the singular values *outside* $E$. The eight values
inside it give exactly
$$
 p_0=p_>(2b^4)^{-4}(1+O_B(b^{-1})).
$$
Thus (4) with the actual Pfaffian included has magnitude
of order $p_> b^{-13}$ in a nonzero spin component, before
the gauge integral. A large conditional operator norm does
not on its own give a lower bound on a normalized physical
correlation.

## 3. Stability, actual kernels and open sets

The measured row is a coisometry. Even the smooth map at the
constructed fields has full row rank. Restrict its input
columns to the coarse-root sites only. On each full coarse
step in direction $i$ the charged rotation is the same angle
$2\theta_i+b\tau_i$ and the neutral color retains the original
spin transition. These coarse shifts commute. All order
averages agree for displacements $b k$, and the restricted
map equals $b^{-2}$ times the product of four one-dimensional
coarse filters with coefficients $b p_b(bk)$, where $p_b$
is the fourfold convolution on one axis. Its support on those
multiples has $k=-1,0,1$. Counting pairs of differences
of two uniform digits gives
$$
 b p_b(0)= b^{-3}\left(b^2+2\sum_{j=1}^{b-1}j^2\right)
              =\frac{2b^2+1}{3b^2}\ge2/3 .
$$
All other coefficients sum to at most $1/3$ by uniformity
modulo $b$. The triangle inequality bounds the least singular
value of each filter below by $1/3$. Hence $N$ has a right
inverse of norm at most $81b^2$. This weak bound suffices for
continuity at the example. It gives no uniform condition
number claim.

In fact the [joint frame](joint.md) proof gives a uniform
right inverse for the pair $(Q,N)$. The following quantitative
neighborhood works simultaneously for all the assertions.
Around any of the constructed centers take the product ball
of radius $b^{-5}$ in fundamental operator chord on **every**
positive link. One may also take its union over site gauge
transforms. The bounds below are invariant under these
transforms. Work in the displayed gauge for the comparison.

Each adjoint link changes by at most $2 b^{-5}$ in norm,
so the changes in $Q,N$ are $O_B(b^{-4})$ by telescoping
paths of length at most $8b$ and using the same nonnegative
Schur weights as for contraction. The Wilson change costs
$O_B(b^{-5})$ in norm by the fixed hopping stencil. Hence
so does the change in $D$ by the sign resolvent integral
in [Spectrum §2](spectrum.md) and the uniform Wilson gap.
Every singular value changes by at most that norm. The eight
low singular values therefore retain the stated leading
coefficient and all others stay above $c_B/b$ with a relaxed
constant. Choose $\kappa$ in the interior of the resulting gap.
The change in $E$ is $O_B(b^{-4})$. For instance use the
self-adjoint dilation with off-diagonal blocks $D,D^*$.
The circle of radius $\kappa/b$ around zero separates its
two signed clusters from the remaining eigenvalues by
$c_B/b$, and the difference of the Riesz projections costs
$O_B(b\|\Delta D\|)$. The diagonal blocks give the desired
singular projections.

The formula for the kernel projection of a full row rank
map $F$ is $1-F^*(FF^*)^{-1}F$. Use it for $Q,N$ or their
stack. By the uniform bound of Joint, its change is
$O_B(b^{-4})$. On the invisible families project the frame
of $P$ into the corresponding perturbed kernel and
orthonormalize. This changes the frame by $O_B(b^{-4})$,
so (1) of Spokes gives the same $O_B(b^{-5})$ Rayleigh
bound, **including the joint kernel in C**.
For (2) the leading inverse on the perturbed spectral space
has the same $O_B(b^3)$ error as in Spectrum (7). Indeed
the near-identity isometry between the low spaces differs
from inclusion by $O_B(b^{-4})$. On compression of the
unperturbed $D$ its off-space contribution is quadratic in
that change since $E$ reduces $D$, and the perturbation
of $D$ costs $O_B(b^{-5})$. Inverting the resulting eight
by eight block gives the claim. Equation (3) still uses
$\|FE\|=O_B(b^{-5/2})$ in the invisible case. The connecting
matrix in (4) changes by $O_B(b^{-4})$. Consequently one
fixed real projection of a nonzero spin entry in (4) retains
a common sign and magnitude at least $c_B b^3$ in the
entire A neighborhood. Exact zeros of the phase means
are only asserted at the centers.

## 4. Why the examples do not defeat an averaged estimate

All these centers, and sufficiently small open neighborhoods
of them, are inside the event that the maximum fundamental
plaquette chord is at most $C_B/b$. With
$\beta=3\log n/\pi^2$ this event has integral at most
$\exp(-c_B V\log b)Z_0$ for large $b$ against the scalar
gauge density alone, $V=n^4$. Here is a direct proof.
Remove the peak $\exp(6\beta V)$, discard the bounded
factors, and keep just the $3(V-n^3)$ nonwrapping temporal
faces. Their Haar changes of variables are triangular under
the original sweep, conditional on the temporal links and
the first spatial slice. Each chord ball costs $O_B(b^{-3})$
in Haar measure. The reciprocal peak-removed vacuum costs
at most $\exp(CV)(1+\beta)^{(9V+3)/2}$ by
[massless pressure (1)](../overlap_adjoint_20261205/massless_vacuum_pressure.md)
and [the all-axis anchor](../overlap_adjoint_20261205/overlap_spin_regulator_dec25.md).
The negative term of order $V\log b$ dominates.

This bound survives the absolute undivided insertions of
any fixed number of bounded original rows, sharp spectral
projections, bounded transported gauge spectators and
polynomial physical factors. At fixed links the
[occupied-word identity (3)](../overlap_adjoint_20261205/overlap_occupied_words_dec24.md)
with its [reference correction](../overlap_adjoint_20261205/overlap_occupied_words_erratum_dec28.md)
bounds the unintegrated bare word by the product of its
row norms times $2^{d/2}$ for $d$ letters. The finitely
many independent noise contractions are bounded at each
fixed degree. This argument also covers singular neighbors
without dividing by their configuration Pfaffian. Therefore
these fields provide actual support counterexamples to a
deterministic comparison or universal high gap, with no
obstruction to an estimate that pays for the exceptional
set in the original normalized source norm.
The neighborhoods just specified have genuine weight at
speed $V\log b$. Their normalized vacuum probabilities are
between $\exp(-C_B V\log b)$ and $\exp(-c_B V\log b)$.
For the lower bound a single product ball suffices. Its
Haar cost is at least $(c b^{-15})^{4V}$ by the radial
density. The peak-removed plaquette density there is at
least $e^{-C_B V}$ for all sufficiently large $b$, by
the positive collar bound near identity and
$\beta/b^2=O(1)$. By the spectral bounds just proved the
Pfaffian is bounded below by
$(c_B/b^4)^4 (c_B/b)^{6V-4}$. The peak-removed denominator
is at most one. This proves the lower estimate. The same
speed holds for the integral of the absolute contracted
A reading in (4) times the vacuum density, and for the
magnitude of the specified signed real projection restricted
to this neighborhood. There is no inference of a signed
lower bound after adding the complementary configurations.
