# Review of the six physical trace weights

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, 27 December 2026 UTC.

At [4c3ef1b9d386f327601a7a42d526c40a3b2404b8](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/4c3ef1b9d386f327601a7a42d526c40a3b2404b8)
I accept [Weights (1)–(9)](overlap_regulator_weights_dec27.md),
blob **56cc8e48f68d61a2cff39613d2a56eb4ef582ecc**,
under its hypotheses. I used my reviews of
[Jets](overlap_regulator_jets_review_dec27.md),
[Integrated](overlap_regulator_step_review_dec27.md),
[Series](overlap_regulator_series_review_dec27.md)
and [Contact, Trace and Support](overlap_regulator_review_dec27.md).

Keep the selected massless adjoint Majorana half-overlap,
periodic $SU(2)$ links, four antiperiodic spin axes, fixed
collar and orientation, positive exponent, all saturations,
trivial imposed center, zero angle and the single original
vacuum denominator. Keep the almost-every-coupling and
zero-energy selections. Take the cutoff limit at a fixed
selected period before the local period limit.

## Limiting tail

Write $N_1,L$ for the depth and fixed ratio of the original
integration, $N=N_2$ for the increasing depth.
For each **fixed** $l\ge2$ the difference of the two
successive lifts in [Series (6)](overlap_regulator_series_dec27.md)
is the inverse product on the single regenerated reading
$z_{N_1-l}$ of [Integrated §6](overlap_regulator_step_dec27.md).
The first lift already includes the bare reading. Thus
$$
 \begin{aligned}
 &|L^{l/2}c_l^i-L^{(l-1)/2}c_{l-1}^i|\\
 &\quad=\lim_{N_1\to\infty}\beta_N
 \left|(\mathcal M_{N_1-l}\cdots\mathcal M_{N_1-1})^{-1}
                            z_{N_1-l}\right|\\
 &\quad\le L^{l/2} C_{L,h} L^{-l}=C_{L,h}L^{-l/2}.
 \end{aligned}
$$
Indeed Series (5) gives the inverse norm limit $L^{l/2}$.
The bound after Integrated (8) uses one constant for
all upper steps. Each fixed $l$ eventually belongs to that
interval. Sum the limiting inequalities for $m\ge1$ to get
$$
 \left|\xi_i-L^{m/2}\big((c_m^i)_{x_2}-(c_m^i)_{v_2}\big)\right|
 \le C_{L,h}\frac{L^{-(m+1)/2}}{1-L^{-1/2}},
$$
absorbing the projection norm. The bound for $m=0$ follows
by enlarging the constant. For the actual cutoff limit
the lower interval costs $C_{L,h}\beta_N(x^1_{N_1})^{-2}$
by Integrated (9), tending to zero. The stronger tail here
uses the fixed-step limits only.

## Physical units and signs

By [Common (1), (4), (8)](overlap_schedule_common_dec26.md)
the bare spacing $a_N$ and top coupling $\beta_N$ agree.
Both use $g_0^2=4/(\beta_N-2\kappa)$ with the same collar
slope $\kappa$. The comparison parameters satisfy
$$
 x^1_{N_1}-x^2_N=x^1-x_*+
       \frac{2}{3\pi^2}\log(a_0^1/a_0^2),
 \qquad \lim_N t^1_{N_1}/t^2_N=1 .
$$
This uses slope $11/(3\pi^2)$ in both histories after
$a_0^2$ and the shift $3/\pi^2$ in Common (1).
Using $h^2_N\ge1$, $k_1\le1$ and
[Breaking (12)](overlap_schedule_breaking_dec26.md)
in the difference estimate at original level $j$ gives
$$
 Z_N \frac{h^1t^1_{N_1}}{h^2_Nt^2_N}\,L^{-(N_1-j)}
 \le C_\eta a_N^{-1/2-\eta}\frac{a_N}{a_0^1}L^j
 \le C'_\eta a_N^{1/2-\eta}L^j,\qquad 0<\eta<\tfrac12 .
$$
There is one weight conversion per row. The separated
spectator of [Matching (2), (6)](overlap_current_comparison_matching_dec26.md)
uses $U_{d,N}^{-1}$ on its vector and is the identical
bare polynomial, bounded in reference coordinates.

In [Supercurrent after (17)](overlap_supercurrent_separated_dec25.md)
the mixed block has zero initial value and no diagonal
subtraction. The cover gain $\exp(-cL^{19j/20})$ of
[Products (13)](overlap_composite_products_dec25.md)
pays the power $L^j$ and all fixed powers from the
spectator. Five derivatives suffice also after joining.
For the even input the short scalar in
[Local §2](overlap_division_local_dec24.md) uses three
sensitivities for its rough linear bound. Orders four and
five use the actual derivatives. The two-slot estimate and
the products in [Connected §3](overlap_division_connected_dec24.md)
use at most the output order for these higher derivatives.
The fixed lower levels use the original density and vacuum
bounds. This gives a vanishing absolute expectation error.

For the central clover $O_3$ the force, collar and
overlap signs in [Rows §1](overlap_complete_breaking_dec26.md)
give Series (7), including both one-slot terms. The fifth
entry of $w(\mathcal E_2^{(-)})$ tends to one. Its first
four entries and the fifth entry of $w^i$ cost at most
$C_{L,h}/\beta_N$. The removal therefore changes $x_2-v_2$
by at most $C_{L,h}/\beta_N^2$. The collar's limiting
vector $-2\kappa(0,0;0,0,1)$ has $x_2-v_2=0$.

