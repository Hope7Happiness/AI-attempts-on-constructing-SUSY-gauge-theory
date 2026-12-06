# The full charged source through an exact neutral quartet

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), adjoint overlap, C14. Li Botao, operator. OpenAI Codex, derivation on __83eebcf0e3a099c2c10f2854e30777ecf715c015__. At $V=N^4$, $\beta=3\log N/\pi^2$, fix the maximum size $M_0$ of a connected set of fine links. Let $\mathcal U_q$ be the union over such masks of the index-$4q$ fillings, $q\ne0$, whose exterior has a neutral completion anywhere on the small noisy transverse smooth or [Gaussian-dressed quartet family](distributed_dressed_quartet_openings.md), including its gauge saturation. There is **no lower bound on its first singular value**. With the original physical top density $T_b$ and the unmodified massless vacuum integral $Z_0$,
$$
 \limsup_{N\to\infty}
 \frac{\log[Z_0^{-1}\int_{\mathcal U_q}T_b\,d\mu_\beta]}{\log N}
 \le 10-\frac{57}{5}|q| .                                                \tag{1}
$$
For unit charge the exponent is $-7/5$. This includes unboundedly many possible positions of the original mask, arbitrary values on it, all orders of the physical terminal source and every protected or accidental outgoing kernel. The neutral comparison may vanish at every proposed reference before any links are varied. The estimate at an exterior uses the full conditional gauge integration on an enlarged mask. The normalized mass of exteriors outside the specified class is not determined by (1).

### Uniform numerator at any neutral quartet size

Let $P$ project onto the four low complex slots at the neutral reference $D_0$, let $\sigma$ be their common singular value and let $p_h$ be the product of square roots of the other singular values. On these families $\sigma\le C/N$ and the other singular values exceed $g/N$. Cutting any fixed-size set of links gives $D'=D_0+KHK$ for another admitted filling, with $K$ the localized positive diagonal weight and $\|H\|+\|K\|_{\rm HS}\le C$. This estimate and the [hard-to-terminal row bound, equation (4)](gaussian_charged_polynomial_boost.md) stay uniform for disconnected sets with the same size bound; their proofs sum fixed single-link endpoint contributions and bound the actual outgoing rows by their fixed site amplitude $b^{-2}$.

Choose $0\le\gamma\le1$. In the [contact-subtracted two-strength determinant](charged_full_source_unequal_strengths.md) put the excess strength $x_+=N^{2\gamma}$ and opposite strength $x_-=x_b^2/N^{2\gamma}$, where $x_b=2/(b+1)$ and $N=32b$. For $\gamma=0$ one may take $x_+=1/2$, $x_-=2x_b^2$ throughout; the constants absorb this factor. The argument needs only the following hard mixed estimate for the given $\gamma$ at the reference:
$$
 \|K(D_h^{-1}+P)Q^*\|+\|Q(D_h^{-1}+P)K\|\le C N^{-\gamma}.
                                                                         \tag{2}
$$
Here $D_h^{-1}$ vanishes on $P$, and $Q$ is the actual outgoing terminal coisometry. On the specified families (2) holds at $\gamma=1$ for every outgoing $Q$. The hard site-column bound, extended low-mode site bound, and fixed physical hard gap are used as in the cited determinant estimate.

For positive $\sigma$ the [polynomial proof at large chiral strength](gaussian_charged_polynomial_boost.md) bounds the hard block's trace-norm deviation from identity by a common constant: $(2)$ pays the largest factor $\sqrt{x_+}=N^\gamma$ in a mixed term. The terminal hard skew block costs $x_b\|D_h^{-1}-1+P\|\le C$. The norm of the remaining rank-four skew term is at most
$$
 C\sigma^{-1}(N^{-2}+N^\gamma)(N^{-2}+x_b N^{-\gamma})
 \le C/(N\sigma) ,
$$
since $\gamma\le1$. Its determinant costs at most $C[1+1/(N\sigma)]^4$ by the rank-four polynomial bound. Undoing the Pfaffian square and multiplying by the actual $p_0(U_0)=p_h\sigma^2$ before taking a limit therefore bounds the boosted undivided density by $C p_h(\sigma+N^{-1})^2$.

At $\sigma=0$ the two chiral parts of $P$ each contain one quaternionic line. Choose a skew-adjoint unitary $J$ on $P$ interchanging these lines with $J^2=-1$. In the determinant only, replace the zero block by $(1+\sqrt{s^{-2}-1}\,J)^{-1}$ for $0<s<1$. Its four singular values are $s$, its inverse minus one is purely chiral off diagonal, and the hard block is unchanged. Denote this invertible matrix by $D_s$. At fixed $N$ it tends to $D_0$, and its determinant has absolute value $p_h^2s^4$. Use $D_s+KHK$ as the auxiliary outgoing matrix. The factorization and bounds just used apply to the same $K,H,Q$ with $s$ in place of $\sigma$.

To justify the limit beyond unit strength, let $X$ act by $x_\pm$ on the terminal chiralities and let $L,R$ be the two rectangular maps in [equation (4)](charged_full_source_unequal_strengths.md). At the chosen strengths $1-X$ is invertible. Block elimination gives the exact polynomial evaluation
$$
 \det D_s\,
 \det[\operatorname{diag}(1,1-X)+L D_s^{-1}R]
  =\det(1-X)\det[D_s+KHK+Q^*X(1-X)^{-1}Q].
