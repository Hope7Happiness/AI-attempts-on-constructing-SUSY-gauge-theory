# Conditional plaquette energies and the overlap count

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, C14 and C18 at B08.5.
Li Botao, operator. OpenAI Codex GPT-6 /root, 19 December 2026 UTC.
Use the [thermal density](overlap_link_fisher_dec19.md),
[complete count](overlap_count_energy_dec19.md) and
[heat observation](overlap_collision_heat_dec19.md) at
**3eb2310464e02593677a9f4c958b5fa5c94e6a69**. Keep $0<u\le1$,
$s=\beta^{-53/50}$, $V=N^4$ and a fixed source origin. The same
bounds hold conditionally on the origin in the translated law.
All logarithms are natural. For random variables $U,B$ use mutual
information $I(U;B)$ equal to the relative entropy of the joint law
with respect to its product of marginals.

## 1. A conditional estimate on the original sample

Write $E_f=1-\operatorname{Tr}(U_f)/2$ for the fundamental deficit on
a face. For **any** observation $B$ of the physical sample with
$I(U;B)\le C_l V s$, including randomized measurements,
$$
 \boxed{\displaystyle
 \sum_{\substack{f\\\mathrm{faces}}}
 E_u\left(E_u[\beta E_f\mid B]-\tfrac34\right)^2
                   \le C'_l V\beta^{-3/50}.}                        \tag{1}
$$
This includes the exact count $J$ and a list of at most $C V s$
binary readings of arbitrary gauge observables. It also permits a
full noisy observation as in §4. The square is on the conditional
mean. The individual scaled deficits have nonvanishing fluctuations.

## 2. Tilt by an arbitrary real face profile

Use the pure probability $\mathbb P_{\rm g}$ from
[the pressure estimate §§2–4](overlap_reflected_pressure_dec16.md).
Let $H=3^{\lfloor(\log_3\beta)/8\rfloor}$ and $\ell=1+\log\beta$.
For deterministic real $t_f$, $|t_f|\le c$ for a sufficiently
small absolute $c>0$, we prove
$$
 \log\mathbb E_{\rm g}
 \exp\!\left[\sum_{\substack{f\\\mathrm{faces}}} t_f(\beta E_f-3/4)\right]
       \le C\left(V\ell/H+\sum_{\substack{f\\\mathrm{faces}}}t_f^2\right).
                                                                        \tag{2}
$$

Remove the same constant at identity in numerator and denominator.
Tile by the open cubes of side $H$. Discard crossing face weights
in the numerator, since the changed coefficients $1-t_f$ are positive
and $w(U_f)/w(1)\le1$. Their centering costs at most $CV/H$ in log.
The denominator is bounded below by the second estimate of
[reflected pressure (5)](overlap_reflected_pressure_dec16.md).
For each cube the internal integral, before centering and with
$G$ the open Gaussian mass, is bounded above by
$$
 G e^{C H^3}\,
 \mathbb E_Q
 \exp\!\left[\tfrac\beta2\sum_{\substack{f\\\mathrm{internal}}}
                                    t_f |(BX)_f|^2\right].            \tag{3}
$$
Here $B$ in $BX$ is the ordinary real link curl in the tree chart,
$Q=\|BX\|^2/2$, and the expectation uses precision $\beta Q$.

To check the extension of that estimate to the varying profile, write
$E$ for the sum of the internal deficits. On $\beta E>A_0 H^4$ use
the same high-energy estimate at coefficient at least $3/4$.
It costs at most $G e^{-c_{A_0}H^4}$, with $c_{A_0}$ arbitrarily
large for large $A_0$. The expectation in (3) is at least
$e^{-C H^4}$ by the Gaussian first moment. On the complement use
[tree roots (2)](../november_majorana_transfer_20261201/wilson_tree_roots_dec16.md).
With $d=\max_e|X_e|$ one can use a root with
$\|X\|_2\le C H\sqrt E$, $d^2\le C H E$. The vector of internal
chords differs from $BX$ in Euclidean norm by at most
$C d\|X\|_2$, by the four-factor expansion and bounded incidence.
Thus
$$
 \sum_{\substack{f\\\mathrm{internal}}}
  \left| E_f-\tfrac12 |(BX)_f|^2\right|\le C H d E .
$$
Indeed $Hd\le C_{A_0} H^{7/2}/\sqrt\beta$ tends to zero.
The weighted error in the exponent is at most $C_{A_0} H^5d$.
In the tilted Gaussian each off-tree real coordinate has variance
at most $6H/\beta$ by the path filling and quadratic comparison.
The exponential of the maximum costs at most
$C_{A_0}(\log H+H^{11}/\beta)\le C_{A_0}' H^3$ in log, summing
over both signs of coordinates and all roots. The Gaussian curl law
is root independent. This proves (3).

On the full face space let $P_{\rm box}$ project onto open curls,
extended by zero on deleted faces, in one color. Thus $\sqrt\beta BX$
has covariance $P_{\rm box}$ independently in each of the three
colors. Let $T$ be diagonal with entries $t_f$. With
$M=P_{\rm box}T P_{\rm box}$ the log of the product of the Gaussian
expectations in (3) is
$$
 -\tfrac32\operatorname{Tr}\log(1-M)
 \le \tfrac32\operatorname{Tr}(P_{\rm box} T)
     +C\sum_{\substack{f\\\mathrm{faces}}} t_f^2 ,
$$
by $\|M\|\le c$, $\|M\|_{\rm HS}^2\le\|T\|_{\rm HS}^2$.
The periodic curl projection $P$ differs from $P_{\rm box}$ in rank
at most $CV/H$ by [the local loop comparison (3)](running_local_wilson_law.md).
This changes the linear trace by at most $CV/H$ by the trace norm.
Its diagonal is exactly $(V-1)/(2V)$ by translation, axis symmetry
and rank $3(V-1)$ from the nonzero momenta. Hence the uncanceled
linear term after centering costs at most $C(1+V/H)$. This proves (2).

## 3. Entropy and the large faces

Let $P_B$ denote the posterior law of $U$ given the observation.
The relative entropy with respect to the pure probability obeys
$$
 E_u D(P_B\Vert\mathbb P_{\rm g})
 =D(\mathbb P_u\Vert\mathbb P_{\rm g})+I(U;B)
 \le C_l V s.                                                       \tag{4}
$$
Here $\mathbb P_u$ is the full origin-fixed gauge law.
The identity follows by splitting the log density. Jensen under
$\mathbb P_u$ and the real second moment of
[the thermal chart §1](overlap_thermal_chart_dec19.md) give the bound
on the first term.

Put $b_f=E_u[\beta E_f\mid B]-3/4$. Apply (2) separately for each
posterior to $t_f=c'\operatorname{sgn}(b_f)\min(1,|b_f|)$.
The entropy inequality follows by taking the relative entropy to
the exponentially tilted pure probability. Choose $c'$ small enough
to absorb the quadratic error into half the linear reading. By (4),
$$
 E_u\sum_{\substack{f\\\mathrm{faces}}}\min(b_f^2,|b_f|)
                    \le C_l V\ell/H .                                \tag{5}
$$
For the square on large readings, set $L=48\ell$.
For any subset of faces the pure exponential moment at coefficient
$1/6$ costs $C$ per face by
[heat (3)](overlap_collision_heat_dec19.md). Since
$e^{(y-L)_+/6}\le1+e^{-L/6}e^{y/6}$, expand the product to obtain
$$
 \log\mathbb E_{\rm g}
   \exp\!\left[\tfrac16\sum_{\substack{f\\\mathrm{faces}}}
                               (\beta E_f-L)_+\right]
                     \le C V e^{-L/6}.
$$
Using the same entropy inequality for the full prior gives
$E_u\sum_{f\ \mathrm{faces}} (\beta E_f-L)_+\le C_l V s$.
For $|b_f|\le 2L$ use (5) at cost $2L$. Otherwise $b_f>2L$
and $b_f^2\le4\beta(b_f-L)_+$ since $E_f\le2$. Conditional
Jensen therefore bounds the entire left side of (1) by
$C_l V(\ell^2/H+\beta s)\le C_l' V\beta^{-3/50}$.

## 4. The information in a full heat observation

Let $Y$ be observed at time $t$ as in the heat calculation, and
$z=e^{-3t}$. For all sufficiently large fixed $t_0$ and all
$t\ge t_0$ such that $z^{10}\le s$, we have
$$
 \boxed{\displaystyle
 I(J;Y)\le C_l V\big(\beta^{-103/50} z^8+z^{10}\big),\qquad
 v(t)\le \tfrac12 l^2 I(J;Y).}                                       \tag{6}
$$
The information bound also holds for any gauge-invariant label of
entropy at most $C_l V s$ determined, possibly at random, from the
sample before observation. Its randomization and that of the heat
channel must be conditionally independent given $U$.

For the proof include independent Haar vertex frames **after**
drawing $J$, then observe the rotated links. The joint law of
$(J,Y)$ is unchanged. In (4) take $U$ to be the original field
**before** these frame rotations. For $B=(J,Y)$,
$$
 I(U;B)=I(U;J)+I(U;Y\mid J)
 \le \log(l+1)+E_u D(Q_t^U\Vert Q_t^1)
 \le \log(l+1)+C_l V(\beta^{-2}z^8+z^{10})\le C_l' V s .
$$
The second term uses the chain rule for a change of reference
conditionally on $J$, then [heat (4)–(5)](overlap_collision_heat_dec19.md).
Thus (1) applies. Revealing the unrotated links instead would not
give this information estimate.

For the next link $e$ in the exposure order write $Y_{<e}$ for the
earlier observations. In [heat (6)](overlap_collision_heat_dec19.md)
replace each $\operatorname{Tr}U_f$ by $2-3/(2\beta)$ and omit
the remainder. This defines a reference predictive density for
$Y_e$ given $Y_{<e}$. Each term of the sum has zero integral over
$Y_e$, and the density is at least $1/2$ for $t\ge t_0$. The true
predictive density given $J,Y_{<e}$ is obtained by averaging the
original expansion over $U$ conditional on those data. Its difference
from the reference is bounded in absolute value by
$$
 C z^4\beta^{-1}\sum_{\substack{f\ni e\\\mathrm{faces}}}
        \left|E_u[\beta E_f\mid J,Y_{<e}]-\tfrac34\right|+Cz^5.
$$
The reference does not use $J$. Sum the conditional relative
entropy bounds obtained by squaring this display and multiplying
by two. Each face has four edges. The expected square of each
centered conditional mean is at most the corresponding one with
all $Y$ revealed, by the tower property and Jensen. The chain
rule and (1) give the first bound in (6). The posterior total
variation argument of heat §5 applied to the count gives the second.

In particular [heat (1)](overlap_collision_heat_dec19.md) holds
with its same short time and the earlier upper time
$$
           t_+=\frac{\log V-(103/50-\delta)\log\beta}{24},
                       \qquad 0<\delta<2 .
$$
At this time $V\beta^{-103/50}z^8=\beta^{-\delta}$ and
$Vz^{10}=V^{-1/4}\beta^{(103/50-\delta)5/4}$.
At the older time $(\log V-2\log\beta)/24$, the raw comparison to
flat links costs order one in the upper bound, whereas (6) tends to
zero there. The count susceptibility and the remaining heat integral
still enter in full. No estimate here asserts a strictly positive
vacuum fraction or gives a grade change.

## 5. The full field for a coupling response

For this application let the coefficient of the Wilson term at
each face vary separately. Write $\partial_{\beta_f}$ for its
derivative evaluated on the original diagonal, keeping $u$, the
terminal rows and the collar fixed. For every gauge-invariant
binary event $B$ of nonzero probability strictly below one, specified
independently of these coefficients, (1) gives
$$
 \sum_{\substack{f\\\mathrm{faces}}}
 \frac{|\partial_{\beta_f}\Pr_u(B)|^2}
      {\Pr_u(B)(1-\Pr_u(B))}
 \le C_l V\beta^{-103/50},\qquad
 \sum_{\substack{f\\\mathrm{faces}}}|\partial_{\beta_f}d(u)|^2
 \le C_l V\beta^{-103/50}\operatorname{Var}_u J.                    \tag{7}
$$
Indeed differentiation inserts $1-E_f$ and removes its full mean.
For a binary label the first summand equals
$\operatorname{Var}_u(E_u[E_f\mid\mathbf1_B])$. For the count,
$\partial_{\beta_f}d(u)=-\operatorname{Cov}_u(J,E_u[E_f\mid J])$.
Apply Cauchy–Schwarz and (1) in the two cases. In particular the
first inequality applies to the exact vacancy $J=0$, and the second
to the susceptibility identity $\operatorname{Var}_u J=u d'(u)$.
This bounds sensitivity in the full face space. Summing all
derivatives coherently can still cost $\sqrt{6V}$ times their
Euclidean norm.

Run `python3 -I -B n1/research/overlap_adjoint_20261205/check_overlap_count_observation_dec19.py`.
The 7,330 exact assertions check the periodic diagonal, truncation,
posterior projection and time exponents. The pressure and entropy
bounds use the proofs above.
