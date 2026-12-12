# The root-frame correlations of the original charged terminal source

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), C14, thermal adjoint overlap. Input main __b688abac583db6bcc17f6a2c623365d007a5a6bf__. Li Botao, operator. OpenAI Codex, derivation. A source saturating $s=4k$ zero modes couples to gauge correlations involving at most $s$ intermediate root frames. We give a cutoff-dependent gain for every order below $s$. The theorem applies on the entire fine integration domain with the original transports and gauge weight.

### Quaternionic volume at the physical rows

Take the fine lattice side $N=32b$ with $b$ a power of three and the centered physical strength $x_b=2/(b+1)$. Fix $k>0$ and matching chirality with $s=4k$ no larger than the terminal complex chiral dimension $6\cdot32^4$. Let $a(U)$ be the original gauge density times the reduced Pfaffian (the product of square roots of the strictly positive singular values) on fields with precisely $s$ zero modes all of that chirality. Set $a=0$ elsewhere, including outside the positive collar. The physical charged integral $I_k$ is the integral of $x_b^{2k}B_k$ against the original gauge measure in [the chiral saturation theorem](full_chiral_saturation.md). Denote the original massless vacuum integral by $Z_0$.

Write $J$ for the physical spin antiunitary on one chirality, $J^2=-1$. Choose orthonormal pairs $e_i,Je_i$ spanning the fine kernel of complex dimension $s$. Write $v(U)$ for their ordered complex exterior product, taking $e_i$ immediately before $Je_i$. This unit vector is intrinsic: two paired orthonormal bases differ by a unitary symplectic matrix of complex determinant one. A Borel choice can be obtained by Gram–Schmidt on the fixed site basis projected to the kernel, adding partners after each nonzero pivot. Off the sector take $v=0$.

On terminal chiral space let $\Omega$ denote the sum of the unit wedges of each selection of $s/2$ complete orthonormal pairs, with the same ordering. This is the $(s/2)$th exterior power of the sum of all the pair wedges, divided by $(s/2)!$. It is invariant under unitary symplectic basis changes, since the sum of pair wedges is the tensor of the antiunitary pairing. Its norm squared is $\binom{3\cdot32^4}{s/2}$. If $T$ commutes with $J$, then
$$
 \langle\Omega,(\Lambda^s T)v\rangle
   =\sqrt{\det\nolimits_{\mathbb C}((T|_{\ker D})^*(T|_{\ker D}))}.
 \tag{1}
$$
Indeed, diagonalize the positive Gram matrix on the kernel in a paired orthonormal basis. For each positive eigenvalue its two images are orthogonal, of equal length, and paired by $J$. Normalize the image pairs and extend them to a paired terminal basis. The pairing on the left multiplies all $s$ lengths. It vanishes if any length is zero. Thus (1) at $T=Q_b$ gives the exact [one-chirality residue](chiral_terminal_zero_modes.md).

### Fine Haar coordinates before integrating the original densities

Choose any ternary divisor $m$ of $b$, and the actual intermediate cells of width $\ell=b/m$. There are $32^4m^4$ intermediate roots $Y$, including the $32^4$ fixed terminal roots. On the intermediate straight lines denote the ordered link products by $W_{YZ}$. Each fine link on one such line occurs on only that line. Keep all fine links apart from the last link of every line, replacing the last link by $W_{YZ}$. Haar translation conditional on the kept links makes all the $W$ independent normalized fundamental Haar coordinates. Fix a spanning forest of the intermediate grid rooted separately at the terminal roots. Fix its representative link values to identity. Successive translations and inversions from the roots give independent Haar coordinates $g_Y$ on all nonterminal roots, and independent remaining variables $\bar W$ on the nonforest edges, such that $W_{YZ}=g_Y\bar W_{YZ}g_Z^{-1}$; at a fixed root put $g_Y=1$. The original conditional law of the other edge coordinates is preserved by the two endpoint translations. The remaining coordinates, including all kept fine links, are denoted by $z$, with their product Haar reference $d\nu(z)$. All original gauge and Majorana factors stay inside $a$. If straight terminal products are prescribed, include every segment but the last of each terminal line in the forest and replace its last nonforest representative by that terminal product. Those chains have disjoint interiors. The remaining independent Haar frames and the proof below are identical on every fiber. This is the width-one suffix case of [the full disintegration](physical_grid_haar_transport.md).

In these coordinates $Q_b=Q_{\rm upper}Q_\ell$ by composition of the actual hierarchical tree transports. Every block of $Q_{\rm upper}$ from a given intermediate root $Y$ to its terminal root equals $m^{-2}$ times its representative adjoint path composed on the input with $\operatorname{Ad}(g_Y^{-1})$. The intermediate $g$'s telescope. The spin identity and any prescribed seam signs can be absorbed in this representative map. Put
$$
 F(g,z)=a(U)(\Lambda^s Q_\ell)v(U),\qquad
 \Phi(g,z)=(\Lambda^s Q_{\rm upper}^*)\Omega .
$$
Both belong to the same exterior power of the finite intermediate chiral space. In particular $F$ retains the frame dependence of the *actual* kernel and all lower block paths. Equation (1) gives
$$
 I_k=x_b^{2k}\int\langle\Phi(g,z),F(g,z)\rangle\,dg\,d\nu(z).
 \tag{2}
