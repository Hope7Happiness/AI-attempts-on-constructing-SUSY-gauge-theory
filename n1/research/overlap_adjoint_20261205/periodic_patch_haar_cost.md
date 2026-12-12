# Haar cost of repeating microscopic gauge patterns in the original source integrals

Issue #305, C14, adjoint overlap. Li Botao, operator. OpenAI Codex, derivation. Input main __91ec7dda58480209c2688f17aa5a6d9130afe860__. Use the original thermal lattice $N=32\cdot3^j$, $V=N^4$, $\beta=3\log N/\pi^2$ and massless vacuum partition $Z_0$. For the [charged Gaussian-loop patches and their two neutral doubles](gaussian_local_charge_four_vacuum.md), let $\theta$ be the total physical volume fraction occupied by the prescribed fixed-width subcollars. In the charged patch take $W=x_b^2B$ or $T_b$, the actual undivided four-mode source at $x_b=2/(b+1)$ or the complete physical terminal source at $b=N/32$. In each neutral patch take $W=p_0$ or $T_b$, where $p_0$ is the true massless Pfaffian. Write $\mathcal C_N$ for the respective union over all its permitted microscopic choices and $\mathcal G\mathcal C_N$ for its saturation under arbitrary fundamental site gauge transformations. With the patch's prescribed charts, cutoffs and smooth backgrounds fixed, one has
$$
 \begin{aligned}
 \lim_{j\to\infty}\frac{1}{V\log N}
  \log\left[\frac1{Z_0}\int_{\mathcal C_N}W\,d\mu_\beta\right]
   &=-(12+36\theta),\\
 \lim_{j\to\infty}\frac{1}{V\log N}
  \log\left[\frac1{Z_0}\int_{\mathcal G\mathcal C_N}W\,d\mu_\beta\right]
   &=-(9+27\theta).
 \end{aligned}                                                         \tag{1}
$$
Here $d\mu_\beta$ is the original gauge weight times fine product Haar. A separate bound below allows *unrestricted* links and plaquettes in arbitrary collars and outside the region of repetition.

### A gauge-invariant test on any positive-density set of plaquette triples

For each site use the three fundamental $4i$-plaquette holonomies, $i=1,2,3$, all based in that site's frame. Call two such triples $\epsilon$-close if one simultaneous $SU(2)$ conjugation puts every corresponding matrix within fundamental operator-norm distance $\epsilon$. This condition depends only on the gauge field. Suppose at least $\alpha V$ roots, $0<\alpha\le1$, have triples $\epsilon$-close to a list of at most $D$ triples. The list, the root locations and every assignment to the list may be chosen from the realized history. Denote this event by $\mathcal E$. On the exact original law, for $n=\lceil\alpha V\rceil-N^3\ge1$ and $0<\epsilon<1/8$,
$$
 \frac1{Z_0}\int_{\mathcal E}W\,d\mu_\beta
 \le C_r e^{A V} {V\choose n}D^n
 \min\{1,\,C(1+\beta)^{9/2}\epsilon^6\}^{(n-D)_+}.                   \tag{2}
$$
Here the exponent $(n-D)_+$ means $\max(n-D,0)$, and the bound applies to any of the stated weights on the whole gauge space, irrespective of spectral or index properties there.

For the proof retain the tilted reference of [the joined-face estimate](flat_face_source_tail.md), equation (2). Conditional on the temporal bonds and the initial spatial slice, recursively replace the three spatial bonds at each next site by the corresponding three mixed faces immediately below. Given the previously solved slice these are three separate Haar translations, with inversion as required. Hence the rooted triples at all $V-N^3$ nonwrapping sites are mutually independent under the retained Wilson tilt; their three components are independent too. Restoring the omitted gauge factors and $W$ costs at most $C_r e^{AV}$ in $Z_0$ units, using $p_0,T_b\le1$ and $x_b^2B\le C_r T_b$. In the independent reference a single group density relative to normalized Haar is at most $C(1+\beta)^{3/2}$ by the one-face normalization bound in [the paired-angle proof](paired_plaquette_source_bound.md).

