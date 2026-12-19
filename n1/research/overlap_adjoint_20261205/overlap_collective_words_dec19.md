# Transported words selected by their measured link weights

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14 and C18 at B08.5,
D01 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
19 December 2026 UTC. Input main **25a5c5338536ca36d70a1e318499826213f64ad5**.

Use [the real word transformations (1)–(9)](overlap_collective_metric_dec19.md)
at **84e6309a52b9ce89bab7563304943c0e86a13125**. In particular
$d_e$ includes the original convolution margin and the actual
resolvent trace at the endpoints. For any ordered word $W$ of
distinct positive links put
$$
                     \omega(W)=
                \sum_{\substack{e\\\mathrm{links\ in}\ W}} d_e^{-1}.
$$
Here the argument denotes the link list even when its product
is also denoted by $W$. Use $N=32b$, $b=3^j$, and $V=N^4$.
The ranks and degree are fixed, the words may grow with $N$.
Take $\beta/\log N$ in a compact positive interval, with the
charged comparison's coupling when using its vacuum bound.

## 1. Measures and cutoffs

In the separated cluster of [collective scale (1)–(2)](overlap_collective_scale_dec19.md)
at **09b42d8cf85806feffc16faa7ae03147b7183e6f**, use
$$
 \begin{aligned}
 d\lambda&=(2N)^{-2q}p_{\rm hard}\,d\mu_\beta,\qquad
 z_j=2N\sigma_j,\\
 B&=\prod_{\substack{1\le j\le q\\\mathrm{paired\ quartets}}}
                       (z_j^2+4N^2/V),\qquad
 B_0=\prod_{\substack{1\le j\le q\\\mathrm{paired\ quartets}}} z_j^2 .
 \end{aligned}                                                       \tag{1}
