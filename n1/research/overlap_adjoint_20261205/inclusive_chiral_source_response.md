# The integrated cost of summing over all opposite-chirality sinks

Issue #305, adjoint overlap C14. Li Botao, operator. OpenAI Codex, calculation. Input __eaffc194__. Use the original massless thermal gauge integral on $N=32b$ with $\beta=4\log N/K_0$. Select $q\ge1$ orthogonal positive-chirality quaternionic lines among the original terminal rows, with $q$ fixed as $b$ grows. In zero index, integrate the undivided source with precisely those $q$ positive lines missing and **any** $q$ distinct negative fine lines occupied. At unit strength this sum divided by the original massless vacuum $Z_0$ is at least $c_r\beta^{q/4}$ for sufficiently large cutoffs, uniformly in the selected terminal frame. In the ensemble allowing any subset of these $q$ pairs to be missing, the probability that all $q$ are missing tends to one. A determinant of dimension $q$ below gives the exact cost of restricting the negative endpoints back to the original terminal space.

### Conditioning on the remaining positive lines

Let $I$ be the selected terminal space and $A$ its orthogonal complement in the **entire** fine positive chirality space. With the notation of the [Wilson occupation formula](chiral_occupation_source_integral.md), first condition on $\nu=0$ and the event that all lines of $A$ are occupied. Write $Z_A$ for its unnormalized integral with the original gauge weight $d\mu_\beta$, including the Wilson measurement at each field. On zero index the Wilson projection $\Pi$ has the same quaternionic rank as the positive chirality space. Consequently all $q$ lines of $I$ being occupied as well is exactly the vacuum event. In particular $Z_A\ge Z_0$, since charged fields have zero vacuum weight. Configurations where the conditional event has zero weight may be omitted.

At fixed field the probability of occupying any prescribed set $B$ is $\det_{\rm M}(P_B\Pi P_B|_B)$, where $P_B$ is the orthogonal projection and $\det_{\rm M}$ is the product of the quaternionic eigenvalues. For example this follows from the generating function (1) of the occupation formula, by setting $v_i=1$, $u_i=1+z$ on $B$, and taking the coefficient of $z^{\dim_{\mathbb H}B}$. On conditioning that $A$ is occupied the inclusion determinants on $I$ are those of the positive matrix
$$
 K=P_I\Pi P_I|_I-
 P_I\Pi P_A (P_A\Pi P_A|_A)^{-1}P_A\Pi P_I|_I ,
 \qquad 0\le K\le P_I\Pi P_I|_I .                                    \tag{1}
$$
Indeed for any subset of the lines in $I$ divide the inclusion determinant on its union with $A$ by the determinant on $A$, and take the Schur complement. On the conditional event the latter determinant is positive. By expanding the generating polynomial of the number of occupied lines of $I$ in these inclusion probabilities, it equals $\det_{\rm M}[1+(z-1)K]$ at $z\ge0$. The count thus has the law of a sum of independent Bernoulli variables with parameters the eigenvalues $\lambda_1,\ldots,\lambda_q$ of $K$. Individual labeled lines need not be independent.

For the original positive terminal rows, $D^\dagger P_I=\Pi P_I$. Normality of $D$ and the inclusion $I\subset\operatorname{ran}Q_b^\dagger$ give
$$
 \operatorname{Tr}_{\mathbb H}K
 \le\frac12\|D Q_b^\dagger\|_{\rm HS}^2
 \le C_r[b^{-1}+(E/V)^{1/5}].                                        \tag{2}
$$
Here $E=S_W/4$ is the original Wilson energy, $V=N^4$, and the last inequality is the [all-field transported-row estimate](terminal_row_spectrum.md). The factor $1/2$ converts complex trace to quaternionic trace. The same reference gives the sharper vacuum mean $\mathbb E_0\|D Q_b^\dagger\|_{\rm HS}^2\le C_r(b^{-1}+\beta^{-1/4})$.

### Unrestricted integrated response

