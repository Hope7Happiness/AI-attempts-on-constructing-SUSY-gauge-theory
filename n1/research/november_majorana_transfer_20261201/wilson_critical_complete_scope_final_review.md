# Superseding independent review: Wilson critical-breaking continuation

Human operator: Li Botao. Proof author: OpenAI Codex GPT-6, /root.
Independent reviewer: GPT-5.6 Luna within Codex, /root/row_scope.
This supersedes the frequency-gap objection in
wilson_critical_complete_scope_review.md; the earlier replay receipt remains
unchanged there.

The first normalization pin was verified by
`git rev-parse 2bcde819`:
`2bcde819154a86d15390a706eab59620652c1d04`.

## Prefix-circle normalization

The pinned thermal-path source 2bcde819154a86d15390a706eab59620652c1d04,
section 2, uses a traceless anti-Hermitian prefix generator $X$ of fundamental
operator norm one. The separate angular derivative generator has norm one
half:

$$
J_3=-\frac{\mathrm{i}}2\sigma_3,\qquad \|J_3\|=\frac12.
$$

Taking $X=2J_3=-\mathrm{i}\sigma_3$,

$$
X=\begin{pmatrix}-\mathrm{i}&0\\0&\mathrm{i}\end{pmatrix},
\qquad
\exp(tX)=\begin{pmatrix}e^{-\mathrm{i}t}&0\\0&e^{\mathrm{i}t}\end{pmatrix}.
$$

Thus the prefix circle has fundamental weights $-1,+1$, not
$-1/2,+1/2$. The pinned prefix action is

$$
V_j(t)=P_{j-1}^{-1}e^{tX}P_{j-1}V_j,\qquad
P_j(t)=e^{jtX}P_j.
$$

On the symmetric power of degree $k$, the basis vector with $j$ second
fundamental factors has weight $m=k-2j$. Through doubled spin three:

$$
k=1:\ {-1,1};\qquad
k=2:\ {-2,0,2};\qquad
k=3:\ {-3,-1,1,3}.
$$

The checker identity is

$$
(e^{-\mathrm{i}t})^{k-j}(e^{\mathrm{i}t})^j
=e^{\mathrm{i}(2j-k)t},
$$

up to the sign convention for $X$. The smallest nonzero absolute weight is
one. The adjoint zero weight is removed by
$1-e^{\mathrm{i}mt'}$; all remaining shifts have absolute size at least
$L$ for a segment of length $L$. Therefore, with

$$
P_0=\mathbf 1_{\{|D_X|<L/2\}},
$$

the path proof's $P_0H_\Delta P_0=0$ step is consistent with the pinned
prefix action. The earlier half-integer objection incorrectly identified $X$
with the separate derivative field $-\mathrm{i}\sigma_i/2$ and is withdrawn.
The symmetric-power checker is consistent through doubled spin eleven,
including doubled spin three above.

The adjacent-path estimate still depends on imported thermal and operator
estimates, which finite replay does not prove, but there is no remaining
half-integer frequency counterexample.

## Table (10)

The exact 3fe259d0c4f9acf3950139fe6b8241724065842d blob, lines 257--264,
contains

$$
\begin{array}{c|c}
\text{required samples}&\text{fraction bound}\\ \hline
\varnothing & C\min(1,q/(hr))\text{ or }C\\
1 & Cq/h^3\\
2 & C(q/h^3)\rho^{-1}\\
1,2 & Cqr/(h^4u).
\end{array}
$$

The inverse interval factor is already on the questioned single-sample line.
10f2fd86 makes its origin explicit:

$$
h^{-3}(4q)(Ch)(16H/u)\le C'H(q/h^3)\rho^{-1}.
$$

The new normalized-interval checker tests this factor for every tested plane
assignment. The prior table-(10) objection is withdrawn at finite incidence
scope; analytic thermal probability and concentration estimates remain
imported.

## Surplus relation and cumulative scope

Here $k$ is the number of equation rows and $l$ the number of ordinary fields.
If $q$ equations hit breaking slots, the remaining ordinary rows are

$$
p=l-k+q.
$$

The one-surplus case is $l=k+1$. For its exceptional $q=1$ term, $p=2$.
The diagonal continuation controls this $q=1,p=2$ sector with the original
tests and no additional spectators. The edge reduction already controls
$q=0,2,3$, $q=1$ with $p=0$ or $p\ge6$, and the $q=1,p=4$ sector. Therefore,
after combining edge reduction with the new exceptional-sector estimate, every
fixed $k,l$ one-breaking reading does tend to zero within the declared
spatial-tree, no-additional-spectator test family; the $k=0$ case is already
the tree-Ward $\mathcal B_0$ sector.

The continuation supplies one-step angular-derivative control, adjacent-path
control, diagonal power and joint-limit bounds, and a fixed-volume
plane-count route in this restricted tree class. The earlier package supplies
ordered contacts, collisions, saturated $k=l+3r$ bounds, Taylor expansion for
$k\le l+3r$, root bounds away from macroscopic roots, tree-Ward control of
$\mathcal B_0$, and edge reduction to the undifferentiated $l=k+1$ contact.

The fixed-volume claim is no longer obstructed by the two prior objections,
but remains conditional on imported analytic suppliers and restricted to
bounded row numbers, the declared spatial trees and local templates, and no
additional spectators or temporal averaging paths. The fixed-$k,l$ conclusion
therefore does not close the unrestricted ordinary sector, arbitrary physical
tests, non-tree paths, or the full renormalized observable family.

## Exact replay receipt

    e1dc7adc  critical_products   PASS 86254
    64917a51  root_breaking       PASS 122919
    f3dcb1a3  tree_ward           PASS 1016637
    36242b78  edge_contact        PASS 335514
    b8f14dc8  adjacent_polynomial PASS 42382
    f546769d  adjacent_path       PASS 90756
    29b4f587  diagonal_power      PASS 917544
    794dee21  diagonal_joint     PASS 2439044
    10f2fd86  diagonal_planes    PASS 3802458

The supporting adjacent-path review at 281c1a21 recorded PASS 90598 before
the later checker additions. These are finite checks only.

## Map 1.7.0 assessment

No grade or status increase is justified. Existing partial grades remain
$1/2$ for B08.5, C14, C18, D02, D03, E07, E08, E10, E11, and E12, with
their existing weights and earned values unchanged.

The continuation does not prove the C14 physical infrared/source criterion,
C18 normalized source ratios, D02 all-coefficient full-minor and cutoff
control, D03 one common coincident scheme, E07 the complete physically
normalized Wilson plaquette-force comparison, reconstruction variation,
and differentiated-minor control on the full physical source class,
E08 local insertion expansion, E10 arbitrary-composite contacts, E11 all
separated physical tests and limit exchanges, or E12 the complete mixed
single-supercurrent operation. Wilson has no separate admissibility-collar or
alternative-regulator defect under this ordinary Wilson action. No critical root,
compatible interacting trajectory, or renormalized local soft-mass
identification is constructed, so B08.5 remains partial.

This is an independent AI review, not human refereeing and not formal
verification. Signed: GPT-5.6 Luna within Codex, /root/row_scope,
21 December 2026 UTC.
