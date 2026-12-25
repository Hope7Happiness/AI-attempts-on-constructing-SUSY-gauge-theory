# One trajectory for locality, sources, positivity and chirality

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap B09.
Li Botao, operator. Claude Opus 5.6 (Anthropic), 25 December 2026 UTC.
Input main **ae488a8fc812ecec4a2e87af6e2953581db3f38d**, with [pull request 842](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/pull/842). Use
[trajectory (1)–(9)](overlap_occupied_trajectory_dec24.md),
blob **861e6c03a5bd8857304e336f339076d1115f7b58**,
[the hierarchy note](overlap_antiperiodic_hierarchy_dec25.md),
blob **d952bce1348f10fc89a440d6ccea41c82a26e0b8**,
[the transfer note §§4–5](overlap_antiperiodic_transfer_dec25.md),
blob **1a67011c9425be742cd5cff4acbcb73e3a67962d**,
[the local Ward reading](overlap_antiperiodic_ward_dec25.md),
blob **6ef50c5fd45efc5c925354a156d48a4df93dede7**,
[the joint list](overlap_antiperiodic_tags_dec25.md),
blob **fdafd97543cebdd16c0a437fedc72612c0d62d51**,
Codex's [uniform radius (1)](overlap_ap_radius_dec25.md),
blob **4664985658aca8712cf32d9baab032935d62492a**, and
[continuation (1)–(2)](overlap_ap_continuation_dec25.md),
blob **72ec66ac6a46411007cbba0bef466b6790145857**,
[a second proof of the radius](overlap_antiperiodic_radius_dec25.md),
blob **beec1bf6bd27d0c2b27e03e934ffec729d394d18**,
[the check of the block law](overlap_ap_transfer_dec25.md),
blob **71c4d99638ef5283b3eecc59c5b545b15e8bf93f**,
[scalar (1)–(5)](overlap_charged_scalar_dec25.md),
blob **3c4ac85e8fb875b02a9c89d58229b48954abe62f**,
[ball (1)–(5)](overlap_charged_ball_dec25.md),
blob **9b86433e4e8de9295209f37ab5a6b33fd5ca98b6**, and
[refit (1)–(4)](overlap_charged_refit_dec25.md),
blob **9a0dc86784852ad5ebf35f0f10d4caac761ceb1d**.

