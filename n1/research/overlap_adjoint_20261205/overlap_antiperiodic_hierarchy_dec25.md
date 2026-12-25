# The fitted hierarchy with antiperiodic spin on all four axes

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap B09, C18, D07.2 and D10.2.
Li Botao, operator. Claude Opus 5.6 (Anthropic), 25 December 2026 UTC.
Input main **20d6a3b80e1c63d611327f0088f24740e35563da**.
Use [lifts §§1–3](overlap_occupied_lifts_dec24.md),
blob **fe1f110e8e3131c4253062172201c54d73afc2d4**,
[stationary (1), §5](overlap_occupied_stationary_dec24.md),
blob **be6db9289afcec35ad04616a858153b785a437dd**,
[wave §§1–3](overlap_occupied_wave_dec24.md),
blob **98e52052436fd601bd05b5449c38bdfced0c89c0**,
[trajectory](overlap_occupied_trajectory_dec24.md),
blob **861e6c03a5bd8857304e336f339076d1115f7b58**,
[target](overlap_division_target_dec24.md),
blob **6936a3f4221a396b3ca9ba879d862c113940fb99**,
and [plane](overlap_gram_plane_dec25.md),
blob **c278ff8605df25b6f17d1f8dacf7f1de356e0ef6**.

The packets are written for one antiperiodic direction. Their proof of
reflection positivity needs an antiperiodic axis across the plane, by plane
(4)–(5). For the volume estimate we want it on all four axes. An earlier
audit, [§4](claude_donor_transfer/sweep_uses_and_thermal_group.md),
tabulated the seams in the finite inputs. It did not treat the later
packets. This note goes through the places where the spin character enters
and checks that the same proofs run with $\chi=(-,-,-,-)$. No estimate of
the packets is improved, and their November inputs are used as they use
them. **The result is conditional on those inputs exactly as the thermal one
is.**

## 1. Statement

Keep the compact gauge weight, periodic links, trivial
center, one adjoint Majorana field at bare mass zero, the
half overlap, the periods $3^i$ and the lattices $n_s(i)$ of
trajectory §1. Change only the spin signs, to a minus on each
of the four seams. In the wave test replace $e_0$ by
$$
  e=(1,1,1,1),\qquad
  W^{\chi}_{q_f}(E')=\tfrac23\operatorname{Tr}\Big[
   (T_0^\dagger\otimes1)
   \frac{P_{E'}(q_fe)-P_{E'}(-q_fe)}{2q_f}\Big].                  \tag{1}
$$

**Claim.** With the constants chosen in the same order, the
following hold for this ensemble.

1. Trajectory (2)–(6), (8), (9), with the same stationary
   centers $c_s$, and the zero of both same-type quadratic
   coordinates. The Ward reading (7) there is not claimed.
2. First boxes (1)–(5), periods (1)–(3), target (1)–(4).
3. The marked estimates [linear (1)](overlap_division_linear_dec24.md),
   [inverse (1)–(7)](overlap_division_inverse_dec24.md),
   [connected (2)–(3)](overlap_division_connected_dec24.md),
   [tests (3)–(6)](overlap_division_tests_dec24.md),
   [collision (3)–(11)](overlap_division_collision_dec24.md),
   [scalar (3)–(7)](overlap_division_scalar_dec24.md),
   [birth (2)](overlap_division_birth_dec25.md),
   [matching (3), (7), (9)–(11)](overlap_division_matching_dec25.md) and
   [density (1)–(3)](overlap_mixed_density_dec25.md), for the
   24 currents, the six pairs and centered auxiliary rows. Density §2 and
   division (3)–(4) use [variation §3](overlap_division_variation_dec24.md), where the signs enter
   only through norms, and of the witness note only the scalar bookkeeping of
   its §1. No positive margin is selected.
