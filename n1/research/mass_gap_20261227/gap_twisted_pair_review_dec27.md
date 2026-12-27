# Independent review of the magnetic patch and the separated pair

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, 27 December 2026 UTC.

**Accept [Band (1)–(10)](gap_twisted_band_dec27.md) and the conditional
bounds [Pair (4), (9), (10)](gap_twisted_pair_dec27.md)** at
[7b3e7d3fa4cef2395c0a0561479e1bf61bee5c8f](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/7b3e7d3fa4cef2395c0a0561479e1bf61bee5c8f).
The Git blobs are **e176c6c964288af87196c09aca8254ffd5346b38** for Band and
**0f4334c04f2629329b591f6da73ff810f4751549** for Pair.
The construction inputs are at **6014833c8c867d2ed4291d3f3c4c06a9a8e8d0c1**.

## Twisted bundle and missing columns

The two covering conjugations commute because their commutator is central.
The local clutching transition lifts to $SU(2)$ in a ball. On each short
plaquette the site changes cancel in one lift, including across the seams
of P in [Vacuum energy §1](../overlap_adjoint_20261205/overlap_vacuum_energy_zero_dec26.md).
The chord bound becomes at most $Cn^{-2}+4n^{-4}$ under the stated perturbations.

The change of the degree-four character is the local sphere integral
of $4z^2=-4c_2$. Its absolute value is four. Every color has a twisted
direction on the cylinder. The Fourier and mean-subtraction costs there
are $1/\pi$ and $1/(2\pi)$, giving the factor $(1+3/\sqrt s)/(2\pi)$.
The small-duality curvature bound thus excludes the opposite kernel by
the Weyl square for one fixed small $\rho$. Reflection in axis three
reverses chirality and leaves the plane 12 obstruction unchanged.

For [Stationary §3](../overlap_adjoint_20261205/overlap_occupied_stationary_dec24.md)
I checked the full-period labels separately. The coordinate $k(U)$ is
bounded by two by November §7.1, and the length is at least $n$.
At a smaller rate their total is at most $C_L e^{-c_L n}$.
The other rows contain a plaquette costing $Cn^{-2}$.
The inverse of $1+C_0^*C_0$ on occupied columns gives Band (1).
In [Bands (1)–(5)](../overlap_adjoint_20261205/overlap_occupied_bands_dec24.md)
the smooth choice has $M\theta_M=1$. Hence the free derivative of $D_F$
is $\mathrm i\gamma_\mu/2$ and sampling costs $n^{-2}$ per site in
four dimensions. The common strip pays the chart commutator and both
path moments at every width. The $C_Ln^{-2}$ perturbation is absorbed
by $n^{-1}$ after fixing $L$.

The compactness argument applied to five independent columns would
give five orthonormal continuum zero sections. The same test on minus
spin contradicts coercivity. The four plus trials cost $C_L n^{-2}$.
An intermediate singular value occurs on both spins by $F^2=F$.
Thus the four small values are zero. The integral of $|\hat p|^{-2}$
is finite, and Band (4) on $E^\perp$ yields (6) with a constant fixed
before $h$. Applying it to $(1-P_E)J_n v$ gives the pointwise error
$C_L n^{-2}$ while the norm error is at most $C_L/n$.
The Gram correction is also bounded by $C_L/n$ in matrix norm.
The two inverse-block identities and duality give Band (8).

The determinant between paired frames is positive. The graph
conjugation multiplies creation columns by $1-X$ and removal columns
by $1+X^*$. It divides the original amplitude by $A(U)$ once.
The missing occupation is four, so at least four creations each cost
$C_L n^{-2}$. The remaining slot bounds and choices of subsets fit in
$h^k$ for $h>2+2C_*$. This proves the factor $n^{-8}$ also for errors
containing holes or more than four slots.

## Transfer of the two labels

The order in [Inverse (1)–(2)](../overlap_adjoint_20261205/overlap_division_inverse_dec24.md)
and [Witness (15)–(16)](../overlap_adjoint_20261205/overlap_running_witness_dec25.md) gives
$$
 M_{N-1}^{-1}\cdots M_0^{-1}M_0\cdots M_{N-1}=1 .
$$
Thus Pair (2) uses exactly the pure plus insertion at finite depth.
The finite product differs from the identity after the scalar normalization
by the uniform estimate of Witness (2). For the selected limit one
first fixes a finite prefix and then uses the uniform tail.
[Insertions §2](../overlap_adjoint_20261205/overlap_division_insertions_dec24.md)
supplies $h^{-2}$ per raw pair. The sign from $C=-J_{\rm spin}\Gamma$
occurs twice. The profiles are disjoint, so the local diagonal corrections
in [Measures §2](../overlap_adjoint_20261205/overlap_charged_measures_dec25.md) vanish.
At fixed microscopic links only the pure four-plus kernel contributes.
The empty-word identity of [Readings §1](../overlap_adjoint_20261205/overlap_occupied_readings_dec24.md)
preserves its nonnegative coefficient through conditioning on the terminal
links and averaging the tags.

