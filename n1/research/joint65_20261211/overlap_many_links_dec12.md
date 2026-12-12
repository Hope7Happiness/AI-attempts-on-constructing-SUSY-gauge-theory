# Stability of an isolated neutral quartet under simultaneous link variations

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), overlap-adjoint-20261205, adjoint overlap, C14 and C18.
Li Botao, human operator. OpenAI Codex GPT-6, /root, derivation.
12 December 2026. Input main **7cd04130c4fd087b984ac7ce257df1064d7c31ed**.

## 1. The hard inverse and the projection

Use the [original gauge weight](../overlap_adjoint_20261205/gauge_weight.md)
on the thermal torus of side $N=32\cdot3^j$, $V=N^4$, with
$\beta/\log N$ in a fixed compact positive interval. Gauge
links and spatial spin are periodic, temporal spin antiperiodic.
Use the massless [November half overlap and identity, WilsonFrame.overlap
and gw, lines 52–64](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L52-L64).
The Hermitian Wilson kernel $H$ obeys $H^2\ge1/2$ on this support,
so its sign is an involution. For $D=(1+\mathrm{chir}\operatorname{sign} H)/2$,
$D^\dagger=\mathrm{chir}\,D\,\mathrm{chir}$ and
$D+D^\dagger=2D^\dagger D=2DD^\dagger$.
These identities hold on every admitted variation below.

Put $A=\mathrm{chir}\,D$. Let $P$ select the four smallest
singular slots of $D$, forming one neutral quartet of common
singular value $\sigma$, with one quaternionic line of each
chirality. Write $Q=1-P$, $G=D_h^{-1}$ for the inverse on
$Q$ extended by zero on $P$, and $R=G\,\mathrm{chir}$ for
the corresponding Hermitian inverse of $A$. At the reference
assume, with fixed $c_0,C_0>0$,

$$
  \sigma\le C_0 V^{-2/3},\qquad
  \sigma_5(D)\ge c_0 V^{-1/2}.                                      \tag{1}
$$

No positivity of $\sigma$ is required. The index and
[quaternionic multiplicities](../overlap_adjoint_20261205/spectral_mass.md)
include the case of four accidental zero modes in this neutral sector.

Use translates $i$ of a fixed finite shape of positive links.
For the set of its endpoints let $K_i$ multiply the full site
space by $\exp(-a\,\mathrm{dist}(x,i))$, with periodic graph
distance to the set and fixed sufficiently small $a>0$.
Thus $\|K_i\|_{\rm HS}\le C$ and
$\sum_{i\ \mathrm{translates}}K_i^2\le C1$.
Here and below the Hilbert–Schmidt norm uses all complex slots.
Define the two local readings

$$
        \sqrt V\|P K_i\|_{\rm HS},\qquad
        \|R K_i\|_{\rm HS}=\|G K_i\|_{\rm HS}.                       \tag{2}
$$

Take $1\le l\le L=\lfloor V^{1/8}\rfloor$ translates,
pairwise at distance at least $C_*\log V$, with $C_*$
sufficiently large. Write $K$ for the block row of these
$K_i$ from the direct sum to the site space. Assume each
reading in (2) on the chosen translates is at most a fixed
$B$ and

$$
 \left(\sum_{i\ne j\ \mathrm{chosen,\ ordered}}
             \|K_i R K_j\|_{\rm HS}^2\right)^{1/2}
                    \le B V^{-1/4}.                                \tag{3}
$$

In each shape move the links by at most $C h$ in the fixed
bi-invariant metric, $h=\beta^{-1/2}$, staying inside the
admitted support. Use a prime for the resulting field. Then
for all sufficiently large $N$,

$$
 \boxed{\begin{aligned}
 \sigma'&\le C(\sigma+h l/V),&
   \sigma'_5&\ge c V^{-1/2},\\
 \|P'-P\|&\le C h l/\sqrt V,&
 \|R'-R\|_{\rm HS}&\le C h l .
 \end{aligned}}                                                     \tag{4}
$$

The chosen readings stay bounded and (3) continues to hold
with a changed fixed constant. For any other translate $i$
with bounded reference readings and $\|K_i R K\|_{\rm HS}
\le B V^{-1/4}$, we have

$$
 \boxed{\sqrt V\|(P'-P)K_i\|_{\rm HS}+\|(R'-R)K_i\|_{\rm HS}
       \le C h(\sqrt l\, V^{-1/4}+l/\sqrt V).}                      \tag{5}
$$

For a single varied translate, even the local readings on
that translate change by at most $Ch$. All constants can
depend on the fixed bounds and shape. These statements are
for the true moving spectral subspaces.

## 2. A sparse change of the Wilson sign

