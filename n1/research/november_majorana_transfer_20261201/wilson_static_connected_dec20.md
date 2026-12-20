# Exponential suppression per odd site for growing connected Wilson patterns

[Issue #270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201. Wilson–Majorana C14 and C18
at B08.5 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
20 December 2026 UTC. Input main
**06b428d2c213a334d72547509bcbdfd63708e6f3**.

Use [local changes (1)–(4)](wilson_static_patches_dec20.md)
and [the averaged energy (1)–(7)](wilson_static_average_dec20.md)
at **3229819fb1ffc232550f03e0fa4a1e41535109d7**.
Keep periodic spatial spin and links, antiperiodic time,
negative Majorana exponent and original charge divisor,
side and period $N$, $m\in J\Subset(-1,\infty)$, $\beta/\log N$
in a compact positive interval and $h=1/\beta$.
Use $P(A)$ with either $a_l=d_l$ or $a_l=1$ as there.

## 1. Growing groups

Fix $K<\infty$. Let $F$ consist of $n$ odd sites, $n$ even,
lying in a connected spatial graph of at most $Kn$ bonds.
The graph may wind, use unmarked sites and depend on $N$.
In particular this includes every connected $F$ at $K=1$.
Keep any other even set $B$ of odd sites with
$\operatorname{dist}(F,B)\to\infty$, or $B=\varnothing$.
Along every such sequence with $n,N\to\infty$,
$$
 \boxed{\displaystyle
 -\frac{3G_0}2
 \le \liminf\frac1{nNh}\log\frac{P(B\cup F)}{P(B)}
 \le \limsup\frac1{nNh}\log\frac{P(B\cup F)}{P(B)}
 \le -\frac9{52}.}                                                   \tag{1}
$$
For $B=\varnothing$ the denominator is the full all-even trace
$E$. There is no bound on $|B|$. The statement is uniform over
the indicated parameters. We first reduce the upper bound
to one selected parity pattern.

A closed walk of length at most $2Kn$ visits $F$ by traversing
a spanning tree twice. For any even $Y\subset F$ pair its
vertices in order of first visit, so the joining walks have
total length at most $2Kn$. Split each walk into pieces of
length at most a fixed integer $R\ge1$. Toggling the ends
of the pieces changes precisely $Y$ by cancellation. Omit
coincident ends. By local changes (2), for any $\epsilon>0$
and sufficiently large $N$ depending on $R,\epsilon$,
$$
 \left|\frac1{Nh}\log\frac{P(B\cup Y)}{P(B)}\right|
      \le (3G_0+\epsilon)\left(\frac{|Y|}2+\frac{2Kn}{R}\right).
                                                                    \tag{2}
$$
All intermediate patterns are allowed. Taking $Y=F$ and
then $R\to\infty$, $\epsilon\downarrow0$ proves the lower bound.

Suppose the last inequality of (1) fails. Choose $0<c<9/52$
and a subsequence on which
$$
   \frac1{Nh}\log\frac{P(B\cup F)}{P(B)}+cn\ge\delta n
$$
for fixed $\delta>0$. Maximize the left side with $F,n$
replaced by $Y,|Y|$ over even $Y\subset F$. Keep one maximizing
$Y$ at each cutoff. Then $m_Y=|Y|\ge\alpha n$ for a fixed
$\alpha>0$ by (2), choosing $R$ large enough to make its
second term at most $\delta n/2$. Thus $m_Y\to\infty$ and
the walk length is at most $2K m_Y/\alpha$.

Use the selected list of local changes §1 on $A=B\cup Y$.
For every nonempty $X\subset Y$ in a ball of fixed radius,
the hypothesis of local changes (4) holds with
$$
                        d=c|X|+\mathbf1_{|X|\ {\rm odd}} .           \tag{3}
$$
For even $|X|$, compare to $Y\setminus X$ in the maximum.
For odd $|X|$, keep any one $x\in X$ there and remove the
others. To move the remaining parity to $z$ at any fixed
offset, use the bound by one of local changes (2). The
two sites may agree, in which case there is no change.
This explains why odd intersections cost at most one extra
unit per nonempty ball.

## 2. The spin leaving a ball

Use the balls $B_L(w)$, $X=Y\cap B_L(w)$ and $v_L$ of
averaged energy §3, with $L\ge4$ an integer. For any
quantity $f(w)$ use the integral
$$
               \frac1{m_Y v_L}\int_{[0,N)^3}f(w)\,d^3w.
$$
In particular the integral in these units of $|X|$ is one.
Denote the integral of $\operatorname{tr}(\rho_X H)/2$
by $D_{N,L}$, with $H$ the original spin energy on $X$.
For the doubled total spin $k$ on $X$ we prove, for $N>20L$,
$$
 \begin{aligned}
 \frac1{m_Yv_L}\int\mathbf1_{X\ne\varnothing}\,d^3w
                &\le C_{K,\alpha}(1/L+1/m_Y),\\
 \frac1{m_Yv_L}\int \mathbb E_{\rho_X} k\,d^3w
                &\le C_{K,\alpha}
                   \left[\frac{1+L/m_Y}{\log L}D_{N,L}\right]^{1/2}.
 \end{aligned}                                                       \tag{4}
$$
Each integral is over the torus of centers. All empty
intersections have spin and energy zero.

Cut the walk into at most $2K m_Y/(\alpha L)+1$ segments
of at most $L$ steps. For any segment the centers whose
ball meets it lie in the ball of radius $2L$ about its
start, giving the first inequality. In a fixed nonempty
ball lift each meeting segment to lie within distance
$2L$ of the center. Indeed one point is in the ball and
every other point lies within $L$ steps. The lift is
consistent for all points of intersection since $N>20L$.

For each such segment use the distance $s$ to its vertices
in the lifted lattice and the function
$$
                 f=\max\{0,1-\log(1+s)/\log L\}.
$$
It equals one on the segment. Its sum of squared differences
over unoriented bonds is at most $C L/\log L$. To see this,
at a smaller endpoint distance $s$ the difference is at
most $1/[(1+s)\log L]$ and is zero for $s\ge L-1$.
The number of sites at distance at most $r$ for
$1\le r\le 2L$ is at most $C Lr^2$, by covering the
walk at intervals of $r$ steps and using balls of radius
$2r$. Grouping $1+s$ in dyadic intervals gives at most
$C L/(\log L)^2$ on each and at most $C\log L$ intervals.

Take the pointwise maximum of these functions, zero for
the empty family, and let $D(w)$ be its sum of squared
differences. The maximum equals one on $X$ and costs at
most the sum of the individual costs, bond by bond. Thus
$$
       \frac1{m_Yv_L}\int D(w)\,d^3w
                  \le C_{K,\alpha}\frac{1+L/m_Y}{\log L}.
$$
For clarity take the three matrices $J_x^i\sqrt{\rho_X}$ as
one vector per site with Hilbert–Schmidt and adjoint metrics.
Extend by zero outside $X$. The squared norm of their sum
is $\mathbb E_{\rho_X} C_k$, with $C_k=k(k+2)/4$.
Pair this vector field with the maximum just constructed,
which has finite support. Fourier Cauchy–Schwarz with
multipliers $\lambda^{1/2},\lambda^{-1/2}$ gives
$$
    \mathbb E_{\rho_X} C_k
       \le D(w)\,\tfrac12\operatorname{tr}(\rho_X H).
$$
Indeed the squared Fourier norm with $\lambda$ is the
bond sum, and with $\lambda^{-1}$ it is the Green form.
Use $k^2\le4C_k$ and Cauchy–Schwarz in $w$. This proves
the second line of (4) without any singlet hypothesis.

## 3. The comparison in all balls

Pass to the subsequence of averaged energy §1, denoting the
resulting positive measure by $\nu$. Fix $L$ and the number
$t$ of lazy walk steps. In local changes (4) take $\mu$
to be the walk started at a nearest lattice point to $w$.
For nonempty $X$, with $V_{x,N}$ of averaged energy (2), we get
$$
 \begin{aligned}
 -c|X|-\mathbf1_{|X|\ {\rm odd}} \le{}&
    \operatorname{tr}(\rho_X H)+2G_0\mathbb E_{\rho_X} k\\
 &+4\sum_{x\in X\ {\rm sites}}\sum_{u\ {\rm sites}}p_t(u)V_{x,N}(x+u)
      + C |X|^2\epsilon_t+C |X|\epsilon_{L,t} + o(1).
 \end{aligned}                                                       \tag{5}
$$
Here $\epsilon_t$ is the integral in averaged energy (4)
bounding both Green errors. Use for $\epsilon_{L,t}$ the
maximum in averaged energy (5) over shifts of length at
most $L+2$ in Euclidean distance. Both tend to zero with
$t$ at fixed $L$. The second error uses the uniform bound
(2) of averaged energy to change the starting point for
each $x$ separately. The $o(1)$ is uniform over nonempty
balls at fixed $L,t$. Otherwise choose violating centers,
translate by their nearest lattice points and stabilize
the finite intersection pattern and root. Local changes
(4) and (3) here contradict that subsequence. Tree choices
may be fixed in each of the finitely many patterns.

Integrate (5) with the weights of §2. The integral of
$|X|^2$ in those units is bounded by $C L^3$.
The integral of the current sum is exactly the average
in averaged energy (3) before its limit. Indeed every
$x\in Y$ lies in balls with total center volume $v_L$.
By (4) and averaged energy (3), with
$D_L=\lim_N D_{N,L}$,
$$
 \begin{aligned}
 -c \le{}& 2D_L
  -4\int\frac{1-r(q)^t}{\lambda(q)}\,d\nu(q)
  + C_{K,\alpha}\left[L^{-1}+\sqrt{D_L/\log L}\right]\\
  &+ C L^3\epsilon_t+C\epsilon_{L,t}.
 \end{aligned}
$$
Send $t\to\infty$ **before** $L\to\infty$. Averaged
energy (1),(6) imply
$$
                -c\le-2\int\frac{d\nu}{\lambda}\le-\frac9{52},
$$
a contradiction. This proves (1).

## 4. Summed traces and the neutral divisor

Fix $0<c<9/52$. There are finite $n_0,s,N_0$ such that
for $N\ge N_0$, $n\ge n_0$ and $\operatorname{dist}(F,B)>s$
the upper bound $P(B\cup F)\le e^{-cnNh}P(B)$ holds.
Otherwise choose violations with all three thresholds
increasing, contradicting (1). For $0<c'<c$, summing
over all such $F$ of size at least $n_*\ge n_0$ gives
$$
 \sum_{F\ {\rm indicated\ sets}}\frac{P(B\cup F)}{P(B)}
                        \le e^{-c'n_*Nh}                             \tag{6}
$$
for large $N$. Indeed for total size $j$ there are at most
$\binom{N^3}{j}\le (N^3)^j$ sets, including all disconnected
sets. A witnessing graph is never part of the summand.
Thus the left side is at most
$$
 \sum_{\substack{j\ge n_*\\{\rm total\ sizes}}}
       (N^3e^{-cNh})^j
 =\frac{(N^3e^{-cNh})^{n_*}}{1-N^3e^{-cNh}}
 \le e^{-c'n_*Nh},
$$
since $3\log N+\log 2\le(c-c')Nh$ eventually and the
denominator is at least $1/2$. The same bound applies
to distinct unions of separated components each satisfying
the size, graph, evenness and separation conditions, with
total size at least $n_*$. For each union choose one such
decomposition. Delete its components successively with the
others in the exterior to get $e^{-cjNh}$ for total size $j$.
The same count applies regardless of how many decompositions
exist. No statistical
independence is used.

For $a_l=d_l$ this bounds the uniform absolute error upon
omitting the indicated parity components from the holonomy
series, in $P(B)$ units, also with equivariant contractions
on arbitrary cuts by [the character bound](wilson_static_exterior_dec20.md).
At $B=\varnothing$, $E\le Z_{\rm un}$. Therefore in the
original neutral units [static color (3)](wilson_twist_charge_dec20.md)
gives the bound
$$
           \exp[C N^3\beta^{-1/32}-c'n_*N/\beta].
$$
For $n_*\ge (2C/c')N^2\beta^{31/32}$ this is at most
$e^{-c'n_*N/(2\beta)}$. For smaller groups the factor
$E/Z_1$ cannot be dropped by (1). In particular these
bounds do not determine the one-adjoint price or the
complete normalized physical source hierarchy.

[Exact checks](check_wilson_static_connected_dec20.py) cover
the walk, small and winding groups, the pointwise maximum,
the spin inequality and the order of the comparison.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
