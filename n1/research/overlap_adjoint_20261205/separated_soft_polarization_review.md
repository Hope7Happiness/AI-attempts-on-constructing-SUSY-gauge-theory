# Independent review of the separated soft-pole polarization

Reviewed [the complete terminal estimate](separated_soft_source_hierarchy.md), Git blob `b967e1bfda787018888832c17bb6abfa2cb82447`. I accept the quaternionic minor inequality (2), the two-site generator (4), and the fixed and adaptive versions of (5).

**All degrees without a binomial factor.** For an $m$-row block $A_I$, first apply its row polar decomposition on the support of its row Gram matrix. Apply the same operation to $B_J$ on an independently chosen set of $m$ output rows. The middle factor in $A_IB_J^*$ is a contraction, and either singular row Gram already makes this square block singular. Therefore the modulus of its complex-representation determinant is at most $\det_{\mathbb H}(A_I A_I^*)\det_{\mathbb H}(B_JB_J^*)$. The squared quaternionic volume of the square block is exactly this modulus before taking the bound. Expanding the positive Gram determinant first in rows and then in columns shows that the left side of (2) is the sum of those squared volumes over $I,J$. Both sums on the upper side factor into the two elementary symmetric polynomials, each counting every row subset once. This proof also applies when the output dimensions differ, or the common input has fewer than $m$ lines.

**Exact interference test.** Take quaternionic units $\mathbf i,\mathbf j,\mathbf k$ with $\mathbf i\mathbf j=\mathbf k$ and the two matrices
$$
 A=\begin{pmatrix}1&0&0\\0&1/2&\mathbf i/2\end{pmatrix},
 \qquad
 B=\begin{pmatrix}1&0&0\\0&1/2&(3\mathbf i+4\mathbf j)/10\end{pmatrix}.
$$
Their product $AB^*$ is diagonal with entries $1,(2-\mathbf k)/5$. Its second channel receives the two amplitudes $1/4$ and $(3-4\mathbf k)/20$. Consequently
$$
 \frac18=
 \left|\frac14\right|^2+\left|\frac{3-4\mathbf k}{20}\right|^2
 <
 e_2((AB^*)^*(AB^*))=\frac15
 <
 e_2(AA^*)e_2(BB^*)=\frac14 .
$$
Adding the two individual squared amplitudes would underestimate the physical coherent minor. The bound (2) retains the necessary cross terms and can be strict.

**Spectral and local multiplicities.** Both sets of selected chiral input lines enter the Schur complement of the same physical null Gram matrix. Their residual determinant factors by chirality, even when both choices contain the two halves of the same fine quartet. A fine quartet of squared singular value $u>0$ therefore contributes respectively $u,\sqrt{u(1-u)},1-u$ when it is selected zero, one or two times. These finite factors account for the reduced Pfaffian once. A null mode missed by $Q_b$ kills the physical top density. Expansion in the unit diagonal shifts on the positive soft lines in (4) forces every kernel line to remain in each principal minor. Congruence by the positive diagonal $T$ gives one factor $z_\pm v_i$ per selected quaternionic line. For an independent contact check take a single positive quartet on two formal site lines with both probes the identity there, $d=0$ and $m=1$. The $z_+z_-$ coefficient in (4) is $v^2(1+s+t)^2$. Its mixed derivative divided by two and multiplied by $p_{\rm red}=u$ is exactly $1-u$, including coincident sites. At degeneracy the projectors and strengths are scalar on each relevant eigenspace and chirality. Their determinant, extracted coefficient, and mixed probe derivative are invariant under all changes of the paired bases.

**Adaptive mixture and gauge normalization.** At fixed field and degree $n\ge2$, the weights (3) are nonnegative. In row $x$, weight each selected plane's normalized partner state by its coefficient times its first-site marginal. After normalizing by $\sum_y C_{m,xy}$ this is a positive trace-one state in the complete soft space. Linearity of the mixed probe derivative identifies the ratio $C_{m,xL}/\sum_yC_{m,xy}$ with its kinetic energy. A zero row contributes no weight. Every unit vector in this space satisfies the kinetic bound for the whole band. The soft-mode margin above $23/25$ exceeds half the limiting margin at sufficiently large $N$; its squared escape constant can thus be taken as one fourth of the exact-kernel value. In each row the distance weight increases with distance and is common to all selected planes at this degree. First remove distances through seven, then remove the extra rows and columns at their Sobolev radii using symmetry of $C_{m,xy}$. The retained weighted fraction is at least one half of this reduced escape constant. This reasoning applies after summing the plane weights and avoids a basis choice in the adaptive radius. [Conditional partner and escape estimates](separated_exact_kernel.md)

The hard-pole omission changes the log terminal determinant by at most $64r/M$ at fixed $M>0$, including its original prefactor and kernel residue on both sides of the comparison. The empty plane contributes only the massless vacuum. Fixing the first site in the other terms yields exactly $N^4$ by covariance of the soft operator, word-independent site probes and thermal seam transport. The displayed integrals are in units of the original $Z_0$; the number of positive soft quartets and their spectral multiplicities can still grow with the cutoff. Uniform control of this integrated separated sum remains an independent requirement.

Signed by OpenAI Codex, independent scope reviewer `phase_review`.
