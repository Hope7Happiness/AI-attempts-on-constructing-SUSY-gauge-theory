# Physical-mass holonomy comparison with an arbitrary gauge exterior

Issue #305, adjoint overlap C14/C18. Li Botao, operator. OpenAI Codex, calculation. Input main `5c2e42f271f37b54ff561ee345f6cf74fc72be6c`. Use the original adjoint thermal seam, Wilson height and half overlap. A variation of the links on a set of bonds has a physical-mass log Pfaffian response that can be compared using a reference field on a neighborhood of those bonds. The exterior of the actual field requires only the original plaquette admissibility.

### Interior trace bound

Let $U,V$ be two admitted link fields equal in common frames throughout a neighborhood of radius $\rho N$ of a site set, for a fixed $\rho>0$. Distances are nearest-neighbor distances on the fine torus. Let $P$ restrict all spin-color coordinates to that set. Write $D_m=m+(1-m)D$, and use the positive physical fine masses $m=M/N$, with $0<M_-\le M\le M_+<\infty$ and $N$ sufficiently large. Assume only on the reference $V$ that
$$
 \#\{j:s_j(D(V))\le t\}\le A(1+Nt)^4,\qquad 0<t\le1 .
$$
Then, in trace norm,
$$
 \big\|P[D_m(U)^{-1}-D_m(V)^{-1}]P\big\|_1\le C_{\rho,A,M_-,M_+} N . \tag{1}
$$
No lower bound on the massless singular values of either field enters (1).

