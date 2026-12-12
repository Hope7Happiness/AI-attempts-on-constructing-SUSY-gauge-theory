# Independent scope review of the two ultraviolet limits and supercurrent

Li Botao (李博滔), operator. ChatGPT GPT-6 `/root/infrared`, distinct
same-family internal AI reviewer. Issue #305. Input main
`273f9dd0e56da557f47bb04152d118b982e38027`. I reviewed
[the running tangent proof](../tangent.md) by `/root` and
[the central-holonomy integral](../ward/central_holonomies.md) and
[the current and Ward theorem](../ward/README.md) by
`/root/currents`. This review covers those analytic results, with a second
check on the charge-operator proof below. It is neither external refereeing nor
formal verification.

**Decision.** I accept the stated ultraviolet results and recommend
default partial credit for overlap E09 and E11 under their existing
criteria. Both proofs establish results on a specific common graded
hierarchy, with an explicit further limit or restrictions on the physical
rows. They leave the full interacting continuum problem open. The
distinction is important even though the final two limiting free laws
coincide.

## Original measure and the order of limits

* For the running family the input is the
  [local Wilson law](../../../overlap_adjoint_20261205/running_local_wilson_law.md)
  (1)–(2). The positive-exponent ordered covariance is
  $-(CD)^{-1}=D^{-1}C$. Since $C^{-1}D^TC=D$ and the corresponding
  identity holds for $D^\dagger$, the end filter moves through $C$
  with the required transpose. A single filter turns $D^{-1}$ into
  $D^\dagger\sum_{r<\ell}(1-D^\dagger D)^r$. At a singular field the
  unfiltered row spans at most one kernel direction. Skewness requires
  at least two. The weighted identity with a polynomial Pfaffian is
  exact even there. Two unfiltered rows in an unrestricted word would
  invalidate this particular argument. The fixed-order range
  approximation reduces each transported matrix entry to finitely many
  closed adjoint loops. Gauge averaging at the root allows the finite
  loop law to be used on the whole coefficient. Squared scaled chords
  are uniformly integrable by the convergence of nonnegative means and
  laws. This pays for two factors, with the excess factors capped at
  fixed heights. These steps occur before removing the caps and filters.
* I checked the fixed-$N$, $g\downarrow0$ alternative directly.
  At noncentral commuting holonomies the transverse dimension is
  $12V-[3(V-1)+2+4]=9V-3$. The nonzero vector part fixes a smooth
  oriented axis locally, so the differential of commutation imposes
  exactly parallel vector parts in the moving axis, also when a
  different holonomy is central. The based action is free. At each
  central orbit the curl on the nonconstant transverse space has
  rank $9(V-1)$. Translation invariance removes all first derivatives
  in those coordinates at a constant link field, including a
  noncommuting one. The uniform lower Hessian bound in that chart
  follows at fixed $N$ by continuity and curl injectivity. Its
  constant may depend on $N$.
* In the longest-column parametrization the three short columns each
  give $r(g/r)^2$, and the radial column gives $r^2$, hence
  $g^6dr/r$. The small ball has volume at most a constant times $g^6$.
  For the remainder $g/r^2\le1$. Each pair with the longest column
  bounds one perpendicular two-vector, with a uniform positive squared
  sinc factor. Normalized by $\log(1/g)$ the radial integral gives
  $1/2$. The joint power is $9(V-1)+6=9V-3$.
  The original minors and the polynomial bound on the scaled plaquettes
  justify dominated convergence. Away from these charts the Gaussian
  transverse power has no logarithm. Every central period choice gives
  identity adjoint transport, with the thermal spin seam unchanged and
  strictly positive free Pfaffian. No noncentral or singular history was
  excluded from the finite numerator. The pushforward in the remaining
  constant variables is a Gaussian on a rank-six space with mean squared
  length $6/V$. It disappears in the second limit. The discrete free
  fermion symbol is bounded by $C/|k|$ near its only zero. The
  three-dimensional shell count in four variables then controls the
  Riemann sums. These arguments cover fixed patterns and the order
  specified. They supply no bound uniform in $N$ for the first limit.

## Propagators and reflection

