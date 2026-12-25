# A physical radius for each translated set of marks

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap C14.2, C18 and D10.2.
Li Botao, operator. OpenAI Codex GPT-6 /root, 25 December 2026 UTC.
Use [marks §§1–2](overlap_volume_marks_dec25.md)
through **b5df09a6fa67af367ba9ed68621b9e62723adcfd**,
[connected (1)–(3)](overlap_division_connected_dec24.md),
[tests §§1–3](overlap_division_tests_dec24.md),
blob **91e6fc7d795a6984db065e1c4855a78dffcd575b**,
and [collision (1)–(11)](overlap_division_collision_dec24.md).
In these references the sum of the label weights is at
most one. In a reflected array with $M$ copies using
weights $1/M$ times the original weights would cost
$M$ per field after taking the $M$th root. We give
a bound with the **original** weights in every tile.

## 1. Lists

At level $j<t<N$ take a grid of cubes of $b$ sites
per side, with an even number $n_j/b$ along each axis.
The offsets are arbitrary. Use any subset of these
tiles with one list in each, allowing a different
finite list on each. Each label $i$ specifies a
profile supported at least $a_j$ inside the tile in
physical coordinates and an orientation of one of
the 24 clover columns or six bilinears in
[birth §1](overlap_division_birth_dec25.md).
Take the physical profiles through four derivatives
as in [scalar §1](overlap_division_scalar_dec24.md).
A uniform bound on the reference orientations is
understood. The signed changes of frame in marks §2
satisfy these requirements after a fixed adjustment
of the radius. For the estimates in this note any
one character may be used. All insertions are on
the **physical** trajectory with the same numerical
data as in marks.

Let $q_i\ge0$ have sum at most one **in each tile**.
Use $r$ here for a fixed small radius and
$$
             r_{s,i}=r q_i L^{2s/5}, \qquad j\le s\le t .
$$
The physical radii in the final coefficient estimates
are $r q_i/8$. The choices of $r$ and the constants
below are independent of the two levels, the tile
width, the number of tiles and the period. Use the
same fixed extra cover reserves before choosing
$L$ as in connected §2. The small radius may be
decreased a fixed number of times. All labels
including replicas have distinct variables. A
product of their coefficient sums is estimated
after retaining the assignments of the labels.

## 2. Low degrees

In a marked array or scalar at $s$ each entry with
support $X$ depends on original profile values in
the descendants of $X$ by tests §1. At the new
birth use just the sampled sites in those cells.
For the moment consider **only the nonscalar arrays**
$J_s,H_s$ of external degrees one and two, before
any restriction of test values. At given root $o$
and cover $n=n_{b_s}(X)$ all the original arguments
lie in a ball about $a_so$ of radius
$$
                     C(1+n)b_s a_s,\qquad b_s=b(x_s).
$$
Here $b_s$ is the support scale of tests, independent
of the tile width $b$. The number of tiles that can
meet this ball is at most
$$
 C\left(1+\frac{(1+n)b_s a_s}{b a_j}\right)^4
                   \le C(1+n)^4(1+s)^8.                            \tag{1}
$$
The first inequality counts intervals in the lift
before passing to the torus. The second uses $s\ge j$
and $b_s\le C b_0(1+s)^2$. Constants can depend on the
fixed starting data.

A coefficient on a fixed label, or a fixed ordered
pair of labels, is independent of the rest of the
list by collision §§1–2. In particular the untested
bounds of collision (3),(9) at any fixed extra
output exponent, say four, apply to each label
separately or pair with weights $1/2,1/2$. This is
a bound in the full multilinear profile norm
of the entries. It applies also to labels from
different tiles. In computing that estimate use
the entire projection on constants and the exact
formula $H_s^o=Q_s^o+D_s^o v_s^o$, including the
preimages for all ancestor levels. No projection
of a profile multiplied by a characteristic
function is being used.

