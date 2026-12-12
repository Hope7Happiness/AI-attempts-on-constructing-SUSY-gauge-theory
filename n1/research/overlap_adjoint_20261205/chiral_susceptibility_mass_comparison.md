# A physical-mass probability for the detected chiral susceptibility

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305). Input main `f71ffad7`. At $N=32b$, $b=3^j$, $V=N^4$, let $B$ be the minimally saturated coefficient for the chosen positive chirality, $x_b=2/(b+1)$ its strength, and $Z_0$ the unmodified single massless Majorana partition. Write $q=\operatorname{index}(D)/4$. On $q=1$ with exactly four fine zero modes let $g(U)$ be the square root of the complex Gram determinant of the actual hierarchical terminal map $Q_b$ on this kernel. Put $g=0$ elsewhere. Then $0\le g\le1$, and $B=g$ times the product of square roots of all positive fine singular values on its support. [Chiral residue](chiral_terminal_zero_modes.md)

### One compensated mass and one Fourier character

Use three strictly positive bare masses $m,\sqrt2m,\sqrt3m$ at the *same field*, with
$$
 m=\sqrt{8/3}\,x_b,\qquad \frac{3m^2}{8}=x_b^2 .
$$
Take $N$ sufficiently large that $3m^2\le1$. If $p_m$ denotes the original Pfaffian of $m+(1-m)D$, use the positive gauged density $G_3(m;U)=p_m^3p_{\sqrt3m}/p_{\sqrt2m}^3$ and normalize it by its own integral. The three bare masses multiplied by $N$ stay bounded above and away from zero. For each squared singular value $u$, group four complex coordinates into one quartet, with multiplicity. The original spectral mass law gives
$$
 g_{m^2}(u)=\frac{[u+m^2(1-u)]^3[u+3m^2(1-u)]}
                   {[u+2m^2(1-u)]^3},\qquad
 G_3(m;U)=\prod_{\substack{i\\\mathrm{fine\ quartets}}}g_{m^2}(u_i).
$$
The existing [compensation identity](compensated_physical_mass.md) gives $g_{m^2}(u)\ge u$, $g_{m^2}(0)=3m^2/8$. Here $g(U)$ denotes physical kernel detection, distinct from the scalar mass function $g_{m^2}(u)$. A positive quartet contributes $u$ to the reduced massless Pfaffian.

Draw $U$ with the preceding positive density. Conditional on $U$, mark each quartet independently with probability $1-u_i/g_{m^2}(u_i)$. Use the following two disjoint outcomes.

- The first outcome is zero marks.
- The second requires $q=1$, exactly one zero quartet, and marks consisting of that quartet alone. Accept this outcome with independent probability $g(U)$ conditional on the field.

Write $P_0,P_1$ for the probabilities of the first and accepted second outcomes. Each zero quartet is marked with certainty. Multiplying the conditional first probability by $G_3$ gives $p_0$ on every field, including all vacuum zeros. For the second outcome all positive factors become $u_i$, the forced marked zero contributes exactly $g_{m^2}(0)=x_b^2$, and the detection thinning contributes the true $g(U)$. Both probabilities thus have exactly the same normalization, and
$$
 \frac{x_b^2\int B\,d\mu_\beta}{Z_0}
 =\frac{P_1}{P_0}
 =\frac{1-\mathbb E[(-1)^q\mid\mathrm{first\ or\ accepted\ second}]}
        {1+\mathbb E[(-1)^q\mid\mathrm{first\ or\ accepted\ second}]} .      \tag{1}
$$
In the conditional law the charge takes just the values $0,1$. The same calculation selects the opposite chirality by replacing $q=1$ by $q=-1$ and using its terminal Gram volume. Selecting both signs and their respective volumes gives their summed response. The partition normalization in (1) cancels exactly at each cutoff, without a small-mass extrapolation or a bound on $\int G_3/Z_0$. Positivity of $P_0$ follows from positivity of the original thermal massless partition. The positive masses provide a sampling law; the probability of passing the conditioning is a separate quantity.

### Deleting ultraviolet marks with a relative error on the actual susceptibility

Fix a fine singular-value threshold $0<h\le1$; retain the marks only for $\sqrt{u_i}\le h$. Let the resulting two outcome probabilities be $\widetilde P_0,\widetilde P_1$, with the same gauge draw, exact charge test and kernel acceptance. On either outcome, reinstating the hard veto at fixed $U$ multiplies its probability by
$$
 \prod_{\substack{i:\sqrt{u_i}>h\\\mathrm{fine\ quartets}}}
             \frac{u_i}{g_{m^2}(u_i)} .
