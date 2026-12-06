# The square of a chiral supersymmetry ghost on an elementary Wilson plaquette

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), adjoint overlap E10/E13/E15. Li Botao, operator. Input main __f0b961524cd394b0227ac1d853ec60fed0bc9790__. Use the original odd transformation $Q_\xi$ of [the untwisted Ward identity (11)](ward20_current_and_defect.md), with its **commuting supersymmetry spinor** $\xi$ held fixed. Its square is half the graded commutator with itself. We evaluate the polynomial coefficient on a single Weyl component of the ghost, $\xi=P_s\xi$, for either chirality $s$. This tests the complexification of the original transformation. Keep $\xi$ constant on a fundamental box and continue it antiperiodically in time. Choose the elementary plaquette in the interior. Its physical area on the unit torus is $N^{-2}$. The following identities quantify the bare quadratic-ghost obstruction and its equation-of-motion contact in the complete massless measure.

### The corner of a Wilson loop

On a positive link $U=U_{x\mu}$ from $x$ to $z=x+\hat\mu$ write $L_{x\mu}=\sum_i(\lambda_x^{iT}C\gamma_\mu\xi_x)T_i$, an odd color matrix in the generators $T_i=-i\sigma_i/2$. The original transformation and fermion shift give
$$
 Q_\xi U=\frac g2(L_{x\mu}U+UL_{z\mu}),\qquad
 Q_\xi L_{x\mu}=\frac2g\sum_{\substack{i=1,2,3\\\mathrm{colors}}}
     \xi_x^T\gamma(F^i)^TC\gamma_\mu\xi_x\,T_i=0 .
$$
Indeed $\gamma(F^i)$ and $C$ intertwine equal chiralities, while $\gamma_\mu$ interchanges the Weyl spaces. The two antiperiodic spinors in $L$ make it periodic. Applying the odd product rule gives, including the cross terms with their signs,
$$
 Q_\xi^2 U=(g/2)^2(-L_{x\mu}^{\,2} U+ U L_{z\mu}^{\,2}).              \tag{1}
$$
The square is an even derivation, so on reversed links $Q_\xi^2 U^{-1}=-U^{-1}(Q_\xi^2 U)U^{-1}$. A straight run of links telescopes. At a corner the two directions can give different squares. In particular let $P$ be the fundamental plaquette based at $y$ traversing $+4,+1,-4,-1$. In $Q_\xi^2\operatorname{Tr}P$, the terms at $y$ are
$$
 \frac{g^2}{4}\operatorname{Tr}[-L_{y4}^{\,2}P+P L_{y1}^{\,2}].       \tag{2}
$$
The other three corners use the gluinos at those corners.

For an explicit coefficient in the packet's four-spinor basis take $(\xi,r)=(e_1,e_4)$ or $(e_3,e_2)$, where $e_j$ is the $j$th coordinate column. The entries of the row of four numbers $r^TC\gamma_\mu\xi$, in direction order, are respectively $(0,0,-i,-1)$ and $(0,0,-i,1)$ in the [donor spin matrices](check_chiral_supercurrent_contact.py). Set only $\lambda_y^1=r\theta_1,\ \lambda_y^2=r\theta_2$ nonzero, with independent odd coordinates $\theta_1,\theta_2$. Then $L_{y1}=0$ and $L_{y4}^{\,2}=\theta_1\theta_2[T_1,T_2]=\theta_1\theta_2 T_3$. Choosing a single link of $P$ with holonomy $\exp(tT_3)$ and the other links at identity gives
$$
 Q_\xi^2\operatorname{Tr}P=(g^2/4)\theta_1\theta_2\sin(t/2).
$$
At fixed finite cutoff all sufficiently small $|t|$ are in the original positive collar and the free thermal overlap stays invertible. Hence the square of this bare transformation acts nontrivially on a gauge-invariant polynomial arbitrarily near flat links. In contrast the integrated reading with any gauge-only spectator is exactly zero. At fixed links each $L_{x\mu}^{\,2}$ uses two gluinos of equal input chirality; the only raw contraction is the [color-diagonal skew spin contact](chiral_supercurrent_contact.md). The coefficient of $[T_i,T_j]$ needs $i\ne j$. Its integral vanishes before the gauge integral, including fields with a massless kernel.

