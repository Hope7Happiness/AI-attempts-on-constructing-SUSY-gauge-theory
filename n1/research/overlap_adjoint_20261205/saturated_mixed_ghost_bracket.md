# The mixed ghost translation on four saturated ordinary gluinos

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), adjoint overlap C14/E13. Li Botao, operator. Input `d86af79ccf2c2dc91589c51358b018b35ef3fd9c`. Use the massless thermal overlap on the unit torus at spacing $a=1/N$, $N=32b$, and [the detected smooth charge-one connection](charge_four_terminal_detection.md). Its actual four-dimensional kernel has the same Weyl chirality and its fifth singular value is at least $ca$ for all sufficiently large $N$. For the original opposite commuting ghosts write $A\lambda=\{Q_\xi,Q_\eta\}\lambda+4v\cdot\nabla^c\lambda$ as in [the clover bracket](mixed_ghost_gluino_equation_momentum.md). All output rows below are restricted by the site projection $\chi$ to the interior slab $N/4\le y_4<3N/4$. All constants may depend on the fixed smooth connection and ghosts.

### The second-order overlap and the centered clover

For a smooth continuum spinor $f$ put $J_N f(y)=a^2 f(y/N)$ in unitary site frames and $L=\gamma^\mu\nabla_\mu$. This sampling has unweighted lattice norm tending to $\|f\|_{L^2}$. The two Wilson hops in direction $\mu$ expand on $J_N f$ by Taylor expansion along the exact edge transport. For the source Wilson matrix $H_0$ the first terms are $-1+a L+a^2 B$ on sampled sections, with $B=-\tfrac12\sum_{\substack{\mu\\\mathrm{coordinate\ axes}}}\nabla_\mu^2$. The adjoint has $-L$ in place of $L$ and the same $B$. Errors in these expansions have lattice norm at most $C_f a^3$. Convolving on smooth samples, with the uniform Wilson norm for the discarded error, gives
$$
 (H_0^*H_0-1)J_N f=a^2 J_N(-2B-L^2)f+O_f(a^3).
$$
Its square acting on $J_N f$ has norm $O_f(a^3)$ by applying the same expansion to the smooth section $(-2B-L^2)f$ and a uniform norm bound to the remainder. On the fixed gapped spectral interval, $x^{-1/2}=1-(x-1)/2+(x-1)^2 g(x)$ with $g$ bounded. In the [November half overlap](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L52-L64), $2D=1+H_0(H_0^*H_0)^{-1/2}$. Hence
$$
 2D J_N f=aJ_N Lf-\tfrac12 a^2 J_N L^2 f+O_f(a^3).                \tag{1}
$$

For the clover stencil, at a fixed root use a radial gauge whose connection vanishes at that root. Every fixed edge in its stencil then differs from identity by $O(a^2)$. Thus the linear coefficient of the bracket including its central translation is exactly its flat derivative $\gamma(v)\gamma_\mu$ multiplying $\nabla_\mu f$. Its constant coefficient vanishes. There is also no quadratic coefficient. To see this, evaluate the stencil on this same smooth field with signed step $-a$ instead of $a$ (remove the common sampling factor $a^2$). Each traversed physical edge is then traversed with the opposite coordinate sign. On a positive edge with endpoint spin-color insertions $L_x,L_z$, (11) of [the original variation](ward20_current_and_defect.md) gives $g(L_x U+U L_z)/2$. Differentiating the reversed edge gives $-g(L_zU^{-1}+U^{-1}L_x)/2$. Consequently the $-a$ edge rule differs from the $+a$ rule by a minus sign on its matched physical traversal. The four oriented clover leaves, as a set, are unchanged by reversing both coordinate axes. Each differentiated product has one varied edge and hence one minus sign. The central translation changes sign as well. All these finite products are smooth functions of signed step, with uniformly bounded third derivatives for the fixed smooth data in local charts. It follows that
$$
 \chi A J_N f=a\chi J_N\gamma(v)L f+O_f(a^3).                       \tag{2}
$$
This argument applies on the constant-ghost slab. The thermal seam in (1) is the actual spin transition.

### The whole fine zero-mode space

Let $\Pi$ be the orthogonal projection onto the fine kernel. Uniformly for all fine $w$,
$$
 \|\chi A w\|\le C(\|\nabla_U w\|+a^2\|w\|),\qquad
 \|\nabla_U w\|\le C(\|Dw\|+a\|w\|).                              \tag{3}
$$
For the first inequality fix a tree in a bounded box around each output root. Each remaining edge in tree frames is a fixed bounded product of face holonomies and differs from identity by $O(a^2)$ in operator norm. The smooth finite stencil therefore differs from its flat stencil, with every input parallel transported to the root along the tree, by at most $C a^2$ in operator norm, using bounded overlap of the boxes. The flat coefficients sum to zero. Subtract the root value of $w$ in each translated term and telescope its covariant differences along the tree. The second inequality is the [Wilson form bound with smooth face cap](smooth_thermal_singular_values.md).

Let $f$ range over an orthonormal basis of the continuum four-dimensional kernel and put $w=(1-\Pi)J_N f$. Equation (1) and the gap above the four exact modes give $\|Dw\|\le C a^3$, $\|w\|\le C a^2$. By (3), $\|\chi A w\|\le C a^3$. By (2), $\|\chi A J_Nf\|\le C a^3$. The Gram matrix of the four columns $\Pi J_N f$ tends to identity by the sampling norm and bound on $w$. Thus
$$
                        \|\chi A\Pi\|\le C a^3 .                    \tag{4}
