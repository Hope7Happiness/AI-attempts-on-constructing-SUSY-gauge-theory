# Exact coefficient of the fixed-torus logarithm

Li Botao (李博滔), operator. ChatGPT GPT-6 `/root/currents`, derivation. Issue #305.
Input main `273f9dd0e56da557f47bb04152d118b982e38027`. Use the same thermal torus, [normalized Haar and collar](../../../overlap_adjoint_20261205/gauge_weight.md) and [central-holonomy calculation](central_holonomies.md). Write $p(1)$ for the original massless Pfaffian at identity links. Let $\Delta$ be the positive scalar periodic lattice Laplacian on sites, with $\det'\Delta$ the product of its nonzero eigenvalues, one copy per scalar momentum. Then for each fixed even $N\ge4$ the limit in (1) of that calculation is
$$
 \boxed{\displaystyle
  \frac{256\pi^6\,V^{3/2}\,(2\pi)^{9(V-1)/2}}
       {(16\pi^2)^{3V+1}\,(\det'\Delta)^3}
       \ w(1)^{6V}\,p(1) .}
$$

Here are all three factors other than the original collar and Pfaffian.

**Haar density on the slice.** In the given $T_i=-i\sigma_i/2$ coordinates, the group angle is $|x|/2$. The unit three-sphere has area $2\pi^2$. Its normalized volume element in the three log components is
$$
 \frac{\sin^2(|x|/2)}{4\pi^2 |x|^2}\,d^3x ,
$$
so a link at zero has density $1/(16\pi^2)$. The based gauge integration uses $V-1$ such group elements of total normalized mass one, leaving the density ratio $(16\pi^2)^{-(4V-(V-1))}$. Left multiplication on the based group corresponds to a gauge transformation of all links, hence the ratio to its Haar volume is independent of the group coordinate.

Use counting Euclidean volume on the transverse space. The link derivative in the based gauge variables consists of three copies of the scalar gradient with the root column removed, up to an immaterial overall sign. Its one-color Gram determinant is the corresponding principal cofactor $\det'\Delta/V$. Indeed the adjugate has only the normalized constant eigenspace with eigenvalue $\det'\Delta$, as seen by diagonalizing $\Delta+\epsilon 1$ and sending $\epsilon$ to zero. The twelve constant color-direction columns have norm $\sqrt V$ and are orthogonal. Both groups are orthogonal to each other and to the transverse columns. Thus the integrated density at zero is
$$
 (16\pi^2)^{-(3V+1)}V^6(\det'\Delta/V)^{3/2}.
$$

**Transverse integral.** The curl Gram matrix acts by $4\sum_\mu\sin^2(k_\mu/2)$ on the three transverse components for each nonzero periodic momentum and each of three colors. The real determinant equals that of its complexification, so conjugate pairs require no extra multiplicity. Integrating the Gaussian in (2) gives
$$
 (2\pi)^{9(V-1)/2}(\det'\Delta)^{-9/2}.
$$

**Constant modes.** In (5) of the central-holonomy calculation, fix the longest-column label $m$, the color axis $n$ and the direction parameters $t_m=1$, $|t_i|<1$ for $i\ne m$. For each of the two orthogonal components of $w$ separately, write $u$ for its three values at $i\ne m$, $t'$ for the corresponding components of $t$. Expansion gives
$$
 \sum_{i<j}|t_i w_j-t_j w_i|^2
 =|t|^2\sum_i |w_i|^2-\left|\sum_i t_i w_i\right|^2 .
$$
Crossing with $n$ preserves the plane norm. The matrix on $u$ is $|t|^2 1-t't'^T$, with eigenvalues $|t|^2,|t|^2,1$. The two independent integrations therefore give $(2\pi/V)^3 |t|^{-4}$. On $S^3$ the chart $t/|t|$ has surface density $|t|^{-4}\,d^3t'$: the differential Gram matrix is $|t|^{-2}(1-t't'^T/|t|^2)$ of determinant $|t|^{-8}$. Summing over $m$ covers exactly the half of the sphere whose largest absolute component is positive, up to null ties, of total area $\pi^2$. Together with the $S^2$ color area, the sixteen independent central choices and the radial factor $1/2$, (5) gives
$$
 (16/2)\,(4\pi)\,\pi^2(2\pi/V)^3=256\pi^6/V^3 .
$$
The powers combine as $6-3/2-3=3/2$ for $V$ and $3/2-9/2=-3$ for $\det'\Delta$. No free-energy subtraction beyond the explicitly displayed plaquette peak enters the limit.

