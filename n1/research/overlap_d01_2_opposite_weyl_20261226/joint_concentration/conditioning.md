# Removing the fluctuations inside conditional link boxes

Use [the inputs, law and notation](README.md). In particular all references outside this packet are to the exact revisions there. This calculation does not require R5's exceptional event estimate.

## 1. The spatial price in the four-sign law

Let $r(au,av)$ be physical maximum distance on the torus. The estimate we use is
$$
       q^2\,\mathbb E_0\sum_{u,v} (a^2+r(au,av)^2)
                      \|K(u,v)\|^2\ \le C_d .                     \tag{1}
$$
Here are details of the AP justification, since a transfer based only on the thermal title of [Endpoint (5)](../../overlap_adjoint_20261205/overlap_window_endpoint_dec25.md) would not suffice. We need only frequency one. We use the existing proof idea of [Distance §§1–2](../../overlap_adjoint_20261205/overlap_charged_distance_dec25.md) and Endpoint and make explicit the input changes.

Take the [raw complete-line marks (1)](../../overlap_adjoint_20261205/overlap_charged_measures_dec25.md) with signs $\sigma,-\sigma$ and coefficient $q$ each. These are the three color sums at the given chirality with the original chiral sign. Insert the two independent even labels on the fine centered word, **no** initial two-label preimage or scalar correction. The product is nonnegative on every component by [Square (1)](../../overlap_adjoint_20261205/overlap_division_square_dec24.md) and [AP measured §2 items 1–2](../../overlap_adjoint_20261205/overlap_ap_measured_dec25.md). On $p_0>0$ its value is $p_0 q^2/2$ times the squared Hilbert–Schmidt norm of the indicated Weyl block of $K(u,v)$. Indeed the opposite-line Pfaffian is minus the determinant of the quaternionic two-by-two block, and the negative line cancels this minus. The two spin rows have equal squared norm by [Rows (1)](../../overlap_adjoint_20261205/overlap_spectrum_rows_dec25.md). The remaining saturated contribution to the positive measure is kept before restriction.

Use Hierarchy §1 items 1–3 and §4 from the [inputs](README.md). By Running witness (2)–(3), on the charged block the condition numbers of $C_{s,0}$ are bounded and $\|L^{-3s}C_{s,0}\|\le C/(1+s)$. Consequently the two raw signs have bounded reference vectors even when the vectors depend on $N$. This follows by applying the inverse to $\|C_{N,0}\|$ times the respective coordinate, as in [Transport (5)](../../overlap_adjoint_20261205/overlap_charged_transport_dec25.md). The comparison is of **single** columns at this point. The profile is periodic in every direction since the two spin transitions have product one.

For clarity the test cost we need at level $s$ is $\max(\|f\|_\infty,L^{-s}{\rm Lip}(f))$ on the assigned argument sites. The first estimate in [Tests §2](../../overlap_adjoint_20261205/overlap_division_tests_dec24.md) and the first, unimproved bounds in [Connected (2)–(3)](../../overlap_adjoint_20261205/overlap_division_connected_dec24.md) work with this change as in Distance §1. They use entrywise bounds on profile restrictions to child supports, with norm at most one, and products on separate labels. We do not use the improved estimate on a general zero reading. In Tests (4)–(5) the constant part at a parent is unchanged. For a difference from that constant the supremum costs at most $C/n_0$ on a child and its child Lipschitz cost at most $L^{-1}$. Thus the error multiplier is $C_A L^{-1+1/100}<1/2$ for the original choices. This proves the same uniform bound on this single column. On the AP lifts every interior seam sign composes and the two profile slots carry the trivial character. There are no spin Fourier wave tests here beyond those already used to bound the charged matrices.

Thus one nonscalar increment has norm at most $C L^{-s}/(1+s)$ by $a_s^4 C_{s,0}$ in Tests §3. A single scalar vanishes by charge. For the two-label nonscalar increment and the newly extracted scalar the sum $H_s$ of the two rooted bounds satisfies
$$
 H_N=0,\qquad H_s\le CL H_{s+1}+ C L^{-2s}(1+s)^{-3/2}.
$$
Indeed the quadratic coefficient in Connected (3) costs at most $p_s\le C(1+s)^{1/2}$ on the two single increments since $p_s=(1+s)^{o(1)}$ up to a constant. The small radii cancel at this degree. Earlier scalars are not iterated. Summing the geometric series with $C/L<1$ yields $H_s\le C' L^{-2s}(1+s)^{-3/2}$ with spare support exponent.

