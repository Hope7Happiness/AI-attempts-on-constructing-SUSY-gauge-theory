# A trace bound on translated cuts and a two-sided determinant comparison

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14 and C18 at B08.5,
D01 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
20 December 2026 UTC. Input main **e8fe5f73874964763f3fb654fa361430e2901d5f**.

Use [interval observation (1)–(4)](overlap_interval_observation_dec20.md),
[budget (1) and (4)](overlap_interval_budget_dec20.md) and
[rank (1)–(3)](overlap_interval_rank_dec20.md), all at
**a76124ea2b44c88a31b06c015247e188444ec49c**.
This calculation uses the [November half overlap](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L14-L64)
$D=(1+\Gamma\,\mathrm{sign}(H))/2$, $\Gamma=\mathrm{chir}$,
on an admitted rectangular torus of volume $V$. Choose any
one coordinate, of period $n$ and transverse slice size
$A=V/n$. All periods are at least four. Take periodic gauge
and any flat real spin signs, including the original periodic
space and antiperiodic time. For $0<m\le1$ put
$$
 D_m=m+(1-m)D,\qquad M=2\Gamma D_m,\qquad
 p_m=|\det D_m|^{1/2},\qquad t=\log(1/m).
$$
The sign of the physical Majorana polynomial is the original
positive orientation. Other spin choices here use only the
absolute determinant. No slice-cost restriction is imposed.

## 1. Intrinsic cut matrices

For an interval $I$ along this axis retain its internal links
and its transverse spin. Move any spin sign in the cut
direction to a cut by a site sign. Use its reflected double
with identity crossing links and **antiperiodic** spin along
the doubled direction regardless of the original sign.
Use $K_I,F_I=T_I T_I^\dagger$ from the first block row of
its Wilson sign as in [link §§1–2](overlap_cut_observation_dec19.md).
The Clifford reflection $\Gamma\gamma_\mu$ with the chosen
axis $\mu$ gives the same incoming projections
$\Gamma\Pi_+=\Pi_-\Gamma$, $\Gamma\Pi_-=\Pi_+\Gamma$.
Transverse spin signs are unchanged. The gap proof
[(2)–(3)](plaquette_low_mode_count.md) uses unitary shifts
and plaquette bounds, valid on these tori since the signs
cancel on faces. Consequently the proof of interval observation
uses the same bounds in this direction. In its first
resolvent identity the true crossing signs occur only in
the bounded stencil difference. Its nested estimate uses
the gap on the reflected doubles only.

Write $M_I$ for the principal compression of the full $M$.
Set
$$
 \begin{aligned}
 T_{I,m}&=\sqrt{1-m}\,T_I,\qquad F_{I,m}=T_{I,m}T_{I,m}^\dagger,\\
 b_I&=(1+m)\Gamma+(1-m)K_I+\mathrm i F_{I,m},\quad
 B_I=M_I+\mathrm i F_{I,m},\\
 W_I&=T_{I,m}^\dagger b_I^{-1}T_{I,m},\quad
 W'_I=T_{I,m}^\dagger B_I^{-1}T_{I,m},\qquad
 u_I=\|W'_I\|_{\rm HS}^2 .
 \end{aligned}
$$
Both real parts have least singular value at least $2m$
by the reverse triangle inequality since both sign
compressions have norm at most one. A null vector of
either complex matrix is killed by $F_{I,m}$ by taking
imaginary parts, then by the real part. Thus both inverses
exist even when $F_I$ is singular. The identity
$W_I-W_I^\dagger=-2\mathrm iW_I^\dagger W_I$ implies
$\|W_I\|\le1$, and likewise for $W'_I$.
By the two equal singular lists for the doubled matrix
$2\Gamma D_m$ in [link §3](overlap_cut_observation_dec19.md)
with diagonal blocks $\pm[(1+m)\Gamma+(1-m)K_I]$
and off-diagonal $F_{I,m}$, its weight satisfies
$$
                 p_{II,m}=2^{-12A|I|}|\det b_I|.
$$
The same constant spin change yields the two lists of
$b_I$ and $b_I^\dagger$. Reversal of $I$ identifies $b_I$
with $-b_I^\dagger$ as in interval rank §1. Hence it
preserves both $p_{II,m}$ and $\|W_I\|_1$, the trace norm.
For the latter one can use $F_{I,m}^{1/2}b_I^{-1}F_{I,m}^{1/2}$
by polar decomposition on the support of $F_{I,m}$, with
additional zero slots allowed. All boundary products below
act on finite sums of the ranges of $T_{I,m}^\dagger$,
compressing middle factors accordingly.

## 2. Inverting only the joined matrix in the relative determinant

For any partition into consecutive intervals of length at
least two let $\mathcal B$ be the direct sum of the $b_I$,
or the direct sum of the $B_I$. Use $\mathcal T=\bigoplus_I T_{I,m}$
and $\mathcal W=\mathcal T^\dagger\mathcal B^{-1}\mathcal T$.
By interval observation (1), as in budget (4),
$$
 M=\mathcal B+\mathcal T L\mathcal T^\dagger,\qquad \|L\|\le C.
$$
The sign correction has the prefactor $1-m$, supplying
exactly the two square roots. The common diagonal chirality
cancels, and the imaginary correction contributes $-\mathrm i$
to $L$. The second choice removes also the block diagonal
of the real correction. We have
$$
 \begin{aligned}
 \det M/\det\mathcal B&=\det(1+\mathcal W L),\\
 (1+\mathcal W L)^{-1}&=1-\mathcal T^\dagger M^{-1}\mathcal T L,\qquad
 \|(1+\mathcal W L)^{-1}\|\le1+C/(2m).
 \end{aligned}                                                       \tag{1}
