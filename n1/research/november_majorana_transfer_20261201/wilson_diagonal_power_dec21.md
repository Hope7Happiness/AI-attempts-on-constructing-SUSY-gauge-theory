# A power estimate for the remaining Wilson breaking contact on spatial trees

[Issue #270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201. Wilson–Majorana E07,
C14, D03 and E10. Operator Li Botao. OpenAI Codex GPT-6 /root,
21 December 2026 UTC. Input main **d3529c68751f59cd7086b320c8e428fb224bf428**.

## 1. Statement in physical units

Use [edge contact §§1–2](wilson_edge_contact_dec21.md)
at **36242b78c3725d2ec12b3c8c3c99ff5b175afa76** and
[the adjacent path estimate (1)](wilson_adjacent_path_dec21.md)
at **e73c70ebd03c2271a1f8ddf3df4575ac0ec52471**.
Keep the original unrestricted signed $Z_1$, negative Majorana
exponent, charge divisor, periodic links and spatial spin,
antiperiodic time, $|m|\le1/2592$. The spacing is
$a=(36\cdot3^j)^{-1}$, side $L=3^s$, period $N=L/a$ and
$\beta=4\log N=4/g^2$. The spatial trees have ternary side
$b\le C_0/a$ dividing $N$ in fine units. Keep the fixed support
and margin of [tree Ward §1](wilson_tree_ward_dec21.md)
at **f3dcb1a3fd6c13e8cd2a1cff0c0583275dbb2a17**,
$L\ge4R+4$, the same test seminorm $\mathcal T$ and transported
ordinary and equation rows. There are no additional spectators.

At $l=k+1$, $k\ge1$, let $\mathcal B_1$ be the part of the
one-breaking reading with one equation assigned to a breaking
slot. This is the **whole** $q=1,p=2$ part with its original
tests. Let $\mathcal D_a$ be its restriction of the breaking
test argument to the forced equation argument as in edge
contact (1). Uniformly for the original simultaneous and
iterated prescriptions and for any fixed polynomial growth
$0\le s\le A j$ of the volume exponent, there are $c,C>0$
such that
$$
 \boxed{\displaystyle
    |\mathcal B_1(\Phi)|+|\mathcal D_a(\Phi)|
      \le C\left(a^{1/2}\beta^{7/2}
                     +a^{-1}e^{-c\beta}\right)\mathcal T(\Phi).}     \tag{1}
$$
Here $c$ may be taken independent of $A$. In particular the
undifferentiated diagonal vanishes on joint sequences
$s=\lceil A j\rceil$ with $4c(1+A)>1$. The complete one-breaking
reading then vanishes at **every** fixed $k,l$. The bound also
implies a strictly positive power improvement on $a^{-1}$
for the original $s=j$ and fixed-volume limits. It does not
assert $8c>1$ or $4c>1$.

## 2. Which links can enter an adjacent insertion

Use the signed ordered contact
[critical products (3)](wilson_critical_products_dec21.md)
at **e1dc7adcd7354f623292858a175ddbafae19699e**.
First condition the sums on the positions of the $k-1$
ordinary partners. Each such pair has identical orthogonal
transports, leaving its deterministic mixed contact with
an $a^4$ sum. Keep all signs. Expand the joint test before
any identifications by tree Ward §1. Each Fourier mode can
be treated separately with bounded deterministic profiles,
also in $\mathcal D_a$. Only the original number of arguments
enters the seminorm.

Fix the partner at $y$ and the breaking at $x$. Each assignment
has $x=y$ or a fixed nearest neighbor. The remaining two
ordinary fields must have the very same spacetime root as $y$
by the independent rotations in
[spatial roots §2](wilson_root_breaking_dec21.md)
at **64917a51f5b26d19bb1e499e35c89e2d8212cbaf**.
Thus all three field anchors are on one time slice $t$.
Retain at $y$ the transported triplet and the local coefficient
including $1/g$. By edge contact (2), after giving $a^3$ to
the spatial $y$ sum and $a^{3/2}$ to each ordered spatial
ordinary profile, and averaging over the bounded physical
time support with weight $a$, the factor left over is
$$
          a^{-1/2+3/2+5-3-3-1}=a^{-1}.                              \tag{2}
$$
The two profiles have counting norms bounded independently
of $b$. At fixed $y$ the full local coefficient against them
costs at most $C\sqrt\beta$ times the product of their norms
by critical products (1). This includes the two remaining
gluinos of a differentiated cubic.

We verify the stronger bound available when the path to $y$
has a straight segment of length at least $\beta^2$ disjoint
from both ordinary transports and at distance greater than
$3\beta$ from $y$. For the cubic term the two remaining rows
are based on the ends of a single bond, possibly both on the
same end. Any temporal link entries are adjoints between the
two neighboring slices. For the linear terms use the exact
decomposition (3) of edge contact. A force or clover leaf is
based at $y$ or its neighbor, with the corresponding single
transport back. A leaf using both $t$ and $t\pm1$ crosses
that cut with one fundamental pair of separation one. If a
leaf lies on $t\pm1$ alone, just its adjoint return crosses.
No time farther than one occurs except for a temporal leaf
from $t\pm1$ to $t\pm2$.

For the latter use [edge contact §4](wilson_edge_contact_dec21.md)
before separating colors. The oriented leaf times its temporal
kernel is a signed endpoint derivative divided by $2\sqrt\beta$.
Integrating by parts at $t\pm1$ hits the inner temporal
kernel, the magnetic weight or the fermion exponent. These
give, respectively, a temporal leaf between $t$ and $t\pm1$,
a sum of magnetic leaves at $t\pm1$, or one ordered spatial
hop bilinear there. In the last case its coefficient has size
$C/\sqrt\beta$. There is no ordinary row on this slice.
The temporal transport back to $y$ is independent of the
differentiated bond. This step retains the original derivative
of the fermion action. The differentiated kernel on the
returning cut admits exactly the same fundamental pair
description after restoring its logarithmic derivative.

In each case all color indices on the neighboring slice and
the open ends of the crossing entries form a covariant map
to the static tensor. This follows by transforming the
uncontracted adjoint, or the two ends of a spatial bond in
the corresponding representation, at each of its endpoints.
The central word contracts the other ends. Independent
rotations at the common root can first average the deterministic
covectors into an invariant tensor. Equivalently insert the
neutral projection on its outside. Thus the projections are
the ones of adjacent path §1. A crossing of the physical spin
seam only changes a fixed transport sign. The separated
segment occurs once in the adjoint on the path to $y$.
The rest of that path can be split at its two ends at
bounded cost and is independent of its bonds. All other
local link factors have bounded radius about $y$.
Consequently the absolute reading at fixed $y$ on this part
costs at most $C e^{-c\beta}$ for the two bounded profiles.
The argument uses only the location of the occupied times,
without a lower bound on a fraction of the thermal period.

## 3. The smallest useful ternary subcube

Set $H=\lceil\beta^2\rceil$. In each $b$-cube and for each
ternary $d\le b$ take the $d$-subcube containing $y$. Its
three relative coordinates are the residues of the coordinates
in the $b$-cube modulo $d$. Choose the **smallest** such $d$
for which at least two residues are at least $64 H$. If no
such $d$ exists set $d=b$ and keep the whole cube in the
near contribution below.

When the choice succeeds the path has a straight segment
of $H$ bonds used by no path to a site outside this subcube,
at graph distance greater than $3\beta$ from $y$.
Indeed by [the forest geometry §2](wilson_forest_graph_dec19.md)
at **02b1bd9b71a12aade84bdeedd0ce704d6fb3ffd2**,
all moves before the suffix inside a $d$-subcube travel
on lines with two coordinates multiples of $d$ relative
to the full cube. All later moves of paths ending outside
are confined to their own subcubes. Every vertex in the
last $32 H$ steps to $y$ has two strictly positive residues
in its own subcube. It misses all those earlier lines.
Use only the portion from $32H$ steps back to $4H$ steps
back. Graph distance there equals distance along the path
by monotonicity and $32H<N/2$ for large $N$. At most two
partial digit moves of length less than $H$ cost less than
$2H$. Complete moves shorter than $H$ have total length at
most
$$
        6\sum_{\substack{3^i<H,\ i\ge0\\{\rm ternary\ places}}}
                              3^i < 9H .
$$
This cannot cover $28H$ steps, proving the segment claim.
The argument uses a lift of the cube and works for a translated
partition including a spatial seam.

For any ternary $d>1$, choosing $d$ implies failure at $d/3$,
also for the exceptional choice $d=b$. In a cube of side $u$,
failure means two coordinates are below $64H$, so there
are at most $3(64H)^2u$ failed sites. The number of full
$b$-cubes meeting the physical support is at most
$C_R(1+1/(ab))^3$. Counting all their sites, including every
site when $d=1$, gives
$$
 \sum_{\substack{y\ {\rm sampled\ sites}\\{\rm choice}\ d}} a^3
            \le C_{R,C_0}\min(1,H^2/d^2).                           \tag{3}
$$
This keeps the distribution of the chosen sizes. Replacing
all of them by the largest size would not give (1).

## 4. Restoring the ordinary rows

At fixed $y$ split each of the two rows into its part inside
the chosen subcube and its part outside, still in the same
$b$-cube. In any term with at least one inside, use the crude
bound of §2 with that row of counting norm at most
$C (ad)^{3/2}$ and the other row bounded. This includes all
exceptional choices with no segment, since then the outside
rows are empty. By (2)–(3) the total near cost is bounded by
$$
 C\sqrt\beta\,a^{1/2}
   \sum_{\substack{d\le b\\{\rm ternary\ sizes}}}
       d^{3/2}\min(1,H^2/d^2)
       \le C'\sqrt\beta\, a^{1/2} H^{3/2}.                          \tag{4}
$$
The terms up to $H$ increase geometrically and those above
$H$ decrease with ratio $3^{-1/2}$. For both rows outside
use the segment of §3 and the adjacent estimate of §2 while
the two rows remain **summed**. Their restrictions do not
depend on any links. The $y$ weights have bounded absolute
sum and give the second term of (1) by (2). This proves
(1) after restoring all contact signs, mode weights, and
the bounded time sum.

For completeness the other terms of edge contact (1) retain
their $o(1)$ bounds at each fixed $A$ here. The powers needed
there and in tree Ward are $a^\epsilon\beta^D\to0$ for fixed
$\epsilon>0,D$, the profile condition $a\beta\to0$, the fixed
support counts, and $N\to\infty$ in the signed local and
reflected limits. The longer-arc Hölder estimate uses only
the exact sum of the two gap lengths. All these conditions
hold for $0\le s\le A j$, with the given margin. Finally
$$
 a^{-1}e^{-c\beta}
      =36^{1-4c}3^{(1-4c)j-4cs}.
$$
The exponent is negative linear in $j$ when
$s=\lceil A j\rceil$ and $4c(1+A)>1$. This gives the stated
joint-limit conclusion on this class of tests. The result
does not determine the diagonal on the smaller boxes,
provide a critical mass, or establish a fixed renormalized
physical coupling by varying the growth of the volume.

[Exact checks](check_wilson_diagonal_power_dec21.py).
Signed by OpenAI Codex GPT-6 /root under Li Botao.
