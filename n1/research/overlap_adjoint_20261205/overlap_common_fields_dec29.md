# Two physical displacements on one common set of sectors

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305) · overlap-adjoint-20261205 · H1.B1–B3 and U1 · 29 December 2026 UTC.
Li Botao, operator. OpenAI Codex GPT-6 /root, author.
Input `de29a95f05891629e8e7339b3082ac09bd35788c`. Fitted massless adjoint
SU(2) half-overlap, periodic gauge field, spin antiperiodic on four axes,
original signed normalization. The Lean result is conditional.

* [Kai Xu, v2](https://arxiv.org/abs/2612.20720v2), lines 1608–1664 and 2071–2124,
  source SHA-256 `8fc6803b050660df6e5c27e270f16cbc398f0145cf8c6dd6f942a8a4dfdb3b66`.
* [Ordered probes §1](overlap_radial_fields_dec28.md) `ed7041753700138798191e24d19917493794a2d8`.
* [Cluster §§1–4](overlap_cluster_fields_dec29.md) `a582cde85a59abb0095dc5793def72fdef30dc49`.
* [Energy, Theorem 1 (3)](overlap_schedule_expansion_operators_dec27.md) `f372b94642123f4cdaf66743b9c0386515359e29`.
* [Sectors, Theorem 3 (4)](overlap_schedule_sectors_dec26.md) `6796a9758621aeedf3eb7ae0f3dc992f681d19de`.

## 1. Exchange and the scalar

Use Cluster §3 with its original scalar $S$, current $a$, one-form $e$
and moving primitive $b$. Fix the spinor and the direction in the field
labels. The two sites $+,-$ are at $\pm rw/2$ for a spatial unit direction
$w$ and $r=\exp(-t)$. For the moment $w$ is independent of the label
direction. For energy cutoff $K>0$ let $P_K$ denote the spectral projection.
The two required differences before multiplication by $r/2$ are
$$
\begin{aligned}
 P_K(e_+ S_--S_+e_-)P_K
   &=P_K(e_+ S_--e_- S_+)P_K,\\
 P_K(b_+ S_--S_+ b_-+e_+ a_-+a_+ e_-)P_K
   &=P_K(b_+ S_-+e_+ a_--b_- S_+-e_- a_+)P_K .
\end{aligned}                                                     \tag{1}
$$
[CommonExchange](FieldMatch/CommonExchange.lean) exchanges the factors
on the smooth domain once the time supports of the two smears are
spacelike separated. In particular $a_+e_-=-e_-a_+$. The cut acts
outside the product. Reversing $w$ on the right keeps all four field
labels fixed.

[CommonBoundary](FieldMatch/CommonBoundary.lean) applies the compact
single-field identity and the graded spacelike limit directly to $S$.
The two additive offsets of that limit are zero. No equality of the
sector means of $S$ is needed. At the physical direction
[CommonWilson](FieldMatch/CommonWilson.lean) identifies $r/2$ times
(1) with the two original Wilson operators. The scalar expectation
$v$ of the selected sector remains in the angular descent, low-energy
estimates and magnetic comparison.

## 2. A common finite list

For each of the four fields [CommonPoint](FieldMatch/CommonPoint.lean)
takes the simultaneous vector of its values over all the point data.
The field spaces may differ. In the scalar entry even the coefficient
of the unit can vary with the data. A fixed family of linear maps
preserves finite span. If the argument belongs to a common
finite-dimensional space, expansion in a single basis reduces
evaluation of a varying family of maps to a finite sum of such terms.
[CommonFamily](FieldMatch/CommonFamily.lean) and [CommonMixed](FieldMatch/CommonMixed.lean)
apply this to all spin slots, including the mixed derivative and
the quartic entering $b$. Factors $-1/(2c_X)$ act separately in
each field space.

In [CommonDirections](FieldMatch/CommonDirections.lean), $i$ labels
one of the four fields and $u$ is a normalized spinor together with a
spatial unit direction. For the column $L_i(u)$ the expansion is
$$
  L_i(u)=\sum_{\substack{k\in\operatorname{Fin}(n_i)\\
                       \mathrm{field\ samples}}}
              c_{ik}(u)L_i(f_i(k)).
$$
All sample arguments and coefficients here are independent of the
sector. These are external labels. Take the simultaneous array of products
$c_{ik}(u)c_{jl}(u)$ for all field and sample labels. It belongs to a
single finite-dimensional space. Choose a basis of its span from
actual values at arguments $u_m$. With the resulting weights
$\gamma_m(u)$, [CommonPairs](FieldMatch/CommonPairs.lean) proves
$$
 c_{ik}(u)c_{jl}(u)=
 \sum_{\substack{m\in\operatorname{Fin}(\mathrm{count})\\
                 \mathrm{paired\ samples}}}
       \gamma_m(u)c_{ik}(u_m)c_{jl}(u_m).                          \tag{2}
$$
[CommonProducts](FieldMatch/CommonProducts.lean) first expands the
two slots of the ordered product by Cluster §3, then applies (2).
Each right side of (1) is thus the same weighted sum of its values
at $u_m$. The input tests can use just the two combined differences
at each $u_m$. There is no request for a bound on either summand
of the even difference separately. This proves existence of a
finite list. It gives no numerical comparison of list lengths.

## 3. Real matrix entries before the sector choice

Let $\mu$ be the finite measure on sectors and $\xi(S)$ the central
projection of the original vacuum on a measurable set $S$ as in
Cluster (2). At one grid point and height let $R$ denote the bounded
ambient residual and $c$ its upper norm bound. For a trial vector $z$
and residual vector $y$ use the real scalar
$$
  2\operatorname{Re}\langle z,y\rangle-\|z\|^2
       =\|y\|^2-\|z-y\|^2.                                       \tag{3}
$$
For each trial label $l$ assume an integrable real entry $f_l$
whose integral on each $S$ is (3) for an ambient test $z$ and
$y=R\xi(S)$. The test can depend on $S$. Then
$$
 \int_S f_l\,d\mu\le \|R\xi(S)\|^2
       \le c^2\|\xi(S)\|^2=c^2\mu(S).
$$
Thus $f_l\le c^2$ almost everywhere. [CommonCentral](FieldMatch/CommonCentral.lean)
takes this intersection for the finite paired list, two parities,
countably many trial labels, the dense product grid $(w,t)$
and heights $h=\exp(-n)$, $n\ge0$, $t>T$, $6n<t$.
At the order $\varpi$ of Energy (3) the bound used is
$$
  c=B h^{-k}r^{\varpi+1-\bar\sigma-\varepsilon'}
     =B\exp\big((1-\beta)t+kn\big),\qquad
  \beta=\varpi+2-\bar\sigma-\varepsilon'>0.                       \tag{4}
$$
The constants can depend on the finite sample and parity.

Now match $f_l$ with (3) in a sector, at a dense sequence of trial
vectors, with $y$ equal to the heat-evolved cut difference in (1)
minus the heat-evolved local column and scalar multiple of the
vacuum. The cut is $K=\exp n$. The local columns belong to a fixed
finite-dimensional space of the required parity per sampled
difference. The scalar subtraction vanishes for odd parity.
Taking trial vectors approaching $y$ gives $\|y\|\le c$ by
[CommonWeak](FieldMatch/CommonWeak.lean).
This step uses no disintegration of the squared residual norm.
[CommonSection](FieldMatch/CommonSection.lean) absorbs the scalar
in the normalized unit. [CommonRegular](FieldMatch/CommonRegular.lean)
gives continuity in both grid variables and exact compression to
every smaller positive cut. Cluster (3) and then (2) give the two
odd basis readings and the even reading in [CommonReflected](FieldMatch/CommonReflected.lean).

## 4. Scope

[gap_on_common_set](FieldMatch/CommonAlmost.lean) chooses the list
before the ambient inputs and the conull condition before every
choice of Hilbert space, field chart and comparison data. In each
matching sector [gap_of_common_fields](FieldMatch/CommonGap.lean)
gives the full conclusion of Cluster §4. The positive spectral
threshold may depend on the sector. The implication requires no
selection of a common threshold across sectors.

Still required are the ambient operator estimate and matching real
entries of §3 on the physical source, a matching physical sector,
the original charge, current, stress, spin and cyclicity hypotheses,
the angular expansions and mode, frame and primitive conditions of
[ClusterArc](FieldMatch/ClusterArc.lean), and the magnetic and
periodic comparisons. The theorem constructs neither those inputs
nor a nonempty family of matching sectors. No change of score.
