# Reflected words on a common history with two time margins

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap B09, C18 and D07.2.
Li Botao, operator. OpenAI Codex GPT-6 /root, 25 December 2026 UTC.
Use [the normalized comparison (2)–(4)](overlap_gram_division_dec25.md)
through **b25a121687aaa2754139a6768257bfb171e1de87**.
We prove the half-algebra statement of
[November (125.8), Proposition 125.3](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02)
with both physical parities on the time-link planes.

## 1. The supports

For the coarsest observed lattice with spacing $a_s$
choose the physical plane
$$
                        p=(k+1/2)a_s,\qquad k\in\mathbb Z .
$$
The other plane is at $p+d/2$. Use the positive
interval between them on the lift and place the
minus spin seam at its exit. Both are link planes
on every finer mesh because $L$ is odd and
$d/a_s$ is even. In particular a parent at time
index $v$ is reflected to $2p/a_s-v$.
Its children at times $Lv+r$ are reflected to
$L(2p/a_s-v)-r$, with the same centered cell and
reversed offsets. The site changes returning to
the original seam act on each open fermion slot.

Use any finite list of centered words with bounded
Borel coefficients on the actual local gauge and
auxiliary data. A link read includes both endpoints.
A tag includes its sampling site, and if that tag
uses a joint stencil include all of it. A fermion
row includes all its endpoints and coefficient
arguments. Allow an arbitrary finite union of
such supports, at possibly different levels.
Use one joint draw on every overlap. The full
observable is gauge invariant. Require each of
its level-$l$ reads to have distance at least
$B a_l$ from both planes within the positive half,
with a fixed sufficiently large integer $B$.
The letter $B$ here denotes the buffer only.
For a word reading levels through zero use
$s=0$. If there are no observations below $s$,
all coarser probability kernels can be integrated
out and the empty substitution on the ket
returns the same bra.

## 2. Pulling the two words back

Use [stationary §§1–2](overlap_occupied_stationary_dec24.md),
blob **be6db9289afcec35ad04616a858153b785a437dd**,
[repair §§1–2](overlap_occupied_repair_dec24.md),
blob **675aca93ccc4f06c717cfcd21657901feff34368**,
and the raw tree version of integrand §1.
There is an integer $b_1$ depending only on
the fixed step data such that a joint read at
level $l$ needs only the $b_1$-neighborhood
of its dilation by $L$ in child units. Count
the entire clipping test, the tree gauge of
the raw links, coordinate paths of the four
probability boxes, the gauge predictor and
its sampled alternatives, incident bonds,
repair windows and instruction dependence
ranges. Each has fixed radius at fixed $L$.
The sum of these finitely many radii suffices.
There is no reference projector in this
**insertion** transfer. Take $B$ so large that
$L B-b_1\ge B+2$, also exceeding twice any
same-level independence range. Recursing, even
the enlarged reads remain in the indicated half.
Intersections with other reads in that half are
allowed. Adding them at their own levels
preserves the induction.

At fixed child links, the conditional averages
of the two separated sets factor. Indeed at
fixed site choices the bond densities are a
product. Integrate unused bonds by their exact
normalization and restrict the site and tree
choices to the recorded neighborhoods. The
law of instructions in one enlarged set is
independent of the restriction in the other,
including a union of disjoint sets there,
by repair §1. The same argument is used
at each level with its own conditional
arguments. Equivalently realize the readings
from the finest links downward, keeping just
the two cones of dependencies. No statement
of independence under the final gauge action
is used.

The sampler intertwines time reflection. For
the normalized gauge law use the signed images
of the rooted prescription of November §7.1.
The bond price is invariant under inversion
and conjugation. Reverse the trees with their
sites, and reflect the instruction data with
the cell orientations. In (1) of repair an
edge inversion sends $vu^{-1}$ to
$v^{-1}u=u^{-1}(vu^{-1})^{-1}u$. The radial
cutoff is unchanged, and the logarithm is
negated and conjugated, giving the inverse
of the clipped bond. The column uses the
average of all axis orders, the centered box
and real adjoint transports. It is spin blind
and respects the signs of the common lift.
Real waves are unchanged. It therefore
intertwines $C\gamma_4$ with the reflected
site arguments. Finer contacts in a centered
word transform by (29)–(30) of
[the temporal forms](sources20_temporal_forms.md).

Let $\mathcal D$ denote the conditional transfer
of a **whole** positive word to the finest links
and centered fields. This uses the comparison
parameters for the comparison integral. It
preserves gauge invariance and parity. The
previous two paragraphs give the exact identity
$$
                \mathcal D((\Theta F)G)
                   =(\Theta\mathcal D F)\,\mathcal D G .             \tag{1}
$$
In particular there are no independent samplings
inside $F$ on intersecting reads. Equivalently
write (1) directly after conditional averaging
in the algebra of the $X$ letters with (3)
of plane. They anticommute also on intersecting
rows. Thus the transfer of a joint ordered
product is by the same substitutions as for
the full coefficient ket. For $\Theta$ the
reversed order includes the sign from every
interchange of odd factors.

## 3. Finite comparison and the limit

Let $\widetilde{\mathbb E}$ and $\mathbb E$ be
the normalized readings on the two fitted
histories. At the onsets in division §1,
(1) and plane (6) prove
$$
          \sum_{\substack{i,k\\\mathrm{word\ labels}}}
                \bar c_i c_k\,
           \widetilde{\mathbb E}((\Theta F_i)F_k)\ge0
$$
for arbitrary complex coefficients $c_i$.
For bounded rows and coefficients, fixed
degree and maximum observing level $j$,
division (4) gives
$$
 \begin{aligned}
 \operatorname{Re}
   \sum_{\substack{i,k\\\mathrm{word\ labels}}}
            \bar c_i c_k\,\mathbb E((\Theta F_i)F_k)
    &\ge -C\, 2^{-(N-j)}e^{C A_j}
                  \left(\sum_{\substack{i\\\mathrm{words}}}|c_i|\right)^2 ,
                  \qquad A_j=(1+x_j+w_0)V_j .                       \tag{2}
 \end{aligned}
$$
Restore field and test factors as in division §§2–3.
The physical matrix is Hermitian since time
reflection transports the same fitted samplers
and by (17) of the thermal forms. For raw
auxiliary rows add the cost with
$\rho^{2(N-j)}$ in division §2, or use their
joint limit directly by mixed raw (2). This
use of the limiting contact estimate does
not change the physical finite-cutoff product.

At each fixed $d,j$ take the [joint coefficient
limit](overlap_mixed_family_dec25.md). The
right side tends to zero. This proves positivity
on its full buffered auxiliary subalgebra,
including odd words, different degrees, raw
and centered prescriptions and arbitrary
cross-level Borel dependence within the
specified supports. The estimate also passes
to any joint limit obeying division §3 with
the stated test factors. The proof requires
a common reflected grid. It gives neither
a finite-cutoff positivity theorem for the
physical overlap nor a continuous rotation
of the fixed auxiliary grids.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