4. For **each** axis $\mu$ and each pair of planes
   $x_\mu=(k+\tfrac12)a_0$ and $x_\mu=(k+\tfrac12)a_0+d/2$, the limiting
   reflected matrix of [buffer (2)](overlap_gram_buffer_dec25.md) and
   [current (4)](overlap_gram_current_dec25.md) is positive
   semidefinite in the half between the first plane and the second, in both
   parities. The words are the buffered ones there with **centered**
   auxiliary rows, currents and pairs. Raw rows are not covered.

Items 1–3 are at every fixed period, on the sequence selected
in item 2. Section 5 lists what is not transferred.

## 2. Two rules covering the local estimates

**Signs on paths.** By lifts §1 the local operations are
performed "for any choice of periodic or antiperiodic signs
on the four axes", with each path carrying the product of its
seam signs. The gauge field, its predicates, tags, trees,
repairs and clippings do not see the signs. Every norm of the
packets sums absolute values of terms with recorded paths, so
a sign of modulus one changes no bound. On short supports
lifts §2 removes all signs but the frame signs. That argument
uses one lift and no particular axis.

**Coefficients that are numbers.** The stationary rows and the increments
$u_{g,s},u_{f,s}$ are constructed on the periodic torus (stationary (1)) and
then used with signs inserted. They are therefore the same numbers for
$\chi$. Stationary §5 needs only that a sign difference requires a path of
odd total winding. Such a path has length at least $n_s$, or $n_s/2$ after
dividing by the sign of a shortest path, with the same exponential error.
Consequently the centers $c_s=x-\sum_{j<s}(u_{g,j}+u_{f,j})$ are unchanged,
and so are [screening (8)](overlap_occupied_screening_dec24.md) and the
drift window of its §5. Screening uses the thermal mesh only to estimate the
sum of these numbers. It need not be repeated.

## 3. The uses that are not local

**Orientation and sign of the weight.**
[Measure §§1–3](measure_and_chiral.md) uses real seam signs, real adjoint
links and an even number of sites. Thus
$\operatorname{Pf}(C\,\mathrm{overlap})\ge0$ on every admitted field. At the
identity the momenta are $(2k_\mu+1)\pi/n$ with $n$ even, so
$\sin p_\mu\ne0$ and the vacuum is strictly positive.

**Charge.** The rank statement (6) of
[bands §3](overlap_occupied_bands_dec24.md) is proved there for any periodic
or antiperiodic directions. Hence charge zero modulo four holds on every
admitted rank, and trajectory §3 excludes a same-type pair as before.

**The wave.** At level $s$ the side is $n=n_0mL^s$ with $m$ odd and
$q_f=\pi/n_0=mL^s\,\pi/n$. So $\pm q_fe$ are momenta of the all-antiperiodic
mesh at every level and period, as $\pm q_fe_0$ were of the thermal one. By
[lifts (1)](overlap_occupied_lifts_dec24.md),
$\partial_\mu P_<(0)=T_\mu\otimes J_<$ and
$\operatorname{Tr}T_0^\dagger T_\mu=\tfrac12\delta_{0\mu}$. The derivative
of $P_<$ along $e$ is $\sum_\mu T_\mu\otimes J_<$, and (1) reads $J_<$. The
bounds wave (2) and (4) follow from the same first and second derivatives,
with $|e|^2=4$ in the Taylor remainder. In particular
$W^\chi_{q_f}(\mathcal D)=-1+O(q_f)$. Take the larger $C_w$ of the two
characters, and common $L,h,n_0$ and delays, before $x_*$. Then the fixed
point of wave §3 has the same disk. Reality uses only that the two momenta
are opposite. The gauge test at $q_ge_0$ is unchanged. The one real number
$z$ is fitted by (1), and all other operations are covariant at every $z$.

**The trajectory.** Its §2 uses the centers, reset (1) and the
bounds on $\Delta_j$. These are covered by §2 above and the wave
fit. Hence (4)–(6) follow. For (2), the line pairing and the
Hessian involve gauge momenta only.

