# Separate internal AI review: Wilson pressure for every mass above minus one

Human operator: Li Botao (李博滔). Reviewer: ChatGPT GPT-6 Astra Pro
`/root/gate_audit`. Author: ChatGPT GPT-6 Astra Pro
`/root/wilson_progress`. 12 December 2026, Asia/Shanghai.
Issue 270, Wilson–Majorana C18. Input main:
`46e4833947d6dbacaab3a176084274671ddeb27a`.

**Decision: accept the original signed pressure theorem at fixed
bare coupling and mass, including its seam estimate, convex
scalar-response consequences, and the stated spatial-volume error
on vanishing negative-mass families. C18 remains partial; no new credit.**

This is a distinct internal AI analytic review, not external human
refereeing or formal verification. The companion receipt binds the
reviewed proof, nine source inputs, checker and replay.

## 1. Canonical density and original lower bound

I checked equation (2) against the pinned canonical density and the
earlier magnetic-pressure comparison. There are `6 V_s` canonical
complex modes. The determinant times full exterior second
quantization has eigenvalues equal to products over unoccupied
eigenmodes; the lower bound is therefore
`min(1,m+1)^(6 V_s)`. This uses every occupation state.

The complete skew normal form of the mass-independent pairing matrix
has at most `3 V_s` pairs with coefficient at most three. The inverse
of its exponential has norm at most `exp(9 V_s)`. Congruence thus
gives exactly

\[
F_m^{\mathrm{can}}
\ge e^{-18V_s}\min(1,m+1)^{6V_s}1.
\]

The original Berezin factor is already in this density through
`F_kappa=(2 kappa)^(6 V_s) F_m^can`. The transfer comparison is made
on the complete physical gauge–Fock Hilbert space. The reference
transfer includes the pure-gauge invariant Hilbert space tensored
with the invariant empty Fock vector. The proof takes a lower bound
on its positive trace using that subspace; it does not replace the
physical theory by that subspace.

Individual eigenvalue min-max, followed by summation of their
positive integer powers, justifies the partition lower bound. It
does not assume that taking an arbitrary integer power preserves
positive operator order. The pure-gauge integral is bounded below
by `exp(-12 beta V)` because there are `6 V` original plaquettes.
For the upper bound the full Wilson operator has norm at most
`m+8`, giving the complete Majorana exponent `6 V`. The resulting
two-sided pressure bound is finite for every fixed `m>-1` and
`beta>=0`, uniformly in all four periods.

## 2. Axis change and rectangular pressure limit

The all-antiperiodic spin structure permits an ordinary thermal
transfer in each chosen axis. The other three seams enter its
spatial shifts as real unitary signs and leave the canonical
positivity domain `m>-1` unchanged. A proper spin rotation preserves
the complete charge form and has determinant one; moving a seam
also has Berezin determinant one on the twelve coordinates at each
site. The original path-integral normalization is consequently the
same in every axis.

With the other three periods fixed, the canonical transfer is
independent of the chosen length. No length-dependent normalization
is omitted from its eigenvalues. Its nonzero positive trace-class
spectrum gives

\[
\frac1{n'}\log\operatorname{Tr}\mathcal T^{n'}
\le\frac1n\log\operatorname{Tr}\mathcal T^n,
\qquad n'\ge n.
\]

The normalized-eigenvalue proof in the note applies to the complete
spectrum, including zero eigenvalues. The existing transfer
construction permits the stated rectangular periods at least three;
restricting to even periods leaves a cofinal set and the same
infimum. No cubic aspect ratio is used.

Coordinatewise monotonicity and the uniform lower bound suffice to
construct the spatial limit at fixed time and the joint limit of
all four periods. The argument with one rectangle near the infimum
proves convergence along every cofinal rectangular sequence. Taking
the three spatial infima followed by the time infimum is exactly
the infimum over all four lengths. This is a direct identification,
not an unproved exchange of limiting operations.

## 3. Return to the physical spin structure

The seam interpolation changes both orientations of each spatial
fermion hopping by the same real number in `[-1,1]`. Its shifts
remain contractions; the reversed hop remains the adjoint. Thus
the complete canonical charge identities and positive thermal
normalization hold throughout the interpolation.

The pinned two-row source metric is valid for these contractions.
It maps the entire coincident product before its norm is taken.
The combined forward/reverse action derivative has six singular
values one, so its bound is `12/(m+1)`. The factorization is solely
a full-matrix norm estimate. Only the complete gauge-invariant
bond is inserted in the physical trace; individual colored terms
are not assigned physical traces.

There are `N_t V_s/L_i` such bonds in direction `i`, and the seam
parameter travels a distance two. This yields exactly

