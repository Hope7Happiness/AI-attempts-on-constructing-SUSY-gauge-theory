# Audit of low-temperature correlation theorems for the compact Wilson fiber

**24 November 2026. C07/C11/C12 investigation; no completion claim.**

The exact non-Abelian filling estimate proves a unique zero-action
vacuum on the identity-coarse-edge fiber, a constrained vacuum Hessian
bounded below by `1/648`, and a global compact energy bound. These
are useful inputs. This note checks whether specified published
low-temperature theorems already turn them into the missing
volume-independent spatial covariance estimate.

## 1. An exact additional stationary configuration

Keep the forest and fixed last links equal to identity. Choose any
one free link, put it equal to `-1` in fundamental SU(2), and leave
every other link equal to `1`. All coarse edge products remain
identity, so this is a configuration of the actual integration fiber.
On tori whose fine periods exceed two, exactly six plaquettes are
negative central matrices. Every other plaquette is identity.

At either central plaquette, every first left-link variation of its
trace vanishes, since each SU(2) Lie-algebra generator has trace zero.
Thus the full Wilson action is stationary in every free-link
direction at this configuration. Along a unit Pauli direction of
the distinguished link its action is exactly

\[
 S_W(-e^{tT})=24\bigl(1+\cos(t/2)\bigr),
 \qquad T=-i\sigma_a/2,
 \tag{1}
\]

where the notation on the left means the configuration just specified.
For the same variation of the vacuum link,

\[
 S_W(e^{tT})=24\bigl(1-\cos(t/2)\bigr).
 \tag{2}
\]

Consequently

\[
 S_W(-1)=48,
 \qquad \left.\frac{d^2}{dt^2}S_W(-e^{tT})\right|_{t=0}=-6,
 \qquad \left.\frac{d^2}{dt^2}S_W(e^{tT})\right|_{t=0}=6.
 \tag{3}
\]

The adjoint fine matrix has no sensitivity to a fundamental center
sign. Its complete positive lifted weight satisfies the exact identity

\[
 \mathcal W_f(-e^{tT},m)=\mathcal W_f(e^{tT},m).
 \tag{4}
\]

At all-identity adjoint links, its first derivative in any one link
direction vanishes. One way to see this is global color conjugation:
the derivative would be an invariant real linear functional on the
adjoint representation, which has no invariant vector. Equivalently,
the one-link derivative has a traceless color generator inside the
full fine trace. This reasoning also applies at every configuration
of central fundamental links.

Hence both configurations are stationary for the invariant compact
effective energy

\[
 S_W-g^2\log\mathcal W_f.
 \tag{5}
\]

Their distinguished-link second derivatives differ by exactly `-12`.
This is not an artifact of the principal logarithm: normal group
coordinates can be taken separately at both points. It also does not
contradict the unique zero-action minimum or the global energy bound;
the additional stationary point has positive action and a negative
Wilson Hessian direction. For sufficiently small `g`, that direction
remains negative in (5), since the fine-weight derivatives are finite
uniformly at a fixed link by the established fine gap.

This example rules out a direct global theorem whose hypotheses force
all critical points to have the vacuum Hessian or forbid every other
critical point. It does not rule out a contour expansion that includes
this configuration with its actual positive action cost.

## 2. Bach--Jecko--Sjostrand: the precise failed hypothesis

