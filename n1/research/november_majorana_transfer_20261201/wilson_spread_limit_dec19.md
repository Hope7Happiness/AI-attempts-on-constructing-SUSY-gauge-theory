# Uniform Wick comparison for the signed Wilson current sheets at all times

[Issue #270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201. Wilson–Majorana C14 and C18
at B08 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
19 December 2026 UTC. Input main **d0ad57bc81ae08dee18dc65fa3ef16c35a99e497**.
Inputs include [the complete interval calculation](wilson_spread_interval_dec19.md)
at **e5078c1a9e50e5d25c4bfdc0fe6c82f6b0ccba87**
and [the all-order bound](wilson_spread_series_dec19.md) at
**c373a26f9d2b9b5d46f236d8a5a3732a55738639**.

## 1. The full list of currents

Use the signed physical expectation $A$ and all assumptions
of the all-order bound, including (1) there. Thus $N\ge36$,
$\beta=4/g^2$ with $\beta/\log N$ in a compact positive interval,
$m\in J\Subset(-1,\infty)$, periodic links and spatial spin,
antiperiodic temporal spin, negative Majorana exponent and
original charge divisor. Use $S_\mu/g$, $\chi/g$, $T_0/g$ or
the indicated bounded spinor readouts. The complete clovers
and all contacts are retained. The spatial profiles satisfy
$\|f_i\|_2\le1$, $\|f_i\|_\infty\le1/N$ on the spatial counting
measure, including the Ward profile $N^{-3/2}$.
For the free reference $A_{\rm free}$ use the two independent
Wick calculations of interval §1 at the **same** $N,m$.

For each ordered list form the skew matrix with entries
$A_{{\rm free},ij}$ above the diagonal, the free two-row
expectations in the original order. Denote this matrix by
$C_{\rm free}$ only in this note. It is not the Majorana
charge matrix. For $k=2h$ labels define the error by
$$
 \Delta_{2h}=
    \sup\big( |A-A_{\rm free}|
               + |A_{\rm free}-\operatorname{Pf} C_{\rm free}|\big)
$$
over all such profiles, components with fixed readout bound,
masses and **all time tuples**. Then
$$
 \boxed{\displaystyle
       \lim_{N\to\infty}
       \sum_{h\ge1\ {\rm pair\ counts}}
           \frac{R^{2h}}{(2h)!}\Delta_{2h}=0
                       \qquad (0\le R<\infty).}                     \tag{1}
$$
In particular this is a comparison uniform on compact disks
of the factorial series with the supremum at each order.
One may also replace the free pair entries in the Pfaffian
comparison by the actual two-row expectations. Odd orders
are zero. No assertion about total variation of the original
fine-history gauge law is needed.

## 2. Free cycles, including long time gaps

In the free calculation two pairings give the alternating
cycles of interval §6. At any time gap both edge kernels
are bounded in spatial operator norm by that proof.
For a gauge edge with center time distance $d$ the bound
can be taken $C/(1+d)$. Indeed the discrete Fourier
coefficient of a bounded-variation function at nonzero
cyclic frequency $j$ has absolute value bounded by
$$
             \frac{\operatorname{Var}}{N|1-e^{2\pi i j/N}|}
               \le \frac{\operatorname{Var}}{4\min(j,N-j)}
                      \qquad(1\le j<N).
$$
Multiply the defining sum by the denominator phase difference
and shift its index cyclically. Interval §6 gives uniform
variation at fixed spatial momentum. The bounded clover
offsets change only the constant. The zero frequency uses
the uniform bound one before the readouts.

For a cycle of length $l$ use two profile diagonals in
Hilbert–Schmidt norm and the other $l-2$ in operator norm.
The resulting cost is $C^l N^{2-l}$, retaining any single
long-gauge-edge improvement. Thus for fixed $k$ every cycle
of length at least four contributes a vanishing error,
uniformly in all placements. When all cycles have length two
the two pairings coincide. The gauge pairing has positive
Wick sign, and the fermion pairing has exactly the Pfaffian
sign. Their contributions sum to $\operatorname{Pf} C_{\rm free}$.
For separate groups at mutual time distances at least $d$,
the Pfaffian differs from the signed product of the group
Pfaffians by at most $C_k/(1+d)$, since every omitted pairing
has a crossing pair. The same argument works with the
reflected readouts of interval §1.

For later use the **whole** free expectation has a better
order majorant than the count of two independent pairings.
Condition on the real Gaussian face variables. At each
vertex $i$ let $v_i$ be the resulting gluino coefficient
row, on the entire designated slice. Each of its spin and
color entries is $f_i(x)$ times a bounded linear combination
of the scaled face coordinates. By scalar Minkowski on
squared entries and Gaussian moments,
$$
        \left(\mathbb E\|v_i\|_2^k\right)^{1/k}\le C\sqrt k
                          \qquad(k\ge2).
$$
Here each individual Gaussian variance is bounded by the
projection norm and $\sum_{x\ {\rm sites}}|f_i(x)|^2\le1$.
Conditionally, the ordered free fermion reading costs at most
$C^k\prod_i\|v_i\|_2$. Indeed use one
[coherent compression (4)](wilson_joint_odd_blocks_dec14.md)
at each time: a linear row in the auxiliary representation
has norm bounded by its Euclidean length times a uniform
constant, by the canonical anticommutators of §2 there.
Between times $F_0$ has its ordinary positive thermal trace
with the prescribed spin signs. Use Schatten Hölder with
the available powers as in interval §6. Thus
$$
                   |A_{\rm free}|\le(C\sqrt k)^k
                               \le C_2^k\sqrt{k!}.                  \tag{2}
$$
This argument takes absolute values only after the ordered
free fermion evaluation.

## 3. A centered bounded interval at asymmetric times

Let $T=G_1^\dagger G_1$ on neutral invariants,
$\tau=Z_1^{1/N}$ and $\rho=T^N/Z_1$ as in interval §3.
For a group on $s$ consecutive slices of bounded width,
write $M$ for its complete interval operator between
kinetic square roots divided by $\tau^s$. Put
$$
 u=\operatorname{Tr}(\rho^{1-s/N}M),\qquad M_c=M-u\rho^{s/N}.
$$
The norm calculation of series §§1–2 before closing the
trace gives
$$
                 \|M\|_{N/s}+\|M_c\|_{N/s}\le C_k .                  \tag{3}
$$
Indeed all crossing bonds are inside the group and its two
outer cuts are neutral. Apply exactly the same $2N$-norm
bounds on the $2s$ halves, including the joint multiplications,
then Hölder without a trace. The resulting norm of $M$ bounds
$|u|$ by the remaining neutral power.

For $0\le v\le N-2s$ let
$$
 F(v)=\|\rho^{(N-2s-v)/(2N)}M_c \rho^{v/(2N)}\|_2^2 .
$$
We have $F(v)\to0$ whenever $v,N-2s-v\to\infty$, uniformly
with the stated controls. To prove this, $F$ is log convex
by the positive sum over transfer eigenvalue ratios, with
finite endpoint norms by (3). For a fixed positive integer $L$,
$F(L)$ is the joint centered reading of the interval and
its adjoint with $L$ blank slices between them. The other
endpoint $F(N-2s-L)$ uses the reversed order. Composition
of two intervals across zero vacant slices already inserts
one full kinetic kernel between distinct endpoint slices.
The adjoint rule and bounded-interval comparison apply to
both orders and to the individual means. By §2 their
limit superiors are bounded by $C_k/(1+L)$ with the constant
independent of $L$. The comparison error at fixed $L$ may
depend on $L$ and goes to zero first. Convexity between
these endpoints and then $L\to\infty$ prove the claim,
also for a noninteger $v$.

Assume there are at least two groups and the preceding
blank gap of this one is at least $\delta N$ with fixed
$\delta>0$. Let its next blank gap $b$ tend to infinity.
Choose $v=\min(b,\lfloor N/3\rfloor)$ and fixed
$0<\theta<\min(1,\delta)$. Three-lines between (3) and
$F(v)^{1/2}$ gives
$$
 \begin{aligned}
 \|\rho^{\theta(N-2s-v)/(2N)}M_c\rho^{\theta v/(2N)}\|_p
            &\le C_k^{1-\theta}F(v)^{\theta/2}\longrightarrow0,\\
                 1/p&=(1-\theta)s/N+\theta/2 .
 \end{aligned}                                                       \tag{4}
$$
Use the affine complex powers on the two sides, whose imaginary
parts are unitary. Finite spectral compressions give the same
bound, hence the result by Schatten duality. The two powers
in (4) fit into the adjacent gaps even after reducing both
gaps by a quarter. Together with $s/N$ their sum is $1/p$.
In particular the shorter gap may diverge arbitrarily slowly.

## 4. Removing the groups and taking differences

First take a fixed number of bounded-width groups, every
intervening blank gap $b_i$ tending to infinity. Take the seam
in a blank gap with its prescribed continuation and keep the
permutation sign for the chosen cyclic order. In this order let
$G$ be the joint reading minus the product of the group means.
For a fixed order $j_i\ge0$ let $\nabla_i$ be the forward
translation difference of group $i$ with its profile held fixed.
Then
$$
 \boxed{\displaystyle
      \left(\prod_{i\ {\rm groups}}\min(b_{i-1},b_i)^{j_i}\right)
           \left|\prod_{i\ {\rm groups}}\nabla_i^{j_i}G\right|
                       \longrightarrow0 .}                         \tag{5}
$$
Centered differences are allowed as well. The same sign is
used on both terms of the difference, restoring the original
order after the estimate.

For a proof first shift groups by complex $z_i$ of modulus
less than $\min(b_{i-1},b_i)/8$. Replace the intervening
normalized powers by $\rho^{(b_i+z_{i+1}-z_i)/N}$ cyclically,
as in [sheet rosters (8)](../joint65_20261211/wilson_sheet_rosters_dec12.md).
The real gap lengths are at least $3b_i/4$. The expression
is holomorphic at fixed cutoff by factoring a positive real
power out of each gap and approximating the remaining trace
by finite spectral sums. Every positive power is trace class
at fixed cutoff by factorial decay of the one-bond multipliers.
Integer shifts in the disks give the original translated
products with continued signs.

Choose a largest original gap, of length at least $N/(2k)$
eventually. In the group following that gap substitute
$M=M_c+u\rho^{s/N}$. The term with $M_c$ tends uniformly to
zero by (4), using the available real lengths and keeping
the imaginary powers as unitaries. Use (3) on the other groups
and Hölder on the remaining powers, whose reciprocal exponents
complete one. In the second term the group is removed and the
two adjacent gaps plus its width combine into a new gap.
The imaginary increments telescope and the available fraction
of the combined gap remains at least $3/4$. Continue from this
gap until one mean is left. For odd groups the mean vanishes,
so the procedure ends at the first such removal. This proves
uniform vanishing on the disks. Cauchy estimates on disks
of half their radii and the unit interval integral formulas
for finite differences give (5), since every fixed sequence
of real unit shifts eventually lies inside those smaller disks.

Now consider any sequence of placements at fixed order.
Pass to a subsequence with fixed cyclic order and each
successive distance either bounded or tending to infinity.
Join the bounded distances, retaining the clover collars.
If only one group remains use interval (1). Otherwise use
(5) at difference order zero and interval (1) on the means.
The free product has the same limit difference by §2.
This proves $\Delta_{2h}\to0$ for each fixed $h$.
The bound (2), series (2) and the analogous pair count on
the free Pfaffian dominate the summands of (1) by
$(C R)^{2h}/\sqrt{(2h)!}$, using
$(2h)!/(2^h h!)\le\sqrt{(2h)!}$. The sum converges on every
compact disk. The same majorant and fixed-order comparison
apply to the Pfaffian of the actual pair readings.
This proves (1).

The time $N/3$ and the common mass searches are included when
$3\mid N$. The error in (1) is additive. Even (5) at that
separation supplies no $N^{-4}$ control of the pair error
at zero spatial momentum. In particular this procedure does
not divide the physical Ward signals or identify a mass root.

The [finite checks](check_wilson_spread_dec19.py) test the ordered
identities, signs, counts and exponents on explicit inputs. See the
[separate review](wilson_spread_checks_review_dec19.md) for their scope.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
