# A single logarithm for the full thermal circle

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14 and C18 at B08.5,
D01 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
20 December 2026 UTC. Input main **eaca3d64be76d40d22a4b2b896387c53ae7ffec1**.

Use [thermal masks §§1–3](overlap_thermal_masks_dec20.md)
with time length $n$, spatial volume $A$, $V=nA$,
$N_*=2+\beta+\max_i n_i$, $T=1+\log N_*$ and $n\ge C_1T$.
The periods are even and at least four. Take even $q$ from
2 to 18 dividing $n$, $l=n/q$, and either $q'=q$ or $q'=2$
on the circle of $q'l$ slices. Keep the original spin
periodic in space and antiperiodic in time, adjoint reality
and positive one-Majorana weight for
$D_m=m+(1-m)D$, $0\le m\le1$, with the
[November half overlap](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L14-L64).
Retain the same shift and allowed face tilt.

Write $J_m(G;L)$ for the one-slab integral of thermal masks
§2 with internal mask $G$, $S_X\le C_2 nT$,
$\|W_{X,m}\|_1\le LA$, and internal shifted and tilted
weight times $\sqrt{p_{XX,m}}$. Use the mask $G^{(q')}$
repeating $G$ on alternating reflected slabs and no crossing
faces. For every fixed $L$ we prove
$$
 \boxed{\displaystyle
 J_m(G;L)^{q'}\le \exp(C_L q' A T)\,
                         \widehat Z'_m(G^{(q')}).}                  \tag{1}
$$
The prime uses the $q'l$ period with independent gauge links.
This improves the $T^2$ in thermal masks (4). The important
restriction in (1) is that **time** is the cut direction.

## 1. The relative operator at all real masses

Use the signed end permutation of [slabs (1)](overlap_cut_slabs_dec19.md)
on $s=q'/2$ odd and $s$ even copies. Let $\mathcal S$ send
the odd arguments to the even arguments, with $-1$ on
each right end, the forward cyclic shift on the left ends
and a minus at the closing left end. It acts on both
components of the spectral boundary fiber, hence commutes
with the fixed end-independent operations $E_\pm,Q_{\rm H}$
of [sign §§1–3](overlap_boundary_sign_dec20.md).
Use the common space $E_+\mathcal H$ with $s$ slab copies.
For one slab in its own frame use the unitaries
$$
 \widehat Z_X=X_{X+}Z_X X_{X+}^\dagger,\qquad
 \widehat R_{X,m}=X_{X+}(1-2\mathrm i W_{X,m})Z_X X_{X+}^\dagger ,
 \qquad
 \Delta_{X,m}=(\widehat R_{X,m}-\widehat Z_X)/2 .
$$
Here $X_{X+}$ is $X_{A+}$ of sign §1 on slab $X$.
Unitarity follows from [trace §1](overlap_surface_trace_dec20.md)
on the full range. In particular $\|\Delta_{X,m}\|_1\le LA$.
Hermiticity of $\widehat R_{X,m}$ is unnecessary.

Use subscripts $o,e$ for direct sums of the odd and even
operators, conjugating the latter by $\mathcal S$ so that
$\widehat Z_e=\mathcal S^\dagger(\bigoplus\widehat Z_{X})\mathcal S$
on the common space. For every admitted circle with the
indicated slab restrictions, the ratio of the physical
weight to $\prod_X\sqrt{p_{XX,m}}$ equals
$$
 \left|\det\!\left[
    1+(\Delta_{o,m}+\Delta_{e,m})M\right]\right|^{1/2},\qquad
             M=\left[(\widehat Z_o+\widehat Z_e)/2\right]^{-1}.
                                                                    \tag{2}
