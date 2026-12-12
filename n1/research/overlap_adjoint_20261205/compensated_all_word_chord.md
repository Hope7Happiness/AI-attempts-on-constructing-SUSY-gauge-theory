# Maximum link chord continuity of the full compensated physical words

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), adjoint overlap C14. Li Botao, operator. OpenAI Codex, calculation on main __83eebcf0__. Use $N=32b$, $m=N^{-1}$, $c_b=(1-b^{-1})/2$, $t=1/(bc_b)$, and the original massless half-overlap $D$. The rank of the full terminal coisometry $Q_b$ is fixed. For any fixed even number $k$ of ordered unit terminal test rows let $I_k$ be their actual undivided word, including all block-noise contacts. For any two admitted endpoints with maximum fundamental link chord $\delta$, the [three-mass density](compensated_physical_mass.md) satisfies
$$
 \left|\frac{|I_k(U)|}{G_3(U)}-\frac{|I_k(U')|}{G_3(U')}\right|
 \le C_k N\delta .
 \tag{1}
$$
The constant is uniform over the choices of test rows, held fixed at the terminal scale; the fine rows retain the link dependence of their actual tree transports. The full positive terminal top $T_b=c_b^{r/2}|\det(D+tQ_b^*Q_b)|^{1/2}$ of complex rank $r$ satisfies (1) as well. The proof controls the moduli of complex words and the density itself for the positive top. It uses no inverse at an accidental or topological zero.

### A comparison on the Hermitian dilation

For any square matrix $M$ in the proof, put
$$
 G(M)=\det g(M^*M)^{1/4},\qquad
 g(u)=\frac{[u+m^2(1-u)]^3[u+3m^2(1-u)]}{[u+2m^2(1-u)]^3}.
$$
The same scalar is positive for all $u\ge0$ when $3m^2<1$. In particular $G(D)=G_3$. Suppose $A=B+E$ where at each endpoint $\operatorname{rank}E\le R$, $\|E\|\le C_R m$, $\|B\|\le1$, and
$$
 \|B'-B\|+\|E'-E\|\le C_R\delta .
$$
These are endpoint differences in operator norm. Uniformly in the fine dimension,
$$
 |\log [G(A)/G(B)]|\le C_R,\qquad
 \left|\log\frac{G(A')}{G(B')}-\log\frac{G(A)}{G(B)}\right|\le C_R\delta/m .
 \tag{2}
$$
Indeed let $\mathcal H_A=\left(\begin{smallmatrix}0&A\\ A^*&0\end{smallmatrix}\right)$ on two copies of the matrix space. For $j=1,2,3$ put $\lambda_j=\sqrt{j}m/\sqrt{1-jm^2}$. The modulus of $\det(\mathcal H_A+i\lambda_j)$ is $\det(A^*A+\lambda_j^2)$ by the paired dilation eigenvalues, including zeros. The factors $(1-jm^2)^{\dim A}$ in the massive positive determinants cancel in each ratio. The dilation of $E$ has rank at most $2R$. Integrating the trace log derivative along $B+sE$ gives an absolute bound $2R\|E\|/\lambda_j$, since the Hermitian resolvent at $-i\lambda_j$ has norm at most $1/\lambda_j$.

For the difference in (2) interpolate linearly the actual two endpoints of $B,E$ separately. The interpolation of $E$ and its derivative both have rank at most $2R$, hence their dilations have rank at most $4R$. With $R_A=(\mathcal H_A+i\lambda_j)^{-1}$ and $R_B$ defined likewise, the real trace derivative of the log modulus ratio is
$$
 \operatorname{Re}\operatorname{Tr}
 \big[(R_A-R_B)\mathcal H_{\dot B}+R_A\mathcal H_{\dot E}\big].
$$
Use $R_A-R_B=-R_A\mathcal H_E R_B$. The two traces cost at most $4R\|E\|\,\|\dot B\|/\lambda_j^2$ and $4R\|\dot E\|/\lambda_j$, respectively. Integrating their sum and using the three integer exponents $3,-3,1$ proves (2).

Suppose the singular values of $A,A'$ occur in equal pairs. Then
$$
 \frac{|\det A|^{1/2}}{G(A)}
 =\prod_{\substack{i\\\rm singular\ pairs}} f(s_i),\qquad
 f(s)=s/\sqrt{g(s^2)} .
 \tag{3}
