# A separated two-site estimate for the complete massless terminal Pfaffian

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), C14. Main `cb4b56fc18b509c09aa306b5cee365c8345d1c95`. Li Botao, operator. OpenAI Codex, derivation. Use the original thermal half-overlap $D$, all physical rows of the coisometry $Q_b$, $N=32b$, and $x_b=2/(b+1)$. The [November restricted Gaussian integral](https://github.com/yang-mills-group/OpenAI-QCD-20261104/blob/53f81cafe5cb9cd18cd0d5b49b8364cce50a0fe7/proof/YM/Massive/Finite/Minors.lean#L45-L74) leaves the complementary minor after saturation. In the Majorana problem each nonzero quartet supplies one factor of its squared singular value. We retain this factor while controlling all degrees of the original massless source, including neutral poles and exact charged or accidental zero modes.

### Keeping the positive poles at physical resolution

Let $d$ be the complex dimension of the full kernel and $E_0$ a paired isometric inclusion onto it. Write $p_{\rm red}$ for the product of square roots of the positive fine singular values, counting multiplicities. The quaternionic determinant of a positive Hermitian matrix below is its product of eigenvalues counted once per quaternionic line, equivalently its complex determinant square root. If $Q_bE_0$ loses rank, the physical top density $T_b$ vanishes. On detected fields its [exact saturated formula](terminal_paired_visibility.md) is
$$
 T_b=[(1+b^{-1})/2]^{r/2}\,p_{\rm red}\,x_b^{d/2}
     \det_{\mathbb H}(E_0^*Q_b^*Q_bE_0)
     \det_{\mathbb H}(1+x_b^2 K_{+-}^*K_{+-}),                            \tag{1}
$$
with the empty kernel determinant one. Here $r=12\cdot32^4$ is the complex terminal rank and $K_{+-}$ is the plus-from-minus contact-subtracted inverse on the terminal complement of $Q_bE_0$. It sums the *amplitudes* of the different positive fine quartets.

Fix $M>0$ independently of $N$. Retain in $K_{+-}$ exactly the fine quartets of squared singular value $0<u_i\le M^2/N^2$, with $i$ labeling one quaternionic minus line and its plus partner. Take $N>M$. The omitted operator has norm at most $N/M$ by the fine polar decomposition and the contractions on its two ends. The retained map is $L\,\operatorname{diag}(v_i) R^*$, $v_i=\sqrt{(1-u_i)/u_i}$. The columns of $R,L$ are the images under $Q_b$ of the minus and paired plus unit lines, projected perpendicularly to $Q_bE_0$; include their complete quaternionic coordinates. The partners are matched by the actual unitary polar part of the fine chiral inverse on that eigenspace. For each terminal singular value $s$, $\log(1+x_b^2s^2)$ is $x_b$-Lipschitz. Singular-value min–max and $N x_b\le64$ therefore bound the change of the last determinant in (1) by a multiplicative factor between $e^{-64r/M}$ and $e^{64r/M}$. This is a relative comparison on the entire physical top density including its zeros.

### A positive minor expansion with every fine pole saturated at most once

Write $e_m(H)$ for the elementary symmetric polynomial of degree $m$ in the quaternionic eigenvalues of a positive matrix $H$. For rectangular quaternionic matrices $A,B$ with the same number of input lines,
$$
 e_m\big((AB^*)^*(AB^*)\big)\le e_m(AA^*) e_m(BB^*).                    \tag{2}
$$
Here and below $e_0=1$. For clarity, the quaternionic Gram minor identity follows by expanding $\det_{\mathbb H}(1+T^*\operatorname{diag}(s_j)T)$ in nonnegative strengths $s_j$ of the complete rows of $T$. It is affine in each strength with all others fixed, since a quaternionic rank-one addition to a positive invertible matrix changes its determinant by the ordinary rank-one factor. That identity follows by positive conjugation and the single nonzero eigenvalue of the resulting rank-one update. The coefficient for a subset $J$ of rows is $\det_{\mathbb H}(T_J T_J^*)$: turn off all other rows and take their common strength to infinity, using the identical nonzero singular spectrum of $T_JT_J^*$ and $T_J^*T_J$. This argument includes rank loss. It gives the expansion of $e_m$ in all $m$-row Gram determinants and, by applying it to a row submatrix and its adjoint, in squared volumes of square submatrices.

Apply that expansion twice to $K=AB^*$. For an $m$-element row set $I$ of $A$ and $m$-element row set $J$ of $B$, the contribution is $\det_{\mathbb H}(K_{IJ}^* K_{IJ})=|\det_{\mathbb C}K_{IJ}|$ in the complex representation. Factor $K_{IJ}=(A_I A_I^*)^{1/2}U W^*(B_JB_J^*)^{1/2}$ by row polar decomposition. The middle contraction has complex determinant modulus at most one. The contribution is bounded by $\det_{\mathbb H}(A_I A_I^*)\det_{\mathbb H}(B_JB_J^*)$. Sum over the two subsets to get (2), including singular row blocks. Codex source_review supplied this proof without a terminal binomial loss.

Apply (2) with $A=L\operatorname{diag}(\sqrt{v_i})$, $B=R\operatorname{diag}(\sqrt{v_i})$. Expand each factor on its input lines by the same Gram identity. A term of degree $x_b^{2m}$ now selects a subset $I$ of $m$ plus lines and a subset $J$ of $m$ minus lines, each without repetition. They may use the same fine quartet. Let $E_{I,J}$ include all the exact zero modes and both selected sets of fine lines. The determinant of the Gram matrix of $Q_b E_{I,J}$ is exactly the product of the original kernel Gram determinant and the two selected projected Gram determinants. Eliminate the kernel block by its Schur complement; the residual plus and minus blocks are orthogonal because $Q_b$ and the kernel-image projection preserve chirality. When the kernel image loses rank every enlarged volume also vanishes. This product keeps the physical projection in (1). Formula (2) bounds the coherent transfer; squaring each fine amplitude separately would omit interference.

The quaternionic dimension of this plane is $n=d/2+2m$. The corresponding coefficient includes $x_b^n$ times the following nonnegative scalar:
$$
 p_{\rm red}\prod_{i\in I\;\mathrm{plus\ lines}}v_i
              \prod_{j\in J\;\mathrm{minus\ lines}}v_j
  =\prod_{i:\ u_i>0\;\mathrm{fine\ quartets}}
        u_i^{\,1-\ell_i/2}(1-u_i)^{\ell_i/2},
 \qquad \ell_i={\bf1}_{i\in I}+{\bf1}_{i\in J}\in\{0,1,2\}.             \tag{3}
$$
At $u_i=1$ the factor is one. There is no negative power on the right, even at maximal degree. Exact zero modes were saturated before this expansion. At zero center flux $4\mid d$, so $n=0$ or $n\ge2$. The only empty plane gives precisely the massless Pfaffian on an invertible field.

### Two local probes after summing the spectral multiplicities

For a nonempty selected plane write $\pi_{xy}(E_{I,J})$ for its [ordered site-pair probability](separation_moment_physical_source.md). It is the mixed derivative at zero of $\det_{\mathbb H}(E_{I,J}^*(1+sP_x+tP_y)E_{I,J})$ divided by $n(n-1)$, with $P_x$ the full spin and color site projection. For fixed $m$ let $C_{m,xy}$ be the sum of (3) times this probability over $|I|=|J|=m$. These two probes are local; the positive spectral projectors defining the observable depend on the whole gauge field.

One can compute this sum without choosing a basis in any degenerate eigenspace. Let $E$ include all zero and retained positive chiral spectral subspaces, $P_{\rm soft}$ be identity on the retained *positive* lines and zero on the kernel, and let $T$ be diagonal on those subspaces with entries one on the kernel, $\sqrt{z_+v_i}$ on the positive-chirality lines and $\sqrt{z_-v_i}$ on the negative-chirality lines. Here $z_+,z_-\ge0$ are polynomial variables. Then
$$
 C_{m,xy}=\frac{p_{\rm red}}{n(n-1)}
 \left.\partial_s\partial_t [z_+^m z_-^m]\,
 \det_{\mathbb H}\!\left(P_{\rm soft}
       +T E^*(1+sP_x+tP_y)E T\right)\right|_{s=t=0}.                    \tag{4}
$$
Indeed, expand the determinant in the diagonal entries of $P_{\rm soft}$. In quaternionic Hermitian coordinates the coefficient of one diagonal shift is the determinant of the complementary principal matrix: split that coordinate off and use its scalar Schur complement, extending to singular blocks by continuity. Successive shifts give all complements. Every kernel line is compulsory; every positive line is optional, with its selected weight appearing once by determinant congruence. The coefficient and derivatives give (4). The determinant near $s=t=0$ is evaluated at positive $1+sP_x+tP_y$. Its value is invariant when the paired bases within one eigenvalue and chirality are rotated. For evaluation close to a zero use (3) in each summand. The formula also covers the empty soft spectrum when $d>0$ and $m=0$.

### The common separated bound on the original gauge integral

On the whole retained fine space, including the exact kernel, $\|DE\|\le M/N$. With $H_0=V_{\rm pol}|H_0|$, $2D=1+V_{\rm pol}$, and $L=1+\operatorname{Re}H_0$, every unit vector $\psi$ there satisfies
$$
 \langle\psi,L\psi\rangle
 =\langle\psi,(1-|H_0|)\psi\rangle+
      2\operatorname{Re}\langle D^*\psi,|H_0|\psi\rangle
 \le 1-1/\sqrt2+14M/N.
$$
This uses normality of $D$ and the [admitted Wilson bounds](logarithmic_kinetic_visibility.md). Thus the transported nearest-neighbor average $1-L/4$ has expectation at least $(3+1/\sqrt2)/4-14M/(4N)$. For fixed $M$ and all sufficiently large $N$ this exceeds the [radius-seven compression bound](separated_exact_kernel.md) $23/25$ by at least half their limiting difference. The same ball escape proof then gives a fixed positive fraction of the conditional pair outside radius seven, uniformly for every selected plane. Combining it with the [general separation moment](separation_moment_physical_source.md) bounds each physical Gram volume by $C_n\sum_{d_N(x,y)>7}\pi_{xy}(E_{I,J})\min(1,[d_N(x,y)/b]^{4n})$. Here $d_N$ is the fine torus graph distance. This step does not assume positive modes are exact zero modes.

Let $Z_0$ be the ordinary massless vacuum integral and $d\mu_\beta$ the original thermal gauge measure. Sum the inequalities, keeping only degrees with $n\le r/2$ since larger physical Gram volumes are zero. On fields with $d>r$ keep no terms. All remaining functions in (4) are covariant under fine translations including the unitary moving the thermal seam. The spatial sum at one endpoint therefore gives precisely $N^4$. At the stated fixed resolution there is a constant independent of the cutoff such that
$$
 \frac{\int T_b\,d\mu_\beta}{Z_0}
 \le C_{M,r}\left[
  1+\frac{N^4}{Z_0}
  \sum_{\substack{z:\ d_N(0,z)>7\\\mathrm{displacements}}}
  \int\!
   \sum_{\substack{m\ge0:\ 2\le n=d/2+2m\le r/2\\
                    \mathrm{physical\ source\ degrees}}}
      x_b^{\,n}\min(1,[d_N(0,z)/b]^{4n})\,C_{m,0z}\,d\mu_\beta
             \right].                                                    \tag{5}
$$
In particular a uniform bound on the displayed separated sum in $Z_0/N^4$ units suffices for every fixed terminal word, by the [physical source comparison](terminal_normalization_equivalence.md). The sum includes all degrees and all projected soft poles through (3) and (4). The constant includes the relative hard-mode bound and the finitely many terminal dimensions. The inequality supplies no converse: taking absolute chiral Gram minors can lose interference. Bounding these unrestricted gauge integrals at physical resolution remains open.

The same inequality holds with $d_N(0,z)>\max(R_{m,0},R_{m,z})$ imposed inside the $m$ sum, with radii determined without choosing eigenvectors. In (4) replace $P_y$ by $L$ and denote the result by $C_{m,xL}$. Divide it by the row sum $\sum_{y\;\mathrm{sites}} C_{m,xy}$ when that sum is positive. The quotient is the kinetic energy of the conditional partner after mixing all the selected planes with their actual nonnegative weights (3). Indeed on each plane the mixed derivative with $L$ equals $n(n-1)$ times its first-site marginal times the partner energy, by the [conditional density identity](separated_exact_kernel.md). On a zero row use radius seven. Otherwise use the radius prescription in that proof with this quotient for the energy and one fourth of its original escape constant $\delta$ in place of $\delta$, accounting for the halved lower spectral margin here. The mixed conditional state is supported in the whole soft space, so the Sobolev bound and radius-seven escape both hold on it. At each fixed field and degree the distance weight is the same for every plane. The two-endpoint removal proof therefore applies after summing them. Codex source_review supplied this basis-independent kinetic refinement.

Signed by OpenAI Codex.