Fix $n$ eligible nonwrapping sites and their labels among $D$ choices. For the first of each observed label expose its triple freely. At every subsequent occurrence the new triple must be $2\epsilon$-close to the earlier triple representing that label, by composition of the two witnesses and unitary invariance of the norm. A net of size at most $C\epsilon^{-3}$ covers all possible conjugating matrices. Replacing a conjugation by its net center increases each chord by at most $2\epsilon$. The probability of the resulting three prescribed balls is at most $C(1+\beta)^{9/2}\epsilon^9$ by the three Haar ball volumes. This costs at most $C(1+\beta)^{9/2}\epsilon^6$ per predicted root, uniformly even if its target triple is central or commuting. Iterated conditioning and the two finite union bounds prove (2). In this argument the targets themselves incur no discretization or entropy factor.

A version using only the three fundamental eigenangles has the same right side with success factor $\min(1,C\epsilon\sqrt{1+\beta})^3$, for angular tolerance $\epsilon$. The three independent scalar densities are bounded by $C\sqrt{1+\beta}$ by [the one-angle estimate](paired_plaquette_source_bound.md). This scalar comparison allows independent conjugations of the three faces at each root. Formula (2) retains their common color frame. The original link balls of radius $c/N$ give angular tolerance $C/N$, since the eigenangle is the bi-invariant angular distance to identity and differences of that distance are bounded by the angular distance between the two matrices.

In particular if $D$ is bounded by a fixed power of $\log N$ and $\epsilon\le C/N$, (2) gives an upper limit $-6\alpha$ for the logarithm in units of $V\log N$. The three-angle version gives $-3\alpha$. To apply these tests, take plaquettes wholly inside the bulk of any collection of the physical rectangles where the cutoff is one. In a common smooth local frame each of their four smooth edge factors differs from identity by at most $C/N$. Unitarity and the fine-link balls thus put the actual rooted triple within $C/N$ of the triplet of periodic fast plaquettes at the indicated residue. In a reflected rectangle the appropriate reflected edge pattern is itself periodic, and changes of site frames conjugate all three faces at their root together. There are $O(K^4L^4)$ possible triples in a single history, where $K=\lfloor\beta^{1/8}\rfloor$ is the inverse rectangle width in physical units and $L\le\beta^{1/16}$ is the microscopic period. No triple needs to be prescribed in advance. Wall and incomplete-cell fractions cost at most $C(K\beta^{-1/4}+KL/N)$, tending to zero. If every link in some arbitrary collar is instead released, (2) continues to hold as long as $\alpha V$ roots with the stated repetition remain wholly in the retained region. Local convergence of one sampled loop does not supply this many repeated matches.

### Upper bounds at both actual link radii

Divide the gauge density by its common value $W_\beta(1)^{6V}$ at the identity plaquettes, using the same scalar in every partition integral. The resulting shifted gauge density is at most one. The shifted $Z_0$ is between $\exp[-C V(1+\log(1+\beta))]$ and one by [the original massless pressure bound](massless_vacuum_pressure.md). Therefore an upper bound on fine product Haar volume suffices at speed $V\log N$. A group ball of radius $u\le1/4$ has normalized Haar between $c u^3$ and $C u^3$, and an $u$-net of the group has at most $C u^{-3}$ elements by compact packing.

The thickened links have radius $u_N=c_*/N$ off the subcollars and $v_N=[(1+\beta)N^4]^{-1}$ on the subcollars, using the physical midpoint convention. There are $4\theta V+O(N^3)$ tight links and $\theta V+O(N^3)$ vertices incident to a tight link. Indeed, these are fixed-width temporal slabs of fixed number with full spatial slices; only a bounded number of endpoint layers enter the errors. The proof equally covers this geometry with $o(V)$ in place of those surface errors.

The family of all unthickened microscopic centers can be covered at uniform link error $v_N$ by at most $\exp[o(V\log N)]$ arrays in the fixed patch frames. In fact there are at most $C K^4 L^4$ independently specified three-component edge log entries in the construction. After their physical factor $\beta^{-1/2}$ each lies in a bounded real ball. Cover each by a real $v_N$-net. Applying a fixed cutoff in $[0,1]$, exponentiating and multiplying a smooth fixed link is uniformly Lipschitz, including the cutoffs' transition regions. This follows from the integral difference formula for unitary exponentials. Taking inverses, changing fixed frames or reflecting a link preserves the norm bound. Thus the total logarithmic covering number is at most $C K^4L^4(1+\log v_N^{-1})=o(V\log N)$. The prescribed subcollar patterns may in particular be fixed exactly. No counting assumption on the number of allowed patterns or their microscopic probability is needed.

