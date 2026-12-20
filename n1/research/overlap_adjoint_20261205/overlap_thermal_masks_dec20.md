# Thermal cuts with unequal face tests at every mass

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14, C18 and E07.
Li Botao, operator. OpenAI Codex GPT-6 /root, 20 December 2026 UTC.
Input main **83483ea3ca07b499f83b1ec59b0d5e41b7857a74**.

Use the [November half overlap, lines 14–64](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L14-L64),
the [full gap, lines 128–216](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Operator/Gap.lean#L128-L216)
and the original [gauge factors](gauge_weight.md). Unless specified
otherwise local references use the input main above. Use periodic
gauge and spatial spin and antiperiodic time. Keep the real adjoint
links, original charge and one positive Majorana exponent.

## 1. Face tests on a rectangular torus

Take even periods at least four, temporal period $n$, spatial
volume $A$, four-volume $V=nA$ and $\beta\ge0$. Put
$N_*=2+\beta+\max_i n_i$ for the largest of the four periods
plus $2+\beta$, and $T=1+\log N_*$. The constants below are
absolute for $n\ge C_1 T$ with $C_1$ sufficiently large.
Use $D=(1+\Gamma\,\mathrm{sign}(H))/2$ with $\Gamma=\mathrm{chir}$,
$D_m=m+(1-m)D$, $p_m=|\det D_m|^{1/2}$ at $0\le m\le1$.
For a set $F$ of distinct positive faces use the original cosine
margins and deficits on the open gauge support,
$$
 s_f=\operatorname{Tr}(U_f)/2-\cos(4\arcsin(1/480)),\qquad
 E_f=1-\operatorname{Tr}(U_f)/2 .
$$
Write $d\widehat\mu_\beta(F)$ for product probability Haar times
the product of the shifted factors $e^{-\beta} W_\beta(U_f)$,
with each face of $F$ also multiplied by
$\exp[c(\beta E_f+s_f^{-1})]$. Keep $c>0$ fixed small enough for
[box collar (3)](overlap_box_collar_dec20.md), so every factor
is at most $C e^{-\beta E_f/2}$. Set the density to zero off
the open gauge support, also for every deletion below. Let
$$
              \widehat Z_m(F)=\int p_m\,d\widehat\mu_\beta(F).
$$
Suppress $F$ for the empty mask. The common shift subtracts
$6\beta V$ from the log of the original partition.

The [pressure comparison (2)](overlap_surface_pressure_dec20.md)
extends to
$$
 \boxed{\begin{aligned}
 \log\widehat Z_m(F)&\ge\log\widehat Z_0
         \ge -CV-\tfrac32(3V+1)\log(1+\beta),\\
 \log\int d\widehat\mu_\beta(F)
        &\le CV-\tfrac92(V-A)\log(1+\beta),\\
 \int d\widehat\mu_\beta(F)&\le e^{CV}\widehat Z_0 .
 \end{aligned}}                                                     \tag{1}
$$
Indeed the [free anchor](free_anchor.md) gives
$2^{-12V(1-1/n)}$ as a lower bound at identity. The radial
interpolation of [vacuum (1)](massless_vacuum_pressure.md) uses
$3V+1$ independent links of radius $2^{-22}/\sqrt{1+\beta}$
after tree fixing. Its complex norm estimate is independent of
the periods. The real lower bound uses all $6V$ faces. Each
massless singular value $v$ contributes
$[m^2+(1-m^2)v^2]^{1/4}$ at mass $m$ by the circle identity.
In the upper bound integrate spatial links backwards using the
$3(n-1)A$ distinct new links in the temporal plaquettes away
from the seam, with the factor $\beta/2$ in the shifted bound.
To see the uniformity, denote the first two volume constants
by $C_a,C_b$. Those first two estimates hold without the
restriction on $n$. Subtracting them gives
$$
 \begin{aligned}
 \log\frac{\int d\widehat\mu_\beta(F)}{\widehat Z_0}
 &\le (C_a+C_b)V+(\tfrac92 A+\tfrac32)\log(1+\beta)\\
 &\le (C_a+C_b)V+6AT
 \le (C_a+C_b+6/C_1)V=:C_0 V .
 \end{aligned}
$$
Here $\log(1+\beta)\le T\le n/C_1$ and $A\ge1$.
On the two-copy circle of §2 below the temporal extent
$2l$ is at least $n/9$, so $C_a+C_b+54/C_1$ suffices for
both. Increase $C_0$ to that common value.

## 2. A common restriction for all temporal sewings

Take any even $2\le q\le18$ dividing $n$, with slab length
$l=n/q$. We also use these same slabs in a circle with only
two copies. Use the **same** $N_*,T,n$ as thresholds throughout
these comparisons. Write $X$ for an open slab retaining all
its internal bonds and the periodic spatial directions. Its
time double $XX$ is reflected with identity crossing links
and antiperiodic time. Use the row $T_X$, square $F_X$ and
real block $K_X$ from [link (1)–(3)](overlap_cut_observation_dec19.md).
Here $F_X$ is an operator distinct from the face mask.
For mass $m$ take exactly [trace §1](overlap_surface_trace_dec20.md),
$$
 \begin{aligned}
 b_{X,m}&=(1+m)\Gamma+(1-m)(K_X+\mathrm i F_X),\\
 W_{X,m}&=(1-m)T_X^\dagger b_{X,m}^{-1}T_X,\qquad
 p_{XX,m}=2^{-12Al}|\det b_{X,m}|.
 \end{aligned}
$$
Let $S_X$ be the sum of $\log^+(1/\lambda_j)$ over its slices,
where $\lambda_j$ is the least spatial adjoint Laplacian
eigenvalue. Here $\log^+ v=\max(0,\log v)$. The following
estimates apply to the original circle and to the two-slab
circle with the same constants:
$$
 \begin{aligned}
 \int_{\{\sum_X S_X>C_2 nT\}}d\widehat\mu_\beta(F)
              &\le e^{-V' T}\widehat Z_0',\\
 \|b_{X,m}^{-1}\|&\le e^{C_3 n T}\qquad(S_X\le C_2 n T).
 \end{aligned}                                                       \tag{2}
$$
Here $V'$ and $\widehat Z_0'$ refer to the circle being integrated.
Indeed on one spatial slice the proof of link §4 starts from
a maximum of length at least $A^{-1/2}$ and paths of length
at most $3N_*$. If $\lambda_j\le e^{-u}$ with $u\ge10T$, all
site lengths are at least $A^{-1/2}/2$. The two disjointly
sampled plaquette directions give
$\Pr_{\rm Haar}(\lambda_j\le e^{-u})\le(C A e^{-u})^{c' A}$.
Use at least a fixed fraction of $A$ bases by packing disjoint
two-face tests, since the number of neighbors sharing a bond
is bounded. Thus the exponential moment at parameter $c''A$
of the total slice sum costs $e^{C V'T}$ by independence.
The tilted weight is bounded by $C^{6V'}$ and the reciprocal
vacuum by $e^{C V'T}$. This proves the first line by Markov
at sufficiently large fixed $C_2$. The propagation in link
(4)–(5) costs $C^{2l+1} e^{S_X}$ with identical spin shifts
and spatial operator norms. Hence $F_X\ge e^{-C n T}1$.
For $m\le1/2$ take imaginary parts of $b_{X,m}$, and for
$m>1/2$ use $\|K_X+\mathrm i F_X\|=1$ and the reverse triangle
inequality. This proves (2) including zero mass.

For a set $G$ of internal faces put
$$
 J_m(G;L)=
 \int_{\{S_X\le C_2 n T,\ \|W_{X,m}\|_1\le L A\}}
              \sqrt{p_{XX,m}}\;\widehat w_X(G)\,dX ,
$$
with internal shifted and tilted product $\widehat w_X(G)$,
probability Haar $dX$ and trace norm $\|\cdot\|_1$.
Only positive internal support is used. At offset $x$ let
$G_j(x)$ consist of the selected faces internal to slab $j$,
pulled back to the reference slab, reversing the even slabs.
Use only the original unoriented face once, with its unique
positive representative. For sufficiently large fixed $L$
we have
$$
 \boxed{\displaystyle
 \widehat Z_m(F)
     \le 2e^{C q A}\!
       \sum_{\substack{0\le x<l\\\mathrm{cut\ offsets}}}
        \prod_{\substack{1\le j\le q\\\mathrm{slabs}}}J_m(G_j(x);L).} \tag{3}
$$
In fact restrict to the complement of (2)'s exception and to
$p_m\ge e^{-C_4 V}$, with at least half of the integral retained
by (1). Explicitly take $C_4=C_0+2$. At every mass, including
zero, the omitted integral from the determinant restriction is
$$
 \int_{\{p_m<e^{-C_4 V}\}}p_m\,d\widehat\mu_\beta(F)
 \le e^{-C_4 V}\int d\widehat\mu_\beta(F)
 \le e^{-2V}\widehat Z_0\le e^{-2V}\widehat Z_m(F).
$$
The slice exception loses at most $e^{-VT}\widehat Z_m(F)$
by $p_m\le1$ and (2). The sum of these two fractions is
below $1/2$. Replace $V$ throughout by $2l A$ for the
two-copy case. The translated trace bound (4) and determinant bound (2)
of [the same calculation](overlap_surface_trace_dec20.md) give
an offset with $\sum_X\|W_{X,m}\|_1\le Cq A$ and
$p_m\le e^{Cq A}\prod_X\sqrt{p_{XX,m}}$. At $m=0$ apply the
positive-mass inequalities as the mass tends to zero at each
field in this restriction. Every slab inverse at every offset
is continuous by (2), and the number of offsets is finite.
Take $L$ large enough since $q\le18$. The $3qA$ crossing
factors cost at most $C^{3qA}$ even on selected faces.
Dropping all restrictions except the intrinsic ones in $J_m$
leaves independent internal Haar integrals. Reversal preserves
the trace norm and determinant by trace §1. This proves (3).

## 3. The reverse inequality with one repeated mask

Repeat the internal mask $G$ in $q'$ slabs of length $l$,
where $q'=q$ or $2$, reflecting it on even slabs. Leave
all crossing faces unselected and denote the resulting mask
by $G^{(q')}$. For every fixed $L$ we obtain
$$
 \boxed{\displaystyle
     J_m(G;L)^{q'}\le e^{C_L q' A T^2}
                           \widehat Z'_m(G^{(q')}).}                 \tag{4}
$$
This is a **lower** estimate on the interacting integral.
Here the prime specifies the period $q'l$. We give the
extension of [the graph estimate](overlap_cut_graphs_dec19.md)
and [the thermal contraction](overlap_cut_circle_dec19.md).

At fixed crossing arrays gauge-rotate the end slices of the
even slabs to set all joining bonds to identity as in
[slabs (1)](overlap_cut_slabs_dec19.md). The internal densities
and the restrictions are gauge invariant, including $S_X$.
After the change of variables the crossing arrays integrate
to one. The signed permutation there still uses a minus sign
at each right end and at the closing left end, the latter
from the antiperiodic seam. On the joint odd and even halves
the Hermitian matrix $2\Gamma D_m$ now has the common diagonal
chirality multiplied by $1+m$, and every part of the Wilson
sign multiplied by $1-m$. Thus in [mixed (2)](overlap_cut_mixed_dec19.md)
the row factors both acquire $\sqrt{1-m}$, the middle factors
are unchanged. Subtract the two diagonal blocks $b_{X,m}$
on odd slabs and $-b_{X,m}$ on even slabs. The rank-one block
factor $Q$ of graph §1 is unchanged, as is its sign on
the reversed half. In graph (1) the diagonal response is
therefore the direct sum of $W_{X,m}$ and the negatives of
its even partners with the indicated end permutation.
The unitaries $U_X=1-2\mathrm i W_{X,m}$ follow from
$W_{X,m}-W_{X,m}^\dagger=-2\mathrm i W_{X,m}^\dagger W_{X,m}$.
The normalization cancels by $p_{XX,m}$ above. These
calculations include $m=1$ when every response vanishes.

Bin the internal bonds through $\lceil C_5 T\rceil$ layers
at both ends at chord diameter $N_*^{-60}$ as in
[average §3](overlap_cut_average_dec19.md). Increase $C_1$
so the layers are disjoint with the required interior gap.
There are at most $e^{C A T^2}$ bins. In one bin all actual
joins match in the pulled-back coordinates. The shifted crossing
product is at least $e^{-Cq'A}$ since $\beta N_*^{-120}\le1$
and $w$ is positive near identity. The relative correction of
mixed (3) has norm at most $N_*^{-50}$ by the simultaneous
comparison of slabs §1. Its resolvent proof only needs the
gap and bounded incidence, unchanged for these periods.

Choose Fourier degree $J=\lceil C_6 n T\rceil$ in
[mixed (4)](overlap_cut_mixed_dec19.md), using (2). Then
graph (4) gives a unitary $V_X$ on the same even-dimensional
space for every slab, with
$$
 D_*=\dim P_J\mathcal H\le C A n T,\qquad
                 \|U_X-(V_X\oplus1)\|\le N_*^{-60}.
$$
In particular $\|(1-V_X)/2\|_1\le L A +D_* N_*^{-60}$
by compressing $W_{X,m}$ and taking the finite trace norm.
In the graph wedge of $(v,V_Xv)/\sqrt2$, the expected number
of negative occupations in the two identity-graph bases is
$\|(1-V_X)/2\|_{\rm HS}^2$, at most $L A+1$ by contractivity.
Indeed for each negative basis slot the squared norm of
contraction by its covector is its occupation probability
and also the diagonal of the graph projection. Equivalently
choose right singular vectors for the negative projections,
giving orthogonal positive projections as well. Each resulting
subset probability is the product of the individual squared
projection lengths. The total number of vacant positive slots
equals the negative count. By Markov at least half of the
squared wedge norm has at most $\lceil2(LA+1)\rceil$ of each,
so also that many or fewer at either end.

Use the probability proportional to the integrand of $J_m$
in the bin, ignoring zero bins. For the matrix $K$ in circle
(1), test on the diagonal pairs of these allowed left subsets
and of these allowed right subsets, as in circle §3. Their
scalar product through $K$ is at least $1/2$. The product
of their norms is at most $e^{C_L A T}$ by subset counting
in dimension $D_*\le C N_*^4 T$. With $s=q'/2$ this gives
$\operatorname{Tr}[(K K^\dagger)^s]\ge e^{-C_L q' A T}$.
The trace identity and the excluded smallest graph singular
value estimate of circle (1)–(3) apply to this very probability.
The excluded fraction is bounded by $2(2sD_*)^2 N_*^{-20}$
at threshold $N_*^{-10}$. In particular, for $O$ the joint
overlap of the odd and permuted even graph isometries,
$$
 \mathbb E\!\left[
      \mathbf1_{\{\sigma_{\min}(O)\ge N_*^{-10}\}}|\det O|^{1/2}
             \right]\ge\tfrac12\exp(-C_L q'A T)
$$
by $|\det O|^{1/2}\ge|\det O|^2$. All dimensions and ranks in
graph (6) are at most $C N_*^4 T$, so its multiplicative
lower bound $1/2$ survives unchanged. Take a largest bin,
whose integral is at least $e^{-C A T^2}J_m(G;L)$. These
estimates prove (4). The squared graph determinant was used only in
the finite estimate of the integral. The gauge factors in that argument were tilted on
the individual copies of $G$, with no identification of the
independently integrated interiors.

## 4. Removing a small positive mass on the same rectangle

Choose $q=2$. There is an absolute $C_7$ such that, for
$0\le v\le e^{-C_7 nT}$ on the unmarked vacuum,
$$
 \boxed{\displaystyle
       0\le\log\frac{\widehat Z_v}{\widehat Z_0}
                                  \le C A T^2 .}                    \tag{5}
$$
Use (3)–(4) with the empty mask. Indeed
on $S_X\le C_2 nT$ one has $\|b_{X,v}-b_{X,0}\|\le2v$.
By (2) and the inverse identity,
$$
 \log(p_{XX,v}/p_{XX,0})\le24Al v e^{C_3 nT},\qquad
 \|W_{X,v}-W_{X,0}\|_1\le C Al v e^{2 C_3 nT}.
$$
The second difference has support in the same row space of
rank at most $12Al$. Choose $C_7>2C_3+10$, giving
$J_v(\varnothing;L)\le 2J_0(\varnothing;L+1)$, and apply
(4). The logarithm of the offset count in (3) costs at most
$T$, absorbed by $A T^2$.

For an arbitrary mask let
$\mathcal L_m(F)=\log[\widehat Z_m(F)/\widehat Z_m]$.
Write $p_m^{[r]}$ for $p_m$ with the $r$ smallest complex
singular slots omitted. At $0\le r\le12V$ set
$m'=\max(m,e^{-C_7 nT})$. The needed result for unequal
tests is one-sided,
$$
 \boxed{\displaystyle
 \log\frac{\int p_m^{[r]}\,d\widehat\mu_\beta(F)}
                {\widehat Z_m}
       \le C[A T^2+r nT]+\mathcal L_{m'}(F).}                       \tag{6}
$$
Indeed $p_m^{[r]}\le(m')^{-r/2}p_{m'}$ on every field by
the circle and the lower bound $m'$ on the massive slots.
For the ratio of the **unmarked** normalizers use (5) and
monotonicity if $m'>m$. If $m'=m$ this ratio is one.
There is no comparison of two different tilted measures in
(5). The negative log cost of the omitted modes in (6)
was estimated before integration even on the exact kernel.

[Finite checks](check_overlap_thermal_masks_dec20.py) test
the two mass factors, the relative determinant sign, wedge
occupations, the seam permutation, masks, and slot deletion.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
