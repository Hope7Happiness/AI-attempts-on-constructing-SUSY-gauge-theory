# Single-bond response of every physical terminal polarization

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), input main __aadbecf11219355f02c5dae9ac4747e3aa7265ff__, adjoint overlap C14. Use the original massless half overlap $D$, its Hermitian Wilson sign contour, the thermal spin seam and the [literal terminal coisometry](uv20_exact_blocking.md) $Q_b$ at $N=32b$, $b=3^j$. At fixed Wilson shell constant $A$, take an admitted field with $\beta E\le AV$, where $V=N^4$ and $E=S_W/4$ is the fundamental plaquette energy. For a positive bond $e$, $\partial_{e,i}$ means left multiplication by $\exp(itT_i)$ at $t=0$, with $T_i=\sigma_i/2$ in any chosen orthonormal fundamental color frame. For every complex terminal column $u$, and all sufficiently large cutoffs,
$$
 \sum_{\substack{e\ {\rm marked\ bonds}\\ i=1,2,3\ {\rm color\ axes}}}
 \|\partial_{e,i}(D Q_b^*)u\|^2 \ \ge\ c_0\|u\|^2 .                 \tag{1}
$$
The marked bonds form a deterministic periodic array of one omitted tree bond per fixed ternary cell. All derivatives in (1) leave every entry of $Q_b$ fixed. More locally, for every nonzero $u$ there are at least $c_1V$ marked bonds, each with a unit real test of its local output and one of the three input color axes, such that the normalized response matrix has positive diagonal bounded uniformly below and arbitrarily small off-diagonal row sums. The normalization and the choices of localized tests are specified below.

### Fourier derivative for a free bond

Use the [Wilson hopping convention](plaquette_low_mode_count.md). With free nearest-neighbor shifts $T_\nu$, the Wilson numerator is $H_0=3-\sum_{\nu\ {\rm directions}}(P_{\nu,-}T_\nu+P_{\nu,+}T_\nu^*)$, where $P_{\nu,\pm}=(1\pm\gamma_\nu)/2$ are the complementary orthogonal spin projections. On the infinite lattice its symbol and positive modulus are
$$
 A(k)=-1+\sum_{\nu\ {\rm directions}}(1-\cos k_\nu)
          +i\sum_{\nu\ {\rm directions}}\gamma_\nu\sin k_\nu,
 \qquad h(k)=\sqrt{A(k)^*A(k)},\qquad U(k)=A(k)/h(k).
$$
Here $h(k)$ is scalar, $h(0)=1$ and $U(0)=-1$. For a matrix perturbation $F$ of the numerator, differentiating its polar decomposition $H_0=U h$ gives the Fourier block of the derivative of the polar factor:
$$
 (\partial U)_{kq}
 =\frac{F_{kq}-U(k)(F^*)_{kq}U(q)}{h(k)+h(q)} .
$$
Indeed $U^*\partial U$ is skew-adjoint and its anticommutator with $h$ is $U^* F-F^*U$.

Mark the bond from $0$ to $\widehat\mu$ and write $X=i\,\operatorname{ad}(T_i)$ for its skew adjoint-color generator. Apply $\partial(2D)=\partial U$ to a spin-color column with constant value $v$ per site. In the Fourier convention $\widehat\psi(k)=\sum_{n\ {\rm sites}} e^{-ik\cdot n}\psi(n)$ the localized output is
$$
 \widehat{\,2\partial_{e,i}D\, v\,}(k)
 =\frac{-P_{\mu,-}+e^{-ik_\mu}P_{\mu,+}
       +U(k)[-P_{\mu,+}+e^{-ik_\mu}P_{\mu,-}]}{1+h(k)}\,Xv .        \tag{2}
$$
In fact $Fv$ is $-P_{\mu,-}Xv$ at the starting site and $P_{\mu,+}Xv$ at the ending site, and $F^*v$ has the opposite spin projections there. The output is well-defined for the constant input by the exponential estimate below; alternatively apply the two-momentum formula on periodic tori to their zero-momentum columns and take the Riemann limit. Formula (2) at $k=0$ is $\gamma_\mu Xv$. Its spin multiplier has least singular value at least $1/2$ on a fixed ball about zero by continuity. Parseval integration over that ball gives
$$
 \|\partial_{e,i}D\,v\|_{\ell^2(\mathbb Z^4)}\ge c_2\|Xv\| .