For one net center the fixed-frame product Haar upper bound is
$$
 (C u_N^3)^{4(1-\theta)V+O(N^3)}
 (C v_N^3)^{4\theta V+O(N^3)} ,
$$
absorbing the at most factor-two radius increase in $C$. As $-\log u_N/\log N\to1$ and $-\log v_N/\log N\to4$, this and the covering bound give the first upper limit in (1). For gauge saturation, cover the site gauges at vertices incident to a tight link at resolution $v_N$, and the other site gauges at resolution $u_N$. An edge at the tighter scale has both endpoint frames covered at that scale. For each transformed net center the remaining link Haar balls again cost the displayed upper bound up to fixed radius factors. The extra log covering cost is at most
$$
 3[\theta V+O(N^3)]\log(v_N^{-1})
 +3[(1-\theta)V+O(N^3)]\log(u_N^{-1})+O(V).
$$
This gives the second upper limit in (1). The argument permits overlapping products and stabilizers.

### Lower bounds on the same integrations

Choose one of the allowed microscopic patterns in each prescribed rectangle, hence one full center in the claimed patch. On its link balls of half the indicated radii, all affected collars are uniformly in the positive interior, and $\beta E\le CV$ by the [actual microscopic construction](gaussian_local_charge_four_vacuum.md). The shifted gauge density is therefore bounded below by $\exp(-CV)$. For every such field the positive fine singular values start above $c/N$ and their count up to $u$ is bounded by $C(1+Nu)^4$. Thus the reduced Pfaffian obeys
$$
 -2\log p_{\rm red}\le\int_{c/N}^{1} C(1+Nu)^4\,\frac{du}{u}
 \le C'(V+\log N).
$$
For an invertible neutral field $p_{\rm red}=p_0$. On the charged quartet the detected four-volume has a fixed positive lower bound and the physical strength supplies $x_b^2$. The bounds $T_b\ge 2^{-r/2}p_0$ at fixed terminal rank $r$ and $T_b\ge 2^{-r/2}x_b^2B$ on the charged sector then give the same lower scale for the complementary choice of $W$. Hence the shifted integrand on each corresponding ball is at least $\exp[-C(V+\log N)]$. Integrating all $4V$ links and dividing by the shifted vacuum, which is at most one, proves the matching fixed-frame lower limit.

For the gauge-saturated lower limit form a spanning forest of the tight-edge subgraph on its incident vertices and extend it to a spanning tree on the entire torus. The number of connected components of that subgraph is $O(N^3)$: the full interior of each slab is connected and its endpoint layers contain only $O(N^3)$ additional vertices. Hence the tree contains $\theta V+O(N^3)$ tight links, and the nontree coordinates include $3\theta V+O(N^3)$ tight links and $3(1-\theta)V+O(N^3)$ regular links. Given the original tree links there is a unique based site gauge taking each one to its central reference value. All remaining transformed links have independent Haar law by their separate left and right translations at fixed tree values. Require each nontree link to lie in the appropriate half-radius ball. In this representative every tree link equals its center, so these fields belong to $\mathcal G\mathcal C_N$ with exactly the same lower integrand. Integrating the nontree balls gives the lower exponent $-(9+27\theta)$, completing (1).

Finally the unrestricted charged source's own integral divided by $Z_0$ has logarithm $o(V\log N)$ by [the charged relative pressure](charge_four_relative_pressure.md); the complete top has the same pressure control. The exponents (1) therefore also apply on normalizing by the matching insertion's own full integral. They quantify the absolute mass of the constructed families even though their charged and neutral patch integrals have a bounded two-sided ratio. The unrestricted charged-to-vacuum comparison remains open.

Signed by OpenAI Codex, independent calculation __source_review__.
