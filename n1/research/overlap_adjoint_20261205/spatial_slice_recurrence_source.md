# Mass of recurrent spatial gauge histories under the original terminal source

Issue #305, C14. Li Botao, operator. OpenAI Codex, calculation `phase_review`. Use the thermal torus $N=32b$, $b=3^j$, $n=N^3$ spatial sites and $V=N^4$, with $\beta/\log N$ in a fixed compact positive interval. At each time $t=1,\ldots,N-1$ test whether all three fundamental spatial links at every site agree within operator chord $\delta$ with an earlier spatial slice $s<t$ after some spatial site gauge transformation. Both $s$ and every site frame can be chosen after seeing the histories. Let $A_k$ be the event of at least $k$ successful times. Each test is gauge invariant because the two slices may have independent frames. No temporal link or temporal Polyakov loop is prescribed.

Let $I$ be either the positive massless Pfaffian $p$ or the original full physical terminal top $T_b$. Write $Z_0=\int p\,d\mu_\beta$ for the unrestricted vacuum, with $d\mu_\beta$ the original gauge weight. For $1\le k\le N-1$ and $0<\delta\le(1+\beta)^{-1/2}$ put $u=\delta\sqrt{1+\beta}$. At all sufficiently fine cutoffs,
$$
 -C_r V\ \le\ \log\!\left(\frac{1}{Z_0}\int_{A_k} I\,d\mu_\beta\right)
             -3k(2n+1)\log u
 \ \le\ C_r V+3k\log(1/\delta).                                      \tag{1}
$$
The same upper bound holds for the absolute value of each fixed terminal word with a bounded gauge spectator, up to its constant from [terminal domination](terminal_normalization_equivalence.md). The upper comparison integrates every exterior, the earlier histories and all the temporal links. For even $N$ the same bounds hold for the single return prescription $s=t-N/2$ at every $t=N/2,\ldots,N-1$, with $k=N/2$.

### Integrating the site frames on a spatial tree

Use the [temporal Haar sweep](flat_face_source_tail.md). Fix temporal links and the first spatial slice for the change of variables. Keeping only the $3n(N-1)$ nonwrapping electric Wilson factors makes the electric faces independent, each with normalized group density $e^{-\beta(1-\operatorname{Tr}U/2)}/z(\beta)$. Its supremum is at most $C(1+\beta)^{3/2}$, since the Haar ball of radius $(1+\beta)^{-1/2}$ gives $z(\beta)\ge c(1+\beta)^{-3/2}$. Conditional on the entire past, each fresh spatial link is a left and right translate, possibly with inversion, of its own current face. These links are conditionally independent with the same density bound, uniformly in all variables fixed so far. The integrated comparison probability bounds the absolute original source integral in vacuum units at cost $C_r e^{C V}$: drop the other shifted Wilson factors and the normalized collars, use $p,T_b\le1$, and use $z(\beta)^{3n(N-1)}/\widehat Z_0\le e^{CV}$ from [the absolute comparison](flat_face_source_tail.md). Here $\widehat Z_0$ uses the same normalization of the collars and the same removed Wilson constant.

Fix one earlier target slice and the past. Write $H_\ell$ for a current spatial link and $P_\ell$ for the target. For one candidate set of site frames $g_x$ the target at an edge $\ell=(x,y)$ is $g_xP_\ell g_y^{-1}$. If a successful candidate exists, varying every frame by chord at most $\delta/2$ changes every target by at most $\delta$. The Haar probability of such frame choices is at least $(c\delta^3)^n$. Therefore the conditional probability of success is bounded by $(c\delta^3)^{-n}$ times the frame average of the joint probability of the enlarged edge tests with tolerance $2\delta$. This argument integrates over all possible site frames, including stabilizers.

Choose one spanning tree of the spatial slice. For any fixed frames the $3n-(n-1)=2n+1$ nontree tests have joint probability at most $(C u^3)^{2n+1}$. This bound is independent of the frames. For the remaining tree, fix the actual tree links and integrate the frame at a leaf. With its parent frame fixed, the transformed target is Haar, so the passing probability is at most $C\delta^3$. Leaf removal gives $(C\delta^3)^{n-1}$ for the entire tree. Conditional independence of the fresh links legitimizes removing the nontree tests before the frame integration. Consequently the probability of a return to one target given the entire past is at most
$$
 e^{C n}\,\delta^{-3}u^{3(2n+1)} .                                   \tag{2}
$$
The choice of the earlier time costs at most $N$. For any $k$ prescribed tested times, iterated conditioning in chronological order raises this bound, including $N$, to power $k$. Choosing the tested times costs at most $2^N$. Since $k\log N+N+kn\le C V$, the original absolute comparison proves the upper bound of (1). The prescribed half-period test needs neither union over time labels.

