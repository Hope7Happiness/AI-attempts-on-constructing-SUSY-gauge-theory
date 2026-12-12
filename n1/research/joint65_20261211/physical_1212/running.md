# The same collision prescription at logarithmic bare coupling

Li Botao (李博滔), operator. GPT-6 /root, internal AI author. Issues #270,
#16 and #305. Input b269cb361075db617fe1ebf15dbb9d66de2fc45b with the
pair result merged in 90585da1b32bb7880faf5bd5d03f0cbdc0f5133a.
The observation length here is much smaller than the full period.
This result is independent of the extremely weak joint choice. In
particular none of its fixed-box thresholds is used here.

## 1. Unmodified Wilson sources

Use the full signed Wilson law of
[the uncapped estimate (1)–(4)](../../november_majorana_transfer_20261201/wilson_uncapped_current_products_dec12.md).
Thus $b\log N\le\beta\le B\log N$, $-c/\beta\le m\le1/2592$ with the
same sufficiently small $c$, $m\to0$,
$T=\min(\beta,1/|m|)$ and $R=\lfloor\exp\sqrt{\log T}\rfloor$,
where the second entry of the minimum is infinite at zero mass.
Use $R$ lattice steps as the observation unit and the input thermal
seam. All compact supports can be placed away from it since $R/N\to0$.
The two-current result in [#448](../../november_majorana_transfer_20261201/wilson_two_current_contact_dec12.md)
uses a conserved pair scheme. Here the **entire list** uses a different
specified contact scheme, [the common Laurent moments](currents/extension.md).
The [vacuum pair derivative](currents/pair.md) is retained. At separated
points both prescriptions agree. Their difference for the pair is
supported at zero with at most three derivatives by degree seven.
The conserved pair is not used as a lower subtraction inside a graph
in the present prescription.

Take all the vertices in [products §1](products.md) with $n$ replaced
by $R$. Use the infinite-volume **massless** Wilson lattice covariance,
including the Wilson term, at spacing $R^{-1}$ for every subtraction.
This is exactly the free comparison of the uncapped estimate, for
all masses in the stated regime. Keep the original mass in the
interacting integral. For any compact list with $s$ curvature slots
and total dimension $P$, the difference between the entire renormalized
reading and the renormalized free lattice reading is bounded by
\[
 C \|f\|_\infty(1+\log R)^b R^P
       (R^{s+2}T^{-1/128}+R^{-A}) ,                              \tag{1}
\]
where here the exponent on the logarithm can be chosen from the finite
graphs of products §4 and $A>0$ can be any fixed power. This use of
a logarithm exponent is independent of the lower bound on $\beta$.
Indeed expand every covariant difference into shifted slots and stems.
Each term now has at most $s$ full clovers, a fixed finite number of
extra path matrices, and paths of length at most a fixed multiple of
$R$. For large $T$ that multiple times $R$ is less than $T^{1/256}$.
The last paragraph of §4 of the uncapped estimate includes these
extra matrices also for arbitrary uncapped degrees. It applies even
to a pure holonomy remaining after the deletion of all slots. A
density for deleted pairs costs at most their total dimension in
powers of $R$ by (6) of the products proof. Each retained jet costs
its own dimension and the total quadrature weights stay bounded
on the compact. Taking the finite sum proves (1). This retains the
actual signed denominator and all bad-tile cofactors of the input.

For any requested $k>0$, take $A>P+k+1$. The logarithm of the first
term of the bound multiplied by $R^k$, excluding the fixed constant,
is at most
\[
 (P+k+s+2)\sqrt{\log T}
   + b\log(1+\sqrt{\log T})-(\log T)/128 ,
\]
which tends to minus infinity. Thus the comparison error vanishes
faster than every inverse power of $R$. The free lattice proof needs
only (2) and the elementary Fourier bound of products §4, with no
box images or constant curvature. It yields the same distributional
limit as the joint sequence, on every compact test with bound (1)
of products §1. This controls nested collisions of arbitrarily
many original currents with composite spectators at the running
ultraviolet observation length. The limit has the contact equations
of [the Ward calculation](currents/ward.md) and the singlet realization
of [the reconstruction](reconstruction.md). Equation (1) does not
bound the individual action variations at that coupling, which are
different marked kernels.

## 2. A massless overlap statement and its exact restriction

Take the original overlap law at $m=0$, $N=32\cdot3^j$ and
$\beta=4\log N/K_0$. Use precisely the row
$[1-(1-D^\dagger D)^\ell]\lambda$ from
[the mixed limit §§1–2](../graded_1212/tangent.md). We can keep
**up to three** ordinary unfiltered gluinos of the same Weyl
chirality across the list, with arbitrary spin indices on every
filtered row. At most two clovers need no radial cap and all
additional clovers are capped before taking the inner limit.
The action, Pfaffian and its normalization have no filter or cap.

For two unfiltered ends of this chirality the spin covariance is
the compression of $C$: $D^{-1}+D^{-\dagger}=2$ on invertible
configurations, and $D^{-\dagger}=\mathrm{chir}\,D^{-1}\mathrm{chir}$.
Transport acts only on color. The other pairs have exactly the
polynomial covariances of tangent §2 with norm bounded by $\ell$.
On singular admitted configurations both chiral kernel dimensions
are even and their difference is divisible by four in the unfluxed
problem, by [the original index input](../../overlap_adjoint_20261205/physical_valence_rows.md).
Every nonempty kernel thus has dimension at least four. All filtered
rows vanish on it and three other rows cannot saturate it. The
original full coefficient is zero there. One may use the bounded
Wick polynomial under the original vacuum law also for these
additional rows. Without the same-chirality restriction even two
unfiltered rows would require a new off-diagonal estimate.

Use the ordered limits of the mixed proof. For fixed integer $R$,
finite stencils, caps and $\ell$, take $N\to\infty$ first. At this
stage every sum and deletion is finite. The preceding compression
and the mixed proof give the identity-link covariances together
with Gaussian curls. Every extra path in a deletion has bounded
entries and tends to identity in the same frames, by the fixed
closed loop law. The uncapped pair is uniformly integrable by
the single-loop second moments. Next remove the caps and let
$\ell\to\infty$. The cap removal uses Gaussian moments, and the
filter removal in the comparison uses domination by the integrable
free symbol $1+C/|k|$ before taking the finitely many products.
Every term left by a deletion has a subset of the original rows.
Thus the same restriction suffices for all counterterms. Use the
infinite massless **unfiltered** lattice comparison for the moments
in (5) of the products proof. Taking $R\to\infty$ now gives the
same extension at arbitrary collisions. The free nonlocal
comparisons disappear from the limiting kernels. The initial test
rows at finite $\ell$ need not be local in positive Euclidean time.

One can also take a single simultaneous sequence without assuming
a rate at the inner limits. For integer $R$ take sites and paths in
a ball of radius $R^2$ lattice steps, lengths and number of factors
at most $R^2$ and $R$ respectively, and all coordinate contractions
in the stated class. This is a finite list. Choose caps and filter
order at least $R$ so every identity-link reading after the inner
limit differs from its final lattice comparison by less than
$e^{-R^2}/2$. Then choose an increasing threshold in $j$ so all
original readings at these caps and filter order differ from their
inner limits by less than $e^{-R^2}/2$ for all later $j$, with
$N\ge R^3$. Take the last threshold attained as the value of $R$.
The fixed degree costs $C R^P(1+\log R)^b$ multiplying this error
go to zero, so the extension and all test bounds pass at once.
A single unfiltered gluino of unrestricted spin is allowed as in
tangent §1. For unrestricted reflected products one can use all
filtered slots on the running sequence, or all **unmodified**
slots in the joint theorem. The log-coupling estimate does not
control the discarded rows and tails of the unrestricted problem.

Both observations probe a free ultraviolet hierarchy. In particular
this is not a passage to a nonzero physical fraction of $N$, and
neither matching limit supplies the D05 witness.