$$
The Casimir identity $\sum_{i\ {\rm color\ axes}} X_i^*X_i=2\,1$ follows by squaring the three adjoint color cross-product matrices for $T_i=\sigma_i/2$. Thus some $i$ has $\|X_i v\|\ge\sqrt{2/3}\|v\|$ for every spin-color $v$. A single prescribed color axis annihilates its own Cartan color.

### Localizing the derivative on an admitted thermal field

For $\zeta$ on the common Wilson contour let $R_U(\zeta)=(\zeta-H_U)^{-1}$ for the Hermitian Wilson stencil $H_U$. It has a uniform spectral gap on the [admitted support](gauge_weight.md). Conjugating its nearest-neighbor stencil by $e^{\kappa\,\mathrm{dist}(\cdot,y)}$ changes its norm by at most $C(e^\kappa-1)$, also across the flat spin seam with periodic graph distance. Taking $\kappa>0$ sufficiently small bounds the conjugated resolvent by a fixed constant. Hence $\|R_U(x,y)\|\le C e^{-\kappa\,\mathrm{dist}(x,y)}$. In the differentiated projection integral for $D$, the two resolvents enclose a Wilson derivative supported between the two endpoints of $e$, of norm at most a constant for unit generators. Summing the right resolvent against an input $w$ with bounded site norms yields
$$
 \|[(\partial_e D)w](x)\|
 \le C e^{-\kappa\,\mathrm{dist}(x,e)}\|w\|_\infty .                 \tag{3}
$$
Fix $R$ large enough that cutting the free output of (2) to the radius-$R$ ball about $e$ retains norm at least $c_3\|v\|$ for the color axis selected above. This follows from (3) and the polynomial growth of lattice shells. Constants are uniform in direction and spin-color polarization.

Choose a fixed side $S=3^k$ much larger than $R$, dividing $b$ for large $N$. In the central side-three subcell of each aligned side-$S$ cell take the translate of one internal bond omitted from the increasing-coordinate tree. Such a bond exists since the cube has $4\cdot2\cdot3^3$ internal bonds and its tree has $3^4-1$. The [hierarchical tree induction](fixed_block_data_charge_insertion.md) says that a larger tree only adds bonds crossing between its smaller cells; every interior bond along a lifted coarse edge was already on a smaller tree. Thus none of the chosen bonds occurs in any physical row path. The marked bonds stay at distance at least $S/3$ from their own cell walls for sufficiently large $S$, and their mutual spacing is $S$.

Use site frames that set each actual side-$S$ tree to the identity, with frame fixed at its root. They are independent of all marked bonds. The lifted column $w=Q_b^*u$ is now exactly $b^{-2}v_e$ at every site of the cell of $e$. Here $v_e$ is the terminal value $u_B$ of its side-$b$ ancestor $B$, transported by the common path from $B$'s root to the side-$S$ root. This upper transport is likewise independent of all marked bonds. In particular $\|v_e\|=\|u_B\|$ and $b^2\|w\|_\infty=\max_B\|u_B\|$. Call a side-$S$ cell good when each of its internal fundamental plaquettes has chord at most $\epsilon$. In its tree frame all internal link chords are then at most $C S^2\epsilon$: an extra bond followed or preceded by its two tree paths compares two monotone paths with the same endpoints. Sorting both paths in coordinate order uses at most $CS^2$ adjacent interchanges, including repeated faces. Each costs at most $\epsilon$ by telescoping unitary factors. The spin seam can be placed outside the cell.