On axis $\nu$ write $f(x)=\exp(2\pi i x_\nu/d)$. Evaluate the two-label scalar on $|f(x)-f(y)|^2$ as three separable tests. On a support of cover $k$ the arguments are within $D=C(1+k)b_s a_s$ of one center, $b_s=b(x_s)$ of Tests. Subtract $f$ at that center on **both** sides and expand the squared difference. The resulting linear differences cost $C_d(D+L^{-s})$ and their squared moduli $C_d(D^2+D L^{-s})$ in the stated test norm, by the Lipschitz product rule. Hence the cost is at most $C_d(1+k)^2(1+b_s)^2 L^{-2s}$, including a winding support by periodicity. Apply this cancellation before summing the scalar norms. Pay $(1+k)^2$ by the cover exponential. Counting $(n_0d)^4 L^{4s}$ roots gives a summable bound $C_d\sum_s(1+b_s)^2(1+s)^{-3/2}$ since $b_s=O(\log^2(2+s))$. The remaining two-label coefficient at level zero costs a fixed-period constant by [Scalar §4](../../overlap_adjoint_20261205/overlap_division_scalar_dec24.md) and the AP vacuum lower bound, using either two single increments or one double increment. Sum over axes, using $|e^{2\pi it/d}-1|\ge4|t|/d$ for $|t|\le d/2$. Positivity permits restriction to invertible fields and gives the $r^2$ part of (1). For the $a^2$ part, [local trace (1a)](../local_trace.md) at one gives $\mathbb E_0\|K\|^2\le C_d n^4$ by the unitary circle identity. Since $q\lesssim a$, this proves (1).

## 2. A local bound on arbitrary groups of sites

Let $a\le\rho\ll d$ be a physical length. Partition the fine sites into product boxes $Q$ of side between $\rho$ and $3\rho$ in physical units, up to endpoint convention. Use the analogous aligned partition of the continuous torus for link assignments. Such partitions exist by splitting each axis into nearly equal integer intervals. Write $F_Q=F1_Q$, $Z_Q=1_Q Z$. Then
$$
 q\,\mathbb E_0\sum_Q\big(\|F_Q K\|^2+\|K Z_Q\|^2\big)
                          \le C W_N\rho^2.                         \tag{2}
$$
The same holds with any history-dependent arrays of the same output sizes satisfying
$$
          \sup_x(\|F_x\|^2+\|Z_x\|^2)\le C a^5 Z_w.                 \tag{3}
$$
For the physical arrays, each coefficient is bounded by the path weights before cancellation. The four centered box convolutions, one uniform radix expansion through $N-j$ levels, the dilation $L^{3(N-j)/2}$, orthogonal transports with actual signs and the waves give (3) by [Probe §1](../../overlap_adjoint_20261205/overlap_spectrum_probe_dec25.md) and [Stationary §1](../../overlap_adjoint_20261205/overlap_occupied_stationary_dec24.md). In detail, any one of the four independent digit sums in the scalar majorant is uniform on $L^{4(N-j)}$ successive fine positions, with multiplicity bounded at fixed period and $j$. Convolution with the other probability weights preserves the bound. This is also the column bound in R5 §7. Neither physical row is changed to the scalar majorant.

To prove (2), at each site $y$ use
$$
       \sum_{x\in Q}(a^2+r(ax,ay)^2)^{-1}\le C\rho^2 a^{-4}.
$$
The closest $O((\rho/a)^4)$ sites suffice for this upper bound, with $O((1+k)^3)$ sites at lattice radius $k$. Apply weighted Cauchy–Schwarz to $\sum_{x\in Q} F_x K(x,y)$ using (3). The cost outside the weighted kernel square is at most $C a Z_w\rho^2$. Sum over the disjoint $Q$ and all $y$, then apply (1). The right end follows by the same calculation in the other index. In particular for $0<u\le1/2$,
$$
 \mathbb E_0\sum_{0<c\le u}\ \sum_Q
        \frac{\|F_Q E_c\|^2+\|E_c Z_Q\|^2}{q}
       \le C W_N (u/q)^2\rho^2.                                    \tag{4}
$$
Here $K$ on each height is $k_c$ times a unitary with $k_c^2\ge 3/(4u^2)$. There is no price for the number of heights. This bound controls positive projected **row** squares in each cell. It does not posit decorrelation between cells on the true law.

## 3. Conditioning on the shared fine gauge and walls

There is a useful application to the unresolved bulk of R4. We give the conditioning precisely, including which variables are **not** averaged. The structural inputs are the original local one-step implementation of [Density (3)](../../overlap_adjoint_20261205/overlap_mixed_density_dec25.md), [Repair §§1–3](../../overlap_adjoint_20261205/overlap_occupied_repair_dec24.md), [Integrand §1 and fixed stencils](../../overlap_adjoint_20261205/overlap_occupied_integrand_dec24.md), [Variation §§2–3](../../overlap_adjoint_20261205/overlap_division_variation_dec24.md) and the [November manuscript §7.1, §§118–119](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02). We specify the locality used so it can be checked independently. The result (2)–(4) and the geometric test on the original rows do not require this conditioning argument.

Freeze the microscopic links and **all reference randomness other than the intermediate link variables**. This includes discrete reference tags for choices, placement choices, repair instructions, independent Haar repair frames and tree labels. Do **not** freeze the values of link-dependent minimizing or axial frames, repaired links, predictions, or tags that reveal functions of the unfrozen links. Work with a fixed reference for the records, retaining every link-dependent choice likelihood. Only intermediate auxiliary **gauge links** will be resampled. At an input step $s+1\to s$ the link density at fixed records is the product of the local choice likelihood factors and
$$
     \prod_b Z_{\beta_{s+1}\kappa}^{-1}
          \exp[-\beta_{s+1}\kappa\,s_{\rm W}(U_b Q_b(V)^{-1})],
 \qquad s_{\rm W}(g)=1-\tfrac12\operatorname{Tr}g .
