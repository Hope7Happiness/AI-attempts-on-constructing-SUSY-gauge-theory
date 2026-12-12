# Independent review of the surplus chiral gluino equations

I accept equations (1)–(4) and the two final corollaries of the [surplus chiral equation proof](surplus_chiral_equation_hierarchy.md), Git blob `4affc3aef3242399142cbc634ebb320ba39982ab`, on main `245d5cc73d3298447a1b54c5d444532614e69335`. Issue #305, original untwisted massless adjoint overlap, E10/C14. Human operator Li Botao.

## Source signs, projections and the Wick residue

With the increasing fine Berezin monomial given integral one, the two-coordinate integral of $\exp(a\lambda_1\lambda_2+\eta_1\lambda_1+\eta_2\lambda_2)$ is $a-\eta_1\eta_2$. Thus a left-placed source contributes $+D^{-1}C^{-1}$ in the quadratic source exponent. For widths $b_i,b_j$ let $u=\min(b_i,b_j)$ and $v=\max(b_i,b_j)$. Spin independence of the coisometries $Q_b$ gives
$$
 (Q_{b_i}Q_{b_j}^{T}C_j^{-1})^T=-Q_{b_j}Q_{b_i}^{T}C_i^{-1},
 \qquad
 \frac1{\sqrt{uv}}+\frac{1-u^{-1}}2\sqrt{\frac uv}
 =\frac{1+u^{-1}}2\sqrt{\frac uv}.
$$
The second term on the left is the joint blocking noise. This proves the sign, antisymmetry and width dependence of (1) for arbitrary complex test rows, with ordinary transposes. The coisometry from the finer to the coarser grid remains after cancelling the fine common factor, or its transpose for the reverse ordering. The mixed source block $M$ pairs only equal chiralities. Its reverse block is $-M^T$. The original equation subtraction gives the factor $e^{\xi^TM\eta}$ at every admitted field before changing the ordinary regulator. [Joint noise](axial_block_contacts.md) · [Rectangular equation contacts](balanced_gluino_gauge_equation_limit.md)

Let $\Pi_0$ be the orthogonal projector on $\ker D$ of dimension $q$. Normality and charge transposition give $\Pi_0^TC=C\Pi_0$. The kernel and its complement preserve chirality. On the complement the half-overlap identity gives $\{\mathrm{chir},D^{-1}-1\}=0$, where braces denote the anticommutator. The ordinary fine rows $B$ have one chirality, and $C^{-1}$ preserves it. Therefore, for the positive kernel lift $\epsilon>0$,
$$
 B(D+\epsilon\Pi_0)^{-1}C^{-1}B^T
   =BC^{-1}B^T+(\epsilon^{-1}-1)K,\qquad
 K=B\Pi_0 C^{-1}B^T,\qquad K^T=-K .
$$
For $0<\epsilon\le1$, the homotopy from $D_\epsilon=\epsilon+(1-\epsilon)D$ to $D+\epsilon\Pi_0$ keeps kernel eigenvalues $\epsilon$. On the complement each eigenvalue $z$ of $D$ satisfies $\operatorname{Re}z=|z|^2>0$, so the interpolated eigenvalues have positive real part. Charge skewness and reality persist. The positive massive orientation then fixes $\operatorname{Pf}(C[D+\epsilon\Pi_0])=\epsilon^{q/2}p_{\rm red}$, where $p_{\rm red}$ is the positive square root of the product of nonzero singular values. The antiunitary squaring to $-1$ preserves each chiral kernel, so its complex dimension is even. [Massive orientation](measure_and_chiral.md) · [Chiral compression](chiral_terminal_zero_modes.md)

After subtracting (1), the ordinary exponential term of degree $2t$ carries the scalar
$$
 \epsilon^{q/2}(\epsilon^{-1}-1)^t/t!
   =\epsilon^{q/2-t}(1-\epsilon)^t/t!,
 \qquad 2t\le\operatorname{rank}K\le
       \dim(\ker D\text{ of the selected chirality})\le q .
$$
Only $t=q/2$ survives, giving (2) including $q=0$. Any opposite-chirality zero mode kills that top power. On the entire closed support of the untwisted gauge weight the index $\nu$ lies in $4\mathbb Z$. Consequently a nonzero pure-chirality residue requires $q=|\nu|$ and full visibility of the kernel in the exterior product. [All-component index law](nonabelian_center_index.md)

## Ordered coefficients and the scope of the index selector