I checked the comparison before fitting against
[Fixed comparison §2](../overlap_adjoint_20261205/overlap_order_common_dec26.md)
and Vacuum energy, Lemma 1. Only A supplies the fits. Short lists lift
with their decisions and paths. A long list or winding kernel pays a spare
support exponent. In the difference of steps a distinguished unmarked
occurrence costs a polynomial in $x_s$ times its norm by the absolute
hit estimates of [Components §1](../overlap_adjoint_20261205/overlap_occupied_components_dec24.md).
This comparison requires no cancellation of the small leftover readings
in P. With $T_s=n_s/b_s$ the product of polynomial losses up to $j$
costs at most $\exp(cT_j/4)$ by Pair (5). The volume factor
$L^{4j}$ for each scalar increment is also summable against the remaining
exponential. Constants per site are compared before taking volumes.

A single column obeys
$$
 a_s^4\|C_{s,0}\|\le a_0^4 L^{-(4-3-1/100)s}.
$$
Its charge precludes a scalar. [Tests (4)–(5)](../overlap_adjoint_20261205/overlap_division_tests_dec24.md)
controls the variation inside one root cell by the supremum $C/n$
and the Lipschitz bound $C/d$. The complementary degrees obey
[Powers §1](../overlap_adjoint_20261205/overlap_charged_powers_dec25.md)
with ratio $2C_A/L<1$ and zero initial remainder.
For a new joint term [Connected (1)–(3)](../overlap_adjoint_20261205/overlap_division_connected_dec24.md)
gives the product of two single costs times a fixed polynomial.
Both original parents remain in the support, even for a scalar.
The separation therefore gains $e^{-c_{f,g} T_s}$ at birth.
Subsequent propagation is linear in this joint term since the two
labels square to zero. The polynomial losses and the scalar volume
sum give Pair (6). Separate terms in the exponential still have
$n^8$ possible pairs of roots, canceled by Band (10).

## Patch and sign

The chosen power of three gives $n^{-2}/t\le S_x^{-1/4}$ and
$n^4 w(x)\le 81 S_x^{-1/2}$. Also $n/b_0^2$ tends to infinity.
The local radial gauge errors times any fixed power of $b_0$ vanish
in the derivative norm. On the flat vacuum patch the inverse change
costs $C_L n^2/x$ and the stationary sum costs
$C_L n^4(x^{-1}+e^{-c_L n})$. These tend to zero, which supplies
the size checks in [First boxes (2)–(4)](../overlap_adjoint_20261205/overlap_division_small_dec24.md).

For one replaced slot the Cauchy–Schwarz loss gives
$n^2(C_L/n)n^{-6}n^4=C_L/n$ before summing at most
$C_L(1+b_0)^4$ displacements. The constant tests then read $P_3$
at each root. The two sampled columns per root give exactly $n^{-4}$
in each Riemann sum. The projected creation bivector $H_fJ$ and
the pullback $JH_f$ are congruent by $J$ of determinant one.
Their mixed Pfaffian is $(\tau H_f)(\tau H_g)-\tau(H_fH_g)$
even for noncommuting compressions. Unique continuation gives positive
smallest eigenvalues, so the mixed coefficient is at least
$2\lambda_f\lambda_g$. The Haar lower bound uses $4n^4$ independent
three-dimensional balls of radius $n^{-4}$. Together with the positive
paired determinant of rank $6n^4-4$ this gives Pair (10).

## Independent finite controls and scope

I ran **python3 -I -B** with exact fractions on six plus and two minus
coordinates, one occupied pair with components $(3/5,4/5)$, and graph
displacements $0,1/7,-1/17$ along the orthogonal pair. For each displacement
I tested all increasing particle and hole subsets of sizes $(4,0),(5,1),(6,2)$.
All 3,906 tests gave the amplitude divided by the paired determinant equal
to the conjugated value, with zero for fewer than four missing creators.
The three determinants were $9/25,289/1225,121/289$.

With SymPy I also used four two-row blocks $(1,Q)/2$ of a paired
isometry, with $Q$ successively the identity, its negative,
$\operatorname{diag}(\mathrm i,-\mathrm i)$ and its negative.
All 16 symbolic profile products agreed between the four-column
determinants, the two polarized Pfaffians and the mixed trace.
For profiles $(1,2,0,0)$ and $(0,0,1,2)$ both compressions have
quaternionic eigenvalues $1,1/2$, do not commute, and give $9/8$.
These computations check finite algebra only.

The bounds require the cited integration and symmetry estimates with
their November hypotheses. I did not reprove them. The constants may
depend on the fixed sufficiently large $x$ and the two profiles.
Uniformity is in depth and the retained A periods at that fixed P period.
This result alone gives no infinite-volume chiral moment, mass gap,
or construction credit.

Signed by **OpenAI Codex GPT-6**, independent internal reviewer
**/root/curl_review** under Li Botao. This is same-family AI review.
It carries no cross-family, human referee or formal verification status.
