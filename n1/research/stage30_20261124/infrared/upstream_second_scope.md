# Scope review of upstream revision 58662c2

**24 November 2026.** Reviewed upstream revision
`58662c2ce8138f5fac997b37a116c6de782aa406`, in particular
[`local_pontryagin_charge.md`](../../../local_pontryagin_charge.md),
Sections 1–7, and the new Section 6 of
[`localized_site_mass_pair.md`](../../../localized_site_mass_pair.md).
The supplied eight-file snapshot has a blob manifest; the two
reviewed text blobs are respectively
`084540f16de5b46f106857602d7459b160f8f70e` and
`b47b555259cda64d45d2aa5f69be1b60352b52d9`.

This is a narrow assessment of the new statements against the fixed
milestones. It does not independently reprove every geometric input
to the upstream reconstruction. The conclusions concern the original
native periodic massless law and its actual unshifted curvature.
They are not Wilson–Majorana theorems and supply no Wilson score.

## 1. What the local-charge result adds

For a specified cube of side \(L\) cells the upstream result is

\[
\mathbb E_{\mu_N}|q_\Omega|^2\le C_KL^7,
\qquad
\mu_N\{|q_\Omega|\ge Q\}
\le\min\{1,e^{C_KN^4-cQ^2/L^3}\},
\quad Q\ge CL^3.
\]

Its fieldwise input is a localized logarithmic spectral budget:

\[
[|q_\Omega|-C_0L^3]_+^2
\le CL^3\operatorname{Tr}
 [\mathbf1_\Omega\log(2/|D|)].
\]

The global exponential moment and translation invariance then give
the stated expectation and tail. The same budget adds over arbitrary
disjoint cubes, including cubes selected after the field is observed.
The ball argument and the comparison between the full site axial
density and reconstructed curvature extend the charge control to
prescribed balls and general unions of cells.

For a fixed physical region, the raw total curvature energy has the
two-sided bounds

\[
cN^4g^2\le\|F\|_{L^2(\Omega)}^2\le CN^4g^2,
\qquad g^2=K/\log N,
\]

outside the stated exponentially unlikely events. Its two Hodge
fractions obey

\[
\left|\frac{\|F^\pm\|_{L^2(\Omega)}^2}
{\|F\|_{L^2(\Omega)}^2}-\frac12\right|
\le C\frac{\log N}{\sqrt N}.
\]

The scaling follows directly from a charge bound of size
\(N^{7/2}\) divided by an energy lower bound of size
\(N^4/\log N\). It is a bound on relative imbalance of two
diverging raw energies. It does not prove a finite limit for a
renormalized curvature composite or for the local charge distribution.
In particular, \(\mathbb E|q_\Omega|^2\le CN^7\) at fixed
physical size is not a cutoff-independent charge-moment estimate.

The local site-index comparison has an explicit surface error. The
max-flow construction represents the site-density difference as a
bounded bond divergence. Its stated gauge-invariant,
translation-covariant choice depends globally on the gauge field.
Neither locality in gauge variables nor local response bounds are
proved for that current. A uniform bond bound alone does not give a
vanishing smooth physical smear: summing a first difference of a
fixed smooth test over \(O(N^4)\) edges gives a bound of size
\(O(N^3)\), before any source or coupling factors.

These statements keep all original fields. The auxiliary Dirichlet
sections and local matrix restrictions are estimates on the original
operator, not an altered physical source integral.

## 2. What the neutral-pair construction proves

The new packet set \(\mathcal U_N\), inside a specified physical
ball, contains one compactly supported trial spinor of each chirality
with physical residual at most \(e^{-\sigma N}/\ell\). Its
signed charge in the inset cube is bounded by

\[
|q_\Omega|\le Cm^3(e^{-\sigma N}/N)^2,
\qquad m=\lfloor\rho N\rfloor.
\]

Thus a charge-imbalance estimate does not exclude the paired event.
The separate curvature thresholds from the earlier Dirichlet
inequality are necessary conditions for such a pair. The new
local-energy theorem makes both thresholds typical in the prescribed
physical ball, so those thresholds alone do not give a useful
upper bound on the paired-mode probability.

