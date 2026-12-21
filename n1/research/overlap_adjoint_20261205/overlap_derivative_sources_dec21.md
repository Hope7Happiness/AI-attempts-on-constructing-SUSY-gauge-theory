# Complete thermal row coefficients from the measured low product and its derivatives

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
adjoint overlap C14 and C18 at B08.5, D01, D02 and E11.
Li Botao, operator. OpenAI Codex GPT-6 /root, 21 December 2026 UTC.
Input main **b8c532040053065ea2f7ac75730d706403520c14**.

## 1. No path or profile restrictions

Use the actual neutral thermal half overlap $D$, $G=2N\gamma D$
with chirality $\gamma$, $J=(1+G^2)^{-1/2}$, $N=32b$, $b=3^i$,
$V=N^4$ and $\beta/\log N$ in a fixed compact positive interval.
Keep the original $p_0\,d\mu_\beta$ and $Z_0$, including the
smooth convolution. Let $I$ be any ordered coefficient on
at most $2l$ unit terminal rows, $l\ge1$ fixed, with bounded
gauge spectator. Include the full top at its fixed degree.
Write $I_{\rm contact}$ for just the ordered contractions of
the noise $-(1-b^{-1})C_{\rm terminal}^{-1}/2$, with the same
spectator. Use the literal thermal transports $Q_b$ at any
fixed origin. The estimates hold for the sum of absolute
term bounds after expansion, hence also under the supremum
over the rows and spectators of norm at most one.

Order the paired heights $z_j=2N\sigma_j$ once per quartet,
including accidental zeros. For the neutral sectors under
consideration only heights below one will matter. Set
$0\le\alpha<2/5$ and $0\le\kappa<7/27$. There is a fixed
positive integer $m$ such that on the event
$$
 \mathcal R=\left\{\operatorname{Tr}J^2\le C_0 N^{2+\alpha},
      \quad\prod_{\substack{1\le j\le m\\\mathrm{lowest\ quartets}}}
                     \min(1,z_j)\ge c N^{-\kappa}\right\}
$$
one has
$$
 \boxed{\displaystyle
       \frac1{Z_0}\int_{\mathcal R}|I-p_0 I_{\rm contact}|\,d\mu_\beta
                                    \le C N^{-\delta}}              \tag{1}
$$
for any prescribed
$$
 0<\delta<\min\left(\frac25-\alpha,\frac{7(2-\alpha)}{79},
                       \frac{28}{79}-\kappa,\frac{14}{27}-2\kappa\right)
$$
with $m$ chosen accordingly. A missing slot below one contributes
one. No physical gap, fixed count in a physical interval,
bound on $\operatorname{Tr}G^{-2}$, or path, face, deficit or
chiral-profile test occurs in $\mathcal R$. For example at
$\alpha=0$ a single quartet with $z_1=N^{-1/4}$ is allowed if
the other tested heights stay bounded below. The small-slot
product in (1) excludes zeros. The next estimate treats them
directly.

Use [derivative words §§1–4](overlap_derivative_words_dec21.md)
at **a3da942147e48a20e715847270a87c366f60ced6**, with its
$H,\eta,A,K$ from [low derivatives §1](overlap_low_derivatives_dec21.md)
at **be922047015c9b7e7fec8e3e7df603d1331f013a**.
First work on the fixed separated window $\mathcal W$ there,
with $q$ fixed, $h=0$. For $q=0$ use $H=B_0=1$, $P=0$,
$d\lambda=p_0\,d\mu_\beta$ and just the lower complementary
height. The same bound (1) holds on
$$
 \boxed{\displaystyle
       \mathcal W\cap
       \{\operatorname{Tr}J^2\le C_0 N^{2+\alpha},\
                                    H\ge c N^{-2\kappa}\} .}        \tag{2}