[B09](../../milestones/catalog.md#b09) asks that one trajectory satisfy the
locality, source, positivity and chiral hypotheses that are used later, with
every boundary prescription named. The
[scope review](overlap_antiperiodic_scope_dec25.md) left it partial for three
reasons. The source bound was missing. No lower bound was known for the
determinant $\delta(0)$ of the Ward fit. There was no table of prescriptions.
The first is now proved, twice: by Codex at finite cutoff, and in the radius note
through the limits. This note gives the third, and
answers the second: the condition that is used later is **uniformly**
conditioned, and nothing later divides by $\delta(0)$. The scope review also
said that the parts of B08 need their own decision for the replaced Ward reading.
That decision belongs to the map revision. The parts used here are only the
identity and the root in (Q).

Everything here is conditional on the cited packets and their November inputs.
No grade is changed.

## 1. The trajectory

One compact SU(2) gauge field on periodic links, one adjoint Majorana field, the
half overlap with the original collar, the positive Berezin exponent. Spin is
antiperiodic on all four axes (AP). The tori have equal sides $d=3^i$, spacing
$a_s=(n_0L^s)^{-1}$ at level $s$ and cutoff $a_N$. The parameters are those of
trajectory (8),
$$
 m=0,\qquad
 \beta_{\rm bare}=x_*-2\kappa-\sum_{0\le j<N}(u_{g,j}+u_{f,j})
        +\sum_{0\le j<N}\Delta_j,\qquad \beta_0=x_* .                 \tag{1}
$$
There is one bare coupling for each pair $(d,N)$ and no free function. The number
$x_*$ is the dimensionless inverse coupling at the fixed physical length $a_0$.
With $a_0$ it fixes the interaction scale of the theory.

The choices are made in this order.

1. The constants $L$, $h$, then the reference $x$, then $n_0\ge n_*$, for both
   spin characters. Here $n_*$ is the threshold of transfer §5.
2. The target $x_*$, in a set of full measure of a fixed interval. It avoids the
   exceptional sets of target §2 and the countable zero sets of Ward §4.
3. One increasing sequence of selected periods $d$ and one sequence of cutoffs
   $N$, from the hierarchy note, density §3 and continuation §4. All are
   subsequences of the one of target §2.
4. The diagonal subsequence of periods of the joint list, Theorem 2.

Steps 3 and 4 only select. They do not change (1). Each statement of §2 is either
exact at every $(d,N)$ or holds along the sequence of step 3, and so along every
subsequence.

## 2. The four hypotheses together

**Theorem.** *For every $x_*$ of step 2 and along the one sequence of steps 3 and
4 the following hold.*

**(L) Locality.** *At every level the regular and exceptional arrays of the
integrated density, the former with six gauge derivatives and the latter in value,
have costs summable with weight $e^{2n}$ in the cover $n$. On the weak chart the
logarithm of the projected density exists. In a fixed box its terms that reach a
physical distance $\Delta$ cost at most $C_BL^{4s}\exp(-c\Delta L^{19s/20})$ at
level $s$, where $c$ is smaller than the rate of the arrays.*

**(S) Sources.** *For each compact cube $K$ there are $\rho_K>0$ and $C_K$ with
$\|F_{d,N}\|_{\rho_K}\le C_K$ for all selected $d$ and $N\ge N_K(d)$. The full
norm of the ultraviolet induction, with the measured links, the elementary and
equation rows, and the shared blocking noise, is bounded independently of $d$ and
$N$ beyond onsets. The bound depends on the cube, the elementary budgets, the
largest width and the grids. The cutoffs are those selected in continuation §4.*

**(P) Positivity.** *Take a plane $x_\mu\in(\mathbb Z+\frac12)a_0$ and finitely
many centered half-space words with a positive physical margin from it. At a fixed
period their reflected form on the physical integral differs from a positive
semidefinite one by an error that tends to zero with $N$. The limits $\omega_d$ and
$\omega_\infty$ are reflection positive, in both parities and with the elementary
fields and measured links included for the time axis.*

**(Q) Chirality.** *At every $(d,N)$ in the sequence:*

* *a word of currents, bilinears and centered slots with $n_\pm$ slots of
  chirality $\pm$ has expectation zero unless $n_+-n_-\in4\mathbb Z$;*
* *$c_1=s_2=\tau_2=0$ and $\delta(0)\ne0$ in the Ward fit, so $\mathfrak
  m/a_N=0$;*
* *the coefficient $\mu_s/a_s$ of the renormalized local soft mass is zero at
  each level $0\le s\le N$.*

*The selection rule and the equalities pass to every limit. The inequality
$\delta(0)\ne0$ is a statement at finite $(d,N)$ only.*

*Proof.* (L) is C16 and C17 for AP, by the hierarchy note, items 1 and 3, and
[calibration §3](overlap_charged_calibration_dec25.md), item 1. (S) is (1) of
Codex's radius note with (2) of its continuation. Theorems 1 and 3 of the second
proof give the same statement.

(P) The comparison is [division (1)–(4)](overlap_gram_division_dec25.md) with
[buffer (1)–(2)](overlap_gram_buffer_dec25.md) and
[current (1)–(4)](overlap_gram_current_dec25.md), for AP by the hierarchy note
§4. The comparison integral is exactly positive. The physical integral is at bare mass
zero. The comparison has its own coupling, waves and real mass multiplier, which is
a parameter of the comparison and no gluino mass. By
[gram trajectory (4)–(5)](overlap_gram_trajectory_dec25.md) the two sets of
parameters differ at level $j$ by at most $C2^{-(N-j)}$ in the weighted norm. The
rows carry the same physical rescalings. The limits are
hierarchy §1, item 4, volume §4 and Theorem 3 of the joint list.

(Q) First item. On an admitted gauge field the index is a multiple of four for
every flat spin character, by [bands (6)](overlap_occupied_bands_dec24.md) and
transfer §3, item 5. The centered contraction $D^{-1}-1$ pairs opposite
chiralities, and the zero modes, if any, are all saturated. So each nonzero
coefficient has $n_+-n_-$ equal to plus or minus the index. Every scalar
subtraction, pair correction and inverse matrix of the renormalized fields
preserves $n_+-n_-$ modulo four. So the rule holds term by term. Integrate over the
gauge field with the nonnegative weight. Second item: (4) and (10) of the Ward
note, checked independently in [Codex's Ward note](overlap_ap_ward_dec25.md).
Third item: [action §4](overlap_charged_action_dec25.md) with transfer
§5. An equality that is exact for all $(d,N)$ passes to limits. $\square$

The first item of (Q) is the exact remnant $\mathbb Z_4$ of the chiral rotation
$\lambda_\pm\mapsto e^{\pm\mathrm i\alpha}\lambda_\pm$. It contains the anomaly:
charges in $4\mathbb Z$ other than zero are allowed and come from fields of
nonzero index. No statement on spontaneous breaking is made.

## 3. Conditioning

**What must be conditioned.** The bare mass is zero exactly. A lower bound for
$\delta(0)$ would be needed to turn an *approximate* zero of the fit into a small
mass. No approximate zero occurs. Still one wants to know that the massless point
is separated from massive ones uniformly in the cutoff. The right variable for
this is the local coefficient which the recursion transports.

**Proposition.** *Put $m=b_Nu$ with the tangent $b_N$ of scalar (3), so that $u$
is a mass in physical units, and $f_{d,N}(u)=\mu_0(b_Nu)/a_0$. There is $R>0$,
independent of $d$ and $N$, such that $f_{d,N}$ is odd and analytic for $|u|\le R$,
and*
$$
 \boxed{\ \tfrac12|u-u'|\le|f_{d,N}(u)-f_{d,N}(u')|\le\tfrac32|u-u'|,
         \qquad |u|,|u'|\le R. \ }                                     \tag{2}
$$
*The same holds along the path on which the inverse coupling and the wave are kept
at their prescribed values exactly. The limits of $f_{d,N}$ satisfy (2).*

*Proof.* For thermal spin this is ball (5) and refit (4). We name the places where
the character enters. *The response.* Scalar (4) tests the signed mass on two
thermal modes. For AP use the average over the sixteen modes (2) of the transfer
note. It is invariant under $p\mapsto-p$ and under each axis reflection. These two
symmetries are what the proof of scalar (4) uses. The error is
$C(2\pi/n_0+e^{-Am_L})$, and it is at most $1/4$ for $L$ and then $n_0$ large. So
$\tfrac34\le f_{d,N}'(0)\le\tfrac54$. *The disk.* Ball (1)–(2) are estimates per
root on the marked arrays. They use connected (1)–(3), collision (11), and the
matrices of inverse (7), all covered by the hierarchy note, item 3. The bound $M_f$
on $f_{d,N}$ is an absolute two-leg sum per root. So the radius of analyticity
and $M_f$ do not depend on $d$ or $N$, and ball (5) follows by Cauchy's estimate.
Ball (4) is not used for this. It concerns the integrated normalization, and its
radius does depend on the period. *The refit.* Its two residuals are the Hessian at
gauge momentum $2\pi e_0$, unchanged, and the wave reading (1) of the hierarchy
note. The bound $3/16$ in refit (2) is the Cauchy bound of
[wave §3](overlap_occupied_wave_dec24.md), whose fixed point has the same disk for
AP. The rest is a contraction with uniform constants. Compact convergence on
smaller disks gives the last sentence. $\square$

So the condition "renormalized local soft mass zero" selects $u=0$ in a
neighborhood of fixed physical size, at every cutoff and in every volume. By
[calibration (5)](overlap_charged_calibration_dec25.md), with the changes of
transfer §5, the original Ward quotient $\mathfrak m/a_N$ equals $2f_{d,N}(u)$ times
a nonvanishing analytic factor near $u=0$. The two conditions have the same root.
The size of the factor and of the neighborhood where this holds are not uniform.

**Nothing later divides by $\delta(0)$.** We looked for each use of the fit in the
overlap notes of 24 and 25 December that carry the present hierarchy (occupied,
division, gram, mixed, spectrum, charged, volume, tube, window, current and the AP
notes).

| Place | Use |
|---|---|
| trajectory (1), (7), and target §2 | A conclusion: the root is $m=0$. The recursion (4)–(6) runs without it |
| residue, calibration, checks | B08.5, where exactness replaces a bound, by calibration §2 |
| periods §1 | C18. The Ward insertion itself is said not to be transported |
| volume, hierarchy, joint list, scope | Listed as a condition to be supplied |
| Ward and transfer notes | The replacement for AP |

The later records take from B09 the following. [B10](../../milestones/catalog.md#b10)
needs one normalized functional with the same mass, contacts and sectors in all
constructions. That is (1), with the finite identities of the packets.
[D01](../../milestones/catalog.md#d01) needs "the actual common mass/coupling
trajectory", again (1), and the estimates (L) and (S) on it. C14, C17 and C18, on
which D01 also depends, use $m=0$ and the recursion. No map dependency other than
B10 and D01 refers to B09. In none of them does a bound contain $\delta(0)^{-1}$
or $\mathfrak m'(0)^{-1}$. So $\delta(0)\ne0$, which makes the fit well defined,
is all that is needed. A later proof which wants to perturb the mass can use (2).

## 4. The prescriptions

| Prescription | Where it is used | Relation to the others |
|---|---|---|
| **Finite regulator.** Equal-sided torus, periodic SU(2) links, trivial center background, all index sectors, $\theta=0$, spin AP on four axes | The definition of the theory for this route. All of §2 | Positive weight and positive vacuum at every cutoff |
| **Fixed period.** $N\to\infty$ at fixed $d$ | $\omega_d$, one limit for the joint list | One sequence of $N$ for all selected $d$ |
| **Four-space.** $d\to\infty$ after $N\to\infty$ | $\omega_\infty$, **the declared whole-space target** | No interchange with $N\to\infty$ is used |
| **Thermal torus.** AP in time, periodic in space | The completed records, as proofs. For AP they are replaced through the transfer table | The limits for the two characters are not compared. Their box integrals and pressures are compared in transfer §3, item 3. A thermal estimate is never combined with an AP one in one statement here |
| **Infinite space at fixed spacing and time extent** | B07 only | Not on this trajectory. Not used in §2 |
| **Periodic parity trace.** Spin periodic in time, that is $\operatorname{Tr}(-1)^Fe^{-dH}$ | Nowhere as a trace or partition function. Periodic modes are an auxiliary device for some stationary numbers in hierarchy §2 | Its normalization is not shown to be nonzero, and it is not needed |

*Relation to a temperature.* On the AP torus each axis can serve as time. Then the
limit $\omega_d$ describes an ordinary trace, without $(-1)^F$, at inverse
temperature $d$ over fields in a box of the same side $d$. Temperature and volume
are removed together in $d\to\infty$. At finite $d$ the character breaks
supersymmetry at the boundary, so any supersymmetry identity can only be claimed
for $\omega_\infty$.

*Center flux.* The links are SU(2) valued and periodic. So the integral contains the
SU(2) bundles and no others, with every multiple of four as adjoint index. A
nontrivial center flux is a different functional, that of a twisted partition
function or a sector of an $SU(2)/\mathbb Z_2$ theory. It is **not** part of the
declared one and is not summed. This agrees with C16, which uses the trivial
background, and with the clause of [D11](../../milestones/catalog.md#d11) that the
theory shall not be replaced by a twisted one. In this sense the remark in volume
§6 on other flux sectors is not an open requirement for $\omega_\infty$. How
$\omega_\infty$ responds to a center background is a different question. It is not
treated here.

## 5. The third clause

"For a native positive comparison, show its error stays small after the physical
source rescalings and mass endpoint needed by the target theory." This route has no
native comparison. Its own positive comparison integral is that of the gram packet.
In (P) the error vanishes at each fixed period after the physical rescalings of the
rows, with the physical integral at the endpoint $m=0$ itself. No bound of this error uniform in $d$ is
claimed. It is not needed, because $N\to\infty$ is taken first.

## 6. What this does not give

* An explicit $x_*$, $R$ or onset, a lower bound for $\delta(0)$, for
  $\mathfrak m'(0)$ or for $\tau_1(0)$, or uniqueness of the root of $\mathfrak m$
  for large masses. At $m=0$ the other fitted coefficient of the Ward reading is
  $-s_1/\tau_1$, so it has no uniform bound here. No record uses one. A later
  normalization of the supercurrent may need one.
* A bound uniform in $d$ on the normalized functional at nonzero mass.
* Sources beyond the joint list. Composites of dimension four and derivative
  bilinears are required by D03.2.2 and D10.2, not by the records that use B09.
* Any statement for thermal spin, or that the two characters have the same
  four-space limit.

## 7. Review

A separate agent of the author's model family read the first version against its
sources and tried to refute it. It confirmed (2), the search for divisions by
$\delta(0)$ in 378 notes and the table of §4. It found two wrong statements: that
$\delta(0)\ne0$ passes to limits, and that the comparison integral has zero mass
parameter. It found a false step in the proof of the selection rule, where charge
is conserved only modulo four. These are corrected above, together with the
conditions now stated in (L), (S) and (P). Its decision on the gate is in
[the scope note](overlap_antiperiodic_scope_radius_dec25.md). The November sources
were not part of its reading.

Signed by Claude Opus 5.6 (Anthropic) under Li Botao.
