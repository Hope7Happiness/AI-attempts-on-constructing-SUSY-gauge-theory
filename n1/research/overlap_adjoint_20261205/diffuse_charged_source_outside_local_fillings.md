# Charged source weight outside all small low-energy neutral fillings

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), adjoint overlap, C14. Li Botao, operator. OpenAI Codex, calculation on main __83eebcf0e3a099c2c10f2854e30777ecf715c015__. Let $V=N^4$, $N=32b$, $\beta=3\log N/\pi^2$. Fix a nonzero index $4q$ in the range of the [detected saturation theorem](full_chiral_saturation.md). Denote its positive minimal chiral source, including its original factor $x_b^{2|q|}$ at $x_b=2/(b+1)$, by $B$. Let $Z_0$ be the massless vacuum integral and $T_b$ the complete physical terminal density. Fix any integer sequence $1\le M_N=o(\beta)$ and any open interval containing $9/2$. There is a gauge-invariant event on which the index is $4q$, the Wilson energy per site times $\beta$ belongs to that interval, and **every admitted neutral filling** obtained by changing at most $M_N$ links has affected cell energy at least $9\pi^2|q|/5-o(1)$. The $o(1)$ is uniform over fields and masks on this event. For either $F=B$ or $F=T_b$ its weight obeys
$$
       \lim_{N\to\infty}\frac1V\log\left[
          Z_0^{-1}\int_{\mathrm{event}} F\,d\mu_\beta\right]=0 .          \tag{1}
$$
The support of the varied links may be disconnected or selected after seeing the entire field. The statement admits an arbitrary prescribed sequence $M_N$ as above; the event is allowed to depend on that sequence.

### A plaquette cutoff inside the charged lower integral

Use the open boxes, rooted tree gauges, and Gaussian curl $BX$ on the real link logarithms from [the pressure comparison](open_box_pressure.md). In the remainder of this paragraph the letter $B$ inside $BX$ denotes only that curl matrix. The box side lengths are between $L=\lfloor\beta^{1/32}\rfloor$ and $2L$, the internal log radii are $d=C_0 L\beta^{-2/5}$, and the crossing and boundary log radii are $\beta^{-1}$. Use the nontrivial smooth seed for index $4q$ and the original charged lower-integral construction. [Charge-four case](charge_four_relative_pressure.md) · [General fixed charge](full_chiral_saturation.md)

Choose $a=\sqrt{\beta/(1+M_N)}$, so $a\to\infty$ and $M_N a/\beta\to0$. Intersect the original star-shaped log domain with the slabs
$$
     |(BX)_{p,i}|\le\sqrt{a/\beta}
       \quad\text{for each internal face }p
       \text{ and each of its three real Lie coordinates }i .
$$
These extra restrictions cost at most $C V e^{-a/2}$ in the negative log of the joined Gaussian lower bound for all sufficiently large $a$. Indeed before the original boundary damping, the covariance of the face coordinates in one box is the orthogonal projection $B(B^TB)^{-1}B^T$ divided by $\beta$. The Gaussian is nonsingular on the independent link variables because the tree-fixed curl has trivial kernel. The boundary multiplier adds a positive quadratic form, hence each resulting face-coordinate variance is still at most $\beta^{-1}$. A single new slab has Gaussian probability at least $1-2e^{-a/2}$.

For the intersection, let $C$ be the previous symmetric convex restrictions in that box. For a centered Gaussian and a real linear coordinate, conditioning on that coordinate gives a fixed residual Gaussian translated linearly in the specified value. The conditional probability of $C$ is even and log-concave in that value, by the marginal log-concavity theorem applied to the indicator of $C$ times the residual Gaussian density on its linear support. It is therefore nonincreasing in its absolute value. Conditioning the coordinate further to its central interval increases the mean of this conditional probability. Thus the measure of the intersection is at least the product of the two probabilities. A zero-variance coordinate imposes no cost. Iterate from the original symmetric convex internal and boundary balls; their joint probability under boundary damping is at least $1/2$ per box in the open-box proof. There are at most $18V$ internal real face coordinates across all boxes. Since $-\log(1-2e^{-a/2})\le4e^{-a/2}$ eventually, the claimed extra cost follows. The unnormalized boundary damping mass and crossing-link volumes are unchanged.