$$
Indeed with $L_A,L_B$ of slabs §1 the self sign formulas
on each direct sum are unchanged, including the common
$J,Q_{\rm H}$ and $V_- Z_o=Z_e V_+$ in their projection
frames. The Wilson gap on the actual circle gives the
cross inverse bound in sign §1 by the same oblique inverse
formula. In $2\Gamma D_m$ the sign correction gets
$1-m$, hence both rows in the factored correction use
$\sqrt{1-m}\,T_X$. The base blocks are $b_{X,m}$ and
$-b_{X,m}$ in the reversed coordinates. Cycling sign (1)
therefore gives
$$
 \det\!\left[(V_++V_-)^{-1}
       (V_+(1-2\mathrm i W_{o,m})+(1-2\mathrm i W_{e,m})V_-)\right].
$$
Transporting with the same frames as sign (4) and cycling
the finite-rank addition proves (2), with the self factors
from trace §1. This includes $m=1$ and uses no inverse of
the physical mixed overlap.

## 2. The repeated diagonal

Put the same slab $X$ on all $q'$ legs. These links are
admitted with identity crossings. Both sums of unitaries
appearing in (2), before inversion or cancellation, obey
$$
 \sigma_{\min}\!\left(\tfrac12(U+\mathcal S^\dagger U\mathcal S)\right)
                      \ge \sin\!\frac{\pi}{2s},                     \tag{3}
$$
where $U$ is the direct sum of $s$ copies of either
single-slab unitary. In infinite dimension we also assert
surjectivity. Diagonalize the signed cyclic shift on slab
labels. The roots are $e^{\mathrm i\theta}$ with
$\theta=(2h+1)\pi/s$, $0\le h<s$, because the closing
sign is negative. The direct sum $U$ is unchanged and the
permutation on each block becomes
$S_\theta=\operatorname{diag}(e^{\mathrm i\theta},-1)$ in
left and right end order. Multiply the block average on
the left by $S_\theta$ and on the right by the adjoint
of the single unitary $U_X$. It becomes
$$
          (S_\theta+U_X S_\theta U_X^\dagger)/2 .
$$
On unit vectors its numerical values lie on the segment
between $e^{\mathrm i\theta}$ and $-1$. Its distance from
zero is at least $|\sin(\theta/2)|$, the modulus of the
midpoint. This gives the same lower norm bound for the
operator and its adjoint, proving (3). In particular the
argument does not require commutation of a single-slab
unitary with the left-end projection.

The determinant in (2) on this diagonal has modulus at
least $e^{-C_L A}$. Indeed the operator is the ratio
of these averages with inverse norm bounded by (3).
The difference from identity has trace norm at most
$C q' LA$ by (3) for the denominator. For the inverse
the corresponding bound follows by multiplying by its
operator norm. Apply $|\det(1+B)|\le e^{\|B\|_1}$ to
the inverse, on the support of the finite-rank correction
and its adjoint. The estimate is uniform over $q'\le18$.

## 3. Independent interiors

