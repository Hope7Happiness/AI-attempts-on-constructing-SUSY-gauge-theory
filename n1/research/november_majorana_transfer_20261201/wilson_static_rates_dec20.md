# The full Wilson parity trace at any fixed set of odd sites

[Issue #270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201. Wilson–Majorana C14 and C18
at B08.5 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
20 December 2026 UTC. Input main
**06b428d2c213a334d72547509bcbdfd63708e6f3**.

Use [the parity trace §§1–2](wilson_static_parities_dec20.md)
and [the spin comparison (1)–(6)](wilson_static_intertwiner_dec20.md)
at **203e70e6f8feab9a260949ca9041c503cd78657f**.
Keep the original signed thermal measure, negative Majorana exponent
and charge divisor, periodic links and spatial spin, antiperiodic
temporal spin, $m\in J\Subset(-1,\infty)$, $\beta/\log N$ in a
compact positive interval and $h=1/\beta$. Work at side and period
$N$, with either $a_l=d_l$ or $a_l=1$ throughout.

## 1. Statement

Let $F$ be a fixed finite set of $n>0$ spatial sites lifted
from $\mathbb Z^3$, with $n$ even. Write $P(F)$ for the sum
of $a_l Z_l^{\rm stat}$ with odd labels precisely on $F$,
and $E$ for the all-even sum. For $a_l=d_l$ these are the
center Fourier coefficients at identity of
[static color (1)](wilson_twist_charge_dec20.md). Both sums
are positive. For $P(F)$ append fundamental pairs on paths
joining the sites to the nonzero neutral space, as in
[static distance §2](wilson_static_distance_dec20.md).
The tensor product of those bond multiplications is an
isometry even when the paths share bonds.

On one fundamental at each site in $F$ use the Hermitian
operator $H$ of spin comparison (1). Denote its least
eigenvalue in doubled total spin $k$ by $\lambda_k(F)$.
The possible $k$ are $0,2,\ldots,n$ by successive coupling
to one fundamental. Write $C_k=k(k+2)/4$ as in
[flow §1](wilson_static_flow_dec20.md) and $G_0=G(o,o)$.

Choose any one fixed root $o$. For radius $s$ in graph distance
let $E_{k,s}$ be the sum in $E$ with label $k$ at $o$ and
all other sites of the ball empty. Do not restrict the exterior.
Use
$$
 v_N(F)=\frac{\beta}{N}\log\frac{P(F)}E,\qquad
 w_{N,k,s}=\frac{\beta}{N}\log\frac{E_{k,s}}E
$$
with $\log0=-\infty$. Then uniformly in the stated ranges,
$$
 \boxed{\displaystyle
 \lim_{s\to\infty}\limsup_{N\to\infty}
 \left|v_N(F)-
 \max_{k\in\{0,2,\ldots,n\}}
         [w_{N,k,s}+2G_0 C_k-\lambda_k(F)]\right|=0 .}              \tag{1}
$$
In the same order of limits, for each fixed even $k$,
$$
 \boxed{\begin{aligned}
 \lim_{N\to\infty}w_{N,0,s}&=0\qquad(s\text{ fixed}),\\
 \lim_{s\to\infty}\limsup_{N\to\infty}
               (w_{N,k,s}+2G_0 C_k)&\le 2G_0 k,\\
 -\lambda_0(F)\le\liminf_N v_N(F)
 &\le\limsup_N v_N(F)
      \le\max_{k\in\{0,2,\ldots,n\}}[2G_0 k-\lambda_k(F)] .
 \end{aligned}}                                                     \tag{2}
$$
The term $2G_0 C_k$ is the full energy of the one-site spin.
The upper bound $2G_0 k$ is linear in the doubled spin.
It prices all the exterior lists together.

## 2. Extracting a comparison from an event

We use the selection proof in parity trace §2. Its three
selections apply to any prescribed parity pattern here.
For clarity, on an event of relative mass at least $e^{-DNh}$
for fixed $D$, choose a bounded cap on the input spins by
[static sectors (1)](wilson_static_sectors_dec20.md). The
chosen height is independent of the exterior. Exclude inputs
with a same-parity improvement in the ball of radius
$\lfloor\log N\rfloor$ by more than $e^{(D+1)Nh}$ in
multiplicity trace. For each such input choose one improved
output. Per output the input count and the weight ratio
are each bounded by $(K_D+1)^{O((1+\log N)^3)}$ for the
chosen cap $K_D$. Hence the conditional probability of
exclusion tends to zero as in that selection. This gives
matrix current (1) with $B_0=D+1$, since the thermal roots
are $N$th roots. No cap on the improved output is used.

For any fixed finite collection of changes on prescribed
sites, injective on the event with bounded ratio of input
to output weights, let $Z_{\rm in}$ be the event sum and
$Z_{\rm out}$ any upper bound on the sum over one change's
images. The conditional mean of $Z_{l'}^{\rm stat}/Z_l^{\rm stat}$
is at most $C Z_{\rm out}/Z_{\rm in}$ by summation. Thus
simultaneously with probability tending to one
$$
        h^{-1}\log(\tau_{l'}/\tau_l)
       \le\frac{\log(Z_{\rm out}/Z_{\rm in})}{Nh}
                                   +(Nh)^{-1/2}.                     \tag{3}
$$
Use Markov's inequality with factor $e^{\sqrt{Nh}}$. On
a zero image sum the ratio vanishes. One may also use this
on a typical subset, setting the ratio to zero elsewhere
in taking the mean. When the input and output local labels
are fixed and the exterior unchanged these maps are injective.
All estimates precede extraction of the common subsequence
of matrix readings.

For the all-even law any fixed ball is empty with probability
tending to one. Indeed for fixed $j$ the probability of two
occupied sites at distance at most $2j$ is exponentially
small by [exclusion (1)](wilson_static_exclusion_dec20.md).
Translate the ball of radius $j$ and bound the mean number
of occupied sites in it by one plus the volume times that
exception. Let $N$ and then $j$ tend to infinity, and apply
the union bound for the original fixed ball. This proves the
first line of (2). In the $P(F)$ law every fixed ball
containing $F$ has just the fundamental at each site of $F$
with probability tending to one. Apply the same exclusion
at a fixed radius larger than the diameter. Each odd site
must be occupied, a larger odd label is excluded, and an
even nonzero label would be either too large or next to a
prescribed charge within that radius. In both selections
one can take a slowly increasing ball by diagonalization.

## 3. Two directions of the comparison

In the all-even law on the typical empty ball create $F$
with one fundamental per site, leaving everything else
unchanged. Use $Z_{\rm in}=E$, $Z_{\rm out}=P(F)$, extending
the ratio by zero as in §2. The input limit is the trivial
spin with weight one. Map it into a total singlet attaining
$\lambda_0(F)$. Spin comparison (6) and (3) give
$\liminf_N v_N(F)\ge-\lambda_0(F)$.

Fix even $k\le n$. Take any sequence $s=s_N\to\infty$
on which $w_{N,k,s}\ge-D$. Use the event defining $E_{k,s}$,
$Z_{\rm out}=P(F)$, with the local change from $k$ at $o$
to $F$. The local input limit is a single irreducible spin,
so the whole copy has weight one. Map that copy to a least
energy copy of doubled spin $k$ in the output. By the same
two inequalities,
$$
          \liminf_N [v_N(F)-w_{N,k,s}]
                                 \ge 2G_0 C_k-\lambda_k(F).         \tag{4}
$$
If the lower side of (1) fails, take successively larger
radii and cutoffs violating it by a fixed tolerance. The
maximizing $k$ is fixed on a subsequence. The singlet lower
bound forces $w_{N,k,s}$ to be bounded below there, so (4)
gives a contradiction. One may choose the cutoffs sufficiently
large that the balls do not wrap.

Conversely fix $s$ large enough to contain $F$. In the typical
increasing ball for $P(F)$, simultaneously compare to every
single-site spin $k=0,2,\ldots,n$ at $o$ and the other sites
empty. Use $Z_{\rm in}=P(F)$, $Z_{\rm out}=E_{k,s}$ for each.
The limiting density matrix on the $n$ fundamentals has trace
one. Some total-spin energy copy has positive weight.
If its energy is $\lambda$ in spin $k/2$, (3) and
spin comparison (6) for the map onto the single-site spin give
$$
        \limsup_N [v_N(F)-w_{N,k,s}]
                 \le 2G_0 C_k-\lambda
                 \le 2G_0 C_k-\lambda_k(F) .                        \tag{5}
$$
Here (5) is on the extracted subsequence. The corresponding
image cannot have zero trace eventually on it, by the
positive input projection and the Hölder bound of spin
comparison §3. Start with any subsequence violating the
upper side of (1) for this fixed $s$. The extraction and
(5) contradict it. This proves (1), without a limiting
assumption on the relative weights of the distinct total spins.

## 4. Splitting a large spin in the same parity pattern

Take $k=2j>0$ and $s_N\to\infty$ with $w_{N,k,s_N}$ bounded
below. Choose $j$ distinct sites at fixed locations
$z_1,\ldots,z_j$. Replace the input spin $j$ at $o$ by one
adjoint at each of these sites, and keep every exterior label.
For large $N$ the replacement is inside the ball. Its image
is in $E$, so (3) uses $Z_{\rm out}=E$. In total spin $j$
the tensor product of the $j$ adjoints has a single copy.
On it each pair of adjoints has spin two, by symmetry of
all $2j$ fundamental slots. Hence each pair product has
eigenvalue $(6-2-2)/2=1$. The energy there is
$$
                 4G_0j+4\sum_{\substack{1\le i<l\le j\\
                                  {\rm adjoint\ pairs}}}G(z_i,z_l).
$$
Spin comparison (6) and (3) bound
$\limsup_N (w_{N,k,s_N}+2G_0 C_k)$ by this expression.
Separate the sites **after** the cutoff limit. $G(x,y)$
tends to zero with separation by Fourier integrability
in three dimensions. Equivalently, remove a ball of
radius $\epsilon$ around zero at an integral cost $C\epsilon$
and integrate by parts away from it with a smooth cutoff.
Then let $\epsilon$ tend to zero. This proves the second
line of (2) by the same diagonal selection as in §3.
If $w$ is unbounded below along a proposed violating
sequence, pass to the terms above the fixed violating
threshold. Applying (1) proves the final line of (2).

For two sites $x,y$ the energies from (1) of spin comparison
are $3R(x,y)/2$ and $4G_0-R(x,y)/2$. Thus (1) recovers
the two-site result with its still undecided adjoint term.
The [six-site calculation](wilson_static_six_dec20.md)
uses (2) without assuming a cost for an isolated adjoint.

[Exact checks](check_wilson_static_rates_dec20.py) test the
full weight sums, label replacement and the spin comparison
at finite distance.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
