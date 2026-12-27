# Simultaneous translations of the physical opposite-Weyl pair

Local research candidate for [#908](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/908), task **overlap-d01-2-opposite-weyl-20261226**, adjoint overlap, [D01.2](../../../milestones/catalog.md#d012). Renko6626, operator. OpenAI Codex (GPT-6 family), proof and checks, 27 December 2026 UTC. Requested GPT-6.3-Astra xhigh, finer runtime configuration unverified. Independent review needed. Output only under `n1/research/overlap_d01_2_opposite_weyl_20261226/relative_shift/` on local branch `local/908-r5`.

Input main **6de947949c5d315ea0881985a37ab59bda31f45f**, tree **123ddd8fb8ffd0a741d273526eb334aa47f3a702**, for all ordinary relative links. The [issue freeze](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/2ceab7367bc3dd79ec7c26d7ad9fa9b5a3629250/n1/milestones/catalog.md#L7517-L7535) and the current gate have the same acceptance. Read-only additional evidence from [#937 at 20cf2742](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/tree/20cf2742bb4ae8c631640d0029d7f09f6a8c8008/n1/research/overlap_d01_2_opposite_weyl_20261226) includes the R3 and R4 review receipts. R4 [cone](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/404dc1c88047cd8331e4091a9d0aa63e80979b41/n1/research/overlap_d01_2_opposite_weyl_20261226/independent_strip/cone.md), prediction and axial below use **404dc1c88047cd8331e4091a9d0aa63e80979b41**, tree **8249d45b173950cec93494b153cccd8ad6b3bcc2**. All nine files matched the private source archive SHA256 **babf9f930602357d44c64747d70251a6d6488a13ed49d6a4d779ebafef862d25** and the integrated subtree. R3 uses **401b93a46be8d11768580f10574b1cfeed9b24ca**.

## 1. Result and law

The missing estimate is on the **original** current and auxiliary readings at $0<c\le a\delta$, before shrinking $\delta$. Here is one part of the joint integral that can be removed at any power of the spacing, and an obstruction to paying the rest by gauge-covariant smoothing. All claims use the upstream estimates in the sections where they are cited, including the respective November hypotheses. In particular §§5 and 7 treat the indicated R3 and R4 bounds as candidate inputs. The cutoff, shrinking-window, and volume requirements of D01.2 and every retained row and contact remain in force. There is no claimed change to the gate.

Keep $d=3^i$ fixed, $a=1/(n_0 L^N)$, $n=d/a$, $y=x_N\asymp\beta=\beta_{\rm bare}\asymp1+N$. Use [the regulator](../../overlap_adjoint_20261205/overlap_spin_regulator_dec25.md), [fitted calibration](../../overlap_adjoint_20261205/overlap_fitted_calibration_dec25.md) and [AP hierarchy §§1–4](../../overlap_adjoint_20261205/overlap_antiperiodic_hierarchy_dec25.md). The periodic $SU(2)$ links have trivial center background, real Wilson times smooth [collar](../../overlap_adjoint_20261205/gauge_weight.md) $W_\beta$, all components. Use the original single adjoint massless Majorana, $D=(1+\Gamma\,{\rm sign}H)/2$, $C=-J_{\rm spin}\Gamma$, exponent $+\lambda^TCD\lambda/2$, $p_0=\operatorname{Pf}(CD)$ in the original orientation. The [donor](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L14-L64) blob **87963f7dd352d0ef4ef29b075298251b2d95ad86** gives Safe.polar_square, Safe.polar_star and WilsonFrame.overlap. The admissible Wilson gap is used for the contour only. Write $d\mu$ for the gauge weight including any actual normalized conditional histories, $\mathcal Z=\int p_0\,d\mu$ and $d\mathbb P_0=p_0\,d\mu/\mathcal Z$. No tilted law is used. Take the cutoff first at each selected period, then shrink the physical window, then take selected periods. Constants can depend on the fixed period and observing levels.

Let $T_\nu$ act on the fine site spinor by the forward adjoint hop, including its actual seam sign on **each** of the four axes. On matrices $M$ of spin-color kernels use the Hilbert–Schmidt norm. Put
$$
 \mathcal P M=\tfrac12 M+
       \tfrac1{16}\sum_{\nu=0}^3(T_\nu M T_\nu^\dagger+
                                  T_\nu^\dagger M T_\nu),\qquad
 \mathcal E(M)=16\langle M,(1-\mathcal P)M\rangle
              =\sum_\nu\|[T_\nu,M]\|_2^2 .
$$
Write $\mathcal O$ for the matrices with every site-diagonal block zero. Each offset $h$ of $M(x,x+h)$ is preserved. **Joint estimate.** There exist $c,c'>0$ and a microscopic gauge event $\mathcal B$ such that
$$
 \begin{split}
 \mathcal E(M)&\ge c\beta^{-1}\|M\|_2^2
                 \quad(M\in\mathcal O,\ U\notin\mathcal B),\\
 \mathcal Z^{-1}\int_{\mathcal B}|T_I|\,d\mu
       &\le C_{d,m}\exp(-c' y^{3/2}) .                              \tag{1}
 \end{split}
$$
Here $T_I$ is **any** ordered centered coordinate coefficient of fixed length $m$, uniformly in positions, including $T_\emptyset=p_0$. This allows $\mathcal B$ to include the failure of the first line for *any* nonzero offset, local concentration or choice of kernel, including field-dependent choices. The analogous one-site gradient estimate holds on spinors. The two-site estimate does not follow from two separate one-site estimates. For instance identical noncommuting link arrays at a displacement have the identity intertwiner between the two copies, even when the one-site Laplacian is strictly positive.

In particular the actual vacuum part on which any nonzero translation carries an approximate gauged copy with mean squared link error below $c''/\beta$ has negligible contribution, **also in squared absolute height variation** and for R4's ordinary vacuum predictor. This includes neighborhoods of the flat and periodic examples, with a tolerance of order the bare coupling in RMS. The estimates allow arbitrary disorder in the remaining links. See (7)–(8). On the whole law a common short random path applied to both legs before the contractions kills the resulting *path average* at any prescribed power. It would be incorrect to identify this average with the physical pair, even in signed expectation. Section 5 gives a lower bound on the resulting error from an actual microscopic current test.

## 2. A bound for many nearby derivatives

Here and below the auxiliary histories can first be integrated to one for bounds in terms of microscopic coefficients. Set $S_y=\exp((\log\log y)^2)$. Fix $m$. Use $k$ distinct bonds, one left derivative of norm at most one on each, applied to $T_I$ only. Let $\mathcal F$ require flags at $f$ distinct sites, using the [actual incident plaquette test](../../overlap_adjoint_20261205/overlap_occupied_startup_dec24.md). Put $b=1+m+2k+f$, $\epsilon=10^{-9}$. For $k+f\le C_* y^{3/2}$ with any fixed $C_*$,
$$
 \mathcal Z^{-1}\int_{\mathcal F}|\partial_{1}\cdots\partial_k T_I|\,d\mu
 \le C_{d,m}(C b^{13/50} y^\epsilon)^{m+k+f}
                              e^{-c S_y^2 f}.                     \tag{2}
$$
The same estimate holds with a pointwise supremum over the directions after differentiation. There is no large separation requirement.

Use [Sites (1)–(3), §4 and (8)](../../overlap_adjoint_20261205/overlap_division_sites_dec24.md) with [AP measured §2 items 1–2](../../overlap_adjoint_20261205/overlap_ap_measured_dec25.md) on the **original fixed-ratio** integration. All lengths are zero and the weights are $b^{-13/50}$. The bounded multiplicity condition holds since centered repeats vanish, there are at most twelve individual coordinates and one flag per site and the length-zero packing calculation of Sites §4 applies to the entire list. Sites §5 follows by the real signed [complete-line identity (1)](../../overlap_adjoint_20261205/overlap_division_square_dec24.md) on every rank. In (8) at $m'\le m+2k$ the cost exponent is $m'/2+f$. We do not assume the later increasing-order [Variation (1)](../../overlap_adjoint_20261205/overlap_joint_schedule_variation_dec26.md) for growing label counts.

Differentiate the exterior integral as in [Bonds §2](../../overlap_adjoint_20261205/overlap_division_bonds_dec24.md), **before** that paper discards multi-bond sets. Each partition of the differentiated bonds gives one uncentered insertion $\lambda^T C(\partial_J D)\lambda/2$ per part $J$. The exponential of the quadratic has no additional factorial on these partitions. For the centered word use the fixed compensating contact, independent of links. For any assignment of the new endpoints, repeated uncentered Grassmann coordinates give zero even in the presence of the original word. Among the surviving terms a site therefore has at most twelve such added letters. Restore contacts by [Words (2)–(3)](../../overlap_adjoint_20261205/overlap_occupied_words_dec24.md), including mixed contacts and excluding only original-original contacts. Each contact is on one site, so the number and coefficient cost of all partial matchings are at most $C^{m+2k}$ by the fixed local dimension (first remove any repeated centered coordinate in the original word). This avoids a global factorial. Each surviving centered coefficient has the Sites bound just given.

For clarity the resolvent sum over all ordered parts has **exponential** cost as well. The fixed Wilson contour has exponentially decaying kernels by the gap and weighted conjugation in Bonds §2, with each seam sign unchanged. A derivative on a hop of $H$ has fixed endpoints and norm $O(1)$. A mixed derivative of $H$ on distinct bonds vanishes. For a part in order $i_1,\ldots,i_l$ sum the absolute contour majorant over the two exterior endpoints, including spin-color choices. The result is at most
$$
             C^l\prod_{r<l}\exp[-c\,{\rm dist}(e_{i_r},e_{i_{r+1}})] .
$$
Integration of the contour for each part costs a fixed factor. A partition with an order on every part is a collection of directed paths on the $k$ labels. It is determined by giving each vertex either its successor or a stop symbol. Dropping the acyclicity and indegree restrictions bounds the total weight by
$$
         C^k\prod_{i=1}^k\left(1+\sum_{j\ne i}
                       e^{-c\,{\rm dist}(e_i,e_j)}\right)\le C_1^k.   \tag{3}
$$
Distinct lattice bonds have bounded density in each unit ball. All bounds are uniform before integration. This proves (2), including on the singular rank strata. No derivative acts on a spectral cut, a flag or the absolute value of the word.

## 3. Testing a pair of translated plaquettes

Fix $h\ne0$ modulo $n$. At $x$ take the two positive plaquettes in planes $01,23$, with adjoint matrices $A_1,A_2$. Take the corresponding $B_1,B_2$ at $x+h$. All four are based at their stated sites. For a small constant $\kappa>0$ call this test successful in the spectral sense if
$$
 \sum_{i=1}^2\|A_i M-MB_i\|_2^2\ \ge\ (\kappa^2/\beta)\|M\|_2^2
                  \quad\text{for every color matrix }M.           \tag{4}
$$
We also require the vector version with $M$ a color column and $B_i=1$. Complex tests follow by taking real and imaginary parts. Spin components can be added in squares. These are gauge-invariant tests.

In each left plaquette choose one bond not on its translate. Such a bond exists for $n>4$, since a nonzero translation does not preserve the oriented square's edge set. The two planes use disjoint directions. The chosen edges can be made nonincident so that no face contains both (each square has two edges opposite its base vertex, at most one of them shared with its nonzero translate). Their choices can be made deterministically. For a list of sites require that the two neighborhoods around $x,x+h$ of fixed radius ten do not meet those for any other site in the list. There is no requirement between the two neighborhoods of the **same** site.

Condition the pure gauge product on all unchosen links. The chosen links are then independent. Use the staple charts and success restrictions of [Passage §1](../../overlap_adjoint_20261205/overlap_division_passage_dec24.md), using each tested left face itself for the centering staple. On a failed chart test at least one flag occurs at an endpoint of that chosen link after delay. Use for example the starting site of the positive bond. These flags are distinct across the separated pairs. On successful restrictions each normalized conditional law in log coordinates $v$ on a fixed ball has Hessian bounds $c\beta I\le(-\log p)''\le C\beta I$, interior mode $v_*$ and
$$
              p(v)\le C\beta^{3/2}e^{-c\beta|v-v_*|^2}.
$$
This follows by shrinking the fixed radius for the true collar and using Passage (1). The logarithm of the based left plaquette is obtained by an orthogonal change of $v$, including a possible minus sign. Indeed the chosen factor relative to its closing staple is conjugated by the unchanged partial path. Thus $A_i$ is rotation about a vector $r_i$ by angle $2|r_i|$, where the two $\sqrt\beta r_i$ are independent with densities bounded by fixed Gaussians about possibly different, unbounded centers. The right matrices remain fixed.

**Uniform probability of success.** For any prescribed small $\rho>0$ choose $\kappa$ so that, conditionally on the two successful chart restrictions, failure of (4) or of its vector version costs at most $\rho$. To see this, the radius of a vector with density bounded by $C e^{-c|z-z_*|^2}$ has a uniformly bounded density. At radius $s$ the surface integral is bounded for $s\le1$ by area, for $|z_*|\le s/2$ by $C s^2 e^{-cs^2/4}$ and otherwise by $C s/|z_*|$ by integrating in the cosine of the polar angle. Except on a set of probability $O(\eta)$ the first rotation angle is at distance at least $\eta/\sqrt\beta$ both from zero and from the rotation angle of $B_1$ in $[0,\pi]$. On this event both nonconstant eigenvalues of $A_1$ have complex distance at least $c_0\eta/\sqrt\beta$ from the spectrum of $B_1$.

If (4) fails, take a real $M$ of Hilbert–Schmidt norm one with both errors below $\kappa/\sqrt\beta$. Diagonalize $A_1,B_1$ separately. The part of $M$ perpendicular on the left to the first rotation axis has norm $\le\kappa/(c_0\eta)$. Choose this below $1/8$. Thus $MM^T$ has a unit top eigenvector $u$ and eigenvalue gap at least $1/2$ (compare its trace one with its mass on that axis). The identity
$$
 A_i MM^T A_i^T-MM^T=(A_iM-MB_i)(A_iM)^T+
                                      MB_i(A_iM-MB_i)^T
$$
bounds the operator norm by $2\kappa/\sqrt\beta$. Project the top eigenvector equation for $A_i u$ onto $u^\perp$ and use the gap. The resulting sine bound gives $|A_i u-u|\le C\kappa/\sqrt\beta$ as the rotations are small enough to rule out a sign reversal. The vector failure gives the same conclusion directly. The rotation chord formula therefore gives
$\operatorname{dist}(\sqrt\beta r_i,\mathbb R u)\le C\kappa$ for both. The shorter scaled vector is within $2C\kappa$ of the line of the longer one by the triangle inequality for sines of line angles. For either choice of longer vector, condition on it and drop the length restriction on the other. Its Gaussian upper bound gives probability $O(\kappa^2)$ for the cylinder about that line, uniformly in the center. Zero vectors have probability zero. First take $\eta$ small, then $\kappa$ small. Comparing only rotation angles would miss the common fixed-axis problem.

**Restoring the Majorana word.** For $p$ prescribed separated tests as above, $p\le C_* y^{3/2}$, the normalized integral of $|T_I|$ when all $p$ tests fail is bounded by
$$
                C_{d,m} y^{C_m}(\rho+o(1))^p.                     \tag{5}
$$
Here the $o(1)$ is uniform at fixed $C_*,m,\rho$. To prove this, classify each pair by chart success of both links or failure of at least one. On a failure use an endpoint flag, retaining the actual links until the success operations on the other pairs are finished. This costs a fixed multiplicity per flag. On a successful pair let $E_i$ denote expectation in its two normalized restricted pure laws, $Q_i=1-E_i$. Expand the **complex word** using the product of $E_i+Q_i$. The term with $E_i$ is independent of pair $i$ and integration of its failure predicate costs $\rho$. On $Q_i$ drop that predicate after taking the absolute value. The conditional $L^1$ bound for one such difference is
$$
             \int |Q_i f|\le C\beta^{-1/2}\int |\nabla_i f| .
$$
Indeed for one variable use independent $v,v'$ and integrate the derivative along their segment. With $z=v'-v$, $w=v+t z$, $w'=w+(1-2t)z$, strong convexity bounds the product density by $p(w)p(w')e^{-c\beta t(1-t)|z|^2}$ as in Passage §1. The remaining integral of $|z|p(w')e^{-c\beta t(1-t)|z|^2}$ in $z,t$ is $O(\beta^{-1/2})$. For $1/4\le t\le3/4$ use the density supremum and the Gaussian integral. For the ends change to $w'$ and integrate $t$ first, using $C\min(|w'-w|,1/(\beta|w'-w|))$. Tensorize the two coordinates by telescoping the means. Chart derivatives are bounded combinations of unit left derivatives. Distinct pair operators commute with the derivatives on other pairs. Iterating the estimate on the undifferentiated differences and their coordinate derivatives costs one distinct bond per $Q_i$.

The chart probabilities multiply back into the conditioned densities before the restrictions are dropped. Other pairs' predicates do not depend on the varied bonds. With $k$ differences and $f$ failed charts, apply (2) after this restoration. Apart from the prefactor $C_{d,m}y^{C_m}$ the three alternatives per test cost at most
$$
       \rho,\qquad C y^{.39+\epsilon}\beta^{-1/2},\qquad
                     C y^{.39+\epsilon}e^{-c S_y^2}
$$
since $(3/2)(13/50)=.39$. This proves (5). Treating neighboring links as independent in the Pfaffian law, or differentiating $|T_I|$ repeatedly, would not justify it.

## 4. From the tests to the joint integral

Partition each axis into intervals of lengths between $l=\lceil y^{3/8}\rceil$ and $2l$. Within every product box of volume $v\asymp y^{3/2}$ and for each offset $h\ne0$ require at least half the sites successful. If this fails, greedily select $p\ge c_*v$ failed tests with disjoint neighborhoods across tests, since an excluded center lies in one of a bounded number of fixed balls about $x,x+h,x-h$. Sum (5) over at most $2^v$ choices. Choose $\rho$ sufficiently small once for this $c_*$. The union over all boxes and offsets costs at most $n^8=e^{O_d(y)}$. The event $\mathcal B$ of any such failure satisfies the second line of (1). It is the **same** event for every fixed word length.

For $M_h(x)=M(x,x+h)$ the commutator energy is the sum of squared nearest-neighbor differences with transport by $T_\nu$ on the left and the translated $T_\nu^\dagger$ on the right. Each spin sign is retained. A circuit on a unit square has spin sign one in each arm. Telescope the four differences around each of the two plaquettes, and use bounded overlap in the sum over $x$. This gives
$$
 \frac{\kappa^2}{\beta}\sum_{x\ {\rm successful}} |M_h(x)|^2
              \le C\mathcal E(M|_h) .                              \tag{6}
$$
Here $|\cdot|$ is the fiber norm and $M|_h$ the single-offset kernel. Apply the scalar box Poincaré inequality to $|M_h|$. On a box $Q$ with successful subset $G$, $|G|\ge|Q|/2$, its mean $\bar f$ satisfies $|G|\bar f^2\le 2\sum_G f^2+2\sum_Q(f-\bar f)^2$. The variance costs at most $C l^2$ times the internal edge energy by telescoping the one-dimensional differences and tensorizing. The length difference is bounded by the transported difference. Since $l^2\le C\beta$, summing boxes and offsets proves (1). The same argument with column transports gives the spinor bound.

For example let $T_\nu(x)$ denote the full signed color hop and take any nonzero offset and any color unitaries $V(x)$. A mean squared error
$$
    n^{-4}\sum_{x,\nu}\|T_\nu(x)V(x+\hat\nu)-
                  V(x)T_\nu(x+h)\|_2^2 < 3c/\beta
$$
implies $\mathcal B$ by (1) on one spin component. This allows field-dependent offsets and frames. For an exactly translated copy the spin ratio is a coboundary, given by the signed straight displacement on a chosen lift, since the sign connection is flat. In particular this covers any constant toron, R4 axial §1 and the eight-period carrier of [R3 standing wave (16)](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/401b93a46be8d11768580f10574b1cfeed9b24ca/n1/research/overlap_d01_2_opposite_weyl_20261226/independent_resonance/standing_wave.md) before perturbation. The entire RMS neighborhood of any exact such copy of radius $\epsilon_0/\sqrt\beta$ in the links is covered for sufficiently small fixed $\epsilon_0$, by Lipschitz continuity of the adjoint map and the triangle inequality. This does not cover all backgrounds with the same spectral statistics. The simultaneous estimate uses a different event and tail from the earlier thermal [one-body result](../../overlap_adjoint_20261205/physical_covariant_laplacian.md) and [terminal visibility obstruction](../../overlap_adjoint_20261205/sharp_kinetic_profile_obstruction.md). There is no claim of an $e^{-c n^4}$ tail or a massless fermion gap.

## 5. Physical consequences and test of the smoothing argument

Let $E_c$ denote the whole height projection of $|D|$. Write $K=D^{-1}-1$ only on $p_0>0$ and $K_c=E_c K$. For rows $F,G$ of opposite chiralities in either order, in source order the mixed coefficient at height $c$ there is $p_0 F K_c C^{-1}G^T$. At every singular rank it is zero on these two slots by the mod-four rule. Reversing to field order negates the two-slot coefficient. Allow bounded contractions after the open matrices and arbitrary bounded spectral phases, also depending on the entire history. Use the actual rows.

* $B_s$ is the full spin-blind column with waves, paths, common choices, clipping, repairs and signs as in R4 cone §1, restricted to the selected roots and chiralities, with fixed physical factors $a_s^{-3/2}$ when applicable. Both ends can be of this type on the same history.
* For each microscopic curvature–gluino end take the actual row $a^4\sum_{v,p,\alpha} f(av)(C^1 b)_{p\alpha}F_p(v)e_{v,\alpha}$, with the color pairing understood. $C^1$ is exactly [Matching (1)](../../overlap_adjoint_20261205/overlap_current_comparison_matching_dec26.md), $b$ in reading coordinates per unit volume, with [Line (3)](../../overlap_adjoint_20261205/overlap_physical_current_line_dec26.md) for an orientation in current units. Use all components and the calibrated gamma combinations. No extra power of $a$ is applied. Split by chirality, allowed by the quarter turn. The norms cost at most a fixed power of $1/a$ by [Inverse (1)–(2),(6)](../../overlap_adjoint_20261205/overlap_division_inverse_dec24.md) and bounded clovers. The auxiliary norms have the same crude property by [Variation §3](../../overlap_adjoint_20261205/overlap_division_variation_dec24.md). Hence bounded sums of these cases are covered.

Take the two microscopic supports separated by a fixed physical distance, allowing the smoothing collars. Set
$$
       A_c^{(r)}=F\,\mathcal P^r(K_c)\,C^{-1}G^T,\qquad
       A^{(r)}(w)=\sum_{0<c<1} w(c) A_c^{(r)} .
$$
The original experiment has $r=0$. The other $r$ are diagnostic linear combinations of simultaneous signed paths on both legs on the **same field**, with the exterior gauge data and endpoint clovers held unchanged. The charge matrix commutes with the real hops. In particular there is no shift of the whole experiment by a translation symmetry.

For every $P>0$ there is a constant $C_P$ such that $r_*= \lceil C_P\beta^2\rceil$ gives
$$
 \boxed{\displaystyle
 \sup_{r\ge0}\mathbb E_0\left[{\bf1}_{\mathcal B}
               \left(\sum_c\|A_c^{(r)}\|_2\right)^2\right]
 +\sup_{r\ge r_*}\mathbb E_0
               \left(\sum_c\|A_c^{(r)}\|_2\right)^2
                      \le C_{P,d,F,G} a^P .}                       \tag{7}
$$
Indeed [Rows (1)](../../overlap_adjoint_20261205/overlap_spectrum_rows_dec25.md) expresses each spin-color line's inverse square on invertible fields by the complete two-line coefficient divided by $p_0$. The four-slot permutation has sign minus, canceled by the minus line. The coefficient is nonnegative undivided at singular fields. Sum (1) at length four over the polynomially many choices. Thus $\mathbb E_0[{\bf1}_{\mathcal B}\|K\|_2^2]\le C_d e^{-c' y^{3/2}/2}$. Without the restriction, (2) at $k=f=0$ gives a polynomial cost. The height kernels are orthogonal in Hilbert–Schmidt inner product, so $\sum_c\|K_c\|_2\le\sqrt{12 n^4}\|K\|_2$. Only their off-site parts contribute by separation, which every step preserves. The lazy average is self-adjoint with spectrum in $[0,1]$ on this invariant space. On $\mathcal B^c$ its norm there is at most $1-c/(16\beta)$. This proves (7). The choices of $r_*$ absorb the polynomial costs since $\log(1/a)\asymp y$.

Consequently **on the original rows** the entire $\mathcal B$ contribution is paid at any prescribed power, including all $c\le a\delta$, any moving subpartition and all cross terms between the low part and its complement. For the latter take the product of the two sums of norms in (7) before integration. This controls even the positive part of the negative interference of [R3 (12)](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/401b93a46be8d11768580f10574b1cfeed9b24ca/n1/research/overlap_d01_2_opposite_weyl_20261226/independent_resonance/paired_cut.md) on this event. The two-row bound needs no sixth divided moment. For R4 [prediction (7)–(14),(20)](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/404dc1c88047cd8331e4091a9d0aa63e80979b41/n1/research/overlap_d01_2_opposite_weyl_20261226/independent_strip/prediction.md), its deterministic $W_N h_N\le C W_N$ and (1) give
$$
       W_N\mathbb E_0[{\bf1}_{\mathcal B} h_N]
       =\mathbb E_0[{\bf1}_{\mathcal B}
                 \max_{|w|\le1}\operatorname{Tr}\mathcal R(w)]
       =O_{P,j,d}(a^P).                                            \tag{8}
$$
This uses the original AP signed-permutation-averaged placements, covariant tree records, marked and wave comparison hypotheses of [Running witness Lemma 1, Theorem 1 and §2](../../overlap_adjoint_20261205/overlap_running_witness_dec25.md) and cone (2). $q=a^4\|C^{\rm ch}_{N,0}\|/h_{\rm slot}^2\asymp a/(1+N)$, $Z_w=\exp(\sum_{s\le l<N} z_l)$ and $W_N=a Z_w/q$ need no lower growth assumption. Equation (8) is **only the integral on the stated event**, regardless of how often the predictor is large elsewhere.

**A signed obstruction on the true current.** A proposed bypass is to insert simultaneous covariant averaging for a time $O(\beta^2)$, arguing that every path has vanishing physical diameter. The second bound in (7) then looks sufficient for everything. The following test rules out this replacement with $o(1)$ signed error on both the low and matching spectra, even with no additional spectator.

Take the original fixed-scheme weight-$7/2$ reflected test of [Matching §§2–3, (3)–(6)](../../overlap_adjoint_20261205/overlap_current_comparison_matching_dec26.md), on the [common schedule (1)](../../overlap_adjoint_20261205/overlap_schedule_common_dec26.md). In particular the old and new microscopic couplings and spacings agree exactly. Use that note's one sufficiently fine **fixed physical** scale and fixed pair of separated bumps, after selecting its retained periods and onsets. The Hermitian part of the unfiltered matrix is bounded below by $c_1 I$ there. This is the interacting conclusion of Matching, with the assumed short-distance comparisons, not an inference from its free matrix $12I/(\pi^4 r^7)$. Choose a unit chiral orientation in the original reading coordinates. Reflection reverses chirality by the $C\gamma_4$ action, the one-slot charge blocks are preserved and the two clover profiles are separated. Both singleton scalars vanish and no joint subtraction contributes. Thus this is a genuine opposite-Weyl pair, represented in field order by $-A^{(0)}(1)$ including the reflected numerical factors. Equivalently one may split both rows into their definite chiral parts since each same-side centered contraction vanishes exactly. For this test
$$
             |\mathbb E_0 A^{(0)}(1)|\ge c_1>0 .
$$

Let $b$ be the original summed filter of [Separation (3)](../../overlap_adjoint_20261205/overlap_spectrum_separation_dec25.md) with [AP limits §3](../../overlap_adjoint_20261205/overlap_spin_limits_dec25.md), supported through $2a\beta(1+\log\beta)^2$. Its omitted part between the separated supports is $O(a^P)$ for every fixed $P$, allowing the polynomial row cost. For any $|w|\le1$ supported through $a\delta$ use the **exact** complement $b-w$, retaining transition overlaps. Choosing $P>2$ in (7) we have eventually
$$
 \begin{split}
 \max_{z\in\{w,b-w\}}
 \left|\mathbb E_0[A^{(0)}(z)-A^{(r_*)}(z)]\right|&\ge c_1/4,\\
 \max_{\substack{z\in\{w,b-w\}\\0\le r< r_*}}
 \left|\mathbb E_0[A^{(r)}(z)-A^{(r+1)}(z)]\right|
                       &\ge c_1/(4r_*) .                           \tag{9}
 \end{split}
$$
Add the two signed errors before applying the triangle inequality, then telescope. The same estimates with slightly smaller constants hold with the restriction to $\mathcal B^c$ by (7). Physical path lengths are at most $a r_*=O(a\beta^2)$, even without a random-walk estimate. This also rules out a uniform positive power of the physical path length as an error bound on both pieces. The proof selects **neither** branch of the maximum. It does not show failure of a low-only bound. It shows why an averaging argument needs a new calculation of the response to the paths on the physical law.

## 6. Escape from low overlap spaces

There is a direct obstruction even at the level of projectors. Let $E$ be **any orthogonal subprojection** of $1_{[0,1/8]}(|D|)$, including a full physical window and allowing the kernel. For an independent path $\omega$ of $r$ lazy steps (the probabilities in $\mathcal P$), denote the product of the signed hops by $U_\omega$. On $\mathcal B^c$,
$$
 \sum_\nu\|(1-E)T_\nu E\|_2^2\ \ge\ \frac{c}{5\beta}\operatorname{rank}E,
 \qquad
 \mathbb E_\omega\|E U_\omega \psi\|^2
       \le(3/5+a^P)\|\psi\|^2\quad (r\ge r_*) .                    \tag{10}
$$
Here $C_P$ can be enlarged and every $\psi$ is allowed, including field-dependent physical columns, chosen before the path.

Indeed $X=\Gamma H=3-\sum_\nu(P_\nu^-T_\nu+P_\nu^+T_\nu^\dagger)$ with $P_\nu^\pm=(1\pm\gamma_\nu)/2$ as in [Wilson (1)](../../overlap_adjoint_20261205/wilson_kernel_log_count_dec12.md). Each directional sum is unitary, so $\|X\|_{\rm op}\le7$. For a unit vector $v$ on one site, $\langle v,Xv\rangle=3$ and $\||X|v\|^2=13$ by the distinct neighboring sites. Use $2D|X|=|X|+X$ and $|X|\ge |X|^2/7$. Hence
$$
    \|D^\dagger v\|^2\ge(3+13/7)^2/(4\cdot13)=289/637
          \quad\Longrightarrow\quad \|Ev\|^2\le3/5.
$$
In fact $D$ is a normal contraction and $\|D^\dagger v\|^2\le1-(63/64)\|Ev\|^2$. In particular the site-diagonal part $E_{\rm diag}$ has operator norm at most $3/5$. Since it is positive of trace $\operatorname{rank}E$, the off-site part carries at least $2/5$ of $\|E\|_2^2$. Apply (1) to that part and use that the squared commutator with a projection equals twice the squared leakage for a unitary, by tracing the compression in both orders. This proves the first bound. For the second, the expectation tests $\mathcal P^r E$ on $\psi$ by reversibility. Its diagonal term has norm at most $3/5$ by convexity. Its remaining norm is at most $\sqrt{12n^4}\exp(-cr/(16\beta))$. This proves (10). In particular even the full space of heights through $1/8$ cannot be treated as almost preserved by all jointly sampled microscopic paths of vanishing physical length. There is no assertion about the per-vector leakage of one particular hop.

## 7. A paid part of the original two-height interference

Take one of the **actual** auxiliary arrays $F=B_s$ of §5. Write $G$ for the other array, of type $B$ or microscopic current $J$. Let $Q$ denote a fixed polynomial in $1+y$ that can change between bounds. Write $Z=C^{-1}G^T$, $M_w=w(|D|)K$, $H_w=M_w Z$, on the vacuum support $p_0>0$. Use any two bounded masks $|w|,|v|\le1$, allowed to depend on the draw. This includes an exact jump and its complement, and after a fixed rescaling includes the low cut and the smooth matching remainder of §5. For a set $S$ of offsets define
$$
  I_F(S;w,v)=\sum_{h\in S}\sum_x
         \operatorname{Tr}\!\left(H_w(x)^\dagger
                   F_x^\dagger F_{x+h} H_v(x+h)\right).
$$
Here $F_x$ is the column block at $x$, $H_w(x)$ the corresponding row block. For all offsets this is exactly the scalar product of the two original readings. At a cutoff put $b_B=4$, $b_J=1.98$. We have
$$
 \boxed{\displaystyle
 \mathbb E_0\sum_{h\in S}\ \sup_{w,v}\sum_x
   \left|\operatorname{Tr}\left(H_w(x)^\dagger
                    F_x^\dagger F_{x+h} H_v(x+h)\right)\right|
      \le Q\, |S|\,a^{b_G}.}                                      \tag{11}
$$
The supremum inside the sum over offsets still uses one pair of masks over $x$ at each offset. For deterministic $S$ use the displayed formula. For an adaptive $S$ of cardinality at most $m$ one may put the supremum over $S$ **inside** the expectation with $m$ in place of $|S|$ on the right.

For the proof the endpoint density of the four probability boxes in [Probe §1](../../overlap_adjoint_20261205/overlap_spectrum_probe_dec25.md) is at most $C_s L^{-4(N-s)}$, since the sum of the digits in one of the boxes through all levels is uniform and independent in the scalar majorant. The other three sums convolve it by probability measures. Orthogonal transports and signs do not enlarge that majorant. The dilation is $L^{3(N-s)/2}$ and the wave gives $\sqrt{Z_w}$. Thus $\sup_x\|F_x\|_2^2\le Q a^5$ with the original placements and R4 cone (2). By Cauchy–Schwarz in $x$, the absolute sum at **each** offset is at most $Q a^5\|K Z\|_2^2$ simultaneously for all the masks, since $w(|D|)$ is a contraction. Now use
$$
  \mathbb E_0\|K Z\|_2^2=\mathbb E_0\|G K\|_2^2
     \le Q \begin{cases}
              a^{-1} & G=B,\\
              a^{-3.02}&G=J.
            \end{cases}
$$
The equality is the skew relation for $KC^{-1}$. The first estimate is R4 cone (3). The second is [R3 separated minor (6)–(8)](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/401b93a46be8d11768580f10574b1cfeed9b24ca/n1/research/overlap_d01_2_opposite_weyl_20261226/resolution/README.md) for the full smooth raw current with its same-side collision bookkeeping. We use these candidate inputs under the scope of the corresponding reviews. This proves (11). There is no differentiation of the masks. This argument remains on one history even for the squared test. The positive four-slot upper bounds use the undivided line signs of §5, including singular contributions.

In particular in $B,B$ one can remove all offsets of length at most $a^{-1+\eta}$ at the first auxiliary end for **any** fixed $0<\eta<1$, with error $Q a^{4\eta}$. In $B,J$ one can remove distances through $a^{-.49}$ there with error $Q a^{.02}$. The full squared reading and the destructive part in R3 (12) change by at most these errors in $L^1$, by the Lipschitz bound for the negative part of a real number. In $B,B$ the same single-end result holds at either end by transposition. To delete the **union** at both ends also bound the intersection: for $R\ge1$ with at most $C R^4$ offsets per end, the absolute sum there is bounded by
$$
      Q a^{10} R^8\|K\|_2^2 .
$$
Indeed expand all four endpoints. For each pair of offsets the kernels $M_w(x,y)$ and $M_v(x+h,y+k)$ have squared sums at most $\|K\|_2^2$, while the four endpoint factors cost $Q a^{10}$. The expectation is at most $Q a^6 R^8$ by [local trace (1a)](../local_trace.md). Thus $R=a^{-.75+\eta}$ works simultaneously at both ends, $0<\eta<.75$. These conclusions hold for the original physical rows without inserting any path. They remove a near-diagonal portion of the signed two-height test, not the whole interference, and require no phase assumption on the remaining offsets.

One can also ask for the cost of changing **only** the auxiliary end by an independent signed path. A consequence combining (1) and (11)'s proof is
$$
  \mathbb E_0\sup_{w}\ \mathbb E_\omega
                  \|F U_\omega M_w Z\|_2^2\le Q a^{b_G}
                  \quad (r\ge r_*) .                               \tag{12}
$$
The mask here is chosen before $\omega$. Indeed on $\mathcal B^c$ the path average replaces $F^\dagger F$ by $\mathcal P^r(F^\dagger F)$ in the quadratic form. Its diagonal part has operator norm at most $Q a^5$ and its off-site part costs at most $a^P$ by (1) for $C_P$ sufficiently large. Use the same $\|KZ\|_2^2$ as above. On $\mathcal B$ use the polynomial row cost and the restricted inverse square from §5. The path average here is outside the square. In (7) it is inside. It does **not** allow $U_\omega$ to be removed at a small cost. The joint physical question is precisely about coherence between the different sites with all the original transports intact.

## 8. Residual and boundary

For each chosen physical profile $w$ a remaining quantity with the original signs is
$$
  \sum_{r<r_*}\mathbb E_0
  \left[{\bf1}_{\mathcal B^c}\,Y
    F\,\mathcal P^r(1-\mathcal P)(w(|D|)K) C^{-1}G^T\right] .          \tag{13}
$$
Here $|Y|\le1$ may observe the history and the full field. For $|w|\le1$ this gives the actual first moment to an error bounded by $O(a^{P/2})$ by (7), also for a fixed contraction of the open matrix. Thus one sufficient low-only bound for vanishing would be $C_d\delta^\alpha/\beta^2$ per term after integration for $c\le a\delta$, $\alpha>0$. A signed bound on the whole sum may be much weaker. The operator difference in (13) is a sum of eight differences between the actual propagation and its one-hop conjugates with weights $1/16$. It has no derivative of an individual sharp projector at a crossing. Equations (7)–(9) do not estimate (13) uniformly at the physical window. Neither the sign nor the disappearance of any atom at zero has been stipulated. R4 (14) or (20) on $\mathcal B^c$, the matching of the intermediate bands including interference, both auxiliary ends, and the unsmoothed current sum remain open.

The proof uses the **original** integration on the shared microscopic law, even for the growing count in (2). The actual marks retain the original AP signed-permutation averaging of placements, tree covariance and wave comparison whenever invoked. The [new paired estimate](../../overlap_adjoint_20261205/overlap_microscopic_marks_paired_dec26.md) concerns unfiltered centered currents and auxiliary contacts. Its fixed-label result does not give (2) for growing lists or (13) on a moving cut. The [joint covariance scope §§2–3](../../overlap_adjoint_20261205/overlap_joint_covariance_scope_dec27.md) concerns the retained physical list and its contacts. It does not identify a shifted fine gluino against an unshifted clover at the coupled arguments in (9). This is why Matching can supply the nonzero test without supplying a moving-height estimate. No D/E/F conclusion has been transferred to a different trajectory.

For all estimates retain the [undivided kernel factor](../../overlap_adjoint_20261205/overlap_mixed_saturation_dec25.md) $\prod_j\sigma_j\eta_{j,1}\eta_{j,2}$ in the paired frame, with each assignment of restricted rows, its permutation and the complementary ket. The $(2,2)$ term has negative top sign before multiplying line signs. Same-chirality complete probes can retain $(4,0)$ and $(0,4)$. Formula (1) controls the whole fixed-degree centered word even at those fields. Expanding any fixed number of polynomially bounded transported rows costs at most a spacing power. For [Insertions (2)](../../overlap_adjoint_20261205/overlap_division_insertions_dec24.md) keep the original equation self subtraction, mixed equation–ordinary term and ordinary half form with shared birth noise. Explicitly, for the fine row matrix $U$, equation input $F_{\rm eq}$ and original birth matrix $N_{\rm birth}$ use $\exp(\xi^T F_{\rm eq} C^{-1} U^T\eta+\eta^T(N_{\rm birth}+U C^{-1}U^T)\eta/2)\Phi(\Psi;U^T\eta)$ before centering. Remove exactly the prescribed incident contacts when centering. No equation or noise is filtered. In the displayed opposite pair the identity and shared spin-blind cross vanish and a current has no birth. None of these bounds allows discarding saturation assignments in higher words or replacing the reference schedule at a mixed birth.

## 9. Reproducibility and scope of checks

Run from this directory in a Git clone with the input objects listed by [verify_inputs.py](verify_inputs.py). Use Lean 4.19.0 on the path and the two indicated Python interpreters. Optionally export `R4_ARCHIVE` as the absolute filename of the original privately supplied compressed archive. The Git subtree comparison runs even without that file. The replay extracts immutable inputs into a private temporary directory.

```sh
bash replay.sh
```

Author replay used Python 3.12.14 with SymPy 1.14.0, NumPy 2.3.5 and SciPy 1.17.0, plus Python 3.13 for the upstream comparison suite. The [driver](replay.sh) reads 43 main files at the exact pin and compares the full D01.2 gate with the original issue input. It verifies the 14 preserved R3 files in the two relevant subdirectories, all nine R4 files, and the archive when supplied. It replays the earlier two-row, prediction, axial, absolute Wick, and five finite Minor tests on the staged input, rebuilds OppositeWeyl and Strip, and runs all 13 current comparison tests at the stated main.

* [RelativeShift.lean](RelativeShift.lean) builds seven finite statements. The restricted successor sum is bounded by the product and reaches it with all restrictions removed, for natural weights after clearing denominators. The signed low-plus-complement budget gives the discrete pigeonhole step of (9) on one scalar component. The local projection and leakage inequalities verify the final rational arithmetic of (10). The union of printed axioms is `propext`, `Quot.sound`, `Classical.choice`, the last only in `some_large`. No `sorryAx` occurs.
* [check_shift.py](check_shift.py) enumerates all ordered components through six bonds (4,051 collections at six), checks the injection and weighted majorant, and checks 8,414 nonzero displacements and 9,584 seam identities. Exact rational adjoint matrices give the separate vector, copy, nondegenerate and common-axis ranks $3,8,9,8$ respectively. There are 25 paired-sign tests and 128 independent derivative/contact comparisons in an exterior algebra with six slots and four square-zero directions, including a four-dimensional null space. The latter uses a finite skew polynomial to check the sign and contact bookkeeping.
* Numerical tests of the actual AP half overlap include all $3\cdot32^4$ toron momenta, 2,500 frame identities after a nonconstant periodic gauge transformation, and a full $192\times192$ operator on a small $2^4$ torus. The latter uses a flat connection and a fixed-seed perturbation inside the positive collar. At side two one must keep both orientations even between identical neighbor sites. The flat rank-eight low projector commutes with all shifts. The perturbation gives minimum nonzero-offset lazy gap about $4.15\cdot10^{-8}$ and summed one-hop leakage about $3.94\cdot10^{-6}$. The dense disjoint rows for the numerical interference test are diagnostic complex matrices. The site and path equalities are tested independently of a physical normalization.

Neither finite side tests the limit law. These checks certify no November estimate, analytic tail or nonzero physical lower bound. Independent adversarial review of §§2–5 in particular should check the mixed derivative constants and conditioning with the full word, the shift-gap event for overlapping translates, and the application of Matching to the unsmoothed reflected pair. A separate check of §§6–7 should keep the order of the mask and path choices and the intersection when deleting offsets at two ends. The remaining problem is the long-range signed correlation after those deletions, including both unmodified auxiliary ends and the two microscopic currents. No external review, independent R5 sign-off or milestone credit is claimed.

Signed by OpenAI Codex (GPT-6 family), author calculation under Renko6626.