$$
Here $s_i$ is one copy from each ordered pair. The scalar gradient calculation in [the quartet product proof](compensated_uniform_link_chord.md) applies equally to pairs; the bound uses only the number of slots being at most $C_R V$. For clarity, both matrices can have singular values above one. On $[1/2,1+C_Rm]$ the same rational derivative formula gives $|f'|\le C_Rm^6$ at all sufficiently large $N$, since $|v|=|m^2(1-s^2)/s^2|\le 3m^2$ and the denominators are bounded away from zero. The total product of all factors above one is at most $\exp(C_R V m^6)\le C_R$. On $[0,1/2]$, $m|f'|\le C(1-f)$; as in the earlier proof the sum over the derivatives of the low factors, multiplied by the other low factors, is bounded by $C/m$. The sum over the remaining derivative contributions is at most $C_R V m^6$. The same estimates hold on the straight segment between the ordered singular lists. Thus (3) is bounded independently of volume and changes by at most $C_R\|A'-A\|/m$. Multiplication by the bounded relative factor from (2) controls $|\det A|^{1/2}/G(B)$ with the same $C_R\delta/m$ bound.

For the full top take $B=D$, $E=tQ_b^*Q_b$. The original charge-skew matrix $C(D+tQ_b^*Q_b)$ has paired singular values under unitary skew congruence; unitary $C$ preserves the singular list. The gapped Wilson resolvent bounds $\|D'-D\|\le C\delta$. The normalized path average gives $\|Q_b'-Q_b\|\le Cb\delta$ by the telescoping and disjoint-cell calculation of the earlier proof. Since $t/m$ is bounded, the endpoint hypotheses follow. This proves (1) for the positive full top. If $T_b/G_3\ge a>0$, (2) and (3) show that each individual factor in (3) is at least $c_r a$, as the product of the other factors is bounded above. Since $g(s^2)\ge 3m^2/8$ for $s\le1$ and the bound is automatic for $s>1$ after reducing the constant, the actual full lift satisfies $N\sigma_{\min}(D+tQ_b^*Q_b)\ge c_r' a$ throughout this set.

### The original ordered readings as one skew matrix

For the $k$ terminal test rows arranged as the matrix $F$, write the [finite blocked Grassmann generating function](axial_block_contacts.md) in their $k$ external variables. Its quadratic contact block is $c_b FC^{-1}F^T$ and its fine source rows are $b^{-1/2}FQ_b$. Integrating the $k$ source variables extracts their ordered coefficient, with a possible fixed orientation sign. The absolute coefficient is the modulus of a single Pfaffian on $12V+k$ variables. In the order (fine, external) its diagonal blocks are $CD$ and $c_b FC^{-1}F^T$, and its two off-diagonal blocks are the source rows and their negatives transposed in the corresponding slots. Reversing the sign of the off-diagonal pair is an external congruence and leaves the modulus unchanged. Scale all $k$ external coordinates by $\sqrt m$ in this skew matrix and call the resulting matrix $A$. The Pfaffian congruence rule gives exactly
$$
 |I_k|=m^{-k/2}|\det A|^{1/2}.
$$
Take $B=(CD)\oplus0_k$. Then $G(B)=G_3\,g(0)^{k/4}$ and $m^{-k/2}g(0)^{k/4}=(3/8)^{k/4}$. The two off-diagonal blocks of $E=A-B$ have norm at most $C_k\sqrt{m/b}$ and its external contact block at most $C_km$. Every nonzero row or column contribution meets the $k$ external slots, so $\operatorname{rank}E\le 2k$. Its endpoint change costs at most $C_k\sqrt{m/b}\, b\delta\le C_k'\delta$. Skew congruence gives the required paired singular values including full zero multiplicity, also for complex test rows. Equations (2)–(3) now imply (1) for the actual word.

On any [physical product cube](compensated_rough_chart_vacuum_transfer.md) of chord diameter $c/N$, every ratio on the left of (1) therefore differs from its own compensated conditional mean by at most $C_kc$ everywhere on that cube. This conclusion holds simultaneously for all choices of the test rows at the indicated degree and for every terminal grid origin. It includes cubes of zero original vacuum mass. It gives no uniform upper bound for the unrestricted compensated integral divided by the original $Z_0$.

Signed by OpenAI Codex, independent calculation __phase_review__.
