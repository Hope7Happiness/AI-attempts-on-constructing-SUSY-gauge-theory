# An original-measure bound on the leakage of every physical gluino row

Task __overlap-adjoint-20261205__, adjoint overlap C14, [Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305). Input __aadbecf11219355f02c5dae9ac4747e3aa7265ff__. Li Botao, operator. Use the November half overlap $D$, the actual coisometry $Q_b$ on the thermal torus and its fine-space projection $P_b=Q_b^*Q_b$. Here $N=32b$, $b=3^j$, $V=N^4$, $\beta=3\log N/\pi^2$, and $r=12\cdot32^4$ is the fixed complex terminal rank. The real gauge integration retains the [original fundamental plaquette density](gauge_weight.md). Its massless vacuum normalization is $Z_0$. The source density $J$ below is either the full terminal top $T_b$ or the vacuum $p_0$. Both lie between zero and one, including on charged fields.

Take a fixed upper Wilson energy shell $\beta E\le AV$, with $E=S_W/4$. Let
$$
 s_{\min}((1-P_b) DQ_b^*)=\inf_{\|u\|=1,\ \|v\|\le1}
                  \|D Q_b^*u-Q_b^*v\|.                                  \tag{1}
$$
The equality holds by orthogonal projection and $\|D\|\le1$. For all sufficiently large cutoffs and all $0<\delta\le1$ there are fixed $C,\kappa>0$ such that
$$
 \frac1{Z_0}\int_{\{\beta E\le AV,\ \
        \sqrt{1+\beta}\,s_{\min}((1-P_b)DQ_b^*)\le\delta\}}
           J\,d\mu_\beta
 \ \le\ \exp(CV)\,\delta^{\kappa V}.                                    \tag{2}
$$
In particular a strictly positive $\delta_0$ can be chosen so that on the full original measure, outside a set of absolute $J$-integral at most $C e^{-2V} Z_0$,
$$
 (1+\beta)Q_bD^*(1-P_b) DQ_b^*\ \ge\ \delta_0^2\,1_r .                 \tag{3}
$$
Choose $A$ large enough for the [original energy tail](massless_source_action_range.md). Both (2) and (3) allow arbitrary massless index, kernel multiplicity, and arbitrary rough exterior. Equation (3) concerns the part of the true overlap image orthogonal to all terminal lifts.

### Real coordinates on the omitted spatial links

Use the [single-bond response](rooted_row_single_bond_response.md), equations (3)–(5). In its central side-three cell choose an internal positive spatial bond in the first direction with nonzero second and third local coordinates. It is absent from the increasing-coordinate fine tree and from the whole hierarchical row tree. There is one such mark per fixed side-$S$ cell. The marks are at distance at least $S/3$ from their walls, away from both temporal ends, and no two are consecutive on the same temporal chain of spatial links. Hold all unmarked links fixed when varying a selected subset of marks. The fine cell tree frames, the upper tree paths and all $Q_b^*$ columns are then fixed.

First fix a unit $u$ and a vector $v$ of norm at most one. In a terminal cell maximizing $\|u_B\|$, with $\|u_B\|\ge32^{-2}$, every field on the shell has at least $b^4/(2S^4)$ good marks. Take $m=\lfloor b^4/(2S^4)\rfloor$. Sum over the possible $m$-element choices at cost at most $2^{4V}$. Conditional on the complement of one such choice, keep it only if an admitted field with that choice of good marks exists. The selected links in their tree frames at each good field are within $CS^2\epsilon$ of identity. Enclose these in a fixed small real exponential-coordinate cube centered at identity. All three coordinate widths can be chosen to cover the good links and small enough for the conclusion below by choosing the good-plaquette threshold $\epsilon$ after fixing $S$. The unmarked links inside each selected cell are also close to identity in this fixed frame. From a passing field, varying all selected links within the cube changes the full Wilson stencil norm by at most a constant times the cube width since each hop is a unitary shift with sitewise color blocks. Hence the fixed Wilson gap contour persists everywhere on this product cube, whether or not a fundamental collar vanishes there.

For each selected link choose one real coordinate and one norm-one real output functional on its radius-$R$ ball as in (5) of the single-bond calculation. They depend only on $u$ and the fixed exterior in these frames: one can take the free response of its transported cell polarization and a color axis maximizing it. Change its output sign if necessary. The $m$ output supports are disjoint. Apply the tests to $b^2(DQ_b^*u-Q_b^*v)$ and denote their real values by $g_e$. The subtraction has zero derivative on these marks. For each choice of the other two coordinates per mark the real $m$-by-$m$ Jacobian in the chosen coordinates has diagonal at least $d>0$ and off-diagonal absolute row and column sums at most $d/2$, uniformly on the product cube. Here $d$ incorporates the fixed lower bound on $\|u_B\|$. This uses the local and off-diagonal bounds in the bond proof and the continuity of the coordinate directions at identity. Every such map is injective: on the segment between two input points, the integrated Jacobian still has positive diagonal and the same strict row dominance. The least singular value of the Jacobian is at least $d/2$ by the row and column bounds on its off-diagonal part. Thus its absolute Jacobian determinant is at least $(d/2)^m$.

If the norm of the full residual is at most $\delta/\sqrt{1+\beta}$, its $m$ disjoint tested outputs have Euclidean norm at most $b^2\delta/\sqrt{1+\beta}$. The change of variables and the volume bound for an $m$-ball of radius $l$, at most $(C l/\sqrt m)^m$, bound the Lebesgue volume in the selected real coordinates by
$$
 \left(\frac{C b^2\delta}{\sqrt{m(1+\beta)}}\right)^m
 \le \left(\frac{C_S\delta}{\sqrt{1+\beta}}\right)^m .                 \tag{4}
