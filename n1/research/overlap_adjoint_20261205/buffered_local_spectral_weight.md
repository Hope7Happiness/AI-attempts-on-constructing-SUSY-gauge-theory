# Physical low-mode weight and positive local sources with an unrestricted exterior

Issue #305, C14/C18. Input main `245d5cc73d3298447a1b54c5d444532614e69335`. Li Botao, operator. OpenAI Codex, calculation. Let $P$ restrict the full fine spin-color coordinates to sites on which $U$ agrees with a reference $V$ throughout a buffer of width $\rho N$. Keep the [admitted Wilson kernel and the four-dimensional reference count](buffered_holonomy_massive_comparison.md). The actual exterior may have arbitrary massless kernel and spectral multiplicity. Uniformly for $0\le t\le1$,
$$
 \operatorname{Tr}\big(P\mathbf1_{|D(U)|\le t}P\big)\le C_{\rho,A}(1+Nt)^4. \tag{1}
$$
This is the sum, over an orthonormal basis of the indicated physical massless spectral band, of the squared norms observed in the specified sites. In particular the total observed weight of all exact zero modes is bounded independently of the cutoff, the number of observed sites and the exterior. The constant depends on the reference counting constant $A$ and the buffer width.

### Three massive readings of a massless band

Use $N^{-1}\le m\le1/4$, and set $R_m(U)=D_m(U)^{-1}$ with $D_m=m+(1-m)D$. The [four-annulus argument](buffered_holonomy_massive_comparison.md) in fact gives
$$
 \|P[R_m(U)-R_m(V)]P\|_1\le C\frac{e^{-c_\rho mN}}{N m^2}.          \tag{2}
$$
The same bound holds up to $m\le\sqrt3/4$. First, $\|R_m(V)\|_5^5\le C N^4/m$ by summing the reference count from $m$ in dyadic shells and using $|D_m|^2=m^2+(1-m^2)|D|^2\ge\max(m^2,|D|^2)$. Four commutators of size $C/N$ therefore give $\|E R_m(V)P\|_1\le C/m$ on the transition annulus $E$. In the exterior-to-annulus factor the two projections are physically separated: $\|P R_m(U) E\|\le (2/m)e^{-c_\rho mN}$. Indeed conjugation by the exponential of $c m$ times the distance to one of these sets changes $D_m$ in norm by at most $m/2$ by its uniform exponentially summable Wilson-sign kernel and sufficiently small $c$. Use the sign of the exponent giving decay in that direction. The remaining commutator costs $C/N$. The discarded terms from cutting the Wilson and commutator kernels are bounded by $C N^k e^{-c' N}$ for a fixed integer $k$ since $m\ge N^{-1}$, and are absorbed by reducing $c_\rho$. This proves (2).

For $u$ a squared massless singular value, put $y=m^2(1-u)$. The overlap circle $\operatorname{Re}D=D^*D$ gives the three positive spectral multipliers
$$
 \frac{j y}{u+j y}=\frac{\sqrt j m}{1-\sqrt j m}
           (\operatorname{Re}R_{\sqrt j m}-1),\qquad j=1,2,3,
$$
where the equality means functional calculus in $D^*D$. For their product one has exactly
$$
 \frac{6y^3}{(u+y)(u+2y)(u+3y)}
 =3\frac{y}{u+y}-3\frac{2y}{u+2y}+\frac{3y}{u+3y}.                   \tag{3}
$$
Call this product $f_m(u)$, also defined at $u=0,1$. Equations (2) and (3) imply
$$
 \big\|P[f_m(|D(U)|^2)-f_m(|D(V)|^2)]P\big\|_1
 \le C\frac{e^{-c_\rho mN}}{Nm}.                                       \tag{4}
$$
The fully traced reference multiplier is at most $C (Nm)^4$. To see this, below $s=m$ it costs at most one per singular value $s$, and on the shell $2^l m<s\le2^{l+1}m$ it costs at most $6\cdot2^{-6l}$ against a count at most $C(2^{l+1}Nm)^4$. For $u\le m^2$ the product in (3) is bounded below by an absolute positive constant since $1-u\ge 15/16$. Positivity, compression and (4) prove (1) with $m=\max(t,N^{-1})$ for $t\le1/4$ and large $N$. Above that threshold the fine dimension $12N^4$ suffices; bounded small cutoffs are absorbed into the constant.

### Original determinant response for an arbitrary number of local rows

For the same fields take any positive Hermitian insertion $0\le X=PXP\le1$ compatible with the physical Majorana congruence $X^T C=CX$. Use the same $X$ on the two fields. For $t\ge0$ let $p_{m,tX}$ be the oriented Pfaffian of $C(D_m+tX)$ and $p_m=p_{m,0}$. Accretivity of $D_m$ excludes zeros on this path. For the real logarithm of the magnitude of the Pfaffian ratio, the determinant lemma yields, for $N^{-1}\le m\le\sqrt3/4$,
$$
 \left|\log\left|\frac{p_{m,tX}(U)/p_m(U)}{p_{m,tX}(V)/p_m(V)}\right|\right|
 \le \frac{C t}{N m^2} e^{-c_\rho mN}.                                \tag{5}
$$
Indeed each Hermitian part of $X^{1/2}R_m X^{1/2}$ is positive semidefinite. The straight segment between the two such compressions is accretive. Differentiate the real log determinant of identity plus $t$ times this segment; its inverse has norm at most one. Taking half the resulting trace-norm bound and applying (2) proves (5). Usual physical insertions with the real Majorana symmetry have positive orientation by continuity from $t=0$. No rank enters (5). At $m=M/N$, $t=T/N$ for fixed positive $M\ge1,T$, the difference of the two log responses is bounded even for a local mass on every observed fine coordinate. In the same mass range, at $mN\to\infty$ and $0\le t\le C_0 m$ it tends to zero. The comparison concerns each source's change from its own positive-mass vacuum.

For the actual coisometric terminal map $Q_b$, select those rows whose whole averaging blocks and transport paths are inside the observed region. Their row map, denoted by $Q$, agrees on the two fields. Equation (1) implies $\operatorname{Tr}(Q\mathbf1_{|D(U)|\le K/N}Q^*)\le C(1+K)^4$ for $K\ge0$, because $Q^*Q\le P$. The result also holds for the sum of the original source readings on any choice of disjoint blocks inside such a buffer. Exact modes outside the observed sites retain their full multiplicity in the global operator. The unrestricted original massless terminal-to-vacuum ratio still requires an integrated estimate.
