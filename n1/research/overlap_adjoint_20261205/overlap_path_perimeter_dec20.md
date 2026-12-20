# Perimeter tails for rectangles in four dimensions

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, adjoint overlap. Common gauge input and
[Wilson application #270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270).
C14 and C18 at B08.5, D01. Li Botao, operator. OpenAI Codex GPT-6
/root, 20 December 2026 UTC. Input main
**3b406b13ce754b73f3da17b249a471f61a8f1258**.

Use each of the three probabilities of
[path tilt (7)](overlap_path_tilt_dec20.md) at
**43bad947b6213595f0c9b4cd7a83900e988aabb6**.
These are the original pure Wilson and collared pure overlap
laws and the full all-antiperiodic Wilson law at
$\beta^{-1}\le m\le1/2592$. Keep the same coupling range.
For an axis rectangle $I$ with lengths $1\le d\le L$, denote
its ordered fundamental boundary product by $U_I$. The chord
is invariant under reversal and cyclic permutation.

Take $2B_0\mid N$ with $B_0$ bounded by a fixed power of $\beta$.
Use any $j$ distinct cells of this grid. In each take one rectangle
with its closed maximum-distance $d$ neighborhood strictly inside
the cell. Then with constants independent of both lengths,
$$
 \boxed{\displaystyle
       \log\mathbb E\exp\left(
        c\sum_{I\ {\rm rectangles}}\frac{\beta}{L_I}|1-U_I|^2
                            \right)\le Cj .}                       \tag{1}
$$
For a single rectangle one can translate the grid separately,
e.g. take $B_0\ge 4L+4$. On $N=32\cdot3^i$ one can take the
least power of three above $4\beta+4$ for all $L\le\beta$.
Larger $L$ give $\beta|1-U_I|^2/L\le4$ deterministically.
In particular
$$
       \mathbb E(1-\operatorname{tr}_{\mathbf2}U_I/2)^k
                     \le e^C k!\left(\frac{L}{2c\beta}\right)^k
                       \qquad(k=1,2,\ldots).                     \tag{2}
$$
This follows by the positive exponential series. The price in
(1) uses the long side in place of area. The separation hypothesis
differs from [the area estimate (1)](../november_majorana_transfer_20261201/wilson_plane_rectangles_dec19.md).

## 1. Paths in each end slice

Take the long side as time. Write $x$ for the other rectangle
direction and $y,z$ for the remaining axes. On a lift the short
side runs from $(0,0,0)$ to $(d,0,0)$. For $d\ge16$ let $r$
be the largest power of two at most $\sqrt d$. Choose $i,j,k$
independently and uniformly in $\{0,\ldots,r-1\}$. From the
left endpoint visit, for dyadic $s=1,2,\ldots,r$, the vertices
$$
 (\lfloor s i/r\rfloor,\lfloor s j/r\rfloor,\lfloor s k/r\rfloor)
$$
in increasing scale, using coordinate-order runs between successive
vertices. From the right endpoint take its reflected path under
$x\mapsto d-x$ with the **same** offsets. Join the two inner ends
by the straight $x$ path and traverse the right connector backwards.
The connectors are monotone and disjoint since $r\le d/4$.
The middle meets each only at the end, ignoring empty runs.
Every path has length $d+2j+2k\le d+4r$.

For the run in any one axis at level $s\ge2$, the transverse
coordinates are independent, each uniform at the current or
preceding dyadic size. A specified bond has use probability at
most $4/s^2$. The sum of the probabilities is the expected
length, at most $s$. The Euclidean norm of this probability list
is therefore at most $2/\sqrt s$. For the middle the corresponding
bound is $\sqrt d/r\le2$ by its two independent transverse offsets.
Adding these vectors over runs and ends yields
$$
 \left(\sum_{e\ {\rm bonds}}\pi_e^2\right)^{1/2}
   \le 2+12\sum_{\substack{s=2,4,\ldots,r\\{\rm dyadic\ levels}}}
                      s^{-1/2}\le C .                              \tag{3}
$$
This is the quantity required by path tilt, uniformly even for
$d=L$. Denote the average product by $F$.

## 2. Returning to the original short sides

Let $R$ be the chord between the two $F$'s with straight temporal
transports as in path tilt. At each end the cost of replacing
the straight product by the average is bounded by the average
of the individual chord costs. Sort the runs of **each connector
separately**, from its outer endpoint, into order $y,z,x$. This
takes at most $C(1+\log d)^2$ adjacent swaps at that end. Swapping
runs costs the chord of the corresponding rectangle, by unitary
invariance on both sides, and both lengths are at most $r$.
The sorted path goes first $j$ steps along $y$, then $k$ along
$z$, then $d$ along $x$, returning along $z,y$. Move the $x$ run
past the transverse runs. This costs just the two chords of
rectangles of lengths $(d,k)$ and $(d,j)$, dropping zero widths.
Consequently
$$
 |1-U_I|\le R+\mathbb E_{i,j,k}
    \sum_{\rm two\ ends}
    \left(\sum_{\rm connector\ swaps}|1-U_{I'}|
                       +\sum_{\rm two\ moves}|1-U_{I''}|\right).   \tag{4}
$$
Here $I',I''$ are the actual displaced rectangles. The right
connector was sorted before reversal, so the transverse pieces
cancel in inverse order. No products are commuted without a chord
cost.

## 3. Iteration and localization

Normalize each rectangle chord by $\sqrt{\beta/L}$ using its
own longer side. Repeated use of (4) dominates it by a finite
positive combination of terms $\sqrt{\beta/D}\,R$ of path tilt,
where $D$ is the span of that test. For short side at most a
fixed $d_0\ge16$, use just the straight path with $H=d\le d_0$.
Every other term uses (3) and length at most $2D$. Each child
rectangle has short side at most $r<d$ and lies within distance
$r$ of the parent. Induction gives total support within distance
$d$ of the first rectangle since $2r\le d$.

To bound the total coefficient let $W(L,d)$ be its supremum
over placements and orientations in the lifted construction,
and $W_{<d}$ the supremum for all smaller short sides and any
long sides. For $d>d_0$,
$$
 W(L,d)\le 1+4\sqrt{d/L}\max_{1\le h\le r} W(d,h)
                + C(1+\log d)^2\sqrt{r/L}\,W_{<d}.                \tag{5}
$$
In particular, for $1\le h\le r$,
$$
 W(d,h)\le1+C'\sqrt{h/d}\,W_{<d}
$$
by (5) at $(d,h)$ since $(1+\log h)^2 h^{-1/4}$ is bounded.
This includes the straight case. Substitution in (5) gives
$$
 W(L,d)\le5+C''(1+\log d)^2 d^{-1/4} W_{<d}.
$$
Choose $d_0$ so that the last coefficient is at most $1/2$
for every $d>d_0$. Induction gives $W(L,d)\le10$.

In each selected cell divide the coefficients by ten, completing
to a probability with a zero term. Select one term in each cell
under the product of these finite probabilities. By Jensen first
for the square and then for the exponential, the left expectation
in (1) before taking log is at most the mean of the exponential
moments of the selected squared tests with coefficient $100c$.
All their supports are strictly internal. Apply path tilt (7)
with fixed $C_0$ covering (3), two and $d_0$. This proves (1).
Only the choice of terms was independent. All links remain in
the original joint integration.

[Exact checks](check_overlap_path_perimeter_dec20.py) enumerate
bonds, intersections, sorting, ordered products and successive
length ratios.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
