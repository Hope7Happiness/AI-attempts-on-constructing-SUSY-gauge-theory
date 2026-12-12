# Cost of a weak temporal slab with the entire exterior integrated

Task __overlap-adjoint-20261205__, [Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), C14. Input __fc8617e36b4fded50171ca4344f3a05209478a91__. Use the actual thermal vacuum $p_0$, full terminal density $T_b$, $V=N^4$, $\beta=3\log N/\pi^2$ and unrestricted vacuum normalization $Z_0$. A slab of length $L$, $1\le L<N$, contains all temporal links on $L$ consecutive steps and all spatial links on its $L+1$ slices. For a fixed $A>0$ take $N^{-A}\le h\le(1+\beta)^{-1/2}$.

Consider either of two events. In the first, a site gauge can put every fundamental slab link within operator chord $h$ of identity. In the second, every fundamental temporal plaquette within the slab has chord at most $h$. Outside the slab all field variables are integrated. Each event may use a specified slab or the union over its time translates. Write $\mathcal U$ for the chosen event. For $J=p_0$ or $T_b$ and all sufficiently large cutoffs,
$$
 \left|\log\left(\frac{\int_{\mathcal U} J\,d\mu_\beta}{Z_0}\right)
       +9 L N^3\log\frac{1}{h\sqrt{1+\beta}}\right|\le C_A V.          \tag{1}
$$
In particular a weak slab of width $h=C/N$ has a vanishing original contribution whenever $L\log N/N\longrightarrow\infty$, even with arbitrary exterior fields. For $L/N\to\lambda>0$ the rate after division by $V\log N$ is $-9\lambda$. Only part of the lattice is constrained in (1).

### Upper bound with independent temporal faces

For a candidate slab move the time origin so the wrapping step is outside it. The $q=3LN^3$ internal temporal faces belong to the $q_0=3(N-1)N^3$ independent nonwrapping temporal plaquettes under bare product Haar. Indeed condition on all temporal links and the first spatial slice and use each succeeding spatial link once as the new integration variable in its temporal face. The changes at each step preserve the product Haar measure. The site-gauge event implies chord at most $4h$ on these $q$ faces by multiplication of four unitaries.

Write $W_\beta(1)$ for the peak of the actual plaquette factor. Its ratio at chord $s$ to its peak is bounded by $\exp(-\beta s^2/2)$, since $\tfrac12\operatorname{Tr} U=1-s^2/2$ and the collar autocorrelation is maximal at identity. The single-Haar chord density is $(2/\pi)s^2\sqrt{1-s^2/4}$ on $(0,2)$. Integrating the $q$ required caps costs at most $(Ch^3)^q$ and the $q_0-q$ uncapped independent plaquette factors cost at most $[C(1+\beta)^{-3/2}]^{q_0-q}$. All discarded normalized gauge factors and $J$ are at most one. The [original-vacuum pressure](massless_vacuum_pressure.md), with its radius $2^{-22}(1+\beta)^{-1/2}$, gives $Z_0/W_\beta(1)^{6V}\ge e^{-CV}(1+\beta)^{-9V/2}$, absorbing fixed constants and one extra independent tree coordinate in $e^{-CV}$. Hence
$$
 \log\frac{\int_{\mathcal U}J\,d\mu_\beta}{Z_0}
 \le -3q\log\frac{1}{h\sqrt{1+\beta}}+CV .
$$
Here the loss $\frac92 N^3\log(1+\beta)$ and the logarithm of all $N$ translated placements fit in $CV$. If at most $m\le q$ faces may violate the cap, the same upper bound holds with $q-m$ in place of $q$: sum over choices of at most $2^q$ subsets and retain the Gaussian bounds on all their uncapped faces.

### Matching lower bound from the massless radial integral

Choose a spanning tree which first spans the connected slab and then reaches all remaining vertices. With the based tree links set to identity by a site gauge, the number of independent off-tree slab links is
$$
 m_s=[L+3(L+1)]N^3-[(L+1)N^3-1]=(3L+2)N^3+1.
$$
There are $3V+1-m_s$ exterior off-tree links. For $L=N-1$ the slab contains all sites but omits the wrapping temporal edges, which gives the same counts. Require the fundamental log length of each slab variable to be at most $2^{-22}h/4$ and that of every exterior variable to be at most $2^{-22}(1+\beta)^{-1/2}$. This one anisotropic product of balls lies inside both specified events. Every plaquette chord is at most $4\cdot2^{-22}(1+\beta)^{-1/2}$. Thus the actual gauge weight there is at least $e^{-CV}W_\beta(1)^{6V}$, using the positive collar near identity and the Wilson action.

For fixed link logarithms $X$ in this product the [radial massless estimate, (2)](massless_vacuum_pressure.md) is $\int_{1/2}^1 p_0(\exp(tX))\,dt\ge 2^{-180V}$. Its proof applies separately to each choice of $X$ with maximum length at most $2^{-22}$. Integrate it in ordinary product Lebesgue measure on these balls. The substitution $Y=tX$ has price at most $2^{3(3V+1)}$ and maps the product into itself; positivity permits enlarging its image. The Haar densities in the resulting exponential coordinates are bounded below by a constant per link. Therefore the $p_0$ integral with respect to bare Haar on the indicated tree domain is at least
$$
 e^{-CV}\,h^{3m_s}(1+\beta)^{-3(3V+1-m_s)/2}.
$$
The same lower bound up to a fixed factor holds for $T_b$ by $T_b\ge 2^{-r/2}p_0$ at the fixed physical terminal rank $r$. For the denominator use the independent $q_0$ plaquette integrations without caps and $p_0\le1$, giving $Z_0/W_\beta(1)^{6V}\le e^{CV}(1+\beta)^{-9V/2}$. The resulting lower logarithm is at least $-3m_s\log[1/(h\sqrt{1+\beta})]-CV$. Since $m_s-q=2N^3+1$ and $\log[1/(h\sqrt{1+\beta})]\le A\log N$, this proves (1).

On the regulator support, a slab with adjoint link chords at most $C/N$ in a fixed frame also has fundamental temporal plaquette chords at most $C'/N$: each fundamental link is that close to one of the two central elements, and a face near $-1$ is outside the fundamental collar. Thus the entire weak-padding hypothesis of the [local inverse estimate](slab_holonomy_massless_determinant.md) already selects configurations of vanishing total vacuum and source weight if the padding occupies a fixed fraction of the time extent. The conditional determinant argument controls the pole on its orbits. A contribution of order one to C14 must be controlled on fields outside this slab event.

Signed by OpenAI Codex.
