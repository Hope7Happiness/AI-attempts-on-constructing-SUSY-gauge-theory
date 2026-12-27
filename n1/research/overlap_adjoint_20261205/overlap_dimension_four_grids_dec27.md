# Localized scalar exponents on every intervening grid

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap E13.2, E12.2 and E16.2.
Li Botao, operator. OpenAI Codex GPT-6 /root, 27 December 2026 UTC.
Input **a41dcb4c7175d52469071ac3ae553d8eae7fa3b2**.

Use the [November manuscript](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02),
PDF blob **693327be07b624cd7c98344da10f6c6bab533fbb**.
Assume the November estimates of §§7–16 and 118–120 used
in the common schedule, in particular Proposition 118.6
and Lemma 118.7 on pp. 954–955, and the cited adjoint
inputs. Use the massless SU(2) adjoint Majorana overlap,
periodic fundamental links, antiperiodic spin in all four
directions, zero angle with trivial imposed center, all
saturated terms and the original single vacuum denominator.
Take the cutoff limit at fixed period before the selected
period limit at the same physical scale.

* [Step §§1–2, (3)–(4)](overlap_schedule_step_dec26.md)
  **6733e4b85872a5f19ef58c725d7b51242c4d2bd8**.
* [Columns §§1–4, (1)–(8)](overlap_schedule_columns_dec26.md)
  **0af3494e8e99bbc22130965f8848da43fbe0af50**.
* [Products §§1–5, (1)–(12)](overlap_schedule_products_dec26.md)
  **6e9b4c707fe61b3e652d119cd70eb058fc749b41**.
* [Translations §§1–3, (1)–(7)](overlap_schedule_translations_dec26.md)
  **5f988c639db34254db83b538ce41e709b3d2a66e**.
* [Separation §§1–3, (1)–(6)](overlap_dimension_four_separation_dec27.md)
  **cacbe29b11589ba46b46b6a466c998cac785a9ef**.
* [Packing (1)–(5)](overlap_dimension_four_packing_dec27.md)
  **b0c7ae6605ab2910323cfb94ea11509d58cb1a3a**.
* [Tuning (1)–(9)](overlap_dimension_four_tuning_dec27.md)
  **1b545525fcc98ddd1f6e21da4fd9fce570d5c25b**.
* [Numbers (1)–(7)](overlap_dimension_four_numbers_dec27.md)
  **8e8a8195463204d1f36d2e93d6d8deba526de73f**.
* [Groups §§1–3, (1)–(4)](overlap_dimension_four_groups_dec27.md)
  **e274a34ca30089e3c2e336a0411326d7452bdaed**.
* [Volume §§1–6, (1)–(9)](overlap_dimension_four_volume_dec27.md)
  **3c92ee439af322716b14d5bf81bbfe63c4451c87**.

## 1. A numerical term before the next multiplier

We will need the entire numerical exponent at
an intermediate level, with the final homogeneous
subtractions **already** made. Even a set of
several positions may still carry a numerical
term when only some pairs have been cut. The
estimate of Separation §3 using the distance
to a removed pair would then be insufficient.

Fix a multiple set $I$ of even total parity,
with dimensions $\Delta_i$ and integer
$w_I=4+\sum_{\substack{i\in I\\\mathrm{positions}}}(\Delta_i-4)$.
Let $a_s$ be the mesh, $M_{s,t}=a_s/a_t$ and
$\rho_s=b_s^2a_s$ the profile length of Columns.
Use $P_N$ of Translations (5) on scalar terms.
At a level $0\le t\le r\le N$ let $W_t$ be a
sum of rooted numbers on the original argument
list $I$, with the following assumptions.

* They have the support records of Products §4
  or Packing §3, with the corresponding short
  lift, diameter and cover bounds. The records
  and local maps are translates under the
  level-$t$ grid, in the seam frames. Use
  $W_t^{\rm loc}$ of Products (8) with the
  same predicate, zero for $w_I<0$.
* At one root with sufficiently many fixed
  profile derivatives at length $\rho_t$ and
  fixed spare output exponents, take either
  $\omega_t=1$ throughout or
  $\omega_t=M_{t,r}^{-1/8}$ throughout. Assume
  for every sufficiently small $\epsilon>0$
  $$
          |W_t|\le C_{\epsilon,I}
                    M_{0,t}^{w_I-4+\epsilon}\omega_t .              \tag{1}
  $$
  The maps may be signed differences of
  aligned maps. The estimates are made on
  the differences.