The exact large-deviation coefficient for the constructed set is
consistent with its retained gauge volume. The cube has

\[
4(m-1)m^3\text{ internal links},\qquad
k=3m^4-4m^3+1\text{ free internal links}.
\]

Each free link contributes three real directions. With
\(\delta=c_0e^{-\sigma N}/N\), the upper and lower probability
bounds give

\[
\log\mu_N(\mathcal U_N)=3k\log(\delta/g)+O_K(N^4).
\]

Substituting the declared coupling yields

\[
\begin{aligned}
\log\mu_N(\mathcal U_N)
={}&-9\rho^4\sigma N^5
    -9\rho^4N^4\log N\\
 &+\tfrac92\rho^4N^4\log\log N+O_{K,\rho,\sigma}(N^4).
\end{aligned}
\]

The coefficient nine is the free-link count times the three
fundamental gauge directions. The floor in \(m\), the frame and
interpolation nets, and the seed factor cost only terms already
within the displayed remainder. This is an asymptotic equality for
the specifically constructed set, and a lower bound for the
unrestricted event admitting such a pair. It supplies no upper bound
for that unrestricted event. Most paired configurations need not be
close to either selected Abelian packet.

In particular, the calculation does not determine whether the full
paired-mode event has small, order-one, or otherwise varying
probability along the physical trajectory. A very small probability
for one subset cannot settle that question. It also does not determine
the source profiles or the complete Pfaffian-minor weight on its
complement.

## 3. Fixed-milestone consequences

| Milestone | New usable information | Estimate still missing | Completion credit |
|---|---|---|---:|
| C14 | Local charge imbalance controls many small modes; a neutral pair is realized inside the original massless gauge law with a calculated packet probability | The full physically normalized low-energy source envelope, including neutral pairs and all saturated coefficients; the cutoff-uniform positive probe ratio and its endpoint control remain unbounded | 0 |
| D01 | More information about actual native gauge configurations and localization mechanisms | Convergence of the complete renormalized two-point family at fixed physical separation, with its retained low-energy contribution and contact prescription | 0 |
| D05 | A concrete nonempty paired-mode set and raw local curvature estimates | A renormalized continuum observable whose value is shown to differ from its complete relevant Gaussian prediction | 0 |
| E07 | An exact bounded divergence compares two raw axial densities; local curvature and charge estimates can enter later decompositions | The actual source-weighted current defect, with its physical support sums, coupling factors, differentiated minors and a vanishing bound or proved signed cancellation | 0 |
| B08 | The original finite-cutoff axial and local index structure is better resolved | A gauge-invariant interacting soft-mass condition and proof of the required renormalized mass trajectory, including the full local output | 0 |
| C11–C12 | Further whole-law information about selected field events | The complete connected local source activity norm and the actual conditional complement estimate, uniform in volume and scale | 0 |

No new fraction of a milestone is awarded. Earlier complete native
finite index and axial-law gates are strengthened, without counting
the same gate again.

## 4. The concrete remaining infrared test

The complete-source reduction in
[`full_source_mass_envelope.md`](full_source_mass_envelope.md)
still asks, for the declared physically normalized source rows, for

\[
\sup_{N\in3\mathbb N}\frac{Z_{F_N}(t)}{Z_{0,N}}<\infty
\quad\text{at a fixed }t>0,
\]

together with the endpoint uniform integrability or convergence
needed by the actual observables. The probe keeps the original
untwisted normalization, all source degrees and all saturated kernels.
The rank-four reduction in
[`mass_probe_endpoint_attempt.md`](mass_probe_endpoint_attempt.md)
shows that even its first nonconstant coefficient can move the
normalized source zeros toward the origin. The new charge and packet
probabilities do not bound that coefficient.

A useful next theorem would bound the unrestricted, source-weighted
paired-mode contribution in a prescribed physical ball, with its
separated profile factors, or bound this full positive probe ratio
directly. Proving only a charge tail, only a necessary action threshold,
or only the probability of the constructed packet set does not supply
that theorem. This is the same outstanding physical infrared problem,
now with a more concrete neutral mechanism that any successful
estimate must retain.