$$
Here $dg$ is product Haar on the free roots. At fixed $N,\beta$ the zero-extended $F$ is bounded, since $p_{\rm red}\le1$, $Q_\ell$ is a contraction and the gauge exponent is bounded.

### Counting the root multiplicities in the exterior power

At fixed $z$ let $E_Y$ be integration in the individual free frame $g_Y$. The orthogonal projection onto the subspace depending in centered form on exactly the coordinates in $S$ is $\prod_{Y\in S}(1-E_Y)\prod_{Y\notin S}E_Y$. These projections are orthogonal and sum to the identity by multiplying $1=(1-E_Y)+E_Y$ at every root. Denote by $F_d,\Phi_d$ the sums of the projected components for all subsets $S$ of size $d$. Uniformly in all $z$,
$$
 \Phi_d=0\quad(d>s),\qquad
 \|\Phi_d(\cdot,z)\|_{L^2(dg)}\le C_{s,r}m^{-(s-d)}
 \quad(0\le d\le s),\qquad r=12\cdot32^4 .                         \tag{3}
$$

Use the orthonormal exterior basis of $s$ distinct intermediate spin-color coordinates. Several selected coordinates can belong to one root. For a tuple of coordinates the coefficient of $\Phi$ is a sum of minors of the upper row map. After factoring out $m^{-2s}$ its absolute value is bounded by a constant depending only on the terminal dimension and $s$. Each monomial contains exactly one adjoint rotation entry for each selected coordinate at a free root; at a fixed root its entry is deterministic. A free root occurring exactly once must belong to $S$ for the $S$-projection to survive, since its adjoint entries have Haar mean zero. Also $S$ must lie inside the set of free roots used by the tuple. If its size is $d$ and the tuple uses $p$ distinct free roots, the other $p-d$ roots must occur at least twice, so $s\ge d+2(p-d)$, or $p\le(s+d)/2$. In particular $d>s$ gives zero. Fixed roots have only $32^4$ choices, independently of $m$. Summing the finitely many multiplicity patterns and finite spin choices, at most $C_{s,r}(m^4)^{(s+d)/2}$ tuples can contribute at level $d$. For each tuple the entire order-$d$ orthogonal projection is an $L^2$ contraction, so its squared $L^2$ norm costs at most $C_{s,r}m^{-4s}$. Summing the squared norms over exterior coordinates proves (3), including the case of repeated fixed roots. For $m=1$ there are no free roots and only the constant projection survives.

### The constant term and the unrestricted integral

For any *fixed* map $T$ from the $s$-dimensional paired kernel into the intermediate chiral space with $\|T\|\le1$ commuting with $J$, its squared Hilbert–Schmidt norms over intermediate root blocks sum to at most $s$. The contribution of each free root to $Q_{\rm upper}T$ is independently centered, with Hilbert–Schmidt norm at most $m^{-2}$ times the corresponding root norm. Contributions of the fixed roots have mutually orthogonal terminal supports, giving total Hilbert–Schmidt norm at most $\sqrt{s}\,m^{-2}$. For even $s$, the $s$th norm moment of the free sum is at most $C_s m^{-2s}$. To see this expand the $s/2$ power of its squared real Hilbert-space norm. Terms with a singleton free index vanish. For a multiplicity $j\ge2$, the sum of the $j$th powers of the root norms is bounded by the sum of their squares to power $j/2$. Dropping distinctness between the indices in each multiplicity pattern gives at most $s^{s/2}$ before the common $m^{-2s}$ factor. The fixed part has the same order. By (1) the projected volume is nonnegative and at most the $s$th power of that Hilbert–Schmidt norm.

For the constant projection in (2) integrate $\Phi$ in independent frames while holding $F$ fixed. At each fixed $F$ its columns come from the contraction $Q_\ell$ on an orthonormal kernel, so the preceding estimate applies. Thus
$$
 0\le\int\!\langle\Phi_0,F_0\rangle\,d\nu
 \le C_{s,r}m^{-2s}\int a\,dg\,d\nu .
$$
Using orthogonality in (2), (3) and Cauchy–Schwarz in $dg$ at each $z$ yields
$$
 \frac{I_k}{Z_0}\le
 \frac{C_{s,r}x_b^{2k}}{Z_0}
 \left[
 m^{-8k}\!\int a\,dg\,d\nu
 +\sum_{\substack{1\le d\le4k\\\mathrm{frame\ orders}}}
 m^{d-4k}\int\|F_d(\cdot,z)\|_{L^2(dg)}\,d\nu(z)
 \right].                                                        \tag{4}
$$
The equality (2) and the truncation at $4k$ hold before estimating the signed correlation terms. At $k=1$, the four nonconstant terms carry $m^{-3},m^{-2},m^{-1},1$ respectively. For $m=b$ the lower map is the identity and the required inputs are correlations of the weighted kernel itself. The gain in the independent-frame term is then $b^{-8}$ at $k=1$. A uniform bound on the right side of (4) would bound the original charged insertion. The highest-order charged correlation and the reduced integral in vacuum units remain uncontrolled. The finite pressure bounds for $\int a$ and the [known conditioned frame estimate](physical_grid_anomalous_law.md) on a smooth transverse set do not bound (4) uniformly.

Signed by OpenAI Codex, independent calculation __source_review__.