For $0\le s\le r$ the scalar with all
subtractions, before the steps below $s$,
is
$$
 \begin{aligned}
 U_s={}&\sum_{\substack{s\le t\le r\\\mathrm{levels}}} W_t
              -P_N\sum_{\substack{0\le t\le r\\\mathrm{levels}}}
                                          W_t^{\rm loc}\\
    ={}&\sum_{\substack{s\le t\le r\\\mathrm{levels}}}
                       (W_t-W_t^{\rm loc})
       +\sum_{\substack{s\le t\le r\\\mathrm{levels}}}
                             (1-P_N)W_t^{\rm loc}
       -\sum_{\substack{0\le t<s\\\mathrm{levels}}}
                                  P_N W_t^{\rm loc}.
 \end{aligned}                                                       \tag{2}
$$
There is a decomposition at level-$s$ roots,
covariant under that grid, satisfying
$$
                  |U_s|\le C'_{\epsilon,I}
                       M_{0,s}^{w_I-4+\epsilon}\omega_s             \tag{3}
$$
per root, for any desired fixed output cover
reserve given sufficient input reserve. One
may increase the finite test order. This holds
without a bound on $r-s$ or an upper bound on
the final period. A scalar at odd parity is
zero. For an original singleton use Separation
(2)–(4), with $M_{0,N}\ge M_{0,s}^2$.
The increments used below are zero on singletons.

## 2. Fine remainders

For $t\ge s$ project each root and cover to
level $s$ as in Separation §3. The number of
roots per ancestor is $M_{s,t}^4$ and the new
cover is at most a fixed multiple of the old
one. Include the central Taylor site. For a
given record of cover $n$ and $\rho_s$ unit
test the remainder in the finer norm is at
most
$$
 C_I (1+n)^{C_I} (1+b_t)^{C_I}
                          M_{s,t}^{-(w_I+1)}
                                \qquad(w_I\ge0).                  \tag{4}
$$
Indeed the diameter divided by $\rho_s$ is
bounded by $C(1+n)b_t^2/M_{s,t}$. Expand
each test derivative through the remaining
order, and for higher ones use its own weight
$(\rho_t/\rho_s)^k$ at order $k$. Only a
fixed number of derivatives are used. Off
the short lift the diameter bound on
$(1+n)\rho_t$ has a positive lower threshold
as in Numbers §2. Since $\rho_s$ stays bounded
in physical units, the direct test estimate
has the same upper bound (4). The test can be
read on a hull including the Taylor segments.
The actual supported distribution only uses
the original argument regions and the center.
Take $C_I$ large enough in (4) for the fixed
orders and use spare cover on the powers of $n$.

For $w_I<0$ retain the direct norm bound
$C_I(1+b_t)^{C_I}$. In the first sum of (2)
use (1) with loss $\delta$ small compared to
$\epsilon$ and absorb the polynomial in $b_t$
in another loss $\delta$ by Step (3)–(4).
Since $\omega_t/\omega_s\le M_{s,t}^{1/8}$,
dividing by the right side of (3) without
its constant gives a bound by
$$
 C_{\delta,I}
  \sum_{\substack{s\le t\le r\\\mathrm{levels}}}
                 M_{s,t}^{-1+2\delta+1/8}.                         \tag{5}
$$
Here $4+w_I-4-(w_I+1)=-1$ when $w_I\ge0$,
and $w_I\le-1$ otherwise. The sum is bounded
for $2\delta<\min(\epsilon,7/8)$.
This proves (3) for the first sum of (2).

## 3. The difference of the scalar grids

It remains to treat $w_I\ge0$. The Taylor
part with original derivative multi-index
$\alpha$, $k=|\alpha|\le w_I$, has the form
$$
       c_{t,\alpha}
           \sum_{\substack{x\in\Lambda_t\\\mathrm{sites}}}
                   (\partial^\alpha\Phi)(x,\ldots,x),\qquad
 |c_{t,\alpha}|\le C_\delta
       M_{0,t}^{w_I-4+\delta}\omega_t\rho_t^k .                    \tag{6}
$$
Here $\Lambda_t$ is the grid in physical
coordinates. Taylor coefficients are bounded
by (1) on the centered monomials, using
$\rho_t^k C(1+n)^{C_I}$ and spare cover.
The short-lift predicate translates with
the root. The total even parity gives no
sign on a common change of sheet. In particular
the sampled function in (6) is periodic.
Averaging by $P_N$ replaces the sum over
$\Lambda_t$ by the sum over $\Lambda_N$
times $(a_N/a_t)^4$. This is an identity
on the whole grid.

