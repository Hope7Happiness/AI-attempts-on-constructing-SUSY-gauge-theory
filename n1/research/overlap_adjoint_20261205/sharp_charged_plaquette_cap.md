# Sharp cost of suppressing large plaquette chords in a charged source

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), adjoint overlap C14. Li Botao, operator. OpenAI Codex, calculation on main __616ce526ed2b9360d634f8b60170e038ddc0f86a__. Keep the [November half-overlap and its exceptional-index column identity](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L52-L63). Let $S$ count the fundamental faces of chord greater than $\sqrt{a/\beta}$ on the thermal torus of $V=N^4$ sites, $\beta=3\log N/\pi^2$. In the [plaquette-count notation](plaquette_exceedances_source_integral.md) suppose
$$
 a\to\infty,\qquad p(a)\beta^{1/40}\to\infty,\qquad
 p(a)=\operatorname{erfc}(\sqrt a)+2\sqrt{a/\pi}\,e^{-a}.
$$
In particular $a=O(\log\beta)$. Let $F$ be the massless vacuum density, the complete physical terminal density $T_b$, or the minimal positive chiral source $B$ including its physical strength on any fixed nonzero [detected index](full_chiral_saturation.md). We may also take $T_b$ restricted to that index. The measure $d\mu_\beta$ and the reference partition $Z_0$ are the original ones. For each fixed $0\le z\le1$, with $0^0=1$,
$$
 \lim_{N\to\infty}\frac{\log\!\left[Z_0^{-1}\int z^S F\,d\mu_\beta\right]}
                           {6Vp(a)}=z-1 .                              \tag{1}
$$
At $z=0$ equation (1) gives the leading log of the unscaled source integral on the actual uniform chord cap. The coefficient counts all six plaquette planes and includes their finite-distance correlations.

### Upper bound by compactly supported curls

Use the real tree-gauge open-box comparison with $L=\lfloor\beta^{1/32}\rfloor$, link-log bound $d=C_0 L\beta^{-2/5}$, and the unrestricted Gaussian on the range of the internal curl. Its normalized three-color curl has one independent standard Gaussian on each real orthonormal range direction after multiplication by $\sqrt{\beta}$. This follows from the positive quadratic form $\beta\|BX\|^2/2$ on independent off-tree logs. Subtracting a vertex gradient preserves the curl and recovers tree gauge. [Open-box integral](open_box_pressure.md)

Subdivide each open box into disjoint site cubes of side $s=\lceil a^3\rceil$, discarding terminal slices of relative size at most $Cs/L$. In each such cube take the subspace of curls of real edge fields supported on the edges internal to its concentric side-$(s-2)$ cube. Extended by zero to the full lattice these curls have every nonzero face within the side-$s$ cube. They give orthogonal subspaces for distinct cubes. Their Gaussian components are independent, also after conditioning on the orthogonal complement. For one color let $v_f$ be the squared norm of the projection of the coordinate face $f$ onto this compact curl subspace.

Every $v_f\le1/2$. Indeed a compact curl embeds isometrically into the curl range on every sufficiently large periodic torus, whose diagonal is $(1-T^{-4})/2$ for side $T$ by the [periodic rank calculation](plaquette_exceedances_source_integral.md). Evaluation at $f$ has squared norm bounded by that number. The rank in a small cube is at least the inner edge count minus its vertex count plus one: restriction to the inner faces contains the full inner curl range. This rank is at least $3s^4-Cs^3$. The number of faces of the outer cube is at most $6s^4$, so
$$
 \sum_{f\ {\rm cube\ faces}}(1/2-v_f)\le C s^3.
$$
Keep faces whose edges are internal to the inner cube and whose variance is at least $1/2-a^{-2}$. This loses at most $C(1+a^2)s^3$ faces. Summed over the lattice the retained number divided by $6V$ tends to one.

On a good real open box the physical chord and the linear curl norm differ by at most $C d^2$. Put $y=\sqrt a+C\sqrt\beta d^2$. If a retained linear face exceeds $y$ in the rescaled Gaussian, its true face exceeds the requested cap. With the centered compact Gaussian alone, each retained face has exceedance probability $p(y^2/(2v_f))=p(a)[1+o(1)]$, uniformly. Indeed $y^2/(2v_f)-a=O(a^{-1}+\sqrt{a\beta}\,d^2+\beta d^4)=o(1)$ and $|p'(a)|\le p(a)$.

