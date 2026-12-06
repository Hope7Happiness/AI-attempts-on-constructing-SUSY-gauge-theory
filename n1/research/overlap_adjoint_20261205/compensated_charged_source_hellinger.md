# Square-root control of the actual charged source under compensation

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), C14. Use the [admitted adaptive cubes](compensated_rough_chart_vacuum_transfer.md) of coordinate half width $l_B\le c/N$, with normalized compensated expectation $\mathbb E_B$ under $G_3\,d\mu_\beta$. On index $+4$ or $-4$, let $W$ be the original degree-two source in the matching chirality at strength $x_b=2/(b+1)$, extended by zero off these two sectors. The same statements below apply with $W=T_b$ on all sectors. There is a constant depending only on the fixed physical terminal rank such that on every chart
$$
 0\le W/G_3\le C_r,\qquad
 \big|\nabla_y\sqrt{W/G_3}\big|\le C_r Nl_B .                           \tag{1}
$$
Here $y$ denotes the unit cube coordinates. In particular a nearly invisible zero mode and an arbitrarily small positive spectator gap require no lower bounds. The result compares the physical source itself with its coarse compensated average.

### A bounded holomorphic continuation along normalized physical directions

For the charged observable let $P$ be the pullback of the matching terminal chirality; for the full top use the complete terminal projection. At an index of the selected sign and magnitude four the [undivided one-chirality identity](chiral_terminal_zero_modes.md) gives exactly
$$
 W=(1-x_b)^{r/4}\operatorname{Pf}(C[D+tP]),\qquad
 t=x_b/(1-x_b)=1/(b c_b).
$$
Here $r=12\cdot32^4$ and $c_b=(1-b^{-1})/2$. Opposite-chirality accidental zeros or a kernel missed by $P$ make the expression vanish. The full top has the same shifted matrix with its full projection and prefactor $c_b^{r/2}$. On the two charged sectors there is no contribution to this chiral probe from positive modes beyond the physical reduced Pfaffian. On any connected real Wilson-gapped neighborhood the index is constant.

In the quaternion chart coordinates $v$ take $v_e(z)=v_e(0)+z h_e/N$, $\sum_e|h_e|^2=1$ in the Euclidean metric. The rational chart with its square-root normalization from the companion proof is holomorphic on a common complex neighborhood of each closed real cube. Continue inverse link transports by the group inverse. On a fixed small disk about zero the Wilson contour remains separated: every link changes in norm by at most $C|z|/N$, and the original admitted Wilson gap is fixed. The differentiated overlaps obey
$$
 \|D'(z)\|_{\rm HS}\le C/N,\qquad \|D''(z)\|_1\le C/N^2 .
$$
Indeed the first finite stencil derivative has bounded-rank marked blocks of size $C|h_e|/N$, and the second has trace norm at most $C\sum_e|h_e|^2/N^2$. The Wilson resolvent integrals for the first and second overlap derivatives retain these bounds including the two first-derivative insertion. This uses the contour norm bound for complex perturbations obtained by Neumann inversion from the real contour.