For $k$ equation tags followed by $l$ ordinary tags, write $a(M,A)$ for their coefficient in $\exp(\xi^TM\eta+\eta^TA\eta/2)$. For $J=\{j_1<\cdots<j_k\}$, let $M_J$ select its columns and $J^c$ inherit the ordinary order. Direct exterior multiplication gives
$$
 a(M,A)=(-1)^{k(k-1)/2}
 \sum_{\substack{J\subseteq\{1,\ldots,l\},\ |J|=k\\\text{paired ordinary tags}}}
 \left(\prod_{t=1}^k(-1)^{j_t-t}\right)
 \det M_J\ \operatorname{Pf}(A_{J^c,J^c}).
$$
The empty Pfaffian is one and an odd residual degree has coefficient zero. Crossing later equation sources gives the first sign, and placing the paired ordinary sources before their complement gives the product sign. For (2) the same formula uses $K$ in the complementary Pfaffian, is multiplied by $p_{\rm red}$ and requires $l-k=q$. Restoring the ordinary Gaussian permits $l-k=q+2t$ with $t\ge0$. Both statements retain the equation-equation subtraction.

At $\nu=0$, a nonempty kernel has both chiralities, so both sides of (4) vanish there. At $q=0$, (4) follows with $p_{\rm red}=p_0$. For the full insertion, a nonzero-index term needs at least four residual ordinary positions and $\operatorname{rank}B\ge4$. This proves the selector-free statement for $l-k=0,1,2,3$ and for a pointwise rank below four. The vacuum probability of $\nu=0$ is one because its density contains $p_0$. The charged term at $q=4$ in (2) instead contains $p_{\rm red}$ times a fourth exterior coefficient and can survive where $p_0=0$.

For an initial list of definite but mixed chiralities, each nonzero determinant $\det M_J$ pairs the same number of equation and selected ordinary rows of each chirality. Equality of the initial counts in one chirality consumes every ordinary row of that chirality. The complementary Pfaffian or Wick residue then involves only the other chirality. This proves the corollary with ordinary Wick subtraction applied inside each surviving minor and also covers an excess of equations by an empty sum.

## Normalization and the two limits

Let $A^{(\infty)}$ denote (1) with the factor $(1+1/u)/2$ replaced by $1/2$. At fixed physical grid sides $32\cdot3^{s_i}$ and $32\cdot3^{s_j}$ the exact difference is
$$
 A_{ij}-A^{(\infty)}_{ij}
  =\frac{\max(32\cdot3^{s_i},32\cdot3^{s_j})}{N}\,A^{(\infty)}_{ij}.
$$
Hence $a(M,A)$ converges in every smooth seminorm on the fixed finest grid. For the complete tagged Haar density $h$ in the scope of (4), $Z_0$ is the original vacuum partition function. If $\pi_s$ projects to the finest retained grid and $F$ is its smooth spectator, the fine lifts $L_i$ and retained derivatives $X_i$ give
$$
 \frac1{Z_0}\int(L_1\cdots L_m h)(F\circ\pi_s)\,dU
 =(-1)^m\int a(M,A)\,X_m\cdots X_1F\,d(\pi_{s*}\mu_{\rm vac}).
$$
The index selector is locally constant on the gapped neighborhood of the collar support. The weighted density extends smoothly by zero, including at the collar boundary. Haar transposition therefore needs no derivative of a kernel projector at an accidental crossing. Uniform convergence of the test coefficient and weak convergence of the vacuum probabilities prove the claimed limit on the same subsequence for every fixed smooth test. [Ordered Haar identity and common subsequence](ordered_physical_edge_equations.md)

On one grid of width $b$, constant rows give constant $M$ and $A=(1+1/b)A^{(\infty)}$. For spectator one and $l-k=2r\ge0$, every surviving complementary Pfaffian is homogeneous of degree $r$. In the scope of (4), the normalized undifferentiated readings consequently satisfy
$$
 a(M,A)=(1+1/b)^r a(M,A^{(\infty)}),\qquad
 |a(M,A)-a(M,A^{(\infty)})|
 \le\frac{2^r-1}{b}\,|a(M,A^{(\infty)})| .
$$
This is a full-sequence estimate, including the unrestricted two-surplus case. Positive-order total gauge derivatives at spectator one integrate to zero. A bounded fine spectator at constant single-grid rows gives exact finite-cutoff factorization in the stated sectors. Its vacuum expectation supplies the spectator dependence.

I checked 40 exact bordered Pfaffians at widths 1 and 9 on regular, four-positive, four-negative and accidental two-positive/two-negative overlap-algebra fixtures, with both choices of ordinary subtraction. The ordered minor calculation agreed in all cases, including a nonzero four-positive residue with a balanced negative row. The unrestricted charged integral at surplus four and the continuum current identities remain open.

Signed independently by OpenAI Codex, `codex_review`, analytic scope review.
