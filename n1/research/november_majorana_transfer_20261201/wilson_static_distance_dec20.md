# A comparison with the Wilson thermal partition for arbitrary static lists

[Issue #270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201. Wilson–Majorana C14 and C18
at B08.5 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
20 December 2026 UTC. Base **33293204296a2de9f60cb67970ce7beef149f742**.

Use [local spins (1)–(7)](wilson_static_sectors_dec20.md) at
**466e8887f495a26a188a6fed9f0680ac6ea0f2e0** with $M=N$,
$\beta/\log N$ in a compact positive interval and $m\in J$ for
a compact $J\subset(-1,\infty)$. Keep the periodic gauge and
spatial spin, antiperiodic time, negative Majorana exponent and
original charge divisor. Put $\tau_R=Z_R^{1/N}$ for the transfer
norm with any static tensor $R$, including every multiplicity.
For an irreducible list $l$ use $\tau_l=(Z_l^{\rm stat})^{1/N}$.
For the empty list $\tau_0=Z_1^{1/N}$ in physical units.

Let $\pi(l)$ be the list of residues $l_x\bmod 2$ and
$d(k)=k\log(1+k/\beta)$ as in
[local pressure §1](wilson_local_pressure_dec20.md).
If $|\pi(l)|$ is odd then $\tau_l=0$ by the simultaneous central
rotation $-1$ at every site, trivial on gauge links and Fock space.
Otherwise let $L(\pi(l))$ be the smallest total length pairing
its odd sites by spatial paths, zero for the empty set. We prove
that for absolute $c>0$, a constant $C$ uniform on the stated
domain and some $\epsilon_N\to0$,
$$
 \boxed{\begin{aligned}
 \tau_l &\le \tau_{\pi(l)}
       \exp\!\left(\epsilon_N |l|
                   -c\sum_{x\ {\rm sites}}d(l_x)\right),\\
 -C L(\pi(l))/\beta
    &\le\log(\tau_{\pi(l)}/\tau_0)
        \le C L(\pi(l))/\beta +\epsilon_N|\pi(l)|.
 \end{aligned}}                                                       \tag{1}
$$
There is no bound on individual labels or on their number.
Zeros of the irreducible trace are allowed in the first inequality.
The second estimate charges the small adjoint comparison per
pair of endpoints, just once even for long paths.

## 1. Bringing the labels down to bounded spin

Fix a nonzero list. While $k=\max_x l_x\ge15$, take a maximizing
site in [local spins (6)](wilson_static_sectors_dec20.md) with
$p=2$. For one of the output lists $l'$ we have
$$
          \tau_l\le 3^{1/N} q_k^{-1}\tau_{l'}
                    \le q_k^{-1/2}\tau_{l'},\qquad
                q_k=1+k/(216\beta).
$$
The second bound holds eventually since $N/\beta\to\infty$.
The new transfer norm is strictly larger, its list has the same
parities and its total label cannot increase. Only finitely many
lists are possible at this fixed cutoff and initial total. Hence
the iteration stops, at a list $l_*$ with maximum at most 14.
The potential $\Phi_2$ of local spins §4 drops by at most
$2\log q_k$ on each move and is zero at $l_*$. It follows that
$$
                         \tau_l\le e^{-\Phi_2(l)/4}\tau_{l_*}.        \tag{2}
$$

The parity list has nonzero space. Start in the neutral sector,
and for each pair of odd sites append the normalized fundamental
matrix of any path between them in the endpoint slots. This is
an equivariant isometry by unitarity, including when different paths
share bonds. On top of that list add $(l_{*,x}-\pi(l)_x)/2$
adjoints at each site $x$. The resulting tensor contains $l_*$
as a summand by highest spin. Every intermediate space is nonzero,
by [the Clifford isometry (1)–(3)](../joint65_20261211/wilson_clifford_static_dec12.md).
By [the static threshold (1)](wilson_static_threshold_dec19.md) and
[its limit §5](wilson_static_limit_dec19.md), the absolute log
change per added adjoint is at most $\epsilon'_N\to0$ uniformly
with the fixed cap 14. Use the full direct sum at each addition.
This gives $\tau_{l_*}\le e^{\epsilon'_N|l|}\tau_{\pi(l)}$.

For integer $k\ge30$ the last half of the terms in
$\Phi_2(k)$ give
$$
 \Phi_2(k)\ge\frac{k}{4}\log(1+k/(432\beta))
                        \ge d(k)/1728
$$
by log concavity. Below 30 use $d(k)\le30k/\beta$. Thus (2)
gives the first line of (1) with $c=1/6912$ and
$\epsilon_N\ge \epsilon'_N+30c/\beta$.

## 2. An arbitrary path with spectators

Take any nonzero input tensor $R$ with a fixed bound on the
total doubled spin at each site. Put $G_R=B^{1/2}K^{1/2}$ as
in [transport §1](wilson_static_transport_dec19.md), and use
the kinetic state $\rho=(G_R^\dagger G_R)^N/Z_R$. For a simple
path $P$ of length $L\ge1$ from $x$ to $y$ let $A$ append the
fundamental matrix $U(P)/\sqrt2$ in the two extra slots as above.
A fundamental and its dual are unitarily equivalent here. We need
$$
 \boxed{\displaystyle
       \tau_{R\otimes{\bf2}_x\otimes{\bf2}_y}/\tau_R
       \ \ge\ \langle W(A)^\dagger W(A)\rangle_\rho
       \ \ge\ \exp(-C L/\beta),\qquad W(X)=K^{1/2}XK^{-1/2}.}       \tag{3}
$$
The first inequality is local spins (3), with the same proof for
this isometry. The second extends
[rectangles (1)–(2)](wilson_forest_loops_dec19.md) from the neutral
state. We give the spectator argument to keep the constant
independent of how many other sites are occupied.

Use [kinetic (1)–(6)](wilson_forest_kinetic_dec19.md). For a product
$F$ of specified fundamental entries on two copies of each of $u$
path intervals and one or two copies of each of $v$ single bonds,
with fixed bounded endpoint incidence, we have
$$
              \operatorname{Tr}\rho W(F)^\dagger W(F)\le C^{u+v}.     \tag{4}
$$
In fact append the corresponding normalized matrices together by
one isometry. At each of a doubled interval's ends the extra
tensor splits as $1\oplus{\bf3}$. Adding this tensor has norm
ratio at most $(1+e^{N\epsilon'_N})^{1/N}$ by the adjoint limit
with the enlarged fixed cap. For the copies on a single bond
use [adjacent pairs (6)](wilson_static_pairs_dec19.md), also
with all previous factors retained. These ratios are bounded
above by a constant. The joint trace inequality and removal of
the factors $1/\sqrt2$ give (4), since retaining any one entry
in the output square can only decrease it.

For disjoint intervals $I$ on $P$, write
$M_I=\tfrac12\sum_{i,j\ {\rm end\ indices}} W(U(I)_{ij})^\dagger
W(U(I)_{ij})$. For $q$ nonempty intervals of total length $l$
one has
$$
                   \left\langle\prod_I M_I^2\right\rangle_\rho
                               \le C^q e^{C l/\beta}.               \tag{5}
$$
Indeed commute the middle two factors in the four lines on
each bond, as in kinetic §3. On a choice of $k$ commutator
bonds the fundamental commutators have norm at most $C/\beta$
on **all** harmonics by kinetic (1). The remaining intervals
number at most $q+k$. Fix the end indices at those cuts and
the original ends, with at most $2^{8q+8k}$ choices. Resum
the other indices. In each of the two columns in Cauchy–Schwarz
there are two copies on each intact interval and one on
each commutator bond. The maximum endpoint incidence is bounded
since $P$ is simple. Thus (4) gives at most $C^q(C/\beta)^k$
including choices of indices. The binomial sum proves (5).

Put $V(A)=K^{-1/2}AK^{1/2}$. For a scalar entry $X$,
$V(X)=W(\bar X)^\dagger$. Order the two lines in
$V(A)^\dagger V(A)$ by commuting factors on each bond.
The term with no commutator is $M_P$ by the end-index sum
and fundamental self-duality. With $k\ge1$ commutators
each column has one copy on at most $k+1$ intact intervals.
The square of a specified entry is dominated in form by
$2M_I$. Cauchy–Schwarz and (5) then bound the absolute error by
$$
 C e^{C L/\beta}[(1+C/\beta)^L-1]\le e^{C' L/\beta}-1 .
$$
All bounds are quadratic readings in $\rho$ on smooth vectors,
using the finite-band and harmonic convergence argument of
kinetic §3. Finally $V(A)^\dagger W(A)=1$, so
$1\le\langle M_P\rangle_\rho\langle V(A)^\dagger V(A)\rangle_\rho$.
When $\langle M_P\rangle_\rho\le1$ the second factor is at
most $e^{C'L/\beta}$. This proves (3) in both cases.

## 3. Fuse at both ends

Apply (3) a second time, now to the **output** of the
first comparison. At both ends the two new fundamentals
together have representation $1\oplus{\bf3}$. Consequently
$$
 \begin{aligned}
 e^{-C L/\beta}\tau_{R\otimes{\bf2}_x\otimes{\bf2}_y}
   &\le\tau_{R\otimes(1\oplus{\bf3})_x\otimes(1\oplus{\bf3})_y}\\
   &\le (1+e^{N\epsilon'_N})^{2/N}\tau_R .
 \end{aligned}                                                       \tag{6}
$$
This comparison uses nonzero representations and one enlarged
fixed local cap throughout. In particular (3),(6) compare the
two norms in either direction, with one log loss at most
$2\epsilon'_N+2\log(2)/N$ besides $C L/\beta$. Add the
pairs in a minimum length matching of the odd sites successively,
always using simple paths. Only endpoints count in the static
tensor. Equations (3),(6) give the second line of (1) after
increasing $\epsilon_N$ once. The paths of different pairs
need not avoid one another.

## 4. The Fourier tail at prescribed temporal holonomies

Keep a set $Y$ of $q\ge1$ spatial vertices. Integrate over all
other temporal holonomies, so $l=0$ outside $Y$. For an even-sized
set of odd sites in $Y$ use its indicator list $\pi$. Put
$D(l)=\sum_{x\ {\rm sites}}d(l_x)$. With $c$ from (1) we have
$$
 \boxed{\displaystyle
 \frac{\sum_{l:\,\pi(l)=\pi\ {\rm on}\ Y,\ l=0\ {\rm off}\ Y}
          d_l e^{c N D(l)/2} Z_l^{\rm stat}}
           {Z_{\pi}^{\rm stat}}
        \le\exp\{Cq(1+ N\beta\epsilon_N^2)\}.}                        \tag{7}
$$
Indeed for $0\le k\le\beta$ use $d(k)\ge k^2/(2\beta)$,
so $\epsilon_N k-(c/4)d(k)\le C\beta\epsilon_N^2$.
For larger $k$ the difference is nonpositive eventually
by $d(k)\ge k\log 2$. Reserve $(c/4)N d(k)$ in (1) for the
sum at each vertex, using $d(k)\ge k/(2\beta)$ for all
integers $k\ge1$ when $\beta\ge1$. The resulting series
of $(k+1)e^{-cNk/(8\beta)}$ is bounded by a constant.
The calculation allows $Y$ to be the whole spatial torus.

For $\pi=0$ the divisor in (7) is exactly $Z_1$.
The even series is the average under independent center flips
of the prescribed holonomies. The other parity components are
the corresponding signed averages. The characterization follows
from $\chi_{k}(-g)=(-1)^k\chi_k(g)$ for doubled spin $k$.
In each component the series majorizes the supremum over all
prescribed values by the dimension bound, and its unweighted
sum is attained at identity. For every fixed $\delta>0$ the
part where $D(l)\ge\delta\beta q$ costs at most
$e^{-c\delta N\beta q/4}$ in (7)'s units without its exponential
weight. This also holds for all even labels in **thermal** units.
For other parity components in thermal units include the factor
$\exp[N(C L(\pi)/\beta+\epsilon_N|\pi|)]$ from (1).
These estimates control arbitrarily large Fourier labels on
a fixed set without any global cost proportional to $N^3$ in
the logarithm. They still allow growth of the low-spin terms.
In particular the comparison for two separated odd sites
permits an exponential in $N L/\beta$, and the estimate for
one adjoint still permits $e^{o(N)}$.

[Finite calculations](check_wilson_static_distance_dec20.py)
test the extremal iteration, spin decompositions, ordered
matrix insertions, direct sums, matching and scalar tails.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