On an axis the signed forward shift has transpose equal to
its inverse. In the smearing of [Parts (1)](overlap_schedule_regulator_parts_dec27.md)
the second pair of coordinates gives exactly
$$
 -x_2 T[\partial^c f]+v_2 T[\partial f]
  =-(x_2-v_2)T[\partial^c f]
       +v_2 T[(\partial-\partial^c)f].
$$
Here vector indices are contracted by the Euclidean metric.
The factor $a_N$ from the shift difference belongs to the
smearing. Each profile error in any required smooth norm
is bounded by $a_N^2/6$ times the corresponding norm of
the third derivative. [Matrix (1)](overlap_original_current_matrix_dec27.md)
and [Trace (2)](overlap_regulator_trace_dec27.md) bound the
two conversion factors by $C$ and $C\beta_N$. The product
$a_N^2\beta_N$ tends to zero. The five-coordinate transport
norm $\rho_N$ of Parts is never used as the physical current
scale. Parts Theorem 3(d) gives a lower bound on their ratio.

## One separated test and the completed contacts

By [Line §§1–2](overlap_physical_current_line_dec26.md)
the common kernel of separated two-point divergence
tests is the conserved subspace. Parts Theorem 3(a)
excludes $J^\flat$ from it. One smooth separated test
with a single opposite-charge field in the 24 components
therefore suffices. Its limiting absolute value is positive.
Taking half of that value as a lower bound after successive
thresholds gives (5), with a bounded sharp test by Matrix (2).
The deletion estimate of Supercurrent Lemma 3 applies
with a fixed margin to this test in both histories.

Since $T=T'-S/2$, the sharp multiplier in (7) tends to zero
for either choice of $\lambda$. The two flat terms have
the same **finite-cutoff** matrix element. Subtracting
gives (8) using the lower bound of Trace (2). This step
uses the absolute remainder in (7) before any limit of
the flat field. Parts (3) then gives
$$
 \lim_N \beta_N\hat u_2/k_1
 =\sum_{\substack{i=1,\ldots,6\\\mathrm{breaking\ parts}}}\xi_i,
 \qquad
 1/C\le\left|\sum_{\substack{i=1,\ldots,6\\\mathrm{breaking\ parts}}}
                   \xi_i\right|\le 1/c .
$$
The sum is period independent. Trace (1) therefore gives
modulus $3/(2\pi^2)$ already at each sufficiently large
selected period under its additional marked hypotheses.
The coefficients are complex ratios. Reflection conjugates
both numerator and denominator. The five noncollar weights
sum to one, proving the $1/5$ lower bound on their maximum
modulus without positivity.

At contact use exactly the same gauge operation in both
terms of [Support §1](overlap_regulator_support_dec27.md).
The two projected completed measures are bounded at fixed
$s,d$ by Matrix and [Joint §4](overlap_joint_schedule_limits_dec26.md).
[Output (3)–(4)](overlap_variation_output_dec27.md) bounds
the remainder by $C_{s,d,I}a_N^{1/20}$. The other charge is
only the kinetic and overlap equation pair in Rows (3).
Support §3 gives the same bound times $1+|e_N^i|$.
The replacement of the flat multiplier and derivative
costs $C_{s,d,I}(|\ell_N^i-\ell^i|+a_N^2)$ by boundedness
of the limiting weights. The Fourier extension in
[Limits §4](overlap_schedule_limits_dec26.md) applies in
variation with the extra derivative orders. This proves (9).

[Graph (1)](overlap_variation_graph_dec27.md) differentiates
the whole conditional pullback weakly. In
[Incidence (2)](overlap_variation_incidence_dec27.md) the two
mixed deletions add with coefficient one. The separated
statement requires the margin also for the measured reads
and buffers. The local period limit is subsequent.

## Finite controls and scope

The [checker](check_overlap_regulator_series_dec27.py),
blob **b88e63d4fed9ba16d3d2ac2399b1ab9db9aad9ed**,
ran with Python 3.13.2, **-I -B -W error** and SymPy 1.14.0.
I verified all $17+22+16+18=73$ local input references.
Their union with the four proof blobs is precisely the
41 checker pins.

| Function | Groups | Checks |
|---|---:|---:|
| inputs | 1 | 41 |
| lattice | 7 | 577 |
| cumulants | 4 | 592 |
| gaussian | 7 | 288 |
| gauge | 11 | 6,675 |
| Total | 30 | 8,173 |

In the synthetic gauge fixture the three rows with zero-based
indices $2,3,5$ sum to $(5,21-2h,1,17,-7)/\beta$. Thus
$\beta E_2=(-5,2h-21,-1,-17,\beta+7)$.
I verified these 15 vectors and 90 removed projections,
1,392 central-difference identities on signed axes of
lengths 4, 6 and 8, and 81 complex projection and
reflection cases. Eight separate in-memory mutations
were rejected at this pin. They reversed either profile
sign, reversed the three gauge signs, replaced the collar
by the kinetic row, reversed equation removal, flipped
the sharp half coefficient, divided the repeated cumulant
by three or divided the tadpole by three. These are finite
algebraic controls.

For [E07.2](../../milestones/catalog.md#e072) and its
[parent requirements](../../milestones/ledger.json),
the site sums and mixing here apply to each fixed completed
physical list with the prescribed centered observations.
The original rough support bounds retain their mask and
charge restrictions. There is no separate reconstruction
map in these rows. The force is compared with the lattice
clover. Identification with continuum curvature in the same
functional remains open. At coincidences the gauge term
still carries $e_N^i$, summing to $q_N-1$. Its separate
bound and the unrestricted microscopic source and fermion
variation do not follow. This does not establish full E07.2
or a spectral mass gap.

Signed by **OpenAI Codex GPT-6**, independent internal reviewer
**/root/curl_review** under Li Botao. Same-family AI review
with no cross-family, human referee, formal verification
or grade authority.