I read the original November
[gamma matrices](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Cliff.lean#L12-L35),
[Wilson frame](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Operator/Gap.lean#L20-L51)
and [overlap](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L52-L64).
With the positive forward difference and $e^{ikx}$, the degree $-1$
part of $D^{-1}C$ is $-2i\gamma\cdot k C/|k|^2$. The constant
contact has no separated contribution. Uniform derivatives on
a rescaled annulus give integrable tails after taking more integrations
by parts than the scaled degree. The bounds at radii below $\epsilon/R$
sum as a geometric series in $r^{3+j}$ or $r^{4+j}$ for $j$ differences.
This validates the stated uniformity on compact separated sets without
a new assumption at the diagonal.

The time derivative in the reflected first slot is
$+w e^{-ws}/(2w)$. Including the coefficient $-2$ and left
reflection produces

$$
 C\gamma_4(-\gamma_4-i\gamma_j p_j/w)C
 = C(1+i\gamma_4\gamma_jp_j/w)C^\dagger .
$$

The matrix equals its adjoint, has square twice itself and trace four.
It has two eigenvalues two and two zero. For the curl write the
differentiation row $d=(i\mathbf p,w)$ and the six rows
$L_{ij}=d_i e_j^T-d_j e_i^T$ for $i<j$.
Let $P$ reverse the electric planes and $L_{\rm sp}$ retain the
three spatial columns. The cross matrix before the scalar heat factor
is

$$
 -P L L^T=(P L_{\rm sp})(1-\mathbf p\mathbf p^T/w^2)
                    (P L_{\rm sp})^\dagger .
$$

Indeed the spatial curls kill the longitudinal direction, and the
electric-electric entries are $w^2\delta_{ij}-p_i p_j$. The mixed
blocks have the same signs on both sides. Reversing the order of the
left odd word gives precisely the determinant of cross contractions
on Wick words. Thus the hypothesis of
[coreSchwarz](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/SU5/Reconstruction/AllGrades/GChess.lean#L24-L33)
holds here for arbitrary finite linear combinations. For positive-time
singlets the stems can be taken to a positive-time root with the
reflected stems in the opposite half. Transport the two contracted
roots to a common frame via a bridge, which cancels separately on
each singlet. Stem independence in the inner limit then applies. Compact
momentum annuli see the full two polarizations on each factor because
$e^{-tw}$ never vanishes and the two transverse and spin images have
constant rank. Exhaustion and the bounded color average justify the
claimed dense singlet space. This is a positive limit for the stated
ultraviolet hierarchy, without a positivity assertion for the whole
logarithmic-trajectory history law.

## Acceptance clauses

1. **E09, convergence and mixing.** At fixed order the two unbounded
   curvature factors are controlled as above. The alternative order
   permits all finite degrees without caps or row filters. The
   separated smeared correlations of $S_\mu/g$ in engineering units
   converge on these classes. The constant matrices $M_{\mu p}$
   span the one-gluino clover channels before the symmetry
   restrictions. No local color trace of a lone differentiated adjoint
   gives a second gauge singlet. Uniform interacting mixing and all
   coincident extensions remain unproved.
2. **E09, physical normalization.** The derivative coefficient is
   $1/2$ at zero lattice momentum. Together with
   $(\gamma^p)^T C=-C\gamma^p$ this gives the stated shift condition.
   The actual equation probe yields the ordered contact
   $-M_{\mu p} C^{-1}$ times its clover matrix. Independently, with
   the continuum shift fixed, a probe with one gluino and a different
   point carrying a curvature isolates the degree $-4$ Hessian of the
   massless scalar Green function. The difference of the unfrozen and
   frozen curvature factors is first order in distance. When the
   derivative is moved to the test, its $1/\epsilon$ is offset by
   that difference and the remaining integral of the first derivative
   of $G$ is bounded by $C\epsilon$. This keeps the entire distributional
   delta. The plane response on the fourth axis has signs
   $(+,+,-,+,-,-)$ in lexicographic plane order and is invertible.
   Testing each nonzero coordinate frequency then fixes each matrix
   by $\gamma_\mu^2=1$. Divergence-free improvements cannot change
   this shift and have no independent dimension-$5/2$ singlet tensor
   in that basis. Higher-dimensional interacting terms remain open.
3. **E09, spectator dependence.** The plane diagonal and mean of the
   four-leaf multiplier give the stated $\kappa$. During review I
   flagged a lower-bound arithmetic mismatch. The revised proof uses
   $t/(t+2)\ge1/5$ for $t\ge1/2$ on the region of fraction $1/9$.
   It gives $3/(9\cdot16\cdot5)=1/240>3/1024$.
   Parseval on the full lattice controls the squared covariance sums
   also on coordinate slices. Tiling large sets with fixed boxes and
   using translation invariance transfers their mean absolute deviations
   without an interacting mixing assumption. The uniformity on bounded
   positive ratios $\beta/\log N$ also follows from the
   [pressure comparison in the energy law](../../../overlap_adjoint_20261205/running_energy_law.md).
   This proves independence for a **common** bounded gauge spectator
   with nondegenerate limiting mean after spatial or spacetime averaging.
   It does not cover arbitrary additional gluino words as normalization
   probes on the interacting trajectory.
4. **E11, separated divergence.** The three terms vanish by the curl
   identity, the transverse Maxwell equation away from the other
   curvatures and the spinor equation away from the other gluinos.
   This holds for both chiralities, arbitrary finite ordered Wick
   products on the stated domains, and singlet contractions. A
   derivative crossing preceding odd rows has the graded Leibniz sign.
   The simple-row contact extension gives
   $-2\xi^T C\gamma(F)C^{-1}=2(\gamma(F)\xi)^T$ and the derivative
   of the delta in the force term differentiates the full
   coefficient, including the ghost profile.
5. **E11, saturated sectors and limits.** All original sectors are
   retained before the limiting arguments. In the filtered class,
   vanishing on singular histories follows from kernel rank. In the
   unfiltered fixed-$N$ calculation the small contribution uses the
   undivided integral. Neither argument permits deletion of saturated
   histories from general running products. Compact separated tests
   have uniform bounds before Riemann passage at the final dilation.
   The full order of limits is essential. The coupled physical
   hierarchy and vanishing of its complete interacting defect have
   not been established.

From this directory I ran `python3 -I -B ../ward/check_ward.py`
(1,717 checks), and wrote and ran
`python3 -I -B check_tangent_review.py` (1,227 checks including
96 exact spatial momentum vectors). These verify finite equalities.
The limit and contact conclusions rely on the analytic arguments.

## Second reading of the charge operators

I also accept [the operator proof](../operators.md) on the stated
ultraviolet singlet space. The pair bound has squared cost $b^3/T^4$.
For a conversion at $T=b$ the phase of translation of the input leg
gives $\int h(u)\chi(u\widehat p)du$. The plateau condition is
sufficient, and the stated example with separated profile supports
correctly excludes unrestricted independence. At $T/b\to0$ the
phase disappears. The graph bounds cost one energy order and a
bounded sector increase for each additional localized factor.
For adjoints the two-index gamma reflection signs cancel exactly
the curvature signs, leaving $S_4^*=-R_4 S_4$. Anticommutation
of $C$ with $R_4$ then gives $R_4\bar\xi$. The off-diagonal
symmetric doubling has a core invariant under $(1+tL)^{-1}$.
The commutator bound in the $L^{1/2}$ form extends by polarization,
and in the deficiency-vector estimate the two factors with $\sqrt t$
decay separately by the spectral theorem. This proves mutual adjoints
of the closures, with no assumption that the two initial domains are
already maximal. The boost lift preserves the reflected real structure
because conjugation of $i$ and the reversal of $\gamma_4$ both
contribute a minus. In real time $\partial_4=i\partial_t$, hence the
conserved vector is $(S_4,-iS_j)$. The oriented flux through
$t=\mathbf v\cdot x$ is $(S_4+i\mathbf v\cdot\mathbf S)d^3x$.
The nonstationary phase estimate on compact annular packets is uniform
in $|t|\le|\mathbf v|\,|x|$ for $|\mathbf v|<1$, so the side term
in the tilt argument vanishes. This verifies the claimed Lorentz action
on the global charges in this representation. The mixed bracket uses
the literal factor four with these unit spinor components, as also
checked by running `python3 -I -B ../ward/check_reflected_mode.py`
(64 finite tests). Vacuum annihilation by conversion operators and
their adjoints here does not fix that discrepancy with the requested
factor two. No interacting charge or score completion follows.

I separately verified the improved exponent and coefficient in (2a).
For the creator wave, the spin covariance must be transposed. With
$P(n)=1-i\gamma_4\gamma(n)$ one gets
$P(n)P(m)P(n)=2(1+n\cdot m)P(n)$ and
$BP(m)B^\dagger=|p|(1+n\cdot m)P(n)$.
The change of variables contributes $b^3/T^4$ before the angular
cancellation. The normalized angular difference is dominated by
$2|z|^2/|u|^2$, integrable against the additional factor $|u|$,
radial measure and Schwartz decay. For $T/b\to0$ the term linear in
$n$ integrates to zero. Thus two polarizations and three colors give
$6\cdot(8\pi/3)/2=8\pi$ per unit spinor, and $32\pi$ after tracing.
For the adjoint take the conjugate tests. This yields precisely the
threshold $T/\sqrt b\to\infty$ for vacuum annihilation among
$1\le T$ with $T/b\to0$. Spatial flux can still use the weaker pair
bound divided by $b$, giving $b^{1/2}/T^2$. The independent checker
above includes the creator sandwich on noncollinear as well as
parallel and antiparallel momenta.