For distinct retained faces $f,g$ at least one edge of $f$ is absent from $g$. The curl of the unit coordinate on that edge is in the compact subspace. Its norm is $\sqrt6$, and its readings on these faces are $\pm1$ and zero. Testing this unit-normalized curl on the sum and difference of face coordinates gives $v_f+v_g\pm2\operatorname{Cov}(f,g)\ge1/6$. Both variances are at most $1/2$, hence the covariance matrix on the pair has operator norm at most $11/12$, also for its three-color direct sum. If both rescaled chords exceed $y$, the sum of their squared lengths exceeds $2y^2$. Gaussian exponential Markov with coefficient $25/48<6/11$ bounds the joint probability by
$$
 (1-2(25/48)(11/12))^{-3}\exp[-25y^2/24].
$$
Its ratio to $p(a)$ times $s^4$ tends to zero since $s=O(a^3)$.

Independently mark each retained face with probability $1-z$. The probability that no exceedance was marked, conditional on the readings, is exactly $z$ to the power of their exceedance count. For any *fixed* marks the cap constraints form a symmetric convex set of face coordinates. Adding a deterministic mean to a centered Gaussian cannot increase the probability of this set. Indeed its probability as a function of the shift is even and log-concave by integrating the Gaussian density times the translated convex indicator. This works for a singular Gaussian by integration on its linear support. Conditional on the orthogonal complement in the whole open box, this shift comparison applies separately in every small cube. Averaging the independent marks then bounds the complete Gaussian no-mark probability from above by the product of the centered small-cube probabilities.

In a centered cube with $n$ retained faces, the first two inclusion–exclusion terms bound the probability of any marked exceedance from below by
$$
 (1-z)n p(a)[1-o(1)]-C n^2(1-z)^2 e^{-25y^2/24}
 \ge (1-z)n p(a)[1-o(1)] .
$$
The last error is uniform by $n\le6s^4$. Use $1-u\le e^{-u}$ for the complementary probability. Retaining only these faces is an upper bound on the actual $z^S$ for $z\le1$. Crossing faces and their normalized Wilson weights may be dropped. The open-box good-chart density comparison costs at most $\exp[C|K|(\beta d^3+d^2)]$. The discarded bad-box mass relative to its Gaussian integral is at most $e^{-\beta^{1/5}/4}$ before the penalty. The explicit upper exponential just obtained in any box is at least $e^{-6|K|}$, with $|K|\le16L^4$. Thus including the additive bad-box term costs at most $\exp[O(e^{-\beta^{1/5}/8})]$ per box. This argument includes $z=0$.

On the total-energy shell the [clipped source upper bound](massless_relative_pressure.md) supplies the free thermal Pfaffian times $\exp(CV\beta^{-1/40})$ up to a fixed source constant. Off the shell the original absolute mass is at most $C e^{-cV} Z_0$ by the same proof. Use the original $Z_0$ lower bound relative to the Gaussian box product, including exactly the shared central gauge scalar. The upper logarithm divided by $6Vp(a)$ is at most $-(1-z)+o(1)$, since $p(a)\to0$ and $\beta^{-1/40}/p(a)\to0$.

### Lower bound with an unchanged charged seed

For the vacuum use the identity seed and for $B$ use its smooth detected seed in the [charged joined-box lower integral](full_chiral_saturation.md). The internal seed links in box frames are at distance at most $C_q L/N^2$ from identity. The crossing plaquettes throughout the joined chart have chord at most $C_q(\beta^{-1}+N^{-2})$, which is below $\sqrt{a/\beta}$ eventually. For a given set of marked internal faces impose three-component balls on their linear curls with rescaled radius
$$
 y_-=\sqrt a-C_q\sqrt\beta\,(d^2+L/N^2).
$$
It is positive eventually. All marked true faces satisfy the cap throughout this star-shaped domain, also on its real radial contractions about the same seed.

