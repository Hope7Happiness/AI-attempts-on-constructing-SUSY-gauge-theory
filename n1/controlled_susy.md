# Constructing SUSY with a certified nonzero error

The current goal permits finite-range kernels and approximate stationary
solutions. The approximation must come with a bound for its actual Ward
defect, including the terms it leaves uncancelled. This note records what
is now computable, the construction to which each bound applies, and the
remaining estimates needed for a quantum continuum theory.

All physical fields, Clifford matrices, color pairings and Gaussian
precisions retain their existing conventions. Coefficient norms are
auxiliary estimates; they do not change the action normalization.

## 1. Results and their domains

| Construction | Certified result | Additional input still needed |
|---|---|---|
| The completed fourth-degree filtered action | Finite-range truncation has explicit Ward bounds per lattice volume; positive finite formulas evaluate exponential tails in dimensions 4, 8 and 12. | Numerical envelopes for a selected global kernel; the Cartan existence proof alone does not supply them. |
| An explicit finite Wilson current contact | The full link functional is exactly gauge invariant. Its quartic term and variation under the displayed finite plaquette charge have finite, completely enumerated tensors. | The other vertices and transformations of a complete finite-range candidate, combined before measuring its full defect. |
| The joint stationary block | Any differentiable approximate lift satisfies the exact action residual identity. The BV extension retains antifield dependence and all unblocked ghost pairs. | Full spatial residual and response bounds for a nonconstant implementation. |
| The actual constant SU(2) joint-block sector | One Picard step has an explicit polynomial error bound for every field in the stated norm ball, with no unknown localization constant. | Control outside that field region and of nonconstant modes. |
| Normalized quantum expectations | The exact Ward identity and a sufficient uniform insertion criterion include measure and boundary contributions. | Those insertion and boundary bounds along a specified continuum trajectory, and existence of the limiting correlations. |

These rows concern different approximations. Their numerical constants
cannot be added as if they described one common action.

## 2. The error of solving the stationary equation approximately

The existing joint block uses fine fields $\phi$, coarse fields $v$,
the fixed averaging operator $B$, and the Gaussian $G(v-B\phi)$.
For a chosen approximate lift $\widetilde\phi(v)$, its Euler residual is
$$
e=S'(\widetilde\phi)-B^TG'(v-B\widetilde\phi).
$$
The associated action and transformation obey the exact identity
$$
\begin{aligned}
\widetilde S(v)
 &=S(\widetilde\phi(v))+G(v-B\widetilde\phi(v)),\\
\widetilde\delta v&=B\,\delta\phi(\widetilde\phi),\\
\widetilde\delta\widetilde S
 &=\left.\delta S\right|_{\widetilde\phi}
   +\left\langle e,\,
      (\mathrm d\widetilde\phi)B\,\delta\phi-\delta\phi\right\rangle .
\end{aligned}
$$
Thus the approximation can be certified from its own residual and
tangent response, without evaluating an unknown exact coarse charge.
If the fine regulator itself breaks the symmetry, its first term remains.
The proof and the fully graded BV extension are in
[stationary_residual_control.md](stationary_residual_control.md).

In the existing constant physical sector, write the coarse fields as
$A,\chi$, and use the existing Yang--Mills force $E_g$, current $j$
and Dirac coupling $d(A)$. A single explicit step is
$$
\widetilde A=A-\frac{E_g(A)+j(\chi)}6,\qquad
\widetilde\psi=\chi-\frac12d(A)\chi .
$$
The coefficients 6 and 2 are the original block precisions. Summing the
absolute exterior coefficients over direction, color and spin components, as applicable, the
proof gives, for every constant field with both field norms at most
$1/20$,
$$
\frac{g^2\|\widetilde\delta\widetilde S\|}
 {|\Lambda|\,\|\xi\|}
\le
\frac{9567754578902252201}
 {15288238080000000000000000}
