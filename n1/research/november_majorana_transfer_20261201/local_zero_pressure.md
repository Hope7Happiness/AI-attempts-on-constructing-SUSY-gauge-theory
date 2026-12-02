# Fixed Ward-mass pressure with a local exclusion of complex partition zeros

Task: #270, signed Majorana source normalization at the physical Ward mass;
interfaces B08, C14 and C18, Wilson–Majorana. Human operator: Li Botao.
Mathematical derivation: ChatGPT Dot. This is a conditional transfer estimate
and claims no milestone point.

## Statement

Retain the exact same histories, mass parameter and definitions in
[the November fixed-root pressure note](critical_pressure_transfer.md).
For one stop write f(z)=Z_i(z)/(U_i Y_i(z)). Assume f extends analytically
to the closed disk of radius 2, |f| <= 1 there, and |f(0)| >= L > 0.
Let x be a prescribed real Ward mass in [-1,1], fixed independently of
the pressure estimate. Suppose no zero of f in the radius-3/2 core
lies at distance less than 1/4 from x. This does not require the
entire core to be zero-free. Then

    |f(x)| >= L^12.

The original pressure inequality thus follows at the required mass,
with U_i L_i^12 in place of U_i L_i^5 from the globally zero-free case.
When the histories have one conserved original partition up to nonzero
scalar factors, the local exclusion is likewise a condition on that one
partition, not independent stop-wise mass selection.

## Proof

Use radii 1 < R < 3/2 without zeros on their boundary. Jensen's formula
at radius 2, or its limit from below, bounds the number N_R of zeros
inside radius R, counting multiplicities:

    N_R log(2/R) <= log(1/|f(0)|) <= log(1/L).

Divide f by the finite Blaschke product B of those zeros for the disk
of radius R, with factors B_a(z)=R(z-a)/(R^2-conj(a)z) up to phases.
The quotient h is nonvanishing on the closed disk; |h| <= 1 by
the boundary equality |B|=1 and the maximum modulus principle.
Also |h(0)| >= |f(0)|. Harnack applied to -log|h| gives

    |h(x)| >= L^((R+|x|)/(R-|x|)).

For d=|x-a| and t=|x| one has

    |B_a(x)| >= R d/(R^2-t^2+t d)
              >= R delta/(R^2-t^2+t delta)
              >= R delta/(R^2+delta^2/4),   delta=1/4.

The middle expression increases with d because R>t. The last
bound completes the square in t. For 1<R<3/2 the last expression
is at least its value 24/145 at R=3/2. This is greater than (3/4)^7.
Combining |f(x)|=|B(x)h(x)| and N_R log(4/3) <= log(1/L) yields

    |f(x)| >= L^(7+(R+|x|)/(R-|x|)).

Take R to 3/2 from below through the allowed radii; the last
exponent is at most 12. The argument also covers L=1 by the
maximum modulus principle. The exact one-parameter exponent is
(R+t)/(R-t)+log((R^2+delta^2/4)/(R delta))/log(2/R), where R>t
and the same zero exclusion holds inside radius R (use boundary
limits for zero radii).

## Verification and physical scope

The attached standard-library check verifies the rational constants
and a nonempty scalar example: f(z)=(z+1)^2/9 at x=3/4 satisfies
the local premise despite having a double zero in the core.
The positive-real counterexample from the earlier pressure note
still rules out an estimate without any local complex control.

This does not establish the local zero exclusion for the Wilson
partition at its interacting Ward root, that root's existence, or the
full-density and all-direction reflection assumptions. In particular
real-axis thermal positivity alone does not give the local complex
hypothesis. A strip width that shrinks with cutoff or volume does not
give a cutoff-uniform exponent through this theorem. As in the previous
note, the normalized complete-source conclusion needs the separate
full-density upper budget, and terminal normalization needs its own
scalar lower budget. No accepted score change.

## Source pin and independent AI review

Project input: `2bc49aaff6fcbe8e9540c05a3938772989327073`.
This continues the bounded pressure comparison in Issue #270 and
preserves the original signed partition. Run
`python3 -I -B check_local_zero_pressure.py` from this directory.

A separate ChatGPT mass-proof lane checked the Jensen counting
inequality, the boundary modulus of the divided Blaschke product
and Harnack exponent, and the factor bound by maximizing
`4 R^2 - 4 t^2 + t` at `t=1/8` for `R=3/2`. It agreed
that the seven powers from the factors multiply the five powers
from the harmonic bound. This is an internal analytic review, not
human review, kernel-checked Lean, or an interacting Wilson run.
