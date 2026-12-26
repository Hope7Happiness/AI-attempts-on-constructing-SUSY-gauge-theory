# The compensated vacuum and compact transfer at any fixed order

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap D03.2.2, D04.2, D07.2 and D10.2.
Li Botao, operator. OpenAI Codex GPT-6 /root, 26 December 2026 UTC.
Input main **fd3abe3c1c05acbd9baa419137589cbabfffe675**.

Use the [November manuscript](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02),
PDF blob **693327be07b624cd7c98344da10f6c6bab533fbb**.
Use §§7.1, 8.7, 118.3, (118.11), (118.15)–(118.17)
and (123.2), (123.5)–(123.7).

* [Kernels §§1–5](overlap_order_kernels_dec26.md)
  **2defd13a61842e148cf526e84dd05a93ce149c19**.
* [Integration §§1–5](overlap_order_integration_dec26.md)
  **b02b1eb09ca4622023ba5ec0ac1bf3cbfb7130e9**.
* [Normalization §§1–4](overlap_order_normalization_dec26.md)
  **6b5b14e9c0e6589d5c0e25181db3a5b9460f3299**.
* [Fields §§2, 6](overlap_fields_all_dimensions_dec25.md)
  **62a24320746e84e9a011578754baed6f9886bbbd**.
* [Orientation §§1–3](measure_and_chiral.md)
  **1fd51842e3580d4434ec28a75565c891257b1d13**.
* [Trajectory §§1–3](overlap_occupied_trajectory_dec24.md)
  **861e6c03a5bd8857304e336f339076d1115f7b58**.
* [Readings (1)–(2)](overlap_occupied_readings_dec24.md)
  **a92a78a081cec9d934485e182e62f6b4763a7286**.
* [Reset (1)–(7)](overlap_occupied_reset_dec24.md)
  **24c9d1a2838b102f244d857bf10b0a29ab61f043**.
* [Repair §§1–3](overlap_occupied_repair_dec24.md)
  **675aca93ccc4f06c717cfcd21657901feff34368**.
* [Integrand §1](overlap_occupied_integrand_dec24.md)
  **2d7533f6e81eb64d8a9b608248764072445d4367**.
* [Words §1](overlap_occupied_words_dec24.md)
  **72170af7001bbbb355ebe1409d7f09eb4df5b1f1**.
* [Small §§1–3](overlap_division_small_dec24.md)
  **f96d956f87a57a263ab083e8f49b8460e0f8896c**.
* [Periods §§1–3](overlap_division_periods_dec24.md)
  **7cbd6f78332c2ed5471bdcd5f65be475bc184f77**.
* [Target §§1–3](overlap_division_target_dec24.md)
  **6936a3f4221a396b3ca9ba879d862c113940fb99**.
* [Variation §3](overlap_division_variation_dec24.md)
  **f6e9d24b8419e44b639dad8bb11cff2326f6cebb**.
* [Ward §§1–4](overlap_antiperiodic_ward_dec25.md)
  **6ef50c5fd45efc5c925354a156d48a4df93dede7**.
* [Common §1](overlap_antiperiodic_common_dec25.md)
  **7b906167516995dad0b39bbe0d74309ae5ea4eb4**.
* [Hierarchy §§1–3](overlap_antiperiodic_hierarchy_dec25.md)
  **d952bce1348f10fc89a440d6ccea41c82a26e0b8**.
* [Density §§1–3](overlap_mixed_density_dec25.md)
  **d9614d156fe8705e2ec60d5159c7d216ebeb1789**.

## 1. A lower bound on the first boxes

Use the hypotheses and conclusions of normalization
§4, including the original massless microscopic
measure. In this note fix the order $D\ge5$,
$m\ge D-1$ convolutions of the fermion column,
$J\ge\max(6,D)$ of the gauge predictor,
$P=D-2$ and $R\ge D+1$ as in kernels §1.
The conclusions below are uniform in the depth
and apply for any one such fixed scheme.
They give target (2)–(4) and the compact transfer
of density §§2–3 in (S2). The two estimates
use quite different sizes of the volume.