Use [crossing §§1–2](overlap_crossing_weight_dec20.md)
at **c96cc27245e4999920baeb4fb13fb6b5a7cef6f4** on a single
slab. Its self double has all the same gap estimates.
The shell count in (3) there holds on the three-dimensional
rectangular spatial torus by choosing shortest displacements.
Choose the coefficient radii small enough that the complex
change of each transported background has norm below
$\frac14\sin(\pi/18)$. This fixed choice costs at most
$\exp(C A)$ classes as in (4) there. By the same shell
sum their radii satisfy $\sum_i r_i^{1/q'}\le C A$,
since $q'\le18$ and all large shells decay exponentially.
On one class reference all slots to the **same** member.
By (3) the inverse $M$ in (2) is bounded and holomorphic
on all the independent complex polydiscs, by Neumann
expansion about that diagonal. The norm bound is uniform
in the periods.

Refine the classes by cells of chord diameter
$c/\sqrt{1+\beta}$ on each of the $6A$ tangential end links
per slab. This costs at most $\exp[C A\log(2+\beta)]$
cells by compact ball packing. Put all crossing links to
identity by the endpoint rotations on even slabs of slabs
§1. This is a product Haar change at fixed crossings.
The internal weights, masks, $S_X$, trace restrictions
and self determinants are invariant under the induced
gauge changes. The original integrand with its repeated
mask is invariant, so the crossing Haar integrals give one
before restriction in these coordinates. All tuples from
one cell are admitted and their shifted crossing product
is at least $\exp(-C q'A)$ for small fixed $c$ by the
gauge bound of crossing §3. Use a cell of largest contribution
to $J_m(G;L)$, hence of mass at least
$\exp(-C A T)J_m(G;L)$. A zero integral needs no proof.

Each summand in $\Delta_{o,m}+\Delta_{e,m}$ depends on
one slab only, with the fixed even permutation included.
Apply [relative circle (1)](overlap_relative_circle_dec20.md)
at **78daeda2d02d4b094cb485d3da607b6ebaa29406**
to independent samples with probability proportional to
their restricted one-slab densities in this cell. Here are
the finite approximation details. Use the projection of
crossing §2 on all copies at Fourier length $\lceil V T^2\rceil$.
Its dimension $D_*$ satisfies $D_*\le C A V T^2$,
$\log(1+D_*)\le C T$ since $V\le N_*^4$. It commutes with
the fixed permutations. On one slab the range of the
response is still in $T_X^\dagger F_X^{-1/2}$ in the
projection frame, for every mass. Its contraction norm
is at most one. The pole count in [rows §1](overlap_boundary_rows_dec20.md)
is at most $24Al\le12V$ for a doubled slab. Thus the
trace and determinant truncation argument of crossing (6)
gives error at most $e^{-c V T^2}$ uniformly, increasing
$C_1$ in $n\ge C_1T$ if needed. The diagonal lower bound
in §2 holds on the finite space with a factor $1/2$ left
over. In relative circle take $K=LA$ and the variable
budget $C A$ enlarged to at least $A$, so $H$ there lies
between $A$ and $C_L A$. It follows that the expectation
of the square root of the finite determinant modulus is
at least $e^{-C_L A T}$. The square root of the truncation
error can be absorbed in this lower bound. This proves
the same statement with a larger constant for (2).

Multiplying the independent masses, the crossing lower
bound and this expectation proves (1). The repeated
diagonal served to estimate the independent integral.
No relation among interior links has been imposed in
the latter. In particular no assumption on a measure
of equal, reflected or flat histories enters (1).

## 4. Consequences at a fixed rectangle

For the empty mask the upper inequality of thermal masks
(3) is $\widehat Z'_m\le 2l e^{C q'A}J_m(\varnothing;L)^{q'}$
for both periods, using the common sufficiently large $L$.
Thus (1) implies
$$
 \boxed{\displaystyle
 \left|\frac{\log\widehat Z_m}{nA}
       -\frac{\log\widehat Z'_m}{2lA}\right|\le\frac{CT}{n}
            \quad(q'=2).}                                         \tag{4}
$$
Indeed both per-site logarithms differ from
$(lA)^{-1}\log J_m(\varnothing;L)$ by at most $C T/l$.
The comparison is unchanged when undoing the common
$6\beta$ shift per site. It holds uniformly down to zero mass.

With $q=2$ and the same constant $C_7$ as in thermal masks
§4, for $0\le v\le e^{-C_7 nT}$ one now has
$$
 \boxed{\displaystyle
     0\le \log(\widehat Z_v/\widehat Z_0)\le C A T.}                 \tag{5}
$$
Indeed on $S_X\le C_2 nT$ the inverse bound there gives
$J_v(\varnothing;L)\le 2J_0(\varnothing;L+1)$ with no change
to the proof. Combine the two-copy upper bound and (1)
at zero; use monotonicity on the circle for the lower bound.
The shifted weight of the vacuum is always the same one.
The [exact checks](check_overlap_thermal_circle_dec20.py)
test the signs, noncommuting rotations, massive row
identity, multiplication order, and the simultaneous periods.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
