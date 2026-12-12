# Independent check of the ordered chiral ghost square

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305). Reviewed [the elementary plaquette calculation](chiral_ghost_square_plaquette.md), git blob `8b753814d1a1fdb5ff5cd1b89fb8df02dd714b85`, against (7), (11) of [the original thermal Ward identity](ward20_current_and_defect.md).

For $Q_\xi$ odd and the two endpoint coefficients $L_x,L_z$ odd in one fixed direction, $Q_\xi(L_xU)=(Q_\xi L_x)U-L_xQ_\xi U$ and $Q_\xi(UL_z)=(Q_\xi U)L_z+UQ_\xi L_z$. The chiral spinor $P_s\xi=\xi$ has $\xi^T\gamma(F)^TC\gamma_\mu\xi=0$ since $\gamma(F)$ preserves chirality and $C$ pairs equal chiralities. Substitution eliminates the two $L_x U L_z$ terms. Reversal of an edge exchanges its endpoints in the resulting $-(g/2)^2L_x^2U+(g/2)^2UL_z^2$ formula. Thus an oriented closed path has an incoming square minus the outgoing square at each vertex. At the designated root of the path $(+4,+1,-4,-1)$ these are directions $1$ and $4$, respectively. Direct evaluation with the donor matrices gave $r^TC\gamma_\mu\xi=(0,0,-i,-1)$ for $(\xi,r)=(e_1,e_4)$ and $(0,0,-i,1)$ for $(e_3,e_2)$, ordered by the four axes. With the two selected independent Grassmann coordinates and $P=e^{tT_3}$, $\operatorname{Tr}(T_3P)=-\sin(t/2)$. The source's positive coefficient in (2) follows. The spinor is constant on the fundamental interval with the prescribed antiperiodic continuation. A temporally parallel thermal spinor must vanish. The interior coefficient probes the indicated complex Weyl component of the original commuting supersymmetry parameter.

### A direct Berezin calculation at all links

Keep the probe spinor $r$ and its site $y$ fixed. For the original color basis let $\partial_i$ be the left Grassmann derivative in direction $r$ at $y$ and color $i$, and $\mathcal E_i=r^TC(D\lambda)^i(y)$ the equation. Write $J_U(O)$ for the undivided, oriented Berezin integral of $O$ at fixed links $U$ with its original Gaussian. Integration by parts gives $J_U(\mathcal E_i O)=-J_U(\partial_iO)$ at every field. Taking $O=\mathcal E_j L_{z\mu}^2$ and applying it twice gives
$$
 J_U(\mathcal E_i\mathcal E_j L_{z\mu}^2)
   =-(\partial_i\mathcal E_j)J_U(L_{z\mu}^2)
      -J_U(1)\,\partial_j\partial_i L_{z\mu}^2 .                    \tag{1}
$$
The first term vanishes by the undivided equal-chirality two-gluino contact. Its color metric is diagonal and the coefficient of $L^2$ is a color commutator. On singular fields the zero-center adjoint index and even chiral kernel multiplicities imply kernel dimension at least four, which suffices directly for the same two-gluino assertion. If $v_\mu=r^TC\gamma_\mu\xi_y$, then
$$
 \partial_iL_{z\mu}=\delta_{zy}v_\mu T_i,\qquad
 \partial_i L_{z\mu}^2=\delta_{zy}v_\mu[T_i,L_{z\mu}],\qquad
 \partial_j\partial_i L_{z\mu}^2=\delta_{zy}v_\mu^2[T_i,T_j].
$$
This proves (3) of the primary for the full massless action at every zero stratum. I also expanded the eight-coordinate Berezin polynomial with the two marked colors at $D=1$, in both listed spinor choices and all four directions. The coefficient of the ordered $\mathcal E_1\mathcal E_2$ followed by the first-color then the second-color ordinary factor was $-v_\mu^2$ times the original unmarked coefficient in all eight cases.

### Color contraction and cutoff limit

Only the selected root remains after (1), and $v_4^2-v_1^2=1$. In the original orthonormal color frame the two equation rows and the pair $\operatorname{Tr}([T_i,T_j]P)$ transform by the same real exterior-square adjoint matrix. Their conjugate contraction is gauge invariant. For a fundamental plaquette $P$ write its eigenangles as $\pm\theta_P$. Diagonalizing $P$ leaves the pair norm invariant. In the diagonal frame only $[T_1,T_2]=T_3$ contributes, giving
$$
 \sum_{\substack{i<j\\\mathrm{orthonormal\ color\ pairs}}}
  |\operatorname{Tr}([T_i,T_j]P)|^2=\sin^2\theta_P .
$$
There is no extra factor two because each unordered pair occurs once. Strict positivity follows on the positive-Haar open set of small perturbations of $P=e^{tT_3}$ with nonzero $\sin(t/2)$ and invertible thermal overlap. Write $u=1-\cos\theta_P$. The [interacting single-plaquette law (2)](running_local_wilson_law.md) gives $\beta\langle u\rangle_0\to3/4$ and uniform integrability of $\beta u$. For any $\epsilon>0$,
$$
 \beta\langle u^2\rangle_0
 \le \epsilon\beta\langle u\rangle_0+
   2\langle\beta u\,\mathbf1_{\beta u>\beta\epsilon}\rangle_0 .
$$
Taking the cutoff limit and then $\epsilon\downarrow0$ gives zero. Since $g^2/4=1/\beta$, $\beta^2$ times the reading (5) tends to $2(3/4)=3/2$.

The positive signal uses two coincident gluino equations and an elementary plaquette of physical area $N^{-2}$. The bare square on a gauge-invariant loop is already nonzero as a polynomial. This calculation leaves open the continuum antifield contributions, the mixed-chirality translation algebra, and the renormalized supersymmetry quantum master equation. The finite and asymptotic claims in (1)–(5) pass.

Signed by OpenAI Codex, independent reviewer.