<\frac1{10^6}.
$$
Here $\xi$ is the existing odd SUSY parameter, and $|\Lambda|$ is
the number of sites. The norm is a coefficient norm, not a probability
distribution for fermions. The bound covers every finite Grassmann
algebra; the code's nonzero sample tests are separate exact evaluations.
The small-field hypothesis is essential and is not a continuum-scaling
statement.

The BV identity has terms both linear and quadratic in the residual.
Its exact non-Abelian replay includes a lift depending on antifields and
unblocked ghosts. Omitting either the quadratic term or the retained
ghost contribution gives a nonzero discrepancy.

## 3. Spatial range and field order are independent tolerances

The completed filtered construction cancels the quadratic, cubic and
quartic Ward tensors exactly before spatial truncation.
[finite_range_error_bounds.md](finite_range_error_bounds.md) defines
weighted coefficient norms using the largest pairwise distance of a
vertex's sites. This choice survives a change of anchor when a field
variation is inserted.

Deleting vertices of diameter greater than an integer $R$ gives an
explicit exponential bound for the first three Ward tensors, uniform in
the periodic lattice volume. The calculation also retains
$$
\delta_1 S_4+\delta_2 S_3,\qquad \delta_2 S_4.
$$
They have field degrees five and six. Increasing the spatial radius
does not cancel them. A full polynomial error tolerance must include
their displayed coefficient bounds.

For a candidate specified by finite coefficient arrays, there is a
second practical certificate: compute all Ward insertions, combine
their ordered Grassmann coefficients and take the absolute coefficient
sum. This produces a volume-uniform bound without comparison to an
unspecified Cartan-selected kernel.

The concrete [finite contact](finite_range_contact.md) exercises this
method in the actual four-dimensional SU(2) spin/color algebra. It has
822 quartic monomials and 60,192 quartic Ward-increment coefficients. Its
Wilson transports preserve gauge invariance exactly. Its increment is
computed under the displayed finite plaquette charge, which is not
identified with the filtered construction's original free charge.
It retains the existing four-gluino matching second derivative $40/3$
times the original color factor. These facts certify one interaction,
not the full finite-range theory.

## 4. From a classical certificate to a quantum Ward bound

The full action variation alone is insufficient. With the existing
finite-dimensional Haar--Berezin integral,
[quantum_ward_control.md](quantum_ward_control.md) derives
$$
\langle\delta O\rangle
=\langle O(\delta S-\mathcal J_\delta)\rangle
 +\frac{\mathcal B(O)}{Z}.
$$
Here $\mathcal J_\delta$ is the measure divergence and
$\mathcal B(O)$ the outward integration-domain flux. The latter needs
attention on an admissibility domain. The note states the sufficient
bound after Berezin integration, so it does not mistake a Grassmann
coefficient norm for a probability norm.

A completely evaluated Gaussian diagnostic has a breaking coefficient
$m^3$, normalization satisfying
$$
\pi\le Z^2=\frac{2\pi}{1+m}\le2\pi
\quad(0<m\le1),
$$
but a Ward expectation
$$
-\frac{\xi}{1+m}\longrightarrow-\xi .
$$
This does not prove amplification in SYM. It proves that positive
normalization and a small bare coefficient cannot replace a bound on
the normalized inserted correlation.

## 5. The implementation target

A nonconstant implementation should report the approximation it actually
uses, its full Euler or Ward residual, the tangent-response bound, and
the fields or observables on which the estimate holds. A Fourier solver
must bound omitted modes as well as the projected equation: nonlinear
products and block tails can contribute outside the retained modes.
For a BV certificate the coarse list includes every retained canonical
ghost pair, with an explicitly justified volume weighting.

The immediate classical extension is to obtain those full spatial
residual and response bounds. The quantum bottleneck is to bound their
normalized insertions, the Jacobian and the boundary term along a
specified continuum trajectory. Neither is supplied by shrinking the
constant-field test ball.

The five new exact replay programs are integrated in
[verify.py](../verify.py). Their source hashes, output and limitations are
recorded in the [verification receipt](interacting_certificate.json).
