# Physical Wilson transport bounds charged only on the occupied cuts

[Issue #270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201. Wilson–Majorana C14 and C18
at B08.5, D01 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
21 December 2026 UTC. Input main
**2723903ba33b75e43ae681bba77096e6dc7b3405**.

Use the original $N^4$ signed integral $I$ and all hypotheses of
[adjacent halves (1)–(4)](wilson_holonomy_halves_dec20.md)
at **b18c1a0f97fd126e70ccc6004e83fa76f480534e**. In particular
$Z_1=I[1]>0$ has periodic spatial spin and antiperiodic time,
the gauge links are periodic, $m\in J\Subset(-1,\infty)$,
$h=1/\beta=g^2/4$ with $\beta/\log N$ in a compact positive
interval, and the negative exponent and the original charge
divisor are retained. The logarithmic cost of **one** additional
antiperiodic axis is $D=\log(Z_2/Z_1)\ge0$.

## 1. Paths across different times

Insert a finite collection of oriented paths with no bond repeated
within or between them. Read an open matrix entry between unit
columns in doubled spin $k_j\ge1$ on path $j$ of length $L_j$.
A conjugate entry is allowed. Invert the whole product if needed
by taking the adjoint and conjugating the entry. Require that
each path can be read in forward time, advancing by less than
one period in total. The spatial parts may turn. All durations
are measured on lifts, so crossing a seam is allowed. Use
$$
       \Lambda=\sum_{j\ {\rm paths}}k_j L_j ,
       \qquad
       \Lambda_0=\sum_{j\ {\rm paths}}k_j
                              \#\{\text{time bonds on path }j\}.
$$
Insert also $p$ original ordered Majorana rows of counting norm
at most one, each on a single slice. In the real estimate below
allow their coefficients and a scalar of modulus at most one
per slice to depend on that slice's spatial links. Write $\mathcal O$
for the whole word. At transition $t$ let $l(t)$ be the list of
labels on its occupied temporal bonds, with zero elsewhere, and
let $q$ count the transitions with nonempty lists. Then
$$
       \boxed{\displaystyle
       |I[\mathcal O]|/Z_1
       \le C_J^p\exp\{Dq/N-4ch\Lambda_0\}.}                         \tag{1}
$$
Here $c>0$ is from adjacent halves (1). If a list has odd
total label the word vanishes by the constant central rotation.

For the proof, integrate the temporal links by
[the static projection in §2](wilson_static_forest_dec20.md)
at **e605e17ed70e48b96070dbd8d7f6aad2931402ae**. There is one
representation at each occupied bond because shared paths
have already been resolved. Its two adjoining slices keep
the entire slot. On a slice a path with both an incoming and an
outgoing slot contributes the intervening spatial matrix between
them. For a path starting or ending there use a column or row,
and for a path wholly in the slice use its matrix entry. Tensor
these maps over paths and permute the slots to the chosen orders
at the two cuts. This reproduces the complete contraction since
each temporal variable acts in just its own slot. In particular
the norm of the middle color map is at most one, **independently
of the number of turns**. With all time indices taken cyclically
this holds also at a seam. Dualization, transposition with the
bases interchanged and conjugation preserve the stated norms.

Center the entire ordered row insertion as in adjacent halves
(4) at $u_e=0$, with $p_t$ the number of rows on slice $t$.
Its norm is at most $C_J^{p_t}$. Keep the time-order sign,
conjugate half and all coincident contacts. The two halves on
each temporal cut have Schatten exponent $2N$ and list $l(t)$.
Apply Hölder to the cyclic product, using the operator norm of
the middle factors. Rectangular factors can be embedded as
the corresponding blocks of a direct sum. Each cut contributes
$(Z_{l(t)}^{\rm stat})^{1/N}$, equal to $Z_1^{1/N}$ for an
empty cut. Use adjacent halves (1) on exactly the $q$ other
cuts, then sum $|l(t)|$ over the transitions to obtain (1).

## 2. A spatial part of each path

Suppose now that for each path a straight piece of length at
least $L_j/14$ can be chosen, temporal or spatial. Require all
additional scalar and row coefficients to be independent of the
chosen spatial pieces. Let $s$ be the number of slices occupied
by the chosen spatial pieces. For constants $c_1>0$ uniform
over all the preceding data,
$$
 \boxed{\displaystyle
 \frac{|I[\mathcal O]|}{Z_1}
 \le C_J^p\prod_{j\ {\rm paths}}(1+k_j)
      \exp\{ D\min(1,(q+s)/N)-c_1h\Lambda\}.}                       \tag{2}
$$
Each piece is counted once, even when its slice carries other
rows and static slots. There is no dependence on a minimum gap
between two insertions.

To see this, on each occupied slice retain the spatial direction
of greatest total $k_j$ times chosen length. Let $L'_j$ be the
chosen length on a retained piece and zero otherwise. Put
$\Lambda'=\sum_{j\ {\rm paths}}k_j L'_j$.
The paths with a chosen time piece contribute at most
$14\Lambda_0$ to $\Lambda$. Thus
$$
                 \Lambda\le14\Lambda_0+42\Lambda'.                 \tag{3}
$$
On a retained piece insert the coherent resolution in
[the prefix calculation §2](wilson_weighted_lines_dec12.md)
at **022b584bda8c01afe9a41f028151e2496a562d4b**.
For each unit coherent column $w$ the inserted matrix on the
left of the piece is $(k_j+1)ww^\dagger$, integrated in its
direction. Use the conjugate resolution on conjugate entries.
Choose the signed generator so that
$w^\dagger D_{k_j}(\exp(zX))=e^{\mathrm i k_j z}w^\dagger$
in the representation used. Apply the prefix substitution
with $u_e=\kappa h$ on the entire piece and $z=\mathrm i$.
The left exponential on the product gives the scalar
$e^{-\kappa h k_j L'_j}$. All other parts of the color map are
unchanged and contractive after the row and column are split
at $w$. The same argument applies to an intervening spatial
matrix with two open ends. No intermediate color is estimated
by a component sum. All selected bonds are disjoint and the
substitutions preserve the joint Haar integral at real argument.
Condition on the unselected links to continue the identity.

Estimate both deformed halves by adjacent halves (2), with the
same static slot lists as before. On undeformed halves use
adjacent halves (1) dropping the negative exponent. Of the
$2N$ halves, at most $2\min(N,q+s)$ can be deformed or carry
a nonempty list. On the others the vacuum contribution is
exact. The dimension terms from the deformed halves cost at
most $\Lambda_0/N$ in the logarithm, since
$\log d_{l(t)}\le |l(t)|$. By adjacent halves (2),(4) the total
quadratic cost is bounded by
$C_J\kappa^2 h\sum_{j\ {\rm paths}} L'_j\le C_J\kappa^2h\Lambda'$.
The constant here includes both halves. At fixed sufficiently
small $\kappa>0$ this proves
$$
 \frac{|I[\mathcal O]|}{Z_1}
 \le C_J^p\prod_{j:\, L'_j>0\ {\rm paths}}(1+k_j)
   \exp\{D\min(1,(q+s)/N)+\Lambda_0/N-\kappa h\Lambda'/2\}.         \tag{4}
$$
Use the geometric mean of (1),(4). For large $N$,
$1/(2N)\le ch$, so the negative exponent remaining is at
least $h(c\Lambda_0+\kappa\Lambda'/4)$ in magnitude before
the $D$ term. Use (3), for instance with
$c_1=\min(c/14,\kappa/168)$, to conclude (2).

As $q+s\le\Lambda$ this gives, whenever $D\le c_1 Nh/2$,
$$
 \boxed{\displaystyle
        |I[\mathcal O]|/Z_1\le C_J^p
            \prod_{j\ {\rm paths}}(1+k_j)e^{-c_1 h\Lambda/2}.}    \tag{5}
$$
The cost $D$ is the logarithm of the ratio, so (5) allows an
exponentially growing ratio. Without a spin estimate (2) also
gives (5) in $Z_2$ units. With no temporal slots or selected
pieces (1) alone has no spin cost.

## 3. Coordinate-monotone paths

For clarity there is a second unconditional bound with divisor
$Z_2$ that removes the product of dimensions. Suppose each path
is monotone in each lifted coordinate with span less than $N$.
Take the rows at individual sites with deterministic coefficients,
and omit additional scalars. For each axis let $\Lambda_\mu$
count the weighted bonds parallel to it. Choose an axis attaining
the greatest such number. Then
$$
                  |I[\mathcal O]|/Z_2\le C_J^p e^{-ch\Lambda}.       \tag{6}
$$
Indeed if this axis is time use (1). Otherwise use
[axis rotation and parity §1](wilson_twist_kinetic_dec20.md)
to transfer in that spatial direction. Each path can be read
forwards in that direction, by reversal if necessary. The
original time is now an antiperiodic spatial axis and the
periodic transfer sign inserts parity of norm one. The
positive comparison transfer has divisor $Z_2$. By
[reflection (1)](wilson_holonomy_reflection_dec20.md) with that
already antiperiodic axis, the static cut bound is
$Z_2^{1/N}e^{-4ch|l(t)|}$ including at the empty cut. The
coherent insertion bound at real links also holds with the
rotated signs by [the canonical metric (3)](wilson_twist_sources_dec20.md)
at **f199ee8ebe651a9be7e8d5abaa6370a7b1f2390e**.
The spinor rotation is unitary. Use the same slot calculation
as for (1) and $4\Lambda_\mu\ge\Lambda$.
In particular this estimate requires no long straight piece.

The original physical sign and $Z_1$ are kept in (1)–(5).
Equation (6) alone would still cost the full ratio in physical
units. [Finite checks](check_wilson_holonomy_paths_dec21.py)
test the unsplit slot products, direction choice, half counts,
real and continued matrices and exponent arithmetic.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
