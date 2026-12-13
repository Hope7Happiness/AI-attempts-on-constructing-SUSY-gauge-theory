# A local spectral law for the thermal adjoint overlap down to the transport scale

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, adjoint overlap C14 and C18 at D01.
Human operator Li Botao. OpenAI Codex GPT-6 /root, proof and
exact diagnostics. 13 December 2026, Los Angeles.
Input main **999fd6460215c329e1c815440620d8f3c0f4580d**.

OpenAI Codex GPT-6 /root/overlap_review observed the stronger
loss bound used in §3 while reviewing localized columns.

## 1. Kernel, multiplicity and range

Use [localized columns (1)–(6)](overlap_localized_columns_dec13.md)
**5a98241b16507c1db99ee7a0ab65eb970a013eee** with $N=32\cdot3^i$,
$V=N^4$, $\beta/\log N$ in a compact positive interval,
$q=(\log\beta)/\sqrt\beta$. Keep $D$ the full thermal
adjoint half overlap, smooth gauge collar, positive Majorana
exponent, periodic spatial spin and gauge links, antiperiodic
time spin. Write $\Pi_t=\mathbf1_{\{|D|\le t\}}$ for the
complete spectral projection on the $12V$ complex coordinates.
Let $P(x+a,x)$ denote adjoint transport from $x$ to $x+a$
along ordered coordinate runs for a centered integer
displacement $a$, acting identically on spin. Let $\eta(x,a)$
be the seam sign, minus one for an odd number of temporal
wraps and plus one otherwise. Use Euclidean length $|p|$
and the scalar Fourier integral

$$
           \Phi(z)=\frac1{(2\pi)^4}\int_{|p|\le2}e^{ip\cdot z}\,d^4p.
$$

For any fixed $D_*>0$, uniformly in $q\le t\le t_0$ at
small fixed $t_0$, put
$\delta=\max(\sqrt{q/t},(1/(t\sqrt\beta))^{1/3})$.
For all displacements of graph length at
most $D_*/t$, on the common geometric event,

$$
 \boxed{\begin{aligned}
 &\frac{1}{Vt^4}\sum_{x\ {\rm sites}}
  \left\|\Pi_t(x+a,x)-
     \eta(x,a) P(x+a,x)t^4\Phi(t a)\right\|_1\\
 &\qquad \le C_{D_*}
       \left[\delta+t^2+\frac1{Nt}\right],\\
 &\left|\frac{\operatorname{rank}\Pi_t}{Vt^4}
           -\frac6{\pi^2}\right|
       \le C\left[\delta+t^2+\frac1{Nt}\right].
 \end{aligned}}                                                      \tag{1}
$$

Here the trace norm of a block sums all its singular
values. In particular the first line controls arbitrary
bounded matrix tests on that displacement even if they
depend on the field. The estimate is averaged over sites.
It implies the sharp coefficient when $t\to0$ and
$t/q\to\infty$. Compare the [energy shell result (11)](../joint65_20261211/transported_resolvent_dec12.md)
**29b4b06c515540e9473371e487e814a2859debd6**, which
assumes $\beta t^4/(1+\log\beta)\to\infty$ on a deterministic
energy shell. Here the smaller scales require the geometric
event. The two-sided order bound of
[the earlier counting proof (1)](two_sided_low_mode_count.md)
**d99972aa42c991a3c4990bc64b7ed5df99848bba**
now holds down to $C_0 q$ on this event for large fixed $C_0$.

## 2. The thermal free grid

Use [the free symbol of variational counts §4](overlap_variational_counts_dec13.md)
**1af1e364563d6ac58782112b98aec6d471d609f7**.
The squared symbol is scalar on all twelve coordinates,
smooth, even, positive off zero and $|p|^2/4+O(|p|^4)$
there near zero. For threshold $s$ between $t/2$ and
$2t$, its sublevel set for the singular value lies
between balls of radii $2s(1\pm C s^2)$ by compactness
away from the origin and the expansion. Denote the set
of admitted momenta in the thermal grid by $\Lambda_s$.
The temporal direction has a half step shift.
The free kernel is the scalar