$$
For $u>0$ the [mass integral estimate](compensated_physical_mass.md), equation (3) at order three, bounds $\log(g_{m^2}(u)/u)$ between zero and $2[m^2(1-u)/u]^3$. There are $3V$ quartets. Therefore for $k=0,1$
$$
 e^{-6V m^6/h^6}\widetilde P_k\le P_k\le\widetilde P_k,
 \qquad
 e^{-6V m^6/h^6}\frac{\widetilde P_1}{\widetilde P_0}
 \le \frac{x_b^2\int B\,d\mu_\beta}{Z_0}
 \le e^{6V m^6/h^6}\frac{\widetilde P_1}{\widetilde P_0}.                 \tag{2}
$$
These relative bounds hold even when both original outcome probabilities are small. At $h=N^{-1/4}$, $6V m^6/h^6\le6(64\sqrt{8/3})^6/\sqrt N$. Thus an eventual uniform lower bound on the neutral fraction
$\widetilde P_0/(\widetilde P_0+\widetilde P_1)$ is necessary and sufficient for boundedness of this physical anomalous coefficient. The marks above $h$ have been removed from the measurement; the original three positive massive Pfaffians remain in the gauge sampling law.

The total success probability is at least $P_0=Z_0/\int G_3\,d\mu_\beta$. Its negative logarithm is at most $C V\beta^{-1/40}$ eventually: $G_3(m)\le p_m$ since $(1+v)^2(1+3v)\le(1+2v)^3$ for $v=m^2(1-u)/u\ge0$, with the zero case obtained by continuity, and the [bulk pressure comparison](massless_relative_pressure.md) applies since $m\le64\sqrt{8/3}/N$. This subextensive upper bound on negative log success does not supply a positive lower bound on the conditional neutral fraction.

### Bounds using two positive mass scales

The same ratio has a certificate without sampling individual marks. For $t>0$ use the unnormalized integrals
$$
 D(t)=\int_{q=0}G_3(t;U)\,d\mu_\beta,\qquad
 A(t)=\frac{8x_b^2}{3t^2}\int_{q=1}g(U)\,G_3(t;U)\,d\mu_\beta .
$$
Use endpoint values at $t=0$ defined by continuity at fixed cutoff. Then $D(0)=Z_0$ and $A(0)=x_b^2\int B\,d\mu_\beta$. On the support of $g$, dividing out $3t^2/8$ removes just the forced zero quartet. Both remaining integrands, apart from their positive weights, are products of increasing convex factors in $t^2$ by the [compensated mass convexity](compensated_massless_endpoint.md); the neutral product may include additional zero factors. Products of nonnegative increasing convex factors remain convex by the secant inequality, or by their nonnegative first and second derivatives on $t^2>0$.

For either $H=A$ or $H=D$, and $0<\rho<1$, convexity and monotonicity give
$$
 \frac{[H(\rho m)-\rho^2 H(m)]_+}{1-\rho^2}
 \le H(0)\le H(\rho m).
$$
Consequently, whenever $D(\rho m)>\rho^2D(m)$,
$$
 \frac{[A(\rho m)-\rho^2 A(m)]_+}{(1-\rho^2)D(\rho m)}
 \le\frac{x_b^2\int B\,d\mu_\beta}{Z_0}
 \le\frac{(1-\rho^2) A(\rho m)}{D(\rho m)-\rho^2D(m)}.                  \tag{3}
$$
The lower bound holds without the displayed strict condition. All quantities in (3) can be divided by the *same* positive $\int G_3(m)\,d\mu_\beta$ before evaluation: for the smaller mass this inserts only the ratio $G_3(\rho m;U)/G_3(m;U)$ and the explicit charge, detection and mass factors. A uniform bound for $A(\rho m)/D(m)$ and a fixed margin $D(\rho m)/D(m)-\rho^2>0$ bounded away from zero suffice at two physical scales. These conditions involve only the neutral and selected unit-charge readings.

The earlier [opposite terminal strengths](terminal_chiral_strength_and_index.md) reweight the index while preserving the product of opposite-chirality strengths, and the [small symmetric mass limit](small_mass_index_law.md) resolves the leading sector with a vanishing-mass error. Equations (1)–(2) instead give the exact detected unit-charge odds at strictly physical positive regulator masses and a cutoff-uniform relative comparison after suppressing hard marks. Establishing the required neutral fraction, or the two bounds in (3), in the interacting theory remains open.

Signed by OpenAI Codex, phase_review.