$$
Here $\beta_{s+1}$ denotes the step parameter of Density (3). The manuscript cited above, PDF SHA256 **1b010c933d7fa42ac693b6f3fba27ff1a7b9e32564d811ba5f66e10c814fac24**, pp. 36–38, gives a patch of side $(2J+6)L$ rounded to odd at fixed gauge smoothing index $J$. The root branch test, minimization, eligible axial choices and their likelihoods are within that patch. For a bond use its two such patches and length-$L$ connectors. Use a shared reference label at each site or bond, with likelihood one where the minimizing branch ignores the label. Trees have depth at most $4L$ inside their blocks. See also the discussion before (119.6), and (118.12) and Lemma 118.7 for support of the column before the stated adjoint modifications. Thus each predictor and choice likelihood reads a fixed stencil at fixed $L$. The reference law of an instruction field need not be a product on cells. It was frozen in full. The latter distinction is necessary since independence at a distance need not survive conditioning. Use the actual bare representation before integrating any ket. No effective action from the later integration is multiplied into this product. These uses of fixed local factors and of fixed stencils are explicit structural hypotheses on the prescribed kernel. A global extra acceptance test or conditioning on a later measured function of interiors would require an additional argument.

Each likelihood factor involving links at scale $s$ uses them within $C_L a_s$ of one another, including the constant adjacent-step ratio. Each matrix block of $S_s$ uses a fixed stencil about its root including both repair windows, and its root is within $C_L a_s$ of each endpoint it reaches. For fixed $x$, the level-$s$ dependence of the whole column $F_x$ (or $Z_x$) on links at that level is within $C'_L a_s$ of $ax$, by summing the finer path lengths and adjoining adjacent stencils. This holds even though a path from $x$ eventually reaches a distant coarse root. All distances use the torus with its chosen lifts.

Keep the auxiliary links at levels $0,\ldots,k$ fixed for $k\ge j$, where $a_k$ is comparable to $\rho$ (take the first such level with $a_k\le\rho$). In levels $k<s<N$ freeze the links starting within $C_* a_s$ of any box wall, with $C_*$ larger than the fixed stencil constants. Let $\mathscr H$ be all the frozen data. Almost surely given $\mathscr H$, the remaining auxiliary links have **independent laws across the interiors of distinct boxes**, with all scales within one box sampled jointly. Indeed every unfrozen argument of each factor lies in just one box if there are any. Group its full weight there. Haar reference measure and the resulting normalization then factor over boxes, even if some allowed choices have zeros. Zero conditional mass has null marginal and requires no normalization. Both $W_\beta$ and $p_0$ are already fixed. This does not factor the microscopic vacuum. At each unfrozen level only a fraction $O_L(\min(1,a_s/\rho))$ of links is a wall link, by counting rows of the grid.

Put $\bar F=\mathbb E_0(F\mid\mathscr H)$ and $\bar Z=\mathbb E_0(Z\mid\mathscr H)$. The differences $\dot F,\dot Z$ satisfy (3) with a fixed extra factor. Their column or row blocks have conditional mean zero and conditional cross covariance zero beyond $C_L\rho$, since the boxes meeting their unfrozen arguments are then disjoint. Consequently
$$
 q\mathbb E_0\big(\|\dot F K\|^2+\|K\dot Z\|^2\big)
    \le C W_N\rho^2,\qquad
 \mathbb E_0\sum_{0<c\le u}\frac{\|\dot F E_c\|^2+\|E_c\dot Z\|^2}{q}
    \le C W_N(u/q)^2\rho^2.                                        \tag{5}
$$
Indeed expand the squares in box pairs conditionally. $K$ and all projections are fixed. Each box has a bounded number of neighbors in this covariance. Use twice the real cross bounded by the sum of squares and then (2), followed by the same height argument as in (4).

For $\bar A_c=\bar F E_c K\bar Z$ one obtains
$$
  \mathbb E_0(A_c\mid\mathscr H)=\bar A_c,\qquad
  \left[\mathbb E_0\left(\sum_c\|A_c-\bar A_c\|\right)^2\right]^{1/2}
                            \le C W_N\rho .                        \tag{6}
$$
For the first equality take $C_L\rho<\Delta$ with the enlarged constant so the supports involve disjoint interiors. For the second expand the difference into $\dot F E_c K Z+\bar F E_c K\dot Z$. By height orthogonality the sum is bounded by $\|\dot F K\|\|Z\|+\|\bar F\|\|K\dot Z\|$. Use (5) and the deterministic row bound, also valid after conditional averaging. The second estimate holds even for masks and bounded spectators chosen **after** all variables. The first equality only passes through frozen tests. In particular $a\ll\rho=\ell^{-A}$ with $A>b$ gives an actual small absolute variation cost for these fluctuations on the entire law, all heights at once. The conditional mean can still contain the full unresolved long-distance signal.
