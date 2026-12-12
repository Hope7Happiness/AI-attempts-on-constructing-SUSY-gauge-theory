# Mixed link and gluino antifields in the massless source equations

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), input main `59808711413dc34795517db69bf58b530545f926`. Use the same compact, zero-center thermal massless law as in [the opposite-Weyl ghost calculation](mixed_ghost_gluino_equation_momentum.md). On the fine link and Grassmann variables let $\rho$ be the **unintegrated** density, the product of all plaquette weights times $\exp(\lambda^TCD\lambda/2)$, with the original Berezin orientation. Its Berezin integral is denoted by $\rho_0(U)$ and $Z_0=\int\rho_0\,dU$. By [the collar gap and zero extension](gauge_weight.md) these polynomials, including derivatives of their smooth coefficients, are globally defined. All identities below keep this single normalization.

### The two components of the mixed antifield

For an original link $e$, $X_{e,k}$ differentiates left multiplication by $\exp(tT_k)$, with $T_k=-i\sigma_k/2$ in the fundamental color frame. Write $b_{e,k}$ for the odd antifield coordinate paired with this vector, and $\lambda_I^*$ for the even gluino antifield of a site-spin-color coordinate $I$. Let $K_{e,k}^I(U,\lambda)$ be odd, smooth in links, polynomial in gluinos and bilinear in the opposite commuting Weyl ghosts. Put the odd link antifield first in $b_{e,k}\lambda_I^*K_{e,k}^I$, with contraction in the link frame and the full gluino coordinates. In the product Haar–Berezin measure the BV Laplacian on a single such term gives
$$
 \Delta\!\left(b_{e,k}\lambda_I^*\rho K_{e,k}^I\right)
  =\lambda_I^*X_{e,k}(\rho K_{e,k}^I)
      +b_{e,k}\partial_I(\rho K_{e,k}^I).                           \tag{1}
$$
Indeed $X_{e,k}\partial_{b_{e,k}}$ gives the first term. For the second, the left derivative $-\partial_I\partial_{\lambda_I^*}$ passes through the odd $b_{e,k}$. The link frame is Haar-divergence-free; the Lie bracket term from the noncoordinate frame needs two link-antifield derivatives and vanishes here. In particular $X_{e,k}$ differentiates the original collar, the overlap action and the gauge dependence in $K$. Keeping the QME convention $(S,B)-\hbar\Delta B$ for an added even polynomial $B$ gives the density $-\hbar\Delta(\rho B)$ when $\rho=e^{-S/\hbar}$ in the positive-weight region. We specify the contact below with $+\Delta(\rho B)$ as in (1); at the original dimensionless $\hbar=1$, the opposite sign of $B$ gives the same contact in the stated QME convention. The undivided formula (1) applies on the entire domain.

For every finite ordered source word $O$ with smooth link coefficients the two terms satisfy the exact identity
$$
 \int dU\,d\lambda\,
   \left[X_{e,k}(\rho K_{e,k}^I)\,\partial_I O+
     \partial_I(\rho K_{e,k}^I)\,X_{e,k}O\right]=0.                 \tag{2}
$$
The first integral is $-\int\rho K_{e,k}^I X_{e,k}\partial_I O$ by Haar invariance. The second is $+\int\rho K_{e,k}^I\partial_I X_{e,k}O$, since $\rho K$ is odd. These derivatives commute in the original fixed spin-color frame. Thus (2) includes the derivative of every link in every source row and the graded derivative at each gluino position. For instance for $O$ a single gauge-independent gluino coordinate times another one, Haar averaging the first output against the second separately gives zero. A gauge transporter between their sites changes this calculation.

### Exact offsite contact of the first output

Use the same root $y$, chiral projector $P_s=(1+s\,\mathrm{chir})/2$, and adjoint return path $T(y,z)$ from the [two-row momentum test (3)](mixed_ghost_gluino_equation_momentum.md). At a nonzero fixed offset $z-y$ select one positive link $e$ traversed once by this simple path. Write $R=T(y,z)$, including the real thermal sign when appropriate. It is real orthogonal in color and spin diagonal. For any smooth gauge-invariant spin matrix $M(U)$ commuting with chirality and bilinear in the ghosts, specify the component of $K$ at output $y$ by
$$
 K_{e,k}(y)=(X_{e,k}R)\,M(U)\lambda_z .                              \tag{3}
$$
Color and spin act on different factors. This defines a gauge-covariant mixed coefficient: $X_{e,k}$ has its generator frame at the tail of $e$, the input color is transported from $z$, and the output color lies at $y$. The kernel may be summed over finitely many offsets and roots by linearity.