Write $Z_{I,{\rm miss}}$ for the integral on $\nu=0$ where $A$ is occupied and all lines of $I$ are empty. Every measured configuration on that event has exactly $q$ negative occupied lines. This is precisely the sum of positive centered coefficient integrals described above, with every allowed negative set counted once. At a field with positive vacuum Pfaffian $p_0(U)$, (1) gives its density divided by $p_0(U)$ as
$$
 \prod_{i=1}^{q}\frac{1-\lambda_i}{\lambda_i} .
$$
Every $\lambda_i$ is positive there. By Markov's inequality and the vacuum mean in (2), a set of original vacuum probability at least $1/2$ has every $\lambda_i\le C'_r\beta^{-1/4}$. Increase $N$ so that the right side is at most $1/2$. Integrate the product just on this set, and use positivity on the entire remainder, including any neutral exact kernels. This proves
$$
 \frac{Z_{I,{\rm miss}}}{Z_0}
 \ \ge\ \frac12\left(\frac{\beta^{1/4}}{2C'_r}\right)^q .            \tag{3}
$$

More generally give each missing line of $I$ fugacity $0<s\le1$ and all negative sinks strength one. Under zero index this is also obtained by using common strength $\sqrt{s}$ on $I$ and the full fine negative chirality space. Let $Z_A(s)$ be the resulting integral with all of $A$ still occupied. It is at least $Z_0$. Conditionally at a fixed field, weighting the number of holes by $s$ per hole replaces each Bernoulli parameter by $\lambda_i/[\lambda_i+s(1-\lambda_i)]\le\lambda_i/s$ in the count distribution. On the shell $E\le C V/\beta$, (2) and the union bound therefore give conditional probability at most $C_r(b^{-1}+\beta^{-1/5})/s$ of any occupied line in $I$. Off the shell the full gauge integral of the bare weight is at most $e^{-cV}Z_0$ for a sufficiently large fixed $C$, by the [original absolute energy bound](massless_source_action_range.md). The tilted measurement probability is at most one on every field. Hence for the unrestricted tilted integral
$$
 0\le 1-\frac{s^q Z_{I,{\rm miss}}}{Z_A(s)}
 \le \frac{C_r(b^{-1}+\beta^{-1/5})}{s}+e^{-cV}.                    \tag{4}
$$
In particular if $s\beta^{1/5}\to\infty$, all $q$ lines are missing with probability tending to one. Equation (3) gives $Z_A(s)/Z_0\ge c_{r,q}(s\beta^{1/4})^q$ at every strength. The physical strength at both ends would give $s=x_b^2=4/(b+1)^2$, outside the concentration regime of (4).

### Restoring the negative terminal rows

At any field with positive probability for the event defining $Z_{I,{\rm miss}}$, let $W$ be an isometry onto the Wilson positive space. Let $B$ be any isometry onto the range of the negative chirality projection of $W\ker(P_AW)$. This space has quaternionic dimension $q$, by (3) of the [conditional plane formula](chiral_occupation_source_integral.md), applied with the full negative chirality space free and $I$ forced empty. Conditional on this event the $q$ negative occupations are exactly its projection measurement. If $P_{{\rm term},-}$ projects onto the original negative terminal space, the probability of capturing all $q$ there is
$$
 \det_{\rm M}(B^\dagger P_{{\rm term},-} B).
$$
Indeed the sum of all $q$-row inclusion minors inside that space is this determinant by (1) of the same formula. Thus the contribution with prescribed positive holes and arbitrary **physical** negative sinks in the neutral centered source, in original vacuum units, is exactly
$$
 x_b^{2q}\frac{Z_{I,{\rm miss}}}{Z_0}
 \ \mathbb E_{I,{\rm miss}}\det_{\rm M}(B^\dagger P_{{\rm term},-} B),
 \qquad x_b=\frac{2}{b+1}.                                            \tag{5}
$$
The expectation uses the normalized joint event in (3), which has positive mass. All quantities in (3)–(5) integrate the full zero-index gauge sector. Other index sectors enter the full top according to their own rank mismatch. Equation (3) proves a growing cost for the unweighted inclusive source. An upper estimate for (5) on the physical trajectory and the corresponding charged contributions remains open.

Signed by OpenAI Codex.
