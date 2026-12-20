# Strict suppression of six prescribed odd Wilson sites

[Issue #270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201. Wilson–Majorana C14 and C18
at B08.5 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
20 December 2026 UTC. Input main
**06b428d2c213a334d72547509bcbdfd63708e6f3**.

Use [the full parity trace (1)–(2)](wilson_static_rates_dec20.md)
at **457a3e4925af18950ff683c2ba19d7b59d368ccc**, with the original
signed Wilson thermal law, all even labels outside the marked
set and both choices of weights there. The sites in $F$ are
the six nearest neighbors of a fixed spatial vertex, excluding
that vertex. At $m\in J\Subset(-1,\infty)$, $\beta/\log N$ in
a compact positive interval, uniformly for large $N$,
$$
 \boxed{\displaystyle 0<\frac{P(F)}E\le
                           \exp[-N/(300\beta)].}                     \tag{1}
$$
This is the smallest nonempty cardinality at which the
spin bound of parity trace (2) forces strict suppression. The denominator
in (1) sums the entire all-even trace. No choice of the
exterior charges or of their correlation with the six spins
is assumed.

## 1. Three values of the cubic Green function

Keep $G_0=G(o,o)$ of [the spin comparison (1)](wilson_static_intertwiner_dec20.md).
Write $G_1,G_2,G_d$ for its values at displacements $(1,0,0)$,
$(2,0,0)$ and $(1,1,0)$. The counting Laplacian gives
$$
           G_1=G_0-\tfrac16,\qquad G_0+G_2+4G_d=6G_1 .              \tag{2}
$$
We use
$$
        0<G_2<G_d\le G_1,\qquad
                         \frac{2503}{10000}<G_0<\frac{127}{500}.     \tag{3}
$$
Indeed, the Fourier multiplier of one nearest-neighbor step
is $\phi(q)=(\cos q_1+\cos q_2+\cos q_3)/3$. The Green function
is one sixth the sum of step probabilities over all lengths,
since $(1-\phi)^{-1}$ is integrable and the finite geometric
sums are dominated by $2/(1-\phi)$. For paths to $(2,0,0)$
reflect the suffix after the first hit of $x_1-x_2=1$ in that
plane. This is a length-preserving injection into paths to
$(1,1,0)$, missing the two-step path starting in direction two.
Positivity follows from reachability. The maximum outside the
origin is attained at a neighbor by harmonicity and decay at
infinity, proving $G_d\le G_1$.

Let $p_{2j}$ denote the probability to return at length $2j$.
The step count with equal opposite numbers on each axis gives
$$
 p_{2j}=36^{-j}\binom{2j}{j}
        \sum_{\substack{0\le i\le j\\{\rm paired\ steps\ on\ two\ axes}}}
                \binom ji^2\binom{2i}i .
$$
Indeed for $i$ pairs on the first two axes the further sum
of squared binomials is $\binom{2i}i$. There are no odd returns.
For $t_i=\binom ji^2\binom{2i}i$ use $t_0=1$ and
$(i+1)^3 t_{i+1}=2(2i+1)(j-i)^2t_i$. The [integer summation](check_wilson_static_six_dec20.py)
gives
$$
 \left\lfloor\frac{10^7}{6}
         \sum_{\substack{0\le j\le1024\\{\rm return\ lengths}\ 2j}}
                         p_{2j}\right\rfloor=2503017 .
$$
For $j\ge1$, translating all three angles by $\pi$ exchanges
the signs of $\phi$. Where $\phi\ge0$ and $|q_i|\le1$ for all three coordinates,
$1-\phi\ge 11|q|^2/72$ since $1-\cos x\ge x^2/2-x^4/24$
there. On the remainder of the positive side $\phi\le61/72$.
Hence
$$
 p_{2j}\le 2(61/72)^{2j}+
  \frac{2}{(2\pi)^3}\int_{\mathbb R^3}e^{-11j|q|^2/36}\,d^3 q
  <2(61/72)^{2j}+\frac{3}{10j^{3/2}} ,
$$
since $(36/11)^{3/2}/(4\pi^{3/2})<3/10$ by $\pi>3$.
After the factor $1/6$, the remaining series is bounded
by $(61/72)^{2050}/[3(1-(61/72)^2)]+1/320$.
This proves (3).

## 2. Six spins and every exterior list

Couple each pair of opposite fundamentals first. For spatial
axis $i$ let $S_i$ be the sum of the two generators and
$S_i^2=S_i\cdot S_i$ in the adjoint metric. The two possible
Casimirs are zero and two. Let $C_k=k(k+2)/4$ be the
Casimir of the total spin $k/2$. For the six-site operator
of spin comparison (1) on this total spin,
$$
 \begin{aligned}
 H &=9G_0\,1+
       2G_2\left(\sum_{i\ {\rm axes}} S_i^2-\tfrac92\,1\right)
       +2G_d\left(C_k1-\sum_{i\ {\rm axes}} S_i^2\right),\\
 \lambda_k(F)&=9G_0+3G_2-12G_d+2G_d C_k .
 \end{aligned}                                                       \tag{4}
$$
The $G_2$ term includes both orders of each opposite pair.
Every cross-pair displacement has value $G_d$. Since
$G_2<G_d$ the minimum uses all three triplets. Three spins
one contain spins zero through three by coupling the first
two to zero, one or two and then appending spin one. Thus
these minima occur in every channel.

Subtract the upper bound $2G_0 k$ on the corresponding
one-site contribution in parity trace (2).
Using (2)–(3) gives
$$
\begin{array}{c|c|c}
 k &\lambda_k(F)-2G_0 k &\text{lower bound}\\ \hline
 0&9G_0+3G_2-12G_d& 2-3G_0\\
 2&5G_0+3G_2-8G_d&4/3-3G_0\\
 4&G_0+3G_2&G_0\\
 6&3(G_2+4G_d-G_0)&3(4G_0-1)
\end{array}
$$
Each entry of the last column exceeds $9/2500$. Consequently
$\limsup_N(\beta/N)\log(P(F)/E)\le-9/2500$. As $1/300<9/2500$
this proves (1).

## 3. The highest spin at every smaller even cardinality

For two sites the highest spin gives the upper rate
$R(x,y)/2>0$. On four distinct sites the maximal total spin
has $k=4$ and every pair has spin one. Hence each pair product
is $1/4$. Writing $F'$ for these sites,
$$
      \lambda_4(F')=6G_0+\sum_{\{x,y\}\subset F'\ {\rm pairs}}G(x,y).
$$
The nearest-neighbor graph is bipartite, so there are at
most four nearest-neighbor pairs. Elsewhere $G(x,y)\le G_d$:
by harmonicity the maximum outside the unit ball in graph
distance is attained at distance two, where the values are
$G_2,G_d$. By (2)–(3),
$$
 \begin{aligned}
   \lambda_4(F')-8G_0
       &\le 2G_0-2/3+2G_d\\
       &<\tfrac92G_0-7/6
        <\tfrac92\cdot\tfrac{127}{500}-7/6<0 .
 \end{aligned}
$$
Thus the four-site upper bound with the linear prices always
permits a positive rate. This last calculation only tests
the bound. The actual rates retain the costs in parity trace
(1). Nor does (1) here establish $E/Z_1$ bounded in the
original neutral units.

The [exact checks](check_wilson_static_six_dec20.py) count
returns, coupled multiplicities, and the complete pair matrices
on all 64 states, including the sign in the last row of the
table.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
