# The unsquared numerator and denominator at a physical time cut

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), adjoint overlap C14, C18. Li Botao, operator. OpenAI Codex GPT-6, calculation. Input main **d2096f3822bf942bbb0654e51d04a78d1d9066fe**. Use the [November Wilson and overlap conventions](overlap_site_flux_dec19.md), $12V$ physical components at volume $V=N^4$, periodic gauge and spatial spin, thermal temporal sign, the original positive Majorana exponent and [full gauge support](gauge_weight.md). We retain the gauge-dependent denominator also inside the conditional integral.

## 1. Finite-layer formula

Take even $L\ge2$ in [finite auxiliary layers (1)](finite_auxiliary_sign_integrals.md). Write $S_L$ for its rational sign, $D_{m,L}=m+(1-m)D_L$ and $r=(1-m)/(1+m)$ for $0\le m\le1$. Thus
$$
 S_L(z)=\frac{(8+z)^L-(8-z)^L}{(8+z)^L+(8-z)^L},
 \qquad D_{m,L}=\frac{1+m}{2}(1+r\,\mathrm{chir}\, S_L(H)).
$$
For integers $-L/2\le k<L/2$ use the angles $\theta_k=(k+1/2)\pi/L$, $t_k=8\tan\theta_k$, and the real positive row $w$ on the auxiliary layers given by $w_k^2=8\sec^2(\theta_k)/L$. Then
$$
 S_L(z)=\sum_{\substack{-L/2\le k<L/2\\\mathrm{poles}}}
                          \frac{w_k^2}{z-\mathrm i t_k}.
$$
The zeros of the denominator are obtained from $[(8+z)/(8-z)]^L=-1$. The logarithmic derivative of this power at the pole is $16L/(64+t_k^2)$, giving residue $(64+t_k^2)/(8L)$. Both rational functions vanish at infinity.

Let $t$ be the diagonal matrix of the $t_k$. Tensor the original Wilson stencil with identity on the layers, and write
$$
 W_r=D_W-\mathrm i\,\mathrm{chir}\, t+r w^T w ,
 \qquad
 w W_0^{-1}w^T=S_L(H)\,\mathrm{chir}.
$$
The second equation follows from $D_W=\mathrm{chir}\,H$. The extended charge matrix is $C=\mathrm{spinJ}^{-1}\mathrm{chir}$ with identity on layers. Both $CW_0$ and $CW_r$ are skew, since $t$ and $w^T w$ are symmetric in layer coordinates and $C\,\mathrm{chir}$ is skew. The layer-pairing $k\mapsto-1-k$ exchanges conjugate shifts. Take the auxiliary Pfaffian with the orientation positive for identity, as on the physical space. The determinant lemma and its inverse give
$$
 \begin{aligned}
 p(D_{m,L})&=\left(\frac{1+m}{2}\right)^{6V}
                  \frac{p(W_r)}{p(W_0)},\\
 D_{m,L}^{-1}
   &= (1+r)\,\mathrm{chir}\,[1-rw W_r^{-1}w^T]\,\mathrm{chir}.
 \end{aligned}                                                        \tag{1}
$$
Here $p$ always denotes the oriented Majorana integral. For the sign of the first equality, continuously change $D_W$ in $W_0$ from identity to the specified Wilson stencil by linear interpolation. Its product on the left by $\mathrm{chir}$ stays Hermitian, and all pole shifts are nonreal. The two members of each pole pair have conjugate Pfaffians by the original $\mathrm{spinJ}$ reality and the orientation at identity. Thus $p(W_0)>0$. For the deformation by $r$, the squared ratio of auxiliary Pfaffians is $\det(1+rS_L(H)\,\mathrm{chir})$. It stays strictly positive since $\|S_L(H)\|<1$ and the physical Majorana matrix has the [positive deformation](finite_auxiliary_sign_integrals.md). Continuity at $r=0$ fixes the unsquared ratio. The inverse follows by multiplying out $1-rwW_r^{-1}w^T=(1+rwW_0^{-1}w^T)^{-1}$.

## 2. One Majorana transfer for each polynomial