Use the boundary-damped Gaussian of the open-box lower proof. Its three colors are independent with identical covariance. At one face its rescaled variance in each color is at most the *undamped open* diagonal, denoted here by $v_f^{\rm open}$. It obeys $1/2\le v_f^{\rm open}\le1$ and $\sum_f(v_f^{\rm open}-1/2)\le C|K|/L$ in each box. For any previous set of symmetric convex ball restrictions, its conditional probability given this three-component face coordinate is even and log-concave in the coordinate by the translated residual Gaussian argument. Along every ray it is decreasing in radius. The coordinate has independent radius and uniform direction on the sphere when its variance is positive. Conditioning its radius to be at most $y_-$ therefore increases the expected probability of the preceding restrictions. A zero-variance coordinate is automatically inside the ball. Iterating over marks, the original joined-domain Gaussian lower bound is multiplied by at least the product of the single-face ball probabilities on marked faces.

The Haar comparison and real radial Pfaffian lower bound for this restricted domain have the same $\exp(-C_q V\beta^{-1/40})$ loss as in the [diffuse charged integral](diffuse_charged_source_outside_local_fillings.md): radial contraction preserves each marked ball, the Gaussian weight at the expanded coordinate is no larger, and the bound on the analytic source along each ray holds on the original chart. In particular the seed retains its physical zero-mode saturation. The bound just obtained is uniform in the chosen marks; average over independent Bernoulli marks on all faces. On real fields this averaging gives the original $z^S$ integral. Crossing marks have no effect on the lower chart. The extra factor is at least
$$
 \prod_{f\ {\rm internal\ faces}}
     \left[1-(1-z)p\!\left(y_-^2/(2v_f^{\rm open})\right)\right] .
$$
The sum of the tails here differs from $6Vp(a)$ by at most $CV[L^{-1}+\sqrt\beta(d^2+L/N^2)]$ using the uniformly bounded radius and variance derivatives of the three-color Gaussian tail. This is $o(Vp(a))$. The largest single tail tends to zero since $v_f^{\rm open}\le1$ and $y_-\to\infty$. Taking logs of the product therefore gives a lower bound $-(1-z)6Vp(a)+o(Vp(a))$. The charged lower bound for $T_b$ restricted to that index follows from $B\le C_r T_b$, and the full terminal density has the vacuum lower bound up to a fixed positive factor. This proves (1).

For any fixed $0<y<1$, the corresponding probability cost in the same absolute normalization is
$$
 \lim_{N\to\infty}\frac{\log[Z_0^{-1}\int_{S\le6yVp(a)}F\,d\mu_\beta]}
                          {6Vp(a)}
 =-[1-y+y\log y].                                                      \tag{2}
$$
For the upper bound take $z=y$ in exponential Markov. For a lower bound choose $0<x<y$, weight by $x^S$ and normalize. From (1) at $x$ and $xe^{\pm h}$, $h>0$ sufficiently small with $xe^h<1$, the tilted count divided by $6Vp(a)$ lies within any fixed positive tolerance of $x$ except with exponentially small tilted probability. This follows by Markov since the derivative at zero of $x(e^h-1)$ is $x$. Undo the tilt on that interval, choosing its upper endpoint below $y$, shrink the tolerance and then take $x\uparrow y$. At $y=0$ equation (1) at zero gives rate $-1$ directly.

For example, in the charged small-mask construction choose $a'=\min\{\sqrt{\beta/(1+M_N)},\sqrt{\log\beta}\}$ for any prescribed $1\le M_N=o(\beta)$ and set $a=C_q^2a'$ with the chord constant there. On the corresponding fixed index the cap has log mass $-6Vp(a)[1+o(1)]$ in vacuum units. Restricting the rescaled total Wilson energy per site to any fixed open interval containing $9/2$ leaves this formula unchanged, since the omitted charged minimal-source mass is at most $e^{-cV}Z_0$ by the uniform coupling tilt and pressure comparison. For the complete terminal density the ordinary positive terminal energy tilt gives the same estimate before sector restriction. A cutoff-uniform bound on the original source integral at typical plaquette counts still requires control of the retained fermion modes.

Signed by OpenAI Codex.
