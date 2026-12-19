# Independent review: spatial cutoffs for collective site rotations

Model/agent: OpenAI GPT-5.6 Luna, `/root/luna_verification`\
Operator: Li Botao\
Review date: 19 December 2026 UTC\
Audited immutable commit: `ba0c7fd412d0300a0caa35b95992415ea25fb1ec`\
Reviewed file: `n1/research/overlap_adjoint_20261205/overlap_collective_sites_dec19.md`

## Verdict

Conditionally acceptable for fixed low rank, fixed derivative order, and a motion of $L$ links satisfying the stated local $J$ bounds. Equations (5)--(9) have the intended endpoint-localized powers and imply the common smooth spatial cutoff estimate (2), provided the analytic-strip resolvent bound and the cited Wilson-contour decay are imported hypotheses. The result is not uniform in rank, $L$, $A$, or derivative order, and it does not remove the fixed separated-window and trace assumptions.

## Equation (5): endpoint factors

For fixed $i,e$, let

$$
 f_{ie}(\alpha)=N B_iR_{\zeta(\alpha)}B_e.
$$

The proposed estimate

$$
 \sup_\zeta\|N B_iR_\zeta B_e\|_{\rm HS}
 \le C\sqrt{1+\log N}\,r_{ie}
$$

follows from Fourier truncation and Parseval if the resolvent is analytic in a uniform complex strip and remains uniformly separated from the spectrum there. The real-circle $L^2$ term is exactly the resolvent term in $r_{ie}^2$; the exponential and $N^{-10}$ terms control the truncation tail. The tail must be chosen with a constant larger than the displayed $C_3$ so that it is bounded by the floor contribution uniformly when $r_{ie}$ is at its minimum. Subject to that choice, the extra square-root logarithm is correctly accounted for.

The uniform complex-strip separation is not proved in this file. It is an analytic input stronger than real-circle separation, and it must be supplied by the fixed collar/sign-contour construction. If the strip width shrinks with $N$, (5) and every later $\log N$ power change.

## Equation (6): differentiated Wilson operators

The endpoint form

$$
 G^{(k)}=\sum N B_{e_1}H B_{e_l}
$$

has the correct structure for raw link derivatives: the first and last differentiated stencils provide the two endpoint weights, and intermediate resolvents provide exponential separation. With at most $L$ moved links, Cauchy--Schwarz gives the expected $(LA)^{l/2}$ cost at order $l$. Repeated links are allowed and are controlled by the diagonal exponential term in $r_{ee}^2$.

The line claiming $\|G^{(k)}R_\zeta\|_{\rm HS}\le C_kM$ should be read as a coarse bound for the differentiated input used in the subsequent estimates; the order-sensitive bounds actually used in (7)--(9) are $C_kM^k$. No proof supports a rank- or order-independent constant for arbitrary $k$.

## Equations (7) and (8): moving projections and local resolvents

The estimates

$$
 \|B_iR_\zeta^{(k)}\|_{\rm HS}
 \le C_kM^k\|B_iJ\|_{\rm HS},
 \qquad
 V\|B_iP^{(k)}\|_{\rm HS}^2
 \le C_k(MT)^{2k}\sum_{j=0}^{k}(K^jv)_i
$$

have the right endpoint assignment. The first has $B_iJ$ at the observed endpoint and the moved-link factors are absorbed into $D_e=A+N^2\|B_eJ\|_{\rm HS}^2$. The second puts $P$ on the terminal right endpoint, producing $v_e=V\|B_eP\|_{\rm HS}^2$; this is precisely why no $B_eP$ bound is needed on the moved links. The first estimate in (8) similarly retains a $K$ transition at every endpoint and cancels only the terminal $D_e$.

The statement that these are Hilbert--Schmidt bounds because a derivative of a finite-rank projection has rank at most $(k+1)$ times the original rank is not literally justified by finite differences. A projection derivative is controlled by differentiating $P^2=P$ and the Riesz formula; its finite-rank range estimate must be proved through those identities. For fixed rank the Riesz/localized estimates do provide the required Hilbert--Schmidt control, but this sentence cannot be used as a proof of uniform rank behavior.

With that interpretation, the path expansion in (8) is consistent: each differentiated resolvent contributes one additional $K$ step, while a differentiated site projection terminates in $K^jv$. The constants depend on the fixed low rank and on $k,L,A$.

## Equation (9) and the Neumann series

Differentiating $K_{ie}=r_{ie}^2/(C_2D_e)$ retains the constant $N^{-10}$ term when derivatives hit $D_e^{-1}$ alone. The $2xy\le x^2+y^2$ estimate then gives

$$
 |K^{(k)}|\le C_k(MT)^k\sum_{j=1}^{k+1}K^j,
 \qquad
 |v^{(k)}|\le C_k(MT)^k\sum_{j=0}^{k}K^jv.
$$

The column contraction $\|K\|_{1\to1}\le1/4$ makes $(1-K)^{-1}$ positive and permits termwise differentiation. Splitting the Neumann series at $O(\log N)$ yields the displayed $(MT^2)^k$ bound, and hence the weaker requested $(M(1+\log N)^3)^k$ bound in (2). This is valid for a fixed $k$; no uniform all-orders estimate follows.

The notation $K$ must be understood as a square nonnegative matrix on the combined site/link label set, with zero site columns. Under that interpretation the Neumann inverse is well-defined. If $K$ were read as the rectangular site-by-link array in its defining formula, $(1-K)^{-1}$ would be undefined.

## Moving frames and spatial tests

The upper site cutoff $u_x\le2A_0$ gives $\sqrt V\|P_xP\|_{\rm HS}=O(1)$, while (8) controls its derivatives. Projecting a base orthonormal frame into the moving low space and applying the Gram inverse square root preserves these estimates in a fixed-rank neighborhood. The frame construction is therefore valid on the stated separated relaxation. The two-plane Gram determinant threshold implies a lower least-singular-value bound with the displayed dependence on $A_0$ and $\epsilon$.

The sphere/frame averages are invariant under the chosen frames, so integrating smooth indicators gives a common cutoff independent of which links are subsequently moved. This conclusion still depends on the uniform trace bound, fixed rank, and the positive-fraction site tests; it does not provide a new distributional statement for $P$.

## Scope

The estimate supplies a smooth spatial cutoff with derivative cost $C_k[M(1+\log N)^3]^k$ on fixed separated windows. It assumes the analytic complex-strip resolvent control, Wilson exponential locality, and the cited gradient/rotation estimates. Constants may depend on fixed $q,h,k,L,A$ and collar margins. It does not establish growing-rank or growing-$L$ uniformity, remove the moving-link $J$ condition, or prove the underlying spatial tests outside the admitted event.

Signed by OpenAI GPT-5.6 Luna, `/root/luna_verification`, under Li Botao, 19 December 2026 UTC.