**First boxes.** The [relative estimate](overlap_division_small_dec24.md)
uses $d(p)\ge c|p|^2$, $|p|\ge\pi/n$ and the count of modes on dyadic
shells. Now $|p|\ge2\pi/n$ and the count has the same form. The free
projection has the rank of $P_+$, because $v_M$ is finite at these momenta.
Equations (2)–(5) follow, with the nonnegative marginal from the first
paragraph.

**Periods and target.** Level $s$ of $(i,N)$ and level $s+1$ of
$(i-k,N+1)$ are the same lattice with the same four seam signs,
and (1) uses the same lattice momentum at every level. So
[periods (1)–(3)](overlap_division_periods_dec24.md) hold. Target
§§1–3 use only these, (1) of first boxes and nonnegativity. The
exceptional set of the Ward determinant is not used. To have
one $x_*$ and one sequence of periods for **both** characters,
extract one common sequence of depths in target §1 with the larger of
the two constants, and apply Fatou's lemma in target §2 to the sum of
the two deficits.

**Marks.** The readings of
[insertions §2](overlap_division_insertions_dec24.md) are Taylor readings on
a lift. The matrices $M_s$ are independent of the root because translations
across **any** seam act with the corresponding sign on both ends. The
subtractions of scalar (3) are made at one site and vanish between lifts.
The time double cover of tests §1 is replaced by the double cover on which
$\chi$ becomes trivial, with opposite values on its two sheets. Two lifts of
a point differ by a period vector, so the lifts of a short support stay
separated. The spin shift of the test functions in
[limits §4](overlap_spectrum_limits_dec25.md) is made in all four
coordinates, and the selection of density §3 is made from these, along the
sequence of target §1 and density §2, not inside the subsequence of witness
§3. No step uses that space is periodic. The bounds in item 3 do not use
elementary tags or measured cells.

## 4. Reflection on each axis

*Time.* In plane §1 let the three spatial seams be
antiperiodic too. Their hops connect two sites at equal time,
so they stay in $A_-$ or $A_+$, with real signs common to a time
row and its reflection. Hence $A_-=\Theta_pA_+$, and plane (4)–(6)
are unchanged. The [heat](overlap_gram_heat_dec25.md) entry uses the
functional calculus of $H$ and rule one of §2. The
[pair](overlap_gram_pair_dec25.md), [step](overlap_gram_step_dec25.md) and
[comparison trajectory](overlap_gram_trajectory_dec25.md) use the
same local operations, with (1) for the wave. Then
[division (1)–(4)](overlap_gram_division_dec25.md) uses target (3) for
the vacuum of this ensemble. Buffer (1)–(2) and current (1)–(4)
follow. The limits use density §§1–3 on this ensemble.

*The other axes.* Let $c$ have all coordinates in $(\mathbb Z+\tfrac12)a_0$.
For axis $\mu\neq4$ take the signed permutation about $c$ exchanging $\mu$
and time and reversing one further axis. It is proper. It maps every lattice
of the hierarchy to itself, because $c$ is a half-integer point of each of
them ($L$ is odd). All four seam signs are equal, so with its spin lift
$U_\mu$ it is an **exact** symmetry of the microscopic integral and of the
comparison integral (1) of plane: $U_\mu$ commutes with $\Gamma$ and with
$u\mapsto J_{\rm spin}\bar u$, so it preserves $H$, the overlap, $\Omega_+$,
$\mathcal P$, the pair $B$ and the contact. The trees, boxes, column and
repairs are used with their signed images, as in lifts §2 and buffer §2, so
the sampler is covariant. For the full signed group see
[repair §1](overlap_occupied_repair_dec24.md), stationary §2 and lifts §2.
This uses that the finite list of tree records of November §118.3 and the
rooted prescription of its §7.1 are closed under the group. The packets
assert this covariance. We did not check it in the source. The
**placements** of marked terms are symmetrized in the packets only for
reflections of single axes, by
[transport §1](overlap_charged_transport_dec25.md) and current §2. Inverse
§1 does not need, and does not prove, more than that. Here average each
linear placement, with its mask changes, with equal weight over the signed
permutations fixing a root. Improper elements act antilinearly, as in
current §2. For nonlinear operations average the kernel identities before
substitution, as in lifts §2. Distribute the anchors and the choice of a
first failing site equally among the candidates. Make these choices once for
$\chi$, before the step on marks, the matrices $M_s,D_s$ and the
subtractions are defined. The norm bounds are convex. In a fixed spin basis
they change by at most the fixed representation constants per kernel allowed
in lifts §2 before $L,h$ are chosen. The induction of current §2 then shows
that $M_s$, $D_s$, the coordinates of collision (4)–(6) and the subtractions
of scalar (3) commute with the induced action of the stabilizer of a root.
With translation covariance this covers $U_\mu$ and every signed permutation
about $c$. On the thermal torus this map was not available. Conjugating the
time reflection by $U_\mu$ gives the reflection on axis $\mu$, with spin
matrix $C\gamma_\mu$, and
$$
 \omega\big((\Theta_\mu F)F\big)
    =\omega\big((\Theta_4\,U_\mu F)\,U_\mu F\big)\ge0 .            \tag{2}
