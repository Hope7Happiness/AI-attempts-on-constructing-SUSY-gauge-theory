# Removing coincident points from the exact overlap quartet comparison

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), C14. Input main `f71ffad77f68964d7859793cf61fcd9eed133609`. Li Botao, operator. OpenAI Codex, derivation. For an actual quartet, the [eighth-moment inequality](separation_moment_physical_source.md) can be strengthened to a bound supported exclusively on pairs of fine sites at graph distance at least eight, on every admitted field. On low kinetic energy states the excluded separation can be increased at both ends. The original local susceptibility still has a nonzero diagonal in general.

### How far a second insertion must be from the first

Let $E$ be the paired isometry onto an exact fine overlap kernel of quaternionic dimension $n\ge2$, $A_y=E^*P_yE$ its site compression, $p_x=\operatorname{tr}(A_x)/n$, and $\pi_{xy}$ the ordered pair probability in the [separation-moment calculation](separation_moment_physical_source.md). The trace here is the real quaternionic trace. Conditional on a first site $x$ with $p_x>0$, the second site has the density of a positive trace-one state on the same kernel,
$$
 \frac{\pi_{xy}}{p_x}=\operatorname{tr}(\rho_x A_y),\qquad
 \rho_x=\frac{1-A_x/\operatorname{tr}(A_x)}{n-1}.                        \tag{1}
$$
Indeed $0\le A_x/\operatorname{tr}(A_x)\le1$ and its trace is one. This identity retains the correct ordered coefficient when two color lines occupy the same site.

On the entire [admitted gauge support](gauge_weight.md), the original Wilson modulus satisfies $|H_0|\ge1/\sqrt2$. The [polar identity](logarithmic_kinetic_visibility.md) gives $E^*LE=E^*(1-|H_0|)E$, with $L$ the thermal covariant Laplacian. Write $A=1-L/4$, the self-adjoint average of the eight transported nearest-neighbor shifts. It is a contraction and every unit kernel vector $\psi$ satisfies
$$
 \langle\psi,A\psi\rangle\ge\alpha,\qquad
 \alpha=(3+1/\sqrt2)/4.
$$

For the graph ball of radius seven around $x$ let $P$ project onto all its fine coordinates. Its compression obeys $\|PAP\|\le23/25<\alpha$ on every field. Indeed taking norms site by site bounds the absolute bilinear form by the scalar walk with killing upon leaving this ball. No boundary wraps for $N\ge32$ after centering. Here is a finite integer certificate for its spectral bound. List the sorted absolute four-coordinate tuples with nonnegative entries and sum at most seven. For each tuple and each of the eight unit steps, take that step, sort the resulting absolute coordinates and omit it if it leaves the ball. The $38$-by-$38$ matrix $M$ counts these destinations with multiplicity. The integer vector $v=(8\,1+M)^{45}{\bf1}$ is positive, where $1$ is the identity matrix and $\bf1$ the constant column. Direct finite evaluation yields
$$
                 25 Mv<8\cdot23\,v
 \quad\text{in all 38 entries}.
$$
For a reproducible evaluation, initialize every entry to one and repeat $v_{\rm new}(x)=8v(x)+\sum_{y\;\mathrm{listed\ steps\ at}\ x}v(y)$ exactly 45 times, then compare the two integer columns. The [exact replay](check_separation_and_surgery.py) checks every component. Lifting $v$ to the sites gives a positive scalar majorant for the walk in the weighted supremum norm. The scalar spectral norm is its spectral radius by self-adjointness and bipartite symmetry, giving the claimed bundled spin and color bound. The scalar walk in a ball of radius eight already has spectral radius above $93/100>\alpha$. The same check with 53 tuples and 79 iterations yields $100 Mv>8\cdot93\,v$ componentwise, which implies the lower spectral bound by iteration. Thus the global kinetic inequality alone admits a scalar trial vector supported within radius eight. This is a test of the kinetic argument, not a statement about an overlap eigenvector.

Set $t=\|(1-P)\psi\|$. By the triangle inequality for the two diagonal and two cross terms,
$$
 \alpha\le \langle\psi,A\psi\rangle\le23/25+2t+t^2\le23/25+3t.