At a real point $x=\operatorname{Re}z$ freeze the positive fine operator $K=g(D(x)^*D(x))^{-1/4}$, where $g$ is the [three-mass scalar](compensated_physical_mass.md). Then $\|K\|^2\le C N$, $A=K D(x)K$ is a contraction and $(\det K)^{-1}=G_3(x)$. These facts follow from $g(u)\ge\max(u,c' N^{-2})$, normality of $D(x)$, and the product of $g(u)^{1/4}$ over all complex fine slots. The frozen $A,K$ and the real directional derivative $D'(x)$ commute with the original quaternionic antiunitary; the adjoint of $A$ commutes too. In particular $\operatorname{Tr}(A^* K D'(x)K)$ equals its complex conjugate. For $z=x+is$ the linear cross term in the Hilbert–Schmidt square therefore vanishes. The Taylor remainder has trace norm at most $C s^2/N$ after multiplication by $K$ on each side, and $\|K D'(x)K\|_{\rm HS}\le C$. Thus
$$
 \|K D(x+is)K\|_{\rm HS}^2\le 12V+C s^2,qquad
 \|K D(x+is)K\|\le 1+C|s|.
$$
In the first inequality bound the cross term with the remainder using its trace norm and the operator norm of $A+isK D'(x)K$. This avoids a factor from the growing matrix dimension.

The complexified tree rows and their analytically continued transposes have bounded norm: each transport path has at most $4b$ steps, whose represented matrices at $x+is$ have norms at most $1+C|s|/N$ by real unitarity at $x$. The disjoint normalized averaging rows give the operator bound for both the rows and the transpose. Thus $P(z)$ has bounded norm and rank at most $r$, and $tK P(z)K$ has trace norm at most $C_r$. Adding it to the preceding matrix increases the squared Hilbert–Schmidt norm by at most $C_r$. For a complex matrix $M$ of dimension $12V$, $|\det M|\le\exp[(\|M\|_{\rm HS}^2-12V)/2]$ by $\log u\le u-1$ on squared singular values, including singular matrices by continuity. Since charge skewness continues holomorphically from the real line, its Pfaffian square gives
$$
 |W(x+is)|/G_3(x)\le C_r .
$$
For the denominator each positive-mass matrix at $x$ has inverse norm at most $N$. On a small fixed complex disk the bound is $2N$, by the overlap variation estimate. The analytic log Pfaffian there has second derivative bounded by $C$: its two terms are the trace of one inverse against $D''$ and the trace of two inverses against two $D'$s, with the stated trace and Hilbert–Schmidt bounds. Its first derivative at a real point is real by positivity. Hence $|\log |G_3(x+is)|-\log G_3(x)|\le C s^2$. The complete quotient $W(z)/G_3(z)$ is holomorphic and bounded by $C_r$ there. On unselected index sectors use the identically zero extension of the charged observable. All these estimates allow a fixed smaller real neighborhood beyond the chart's edge: the Wilson gap persists by the $C/N$ perturbation regardless of whether a real plaquette leaves the support of its gauge weight.

On that real neighborhood the [physical orientation](fixed_resolution_saturation.md) gives $H=W/G_3\ge0$. Cauchy's estimate supplies uniform first and second directional derivative bounds. At any point with $H>0$, Taylor's inequality at displacement opposite to its derivative gives $|H'|\le H/u+C_r u$ for each sufficiently small $u>0$. Taking $u$ proportional to $\sqrt H$ when allowed, and using the bounded derivative for larger $H$, gives $|H'|\le C_r\sqrt H$. At zeros apply the derivative bound to $\sqrt{H+\varepsilon}$ and pass uniformly to the limit. Restoring the speed $Nl_B$ proves (1) in every real direction. This argument does not differentiate a reduced vacuum at a topological zero.

### Hellinger distance and source-weighted exceptional sets

Put $H=W/G_3$ and $m_B^W=\mathbb E_B H$. When $m_B^W>0$, normalize the original source and the compensated law separately on the chart. The integral of the squared difference of their square-root densities with respect to a common dominating measure is exactly
$$
 2\left(1-\frac{\mathbb E_B\sqrt H}{\sqrt{m_B^W}}\right)
 \le\frac{2\operatorname{Var}_B(\sqrt H)}{m_B^W}
 \le \frac{C_r (Nl_B)^2}{m_B^W}.
$$
Thus their conditional Hellinger distance tends to zero on resolved charts with $(Nl_B)^2/m_B^W\to0$. On a chart with vanishing source mass no source conditioning is needed. More generally (1) and the [compensated logarithmic Sobolev moment calculation](compensated_rough_chart_vacuum_transfer.md) give, without any lower bound on $m_B^W$,
$$
 \frac{\int_{\{m_B^W<a/4,\;H\ge a\}}W\,d\mu_\beta}{\int W\,d\mu_\beta}
 \le C_r e^{-a/(C_r c^2)},\qquad 0<a\le C_r .                           \tag{2}
$$
The notation means the union of the indicated portions of the local charts. To see the normalization, divide the moment bound for $\mathbb E_B H^{k+1}$ by $m_B^W$ before summing with the actual source chart probabilities. For $b_a^W$ the site-Haar average of the indicator $\{m_B^W<a/4\}$, gauge invariance gives the same inequality with the weight $b_a^W\mathbf1_{H\ge a}$. It bounds the unweighted event $\{b_a^W>1/2,H\ge a\}$ at twice the right side.

In original vacuum units (2) carries the factor $\int W\,d\mu_\beta/Z_0$. An absolute bound for its exceptional integral follows at a finer resolution. The three-mass scalar has $g(u)\le u+m^2(1-u)\le1$: in the logarithmic integral for $g(u)/u$ the third power of $1-e^{-m^2(1-u)t}$ is bounded by its first power, including the $u=0$ endpoint by continuity. Thus $W\le C_r G_3\le C_r$. The pure-gauge upper pressure and the [massless lower pressure](massless_vacuum_pressure.md) then give $\int W\,d\mu_\beta/Z_0\le e^{C_r V}$ on the stated logarithmic trajectory, since the matching volume times $\log\beta$ terms cancel. For fixed $a>0$ and any fixed $A>0$, choosing $c\le c_{r,a,A}/\sqrt V$ in the adaptive partition makes the gauge-invariant exception's absolute source integral at most $e^{-AV}Z_0$ for all sufficiently large cutoffs. Its one-link diameters are then at most $C_{r,a,A}/N^3$.

At fixed physical chart resolution $c/N$, (2) remains normalized by the actual source. On charged components all chart vacuum masses are identically zero, irrespective of $m_B^W$. The estimates leave uncontrolled the total charged source carried by cells whose charged odds are typical of their own compensated law; they do not convert that mass to original vacuum units.

Signed by OpenAI Codex, independent calculation `phase_review`.
