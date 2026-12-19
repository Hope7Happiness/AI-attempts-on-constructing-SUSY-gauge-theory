# Local rectangular loop tails under three gauge probabilities

[Issue #270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana C14 and C18
at B08, D01 and E07. Li Botao, operator. OpenAI Codex GPT-6 /root,
19 December 2026 UTC. Prior repository inputs at
**45e030aaf409e7a36fb2bfb38bf1d0644ed6ae8b**.
[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305)
also uses the pure adjoint-overlap gauge weight separately.

## 1. A bound per specified rectangle

Use the pure gauge probability $\mathbb P_{\rm g}$ of
[line sign §1](wilson_line_sign_dec19.md) for each of the two actions,
or the Wilson probability $\mathbb P_{+u}^{(4)}$ of
[line cuts §2](wilson_line_cuts_dec19.md). The latter includes the
positive-mass Majorana factor with all four spin signs antiperiodic,
$\beta^{-1}\le u\le1/2592$. Gauge links are periodic on side $N$,
$V=N^4$, $\beta=4/g^2$, $\beta/\log N$ in a compact positive interval
and $\ell=1+\log\beta$. The overlap weight has its original
convolution-square collar. This section makes no assertion under a
signed measure.

Let $I$ be an axis rectangle of bonds with lengths $d_I\le l_I$,
$a_I=d_I l_I$ faces and ordered fundamental boundary product $U_I$.
Use the unit quaternion chord and put
$$
                  X_I=\frac{\beta}{a_I}|1-U_I|^2.
$$
Reversing traversal or moving the starting corner preserves $X_I$.
For any fixed $C_0$ take $l_I\le C_0\sqrt\beta/\ell^4$.
Suppose $2D\mid N$, $D$ bounded by a fixed power of $\beta$ and
$D\ge 8\max_I l_I$. Under any of the three probabilities,
for $j$ specified rectangles whose **face sets** are disjoint,
$$
 \boxed{\displaystyle
 \log E\exp\!\left(c\sum_{\substack{I\\\mathrm{rectangles}}}X_I\right)
                  \le C j .}                                       \tag{1}
$$
The constants are independent of all lengths and positions.
In particular they allow $d_I=1$. Boundary links may coincide.

## 2. The transfer estimate before localization

We give details of the endpoint in the length restriction.
Use [wide rectangles §§2–4](wilson_wide_rectangles_dec13.md) and
[iterated transport §§2–3](wilson_iterated_transport_dec13.md).
Use one ordered axis pair, the longer direction as time, and omit
one gap. The transverse path has $d$ consecutive positive links
$X_i,Y_i$ on the two slices. Use the same temporal gauge on all
open gaps. For $f$ any signed coordinate of the ordered product
write $\Delta_i=X_i-Y_i$, $M_i=(X_i+Y_i)/2$. The unchanged collar
and the two unitary substitutions on the real Gaussian feature give
the estimate below also at positive Wilson mass. Indeed the feature
is tensored by the Fock identity before inserting the positive slice
square roots. The changed crossing kernel is the original one times
the positive feature ratio, with norm controlled by the same
Schatten inequality. Fixed temporal links at the last gap give the
joint Fock and gauge rotation. At positive mass the cost of the
unprojected trace is at most $\exp(CN^3\ell)$ by
[line cuts (4)](wilson_line_cuts_dec19.md). Its proof uses
$1/(u\beta)\le1$ and the positive orientation at every field.
For the pure actions use [joint strips §2](../joint65_20261211/joint_strip_law_dec12.md).
Thus the simultaneous Gaussian bound for linear tests of $\Delta$
and its four-dimensional squared version in wide rectangles §3
hold with the same surface cost under all three probabilities.

For a gap path, clip each feature coordinate to the ball of radius
$1+1/d$. The difference of the clipped normal mean from $M_i$ is
bounded by $C\exp(-c\beta/d^2)$ as in iterated transport §3.
Here $\beta/d^2\ge c_{C_0}\ell^8$, so the full multilinear mean
error times $\sum_{i\ \mathrm{links}}|\Delta_i|$ is at most
$\beta^{-3}$ for large $\beta$. The derivative block and Jacobian
bounds use $(1+1/d)^d\le e$.

Call the path bad if any subinterval of $k$ links has squared
product difference greater than $L k\ell/\beta$, for a sufficiently
large fixed $L$. On every other path
$$
 S=\sum_{\substack{i\\\mathrm{links}}}|\Delta_i|
            \le d\sqrt{L\ell/\beta}<1,\qquad
 P^2=\max_{i\le j}|X_{i:j}-Y_{i:j}|^2\le L d\ell/\beta .
$$
Here the subscripts denote consecutive ordered subproducts.
The exact midpoint remainder in iterated transport (3) is bounded
by $C S P^2\le C_L d^2(\ell/\beta)^{3/2}$ there and by
$C d\sum_{i\ \mathrm{links}}|\Delta_i|^2$ elsewhere.

For a specified set of $k'$ bad paths choose one offending
subinterval per path. Their unit-width strips are face-disjoint.
Interchanging the axes, choose a cut missing at least half these
intervals by averaging. Apply the squared Gaussian bound to the
normalized endpoint differences in that direction. Its cost is
$\exp(CN^3\ell+C k')$, with a gain $\exp(-c L\ell k')$.
There are at most $\beta^{2 k'}$ choices of subintervals.
This proves the estimate
$\exp(C N^3\ell)\beta^{-8k'}$ by increasing $L$. No independence
of the bad paths is needed.

Tilt each gap path of rectangle $I$ by
$t_I=s_I\sqrt{\beta/a_I}$, $|s_I|\le c_0\sqrt{\beta/a_I}$.
Then $|t_I|d_I/\beta\le c_0/l_I$. Use the substitutions at twice
the tilt, with $c_0$ sufficiently small. Cauchy–Schwarz separates
the random error as in iterated transport §3. On a specified
subset of bad paths the log moment of the positive quadratic
error costs
$$
 C N^3\ell+C\sum_{\substack{\mathrm{selected}\\\mathrm{gap\ paths}}}
                    |t_I| d_I^2/\beta\le C N^3\ell+C k'.
$$
This uses disjoint gap-bond coordinates. The sum over subsets
therefore costs at most $C N^3\ell+C\beta^{-4}
\sum_{I\ \mathrm{rectangles}} l_I$ in log. Each deterministic
error, summed over the corresponding gaps, costs at most
$$
 C_L\left(s_I^2+|s_I|\frac{\sqrt{d_I^3 l_I}\,\ell^{3/2}}{\beta}
                         +|s_I|\right)
                       \le C'_L(1+s_I^2).
$$
The second multiplier is at most $C_0^2\ell^{-13/2}$. The signed
coordinate differences telescope. Hence for thresholds
$0\le h_I\le4\beta/a_I$ choose a signed coordinate of the scaled
difference at least $\sqrt{h_I}/2$ and take $s_I=c'\sqrt{h_I}$.
Markov and the eight choices per rectangle give
$$
 \Pr\{X_I\ge h_I\ \text{for each }I\}
       \le \exp\!\left(C N^3\ell+Cj-
                    c\sum_{\substack{I\\\mathrm{rectangles}}}h_I\right). \tag{2}
$$
A larger threshold gives the empty event. Different lengths within
one tilt work because all feature bounds were per path. Summing
over integer parts of the $X_I$ gives (1) with the additional
$C N^3\ell$ on this open list.

## 3. Removing the surface cost

Use the two grid translations per axis and the four slab inequalities
of [line sign §1](wilson_line_sign_dec19.md). Each rectangle is
strictly interior to one of the sixteen grids for a suitable
translation. Split by grid using Hölder. Place the entire product
assigned to each cell in its scalar multiplier. Repeat it by
alternating reflections and take power $D^4/V$ in the resulting
upper bound. For the Fock case these are the scalar inequalities
of [signed cells §2](wilson_cell_seminorm_dec15.md) at $+u$.
In a repeated cell, group by ordered positive axis pair, treating
the longer side as time, with either consistent rule for ties.
This costs at most twelve groups by Hölder. Orienting a rectangle
at the opposite corner or inverting it does not change its chord.
An omitted gap abutting a grid wall misses all rectangles.
The disjoint face sets give disjoint gap-bond coordinates within
each group. For a cell with $j_0\ge1$ occurrences (2) therefore
costs at most $C D^4\ell/N+Cj_0$ after the root. Empty cells cost
zero. This proves (1).

A second use of (2) needs no grid divisibility. For the pure laws
let $q_0=\ell^2/\sqrt\beta$. For every fixed $B>0$ on one event
of probability at least $1-e^{-B V q_0^2}$, for all allowed
lengths, axis pairs and $h\ge0$,
$$
 \frac1V\sum_{\substack{y:X_{d,l}(y)\ge h\\\mathrm{sites}}}
              |1-U_{d\times l}(y)|^2
       \le C_B\left(\frac{dl}{\beta}e^{-ch}
                       +\frac{(dl)^2 q_0^2}{\beta}\right).           \tag{3}
$$
Here $X_{d,l}(y)$ is $X_I$ at lower corner $y$.
Indeed on any subset use (2) for just that subset. Expanding
$\prod_I(1+(e^{c' X_I}-1)\mathbf1_{X_I\ge h})$ and summing
integer bins gives log cost $C N^3\ell+Cj e^{-c'h}$ on an open
disjoint list. Color the time starts by residue modulo $l$
and the transverse circle by at most $2d$ colors. Average the
omitted gap as in wide rectangles §4. Hölder and Jensen give
the log cost $C N^3\ell+C V e^{-c'h}/(dl)$ for the sum of
all scaled truncated squares at tilt $c''/(dl)$. Allow
$(B+1)Vq_0^2$ in Markov and take the union over sizes,
orientations and integer thresholds. Rounding down proves (3).

## 4. Overlapping lists

Suppose $j$ rectangles have face multiplicity at most $A_0\ell$.
Group by plane orientation and the two dyadic length ranges.
Within one group any rectangle can intersect in faces at most
$C A_0\ell$ others. Indeed all such rectangles lie in an enlarged
planar box of at most $C a_I$ faces, and each covers at least
$a_I/4$ of them. Greedy coloring therefore gives in total at most
$C_{A_0}\ell^3$ disjoint lists. For any fixed $T>0$, (1) implies,
on the regular periods of §1,
$$
 \Pr\{X_I>T\ell^6\ \text{for all listed }I\}
                    \le \exp(-c_{T,A_0}j\ell^3).                    \tag{4}
$$
Take the largest disjoint list. For later use, on a disjoint
list expansion over subsets and (1) give
$$
 \log E\exp\!\left(c'\sum_{\substack{I\\\mathrm{rectangles}}}
                  X_I\mathbf1_{X_I>T\ell^6}\right)
                  \le C j e^{-c' T\ell^6}.                           \tag{5}
$$
Take $2c'\le c$ and use (1) on each selected subset.
A bounded number of grids and signed orientations is allowed
by changing the constants.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