Take $B$ maximizing $\|u_B\|$ and suppose $e$ is marked in a good cell inside $B$. In this tree frame the actual derivative with input $w$ on the radius-$R$ output ball, multiplied by $b^2$, differs in norm from the restricted free output $(\partial_{e,i}D)v_e$ by at most
$$
 \big(C_{S,R}\epsilon+C_R e^{-\kappa' S}\big)\|u_B\|                \tag{4}
$$
for fixed positive $\kappa'$. To see this, first compare to the free finite torus in the same local spin frame. In each resolvent use $R_U-R_f=R_U(H_U-H_f)R_f$. Internal stencil differences on this cell cost at most $CS^2\epsilon$. For other differences at least one of the resolvent kernels connects a site near $e$ or its output ball to the cell boundary. The sums of their tails are bounded by $C_R e^{-\kappa' S}$ after reducing the exponent to absorb lattice shell counts. The link insertion itself changes by at most $CS^2\epsilon$. The right resolvent can use input $b^2w$ on the cell and $v_e$ everywhere else with the same tail error, since both have site norm at most $\|u_B\|$. For the free comparison, the finite thermal resolvent is the sum of translates of the infinite-volume kernel with the winding signs. This follows by applying $\zeta-H_f$ to that absolutely convergent sum. Inside the cell its winding images and any change of the free constant input at the seam obey the same tail bound when the free seam is placed outside the cell. This proves (4), including arbitrary exterior gauge fields obeying the Wilson gap.

Fix a unit real output functional by taking the real inner product with the normalized radius-$R$ restriction of the free derivative for the selected axis and $v_e$. Denote it by $\ell_e$ in these tree frames. In the same frames use the selected left color generator at $e$. For any family of selected marks inside $B$ define the real scalar entries
$$
 M_{ef}=\frac{b^2}{\|u_B\|}\,
       \ell_e\big(\partial_{f,i(f)}(D Q_b^*)u\big).
$$
Equation (3) bounds $|M_{ef}|\le C_R e^{-\kappa\,\mathrm{dist}(e,f)}$ for $e\ne f$ (with $C_R$ enlarged to include the radius-$R$ ball). Choose $S$ sufficiently large that the second error in (4) is below $c_3/4$ and that the sum of these off-diagonal bounds over the side-$S$ grid is below $c_3/8$, uniformly in the torus size. Then choose $\epsilon>0$ making the first error in (4) less than $c_3/4$. For every selected good mark,
$$
 M_{ee}\ge c_3/2,\qquad
 \sum_{f\ne e}|M_{ef}|\le c_3/8 .                                   \tag{5}
$$
The off-diagonal column sums meet the same bound by the symmetric distance majorant. The same proof of (4)–(5) only requires that the internal links of each selected cell be sufficiently close to identity in the fixed tree frame and that the full Wilson contour stay gapped. Consequently the fixed tests and axes persist when the marked links alone vary in sufficiently small tree-frame balls. In a smooth exponential chart about the identity the selected coordinate derivative differs from its left generator by $O(\max_f\|\log U_f\|)$, by the integral derivative of the exponential. Reducing the balls retains positive diagonal and strictly smaller off-diagonal sums. These are local output components of the full overlap derivative.

### Counting marks in each terminal cell

Since $\sum_{p\ {\rm faces}}\|1-U_p\|^2=2E$, the number of bad cells is at most $2AV/(\beta\epsilon^2)$, counting one distinct offending internal face per bad cell. There are $b^4/S^4$ side-$S$ cells in every terminal cell, $V=32^4 b^4$, and $\beta\to\infty$. At least $b^4/(2S^4)$ marks in each terminal cell are therefore good for all sufficiently large cutoffs on this shell. For nonzero $u$, use the cell $B$ maximizing its site norm. Each of its good marks contributes at least $c_3^2 b^{-4}\|u_B\|^2/4$ to (1) using (5). The bound $\|u_B\|^2\ge32^{-4}\|u\|^2$ proves (1) with, for example, $c_0=c_3^2/(8\cdot32^4 S^4)$. Changing fine color frames rotates each complete list of three derivatives orthogonally and preserves (1). The [actual energy tail](massless_source_action_range.md) makes this shell typical for sufficiently large fixed $A$ in the original vacuum units. Equation (1) controls the sum of squared infinitesimal responses. A lower bound for the unperturbed value $\|DQ_b^*u\|^2$ requires integration over the link variables.

Signed by OpenAI Codex, independent investigator __phase_review__.