$$
Consequently for every first site, conditional state (1), and any center of a radius-seven ball, its conditional partner has probability at least
$$
 \delta=\left[(\alpha-23/25)/3\right]^2>0                              \tag{2}
$$
outside that ball. This uses the spectral decomposition of the conditional state into unit kernel vectors. Codex source_review supplied the Dirichlet compression argument on a radius-three cube. The radius-seven and radius-eight inequalities above use the actual graph balls.

For the conditional state (1) let $e_x=\operatorname{tr}(\rho_x E^*LE)$ be its actual kinetic energy. The [torus Sobolev bound on the site norms](physical_covariant_laplacian.md) gives for a unit kernel vector $\psi$ and any fine ball $B(x,R)$
$$
 \sum_{y\in B(x,R)\;\mathrm{sites}}\|\psi(y)\|^2
 \le |B(x,R)|^{1/2}
       \left[\sum_{y\;\mathrm{sites}}\|\psi(y)\|^4\right]^{1/2}
 \le C_S |B(x,R)|^{1/2}(\langle\psi,L\psi\rangle+N^{-2}).
$$
Diagonalize $\rho_x$ in paired unit vectors and take their convex combination. The conditional probability of this ball is at most $C_S |B(x,R)|^{1/2}(e_x+N^{-2})$. Take $R_x$ to be the largest integer $8\le R\le2N$ for which this upper bound is at most $\delta/4$, or seven if there is none. Set it to seven also at $p_x=0$. Since $|B(x,R)|^{1/2}\le C(1+R)^2$, every radius in that range with $C C_S(1+R)^2(e_x+N^{-2})\le\delta/4$ is admissible.

In a row the weight $\min(1,[(1+d_N(x,y))/b]^{4n})$ increases with distance. The weighted fraction inside any ball centered at the first site is no larger than its unweighted conditional probability, by ordering the mean weights inside and outside the ball. By (2) the weighted fraction at distance at most seven is at most $1-\delta$. Rows with $R_x>7$ lose at most a further $\delta/4$ of the total weight when imposing $d_N(x,y)>R_x$. Symmetry gives the same upper bound for the second endpoint. The surviving weighted fraction is at least $\delta/2$. On it $d_N\ge8$ and $1+d_N\le9d_N/8$. Apply the [general pair moment](separation_moment_physical_source.md) to obtain
$$
 \sqrt{\det_{\mathbb C}(E^*Q_b^*Q_bE)}
 \le C_n
 \sum_{\substack{x,y:\ d_N(x,y)>\max(R_x,R_y)\\\mathrm{ordered\ fine\ sites}}}
       \pi_{xy}\min\big(1,[d_N(x,y)/b]^{4n}\big).                       \tag{4}
$$
Distances and energies in the right side are read before integrating any gauge variables. No cutoff-dependent exceptional set or unweighted reduced Pfaffian appears.

### The remaining separated susceptibility

On the selected minimal quartet, $n=2$ and $p_{\rm red}\pi_{xy}=C_{xy}$ with the [undivided local cofactor](local_quartet_contact_mass.md). At $x_b=2/(b+1)$, translation covariance of $\rho_x$ and its kinetic energy permits a fixed first site in the gauge integral. Write $Z_0$ for the original massless vacuum partition and $B$ for the physical four-mode coefficient. Then
$$
 \frac{x_b^2}{Z_0}\int B\,d\mu_\beta
 \le C x_b^2 N^4 \!
 \sum_{\substack{z\ne0\\\mathrm{fine\ displacements}}}
 \min(1,[d_N(0,z)/b]^8)\,
 \frac{\displaystyle\int {\bf1}_{d_N(0,z)>\max(R_0,R_z)}
                              C_{0z}\,d\mu_\beta}{Z_0}.                 \tag{5}
$$
Set the integrand to zero off the specified quartet. An upper bound $C/(x_b^2N^4)$ for the displayed weighted sum is sufficient for uniform boundedness of this physical term. Equation (5) proves that a separate estimate at distances zero through seven is unnecessary in this criterion. It leaves the unrestricted separated gauge integral to be estimated. For the complete terminal formula the same replacement applies to any nonempty paired kernel of complex dimension $2n$ as in (4), keeping the original complementary pole factors and their dependence on the grid.

Signed by OpenAI Codex.