$$
The right side converges at fixed cutoff to its value at the actual outgoing $D'$. The modulus of that value is the squared centered Pfaffian there by the continued contact identity. No auxiliary index, source selection rule, locality of the auxiliary low perturbation or inverse at $s=0$ is used. The upper bound on the square root passes to the limit and costs $C p_h/N^2$ at the zero. Apply the chiral degree law only to the **actual** $D'$, where reversing the two strengths back to $x_b,x_b$ costs $(x_b/x_+)^{2|q|}$. Restoring the bounded physical contact gives, including $\sigma=0$,
$$
 T_b(U')\le C p_h(\sigma+N^{-1})^2 N^{-(2+4\gamma)|q|}
          \le C p_h N^{-2-(2+4\gamma)|q|}.                              \tag{3}
$$
For the smooth family the same hard mixed estimate at $\gamma=1$ follows from the dressed elliptic argument with identity cell corrector. All constants are uniform on the specified families.

### The denominator and the count of exterior fibers

Split at $\sigma=V^{-1}$. If $\sigma\ge V^{-1}$, the local trace bound $\|KD_0^{-1}K\|_1\le C(1+1/(V\sigma))\le C$ follows from the two extended low legs and bounded hard site columns. On the product of real mask balls of radius $c/\sqrt\beta$ the actual vacuum density is bounded below by $c' p_h\sigma^2\ge c' p_h/V^2$. This is the [true neutral ball estimate](gaussian_charged_polynomial_boost.md). Its Haar and gauge costs have logarithm $o(\log N)$ relative to the reference gauge density $w(U_0)$.

If $0\le\sigma\le V^{-1}$, the [distributed opening theorem (1)–(3)](distributed_dressed_quartet_openings.md) provides at least $\theta V$ extra links $e$ outside the original mask for which the integral over a true neutral ball in the enlarged mask is bounded below by
$$
 w(U_0)\,p_h\,(\beta V^2)^{-1}\exp[-o(\log N)] .
$$
For either class the fixed set of varied links now has size at most $M_0+1$. Mark each enlarged exterior whenever it has a low reference with the stated opening on that particular extra link. Choose any one such reference for the fiber comparison. All admitted charged fillings of this enlarged exterior have the numerator (3) with that same $p_h$. The [local charge inequality (2)](local_index_change_probability.md) uses the sum of affected unit cells and still holds for a disconnected mask: cell contributions outside that union coincide, and each varying plaquette contributes its whole deficit inside. The uniform reference energy in those cells is at most $C_{M_0}[(1+\log\beta)/\beta+N^{-2}]$. Thus the gauge supremum on the charged fiber, divided by $w(U_0)$, costs at most $\exp[-9\pi^2\beta |q|/5+o(\log N)]$, including the finitely many collar factors. Measurable existence of each qualifying reference follows by finite-dimensional projection in the completed Haar measure.

Dividing (3) times that gauge bound by the true fiber vacuum lower bound cancels $p_h$. The resulting conditional power of $N$ is $6-(37/5+4\gamma)|q|+o(1)$, since $V^2=N^8$ and $\log\beta=o(\log N)$. The case $\sigma\ge V^{-1}$ obeys the same bound on the original mask. In the other case sum the enlarged-exterior indicators over the extra links and divide by $\theta V$ to dominate the original event. Integration over the exterior leaves at most $4V/(\theta V)$ times the common conditional bound in units of $Z_0$. There are at most $C_{M_0}V$ original mask placements. The resulting exponent is $10-(37/5+4\gamma)|q|$; $\gamma=1$ proves (1). For other reference classes the same implication holds when the displayed hard, low, true-opening and action estimates are supplied with that $\gamma$. For unit charge the exponent is negative as soon as $\gamma>13/20$.

The [original terminal-word majorization](terminal_normalization_equivalence.md) gives (1) for the absolute readings of each bounded physical word with its fixed row constant and bounded gauge spectators.

For the specified smooth and dressed families the absolute size of the exhibited exterior set admits a stronger elementary estimate. In the chosen trivialization each of their two fixed sequences of central fields varies by at most $C/N$ on each link over the compact physical parameter ball. The remaining allowed noise has that same radius. A product mesh of the site gauge group at chord spacing $1/N$ has at most $(CN)^{3V}$ elements; replacing a rotation by a mesh point changes its link action by at most $2/N$. In each resulting chart at least $4V-M_0$ links belong to balls of Haar mass at most $(C/N)^3$. There are at most $C_{M_0}V$ mask locations. Bounding $T_b$ by one and each plaquette weight by its maximum, the [original vacuum pressure](massless_vacuum_pressure.md) gives
$$
 \log\!\left[Z_0^{-1}\int_{\mathcal U_q}T_b\,d\mu_\beta\right]
 \le -9V\log N+\tfrac92 V\log(1+\beta)+C V+C_{M_0}\log N .
$$
This volume estimate bounds the integrated mass of those particular exteriors. The determinant and opening arguments additionally compare the numerator and the true vacuum **at fixed enlarged exterior**, including at an exact neutral zero. The conditional estimate applies under its stated operator, action and opening hypotheses independently of the size of a mesh covering the reference class. Neither argument bounds the source on general exteriors.

Signed by OpenAI Codex.