$$
Indeed the product in the stated order is identity by
$\mathcal B^{-1}-M^{-1}=\mathcal B^{-1}\mathcal T L\mathcal T^\dagger M^{-1}$,
and $\|\mathcal T\|\le1$, $\|M^{-1}\|\le1/(2m)$.

For the singular values $v_j$ of $1+\mathcal W L$,
$\sum_{j\ {\rm slots}}|v_j-1|\le\|\mathcal W L\|_1$
by the singular-value trace inequality of Mirsky.
For $v_j\ge1$ use $\log v_j\le v_j-1$. On
$(1+C/(2m))^{-1}\le v_j\le1$ use
$-\log v_j\le C'(1+t)(1-v_j)$, from the chord of the
convex function $-\log$ or a split at $1/2$.
For the first choice of $\mathcal B$, the $2^{12V}$
factors cancel. Thus
$$
 \boxed{\displaystyle
 -C(1+t)\sum_{I\ {\rm intervals}}\|W_I\|_1
 \le\log p_m-\tfrac12\sum_{I\ {\rm intervals}}\log p_{II,m}
 \le C\sum_{I\ {\rm intervals}}\|W_I\|_1.}                           \tag{2}
$$
For the second choice the upper determinant estimate and
$\|\mathcal W\|_1\le12V$ give
$$
       -\sum_{I\ {\rm intervals}}\log|\det B_I|
                        \le C V+2\log(1/p_m).                        \tag{3}
$$
This estimate uses no norm bound on the individual inverses.

## 3. Average the singular counts before choosing a cut

Let $l\mid n$, $2\le l\le n/2$. For each $x=0,\ldots,l-1$
use the partition $\mathcal P_x$ starting at $x$, with
intervals of length $l$. Then
$$
 \boxed{\displaystyle
 \frac1l\sum_{\substack{0\le x<l\\\mathrm{offsets}}}
       \sum_{Y\in\mathcal P_x\ {\rm slabs}}\|W_Y\|_1
                 \le \frac{C}{l}\,[V+\log(1/p_m)].}                 \tag{4}
$$

For $m=1$ the left side is zero. For $m<1$, interval
observation (3) is unchanged on scaling both rows by
$\sqrt{1-m}$. For nested intervals $I\subset Y$ with
$d_0$ omitted layers at each end, budget (1) therefore gives
$$
 \log|\det B_Y|-\log|\det B_I|
                  \le CA(|Y|-|I|)-u_I/4 .
$$
Indeed the off-diagonal full sign term acquires
$1-m$ and needs only one square root for the selected
end, the rest bounded by one. The common real compression,
imaginary contraction by at least a factor two in quadratic
forms, and trace proof in budget §1 are unchanged. This
argument allows a zero boundary range and uses only the
invertibility just proved. In the notation $I(p,k)$ of
budget §3, sum on the $2d_0$ residue lists in length at
each center, appending length $l$. Group the last intervals
into $l$ partitions for (3). For $l$ above an absolute
constant this gives
$$
 \sum_{\substack{0\le p<n\\\mathrm{centers}}}
 \sum_{\substack{l/5\le k\le4l/5\\\mathrm{integer\ lengths}}}
         u_{I(p,k)}\le C l[V+\log(1/p_m)].                          \tag{5}
$$
The dimension price is $C A n l$, and
$\|B_I\|\le3$ at the initial length.

For $0<h<1$ count the singular slots of $W_Y$ above $h$.
Take $d=\lceil C_1(1+\log(1/h))\rceil$. For $d\le l/20$
and integer $j\in[l/3,2l/3]$, in a slab starting at $y$
retain $I_1=[y+d,y+j)$ and $I_2=[y+j,y+l-d)$ cyclically.
The proof of interval rank (1) gives
$$
       \#\{\sigma(W_Y)>h\}\le C(A d+u_{I_1}+u_{I_2}).
$$
Specifically the compression loses $q=24A d$ slots. In
(2)–(3) there both real corrections get the two mass factors
just used in (1) here, and the outside row has the
same $C e^{-cd}$ loss. Retaining the part of
$W'_{I_1}\oplus W'_{I_2}$ above the fixed threshold
$1/(2+2\|L_{\rm int}\|)$ for the interior correction
$L_{\rm int}$ costs rank at most $C(u_{I_1}+u_{I_2})$.
Inverting identity plus the small part times $L_{\rm int}$
costs norm at most two. The outside bounded part has norm
at most $2C^2 e^{-2cd}\le h$ by the choice of $C_1$.
The other part has rank at most $3q+C(u_{I_1}+u_{I_2})$.
Here only the real sign differences carry the two factors
$\sqrt{1-m}$, with no division by a small singular value.

Averaging over $x,j$, every start occurs once over the
offsets and slabs for fixed $j$, and each side uses distinct
lengths for distinct $j$. The denominators multiply to at
least $c l^2$. By (5) the average sum of counts is at most
$$
             \frac{C}{l}\,[V(1+\log(1/h))+\log(1/p_m)] .
$$
If $d>l/20$ or $l$ is below the fixed length threshold,
the trivial count $12V$ also satisfies this bound upon
increasing $C$. Integrate over $0<h<1$ and use
$\int_0^1(1+\log(1/h))\,dh=2$ and contractivity to prove (4).
In particular a single translate realizes (4) with the
average replaced by its own sum. Neither the translate
nor the transverse gauge variables have been averaged under
an independent field law.

[Exact checks](check_overlap_surface_trace_dec20.py) test
the inverse order, singular observation, both determinants,
reflections, trimmed counts, offsets and integration.
The lower comparison in (2) still costs $1+t$. No massless
lower comparison at fixed links follows.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
