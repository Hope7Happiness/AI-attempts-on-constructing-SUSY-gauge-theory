# Integrating the crossing links at their full Haar power

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14 and C18 at B08.5,
D01 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
20 December 2026 UTC. Input main **636eb0ba69d9adade88a89735a2345bf0ca535f5**.

Use [thermal circle §§1–3](overlap_thermal_circle_dec20.md),
[crossing §§1–2](overlap_crossing_weight_dec20.md) and
[frequency minors (1)](overlap_frequency_minors_dec20.md)
at **5efe395532a1806448590f5e5455c71ebb2a62e5**.
Use the original [gauge weight](gauge_weight.md),
[charge and orientation](measure_and_chiral.md), periodic
gauge and spatial spin, antiperiodic time and one adjoint
Majorana field. The operator is the
[November half overlap](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L14-L64)
$D=(1+\Gamma\,\mathrm{sign}(H))/2$ with $\Gamma=\mathrm{chir}$.
Keep $D_m=m+(1-m)D$, $p_m=|\det D_m|^{1/2}$ at $0\le m\le1$.

## 1. One internal integral

Take three spatial periods $N$ even, $N\ge4$, $A=N^3$ and
$\beta\ge0$ with $\log(2+\beta)\le N$. Time can have any
even period $n\ge4$. Write $\widehat Z_{n,m}$ for the original
partition with each gauge factor multiplied by $e^{-\beta}$.
The shifted factor is $w(U_f)e^{-\beta E_f}$, where
$E_f=1-\operatorname{Tr}(U_f)/2$ and $0\le w\le1$.

For an open slab $X$ of $k\ge2$ slices let $\widehat w_X$ be
the product over internal faces, including all spatial faces.
Use the reflected thermal double $XX$ with identity crossings and
the [boundary row and response](overlap_surface_trace_dec20.md)
$$
 \begin{aligned}
 T_{X,m}&=\sqrt{1-m}\,T_X,\quad F_X=T_X T_X^\dagger,\\
 b_{X,m}&=(1+m)\Gamma+(1-m)(K_X+\mathrm i F_X),\\
 W_{X,m}&=T_{X,m}^\dagger b_{X,m}^{-1}T_{X,m},\qquad
 p_{XX,m}=2^{-12Ak}|\det b_{X,m}|.
 \end{aligned}
$$
Here $K_X,F_X$ form the first block row of the doubled Wilson
sign. Use the finite-slice-cost set of [link §§3–4](overlap_cut_observation_dec19.md),
of full Haar measure, on the open internal support. The inverse
there exists also at zero mass. On the common boundary space
use the half-integer Fourier basis after $t=\tan(\theta/2)$
and the unitary change of [mixed (4)](overlap_cut_mixed_dec19.md).
On frequency $v\in\mathbb Z+1/2$ take $\Lambda$ with multiplier
$(1+|v|)^{1/8}$. Define
$$
 \begin{aligned}
 h_{X,m}&=\|\Lambda W_{X,m}\|_1,\qquad
 a_X=\beta\sum_{\substack{f\\\mathrm{spatial\ faces\ on\ the\
                                     two\ end\ slices}}}E_f,\\
 g&=(1+\beta)^{-3A/2},\\
 J_{k,m}&=g\int\widehat w_X\sqrt{p_{XX,m}}\,
                      e^{-\eta(h_{X,m}+a_X)}\,dX ,
 \end{aligned}
$$
with normalized Haar on the internal bonds. The trace norm is
finite since the finite-dimensional range of $T_X^\dagger$ has
exponentially decreasing Fourier coefficients by mixed (4).
The weights are measurable by Fourier truncation. All internal
gauge transformations preserve $h_{X,m}$, since their end
rotations act by fixed fiber unitaries independent of frequency.

For even $q$ from 2 through 6 there are absolute $\eta,C$,
the same for every $N,\beta,k,m,q$, such that
$$
             \boxed{\displaystyle
          J_{k,m}^{q}\le e^{C q A}\widehat Z_{qk,m}.}                \tag{1}
