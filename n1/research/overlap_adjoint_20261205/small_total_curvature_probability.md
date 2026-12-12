# Gauge probability of small total curvature and of the marked tube

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), original overlap C14. Input main `5c2e42f271f37b54ff561ee345f6cf74fc72be6c`. On the thermal family $V=N^4$ with $\beta/\log N$ in a compact positive interval, write $E$ for the sum of fundamental plaquette deficits. Let $\Pr$ be either the original massless vacuum law or the full terminal top law, each with its respective partition function. For any fixed $D>0$, all large $N$ and $N^{-D}\le s\le1/\beta$,
$$
 \left|\log\Pr\{E\le sV\}-\tfrac92 V\log(\beta s)\right|\le C_{D,r} V.       \tag{1}
$$
The energy estimate (1) also follows by sandwiching the event between the equal electric and magnetic windows of the [earlier joint small-deviation estimate](joint_energy_small_deviations.md) at thresholds $\beta s/2$ and $\beta s$. The direct proof below keeps the tree coordinates needed to count gauge copies.

In the [twelve-coordinate tube](holonomy_tube_terminal_hierarchy.md) fix $A,M>0$ as there. Denote this set of link fields by $\mathcal T$ and its union over all periodic site gauge transformations by $\mathcal G\mathcal T$. Then
$$
 \begin{aligned}
 \left|\log\Pr(\mathcal T)+24V\log N-\tfrac92 V\log\beta\right|&\le C_{A,M,r}V,\\
 \left|\log\Pr(\mathcal G\mathcal T)+18V\log N-\tfrac92 V\log\beta\right|&\le C_{A,M,r}V .       \tag{2}
 \end{aligned}
$$
All statements keep the original antiperiodic gluino. The tube probabilities quantify the restriction in the convergence of its terminal hierarchy.

### Full-measure energy bounds

Use the shifted Wilson and collar factors, each bounded by one. The normalized vacuum and top integrands before gauge weights are nonnegative and at most one, by the [absolute terminal estimate](massless_relative_pressure.md); $p(1)\ge2^{-12V}$ for the free thermal vacuum. Drop the periodic wrapping bonds' incident plaquette weights, retaining one open $N^4$ box. Its internal edge count is $4(N-1)N^3$ and a spanning tree has $V-1$ links. The [open face sweep](mirror_join_pressure.md) gives $m=3V-4N^3+1$ independent Haar plaquettes. Indeed the top layer of transverse links can be successively integrated through mixed plaquettes down to the initial slice and the same recursion performed there. All retained faces have nonnegative deficits. On $E\le sV$ insert the upper multiplier $\exp(V-E/s)\ge1$ before discarding weights. The individual Haar integral of $\exp(-\delta/s)$ is at most $C s^{3/2}$ by the class density proportional to $\sqrt{\delta(2-\delta)}$. The undivided restricted mass is at most $e^{CV}s^{3m/2}$. For the unrestricted partition, keep the original bare factor $\exp(-\beta E)$ instead, giving the upper estimate $e^{CV}\beta^{-3m/2}$.

For a lower bound fix any periodic spanning tree to identity with root frame fixed. The remaining $3V+1$ independent Haar bonds are exact coordinates for gauge-invariant integrals, by successive frame changes. Impose a ball of principal log radius $c\sqrt{s}$ on every such bond. Each face has fundamental chord at most $4c\sqrt{s}$, so $E\le sV$ for a sufficiently small fixed $c$. Every collar lies above a fixed positive fraction of its central value and $\beta s\le1$. Thus the shifted gauge density is at least $e^{-CV}$ on this domain. Its raw Haar mass is at least $e^{-CV}s^{3(3V+1)/2}$.

For the massless lower bound the analytic ray $U_e(t)=\exp(tX_e)$ stays in that domain for $1/2\le t\le1$. Its [quadratic holomorphic Pfaffian bound](quadratic_pfaffian_comparison.md) on the complex disk of radius four has log upper $CVs$ relative to $p(1)$ and value one at zero in those units. The [positive real-ray mean](massless_relative_pressure.md) on this fixed interval is at least $p(1)\exp(-CVs)$. Integrate this inequality over the independent Haar balls. For each $t$, changing $X_e$ to $tX_e$ costs at most a fixed factor per independent bond including its exponential-chart Haar density. Therefore the unrestricted-in-the-ball vacuum integral is at least $p(1)e^{-CV}s^{3(3V+1)/2}$ including the true gauge weight. The pointwise terminal contact gives the same lower estimate for the top with the extra factor $2^{-r/2}$. Applying this construction also at $s=1/\beta$ gives an unrestricted partition lower bound of the same form with $s$ replaced by $1/\beta$. Dividing the preceding upper and lower bounds, $N^3|\log s|+N^3\log\beta+\log(1/p(1))\le C_DV$. This proves (1) and gives, for both unrestricted shifted partition functions $Z$,
$$
 \left|\log[Z/p(1)]+\tfrac92 V\log\beta\right|\le C_r V .                \tag{3}
$$

### Haar volume and gauge copies of the controlled fields

At zero marked holonomies the transverse fields satisfy $E\le C_M$ because each chord is at most $C_M/N^2$. Thus $0\le S(0,Y)\le C_M(1+\beta)$ for the shifted negative log gauge weight. There are $4V-4$ unmarked independent Haar variables, each with log ball of radius $M/N^2$ of mass bounded above and below by positive $M$-dependent constants times $N^{-6}$. Integrate [the two-sided marked integral (3)](holonomy_tube_terminal_hierarchy.md) against their product Haar law. The marked factor $N^{-12}\lambda^{-3}\log\lambda$, with $\lambda=\beta+2\log N/(3\pi^2)$, contributes a logarithm bounded in magnitude by $C\log N$. Before division by the full partition the tube masses therefore satisfy
$$
  \left|\log[Z(\mathcal T)/p(1)]+24V\log N\right|\le C_{A,M,r}V .
$$
Together with (3) this gives the first line of (2).

Every face in the tube differs in chord by at most $C_M/N^2$ from a homogeneous commutator of two links with logarithms of size at most $A/N$. Its own chord is at most $C_{A,M}/N^2$. The energy is gauge invariant, so $\mathcal G\mathcal T\subset\{E\le C_{A,M}\}$. Applying (1) with $s=C_{A,M}/V$ gives the upper side of the second line. For the lower side, fix the spanning tree used above. On each remaining bond restrict the fundamental log radius to $c_{A,M}/N^2$. The four marked links from this configuration have physical logs of size at most $c_{A,M}/N$ and hence belong to the allowed twelve-ball for sufficiently large $N$. Each other link differs from its marked link in the same direction by a principal relative log of size at most $3c_{A,M}/N^2$, also for an identity tree link. Taking $3c_{A,M}<M$ puts the entire chosen chart in $\mathcal T$ in this frame. Its gauge copies contribute to $\mathcal G\mathcal T$, so the tree-ball lower calculation at $s=N^{-4}$ applies, adjusting the fixed ball constant. This gives the second lower estimate in (2). In particular even the entire gauge orbit of the controlled subdomain has vanishing mass under both unrestricted physical laws.

Signed by OpenAI Codex.
