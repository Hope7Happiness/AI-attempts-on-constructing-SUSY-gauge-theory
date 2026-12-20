# The cost of two odd Wilson parities and the all-even normalization

[Issue #270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201. Wilson–Majorana C14 and C18
at B08.5 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
20 December 2026 UTC. Input main
**4cc6811a73ec4b481b9fa2ce27d9e199f4e9358e**.

## 1. A two-site test with a sharp endpoint

Use [the static potential (1)–(5)](wilson_static_potential_dec20.md)
at **4edd1991955552e6af6884689b45737103503738**
and [static exclusion (1)](wilson_static_exclusion_dec20.md).
Keep $m\in J\Subset(-1,\infty)$, $\beta/\log N$ in a fixed
compact positive interval and the same spatial side and time
period $N$, including the original signed Majorana law.
Write $h=1/\beta$, $Z_l^{\rm stat}=\tau_l^N$ and take either
$a_l=d_l$ or $a_l=1$ as in static exclusion. Define
$$
 \begin{aligned}
 E&=\sum_{\substack{l\ {\rm lists}\\\text{all labels even}}}
                           a_l Z_l^{\rm stat},\\
 P(x,y)&=\sum_{\substack{l\ {\rm lists}\\
                   \text{odd labels precisely at }x,y}}
                           a_l Z_l^{\rm stat}.
 \end{aligned}
$$
These are the original parity traces including all labels
and all exterior sites. For $a_l=d_l$ they are the even
and the specified odd Fourier components at identity under
independent temporal center flips, by
[static color (1)](wilson_twist_charge_dec20.md).
The neutral term is $Z_1=Z_0^{\rm stat}>0$. Also $P(x,y)>0$,
by the path isometry of [static distance §1](wilson_static_distance_dec20.md).

Fix $x\ne y$ at a fixed nonzero spatial displacement.
Write $R=R(x,y)$ for [flow (5)](wilson_static_flow_dec20.md).
Then uniformly in the stated ranges,
$$
  \boxed{\displaystyle -\frac32 R-o(1)
     \ \le\ \frac{\beta}{N}\log\frac{P(x,y)}{E}
     \ \le\ \frac12 R+o(1).}                                        \tag{1}
$$
Moreover the following assertions are equivalent:
$$
 \boxed{\begin{aligned}
 &\exists\,c>0:\quad 0\le E/Z_1-1\le e^{-cN/\beta}
                                      \quad\text{eventually},\\
 &\limsup_{N\to\infty}\frac{\beta}{N}\log\frac{P(x,y)}{E}
                                                  < R/2 .
 \end{aligned}}                                                      \tag{2}
$$
This holds along any parameter sequence, or with uniform
bounds by taking the upper limit over parameters as well.
For nearest neighbors (1) has endpoints $-1/2$ and $1/6$.
The second line of (2) allows a **positive** leading cost
strictly below $1/6$ there. The comparison makes no claim
that the strict inequality holds on the critical interval.

Here is the quantitative formula. In $E$ retain $l_y=2$
and all other sites of the ball of radius $s$ about $y$
empty, calling this sum $E_s(y)$. Set
$$
     v_N=\frac{\beta}{N}\log(P(x,y)/E),\qquad
     w_{N,s}=\frac{\beta}{N}\log(E_s(y)/E),
$$
with value $-\infty$ for a zero numerator. We prove
$$
 \boxed{\displaystyle
 \lim_{s\to\infty}\limsup_{N\to\infty}
 \left|v_N-\max\left(-\frac32 R,\ \frac12 R+w_{N,s}\right)\right|
                              =0 .}                                 \tag{3}
$$
Translation invariance makes $E_s(y)$ independent of $y$.
The order of the limits is essential in the proof.

## 2. Selecting an input representative from an entire trace

Use the probability proportional to $a_l Z_l^{\rm stat}$ on
one prescribed parity pattern. Consider an event of probability
at least $e^{-D Nh}$, for fixed $D\ge0$, on a cutoff sequence.
We record three simultaneous selections on this conditional law.

* There is a fixed cap $K_D$ with $\max_z l_z\le K_D$ with
  probability tending to one. Indeed [static sectors (1)](wilson_static_sectors_dec20.md)
  with $p=2$, no exterior event and no total cap, bounds
  the original probability above height $K_D$ by $N^3$
  times the product there at $u=K_D+1$. At each fixed
  $j\ge15$ the quantity $\beta\log q_j$ tends to $j/216$.
  Choose a fixed height so that the sum of these limits
  on the reduction steps exceeds $D+2$. The finite
  multiplicity factors and $N^3$ have logarithm $o(Nh)$.
* With probability tending to one the list satisfies
  [potential (1)](wilson_static_potential_dec20.md) with
  $B_0=D+1$ in a ball of radius $\lfloor\log N\rfloor$
  about $y$. For each failing capped input select one
  output improving its trace by more than $e^{(D+1)Nh}$.
  Only sites of the ball change, without any cap on the
  output. Writing $n$ for its number of sites, the input
  weight divided by the output weight is at most $(K_D+1)^n$,
  and there are at most that many preimages per output.
  Hence the total conditional probability of these failures
  is at most $(K_D+1)^{2n}e^{-Nh}=o(1)$.
* For a fixed number of comparison maps from the event to
  other lists, each changing just $x,y$, suppose the map
  is injective there, the weight ratio at most a constant,
  and the sum over its possible outputs at most $H$.
  If the unnormalized mass of the event is $G>0$, then
  with probability tending to one, simultaneously,
  $$
        \frac{Z_{l'}^{\rm stat}}{Z_l^{\rm stat}}
                 \le e^{\sqrt{Nh}} H/G .                            \tag{4}
  $$
  Indeed the conditional mean of this ratio is at most
  a constant times $H/G$ by summing over the input.
  Apply Markov or use vanishing for $H=0$.
  The same proof applies on just a subset of the event,
  with the ratio set to zero elsewhere.

All limits in this selection apply along arbitrary admissible
sequences. Passing to a subsequence with stable local input
labels and limits of the fixed readings is then legitimate.
There is no division by the number of all exterior lists.

## 3. The two lower bounds

In the all-even probability the chance of any occupation
in a given fixed ball tends to zero. Indeed for any larger
fixed integer $j$, static exclusion with radius $2j$ leaves
at most one occupied vertex per $j$-ball except with
exponentially small probability. Spatial translation invariance
bounds the probability at a specified site by the reciprocal
ball volume plus that exception. Let first $N$ and then $j$
increase, and use a union bound for the given ball.
Thus with probability tending to one an increasing ball
about $y$ is empty, by a diagonal choice.

On such inputs create the two fundamentals on the empty
$x,y$ and retain all other labels. This is injective with
bounded weight ratio. Take (4) on the whole all-even
probability with $H=P(x,y)$, restricting this map to the
empty-ball event. Select inputs with the first two properties
of §2 too. The first row of potential §4 gives
$$
                \liminf v_N\ge-3R/2.
$$
Indeed the log of (4) divided by $Nh$ is at most
$v_N+(Nh)^{-1/2}$, whereas the left comparison is
$h^{-1}\log(\tau_{l'}/\tau_l)$. Apply this along any
subsequence testing the lower limit.

Next allow any $s=s_N\to\infty$ on which $w_{N,s}\ge-D$
for fixed $D$. Condition on the defining event of $E_s(y)$.
Take $H=P(x,y)$ and $G=E_s(y)$ in (4), splitting the adjoint
at $y$ and moving a fundamental to $x$. This is again an
injective change with bounded weight ratio. The selected
inputs have exactly the one adjoint in the limit. By the
second row of potential §4 with $x,y$ exchanged,
$$
              \liminf(v_N-w_{N,s})\ge R/2 .                          \tag{5}
$$
For the lower side of (3) this suffices. If that side
failed one could choose $s\to\infty$ and successively
larger violating cutoffs with fixed tolerance. The only
case left by the first lower bound has $w_{N,s}\ge-2R$
on a subsequence, where (5) applies.

## 4. Upper bound with both fusion outputs

Fix $s$. In the probability for $P(x,y)$ both odd labels
are one and every other vertex in an increasing neighborhood
is empty with probability tending to one. Indeed use static
exclusion at each fixed radius and take a diagonal sequence
as above. The prescribed odd labels cannot disappear.
Choose the neighborhood to contain the fixed $s$-ball.
Apply §2 to the full odd-pair law, restricted for the
comparison maps to these typical lists. Fuse at $y$,
emptying $x$, with two possible outputs, scalar and adjoint.
For each output separately the list map is injective and
the weight ratio at most four. Use $H=E$ and $H=E_s(y)$
respectively in (4), with $G=P(x,y)$.

Let $v$ be the subsequential limit of $\min(v_N,D_1)$
and $w$ that of $\max(w_{N,s},-D_1)$ with $D_1>2R+1$ fixed,
using §3 for the lower bound on $v_N$. For the selected
lists (4) gives
$$
 \frac{\tau_{\rm scalar}}{\tau_l}\le e^{h(-v+o(1))},\qquad
 \frac{\tau_{\rm adjoint}}{\tau_l}\le e^{h(w-v+o(1))}.              \tag{6}
$$
In (6) each numerator is the norm of the indicated modified
list, with the unchanged exterior of this particular input.

For any fixed path combination as in potential §4 let
$\theta$ be the limiting spatial squared norm of the scalar
projection. Its value is independent of the combination.
Indeed the coefficient product is center-invariant, its two
cut readings agree in the limit by the diagonal identity and
expansion of potential §2, and at a pure gauge the path
combination equals a single unitary. The adjoint squared
norm tends to $1-\theta$. In the tree frame the aligned spin
product has value $-3/4$ on the scalar and $1/4$ on the
adjoint, so $a_{xy}=1/4-\theta$.

Use the two Hölder arithmetic bounds of
[separation §2](wilson_static_separation_dec20.md)
with (6). If $u_j$ is a spatial projected square for
channel $j$ and $A_j$ the projected multiplication, the
corresponding form satisfies
$$
 \mathcal D(A_j,A_j)\ge
       \frac{1-\tau_j/\tau_l}{h}\,u_j
                 -\frac{\tau_j}{\tau_l}\frac{\|A_j\|^2}{Nh}.
$$
Consequently the full $\liminf\mathcal D$ is at least
$v-(1-\theta)w$. This bound is common to all fixed
combinations. The upper comparison of potential §4 before
taking the negative sign in (5), minimized over finite flows,
is $2a_{xy} R$. Hence
$$
 \begin{aligned}
 v&\le (1-\theta)w+2(1/4-\theta)R\\
  &=\theta(-3R/2)+(1-\theta)(R/2+w)
     \le \max(-3R/2,R/2+w) .
 \end{aligned}                                                       \tag{7}
$$
Since $w\le0$, the cut on $v_N$ could not be active in
the limit. The lower cut on $w_{N,s}$ does not change
the maximum since $D_1>2R$. This proves the upper side
for **each** fixed $s$. Together with §3 it proves (1),(3).

## 5. Neutral units

If the first line of (2) holds, $E_s(y)/E\le e^{-cNh}$
for every $s$. By (7) the upper limit of $v_N$ is at most
$R/2-\min(c,2R)<R/2$. Conversely if that first line fails,
there is a subsequence with
$$
       (E-Z_1)/E\ge e^{-o(Nh)} .
$$
Indeed for $z=E/Z_1-1\ge0$ use $z/(1+z)\ge\min(z,1)/2$.
For every fixed $s$ at least one isolated adjoint survives
on a nonempty all-even list with $b(l)=0$ in static
exclusion at radius $s$. Thus by translation invariance
and the union bound,
$$
      N^3\,E_s(y)/E
        \ge (E-Z_1)/E-e^{-c_s Nh}
$$
for some $c_s>0$. Take $s\to\infty$ slowly along this
subsequence so $w_{N,s}\to0$, using $\log N=o(Nh)$.
Equation (5) and (1) force $v_N\to R/2$ on this subsequence.
This proves (2).

In particular strictness at **one** fixed displacement
would control all even nonzero labels simultaneously in
the original thermal units. By [static color (1)](wilson_twist_charge_dec20.md),
for $a_l=d_l$ this also controls the supremum error of the
center-averaged temporal holonomy series from $Z_1$, since
the nonzero coefficients are nonnegative and the dimension
bound is attained at identity. Neither the strict bound
nor a bound for all odd parity components together follows
from (1). The two-end test keeps the full multiplicity sums.

The [exact checks](check_wilson_static_parities_dec20.py)
cover the weighted selections, the fusion-channel costs,
the parity preimages and the trace comparison.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