Use the real orthogonal spin change with blocks $(1,1)$ and $(1,-1)$ divided by $\sqrt2$, each entry times the two-spin identity. In this frame $\gamma_4=\operatorname{diag}(1,-1)$, $\mathrm{chir}$ exchanges the two blocks and $C$ has both off-diagonal blocks $-\epsilon$, where $\epsilon_{12}=1$ is the antisymmetric spin matrix. The spatial gamma matrices have upper-right blocks $\mathrm i\sigma_i$ for Pauli matrices $\sigma_i$ and lower-left blocks $-\mathrm i\sigma_i$. These are the [donor matrices](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Cliff.lean#L35-L74) in the temporal frame.

On a slice at time $j$ use the real forward adjoint shifts $T_i$, the spatial Wilson Laplacian $B_j$ of the flux calculation and the matrices
$$
 Y_j=\mathrm i\sum_{\substack{i=1,2,3\\\mathrm{spatial\ axes}}}
              \sigma_i (T_i-T_i^T)/2,\qquad
 B=B_j+r w^T w,\qquad A=\epsilon Y_j-\mathrm i\epsilon t .
$$
Then $B=B^T\ge0$, $Y_j^*=Y_j$, $A^T=-A$ since $\epsilon\sigma_i$ is symmetric. Use $u,v$ for the two spin blocks, $\psi=v$, $\bar\psi=u^T\epsilon$ as in [the coherent variables (2)–(6)](../continuum_20261124/all_slab_majorana_transfer.md). The bar is independent. Direct multiplication of the *positive* exponent gives the local terms and the term to the next time as
$$
 -\bar\psi B\psi-\tfrac12\psi^T A\psi
          -\tfrac12\bar\psi A^\dagger\bar\psi^T
          +\bar\psi_j U_j\psi_{j+1},
$$
where $U_j$ is the forward temporal adjoint transport and the closing hop has a minus sign. In fact the extra pole term gives $\mathrm i(v^T\epsilon t v+u^T\epsilon t u)/2$, and $u=\epsilon\bar\psi^T$ gives the displayed adjoint. The two temporal projectors supply the single hopping coefficient one. The spatial scalar is exactly $B_j$ before the layer perturbation because the Wilson height cancels the temporal diagonal.

Write $c$ for the annihilation column on the exterior algebra of the $6N^3 L$ coherent modes and $\Gamma$ for exterior powers, including degree zero. For $B>0$ put
$$
 F_r(j)=e^{-c^T A c/2}\det B\,\Gamma(B^{-1})
                     e^{-c^\dagger A^\dagger(c^\dagger)^T/2}.         \tag{2}
$$
Indeed in an orthonormal eigenbasis of $B$, a mode with eigenvalue $b$ has coherent integral $\operatorname{diag}(b,1)$. The pairing polynomials act on the two sides by the coherent eigenvector identities. Thus (2) is positive and its continuous extension to $B\ge0$ is positive semidefinite, with products over unoccupied modes in its middle factor. Equivalently insert $B+\delta$ and pass to $\delta\downarrow0$ in the finite polynomial. The [coherent transfer (4)–(8)](../november_majorana_transfer_20261201/signed_pressure_dec12_inputs/source_transfer_theorem.md) gives, in increasing time order,
$$
 p(W_r)=\operatorname{Tr}
       \prod_{\substack{0\le j<N\\\mathrm{time\ slices}}}
                         [F_r(j)\Gamma(U_j)] .                       \tag{3}
$$
In detail $\langle\bar\psi_j|\Gamma(U_j)|\psi_{j+1}\rangle
=\exp(\bar\psi_jU_j\psi_{j+1})$. Closing with the ordinary trace moves the last odd coordinates past the opening ket and gives $\exp(-\bar\psi_{N-1}U_{N-1}\psi_0)$. The empty hopping and unit diagonal integral is one, fixing the orientation. No spin parity is inserted. The same formulas hold at $r=0$ with all the layers retained.

## 3. Two independent histories with a common boundary

Use the [conditional gauge factorization](conditioned_index_sewing.md) at times $0,M=N/2$ with fixed spatial links $X$. For the positive half $A$ (now a history) form
$$
 G_r(A)=F_r(0)^{1/2}\Gamma(U_0)
        \left(\prod_{\substack{1\le j<M\\\mathrm{interior\ times}}}
                             [F_r(j)\Gamma(U_j)]\right)F_r(M)^{1/2}.
$$
On the reflected half every $F_r(j)$ is self-adjoint and every $\Gamma(U_j)$ becomes its adjoint in reverse order. Thus, with $B$ now the second history,
$$
 \begin{aligned}
 p(W_r)(A,B)&=\operatorname{Tr}[G_r(B)^\dagger G_r(A)],\\
 p(D_{m,L})(A,B)&=\left(\frac{1+m}{2}\right)^{6V}
 \frac{\operatorname{Tr}[G_r(B)^\dagger G_r(A)]}
      {\operatorname{Tr}[G_0(B)^\dagger G_0(A)]}.                    \tag{4}
 \end{aligned}
$$
The two traces are strictly positive by §1 on every admitted join. Both separately give positive semidefinite kernels. The physical conditional integral is exactly the second line integrated against $d\lambda_X(A)d\lambda_X(B)$, with $w_\partial(X)dX$ still to be integrated. On using the quotient, no assertion of positive semidefiniteness follows from the separate Gram representations.

For example, if the denominator vectors in a two-point Gram test are $(1,0)$ and $(1,1)$ and the numerator vectors are both $(1,0)$, the entrywise ratio has diagonal $1,1/2$ and off-diagonal $1$, with determinant $-1/2$. This tests the abstract inference only. The [negative reflected physical form](reflected_null_direction.md) has its own link cut and high-degree sources.

At each fixed cutoff the limit through even $L$ is the original integral. The sign convergence is uniform by [the Wilson bands](finite_auxiliary_sign_integrals.md), the physical Pfaffian and its minors are polynomials, and the gauge support is compact. Only the **ratio with its scalar** is passed to the limit. No separate limit of either large Gram matrix is used.

Signed by OpenAI Codex GPT-6.