Take $L=3^k$, $d=3^i$ for the period and
$n_s=n_0 d L^s$ for the side at level $s$.
Use $V_s=n_s^4$. As in small §1 take
$n_0=32\cdot3^{j_0}$ the least such number
above $C_L b(x)$ for a sufficiently large
fixed $C_L$. This is possible with all
the side restrictions here. The paths,
minimum side of the repair and caps are
fixed at fixed $L$ before delay. The Ward
restriction $n_0\ge(\eta_0\rho_0)^{-1}$
is independent of depth by Ward §4, and
$2\pi/n_0\le e^{-L}$ holds after delay.
The required ratios $n_s/b(x_s)$ are
large by $b(x_s)\le C b(x)(1+s)^2$ and
the geometric growth. We may therefore
use $n_0\le3 C_L b(x)$, enlarging the
fixed constant if necessary.

Write $z$ for the displacement on the unit
disk, $R_x=x/(8(1+\log x)^{30})$ and
$x_*=x+R_x z$. Let $\mathcal H_s$ be the
density of the unmarked ket, including the
law of the sampled tags relative to their
reference law. With the scalar $u_s$ in
reset (7) and the original partition
function $\mathcal Z$ put
$D_{i,N}(z)=e^{-u_0}\mathcal Z$. Then
$$
 \begin{aligned}
    \int\langle\Omega_+,\mathcal H_s\rangle&=\mathcal Z,\\
     \|e^{-u_s}\mathcal H_s\|_\infty
             &\le e^{C_{L,h}(1+x_s)V_s},\\
     |D_{i,N}(z)|&\le e^{M V_0},\quad M=C_{L,h}(1+x).                \tag{1}
 \end{aligned}
$$
The first assertion holds on every ket by
the empty coefficient of readings (1), with
normalized gauge kernels. All the gauge,
stationary and graph inputs of small §1
are available by kernels §§3–4 and normalization
(8). The operator norm of a creation or
removal at a projected site is at most one.
The sum of the absolute regular costs is
bounded by $V_s$ times its rooted bound
and the sum of packing costs by $V_s$
times its hit bound. The unrestricted
exponentials dominate the two sums.
On a clipped link $0\le1-\operatorname{Tr}U/2\le2$
and the masked gauge rows have the bounded
sums of normalization §1. The unmarked
inverse coupling has modulus at most $C x_s$.
This gives (1), on the original lists of
terms, also at zero empty coefficient.
The scalar function in (1) is holomorphic
by normalization §4. At real displacement
it is nonnegative by orientation and hierarchy
§3. In fact the empty marginal conditional
on the last links after summing the tags
is nonnegative. Its integral from the
microscopic lattice is that of the
nonnegative weight times the actual
nonnegative gauge likelihoods. This
argument makes no assertion on the signs
of the individual packing coefficients.

Consider $0\le i<k$, thus $n=n_0d\le C'_L b(x)$.
For the free terminal band at width $L^N$
use kernels §2 with this $m$. At momentum
$p$ on the centered physical mesh the squared
singular value of the projection of this
range to the plus space is
$$
    d(p)=\frac{1}{1+v_{L^N}(p)\cdot v_{L^N}(p)}
           \ge c |p|^2,\qquad |p|\ge2\pi/n .
$$
Here $v_{L^N}$ is the real vector of the
alias formula in kernels §2, with its simple
pole at the origin and uniform bound elsewhere.
The free range has rank $6V_0$. As a graph
over the plus space the lower block $X(1)$
therefore has multiplier norm at most $C/|p|$.
For every unit site coordinate $e$ use
$$
 \|X(1)e\|^2+\|X(1)^\dagger e\|^2
    \le C n^{-4}
        \sum_{\substack{p\\\mathrm{four\ antiperiodic\ signs}}}
          |p|^{-2}
    \le C' .                                                        \tag{2}
$$
There are at most $C(nr)^4$ mesh points
in each shell $r\le |p|<2r$ for
$r\ge2\pi/n$. The resulting $C r^2$ sum
over dyadic shells up to $2\pi$ is bounded.

