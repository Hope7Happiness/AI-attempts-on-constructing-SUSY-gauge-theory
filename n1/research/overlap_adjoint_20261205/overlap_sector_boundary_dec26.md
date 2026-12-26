# The vacuum sector at spatial infinity

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap D12, F09.
Li Botao, operator. OpenAI Codex GPT-6 /root, 26 December 2026 UTC.
Input main **2ceab7367bc3dd79ec7c26d7ad9fa9b5a3629250**.
Use [the Wick test §§2–4](overlap_sector_wick_dec26.md)
**ed1e798e85039aa4c4c5c7c817cae317abfabea9** for the additional
interaction statement only. Its sources for the vacuum representation,
with the same blob pins, are used below. Also use

* [Generation review, sector construction](overlap_generation_scope_review_dec26.md)
  **fc16802b039143ee60cfefa24e07deb481851e4a**,
  [locality review](overlap_locality_scope_review_dec26.md)
  **a7d02c7841b034bc3bfd0704b8f2d68a3c852161**,
  [cone review](overlap_forward_cone_scope_review_dec26.md)
  **6454d19983521ba51a8101facc0d76e7aaf3ae76**.
* [Localized charges (1)–(9), Theorem 4](overlap_norm_charges_dec26.md)
  **1e98715c10fbfb5ad50f63ccba0405e9e37b9994** and
  [their review](overlap_norm_charges_scope_review_dec26.md)
  **14067b0bd2803324efd3d7c6f3ba0a42a369f9cd**.
* [Regulator §1](overlap_spin_regulator_dec25.md)
  **e659b37f56ac5a4ba1bd13e4b9806ae4b4310ef4** and
  [measure §2](measure_and_chiral.md)
  **1fd51842e3580d4434ec28a75565c891257b1d13**.

## 1. Selection

Use one of the common fitted massless trajectories on which
[zero energy Theorem 1](overlap_vacuum_energy_zero_dec26.md)
gives $e=0$, with periodic SU(2) gauge links, the spin of the
Majorana field antiperiodic on each axis, trivial external center
flux and the unaltered gauge weight. The cutoff subsequence at
fixed period precedes the bounded-deficit subsequence of increasing
periods at the chosen reference coupling. No change of order is
used. Keep the original sum over the admissible gauge fields and
all saturated coefficients in the construction. Take the
decomposition $\omega_\infty=\int\omega_\lambda\,d\mu(\lambda)$
of [sectors Theorem 2](overlap_clustered_sectors_dec25.md).
No operation on the lattice selects a value of the gluino condensate.

Here is one selection rule. In the compact metrizable set $\mathcal K$
of sectors Lemma 1 fix a countable separating list of real and imaginary
parts of evaluations on its dense family of words. Intersect the sets
of full measure for

1. extremality and sectors Theorem 4, including the countable
   choices in the Wick test if using that result,
2. [energy Theorem 5](overlap_energy_bounds_dec25.md),
   [cone Theorem 4](overlap_forward_cone_dec26.md),
   [locality Theorem 4](overlap_locality_dec26.md),
3. [generation §6](overlap_generation_dec26.md), including its
   sector supplement above, and localized charges Theorem 4.

Fix a compact subset of this intersection of measure greater than
$1/2$, possible by inner regularity, taking a Borel full-measure
subset first. Minimize the first evaluation on the compact set,
the second on the compact set of minimizers and so forth. Compactness
gives a point in the nested intersection and separation gives just
one. Use this $\lambda$ throughout. The preliminary compact set and
list are choices. All the assertions hold for every such choice.
There is no assertion of a canonical selection or of convergence
of the original periodic link ensembles to this pure component alone.

Write $\Omega,H,\mathbf P,U$ for the unit vacuum, Hamiltonian, spatial
momentum and translations in this component. By the above inputs
$$
 \mathcal H_{\mathfrak F,\lambda}=\mathcal H_{\mathfrak M,\lambda},
 \qquad H\ge|\mathbf P|,\qquad
 \ker H=\mathbb C\Omega .                                            \tag{1}
$$
Here $\mathfrak M$ is the current multiplet and $\mathfrak F$ comprises
the renormalized gauge invariant fields of dimensions at most four
in generation §1. The vacuum line is even. Both parities have
infinite dimension by sectors Theorem 4. The additional two-distance
test excludes a single Gaussian adjoint with the six indicated
bilinears in this component. It uses the actual running factors.

Use the real-time local polynomial algebra $\mathcal P_{\rm loc}$
of locality §1 on $\mathcal D_\infty=\bigcap_k D(H^k)$, enlarged
to $\mathfrak F$ by generation. Its elements have adjoints on this
domain and act continuously there in the graph seminorms. The energy
bound (16) of the energy note, iterated for a fixed product, gives
this continuity. For a double cone $B$ write $\mathcal P(B)$ for
compact smearing in $B$. Let $\mathcal D_{\rm loc}=\mathcal P_{\rm loc}
\Omega$. It is a core for each power of $H$ by locality Lemma 1.
It is also dense for each norm $\|(1+H)^k\cdot\|$, $k\ge0$ real,
on $D(H^k)$, by first cutting off the energy of a vector and then
using an integer power at least $k$. This argument about a core does
not impose an energy cutoff on the representation.