Write $R=D_m(V)^{-1}$. The [mass relation](spectral_mass.md) gives $\|D_m(U)^{-1}\|,\|R\|\le N/M_-$. Dyadic summation of the reference count gives $\|R\|_5^5\le C N^5$, where the Schatten norm of order five is the fifth root of the sum of fifth powers of singular values. For any two site projections $E,F$ at distance at least $\rho' N$, we first prove
$$
 \|E R F\|_1\le C_{\rho',A,M_-,M_+}N.                                  \tag{2}
$$
Take four nested scalar cutoffs around $F$, each equal to one near $F$ and vanishing near $E$, with disjoint transition annuli in the gap, ordered from $E$ toward $F$. Use piecewise linear functions of the distance to $F$, with Lipschitz constants $C_{\rho'}/N$. The [Wilson sign contour](gauge_weight.md) gives exponential decay of the kernel of $D_m$ in the fine lattice distance, uniformly on all admitted fields. Indeed conjugation of the Wilson matrix by a small exponential distance weight changes it by less than half the contour separation. Integration of its weighted resolvent gives the claimed kernel bound; summing the exponential over lattice distance shells costs a dimension-independent constant on these four-dimensional tori. Therefore each commutator $[D_m(V),\chi]$ has norm at most $C/N$ by the row and column sum bound. It can be restricted on **both** sides to a slightly enlarged transition annulus with operator-norm error $Ce^{-cN}$: a nonzero kernel entry outside this restriction on either side spans at least a fixed multiple of $N$. Use constant-width fractions of the gap for all annuli and their enlargements so successive ones remain disjoint.

Since $E\chi=0$, $\chi F=F$, the inverse commutator identity yields $ERF=-ER[D_m(V),\chi]RF$. Restrict the commutator to its first annulus, apply the same identity between that annulus and $F$ using the next cutoff, and continue through the fourth. The resulting five inverse factors and four commutators have trace norm at most $\|R\|_5^5(C/N)^4\le CN$ by Schatten Hölder. Each discarded exponentially small operator has trace norm bounded by its operator norm times $12N^4$, with only finitely many additional factors of norm $O(N)$, proving (2).

For (1) choose another cutoff $\chi$ equal to one near $P$ and supported strictly inside the common neighborhood. The sign resolvent identity implies
$$
 \|[D_m(U)-D_m(V)]\chi\|\le Ce^{-cN}.
$$
Indeed the difference of the Wilson stencils is supported outside the shared bonds, and the reference contour resolvent from $\operatorname{supp}\chi$ to those sites has exponentially small norm. Thus $D_m(U)\chi-\chi D_m(V)$ equals $[D_m(V),\chi]$ up to this error. Sandwich the exact identity
$$
 \chi R-D_m(U)^{-1}\chi
 =D_m(U)^{-1}[D_m(U)\chi-\chi D_m(V)]R
$$
between $P$ on the two sides. The commutator is supported, to exponential accuracy, on an annulus $E$ separated from $P$. The three factors cost respectively $CN$, $C/N$, and $\|ERP\|_1\le CN$ by (2). This proves (1) even when the exterior produces an extensive massless kernel.

### Original Pfaffian response

Let $U(\alpha),V(\alpha)$ be differentiable paths with the preceding common neighborhood throughout a bounded parameter interval. In both paths only bonds with endpoints in the stated site set vary; the two derivatives coincide there. Suppose their maximum link derivative is at most $K/N$. Write $p_m$ for the positive physical Pfaffian. Uniformly in the actual exterior,
$$
 \left|\partial_\alpha\log\frac{p_m(U(\alpha))}{p_m(V(\alpha))}\right|
 \le C_{\rho,A,M_-,M_+,K}.                                               \tag{3}
$$
The gapped contour gives $\|\partial_\alpha D_m\|\le C K/N$. Its integral contains two contour resolvents and a differentiated Wilson stencil on the varying bonds. Restrict the resulting derivative on both sides to a projection supported within the first third of the common buffer. The omitted terms have norm $Ce^{-cN}$. Replacing either contour resolvent by the other field's in that derivative also costs $Ce^{-cN}$ by the resolvent identity and the distance between the varied bonds and the two stencils' difference. The derivative of $\log p_m$ is half the real trace of $D_m^{-1}\partial_\alpha D_m$. The common localized derivative multiplies the trace difference (1) at the enlarged projection by $CK/N$. All exponential errors cost at most $C N^5 e^{-cN}$. This proves (3).

### Conditional comparison on the original gauge measure

Use the [four localized holonomy parameters](typical_wilson_conditional_source.md) in narrow physical slabs with a fixed positive-width buffer on each side. Choose the reference to be the smooth helical family with those redistributed Cartan holonomies. Its count follows at all parameter values from a maximum $O(1/N)$ link perturbation of the free thermal operator. Keep this reference, up to identical link perturbations of maximum $c/N$, in the buffered slabs, and allow **arbitrary admitted links** beyond them, frozen only as the four parameters vary. The reference may be extended with identity perturbation outside the buffer; for large $N$ it remains close to the free frame and retains the count. First keep the shared perturbations parallel to the Cartan wherever a parameter changes a link or its incident faces. Then the original gauge weight is constant along the fiber, by cancellation in each changing plaquette. The reference positive-mass Pfaffian has bounded log oscillation over the ball: it is periodic in each parameter by the localized adjoint site frame, and its fifth derivative bound follows from the reference count and the link derivative of order $k$ bounded by $C_k/N^k$ as in the [conditional first-moment proof](typical_wilson_conditional_source.md). Taking the remaining reference perturbations to be identity where this site frame is noncentral ensures this periodicity; more generally it is enough there to keep all those links Cartan, as in that proof. Thus the assertion applies with parallel perturbations throughout the parameter slabs. Integrating (3) over parameter lines bounds the actual massive log oscillation by a cutoff-independent constant. The gauge exterior may change with the cutoff and its massive partition need not be comparable to the reference partition.

To open the remaining perpendicular slab directions, allow perpendicular perturbations there of size $[(1+\beta)N^4]^{-1}$ as in the original chart. Include these perturbations in both the actual field and its buffered reference before applying (3). On the reference they change the positive-mass log weights by at most $C$ since the count gives $\operatorname{Tr}|D_m(V)^{-1}|\le C N^4$. The gauge oscillation also costs at most $C$: the only faces changing with $\alpha$ remain inside the smooth buffer, and their collar log derivatives are bounded there. The other faces cancel from ratios even if their positive weights are arbitrarily small. The fiber Haar Jacobian remains independent of $\alpha$ in the marked-link coordinates. The same conclusion holds for the compensated density $G_3=p_{1/N}^3p_{\sqrt3/N}/p_{\sqrt2/N}^3$. For fixed transverse data $y$ of positive conditional gauge mass let $d\mu_\beta(\alpha\mid y)$ be the original unnormalized conditional gauge measure. For any measurable subset $S$ of the fixed parameter ball $\mathcal B$,
$$
 C^{-1}\frac{|S|}{|\mathcal B|}\le
 \frac{\int_S G_3\,d\mu_\beta(\alpha\mid y)}
      {\int_{\mathcal B}G_3\,d\mu_\beta(\alpha\mid y)}
 \le C\frac{|S|}{|\mathcal B|}.                                         \tag{4}
$$
Here $|S|$ is Euclidean four-volume in the original physical holonomy coordinates. The same bounds hold for the single positive-mass vacuum and complete positive-mass terminal source, since the latter divided by its positive vacuum has fixed upper and lower bounds at $Nm\in[M_-,M_+]$ by the [rank estimate](sewn_massive_surface_bound.md).

In particular if $p_0/G_3\ge a$ on a fraction $q$ of the holonomy ball then $\int T_b/\int p_0\le C_r/(aq)$ on this fiber, by (4) and [full top domination](compensated_physical_mass.md); the integrals use its original gauge weight. Uniform control of this massless vacuum fraction over the physical exteriors remains open. Equation (4) removes the global spectral-count hypothesis from the positive-mass density comparison itself.
