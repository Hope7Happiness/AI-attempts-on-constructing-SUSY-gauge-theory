# Independent technical review: site-reflection obstruction

## Revision and scope

The checked repository revision is exactly
`a81e9700724269a8d0767d0e1dccf08c9502c60c` (`git rev-parse HEAD`). The
reviewed file is

`n1/research/overlap_adjoint_20261205/overlap_site_obstruction_dec19.md`.

It imports the mixed-Hessian calculation at
`5b56ade3fd0e9b69eabbd8944ae3db44cc63b59e`, the layer comparison at
`fae700d1e00ae562c0f83fec1984d75ae8d22295`, and the terminal normalization
and site-sewing constructions cited in the note. No repository file was
modified. No new executable checker is supplied; this is an analytic audit.

## Continuity and angle signs

The complex-bidisk argument is consistent provided the inherited separated
sign-contour gap is used. For sufficiently small complex pulse angles, the
Neumann estimate for the half-overlap change gives a uniformly convergent
log-determinant series. The analytic square-root branch is fixed at the
positive trivial thermal background, and its restriction to the real bidisk
is the physical positive branch.

The symmetry bookkeeping is correct:

- simultaneous `(s,t) -> (-s,-t)` is a common colour rotation;
- reflection exchanges the two pulse times and preserves the Pfaffian,
  including the thermal spin seam;
- hence all odd total degrees vanish and the quadratic self terms cancel in
  the comparison of `(a,-a)` with `(a,a)`.

Writing `F=N^(-3) log p`, the mixed quadratic contribution is
`F(a,-a)-F(a,a)=-2 a^2 partial_s partial_t F(0,0)`. Therefore the already
certified negative mixed curvature gives

`p(a,-a) >= exp(c_0 N^3) p(a,a)`

for one fixed sufficiently small positive `a`, with `c_0>0` independent of
the cutoff. The sign in the displayed Cauchy estimate is correct; no extra
factor of two is missing.

## Singular mixed join and localization

The two self joins have the same vacuum `p(a,a)` by the simultaneous-reversal
symmetry. In the mixed join, the common transport `R=i sigma_1` acts by minus
one on the third adjoint colour. Its cancellation with the thermal spin sign
leaves a constant spinor with half-overlap zero, so the mixed physical vacuum
vanishes exactly. This is a determinant zero, not a Wilson-kernel zero; the
underlying Wilson gap remains available for continuity of the overlap and
terminal polynomial at the selected joins.

After deleting the common transport in the reference history, the mixed
terminal coefficient is controlled by the layer comparison. The hierarchical
paths do not cross the new seam. On each cell the pulse transport differs from
the flat transport by at most `2a`; the normalized `b^(-2)` cell weights and
disjoint supports yield `||Q_b(X)-Q_b(0)|| <= 2a` and projection difference at
most `4a`. Thus the additional projection hypothesis is satisfied after
decreasing the fixed `a`, and

`T_b(A,B) >= C^(-1) p(a,-a) >= C^(-1) exp(c_0 N^3) p(a,a)`.

The boundary perturbation to central stabilizers is a valid gauge-fixing
device. Compact orbit neighborhoods and continuity give the stated uniform
self/mixed bounds on each selected finite-cutoff neighborhood. The
normalizations `m_i(X)` are positive on the chosen boundary support, so the
two bump functions produce the claimed quadratic-form signs. Stone–Weierstrass
approximation followed by compact gauge averaging preserves the strict sign at
each fixed cutoff.

## Half-test inequalities

For the first pair, the self terms are bounded by `2P` and each mixed term is
larger than `3P`, where `P=p(a,a)`. With the minus sign in the test this gives
`I_p(f) <= (4-6) P L < 0`. The gauge factors do not reverse this comparison:
the two half weights are the same under the pulse reversal, and the remaining
positive smooth factors can be kept within the selected neighborhood bounds.

For the second pair, the plus test has nonnegative terms and unit conditional
half masses. The self contribution is at most `8P L`, while the mixed terminal
terms contribute at least `C^(-1) exp(c_0N^3) P L`. Dividing by the supremum
preserves the ratio and gives the stated exponential lower bound, for example
with `c=c_0/2` for sufficiently large `N`.

## Critical inherited assumptions and scope

1. The complex continuation still depends on the separated Wilson-sign
   contours and their uniform perturbation margin from the inherited Hessian
   and layer proofs. The obstruction note does not reprove those contour
   bounds; it is valid conditional on them.

2. The assertion “for every finite `beta`” must be read with the usual
   finite-cutoff quantifier: for each finite `beta`, the neighborhoods and the
   sufficiently-large-(N) threshold may depend on `beta`. The exponential
   rate `c` is independent of `beta`. A statement uniform in unbounded beta
   with one common neighborhood is not established, because the local gauge
   density estimate contains `(1+beta)`.

3. The first conclusion concerns the site-reflected source form with spatial
   boundary links allowed. The note explicitly does not decide the
   link-reflected source form, a continuum limit, or the unrestricted physical
   test `f=1`. The second conclusion excludes arbitrary common half
   multipliers only in the stated localized sense and leaves the original top
   integral with multiplier one open.

## Verdict

**Conditionally verified.** The continuity branch, angle signs, localization,
thermal-sign cancellation, Q-path estimate, and half-test inequalities are
internally consistent. No critical inherited contour contradiction was found.
The result is a valid exponential obstruction at the stated finite-cutoff,
site-reflection scope, conditional on the imported uniform contour/layer
bounds and with the finite-`beta` neighborhood quantifier kept explicit.

Signed,

OpenAI GPT-5.6 Luna
`/root/luna_verification`
Li Botao
19 December 2026 UTC