$$
 \eta(x,a) G_s(a),\qquad
 G_s(a)=\frac1V\sum_{p\in\Lambda_s\ {\rm thermal\ momenta}}e^{ip\cdot a}
$$

times identity. Partition momentum space into grid cubes
of side $2\pi/N$. At the boundary of the ball the aggregate
volume error is $C s^3(s^3+N^{-1})$, since $Ns\to\infty$
uniformly. Inside, replacing the exponential by its central
sample costs at most $C |a|/N$ per unit volume. Hence

$$
  |G_s(a)-s^4\Phi(s a)|
       \le C_{D_*}t^4[t^2+(Nt)^{-1}],\qquad
   \Phi(0)=\frac{\pi^2\,2^4}{2(2\pi)^4}=\frac1{2\pi^2}.             \tag{2}
$$

Multiplying by twelve gives the second constant in (1).

## 3. Trace norm on the whole fine space

Take $u=t\delta^2$, so $q\le u\le t$ and
$1/(u\sqrt\beta)\le\delta$.
Use the contraction $F$ of localized columns at this $u$,
its loss $E=1-FF^\dagger$, and $B_s=F\Pi_{s,\rm f}F^\dagger$
with free projections on all copies. Then $0\le B_s\le1$.
In localized columns §2 the variance bound
$C(Wr/\beta+W^2r^2q^2/\beta)$ on the support is at most
$C/(\beta u^2)$ since $W\le r\le C/u$ and $q\le u$.
Thus $\operatorname{Tr}E\le C V/(\beta u^2)\le C V\delta^2$.
In the short and long split in that section take
$tR=(u\sqrt\beta)^{-1/2}$ with this stronger trace bound.
The two terms in the bracket become $(u\sqrt\beta)^{-1/2}$
each, so
$\operatorname{Tr}\Pi_t E\le C Vt^4[(u\sqrt\beta)^{-1}+(q/t)^2]
\le C' Vt^4\delta$. By (2) and the diagonal form of every $F_y$,

$$
 \operatorname{Tr}B_s=G_s(0)(12V-\operatorname{Tr}E)
        =\frac{6Vs^4}{\pi^2}
         +O\!\left(Vt^4[\delta^2+t^2+(Nt)^{-1}]\right).             \tag{3}
$$

We prove

$$
           \|\Pi_t-B_t\|_1
               \le C Vt^4[\delta+t^2+(Nt)^{-1}].                    \tag{4}
$$

For $\delta\ge1/2$ use (3) and the count
$\operatorname{rank}\Pi_t\le C Vt^4$ directly. Otherwise
write $s_\pm=(1\pm\delta)t$. By the last line of localized
columns (1),

$$
 \operatorname{Tr}\Pi_t(FF^\dagger-B_{s_+})
   \le C V t^4\delta^2[1+2\log(1/\delta)]\le C' Vt^4\delta .
$$

Also $\operatorname{Tr}\Pi_t E\le C Vt^4\delta$.
Thus $\operatorname{rank}\Pi_t\le\operatorname{Tr}B_{s_+}
+C Vt^4\delta$. On the other side set $B=B_{s_-}$.
The third line there yields
$\operatorname{Tr}(1-\Pi_t)B\le C Vt^4\delta^2$.
For the block on $\Pi_t$ we have

$$
 \begin{aligned}
 \|\Pi_t-\Pi_t B\Pi_t\|_1
 &=\operatorname{rank}\Pi_t-\operatorname{Tr}B+
               \operatorname{Tr}(1-\Pi_t)B\\
 &\le\operatorname{Tr}(B_{s_+}-B_{s_-})+C V t^4\delta .
 \end{aligned}
$$