### A matching lower bound in the same vacuum units

Gauge-fix the same spatial tree independently on every time slice by successive Haar translations. The $N(n-1)$ tree links become identity. Conditional on the discarded frames, the other $3V+N$ links retain their product Haar measures; the integrand and event are gauge invariant. Pick $k$ prescribed times with target slice zero. For the half-period prescription use the corresponding distinct first-half targets. In both constructions all targets are untested slices. Use independent Lie algebra coordinates on the remaining links. For each of the $K=k(2n+1)$ nontree spatial links on the tested slices take $U_\ell=U_{\ell,\mathrm{target}}\exp(Y_\ell)$ with $\|Y_\ell\|\le \delta/4$. For each other remaining link use $U_\ell=\exp(X_\ell)$ with $\|X_\ell\|\le a_0/\sqrt{1+\beta}$ for a fixed small $a_0>0$. This triangular map is injective and has bounded positive individual log-chart Haar densities. The entire real chart is in the passing event. Every link is within $C/\sqrt{1+\beta}$ of identity, so its normalized gauge weight is at least $e^{-CV}$ by the Wilson deficit and positivity of the collar near identity.

The Pfaffian needs a lower integral on this chart. For each tuple of coordinates scale $X,Y$ by one complex number $z$. Marked links become $\exp(zX_{\rm target})\exp(zY)$ and reverse links have the inverse order and signs. For $|z|\le4$ every kernel changes from its free value by at most $C/\sqrt{1+\beta}$ in operator norm, uniformly in the tuple and $N$. The gapped Wilson contour gives the holomorphic overlap there with bounded norm. The resulting Pfaffian has maximum at most $e^{CV}$ and free central value at least $2^{-12V}$. On the real interval it has the original nonnegative orientation. The [Jensen–Blaschke ray bound](running_massless_pressure.md) therefore gives $\int_{1/2}^{1} p(z)\,dz\ge e^{-CV}$ for each tuple. Integrate the tuple with product normalized Lebesgue measure on its Lie balls. Scaling every real coordinate by $z\in[1/2,1]$ maps the product into itself with inverse Jacobian at most $2^{3(3V+N)}$. Positivity bounds the ray-averaged integral from above by $e^{CV}$ times the original average. Thus the original chart average of $p$ is at least $e^{-CV}$. The real Haar densities in all the Lie charts contribute a further factor bounded below by $e^{-CV}$ times the product ball volumes. [Free Pfaffian and normalization](running_massless_pressure.md)

In the same shifted gauge units the original numerator is at least
$$
 e^{-C V}(1+\beta)^{-3(3V+N-K)/2}\delta^{3K} .
$$
The full vacuum obeys $\widehat Z_0\le e^{CV}(1+\beta)^{-9(V-1)/2}$. Division leaves at least $e^{-CV}(1+\beta)^{-3(N+3)/2}u^{3K}$, with $N\log(1+\beta)\le C V$ on the running family. The original fieldwise $T_b\ge2^{-r/2}p$ gives (1) also for the complete physical top. [Massless and top pressure](running_massless_pressure.md) · [Terminal positivity](terminal_spectral_probability.md)

For $k/N\to\eta>0$, $\delta=N^{-\gamma}$ and fixed $\gamma>0$, (1) gives the exact limit
$$
 \lim_{N\to\infty}\frac{1}{V\log N}
   \log\frac{\int_{A_k} I\,d\mu_\beta}{Z_0}=-6\gamma\eta.             \tag{3}
$$
Already at $\delta=c/\sqrt{1+\beta}$ with $c>0$ sufficiently small depending on $\eta$, the absolute contribution is bounded by $e^{-V}$ for $p,T_b$ at large $N$.

The power-scale limit allows arbitrary missing spatial edges. For each tested time require agreement on at least $m$ of its $3n$ edges, with $m/n\to q$, $1<q\le3$. The edges can be selected separately after viewing each pair of histories. For a fixed edge subset the frame-volume argument gives $e^{Cn}\delta^{-3n}u^{3m}$ by using the peak density on all tested edges. Choosing a subset costs at most $2^{3n}$. For the lower bound prescribe the spatial tree and $m-n+1$ additional edges, giving $K=k(m-n+1)$ small Lie coordinates in the ray proof. All unused edges vary in the original integration. Thus for the enlarged recurrence event the right side of (3) becomes exactly $-3\gamma\eta(q-1)$. The integrated source from the complementary histories remains open.

Signed by OpenAI Codex, independent calculation `phase_review`.
