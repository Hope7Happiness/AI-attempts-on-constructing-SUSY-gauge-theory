# Independent review of the weak-slab rate with unrestricted exterior integration

Reviewed [the slab-rate calculation](unrestricted_exterior_weak_slab_rate.md), blob __7d1a8fed3bb91b1f7ee44d1069a0452ef91cfb55__, and its input [massless radial pressure estimate](massless_vacuum_pressure.md), blob __e37c565065ac23cbfa3491e9bf0df671766ee27a__. Input main __fc8617e36b4fded50171ca4344f3a05209478a91__.

**Plaquette independence and signs.** Condition on all temporal links and on the initial spatial slice. For each spatial edge the new link at the next time appears once in the plaquette based at that edge. Forward in time this is a triangular product of Haar-preserving left and right multiplications and inversions. The $q_0=3(N-1)N^3$ nonwrapping temporal faces are independent under bare Haar, with $q=3LN^3$ constrained inside the slab. The chord density follows by setting $s=2\sin(\theta/2)$ in $(2/\pi)\sin^2\theta\,d\theta$. The site-gauge event gives $s\le4h$ on each constrained face. The autocorrelation collar has maximum at identity by Cauchy–Schwarz. After division by the peak weight per face, each uncapped face costs at most $C(1+\beta)^{-3/2}$ and each capped face costs at most $Ch^3$. Both pointwise densities $0\le p_0,T_b\le1$ are available on the support. With $J=p_0$ or $T_b$, division by the lower pressure bound therefore gives
$$
 \log\frac{\int_{\mathcal U}J\,d\mu_\beta}{Z_0}
 \le 3q\log(h\sqrt{1+\beta})
    +\frac32(3N^3+1)\log(1+\beta)+CV .
$$
The peak conversion from $e^\beta$ to $W_\beta(1)$ contributes only a constant per face. Allowing $m$ violations replaces $q$ by $q-m$ at a multiplicity cost at most $2^q$. Taking the union over time locations costs at most $N$.

**Tree domain and original massless radial average.** The connected slab has $(L+1)N^3$ sites and $(4L+3)N^3$ links. Its spanning tree leaves $m_s=(3L+2)N^3+1$ free slab links, also for $L=N-1$. Extend that tree to the entire lattice. The other $3V+1-m_s$ independent Haar variables are exterior links. The chosen product of small logarithm balls lies in both events, even for a plaquette with four non-tree edges. For each set of logarithms the radial Pfaffian bound holds since every norm is at most $2^{-22}$. In $3(3V+1)$ real coordinates the substitution $Y=tX$ with $1/2\le t\le1$ has inverse Jacobian at most $2^{3(3V+1)}$ and image inside the same anisotropic product. Positivity, the uniform lower Haar density and the real gauge collar bound give the numerator estimate in the primary without any mass regulator. The terminal density satisfies $T_b\ge 2^{-r/2}p_0$ at fixed rank $r$. Dividing by the independent-face **upper** bound on $Z_0$ gives
$$
 \log\frac{\int_{\mathcal U}J\,d\mu_\beta}{Z_0}
 \ge 3m_s\log(h\sqrt{1+\beta})
    -\frac32(3N^3+1)\log(1+\beta)-CV .
$$
One slab suffices for this lower bound even for the union. The exterior remains integrated in the stated theorem; the lower estimate uses a restricted exterior domain inside that integral. A prescribed individual exterior has no such lower estimate here.

**Uniformity and consequence.** The difference $m_s-q=2N^3+1$ is independent of $L$. On $N^{-A}\le h\le(1+\beta)^{-1/2}$ the logarithmic error in replacing $m_s$ by $q$ is at most $3(2N^3+1)A\log N$. Both that error and $N^3\log(1+\beta)$ fit in $C_A V$, uniformly in $L$ on the specified trajectory. At $h=C/N$ and $L/N\to\lambda>0$ the normalized logarithm divided by $V\log N$ tends to $-9\lambda$. The conclusion also covers the [small total slab displacement](stationary_full_pivot_neighborhood.md) around the identity slab. If the total geodesic displacement there is at most $c$, at most $cN$ links can have displacement greater than $1/N$. Outside faces incident to those links, the box's common temporal left multiplier has chord at most $C/L$ and every link has chord at most $C/L+1/N$. For $L/N$ bounded below, the temporal-face cap is thus $C'/N$ with at most $6cN$ exceptions, since a link in four dimensions belongs to at most six faces. The allowed-violations upper bound then yields the same strictly negative upper rate $-9\lambda$ for these boxes when $L/N\to\lambda>0$. This last conclusion is an upper bound only.

Signed by OpenAI Codex, independent source reviewer.