Put $\Delta=A'-A$. For an individual change write
$\Delta_i=K_i H_i K_i$, where $\|H_i\|\le C h$.
Indeed the [Wilson contour](../overlap_adjoint_20261205/marked_locality.md)
for the positive band gives this factorization by inserting
the changed hopping stencil between the two resolvents.
Both kernels decay exponentially, by conjugating the
stencils by $\exp(a'\,\mathrm{dist}(\cdot,i))$ with small
fixed $a'>2a$. The conjugation changes each stencil by
$O(a')$ in norm by its nearest-neighbor support. Inversion
on the common contour thus stays bounded. This also applies
to the intermediate fields by the uniform $O(h)$ stencil
norm change. For complex raw Lie increments in a fixed
sufficiently small polydisc use inverse transports on
backward hops. The same estimate holds with $h$ replaced
by the maximum coordinate magnitude.

For simultaneous changes the Wilson stencil difference is
the sum of its individual differences. In the resolvent
identity with the fully changed resolvent on the left, replace
that resolvent at the $i$th insertion by the one changed
only at $i$. The second resolvent identity for this error
inserts a second stencil difference at $j\ne i$ with the
intermediate resolvent of the single change. Its endpoint
block has norm at most $C e^{-a'\mathrm{dist}(i,j)}$.
There are at most $l^2$ pairs and each term has bounded
rank before contour integration. Hence in trace norm,

$$
       \Delta=K H_* K^\dagger+E,\qquad
       H_*=\operatorname{diag}(H_i),\qquad
       \|E\|_1\le V^{-30}.                                           \tag{6}
$$

Increase $C_*$ once to obtain this power. Below the terms
from $E$ are included in the bounds. For example inverse
norms $C\sqrt V$ on both sides of $E$ cost at most $CV^{-29}$
and the absolute log determinant cost on the hard space is
at most $C V^{-29}$ by the trace logarithm.

## 3. The fixed compression

Let $R_B$ be the inverse of $QA'Q$ on $Q$ extended by zero.
Put $T=K^\dagger R K$, with diagonal part $T_d$. By (2)–(3),
$\|T\|\le C$, $\|T-T_d\|_{\rm HS}\le B V^{-1/4}$,
$\|R K\|_{\rm HS}\le B\sqrt l$ and
$\|K^\dagger P\|_{\rm HS}\le B\sqrt{l/V}$. For (6) without
$E$, multiplication gives

$$
 \begin{aligned}
 J&=(1+H_* T)^{-1}H_*,\\
 R_B&=R-R K J K^\dagger R,\\
 R_B A'P&=R K J K^\dagger P,\\
 PA'P-PA'R_B A'P&=PAP+P K J K^\dagger P .
 \end{aligned}                                                       \tag{7}
$$

The inverse in $J$ has norm at most two eventually. Thus
$\|R_B-R\|_1\le C h l$, $\|R_B\|\le C\sqrt V$,
$\|R_B A'P\|\le C h l/\sqrt V$ and the Schur matrix has
norm at most $d=C(\sigma+h l/V)$. Restoring $E$ by the
resolvent identity changes these formulas by $O(V^{-28})$
or less.

On $Q$, $\|A'x\|\ge\|QA'Qx\|\ge c V^{-1/2}\|x\|$.
On the four-dimensional graph $x=(P-R_B A'P)v$ with
$v\in P$, one has $\|x\|\ge\|v\|$ and $\|A'x\|\le d\|v\|$.
The singular min–max bounds prove the first line of (4).
In fact $\sigma'_5\ge(\sigma_5^{-1}+C h l)^{-1}$.
The four low slots stay separated along the whole variation
using the same small link bounds. The chiral dimensions
remain two and two by continuity of the spectral projection
of $D^\dagger D$, and the quartet rule gives one singular
value. On the moving subspace

$$
       QP'=-R_B A'P P'+R_B P'A'P'.                                 \tag{8}
$$

Since $\sqrt V d=o(1)$, the last term has norm at most
$C\sqrt V d\|QP'\|$ and may be absorbed. This gives
$\|P-P'\|=\|QP'\|\le C h l/\sqrt V$ by equal ranks.
Finally $R_B A'R'=R_B(1-P')$ gives

$$
           R'-R_B= P R'-R_B P'-R_B A'P R'.                          \tag{9}
$$

Each term has rank at most four and norm at most $C h l$,
using $PR'=(P-P')R'$ and $R_BP'=R_B(P'-P)$.
This proves (4).

## 4. The two local estimates

Replace $T$ in $J$ by $T_d$, writing $J_d$ for the result.
The resolvent identity gives
$\|J-J_d\|_{\rm HS}\le C h^2 V^{-1/4}$.
For a chosen translate $i$, the $i$th block of $T_d J_d
K^\dagger P$ is bounded in Hilbert–Schmidt norm by
$Ch/\sqrt V$. The remaining part of $T J K^\dagger P$
costs $C h V^{-1/4}\sqrt{l/V}$ in total.
For $R K J K^\dagger R K_i$, the diagonal term is
$R K_i(J_d)_{ii} K_i R K_i$, of Hilbert–Schmidt norm
at most $C h$. The rest costs $C h\sqrt l\,V^{-1/4}$.
For an outside $i$ as in (5) only the bounds with the
small off-diagonal factor are needed, directly by (7).

Thus put $b_i=1$ on the chosen set and
$b_i=\sqrt l\,V^{-1/4}$ at the outside test. We have

$$
 \sqrt V\|K_i R_B A'P\|_{\rm HS}+
       \|(R_B-R)K_i\|_{\rm HS}\le C h b_i .
$$

In particular $\|K_i R_B\|_{\rm HS}\le C$. Multiply (8)
on the left by $K_i$. The second term after multiplying
by $\sqrt V$ is bounded by $C h l d$ since $R_B=R_B Q$.
The remaining block $K_iP(P'-P)$ costs $C h l/\sqrt V$
in these scaled units by (2) and (4). Taking adjoints gives

$$
  \sqrt V\|(P'-P)K_i\|_{\rm HS}\le C h(b_i+l/\sqrt V).
$$

In (9), $\|R_B P' K_i\|_{\rm HS}\le
\|R_B(P'-P)\|\|P'K_i\|_{\rm HS}\le C h l/\sqrt V$.
The other two terms after right multiplication by $K_i$
cost at most $(C h l/\sqrt V)\|R'K_i\|_{\rm HS}$.
Absorbing this factor first proves $\|R'K_i\|_{\rm HS}\le C$,
then $\|(R'-R_B)K_i\|_{\rm HS}\le C h l/\sqrt V$.
This proves (5) and the chosen-site assertion.

By (7), $K^\dagger R_B K=T-TJT$ up to trace error
$O(V^{-28})$, so its off-diagonal blocks together cost
at most $C V^{-1/4}$ in Hilbert–Schmidt norm by comparison
with $T_d-T_dJ_dT_d$. For (9) the cost of the compressed
difference is at most $C h l^{3/2}/\sqrt V\le C V^{-1/4}$
by summing the squared column estimates and using
$\|K\|\le C$. This proves (3) after the changes.

## 5. Separating the hard determinant and the low response

Write $p_h=|\det_Q QAQ|^{1/2}$ at the reference and use
$A_i$ for the field changed only at $i$. For the low block
write $S$ for the Schur matrix of $D'$ on the fixed $P$,
$S_i$ for the single changes and $S_0=PDP$.
Since $P$ commutes with chirality, multiplication of
the last line of (7) on the left by $\mathrm{chir}$ gives $S$.
Then, uniformly on the real product neighborhood,

$$
 \boxed{\begin{aligned}
 \left|\log\frac{|\det_Q QA'Q|^{1/2}}{p_h}
    -\sum_{i\ \mathrm{chosen}}\log
                 \frac{|\det_Q QA_iQ|^{1/2}}{p_h}\right|
       &\le C h^2 V^{-1/2}+C V^{-28},\\
 V\left\|S-S_0-\sum_{i\ \mathrm{chosen}}(S_i-S_0)\right\|
       &\le C h^2 l V^{-1/4}+C V^{-27}.
 \end{aligned}}                                                       \tag{10}
$$

Indeed Sylvester's determinant identity gives the full hard
determinant ratio before the square root as $\det(1+H_*T)$
up to the relative error of (6). Factoring $1+H_*T_d$
leaves $1+J_d(T-T_d)$. Its correction has zero trace
and Hilbert–Schmidt norm at most $C h V^{-1/4}$.
The log series from degree two costs at most twice the
square of this norm, using two Hilbert–Schmidt factors
and the operator norm on the others. Each diagonal
determinant ratio has log modulus at most $C h$ since
$\|K_i R K_i\|_1\le\|K_i\|_{\rm HS}\|R K_i\|_{\rm HS}$.
The second line follows by replacing $J$ by $J_d$ in (7).

For clarity the square root of the low determinant equals
$\|S\|^2$ on this real neighborhood. The graph compression
of $D+D^\dagger=2D^\dagger D$ gives
$S+S^\dagger=2S^\dagger S$ as in
[the real Schur calculation](../overlap_adjoint_20261205/higher_order_real_fiber_opening.md).
The matrix $S(1-S)^{-1}$ is skew-adjoint, odd under
chirality and quaternionic. It has a single quaternionic
entry between the two chiral lines and its negative adjoint
in reverse. Consequently its four singular values coincide,
as do those of $S$ by the inverse Cayley map. These facts
apply even when the original Pfaffian vanishes. No estimate
in (4)–(10) divides by a small singular value.

[Finite checks](check_overlap_many_links_dec12.py)
test the two compressions, inverse identities, log cancellation,
sparse estimates and overlap-circle normalization.

Signed by OpenAI Codex GPT-6, /root, under Li Botao.