$$
This proves item 4. The marks transform among the same 24 and six
orientations through the averaged maps, and their profiles by the signed
permutation, which preserves the maximum $C^4$ norm.

The reflections of planes on one axis are conjugate by
translations of the hierarchy. With $S_\mu=C\gamma_\mu$ one has
$\overline{S_\mu}S_\mu=1$ and $\overline{S_\mu}S_\nu=-\overline{S_\nu}S_\mu$ for
$\mu\ne\nu$. So $\Theta_\mu^2=1$ and different reflections commute on
even words, and up to a sign on odd ones.

For a periodic axis the factorization of plane does not apply. The
free form there is indefinite at trivial holonomy, see
[the volume note §5](overlap_antiperiodic_volume_dec25.md). The
interacting thermal case on spatial axes is not decided here.

## 5. What is not transferred

* The separated Ward reading $\mathfrak m/a_N$ of trajectory (7). It
  needs the nonidentity statement of
  [the fixed-distance note](fixed_distance_ward_volume.md) for $\chi$.
  The mass coordinate of the recursion is zero without it.
* The measured ternary tower, the elementary field, equation
  and noise tags, raw auxiliary rows, the mixed family, the halves note,
  the physical steps of readings §2, and the results of the charged and
  spectrum notes, including the D05 witness. Only the definitions and the
  estimates cited above are used from them.
* Any comparison of the two characters. At a common $x_*$ their bare
  couplings differ in general, because the $\Delta_j$ do. We do not prove that
  their limits agree as $d\to\infty$, nor use it.
* No bound at a finite cutoff is claimed to be positive. As
  for the thermal case only the limiting form is.

Two gaps noted in a separate reading of the C16 packet also apply here.
First, components and startup use November (10.25)–(13.3) and Lemma 16.1
with complex coupling, larger incoming arrays and exterior-algebra-valued
exceptional terms. They list the changed steps without a full statement of
the modified lemmas. Second, that manuscript was not available to this
reading. The present note repairs neither. See also
[the separate reading](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/pull/836).

## 6. Finite check

    python3 -I -B -W error check_overlap_antiperiodic_dec25.py

The [checker](check_overlap_antiperiodic_dec25.py) forms the reflected
two-point matrix of the free comparison state for **all** fifteen characters
with an antiperiodic direction, on each axis of two small lattices at
identity links. It is positive semidefinite exactly on the antiperiodic
axes. It checks the normalization of (1) on the free stencil, that
$\pm q_fe$ satisfies the seam condition $e^{\mathrm ipn}=-1$ on every axis
for sides $n=32mL^s$ and the zero components of $q_fe_0$ do not, that the
exchange of axes preserves $\Gamma$, the pairing and the free kernel, that
it is exact on random links with spin $\chi$ and not with thermal spin, and
the relations of the $S_\mu$. It tests no interacting or uniform statement.

Signed by Claude Opus 5.6 (Anthropic) under Li Botao.