$$
Thus $B_0\,d\lambda=p_{\rm red}\,d\mu_\beta$ and $B\,d\lambda$
uses the squared floor $V^{-1}$. Let $\mathcal A$ denote the
original event with the spatial tests, **without any path test**.
Take $\mathcal D,\mathcal D'$ as in the word transformations,
leaving slack for fixed relaxation of $\mathcal A$ inside
$\mathcal D$. The following bounds hold for some fixed constants:
$$
 \int_{\mathcal D'} B\,d\lambda\le C\beta^C H,\qquad
 \int_{\mathcal D'} d\lambda\le C\beta^C N^{2q} H,\qquad
 H=\begin{cases}
      Z_0 & (h=0),\\
      N^{(10-\delta)k}Z_0 & (h=2k>0).
    \end{cases}                                                      \tag{2}
$$
Use the prescribed two-plane test and
$0<\delta<6-3A_*/\pi^2$ in the charged case.
The second bound follows from $B\ge (4/N^2)^q$.
Alternatively throughout take $H=Z_{\rm red}$ without any
two-plane test or charged coupling specialization. For this
version apply collective scale (1), then [the earlier lift (2)](overlap_cluster_opening_dec19.md)
on the relaxation with $m>8q$ in the error term.

We also allow the case $q=h=0$ with **only** a physical gap
$2N\sigma_1\ge g>0$. Use $H=Z_0$, $d\lambda=p_0\,d\mu_\beta$
and $B=B_0=1$. Here (2) holds with constant one. One may
include a trace restriction $\operatorname{Tr}J^2\le C_0 N^{2+\alpha}$
for fixed $\alpha\ge0$. In the word transformation proof the
spatial and total deficit tests may be omitted, and the
relative trace estimate there allows this larger bound.

Choose one common $0\le\chi\le1$ equal to one on $\mathcal A$
with support in the inner event of the word transformations.
Use [the site cutoff (2)](overlap_collective_sites_dec19.md)
and the upper and lower height cutoffs of
[the cluster tree §2](overlap_cluster_tree_dec19.md).
All derivatives of order $l$ on a fixed geodesic with
$\|z\|_{d(U)}\le1$ cost $C_l(1+\log N)^{3l}$.
For clarity the lower height cutoff uses the $p$-th trace
power of $(1+g_*^2)(1-P)J^2$ with $p=\lceil C\log N\rceil$
and an intermediate height $g_*$. On the active transition
the undifferentiated Schatten $p$ norm is at most $2^{1/p}$
and differentiated ones are bounded by $C_l(12V)^{1/p}$ by
the word transformations (2). Hölder in each trace gives
$C_l p^l$. The upper low height cutoff uses a fixed power
of $GP$. The trace cutoff follows by differentiating the
squared Hilbert–Schmidt norm of the imaginary resolvent
using the same inverse formula with no left localization.
For the deficit cutoff the absolute derivative at any positive
order is bounded by $C_l\sqrt V$ before dividing by $V/\beta$,
by bounded incidence and $\|z\|_2\le1$. Use the fixed index
on the open gauge support. No derivative at its boundary occurs.
For $B,B_0$ use Newton's identities in the power sums
$\operatorname{Tr}[(GP)^{2l}]/4$, $l\ge1$, as in cluster tree §3.
Their derivatives cost $C_l$, also at a multiple zero.

## 2. An integral with an oscillating product

Fix $0<\epsilon<1$ and put $R=N^\epsilon$. Allow any fixed
product of entries of $P,J^2$, either scalar $B$ or $B_0$,
and a fixed number of smooth factors between zero and one
of the form
$$
                         \psi(\omega(W')/R).
$$
Use fixed smooth functions constant near zero and above a
fixed positive argument. The additional words may intersect
each other or the primary word. By (2) of the word transformations
$|\omega(W')^{(l)}|\le C_l\omega(W')$ for a motion of weighted
norm at most one. The same derivative bounds therefore hold
for these factors with right hand side $C'_l$, independently
of the lists. One can also multiply by any smooth scalar
bounded by one with derivatives bounded by
$C_l(1+\log N)^{3l}$ in this metric.

Let $a$ be this amplitude times $\chi$. Suppose it vanishes
unless $\omega(W)\ge R$. For a uniformly bounded polynomial
$F$ of fixed degree in adjoint entries of the product $W$,
with Haar mean zero for each fixed exterior, for every fixed
$m>0$ one has
$$
                   \boxed{\displaystyle
       \left|\int a F\,d\lambda\right|\le C_m N^{-m} H.}             \tag{3}
$$
Exterior dependence may be measurable. In particular the
constant in (3) is independent of word length. The conclusion
includes amplitudes vanishing identically on an open
neighborhood of $\omega(W)<R$, with no constraint on how
many links of $W$ are individually regular.

To prove this, decompose the polynomial into a bounded number
of components with $F(\exp(tX)W)=e^{\mathrm i n t}F(W)$,
$n\ne0$ an integer, as in [the circle decomposition (12)](overlap_quartet_rotations_dec19.md).
The sum of the nonzero frequency spaces of the three Pauli
circles spans the centered space, since their common invariants
are constants. A fixed right inverse on this finite-dimensional
sum gives uniformly bounded components. Use the corresponding
$F_t$ of the word transformations for each one separately.
For every $|t|\le t_0/2$, coverage and injectivity give
$$
 \int a F\,d\lambda
   =\int_{\mathcal D} a(F_t(U)) F(W)
         \exp\!\left(\mathrm i n t
               \frac{\omega(W)}{\sqrt{1+\omega(W)}}\right)
                                     R_t(U)\,d\lambda(U).             \tag{4}
$$
Here the phase uses the **incoming** weight and $R_t$ is the
density ratio including the Jacobian. The exterior stays fixed.
Use a smooth probability bump compactly supported in
$(-t_0/2,t_0/2)$ and integrate (4) against it. If the amplitude
or one of its derivatives contributes, (3) of the word
transformations implies $\omega(W)\ge R/2$ at the input.
Thus the absolute frequency in $t$ is at least $c\sqrt R$.
The derivatives of $a(F_t(U))$ cost $C_l(1+\log N)^{3l}$ by
metric comparison, since the velocities stay fixed. By (9)
there all fixed derivatives of $R_t$ cost at most a constant
times $R_{t_0}+R_{-t_0}$. Integrating by parts $l$ times in
$t$ and using that estimate gives
$$
   \left|\int a F\,d\lambda\right|
     \le C_l R^{-l/2}(1+\log N)^{3l}
                       \int_{\mathcal D'}d\lambda .
$$
If the amplitude vanishes for all $t$, set the estimated term
to zero before dividing by the frequency. Equation (2) proves
(3) by a fixed sufficiently large $l$. This argument differentiates
neither an inverse map nor the absolute value of a reading.

## 3. Tree moments with field-dependent short distances

Use the actual [thermal trees](overlap_quartet_tree_dec19.md)
at any fixed origin. Give a tree edge length $d_e^{-1}$.
For sites $x,y$ let $\omega(x,y)$ be their path length in this
metric, infinite for distinct trees. For $T=P$ or $J^2$ put
$$
 \begin{aligned}
  p_T(x)&=\|P_x T^{1/2}\|_{\rm HS},\qquad
  X_T=\operatorname{Tr}(Q_b T Q_b^*),\\
  Y_T(r)&=\frac1V
     \sum_{\substack{x,y\ \mathrm{sites}\\\omega(x,y)\le r}}p_T(x)p_T(y).
 \end{aligned}
$$
For every fixed integer $l\ge1$, with $\widetilde B=B$ or $B_0$,
$$
 \boxed{\displaystyle
 \int_{\mathcal A}X_T^l\widetilde B\,d\lambda
    \le C_l\int \chi\,Y_T(12l R)^l\widetilde B\,d\lambda
              + C_{l,m}N^{-m}H .}                                   \tag{5}
$$
The scalar on the right may be much smaller than the largest
short ball times $\operatorname{Tr}T/V$. A smooth nonnegative
additional cutoff equal to one on a restriction of $\mathcal A$
may be included on the right, with the corresponding restriction
on the left, if it has the derivative bounds in §2.

Expand the integral of $\chi X_T^l\widetilde B$. Compress the
paths at roots, branch points and marked sites into at most
$6l$ segments, as in the thermal tree proof §2. For each segment
use the following replacement on the adjoint polynomial alone.
With a fixed smooth $0\le\psi\le1$, zero up to one and one
from two on, keep the segment with weight $1-\psi(\omega/R)$,
and replace its product by an independent Haar variable with
weight $\psi(\omega/R)$. **Evaluate all weights on the original
field**. The telescoping difference for each segment is a sum
of the integrals (3), since the difference is centered in its
product and carries the second weight. No other segment uses
an interior edge of this segment. There are at most $V^{2l}$
site lists and boundedly many color choices and segments per
list. Thus the summed error is still bounded by $C_{l,m}N^{-m}H$
for any fixed $m$.

In each averaged term, a component of the kept tree with only
one marked occurrence has zero tensor on that color. Indeed
parallel transport a rotation throughout the kept component.
Every adjacent independent Haar variable absorbs the endpoint
rotation, all root contractions are invariant, and the adjoint
has no invariant vector. The numerical entries of $T$ and the
scalar weights are outside this color-tensor argument.
Consequently every surviving group has size at least two and
all its sites have pairwise distance at most $12l R$.

For the count use $|T_{xy}|\le p_T(x)p_T(y)$ on each entry
by positivity. For a group of size $j\ge2$ drop all constraints
except a cyclic list of the $j$ pairwise distances. The weighted
sum is then $\operatorname{Tr} A^j$ for the real symmetric matrix
$$
          A_{xy}=\sqrt{p_T(x)p_T(y)}\,
                         \mathbf1_{\omega(x,y)\le12l R}.
$$
This is at most $\|A\|_{\rm HS}^j=[V Y_T(12l R)]^{j/2}$ by
the eigenvalue sum, also for odd $j$ and repeated sites.
Sum over the bounded number of groupings, using the row weight
$b^{-4l}=32^{4l} V^{-l}$. Positivity of the unexpanded integrand
on the left proves (5). Smooth factors on individual marks
$x$ with the derivative bounds in §2 are allowed as well,
by replacing $Q_b$ on both sides of $T$ by $Q_b$ times that
real diagonal mask. The count then uses $p_T(x)$ times the
absolute mask.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