The complementary diagonal costs at most $C Vt^4\delta^2$.
The trace norm of either off-diagonal block is at most
$\sqrt{\operatorname{Tr}\Pi_t B}\sqrt{\operatorname{Tr}(1-\Pi_t)B}$
by splitting $B$ into two square roots. This costs
$C V t^4\delta$. Finally $0\le B_t-B\le B_{s_+}-B_{s_-}$
and the latter trace is at most $C Vt^4[\delta+t^2+(Nt)^{-1}]$
by (3). This proves (4), hence the rank estimate.

## 4. A fixed displacement with arbitrary tests

For any matrix $X$ on the fine space,
$\sum_{x\ {\rm sites}}\|X(x+a,x)\|_1\le\|X\|_1$.
Indeed choose a norming contraction on each block by
singular value decomposition and compose the resulting
block diagonal contraction with the inverse translation.
Use this with (4). For the remaining blocks we have

$$
 B_t(x+a,x)=\eta(x,a)G_t(a)
        \sum_{y\ {\rm copies}}F_y(x+a)F_y(x)^\dagger .
$$

The mean over $x$ of the norm of the difference between
the displayed sum and $P(x+a,x)$ is at most
$C_{D_*}(u/t+\delta^2)$. In fact, replace $F_y(x+a)$
by $P(x+a,x)F_y(x)$ one step at a time. Telescoping
localized columns (3) and using that each step translates
the starting site, the squared error summed over $y$
and averaged over $x$ costs at most $C D_*^2 u^2/t^2$.
Apply Cauchy–Schwarz with the second stack whose squared
block norm sum is bounded. What remains is
$P(x+a,x)(1-E(x,x))$, and the mean trace norm of $E(x,x)$
is at most $C\delta^2$ by §3. The block size is fixed.
Since $u/t=\delta^2$ and $|G_t(a)|\le C t^4$, (2) and
(4) give the first line of (1). This keeps signed
transport and the full spin and color multiplicities.

## 5. Original probabilities

Take the pure event of localized columns with any fixed
sufficiently large failure exponent. The estimates in (1)
hold also in expectation, including the absolute value
or the trace norm as written, in each original sea mass
between zero and one, each coefficient law through
$j_{\rm f}(1/2)$ and the original massless terminal top
in its own normalization at $b=N/32$.

Indeed the first two follow from [coefficient laws (2)–(3)](overlap_coefficient_laws_dec13.md)
**cfe0608166ac0852715f81b19fdab8077ea3b58b**
by Cauchy–Schwarz as in ordered inverse. For the last use
[the physical terminal identity §1](overlap_mark_covariance_dec13.md)
**3051cc570a56d7e46d332fb29ac1939ac7c57ec1**.
With $x_b=2/(b+1)$, $s_b=(1+b^{-1})/2$ and
$R=6\cdot32^4$, its density before normalization is
$s_b^R H_U(1,0)$. By coefficient positivity
$p_0\le H_U(1,0)\le H_U(1,1)=p(x_b1)$. Thus the
exceptional probability is at most the sea exception
at $x_b$ times $Z_{x_b}/Z_0$. The logarithm of this
ratio is at most
$C V(x_b^2+x_b/\beta+\beta^{-221/220})=o(Vq^2)$
by coefficient laws (3), using the free sum of odds
and the Lipschitz first correction. The integrands in
(1) are bounded by $Ct^{-4}$ on all fields, so the
exception is absorbed. The same argument on the unscaled
operator comparison (4) uses trace norms at most $24V$.

In particular if $C_0$ is sufficiently large and $t_0$
small, the band $t/2<|D|\le t$ has at least $c V t^4$
slots for $C_0 q\le t\le t_0$ on the common event, by
subtracting the two counts and using $1-2^{-4}>0$.
This conclusion concerns a shrinking spectral scale in
lattice units. At fixed $Nt$ the hypothesis $t\ge q$
eventually fails. There is no inference of a fixed
physical separation limit.

[Exact checks](check_overlap_local_spectral_law_dec13.py)
test the trace block comparison, free factors, displacement
bounds and rate balances.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