$$
Take $A>2\kappa$, $K\eta>4A+2$, $\eta$ sufficiently small as
in §3. The test of (2) can pass even at an exact zero. At
$q=1$ it suffices that a fixed-order Taylor tensor of the
actual Schur complement satisfies
$\|S^{(r)}(0)/r!\|_{\rm HS}\ge c N^{-1-\kappa'}$
for some $0\le\kappa'<\kappa$, by
[Schur derivatives (1)](overlap_schur_derivatives_dec21.md)
at **25124549808fa1fdde4682d7550b5732ad720c39** and
$r\eta<\kappa-\kappa'$. For example $cV$ mixed placements
with raw response at least $c/V$ and $d_i,d_j\le C(1+\beta)$
give squared norm at least $c'/(V(1+\beta)^2)$ at order two.
This last scale requires the stronger suffix estimate of §5.

## 2. Resolving the low rows before estimating the measure

Each mean row retains the factor $b^{-1/2}$. For the
reducing space $P$ let
$$
                   X_P=\operatorname{Tr}(Q_b P Q_b^*) .
$$
On the complement of $P$ the pair contraction has norm at
most $2N/(bg)=64/g$, with $g$ the complementary height floor.
Contacts cost at most $1/2$. Write $I_j$ for the sum of
terms with exactly $2j$ mean rows on $P$. Odd numbers on
$P$ vanish. In particular $I_0$ keeps the original vacuum
factor on $P$. In this paragraph use the list
$t_1\le\cdots\le t_{2q}$ of scaled skew pair values, repeating
each $z_i$ twice. For $1\le j\le\min(l,2q)$,
$$
          |I_j|\,d\mu_\beta
             \le C_l X_P^j
                 \prod_{\substack{j<i\le 2q\\\mathrm{skew\ pairs}}}
                                           t_i \,d\lambda .          \tag{3}
$$
Indeed the row norms on $P$ cost at most $\sqrt{X_P/b}$.
After removing their span by Gram–Schmidt, the remaining
skew minor has magnitude at most the product of the
$2q-j$ largest unscaled skew pair values. This is the
square root of the corresponding complex exterior bound,
as in [opposite sources §5](overlap_opposite_sources_dec21.md)
at **37f352bac67bcaae89c34bc2a8f5293a2c230d32**. Factoring
out $(2N)^{-2q}p_{\rm hard}$ leaves $(2N/b)^j=64^j$.
There is no division by a low value.

The product in (3) is bounded by a constant for $j\ge2$.
For $j=1$ its square is
$B_0\prod_{\substack{2\le i\le q\\\mathrm{quartets}}} z_i^2$,
at most $C H$. Thus on (2) the right sides of (3)
are at most $C N^\kappa X_P H\,d\lambda$ at $j=1$
and $C N^{2\kappa}X_P^j H\,d\lambda$ at all $j\ge2$.
Applying derivative words (4), for any $\rho>0$ the
corresponding costs divided by $Z_0$ are
$$
             C_\rho N^{-28/79+\kappa+\rho},\qquad
             C_\rho N^{-14/27+2\kappa+\rho} .                         \tag{4}
$$
In the first product above at $q=1$ the empty product
is one. Only the actual low rank occurs, irrespective
of the total degree of $I$.

## 3. The complementary terms at growing trace

Here are details for $I_0-p_0 I_{\rm contact}$. Let
$Y$ be the norm of the hard mean pair contraction. Its
two absolute inverse operators before the transport are
bounded by $C_g N J$, by normality and the complementary
gap. We have $Y\le64/g$. Hence it suffices to estimate
the integral of $Y p_0$ on (2). This includes the vacuum
factor even when the low height vanishes.

Take $p=7/18$ and the suffix masks $M_L$ of derivative
words §3 with moment order one, $R=N^\epsilon$.
Use all ternary $L$ from one up to a power $L_*\le b$.
They are nondecreasing with $L$, since the reciprocal
lengths are positive and the short path convention gives
one. Put $M_{1/3}=0$ and
$$
 A_L=M_L-M_{L/3},\qquad F_L=V^{-1}
             \sum_{\substack{x\\\mathrm{sites}}}(1-M_L(x))^2,
       \qquad X_L=\operatorname{Tr}(Q_b A_L J^2 A_L Q_b^*) .
$$
Below, integrate on the larger translation-invariant set
$\mathcal S$ in derivative words §4, with $A>2\kappa$.
Use the restriction of $H\,d\lambda/Z_0$ there, of bounded
mass, and write $\mathbb E$ for its integral. For every
$\rho>0$, choosing $\epsilon$ small and $0<\eta<\epsilon/8$,
$$
 \mathbb E X_L\le C L^4 N^{-2+\alpha},\qquad
 \mathbb E F_L\le C_\rho N^\rho
                         \min(1,N^\alpha/L+L^{-p}) .                 \tag{5}
$$
For the first estimate use (1) of derivative words with
the mask $A_L$. Its support at a site implies $M_L>0$.
The short ball count costs $CL^4$ by the same two-branch
argument as there, with site square sum $\operatorname{Tr}J^2$
bounded on the relaxed trace cutoff. The relative derivative
bound for that trace follows from the imaginary resolvent
in [real rotations §3](overlap_collective_metric_dec19.md)
at **84e6309a52b9ce89bab7563304943c0e86a13125**.
For the second estimate use both sums (5) of derivative
words. Their exception costs less than any power, also
against this measure. At each fixed link, translation
within its direction bounds the mass at
$d_e\ge L/(64R)$ by
$$
       C(1+\log N)^{10/3}
               [N^\alpha R/L+(R/L)^p]
$$
plus that exception. If $M_L(x)<1$ the last $L$ links
exist and at least $L/2$ have this property. Sum at
the actual fixed links of the suffix and divide by $L/2$,
then average over sites. This proves (5) with the trivial
bound included. At $q=0$ the same proof of derivative
words uses just $H=1$ and the hard logarithm of the
invertible $G$, with the fixed gap.

For the two mean rows split the identity into the $A_L$
and $1-M_{L_*}$. Group by the shorter length as in
[suffix moments §4](overlap_suffix_moments_dec20.md) at
**3272aed17cbeaaeb04b0188629250bf2bfda9694**. The end at
$A_L$ times the scaled hard inverse costs $C\sqrt{X_L}$,
the other end at most $32^2\sqrt{F_{L/3}}$ since
$\|Q_b(1-M)\|^2\le b^{-4}\sum_{x\ {\rm sites}}(1-M(x))^2$.
For the remainder on both ends use the hard operator
bound. Therefore
$$
   Y\le C\left(\sum_{\substack{1\le L\le L_*\\\mathrm{ternary\ lengths}}}
                      \sqrt{X_L F_{L/3}}+F_{L_*}\right).
$$
This respects the charge matrix because the adjoint
transports and site masks are real and spin independent.
By Cauchy–Schwarz and (5), the sum costs at most
$$
 C_\rho N^{-1+\alpha/2+\rho}
                  \left(N^{\alpha/2} L_*^{3/2}+L_*^{2-p/2}\right)
$$
after integration. Both geometric exponents are positive.
Choose $L_*$ the largest ternary power at most $N^t$, where
$$
       t=\max\left(\frac25,\frac{2-\alpha}{4+p}\right),\qquad
       v=\min(t-\alpha,pt)
           =\min\left(\frac25-\alpha,\frac{7(2-\alpha)}{79}\right).
$$
Then $2t+v/2=1-\alpha/2$ and the bound including the
remainder is $C_\rho N^{-v+\rho}$. Since
$p_0\,d\mu_\beta=B_0\,d\lambda\le H\,d\lambda$, this and
(4) prove the assertion on (2).

## 4. Shrinking the spectral window

To prove (1) choose $\tau>0$ sufficiently small with
$\alpha+2\tau<2/5$. In addition require
$$
 \delta+l\tau<
   \min\left(\frac25-\alpha-2\tau,\frac{7(2-\alpha-2\tau)}{79},
                         \frac{28}{79}-\kappa,\frac{14}{27}-2\kappa\right).
                                                                    \tag{6}
$$
Take any integer $m>\kappa/\tau$. For large $N$ there
are fewer than $m$ quartets at $z_j\le 2N^{-\tau}$
on $\mathcal R$, since $(2N^{-\tau})^m<c N^{-\kappa}$.
In the height variable $N^\tau z_j$ use $m$ disjoint closed
intervals of equal fixed positive width inside $[1,2]$,
separated by positive spaces. Some interval has no height.
Thus $\mathcal R$ is covered by finitely many fixed separated
windows in this variable, with $0\le q<m$. There is no
condition on the number of heights in the original interval
$[0,1]$.

For precision replace $G,J$ in the estimates by
$$
        G_\tau=N^\tau G,\qquad J_\tau=(1+G_\tau^2)^{-1/2}
$$
and use $N^{2+2\tau}$ in place of $N^2$ in the resolvent
term of $d_e$. No change is made to $D$, the original
measure, the number of sites or the row strength.
The required bounds can be checked directly as follows.

* In low derivatives (4), each differentiated sign
  group for $G_\tau$ brings $N^{1+\tau}$. The cost
  $N^{2+2\tau}\|R_\zeta B_e\|^2$ on squaring is absorbed
  by the modified $d_e$ since $|R_\zeta|\le C J_\tau$.
  The same bound applies to the last stencil and the
  single trace insertion of real rotations §2. Products
  with two or more insertions use the same weighted
  Hilbert–Schmidt bounds. Resolvent contours for the low
  space stay at fixed distance in the new variable.
  Finite differences in low derivatives §3 now cost at
  most $C_K N^{(1+\tau)(K+1)}$ before the small step,
  still polynomial. The margin terms and the Yano
  estimate are unchanged.
* The product and relative measure for the estimates
  are now $\prod_{j\ {\rm low\ quartets}}(N^\tau z_j)^2$
  and $(2N^{1+\tau})^{-2q}p_{\rm hard}\,d\mu_\beta$.
  Their product is still $p_0\,d\mu_\beta$. The first
  factor is at least $c^2 N^{-2\kappa}$ by the test on
  $\mathcal R$, since all omitted factors in the original
  test are at most one. Thus the derivative threshold
  of (2) holds. The trace of $J_\tau^2$ is at most the
  original trace. In derivative words (5) the excess
  on the first sum is at most $\alpha+2\tau$. In (5)
  here we may also use that larger exponent. The second
  sum uses the same physical deleted product and collar.
* Every low mean pair in (3) now costs $64N^\tau$
  before the scaled minor, and every hard mean pair
  costs at most $64N^\tau/g$. For the hard difference
  apply §3 to $N^{-\tau}Y$, since the unscaled hard
  inverse is bounded by $C N^{1+\tau}J_\tau$. In every
  term at most $N^{l\tau}$ is lost.

Choose $\rho$ sufficiently small in (4) and §3 by
(6), then the rotation parameters. Summing over the
finite cover proves (1). No inverse of a vanishing slot
was used to establish (2).

## 5. Single placements at the terminal scale

One can also use the original heights and drop the global
trace condition. Here take any fixed $q\ge1$ and index
magnitude $2h$. Use $0<\xi<4$, $0<4\theta<\xi$,
$L=\lceil N^\theta\rceil$ and $a=N^{-4+\xi}$. Require
$$
         \prod_{\substack{1\le i\le q\\\mathrm{quartets}}}
                                (z_i^2+a^2)\le C H                  \tag{7}
$$
in $\mathcal W$. Use $A>8q$ and the bad-site condition of
derivative words §3 with order $2q+h$, and take
$\epsilon<\theta$, $0<\eta<\epsilon/8$. Denote this event
by $\mathcal T$. Condition (7) already implies $H\ge N^{-A}$
for large $N$. It holds when all $z_i\ge a$ since
$B_0\le H$. At $q=1$ it also follows from Schur (3) with
any exponent strictly larger than $\xi$ and sufficiently
small $\eta$, by the calculation before Schur (4).
In particular a single raw mixed pair of size $c/V$ with
the two logarithmic weight bounds there suffices whenever
$4\theta<\xi<1$.

For $0\le j\le2q$ let $I_{h+j}$ use $2(h+j)$ low mean
rows. All smaller assignments than $2h$ vanish. Then
$$
 \boxed{\displaystyle
       \int_{\mathcal T}|I_{h+j}|\,d\mu_\beta
        \le C Z_{\rm red}\left(\frac{L^4}{bV}\right)^h
                              N^{-j(\xi-4\theta)} .}                \tag{8}
$$
For $h=0$, $I_0$ costs at most $C p_0$ pointwise.
For $h>0$ the right side is in the original reduced-sector
units. Indeed in (3) the extra $2h$ forced slots cost
$(X_P/b)^h$. The largest $2q-j$ scaled skew pair values
have product at most $C a^{-j}H$, by inserting $a$ in
the $j$ missing slots and using
$(z_i+a)^2\le2(z_i^2+a^2)$ for each of the
quartets. Apply derivative words (3) at order $h+j$,
or low derivatives (1) at order zero, and use
$L^4/(V a)\le C N^{4\theta-\xi}$. This proves (8).
The conclusion does not replace $Z_{\rm red}$ by $Z_0$
at nonzero index, or estimate the complement of the tests.

[Exact checks](check_overlap_derivative_sources_dec21.py)
cover the Pfaffian slots, all contact assignments in small
ranks, shrinking windows, both trace costs and the rate
inequalities.

Signed by OpenAI Codex GPT-6 /root.