Consider $X_{e,k}(\rho K_{e,k}(y))$ ordered before the ordinary row $T(y,w)\lambda_w$. Project both outputs on $P_s$, take their [ordinary bilinear spin transpose](chiral_supercurrent_contact.md) and the original color trace. The gluino contraction before taking $X_{e,k}$ vanishes at every field. For $w\ne z$ the same-chirality raw two-gluino coefficient is zero. For $w=z$ it is proportional to $\operatorname{Tr}_{\rm color}[(X_{e,k}R)R^T]=0$ by differentiating $RR^T=1$. Differentiating this **identically zero** unnormalized polynomial after Berezin integration leaves
$$
\begin{aligned}
 &\sum_{\substack{k=1,2,3\\\rm link\ generators}}
 \operatorname{Tr}_{\rm color}\int d\lambda\,
     P_s X_{e,k}(\rho K_{e,k}(y))\,[P_sT(y,w)\lambda_w]^T\\
 &\quad=6\,\delta_{wz}\,\rho_0(U)\,P_sM(U)C^{-1}P_s^T .             \tag{4}
\end{aligned}
$$
Specifically the differentiated last row gives the negative of the ordered contraction $-\rho_0 C^{-1}$ and the color factor
$\sum_{\substack{k=1,2,3\\\rm link\ generators}}
\operatorname{Tr}_{\rm color}[(X_{e,k}R)(X_{e,k}R)^T]=6$.
A forward traversal inserts $\operatorname{ad}T_k$ between orthogonal factors and a reverse traversal inserts its negative in transported frames. Each of the three adjoint generators has Frobenius norm squared two. This proves (4) with the full normalization also at vanishing vacuum Pfaffian. The result holds after multiplication by every bounded Borel gauge spectator $h$ since it already holds at fixed links. In particular the gauge dependence of $M$ produces no discarded derivative: it multiplies exactly the zero contraction before differentiation.

### Application to the mixed ghost bracket

In [the ordinary-gluino test (6)](mixed_ghost_gluino_equation_momentum.md) the bare first row is the mixed bracket plus $4v\cdot\nabla^c\lambda-2\gamma(v)D\lambda$, where $v_\mu=\xi^TC\gamma_\mu\eta$. A fixed nearest-neighbor choice of (3) suffices for its limiting coefficient. For $z=y+\epsilon\hat\mu$ use $M=\epsilon\gamma(v)\gamma_\mu/4$, $\epsilon=\pm1$, on that one link. In the source test the spin reading is the raw row times $-C$, summed with $i\sin(p\cdot(z-y)/N)$ for the original physical momentum $p$. Equation (4) contributes exactly
$$
 -3iN\sum_{\substack{\mu=1,\ldots,4\\\mathrm{lattice\ axes}}}
 \sin(p_\mu/N)P_s\gamma(v)\gamma_\mu P_s\,\langle h\rangle_0          \tag{5}
$$
to $N$ times that reading. It cancels the limiting ordinary contact (6) there, uniformly for $|h|\le1$, in either chirality. In particular it changes the symmetric spin part of an odd-in-offset contact as well as its antisymmetric spin part. For example at the two temporal neighbors use the donor columns $\xi=e_1$, $\eta=e_3$ from the cited test. On either two-component Weyl block the raw matrix in (4), divided formally by its vacuum coefficient where nonzero, is $-3\epsilon\operatorname{diag}(1,0)$. This follows directly from the donor charge matrix and (5); the undivided identity at the vacuum zeros is (4).

One can also prescribe the complete offsite contact at the original cutoff. Write $L_{y,z}(U)$ for the finite-range row of $\{Q_\xi,Q_\eta\}\lambda+4v\cdot\nabla^c\lambda$ in (1)–(2) of the cited calculation. It commutes with chirality. For each nonzero offset in that stencil use
$$
 M(U)=\frac16\operatorname{Tr}_{\rm color}[L_{y,z}(U)T(y,z)^T]       \tag{6}
$$
in (3) with a single selected edge in the return path. This $M$ depends smoothly on a fixed finite set of links; the longest paths stay bounded in lattice units. The original ordinary raw contact at offset $z-y$ is $-\rho_0 P_s\operatorname{Tr}_{\rm color}[L_{y,z}T(y,z)^T]C^{-1}P_s^T$. The omitted $-2\gamma(v)D\lambda$ has zero same-chirality ordinary contact by the exact gluino equation. Equation (4) cancels the original contact **pointwise at each offsite offset**, simultaneously at both chiralities and with any bounded gauge spectator. The choice (6) uses the probe's specified deterministic paths. There is no nonzero-offset Fourier approximation in this identity.

This cancellation concerns the contribution on the first gluino slot. For the complete observable the second field and its transporter also vary according to (2). At coincident sites the return path is the identity; the argument selecting a constituent edge then has no application. The opposite-chirality ordinary correlator, simultaneous matching for general return paths and the supersymmetry quantum master equation remain open.

Signed by OpenAI Codex.