$$
Conversely, for any cut of an admitted circle the conditional
integral of the shifted crossing product over one array of
crossing links, at fixed spatial links, satisfies
$$
                  \boxed{\displaystyle
                \int\widehat w_{\rm cross}\,dU\le e^{C A}g .}      \tag{2}
$$
For (2) retain just the temporal faces indexed by a spatial
spanning tree. Delete leaves successively. The variable at
each leaf occurs in a single retained factor up to translations
and inversion. Its integral is bounded by $C(1+\beta)^{-3/2}$
by the Gaussian $e^{-\beta\|1-U\|^2/2}$ on the unit three-sphere.
There are $A-1$ such factors. The missing power
$(1+\beta)^{3/2}$ is absorbed by $e^{C A}$.
A restriction on which joins are admitted can only decrease
this upper bound.

## 2. End gauges and the number of possible spatial cells

On each of the two end slices gauge-transform bonds in direction
1 to identity except those crossing the spatial seam in that
direction. Start with identity at first coordinate zero and
propagate forward, separately on each line. Extend these two
transformations by identity at all other times of the slab.
This specifies a measurable representative. We use the
pushforward of the original internal measure and do not assign
Haar measure to the fixed links.

Put $\rho=c/\sqrt{1+\beta}$ with $c>0$ sufficiently small.
Use nearest cells of a maximal $\rho$-separated chord net of
$SU(2)$ for all free spatial links at the two ends. Each cell
has diameter at most $2\rho$. On $a_X\le R$ the number of
possible joint cells is at most
$$
                               e^{C(A+R)} .                          \tag{3}
$$
Indeed the seam links in direction 1 and the links in
directions 2,3 at first coordinate zero have at most
$(C/\rho)^{C N^2}$ choices, bounded by $e^{C A}$.
For each transverse link in directions 2,3 trace its successive
values along the first axis, omitting the return. The squared
chord of a step is exactly $2E_f$ of its spatial face because
the other two links are identity. The corresponding net centers
have separation at most $\sqrt{2E_f}+2\rho$. Thus the sum of
$(1+\beta)$ times their squared separations is at most $C(A+R)$,
using $E_f\le2$ and distinct steps. The sum over a successor
center of $\exp[-(1+\beta)\|\text{step of centers}\|^2]$ is
bounded uniformly in the preceding center. Shells of radii
$j\rho$ to $(j+1)\rho$ have at most $C(j+2)^4$ centers by
four-dimensional ball packing. Sum on the lines from last
to first and restore the bound on the exponent. This proves (3).

## 3. Independent rotations at each end

Take any internal measurable subcollection with $a_X+h_{X,m}\le R$.
Let $\mu$ be its measure with density $\widehat w_X\sqrt{p_{XX,m}}$,
without $g$ or the damping. Choose one cell of (3) with largest
mass. Draw the $q$ internal fields independently in this cell
with that weight, reversing the even slabs in the physical
circle. The transformation to the chosen representatives is
legitimate under the crossing integrations by independent Haar
translations. In particular it need not preserve a conditional
law on the unfixed fields. After the change, each crossing link
from the left slab to the right may be sampled as
$$
                           U=D_{\rm left}^\dagger D_{\rm right}
$$
using two independent Haar rotations restricted to the chord
ball of radius $\rho$ about identity, with probability
normalization. Take all rotations independently, including at
the two ends of each slab. This product law on the crossing links
has density at most $(C/\rho^3)^{q A}$ relative to their original
Haar law. In fact at fixed first factor the density of each
second is bounded by the inverse of its ball volume, and the
different links have disjoint variables. Nonnegative integration
under original Haar thus gives at least $e^{-CqA}g^q$ times
this new integral.