\[
\frac{|\log Z_1-\log Z_4|}{V}
\le\frac{24}{m+1}\sum_{i=1}^3\frac1{L_i}.
\]

The denominator throughout is the same original thermal partition
at the interpolation parameter. No absolute-Pfaffian comparison or
negative-mass gauge-cut bound is introduced. Intersections of seams
do not affect the contraction or bond-count argument.

This surface estimate tends to zero whenever the three spatial
lengths diverge, including along joint time/space limits. It
therefore transfers both limits to the original physical spin
structure. On a cube the coefficient is `72/(m+1)`, and on the
entire interval `|m|<=1/2592` it is at most `186624/2591`.
Neither constant is a rate of convergence of the negative-mass
pressure itself or a comparison of normalized local source ratios.

## 4. Thermodynamic scalar response

The imported convexity theorem concerns the exact original thermal
partition in `tau=log(1+m)`. Its positive-coefficient transfer proof
and derivative bound `0<=partial_tau(log Z/V)<=6` apply to the
complete Fock space. The theorem's initially stated positive-coupling
case extends to zero coupling by finite-volume continuity, or
directly by the same positive semidefinite convolution argument.

Since the new pressure limits exist at every fixed mass, their
pointwise limits inherit convexity, monotonicity and Lipschitz
constant six. The one-sided derivatives and the bound on their
total jumps follow. At a differentiability point, the two finite
secants at `tau-h` and `tau+h` bound the exact finite-volume scalar
insertion. Taking the already proved limits at those three masses
and then decreasing `h` proves the displayed derivative convergence.
At a kink only the interval between one-sided derivatives is
justified, as the proof states.

The finite-grid Lipschitz argument proves uniform convergence on
compact mass intervals strictly inside `(-1,infinity)`. It permits
a convergent moving mass at fixed coupling. This compactness argument
alone supplies no uniform estimate when the bare coupling also runs
to infinity.

I separately checked the added equations (12)–(13). At each admitted
negative mass, the finite-volume and infinite-spatial-volume decreases
from mass zero both belong to the same interval
`[0,-6 log(1+m)]`. Their difference costs one interval length, not
twice that length. Combining this with the pinned zero-mass estimate
gives precisely

\[
|p_{N_t,L}(\beta,m)-p_{N_t}(\beta,m)|
\le \frac{72(1+\beta)}{L}-6\log(1+m).
\]

The imported zero-mass theorem is used only for even `N_t>=4`, as
the new statement requires. For `m=-b/beta`, `b>0`, `beta>b`,
integration of `(1-t)^{-1}` over `[0,b/beta]` gives
`-log(1-b/beta)<=b/(beta-b)`. Thus the displayed error is at most
`72(1+beta)/L+6b/(beta-b)`, uniformly in the admitted temporal
period. It vanishes for `beta` tending to infinity and `beta/L`
tending to zero, with no strict-subpole restriction on `b`.
This is convergence of a spatial finite-to-infinite difference;
it does not establish convergence of the running pressure density,
the temporal limit along that running family, or a physically
subtracted vacuum energy.

## 5. Executed verification and donor scope

I independently ran

```sh
python3 -I -B /workspace/scratch/807300edf870/wilson-next/check_wilson_signed_pressure_dec12.py --source-root /workspace/scratch/807300edf870/susy-lattice
```

Result: **337 exact assertions passed**, including all nine input
blob audits. The replay keeps full spin and color matrices, all 64
canonical occupation states in its normalization fixture, the
canonical factor, and complete antiperiodic free Fourier products
for odd and even periods. Those finite examples support the
algebraic normalization checks; they do not establish interacting
pressure existence by simulation.

I also inspected the pinned November `Runs.lean` declarations.
Its `Budget` requires a nonzero analytic extracted scalar, uniform
complex integrated-density bounds relative to it, and a common
lower budget. Its pressure selection theorem uses all those
hypotheses and a twenty-first power. The present real pressure
limit proves none of the missing analytic budget or common
selection hypotheses; the note correctly preserves that boundary.

## 6. Scientific acceptance

This extends the original interacting fixed-bare-parameter pressure
supplier from nonnegative mass to the entire interval `m>-1` and
provides a boundary-condition estimate uniform in time and coupling.
It reaches the possible critical-mass interval as a statement about
pressure, without constructing its critical tuning.

C18 still requires control of the prescribed accumulated scalar
and normalized retained physical sources in the same scale
induction. Neither pressure existence nor its compact-mass
continuity proves that cancellation, a running physical vacuum
energy, the critical source-radius margin, or full ordinary/current
source estimates. The note requests zero new credit, and this
review endorses that scope.