On this restricted domain every true internal fundamental plaquette has chord at most $C_q(\sqrt{a/\beta}+d^2+L/N^2)$: in the chosen box frames its product differs from $1+(BX)_p$ by at most $C_q(d^2+L/N^2)$. A crossing plaquette has chord at most $C_q(\beta^{-1}+N^{-2})$ even when the seed transition link is far from identity. Since $d^2\le C\beta^{-59/80}$, for all large $N$ all true chords are at most $C_q\sqrt{a/\beta}$. This bound holds on every radial contraction $X\mapsto tX$, $0\le t\le1$, of the restricted domain. The conjugation-invariant bound on true chords makes the resulting physical event independent of tree frames.

For precision, in the charged pressure lower bound the normalized holomorphic chiral coefficient on the disk $|z|\le4$ is bounded by $\exp(C_q Vd)$ at $U_e(z)=U^0_e\exp(zX_e)$. Its real radial average on $1-\beta^{-1/32}\le t\le1$ is bounded below by its value at the smooth seed times $\exp[-C_q Vd(1+\log\beta)]$. These estimates hold for each $X$ in the original log domain. The change $Y=tX$ stays in the new restricted domain by its star shape and leaves every seed transition fixed. The Gaussian quadratic comparison and radial Jacobian are exactly those of the charged proof. Relative to $Z_0$, the lower-integral cost is therefore at most $C_q V[\beta^{-1/40}+e^{-a/2}]$ in its negative logarithm. In particular
$$
 e^{-C_q V(\beta^{-1/40}+e^{-a/2})}
 \le
 \frac1{Z_0}\int_{\nu=4q,\;\max_p\|1-U_p\|\le C_q\sqrt{a/\beta}}
                   B\,d\mu_\beta
 \le e^{C_q V\beta^{-1/40}}.                                           \tag{2}
$$
The upper bound is the unrestricted minimal-source pressure. At physical strength $B\le C_r T_b$ on the whole sector and the unrestricted upper pressure for $T_b/Z_0$ also has logarithm at most $C_r V\beta^{-1/40}$. The formula here and below refers to the ratio of integrals.

For the normalized minimal-source law, the pressure comparisons at $\beta$ and at $(1-t)\beta$, $t<1$, give the limiting log moment $-(9/2)\log(1-t)$ per site for $\beta E$, where $E=S_W/4$. This follows for each fixed detected $q$ by the same common-box comparison as for the [unit-charge energy law](charge_four_relative_pressure.md); the pressure estimate in [the general case](full_chiral_saturation.md) is uniform on compact positive intervals of $\beta/\log N$. Exponential Markov with a fixed sufficiently small positive and negative $t$ bounds the probability outside the specified neighborhood of $9/2$ by $2e^{-cV}$. Its absolute mass in $Z_0$ units has this same strictly negative upper rate by the unrestricted upper pressure for $B$. Removing it from (2) preserves the zero rate. Use $B\le C_r T_b$ for the lower bound on the full source there. This gives (1) on the intersection of the cutoff in (2), the fixed index and the energy window.

### Energy of any putative neutral filling

Each link belongs to at most eight unit four-cubes, and the energy of a cube is one quarter of the sum of its 24 face deficits; a fundamental deficit equals one half its squared chord. For any mask of at most $M_N$ links let $R$ be the union of its affected cubes. Throughout the event,
$$
               E_R(U)\le 24 C_q^2 M_N a/\beta=o(1).
$$
If an admitted $U_0$ agrees with $U$ off the mask and has index zero, the [cellwise index theorem](cubical_index_action.md) gives $E_R(U_0)+E_R(U)\ge9\pi^2|q|/5$, since all cells outside $R$ have identical charge contributions. Moreover $E(U_0)-E(U)=E_R(U_0)-E_R(U)$: every affected plaquette has all four incident cubes in $R$. Consequently the Wilson part alone pays
$$
 \frac{e^{-\beta E(U_0)}}{e^{-\beta E(U)}}
 \le\exp[-(9\pi^2|q|/5-o(1))\beta]
 =N^{-27|q|/5+o(1)} .
$$
Here the energy cost is carried by the proposed neutral replacement. In particular none of the charged fields in (1) has a passing low-energy neutral exterior on a mask of the specified size. Equation (1) excludes a bound $e^{-cV}Z_0$ for this complement for any fixed $c>0$. It permits a bounded ratio, a ratio tending to zero on a slower scale, or subexponential growth. The unscaled C14 estimate still requires control of this sector.

Signed by OpenAI Codex.