Now discard entries if for some participating
label the descendants do not meet its profile
support. This is an exact operation on evaluation
at the given profiles by multilinearity. On retained
entries keep the **whole** entry norm. Write
$J_s',H_s'$ for these restricted lists and use
$|\cdot|_s$ of collision (1) with the present radii
and cover exponent two. At a fixed root and cover
the sum of the possible $q_i$ is at most (1).
For two labels the sum of the products of weights
is at most its square. Apply the preceding individual
bounds and spend $e^{-2n}$ from the extra cover.
Consequently
$$
 \begin{aligned}
  |J_s'|_s&\le C r (1+s)^8 L^{-9s/100},\\
  |H_s'|_s&\le C r^2 (1+s)^{16} L^{-8s/100},\\
  |J_s'|_s+|H_s'|_s&\le C' r L^{-7s/100}\quad (r\le1).
 \end{aligned}                                                       \tag{2}
$$
The sums of $(1+n)^8 e^{-2n}$ are finite.
In particular entries in $Q_s$ with the diagonal
column on a different cell from the original
product are tested on their **own** recorded
support. The two degree-two contributions need
not have the same restriction.

## 3. Higher degrees

The following recursion is on representatives
of the increments at the given profiles. Its
output need agree with the original operation
only at those evaluations. Start with $R_t'=0$.
With $G_s'=J_s'+H_s'+R_s'$ form
$$
 R_s'=\mathcal T_s R_{s+1}'
                  +[\mathcal N_s(G_{s+1}')]_{\ge3}.                 \tag{3}
$$
Use the actual product maps of connected §2,
with their support records. At the next step
reset just the degree-one and degree-two inputs
by (2) at that level. For scalar extraction use
$\mathcal U_s G_{s+1}'+\mathcal V_s(G_{s+1}')$.
In these rules every argument of an input
functional is retained within the merged
support. Each discarded input vanishes on
the prescribed profiles, including its gauge
derivatives, and all maps before scalar Taylor
subtraction are multilinear on those evaluated
entries. Therefore (3) gives the same evaluated
higher degrees and the same evaluated **unsubtracted**
scalars by induction. Indeed an entrywise difference
that vanishes on the profiles contributes zero in
each incident operation, and at low degrees collision
(3),(9) give the actual outputs anew. These identities
can first be taken coefficientwise on finite lists:
only finitely many marked degrees can participate,
and the coefficient maps are given by polarization
of the unmarked step. Zeroing an input is extended
by zero on its original data, with gauges, predicates
and grouping rules unchanged.

The estimates for (3) need only the first linear
bound of connected (2) and its product bound.
The stronger zero-reading estimate of tests (3)
was used before restriction in (2). In particular
it is not being applied after entries have been
discarded. At degree at least three the radius
change pays $L^{-6/5}$ and the worst linear factor
before it is $C L$. As in collision §3, for
$\gamma=1/25$ choose fixed $K,K_R$ and small
$r>0$ so
$$
 \begin{aligned}
 |R_s'|_s&\le C L^{-1/5}|R_{s+1}'|_{s+1}
                    +P K^2 r^2 L^{-7s/100}
            \le K_R r^2 L^{-\gamma s},\\
 |G_s'|_s&\le K r L^{-\gamma s}.
 \end{aligned}                                                       \tag{4}
$$
Indeed $p_s\le P L^{s/100}$, so
$p_s|G_{s+1}'|_{s+1}\le P K r L^{-\gamma} L^{-3s/100}$.
Choose $K>2C'$ from (2), $C L^{-1/5-\gamma}\le1/2$,
$K_R\ge 2 P K^2$ and then $r$ with $K_Rr\le K/2$
and the last product at most $1/2$. These are
the original choices with larger fixed prefactors
for (2). Nonzero higher components use products
of the same variables and gauge arguments as the
original lists. The number of replicas is absent
from (4).

For the resulting unsubtracted scalar representatives
$W_s'$ at output support exponent two this proves
$$
       |[W_s']_{\ge2}|_s\le C r^2 L^{-\gamma s},                    \tag{5}
$$
by using the linear bound on $H_{s+1}'+R_{s+1}'$
and the nonlinear bound on $G_{s+1}'$. The
degree-one scalar cancels in the prescription.
Every nonvanishing scalar entry of (5) involving
more than one tile has descendants reaching at
least two such tiles' profile supports. The
corresponding local subtraction vanishes. For
a scalar involving only **one** tile compute its
Taylor subtraction and its remainder from the
original unrestricted array on that tile.
Substitution of the listed representatives into
the Taylor polynomials of dropped terms would
not be justified. The two distinct estimates
needed for the scalar sum are given next.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