Locality Theorem 4 gives the scalar weak commutant and clustering
along each nonzero spacetime direction. We next prove a uniform
spatial statement. It will use only the smaller local polynomial
algebra as *tests* of commutation.

## 2. Exterior observations with an energy bound

Let $B_R$ be the open double cone $|t|+|\mathbf x|<R$. Fix $k\ge0$.
Consider sesquilinear forms $F$ on $D(H^k)$, conjugate linear first,
satisfying
$$
 |F(\Psi',\Psi)|\le \|(1+H)^k\Psi'\|\ \|(1+H)^k\Psi\| .             \tag{2}
$$
An exterior form of parity $b$ at $R$ is one satisfying, for every
homogeneous $A\in\mathcal P(B_R)$ and $\Psi,\Psi'\in\mathcal D_{\rm loc}$,
$$
 F(A^\dagger\Psi',\Psi)=(-1)^{b|A|}F(\Psi',A\Psi),                   \tag{3}
$$
and vanishing on homogeneous pairs whose parities do not sum to $b$
modulo two. The exponents are the ordinary parities zero or one.
Here $A^\dagger$ denotes the Hilbert adjoint restricted to the common
domain. A homogeneous polynomial supported in
$|\mathbf x|-|t|>R$ satisfies (3) by graded locality. After division
by its energy bound it satisfies (2). The class includes every other
form with these two properties on this Hilbert space. In particular
there is no bound on the area or number of connected pieces of the
support.

**Theorem 1.** For fixed $\Psi,\Psi'\in D(H^k)$,
$$
 \lim_{R\to\infty}\ \sup_{\substack{F\ \mathrm{exterior\ at}\ R\\
                                    \mathrm{with\ (2)}}}
 \big|F(\Psi',\Psi)-\langle\Psi',\Psi\rangle F(\Omega,\Omega)\big|=0 .
                                                                         \tag{4}
$$
The convergence is uniform over graph-norm compact sets of either
vector with the other fixed, and over products of two such sets.

**Proof.** A sequence of possible counterexamples has a subnet of
fixed parity converging pointwise as forms on $D(H^k)$, by weak
operator compactness of the unit ball after identifying each
graph space with the Hilbert space by $(1+H)^k$. Equivalently use
compactness of the product of the closed disks of radii (2).
The limit satisfies (2) and (3) for every compactly supported $A$.

For $\xi=(t,\mathbf x)$ put $A(\xi)=U(\xi)AU(\xi)^{-1}$ with
$U(\xi)=\exp(\mathrm iHt-\mathrm i\mathbf x\cdot\mathbf P)$.
Apply the limiting (3) to $A(\xi)$ and both vacua. It gives
$$
 F(U(\xi)A^\dagger\Omega,\Omega)
       =(-1)^{b|A|}F(\Omega,U(\xi)A\Omega).                           \tag{5}
$$
Both sides are bounded since translations preserve the graph norm.
By the joint spectral theorem the first is the Fourier transform of a
finite complex measure in the backward cone, the second of one in
the forward cone. Indeed use Riesz representation for the fixed
vacuum leg in the graph space, and commute $(1+H)^k$ with $U(\xi)$.
Uniqueness of Fourier transforms confines both to the origin.
Its joint projection is the vacuum line by (1). Thus evaluating the
second side without its sign gives
$$
             F(\Omega,A\Omega)=F(\Omega,\Omega)
                                      \langle\Omega,A\Omega\rangle .
$$
For homogeneous $A,C$ apply (3) once more,
$$
 F(A\Omega,C\Omega)=(-1)^{b|A|}F(\Omega,A^\dagger C\Omega).
$$
If $b=1$, the vacuum value vanishes. If $b=0$, the sign is one.
In both cases the limit is $F(\Omega,\Omega)$ times the inner
product, first on the core and then by (2) on the graph space.
This contradicts the positive lower tolerance of a counterexample.
The final statement follows from finite nets and (2). $\square$

**Normal states.** At $k=0$ every normal state has the same
asymptotic readings as the vacuum uniformly over this bounded class.
Indeed approximate its density operator in trace norm by finite
rank operators. At $k>0$ the identical assertion holds for positive
trace-one $\rho$ with finite $\operatorname{Tr}((1+H)^k\rho(1+H)^k)$,
interpreted by its positive quadratic form. Truncate the spectral
decomposition of $\rho$ after a finite number of terms. By (2) the
tail is bounded by the corresponding tail of the weighted trace,
plus that of the trace itself for the subtracted vacuum number.
In particular $k=1/2$ covers finite mean energy. No claim of uniformity
on the unit ball of states is made.

## 3. Rays, walls and the sector of the charges

Let $A$ be any fixed local polynomial, or a form of the indicated
energy order commuting in the graded sense with all spacelike
polynomials. A translate of its fixed bounded localization to
$(t,\mathbf y)$ is exterior at every
$R<|\mathbf y|-|t|-\varrho$ if the original localization is in
$B_\varrho$. Its energy bound is independent of the translation,
since $U$ commutes with $H$. Theorem 1 therefore gives
$$
 \lim_{|\mathbf y|-|t|\to\infty}
 \langle\Psi',U(t,\mathbf y)A U(t,\mathbf y)^{-1}\Psi\rangle
    =\langle\Psi',\Psi\rangle\,\langle\Omega,A\Omega\rangle.           \tag{6}
$$
For a form the left side denotes the corresponding pullback. This
holds along a ray or a curved path, also when its direction has no
limit. With $\Psi'=C^\dagger\Omega,\Psi=\Omega$ it is spatial cluster
for the local algebra. With two local vectors it gives the sandwich
limit without moving unbounded operators through a weak limit.
Uniformity proves the same for normalized averages with bounded
total variation supported in this exterior. There is no requirement
to average over a growing transverse area.

Take the vacuum sector consisting of the representation (1), with
finite mean energy for the physical states under discussion and
$\mathcal D_{\rm loc}$ as a dense domain of states for the charges.
The spatial boundary value of each fixed local measurement in (6)
is that of this $\lambda$ with its own possible condensate. For
general exterior measurements the condition is (4), with the
vacuum reading taken at the same $R$. In particular the difference
must tend to zero even if this reading varies with $R$.

* Two different limits of one local order parameter on the two sides
  of a wall are impossible in this sector, for states in the indicated
  energy domain. This applies to smooth localized measurements at
  fixed real-time resolution, also without time averaging over a
  growing interval.
* A persistent string signal seen by a bounded local probe transported
  out along a fixed-width tube is impossible in a normal state here.
  More generally a bounded flux detector, even if its support grows
  around a string, is covered whenever it satisfies (3). A nonzero
  difference in such asymptotic exterior data defines a different
  boundary condition. We do not assert that every possible string has
  a local order parameter, or that every candidate loop is a bounded
  operator in this construction.
* The definition uses no imposed center flux, open line to infinity,
  twisted boundary state or interface. Representations with those
  extra conditions are not adjoined. A closed finite excitation is
  not excluded by its shape. The theorem concerns asymptotic readings
  in each fixed state, not families of states translated with a detector.

The same proof applies to any further local fields on this Hilbert
space with the required energy order and relative locality. It
requires no assumption that a list of polynomials generates *every*
possible exterior measurement. It supplies neither new ultraviolet
composite fields nor an identification of a larger Hilbert space
built by adjoining other sectors.

**Gauge action.** At the regulator each site gauge matrix in measure
§2 acts on the three colors by $\operatorname{Ad}(g)$, with determinant
one, repeated on all four spin components. It commutes with the seam
signs. The link functional calculus is conjugated, and the skew
matrix undergoes congruence. The Pfaffian is unchanged and the
bordered coefficients with transported sources are unchanged, even at
a singular skew matrix. This is an identity before the sum over sectors.
All the defining local words use invariant color contractions.
Each such word is fixed under gauge change, hence so are its class
in each vacuum component and every limit of these vectors. At the
operator level, a unitary implementing the internal gauge change
and fixing the vacuum fixes every vector $A\Omega$ with
$A\in\mathcal P_{\rm loc}$, hence equals the identity by density.
Infinitesimal gauge variations act by zero on this core, also for
field-dependent parameters wherever the term is the gauge variation
of an invariant word, since the coefficient of each independent
gauge parameter already vanishes. This reasoning does not identify
a large gauge transformation changing boundary data with an internal
one, or deduce the algebra from a family index.

**Infrared prescription.** Use the spatial cutoffs $\chi_R$ of
localized charges (1) and the integral-one time profiles (6) there
at any fixed width $\tau>0$, with $p\ge2$. Use both chiral currents
with this same positive-energy filter. On the above $\mathcal D_{\rm loc}$
the error of each charge in $\|(1+H)^k\cdot\|$ is at most
$C_{A,k}R^{1/2-p}$ on $A\Omega$, by (8)–(9) there and generation
Theorem 4. The constants may depend on $\lambda$. The global
Hilbert adjoints have the reflected spin combinations of cone (29).
The finite-radius adjoints with conjugated profiles need not converge.
The estimates for unbounded charge surface integrals require the
current identities and spectral bounds. In particular (4) cannot be
applied to an unbounded area factor without a uniform (2).

This specifies one extremal positive-energy representation with the
stated infrared limits and wall and string exclusions, conditional
on the cited construction. The conditions allow other vacua. They do
not establish a gap, a value of the condensate, or the existence or
energetics of other boundary sectors.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
