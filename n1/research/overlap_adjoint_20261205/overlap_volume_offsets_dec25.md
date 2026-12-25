# Fine offsets of a grid with a fixed number of tiles

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap C14.2, C18 and D10.2.
Li Botao, operator. OpenAI Codex GPT-6 /root, 25 December 2026 UTC.
Use [dense (1)–(7)](overlap_volume_dense_dec25.md)
at **43735c07633c7f98654a5329cbbfb35ef7e97209**.
We need an arbitrary number of profiles to miss
the same margins. Increasing the tile width in
[dense (7)](overlap_volume_dense_dec25.md) would
increase the cost after taking a root. Instead
we pay for finer offsets by a power in the radius.

## 1. Two resolutions

Let $0\le j\le l<t<N$ and $m=L^{l-j}$.
Use cubes of side $b a_j$ with $b$ a positive
integer dividing $n_j$ with even quotient.
Regard them as cubes of $bm$ sites in level-$l$
units, with boundaries on the link planes of
**that** level. Initial profiles in each tile
lie at least $a_l$ inside it. Use the character
and thermal parameters of dense §1 and the
coefficient norm there, except that the radii
are now
$$
                           \frac{r q_i}{8m^4}.                      \tag{1}
$$
The weights $q_i$ sum to at most one separately
in every tile. Copies are transformed with the
grid at $l$, including the original scalar
subtractions below $l$. The number of tiles
is $M=V_j/b^4$, independent of $m$.

The conclusion of dense (1),(7) at radii (1)
has the **coarser** cost
$$
 \begin{aligned}
    \|F\|_\infty&\le e^{C V_t},\\
    \frac{\|N_{\ell'}(F)\|}{\mathcal Z}
            &\le e^{C V_j+w_0 V_0},\\
    \frac{\|\widetilde N_{\ell'}(F)\|}{\widetilde Z_{\ell'}}
            &\le \frac{\widetilde Z_0}{\widetilde Z_{\ell'}}
                  e^{C' V_j+w_0 V_0}.                              \tag{2}
 \end{aligned}
$$
Here $\ell'$ denotes the character index, and
the onset in dense (7) suffices. All constants
are independent of $m$. We give the changes in
the proof.

For steps to $l$ and the pending numbers below
$l$, dense §§1–2 apply literally with $bm$ in
place of $b$. For the combined **marked scalar**
in the exponent their bound is $C V_l$ at
unreduced radii. Its constant coefficient vanishes.
After (1) the cost is at most $C V_l/m^4=C V_j$.
The same decrease of radii only improves the
birth bound.

Continue the nonscalar calculation down to $j$
without any new subtraction. Indeed every
prescribed subtraction below $l$ was counted
in the pending numbers. The transformed
degree-one input and the actual two-profile
preimages use the same position-independent
matrices of [marks (1)](overlap_volume_marks_dec25.md)
on the torus, whether or not a face of the
grid respects the cells below $l$. Mixed
preimages at the birth vanish exactly by
disjoint support. Thus [budgets (2)–(5)](overlap_volume_budgets_dec25.md)
applies to the actual nonscalar insertion down
to $j$ at full radii. Its only tile count is
budgets (1), valid still for the offset cubes of
side $b a_j$. It does not use a minimum separation
for (2)–(5). In particular the reset of degrees
one and two uses the ordinary hierarchy on the
**transformed profiles** and requires no
transformation of that hierarchy below $l$.
The degree-one scalar on this interval can be
bounded at full radii by $C r$ per root using
connected (2) on budgets (2). Use budgets (5)
for all higher scalar coefficients. The actual
new scalar cost at radii (1) is at most
$$
          C r m^{-4}
             \sum_{\substack{j\le s<l\\\mathrm{levels}}} V_s
                \le C r V_j/(L^4-1).
$$
There is no claimed cancellation of these
scalars with the pending numbers. The same
evaluated nonscalar entries can be used both
above and below $l$, with their full supports
and their estimates at the coarser count.
Finish at $j$ as in dense §3. This proves (2).

## 2. Avoiding the margins

Fix a sufficiently large integer $B$ in
level-$l$ units. It includes the buffer
in [tiles §1](overlap_volume_tiles_dec25.md),
the initial stencil radius of birth §1 and
all incident tests, so that a distance $B a_l$
at a profile suffices for the lifted half words
at $t$. Suppose $k\ge1$ profiles are supported
in respective cubes of side $2a_l$. If
$$
                            bm>(2B+6)k ,                           \tag{3}
$$
one offset can be chosen in each direction
such that every profile is inside a tile and
has margin $B a_l$. There are $bm$ choices
per direction. In units $a_l$, the projection
of a support enlarged by $B$ has length at most
$2B+2$. It forbids at most $2B+4$ residues of
the half-integer boundaries, including ties.
The union bound gives a choice independently
on the four axes. All uses of (2) are uniform
in these offsets and in the assignment of
profiles to tiles. Several profiles in one
tile are allowed to coincide.

In particular $b=1$ is possible using the
least $m=L^{l-j}$ satisfying (3), with
$m\le L(2B+6)k$. The loss in (1) is then
at most a constant times $k^4$ per label
on extraction. No bound exponential in $k^4$
per label is needed.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