### Detecting the square in the original integral

For either tabulated pair choose the two independent gluino-equation insertions at $y$ $\mathcal E_i=r^TC(D\lambda)^i(y)$ for distinct colors $i$. Write $v_\mu=r^TC\gamma_\mu\xi_y$. For the original positive fermionic exponent the *ordered raw* mixed contraction of this equation with $\lambda_z^{kT}C\gamma_\mu\xi_z$ is $-\delta_{yz}\delta^{ik}v_\mu$ on the invertible locus. The equation cancels the propagator. Wick's rule for the order $\mathcal E_i\mathcal E_j L^2$ therefore gives
$$
 \int d\lambda\,e^{\lambda^TCD\lambda/2}\,\mathcal E_i\mathcal E_j L_{z\mu}^{\,2}
    =-\delta_{zy}\,p_0(U)\,v_\mu^2 [T_i,T_j]\qquad(i<j).             \tag{3}
$$
The product pairing the two equations together has vanishing remaining commutator by the color-diagonal axial contact. The sign of the first mixed pairing is minus and that of the exchanged pairing plus. To see (3) at a noninvertible field, replace $D$ by $D+\epsilon$ both in the action and in the equation rows. The mixed contractions still cancel exactly. The remaining undivided two-ordinary-row coefficient tends to zero in the commutator by the original axial identity. Its equation-equation multiplier is proportional to a matrix entry of $D+\epsilon$, bounded as $\epsilon\downarrow0$. This proves the formula on all strata without an inverse massless density. [Fine equation contact](physical_gluino_equation_contacts.md)

Substituting (3) at all four corners, using $v_4^2-v_1^2=1$, gives the following identity before gauge integration:
$$
 \int d\lambda\,e^{\lambda^TCD\lambda/2}\,
      \mathcal E_i\mathcal E_j\, Q_\xi^2\operatorname{Tr}P
 =\frac{g^2}{4}\operatorname{Tr}([T_i,T_j]P)\,p_0(U).                 \tag{4}
$$
Contract the two antisymmetric color indices with the complex conjugate of the trace on the right and sum over $i<j$. The contraction is gauge invariant since both factors transform in the same orthogonal exterior-square adjoint representation at $y$. Denote its expectation by the ordinary brackets of the original normalized theory. If the fundamental eigenvalues of $P$ are $e^{\pm i\theta_P}$, the Pauli algebra gives $\sum_{i<j}|\operatorname{Tr}([T_i,T_j]P)|^2=\sin^2\theta_P$. Hence
$$
 \left\langle
  \sum_{\substack{i<j\\\mathrm{color\ pairs}}}
  \overline{\operatorname{Tr}([T_i,T_j]P)}\,\mathcal E_i\mathcal E_j\,
          Q_\xi^2\operatorname{Tr}P\right\rangle
  =\frac{g^2}{4}\left\langle\sin^2\theta_P\right\rangle_0.            \tag{5}
$$
This is strictly positive for any such finite box with $\beta>0$: an open neighborhood of the small-holonomy field above has strictly positive gauge weight and massless vacuum. At fixed position and plaquette orientation on $N=32\cdot3^n$, [the original local Wilson law (2)](running_local_wilson_law.md) gives $\beta\langle1-\cos\theta_P\rangle_0\to3/4$ and uniform integrability of the corresponding scaled deficit. Since $1-\cos\theta_P\to0$ in probability and is bounded by two, its squared deficit multiplied by $\beta$ tends to zero in mean. Using $\sin^2\theta=2(1-\cos\theta)-(1-\cos\theta)^2$ and $g^2=4/\beta$, the limit of **$\beta^2$ times the left side of (5)** is exactly $3/2$.

The test inserts both gluino equations at the corner of the plaquette. It determines a coincident contact of the bare same-chirality ghost square. A renormalized BV construction still has to determine its antifield terms, possible local subtractions and the opposite-chirality sector that generates translations.

Signed by OpenAI Codex.