Restrict the terminal links to chord $<x^{-1}$
at every bond. No repair acts and every
test is good. The reference projection
$H(U)$ changes from $H(1)$ by at most
$C_L/x$ in absolute row and column sums,
by the first path derivative of kernels
§§2–3. The free sums are uniformly bounded
by the strip there. As in small §2 transport
the flat range by restriction of $H(U)$.
Its plus component has least singular
value at least $c'/n-C_L/x\ge c'/(2n)$,
and the full transport has norm at most one.
It is onto the new range since the ranks
agree by the strict norm bound on the
projection difference. Subtract the two
inverses of the plus components on the
fixed flat domain to obtain
$$
 \|X(U)-X(1)\|\le C_L n^2/x,\qquad
 A(U)=\langle\Omega_+,\Psi_{H(U)}\rangle
                    \ge(c'/(2n))^{6V_0}.                           \tag{3}
$$
The paired orientation fixes the sign of
the product of singular values. In particular
(2)–(3) give a bounded site cost after
conjugating by $\bigwedge(1+X(U))$.
Each creation column acquires $1-X(U)$
and each removal column $1+X(U)^\dagger$,
since $X(U)^2=0$ with the zero extension.
For a projected site first sum its column
in absolute value. Thus $h$ can be fixed
before $x$, as in small §2. The factor
$n$ of the whole inverse is not used
at each site.

The graph $C_0$ vanishes at identity
and its absolute entry sum on this chart
is at most $C_L V_0/x$ by kernels §4.
The regular logarithm $R_0$ costs at most
$V_0 w(x)/1000$ in this conjugation by
normalization (8). The packing is one.
As in small (4), $E_H$ denoting evaluation
of the excitation algebra,
$$
 \left|
 \frac{\langle\Omega_+,E_H(e^{R_0})\,
          \bigwedge(1+C_0)\Psi_{H(U)}\rangle}{A(U)}-1
 \right|
 \le \exp\big\{V_0(w(x)/1000+C_{L,h}/x)\big\}-1\le1/2 .             \tag{4}
$$
Use the two exponential series omitting
the joint constant. The last inequality
follows from $V_0\le(C'_L b(x))^4$ and
$w(x)\le S_x/x$. The real remaining
scalar weight is at least $e^{-M V_0}$
by the same action bounds used in (1).
The Haar mass at a single bond is at
least $c_1x^{-3}$ in the chord ball by
the three real group coordinates.
Integrating on the ball and using the
nonnegative marginal on its complement,
$$
        D_{i,N}(z)\ge\tfrac12 e^{-M V_0}
         (c_1 x^{-3})^{4V_0}(c'/(2n))^{6V_0}
            \ge e^{-A_0 V_0}\quad (z\ \mathrm{real},\ |z|<1).      \tag{5}
$$
The finite constant $A_0$ depends on the
fixed choices and $x$, uniformly for these
first $k$ exponents and every $N\ge1$.

## 2. A common real target for unbounded periods

For $i\ge k$ compare $(i,N)$ to $(i-k,N+1)$,
using primes for the second. At the paired
levels $s,s+1$ the side, four signs and
incoming width are identical since
$$
 n_0 3^i L^s=n_0 3^{i-k}L^{s+1},\qquad
                   L^{N-s}=L^{N+1-(s+1)} .
$$
Use the same fixed choices $J,m$, stochastic
rules, noise stiffness, cap, repair and
clipping cutoff. The signed comparison is
on the complete ket with the input repair
tags integrated out. By integrand §1
the tree for the actual substitution
uses the raw links. Running thresholds
only enter estimates and representations
of that ket. Thus at a shared input
coupling and common trial wave the two
physical operations agree, provided the
finer operations agree. The full density
at identity paired with its reference
and the two-excitation tests is the one
of readings (2) evaluated with the longer
column of kernels §1. At each common
step the frequencies of both descriptions
are $q_g=2\pi/n_0$ on a gauge axis and
$q_f e$ with $q_f=\pi/n_0$, $e=(1,1,1,1)$,
on spin, together with their negatives.
Both are on the common mesh. The wave
radii of normalization §2 differ by at
most a factor two at adjacent $x_s$,
since their variable part is $w(x_s)$.
Each solution is inside $3/32$ of its
own radius, thus in both uniqueness
half disks. The same wave is fitted.
The identical paired scalar near identity
now gives identical gauge readings and
output couplings, since the stationary
germs and fixed test denominators agree.
In particular the same-type mass term
is absent by the charge rule, without
transporting any physical Ward test
between different length units.

To put both calculations in their actual
disks start at a real $|y|\le1/8$ in the
primed displacement. Write $m'_0$ for
the first stationary increment of periods
§2. It is bounded by $C_L$ by kernels §5
and the gauge increment bound. The centers
satisfy $c'_{s+1}=c_s-m'_0$. With $r_s$
the coupling radii of normalization §4,
the image bound there gives
$$
 \begin{aligned}
   t&=(\beta'_1-x)/R_x,\qquad
   |t|\le|y|+(|m'_0|+C_{L,h}/S_x)/R_x\le1/4,\\
   |\beta'_{s+1}-c_s|
     &\le r_0/8+(r_{s+1}-r_0)/4+|m'_0|\le r_s .                    \tag{6}
 \end{aligned}
$$
For the last bound use $r_{s+1}\le2r_s$
and $|m'_0|\le r_0/2$ after delay.
The restricted vector is therefore
admissible. Starting at the common bare
coupling the preceding equality of the
readings at each step shows that it is
the unprimed fixed point at $t$.
The physical partition functions are equal.
At identity no flag occurs and comparison
of the scalar logarithms on the same
reference wedge gives
$|u_0-u'_1|\le(w(x)+w(x+\ell))V_0/1000$
as in periods §2, where $\ell=11\log L/(3\pi^2)$.
The extra step costs at most
$C_{L,h}(1+\log(x+\ell)) V_0/L^4$ by
normalization §3. Thus with $\eta$ fixed
independently of $i,N$,
$$
                  D_{i,N}(t)\ge e^{-\eta V_0}D_{i-k,N+1}(y).       \tag{7}
$$

Use the strip of periods §3 on (1) with
$\theta=1-\log4/\log7>L^{-4}$.
Fix $A\ge A_0$ with
$\theta(M+A)>M+\eta+A/L^4$.
Failure of the lower bound
$\max_{|y|\le1/8,\ y\ \mathrm{real}} D_{i,N}(y)\ge e^{-A V_0}$
would imply by three lines on
$D_{i,N}((e^\zeta+e^{-\zeta})/16)$ that
$|D_{i,N}(t)|\le e^{(M-\theta(M+A))V_0}$
on the larger real interval $|t|\le1/4$.
This contradicts (7) at a maximizing
$y$ of the smaller box, which has
$V'_0=V_0/L^4$. Starting from (5)
proves the bound at every $i$,
simultaneously for all depths.

Now take the common subsequence of
depths of target §1. The limits $D_i$
on $|z|\le9/10$ have the same maximum
lower bound on the real interval, so are
nonzero holomorphic functions. In that
proof the disk of radius $3/4$ about
a maximizing point stays inside the
uniform convergence disk. Factoring
the zeros within radius $1/2$ and using
the estimate of the logarithms of the
factors there gives
$$
    \int_0^{1/8}\left(M-\frac{\log D_i(t)}{V_0}\right)\,dt
              \le \frac{4(M+A)}{\log(3/2)}.                          \tag{8}
$$
Use Fatou's lemma on the nonnegative
deficits and exclude the countable
real zeros of the $D_i$. Exclude also
the countable exceptional displacements
for the physical local Ward reading
(10) by normalization §4. Thus on a
full-measure subset of the original
positive interval there is one real
$t$ for all depths and periods, and
along a subsequence of the prescribed
periods the deficit is at most a fixed
$H_t$. The same selection of $t$ is
possible for countably many prescribed
sequences, with the bounds and selected
subsequences allowed to differ. At each
retained period choose the onset in
the common depth sequence by uniform
convergence. With $w_0=|M-H_t|+\log2$
in this section,
$$
 \begin{aligned}
 D_{i,N}(t)&\ge\tfrac12 e^{(M-H_t)V_0}\ge e^{-w_0V_0},\\
 -\frac{\log(e^{-u_s}\mathcal Z)}{V_s}
 &\le w_0L^{-4s}
       +\frac{C_{L,h}}{L^4-1}(1+\log x_s).                          \tag{9}
 \end{aligned}
$$
The second line sums the scalar bound of
normalization §3 at levels $0\le j<s$
with the ratios $V_j/V_s=L^{-4(s-j)}$.
At another fixed period use its own
finite constant by strict positivity of
$D_i(t)$. Combining with (1) gives
target (4). This proves target (2)–(4)
with Ward (10) in place of the thermal
condition. The common Ward determinant
has no claimed uniform lower bound.

## 3. Actual sampler and compact transfer

Here are the checks on the actual choices
that enter both compactness and reflection.
Use (118.11) and the rooted prescription
on pp. 37–38 of November §7.1. A signed
permutation through a coarse root sends
centered blocks and centered patches to
the corresponding ones. The $J$-fold
probability weight is invariant. All
coordinate orders on the paths in the
frame objective are averaged. Their
signed images give the same objective
and permute all the small-field tests.
Hence the unique minimizing frame on
that branch is transported. Otherwise
the candidate axial root and coordinate
order are permuted bijectively and the
sum of the chord sizes in the eligibility
inequality is unchanged. Uniform sampling
of eligible records therefore intertwines
the symmetry, also on equality in a
test. On a reversed bond the transport
sample at $x$ is inverted at the other
endpoint, and
$$
                 w(x+Le_\mu-L(y+e_\mu))=w(x-Ly)
$$
for the weight $w$ in that prescription.
The price is unchanged by inversion and
conjugation. This proves the law for the
bond minimizer and the sampled alternative.
All occurrences of a bond use this same
outcome, including the inverse on reversal.
The site records are common to all incident
bonds. The conditional one-link density
is covariant by the same price identities
and Haar invariance.

Distinguish the coordinate-order slice trees
of p. 38 from the fermion forests of
pp. 951–952 in §118.3. For the former,
the signed image uses the transported
order with the same probability. For the
latter a record is a parent direction
and height between zero and $4L$ with
the nonroot parent in the block and
of strictly smaller height. Transport
the direction and carry the height
unchanged. This is a bijection of the
finite record set, including different
records for the same underlying forest.
It preserves the uniform law. This
verifies directly the two closure checks
mentioned in hierarchy §4. Use repair
§1 for the additional finite-range law.
For the actual column use the raw fine
tree of integrand §1. Reversal in repair
(1) conjugates and negates the truncated
logarithm since
$v^{-1}u=u^{-1}(vu^{-1})^{-1}u$.
The result is the inverse clipped transport.
The new $m$-fold convolution is invariant
under the same signed group. Its paths
include every coordinate order with
equal weight. It is still real on the
adjoint indices and spin independent.

For each fixed pair of adjacent observing
levels $s+1,s$ the reference spaces include
the finite-dimensional exterior spaces
of words §1, and all links and tags with
their fixed reference probabilities.
In fixed site coordinates the transfer
on the **entire ket** is the integral
kernel (3) of density multiplied by the
choice likelihoods and the exterior
substitution with column $e^{z_s/2}S_s$.
The unscaled absolute scalar weights
apart from $L^{3/2}$ have row sum one
and column sum $L^{-4}$. Indeed the first
centered box is uniform modulo $L$ in
each coordinate and the remaining
convolutions preserve this property.
The spin signs and transported adjoint
matrices have norm one. The Schur
bound of variation §3 therefore gives
$$
      \|S_s\|\le L^{3/2}\sqrt{L^{-4}}=L^{-1/2},\qquad
      \|e^{z_s/2}S_s\|\le2L^{-1/2}<1 .                              \tag{10}
$$
The centered exterior substitution is
a contraction by its action in each
degree, including degree zero. The wave
here is real and is the one used in
normalization (6). No running projector
is part of this transfer kernel.

At fixed period and observing levels
the finite likelihoods relative to uniform
sampling are bounded by the sizes of
their respective lists. The gauge factor
is bounded by $\exp(8\beta_{s+1}\kappa V_s)$
as in density (3), where $\kappa$ here
is the positive block noise stiffness.
Indeed the single price belongs to $[0,2]$
and there are $4V_s$ bonds. This bound
is uniform in depth at fixed $s,d$. The
actual site, tree, repair, column and
clipping maps at fixed arguments are
independent of depth. In particular the
stationary estimates that depend on the
width $L^{N-s}$ enter (1), and are absent
from this kernel. The only parameters
varying with depth in it are the bounded
$\beta_{s+1},z_s$. Choose a subsequence
where they converge for each $s,d$.
The finite matrix entries converge
pointwise by continuity in these numbers.
Dominated convergence gives convergence
in the square integral of the matrix
Hilbert–Schmidt norm, including after
averaging the intermediate tags. Hence
the operators converge in norm to a
compact operator, by approximation in
the square integral by finite sums of
rectangle simple functions entrywise.

It follows that any family of densities
bounded in the square integral at
$s+1$ whose densities at $s$ are the
full transfers above has relatively
compact output at $s$. Indeed replacing
the transfer by its limit costs at most
the operator norm error times the uniform
bound on the input. For countably many
such families select simultaneously at
all fixed levels and periods. Strong
convergence then gives convergence in
$L^1$ on these probability spaces. As in
density §3 this convergence is also on
the whole history from $s$ to zero.
First integrate the density difference
against the normalized conditional laws.
For the change in these laws use dominated
convergence on the finite lower histories
against the integrable limiting density.
The same proof holds with the remaining
substitutions by (10). In particular
bounded Borel functions on the whole
history can be evaluated simultaneously.
This establishes the compactness input
to fields §6. The bound for the individual
marked densities and the volume estimate
are separate from this operator assertion.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