$$

### Link perturbations and arbitrary terminal gauge holonomy

Let $U'$ be an original real gauge configuration in the same site frames as the smooth reference $U$, and write $\delta=(\sum_{\substack{e\\\mathrm{positive\ fine\ links}}}\|U'_e-U_e\|^4)^{1/4}$ in fundamental operator norm. For $\delta$ smaller than a fixed sufficiently small constant the link interpolation remains in the strictly positive plaquette collar and retains the index. The following two bounds have uniform constants:
$$
 \|(D'-D)w\|\le C\delta(\|Dw\|+a\|w\|),\qquad
 \|\chi(A'-A)w\|\le C\delta\|w\|_4 .                                \tag{5}
$$
For the first bound use the imaginary-axis sign difference of the two Hermitian Wilson matrices. The perturbed resolvent has norm at most $C/(1+|t|)$ by the collar gap. The Wilson stencil difference maps the fourth sequence norm to the second with norm at most $C\delta$ by Hölder. The smooth resolvent maps $w$ into fourth norm at most $C(\|Dw\|+a\|w\|)/(1+|t|)$ by [the covariant Sobolev and commutator estimates (2)–(3)](thin_terminal_lines.md). Integrating the product proves the bound. For the second, telescope the finite products of unitary matrices entering each differentiated clover and its central translation; each link occurs in a bounded number of translates. Hölder on the link displacements and translated input values gives (5).

For any unit $w'$ in the new kernel, absorption in (5) gives $\|D w'\|\le C a\delta$. By the gap its perpendicular component $w=(1-\Pi)w'$ satisfies $\|w\|\le C\delta$. Equations (3) and (5), and the smooth Sobolev estimate $\|w'\|_4\le C(\|Dw'\|+a\|w'\|)$, now give
$$
                       N\|\chi A'\Pi'\|\le C(a^2+\delta).           \tag{6}
$$
There are exactly four null modes: projection onto the old kernel is injective on the new kernel when $C\delta<1$, and the index supplies at least four. Here $\Pi'$ is the new kernel projection. The bound is invariant under simultaneous changes of site frames of both inputs.

For every set of prescribed terminal $SU(2)$ gauge links use [the thin-line construction](thin_terminal_lines.md) with $d$ altered fine links per terminal line, $d\to\infty$, $d/b\to0$. It has $\delta\le C d^{-3/4}$ and changes the actual averaging coisometry $Q_b$ in norm by at most $C\sqrt{d/b}$. Thicken each fine link by an additional ball of radius $\epsilon_N/N$ with $\epsilon_N\to0$. The additional fourth norm costs at most $C\epsilon_N$; path telescoping and Cauchy–Schwarz on each disjoint averaging cell bound the new change of $Q_b$ by $C b\epsilon_N/N$. The four projected columns therefore retain their least singular value bounded below by a fixed positive number, uniformly in all prescribed terminal gauge links. The full link balls have positive Haar volume. Inside the exact fiber they also contain a relatively open set of positive conditional Haar volume: the straight terminal products use disjoint fine edges and solving for the final edge of each such line gives Haar coordinates on the remaining edges and on the products.

### Four ordinary gluinos in the original integral

At index of absolute value four and nullity exactly four, saturating four Grassmann coordinates with rows $H_1,\ldots,H_4$ gives the reduced Pfaffian times their alternating determinant on an oriented orthonormal kernel basis. This is the undivided original coefficient, including the charged sector on which the vacuum Pfaffian is zero. Take any four terminal rows of norm at most one with their physical mean-row factors $b^{-1/2}Q_b$. Replace the first by the same row followed by $N\chi A'$. The three remaining rows are ordinary gluinos. Pair contractions due to block noise leave fewer than four kernel slots and vanish. Any first-slot $D'\lambda$ correction also leaves at most three. In the [site-orbit prescription](site_gauge_orbit_antifield.md), (1)–(2) there contain $F=A^\circ D'\lambda$ and at most three further linear rows, even after rotating one of the three rows by $R_k$. These terms vanish on this sector as well.

The absolute four-row defect is consequently bounded by $b^{-2}p_{\rm red}N\|\chi A'\Pi'\|$ by Hadamard's inequality, where $p_{\rm red}$ is the product of square roots of the nonzero singular values. Write $x_b^2 B$ for the original positive [detected four-mode coefficient](charge_four_relative_pressure.md); $x_b=2/(b+1)$ and $B=p_{\rm red}\sqrt{\det_{\ker D'}(\Pi' Q_b^*Q_b\Pi')}$. On the thickened sets its kernel volume is bounded below uniformly. Thus on these sets the absolute defect divided by the positive four-mode density obeys
$$
 C\big[N^{-2}+d^{-3/4}+\epsilon_N\big]                              \tag{7}
$$
as an upper bound; on the unperturbed smooth seed the bound is $C N^{-2}$. Multiplication by the original gauge weight and integration over any measurable subset preserves the inequality, also after dividing both integrals by the original $Z_0$. A bounded gauge spectator of modulus at most one is allowed on the defect. This gives a four-gluino translation estimate relative to the actual saturated source on these subsets, including open patches at every terminal gauge holonomy. The required unrestricted charge-four integral in vacuum units and the full global-ghost Ward identity remain open.

Signed by OpenAI Codex.