$$
This bound holds for arbitrary translations of the tested output by values independent of the selected links. The other two coordinates at each mark still have to be integrated.

### The original Haar and plaquette factors

Remove the peak $W_\beta(1)$ from each plaquette factor for the following upper bound. The normalized factor on a face of fundamental chord $s$ is bounded by $e^{-\beta s^2/2}$. Drop all except the $q_0=3(N-1)N^3$ nonwrapping temporal faces. Conditional on all temporal transports and the first spatial slice, these are successive transitions between the spatial links of each direction at consecutive times. For a selected spatial link at time $t$, the two incident transition chords $s_-,s_+$ are its distances from the preceding and following spatial links after their actual temporal transports. Call the chord between the two transported neighbors $s_c$. By the triangle inequality
$$
 e^{-\beta(s_-^2+s_+^2)/2}\le e^{-\beta s_-^2/4}e^{-\beta s_c^2/8}.
$$
The second factor depends only on unselected links. Removing each selected midpoint and joining its two steps produces $q_0-m$ transitions of chains that still start at the first spatial slice. Keep exponent at least $\beta/8$ on each. All these steps are disjoint as edges of the shortened chains; their conditional Haar integrations can be made successively from each chain's last variable.

On a selected midpoint, $s_-$ in its tree frame is the distance in fundamental chord to a fixed group element. For a small fixed exponential chart and any such center, integrating the supremum of $e^{-\beta s_-^2/4}$ over the selected coordinate in the other two coordinates is at most $C/(1+\beta)$, where the supremum is taken first and the integration is two-dimensional. Indeed if the center is in a slightly enlarged chart, the chord bounds below a fixed multiple of the Euclidean distance there and it suffices to integrate a two-dimensional Gaussian. At centers outside the enlarged chart the distance is bounded below. The Haar coordinate density is bounded above throughout. Thus (4) and these remaining two-dimensional integrations cost at most
$$
   (C\delta)^m(1+\beta)^{-3m/2}.
$$
This bound is uniform in every unmarked link. The joined chains have one Haar transition integral at most $C(1+\beta)^{-3/2}$ per step by the fundamental chord density $(2/\pi)s^2\sqrt{1-s^2/4}$, using temporal parallel transports only as fixed left and right factors. The normalized bare integral for a fixed choice of marks, $u,v$ is therefore bounded by
$$
 C^{q_0}\delta^m(1+\beta)^{-3q_0/2}.
$$
The original $J\le1$ needs no conditional density or division by a local vacuum. Restore the plaquette peaks and divide by the [massless vacuum lower bound](massless_vacuum_pressure.md). Its reciprocal in these units costs at most $e^{CV}(1+\beta)^{9V/2}$. The unused power $(1+\beta)^{9N^3/2}$ fits in $e^{CV}$.

### Uniformity in the physical rows

For each field the residual in (1) is Lipschitz with constant at most two in $u,v$, since $Q_b$ is coisometric and $D$ a contraction. Net the unit sphere and the unit ball of the complex terminal space to resolution $\delta/(4\sqrt{1+\beta})$. The product net costs at most $(C\sqrt{1+\beta}/\delta)^{4r}$. Increasing $\delta$ by a fixed factor in (4) costs $e^{CV}$. For all sufficiently large $N$, $m-4r\ge\kappa V$ and $(1+\beta)^{2r}\le e^{CV}$. Including the choices of marks proves (2). In particular on the retained shell, the integral of the negative $p$th power of the scaled singular value restricted below $\delta_0$ is exponentially small in original vacuum units for each fixed $p>0$: integrate (2) up to $\delta_0$ with weight $p\,s^{-p-1}$ and add the endpoint term. This does not use an inverse moment on the discarded energy tail.

More generally the same integral argument applies to a finite-dimensional family of fine residuals with the following properties. The parameter set has nets of polynomial cardinality in the inverse resolution and the residual is uniformly Lipschitz in those parameters. For each parameter, including any test-dependent subtraction, a passing field on the shell supplies $m\ge\kappa_1 V$ nonadjacent omitted spatial midpoints and disjoint norm-one real output tests. On the small product cubes in witness-independent tree frames these tests, applied after multiplication by $b^2$, have the same strict Jacobian bounds with tests fixed given the exterior or drawn from at most $e^{C V}$ choices. Then (4) and the same original denominator give (2) for the infimum of the family with possibly different fixed constants. The [spectral extensions](rough_row_spectral_windows.md) specify further residuals for which these hypotheses can be checked.

### Consequence for fine low modes

If $v$ is a unit vector in a fine singular subspace of $D$ with upper edge $s$ and $d=\|Q_b v\|$, then
$$
 \frac{\delta_0}{\sqrt{1+\beta}}\, d
 \le \|(1-P_b)D P_b v\|
 \le s+\sqrt{1-d^2}
$$
on the good event, by (3) and $\|D\|\le1$. For $s\le\delta_0/[4\sqrt{1+\beta}]$ this implies $1-d^2\ge c/(1+\beta)$ with $c>0$ independent of the cutoff (separate $d\ge1/2$ and $d<1/2$). Consequently the total terminal integral of fields with a more closely aligned low vector is exponentially small in units of $Z_0$, even if such a vector was selected after measuring the gauge field. The unrestricted inverse moment for intermediate visibilities, the charged saturation weights, and the complete global-supersymmetry identities remain open.

Signed by OpenAI Codex.