For the second and third sums of (2) multiply
the sampled function by a partition of unity
on level-$s$ sites as in Separation §2,
**after** taking the derivatives in (6).
This is a decomposition of the already
averaged and unaveraged grids. It is not an
average of an individual root with its own
partition piece. For one piece put $f(x)$
equal to this product. On the original test
ball of sufficiently high order,
$$
   \operatorname{vol}(\operatorname{supp} f)\le C a_s^4,\qquad
   \|\partial^j f\|_\infty\le C_j a_s^{-k-j}.
$$
Indeed each tangential derivative of the
jet is the sum over its argument derivatives,
and $\rho_s^{-1}\le a_s^{-1}$ in these units
up to a fixed factor. The support after either
sampling is entirely in this piece. There are
no gauge arguments to move.

For $t\ge s$ the two grid masses in the second
sum of (2) have equal zero Fourier mode.
At frequency $\xi$ on the torus the Fourier
coefficient of $f$ is bounded by
$C_R a_s^{-k}(a_s/d)^4 (1+a_s|\xi|)^{-R}$.
The coarser of the two sampled grids selects
$2\pi l/a_t$ with $l\in\mathbb Z^4$, the
finer one selects a sublattice, and the two
multipliers on this sublattice are equal.
For $R>4$ the bound per piece at this scale,
before (6), is at most
$$
 C_R a_s^{-k} M_{s,t}^4
       \sum_{\substack{l\in\mathbb Z^4\setminus\{0\}\\
                       \mathrm{Fourier\ modes}}}
              (1+2\pi M_{s,t}|l|)^{-R}
       \le C'_R a_s^{-k}M_{s,t}^{4-R}.
$$
Multiplication by (6) and division by the
right side of (3) costs in the sum at most
$C_R M_{s,t}^{w_I-k+2\delta+1/8-R}$
for $2\delta<\epsilon$, as
$\rho_t^k a_s^{-k}=b_t^{2k} M_{s,t}^{-k}$.
Choose $R>w_I+6$ and sum. This proves
the bound for the second sum, also if
$t=N$ where the difference vanishes.

For $t<s$ count the microscopic samples
directly in the support of a piece. Including
the averaging factor the cost before (6)
is at most $C a_s^{-k}(a_s/a_t)^4$.
The ratio to (3) after including (6) is
bounded by
$$
          C M_{0,s}^{2\delta-\epsilon}
             M_{t,s}^{k-w_I-2\delta}\frac{\omega_t}{\omega_s}
          \le C M_{t,s}^{-2\delta}.                                \tag{7}
$$
Here $\omega_t\le\omega_s$ and $b_t^{2k}$
was absorbed in the second small loss.
This sum is finite even for $k=w_I$.
Equations (4)–(7) prove (3). The physical
norm lengths for the profiles can be kept
throughout. For example start with a new
unit test at length $\rho_s$ and multiply
the zeroth through $k+R$ derivatives by
their corresponding powers of $\rho_s$.
The partition piece uses $a_s$ only for
the Fourier estimate, and loses at most
fixed powers of $b_s$ already allowed in
arbitrarily small losses.

## 4. Two applications

For the original completed multiple term
take $r=N$, $W_N=0$, the extractions of
Products at $t<N$ and $\omega_t=1$.
Then (2) is exactly its scalar exponent
at level $s$ including the original
averaged subtraction. Thus (3) is available
even if no pair in that term has been cut.

For an operation at $r$ take as $W_r$ just
the **change** of the scalar after regrouping,
before any further numerical subtraction.
For $t<r$ take the differences of the
scalar extractions and
$\omega_t=M_{t,r}^{-1/8}$. Under (1)
add to the starting numerical exponent
$$
                   -P_N\sum_{\substack{0\le t\le r\\\mathrm{levels}}}
                                      W_t^{\rm loc}.                \tag{8}
$$
The resulting scalar difference obeys (3)
on every $s\le r$. At $s=0$ it is bounded
by $C M_{0,r}^{-1/8}$ on any fixed physical
box after summing roots. For the projected
supports of cover $n$ use the
$C(1+n)^4 a_0^{-4}$ possible roots as
in Numbers §2, and for the grid terms
use the fixed partition pieces. At any
level the number of candidate cells per
root in the one-group contributions still
has the polynomial bound in Groups §3.

The coefficient of an original derivative
of order $k$ in (8) in microscopic volume
units has bound $C_\epsilon M_{0,r}^{w_I-k+\epsilon}$,
by summing $a_t^{-4}|c_{t,\alpha}|$ from
(6). The sum uses $\omega_t\le1$ and
$k\le w_I$. If all the changes on a set
are zero, (8) is exactly zero on it. No
Taylor coefficients of the old subtractions
are fitted again. This last property will
keep the prescription fixed when operations
on unrelated pairs are interleaved.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