Primary source: V. Bach, T. Jecko and J. Sjostrand,
*Correlation Asymptotics of Classical Lattice Spin Systems with
Nonconvex Hamilton Function at Low Temperature*, Annales Henri
Poincare 1 (2000), 59--100,
[author-hosted preprint](https://jecko.perso.math.cnrs.fr/fich/bjs-13-02-99-envoye.pdf),
[DOI](https://doi.org/10.1007/PL00001002).

Theorem I.6 uses Hypotheses 1, 2, 3 with exponential weights, and 4.
Hypothesis 3, equation (I.15), controls each Hessian difference from
its value at zero by a summable combination of first derivatives
and their squares. At every critical point its right side is zero.
The Hessian must then equal the positive vacuum Hessian. The paper
also explains after (I.18) why these conditions permit only one
critical point. Hypothesis 4 is an additional weighted diagonal
dominance condition, stronger than a spectral gap alone.

Equations (1)--(5) above give a direct obstruction to using these
hypotheses on the full compact Wilson fiber. Restriction to a small
coordinate neighborhood may remove that obstruction, but it removes
part of the actual integration domain and leaves its relative
partition contribution to be proved. The theorem therefore cannot
by itself close C07 or C12 here.

## 3. Sjostrand's complete asymptotics theorem

Primary source: J. Sjostrand, *Complete asymptotics for correlations
of Laplace integrals in the semi-classical limit*, Memoires de la
Societe Mathematique de France 83 (2000),
[primary full text](https://www.numdam.org/item/10.24033/msmf.396.pdf).

In Chapter 2, assumptions H2--H4 require the gradient to vanish at
zero, a strictly positive Hessian there, and a representation of the
gradient as `A(x)x` with a uniformly bounded inverse for `A(x)`.
The text explicitly states that these hypotheses make zero the only
critical point. The introductory lattice formulation also imposes
averaged convexity/diagonal-dominance assumptions (0.20)--(0.21).

The compact Wilson stationary configuration above violates the
unique-critical-point conclusion. Moreover the principal group chart
has a boundary and a vanishing Haar density there, whereas this
theorem is formulated on full real coordinate spaces. Neither the
chart boundary nor the additional compact saddle may be silently
discarded. The improved constrained Hessian lower bound is therefore
not enough to invoke this theorem.

## 4. Bach--Moller: extra extrema allowed, but weak coupling required

Primary source: V. Bach and J. S. Moller, *Correlation at Low
Temperature: I. Exponential Decay*, Journal of Functional Analysis
203 (2003), 93--148,
[author-submitted preprint record](https://web.ma.utexas.edu/mp_arc-bin/mpa?yn=02-215),
[DOI](https://doi.org/10.1016/S0022-1236(03)00046-6).
The April 22, 2002 preprint was downloaded from this primary archive
and its assumptions in Section I.2 were inspected.

Theorem I.1 assumes a real scalar-spin Hamiltonian of the form (I.7):
on-site functions plus a sufficiently small parameter multiplying
pair interactions. Hypothesis 1 permits additional on-site extrema
above the unique nondegenerate minimum, with uniform quantitative
derivative conditions. Hypothesis 2 controls the first and second
pair derivatives by the displayed on-site functions and an
exponentially summable matrix of weights. Smallness of the interaction
parameter is a separate hypothesis, independent of low temperature.

In the Wilson fiber, reducing `g` multiplies the entire plaquette
action by `g^(-2)`; it does not make its off-diagonal quadratic
couplings small relative to its diagonal part. The full compact
interaction is also a matrix-valued multi-link plaquette interaction,
with an additional fine Pfaffian. No change of variables meeting the
paper's product scalar-spin domain, pair structure and quantitative
smallness conditions has been proved. Gaussian whitening alone would
make the group integration domain nonproduct and the interactions
spatially nonlocal. This theorem remains a possible guide for a new
argument, not an applicable closure theorem under the current inputs.

## 5. The remaining normalized statement

The required estimate concerns the actual positive lifted compact
law. It must connect two spatially separated complete Schur/source
responses, with constants independent of volume. Equivalently, a
contour construction must bound a connected bad-region contribution
relative to the partition function with its own exterior field,
including the complete fine Pfaffian and source envelope.

The global energy/partition comparison presently gives the exponent

\[
 dR_W-\frac{k r^2}{648\pi^2g^2}
\]

for `k` specified bad links, with `d=720V_c`. A contour theorem must
replace the extensive first term by costs of the connected region
and its local boundary, then sum those regions with the required
source weights. The deterministic finite-support expansion in
[`connected_localization.md`](../gauge/connected_localization.md)
addresses the actual gauge dependence of fine inverses. It does not
perform this normalized gauge integration.

The exact central saddle, rather than a vague lack of global
convexity, identifies why the cited global-gradient theorems do not
supply this missing step. A small-field proof and a local relative
large-field bound must be combined; the present work has not yet
proved that combination.