Rotate the sites on each end by its own $D$, using the gauge
action $U_{xy}\mapsto D_x U_{xy}D_y^\dagger$. This sets the
crossings to identity. The $q$ rotated slabs, pulled back from
alternating reflections, are now independent with the same law.
Their $h_{X,m}$ and $a_X$ are unchanged. Each pair of facing
spatial links differs by at most $6\rho$ in chord by the cell
diameter and four end rotations. The shifted crossing product
is at least $e^{-Cq A}$ by continuity and strict positivity
of $w$ near identity and $\beta\rho^2\le c^2$. This holds
for **every** join from the rotated law.

## 4. The determinant of the independent joins

Partition that single rotated law further by the multiplier
classes of [crossing (2)–(4)](overlap_crossing_weight_dec20.md).
They cost at most $e^{C A}$ classes. Choose one of largest
probability, retaining its $q$-fold product. This selection is
after the independent rotations. The estimate of the crossing
product still holds. The Wilson gap on each double gives the
analytic coefficient estimates of crossing (3) uniformly in
$k$. The shell counts also give $\sum_j r_j^{1/q}\le C A$.
Take the perturbation radius small enough for the inverse at
the repeated diagonal of thermal circle (3). None of these
estimates uses an upper bound on $k$.

On the common $q/2$ copies of $E_+\mathcal H$ take the
odd and permuted even unitaries of thermal circle (2).
This identity uses the signed thermal cycle with the minus
sign at the closing left end, and minus at every right end.
It gives
$$
 \frac{p_m}{\prod_{X\ {\rm slabs}}\sqrt{p_{XX,m}}}
     =\left|\det\left(1+
        \left(\sum_{\substack{i\\\mathrm{slabs}}}\Delta_i\right)
                           M\right)\right|^{1/2},\qquad
                   M=[(\widehat Z_o+\widehat Z_e)/2]^{-1}.
$$
Here $\Delta_i$ inserts the single rotated slab difference
$(\widehat R_{X,m}-\widehat Z_X)/2$ into the odd sum or into
the conjugated even sum. Only the relative determinant is used.
The proof in thermal circle §§1–2 applies for $k\ge2$ since
the two ends are distinct, each double has period at least
four, and the signed permutation, the gap and the unitary
identity for $1-2\mathrm iW_{X,m}$ are unchanged. The length
threshold in its integral comparison is unnecessary here.
The diagonal determinant modulus is at least $e^{-C q R}$
by its inverse trace estimate. The holomorphic inverse $M$ has
bounded norm on all the indicated polydiscs.

The Fourier multiplier $\Lambda$ commutes with $E_+$ since
spectral reflection exchanges the two frequency signs and
the change of variables uses an even weight. It commutes with
the signed permutation. From
$$
 (\widehat R_{X,m}-\widehat Z_X)/2
     =-\mathrm i X_{X+} W_{X,m} Z_X X_{X+}^\dagger,\qquad
                 X_{X+}=\sqrt2 E_+|_{P_X\mathcal H}
$$
in the projection frame of [boundary sign §3](overlap_boundary_sign_dec20.md)
we get $\|\Lambda\Delta_i\|_1\le\sqrt2 R$.
Moreover $\operatorname{Tr}\Lambda^{-16}\le C A$ by the
convergent frequency series with exponent two. Finite symmetric
frequency projections restricted to the positive space commute
with $\Lambda$. Therefore frequency minors (1), with its
strong limit, bounds the expected ratio below by $e^{-C(A+R)}$.
This includes all mixed zeros.

Combining the choices and the Haar powers gives
$$
          (g\mu(1))^q\le e^{C q(A+R)}\widehat Z_{qk,m}.
$$
This is immediate also for zero mass of the subcollection.
Apply it to $j\le h_{X,m}+a_X<j+1$ for every integer $j\ge0$,
take the $q$th root and sum with $e^{-\eta j}$.
Choosing $\eta>C+1$ proves (1).

The [finite checks](check_overlap_frequency_gauge_dec20.py)
cover the boundary gauge, the crossing order, the two
independent rotations, spatial face counts and the Haar power.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
