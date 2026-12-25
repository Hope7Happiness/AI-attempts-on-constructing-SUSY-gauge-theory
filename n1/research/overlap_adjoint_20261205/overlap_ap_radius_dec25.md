# One positive radius for physical sources on the growing four-dimensional cubes

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap B08, C14.2, C18 and D02.2.
Li Botao, operator. OpenAI Codex GPT-6 /root, 25 December 2026 UTC.
Use [the prescription](overlap_ap_target_dec25.md)
through **b89e8f012d231f0164d474ca672b82e3f88cbc11**,
[the signed samplers](overlap_ap_transfer_dec25.md),
[hierarchy §§1–4](overlap_antiperiodic_hierarchy_dec25.md)
and [volume §§1–3](overlap_antiperiodic_volume_dec25.md),
blob **d0b834d5678f515f8feec873a7cf4d8c76e14f85**.
We work at finite cutoff. The radius, cutoff delay and
estimates below are independent of the degree and
number of source labels. The same local integration
and November inputs as for the cited hierarchy are used.

## 1. Estimate and observable

Let $\mathcal B$ be a fixed compact physical box.
Allow any finite ordered list of the 24 current
and six pair orientations with unit $C^4$ profiles
supported there, spin lifts, and the inverse matrices,
two-label preimages and scalar subtractions of
[birth §§1,3](overlap_division_birth_dec25.md),
blob **170603305e81144c98941902622042c53fb9ad61**.
Take weights $q_i\ge0$ with sum at most one.
Use $\|\cdot\|_\eta$ for the absolute sum on
label subsets with weight $\prod_{i\in I}\eta q_i$
on subset $I$, using variation on observed arguments.
Take the supremum over the finite lists and weights.
Distinct copies implement a repeated even source.

Allow in addition the **centered** auxiliary readings
in [buffer §§1–2](overlap_gram_buffer_dec25.md),
blob **14c4ebce9b5a33ac1f97f09c6948b71512718cbf**,
on the same box through any fixed finest level $s$,
including arbitrary choices of the coarser levels
through zero and the joint local link and tag history.
Enlarge the box by fixed margins to include all
arguments of the readings. Denote this restriction
of the history by $A_{\mathcal B}$. It starts with
the links and reference repair data at $s$ and
keeps the indicated draws on the steps from $s$
through zero. To observe incoming predictor and
forest draws on the step from $s+1$ also, start
at $s+1$ and include their sites. This is one
more fixed resolution. Use all coordinate
monomials of the auxiliary rows in this box, in cell
units first. Sum over those finitely many output
monomials, retaining variation of their coefficients
on $A_{\mathcal B}$. This gives a bound also after
multiplication by bounded Borel functions on those
arguments. The number of coordinates depends only
on the box and the fixed levels. For example on a
cube of side $h$ their number is at most
$$
       12\sum_{\substack{0\le l\le s\\\mathrm{levels}}}
                                  (2+h/a_l)^4.
$$
A finite sum with the cut dependence of the last
number rounded up can be used throughout.

Write $F_u$ for the normalized reading with the
current and pair birth at $u$. At $u=N$ use the
microscopic centered marks. At
$t=\lfloor(\log_L\log x_N)/8\rfloor$ use the masked
marks. With auxiliary readings keep every incident
subtraction, i.e. use the centered open ket and
then the indicated output maps. There is an
$\eta>0$ such that on the selected periods, for
all selected cutoffs beyond one delay at each
period,
$$
 \boxed{\displaystyle
 \max(\|F_N\|_\eta,\|F_t\|_\eta)\le C_{\mathcal B,s},
 \qquad
 \|F_N-F_t\|_\eta\le C_{\mathcal B,s} L^{-(t-1-s)/40}.}             \tag{1}
$$
Without auxiliary tests take $s=0$. The constants
can depend on the fixed starting data including
$w_0$. On half the radii each tail from order $k$
gains $2^{-k}$. The same assertions hold for a
bounded ball of auxiliary rows with arbitrary fixed
total radii. Indeed expand each in coordinates in
the fixed box. Row costs are bounded by the Euclidean
norm times the square root of the number of coordinates,
and field units at level $l$ add $a_l^{-3/2}$.
The sum over all external auxiliary subsets uses
the corresponding exponential of the total radius.

## 2. Vacuum and the two finite integrals

Use [reset (7)](overlap_occupied_reset_dec24.md),
blob **24c9d1a2838b102f244d857bf10b0a29ab61f043**,
and [target (2)–(4)](overlap_division_target_dec24.md),
blob **6936a3f4221a396b3ca9ba879d862c113940fb99**.
At the step $l+1\to l$, $V_l=(n_0dL^l)^4$.
The gauge tree leaves $(3L^4+1)V_l$ positive
links and the output has $4V_l$. With the same
notation as reset (7), at its coupling $\beta$
$$
 \begin{aligned}
 u_l-u_{l+1}
   ={}&-4V_l\log Z_{\beta\alpha}
       +(3L^4+1)V_l\log[(2\pi/\beta)^{3/2}j(0)]\\
      &-\tfrac12\log\det A^\flat+\log\lambda_z(1,1)
           +\sum_{\substack{i\\\mathrm{short\ scalar\ labels}}}c_i .
 \end{aligned}
$$
All these terms belong to the unmarked integral.
Count the microscopic constant once at entry.
The change of mesh does not affect the gauge
counts. The short lifted terms and wave obey
hierarchy §§2–3. Hence
$|u_l-u_{l+1}|\le C_{L,h} V_l(1+\log x_{l+1})$
with $h$ here the slot weight of reset.
For the same fitted target and depths at **every**
stop $0\le j\le N$,
$$
 -\frac1{V_j}\log(e^{-u_j}\mathcal Z)
   \le w_0 L^{-4j}
      + C_{L,h}\sum_{\substack{0\le l<j\\\mathrm{levels}}}
                              L^{-4(j-l)}(1+\log x_{l+1})
   \le w_0 L^{-4j}+\frac{C_{L,h}}{L^4-1}(1+\log x_j).               \tag{2}
$$
The initial inequality at zero uses the selected
periods and common $w_0$ of target (2). It uses
the integrated vacuum, including all index sectors.

Use the heat comparison fit for the **same**
four signs. Its parameters and extracted constants
are its own. Use [comparison trajectory (1)–(5)](overlap_gram_trajectory_dec25.md),
blob **5c3727ff1185af4b98344a529ba2c0a42b27eb85**,
[division (1)–(4)](overlap_gram_division_dec25.md),
blob **2b7cb72a53c6974dfa4e8ec8715ca732257c0b6f**,
with hierarchy §4, including the wave on the
diagonal. The common unmarked reference, the
difference estimate before division and (2) imply
$$
 \left\|\mathcal H_t/\mathcal Z-
       \widetilde{\mathcal H}_t/\widetilde N(1)\right\|_\infty
       \le 2^{-(N-t)}e^{C A_t},\qquad A_t=(1+x_t+w_0)V_t,            \tag{3}
$$
with $\widetilde N(1)>0$ at the onset of division.
This inequality concerns **unmarked** densities at
$t$. On both of them apply exactly the same
physical insertion operators there. The output
rows and conditional kernels below $t$ are those
of the respective fits. No physical inverse
response is recomputed on the heat side.

In the following comparison the positive form
is on the heat integral itself. [Plane (6)](overlap_gram_plane_dec25.md),
blob **c278ff8605df25b6f17d1f8dacf7f1de356e0ef6**,
and buffer (1) apply at finite depth. In each
direction move the minus seam to the exit of
the chosen half. A perpendicular seam remains
inside the halves with the same signs on both
sides. The signed symmetry checked in
[transfer §1](overlap_ap_transfer_dec25.md) and
the placement averages of hierarchy §4 give
the other directions by conjugation, with
$C\gamma_\mu$ and reversed field order. These
operations act on entire inserted words,
including their fixed physical coefficients.
## 3. Copies with a full budget on each tile

Take a power of three $b$ such that a tile of side
$b a_0$ can contain $\mathcal B$ with the buffer
of every read, the birth stencil and at least
one extra spacing $a_0$ on every side. Put the
boundaries on level-zero link planes, choosing a
common offset to contain the box. For all large
selected periods $n_0d/b$ is even integral. Write
$M=(n_0d/b)^4$ for the **total** number of tiles.
These boundaries are link planes on every finer grid.
In particular $V_s/M=(bL^s)^4$.

Take any array of occupied tiles with distinct
labels in each, and weights summing to at most
one **separately** in each tile. Include one
coordinate monomial in each occupied tile,
multiplied by a scalar of supremum at most one
on its local history. It suffices to use singlets
of definite parity. For a component test on one
tile first average the product over the local gauge
group, including the endpoints of every link.
Its expectation is unchanged. The transformed
slots have unit row norm, the tested scalar remains
bounded, and the average is supported in the same
tile. Thus this reduction also bounds the variation
of a component, with no gauge invariance condition
on the original test. One can use the resulting
integral of products when estimating any replicated
array by absolute values.

For the product of the current and pair insertions
use [marks §2](overlap_volume_marks_dec25.md),
blob **652866d794433d8259c5cbea3c85768d803fa36a**,
and [current (1)–(3)](overlap_gram_current_dec25.md),
blob **7ecbab3ee4ef257b869ea60f1e3562b8c0e60005**.
At $t$ the two-profile preimage is at a common site.
All scalar subtractions with at least two labels
evaluate their jets at a common point. Thus neither
can meet two tiles. The exponential splits at
insertion. Field order on $b_I$ odd labels gives
$\mathrm i^{b_I}(-1)^{b_I(b_I-1)/2}=\mathrm i^{b_I\bmod2}$.
Use the actual permutation on adjoining auxiliary
slots. Multiplicative reflection of an exponent
coefficient has phase $\mathrm i^{b_I}$, also
$-1$ for a pair of odd labels in the preimage.
Hence different degrees of a given word reflect
coherently. Ordered copies, inverse reflections and
moving the seams change the bounds by no ordering
factor. Orientation norms under signed permutations
are uniformly bounded since the spin lifts form
a finite group. At the level-zero boundaries all
scalar placements transform with the hierarchy.

Here is the uniform cost at radii $r q_i/8$.
Use [budgets (1)–(5)](overlap_volume_budgets_dec25.md),
blob **fd84a94685459f8da0c429c35ae15c2420ed364c**,
and [dense §§1–2](overlap_volume_dense_dec25.md),
blob **1bf7fcaf55a1cb03f32e3858712bb886087f6ae4**,
at grid level zero with just one character.
We give the dependence needed for arbitrary
numbers of copies.

1. At level $l$ and cover $n$, only profiles
   meeting descendants of the recorded support
   can contribute on evaluation. Their total
   weight per root is at most
   $C(1+n)^4(1+l)^8$. This counts intersecting
   tiles before projection, using the radius
   $C(1+n)b(x_l)a_l$. For pairs square this
   bound. Use the individual estimates of
   [collision (3),(9)](overlap_division_collision_dec24.md),
   blob **ac6ed47efd644e24705294419e44df5f2dff848e**,
   before evaluation, including the preimages.
   Two spare cover exponents sum the resulting
   polynomial. At moving radii $r q_i L^{2l/5}$
   the two bounds are $Cr(1+l)^8 L^{-9l/100}$
   and $Cr^2(1+l)^{16} L^{-8l/100}$.
2. Reset the two low degrees by these evaluations
   at each level, preserving all input supports.
   The higher recursion uses [connected (2)](overlap_division_connected_dec24.md),
   blob **410a60374454c009fc491f795d845805283f7f17**.
   The linear term costs $C L L^{-6/5}$ and
   products cost at most $P K^2 r^2 L^{-7l/100}$
   under the bound $K r L^{-l/25}$ on the
   total increment. As in budgets (4), choose
   $L$ for the linear contraction, then the
   fixed $K$ for the two low degrees, then
   $r$ for the nonlinear term. This gives
   $K_R r^2 L^{-l/25}$ for degrees at least
   three, and $C r^2 L^{-l/25}$ for the
   unsubtracted scalar of degrees at least two.
   This uses no estimate of a Taylor coefficient
   after deleting evaluated zero terms.
3. Within a tile use the original unrestricted
   scalar subtraction of [scalar (3)–(5)](overlap_division_scalar_dec24.md),
   blob **ada8435b94c8e452577f8dfbb943ba1707e3d01c**.
   At a root the same tile count applies to the
   central point and descendants. The degree-one
   remainder is zero. For at least two labels the
   fourth-order gain and radius reduction cost
   $L^{-36l/10}L^{-4l/5}$. Across tiles the
   subtraction vanishes. Separation implies
   $1\le C(1+n)^5 b(x_l)^5 L^{-5l}$ on the
   evaluated entries. Thus the total integrated
   scalar remainder above $s$ is bounded by
   $$
    C r^2 V_0\sum_{\substack{l\ge s\\\mathrm{levels}}}
       \big[(1+l)^8L^{-11l/25}+(1+l)^{10}L^{-46l/25}\big].
   $$
   Here $4-5-4/5-1/25=-46/25$. For pending
   subtractions below $s$, including degree one,
   count the central terms and use the Taylor
   orders through three as in dense §2. The cost
   is at most $C r\sum_{l<s\ \mathrm{levels}}V_l$,
   since $(1+l)^8 L^{-2l/5}$ is bounded.
   With all subtractions pending the bound is
   $C r V_t$.
4. At $s$ exponentiate the absolute regular
   and disjoint packing costs, as in
   [density (1)](overlap_mixed_density_dec25.md),
   blob **d9614d156fe8705e2ec60d5159c7d216ebeb1789**.
   The additional marked cost in the exponent
   is at most $C r V_s$. Use (2) at $s$.
   The absolute coefficient sum of the
   normalized physical ket density at $s$,
   with the sum outside the supremum, is at
   most $\exp(C_s V_s)$. At $t$, before
   integration, each site meets at most one
   profile list. The absolute operator sum
   there is at most $\exp(C V_t)$ by item 3
   and the site estimates of birth (2).

Pair the ket at $s$ with the auxiliary inputs
at levels through $s$. At a given history their
joint substitution on the open slots at $s$ has
alternating evaluation norm at most the product
of the row norms by [variation §3](overlap_division_variation_dec24.md),
blob **f6e9d24b8419e44b639dad8bb11cff2326f6cebb**.
There are at most $C_{\mathcal B,s} M$ rows.
The conditional kernels have mass one. For unit
coordinate rows the cost is at most one. The same
estimate holds for the gauge averages above.
The physical absolute sum for this array is
therefore at most $\exp(C_s V_s)$.
## 4. The estimate before the root

For the same array evaluated on the heat history
the change of the entire weighted reading is at most
$$
      2^{-(N-t)}\exp(C' A_t).                                       \tag{4}
$$
Indeed at $t$ use (3) and the operator sum in
item 4. For the further gauge kernels, telescope
as in division §2, at cost
$C V_t r_t\,2^{-(N-t)}$ with the trial disk
radius $r_t$ of that note. For the output rows
(3) of division costs at most $C 2^{-(N-t)}$
per unit row in operator norm. The other rows
are contractions, in either fit. Replacing one
row at a time in their alternating evaluation
therefore costs $C_{\mathcal B,s} M 2^{-(N-t)}$,
with no factorial in the number of slots.
Apply these estimates to the unmarked normalized
density with its bound $e^{C A_t}$ and the same
operator sum at $t$. This proves (4) after
increasing $C'$, independently of the number
of marked labels. Comparison of the laws uses
the same history arguments even for Borel
multipliers. For fixed $d$,
$L^{4t}\le(\log x_N)^{1/2}$ and $x_t=x+t\ell$.
Thus impose (4) at most one by one delay at each
selected period. The total comparison cost
on **every** such array is bounded by
$\exp(C_s' V_s)$.

Take $k\ge1$ specified labels and an auxiliary
monomial on the initial single tile. In each copy
give each label weight $1/k$. Divide its ordered
word by $(8k/r)^k$. For $k=0$ use divisor one.
Every product of copies and blanks on the
comparison side now has modulus at most
$\exp(C_s' V_s)$ by coefficient extraction.
Only one coefficient is selected per array.
No product of estimates for independent tile
integrals was used.

Use the stopped reflections of
[tiles §2](overlap_volume_tiles_dec25.md),
blob **71307a9dbaa1e9eb17b9af8541058f8db3ad0f6e**,
in each of the four directions on this **one**
heat integral. At a cut, put the two half words
in their required order. Opposite parities give
zero. For matching parities reflection and
Cauchy–Schwarz bound the modulus by the geometric
mean of the two reflected readings. Both half
words use one joint draw on their overlaps.
There is no change of character or vacuum in
this inequality. Repeating a random half and
its reflection with equal probabilities preserves
the expected count of occupied tiles. In each
axis a cut before a longest run of equal slab
labels admits a choice doubling that run or
making it constant. The finite circular list
therefore stops almost surely as in tiles §2.
Earlier constant axes remain constant in their
**labels**. The final array is full with
probability $1/M$ and otherwise empty.

For a nonzero starting value all descendants
used in the geometric means are nonzero.
Bound the logarithms above by $C_s' V_s$
at every array. Stopping first at a finite
number of trials and bounding unresolved
paths by this same number gives, in the limit,
an upper bound $C_s' V_s/M$ on the initial
logarithm, since the empty reading is one.
A zero starting value needs no argument.
Finally use (4) on the single initial list
with the same weights. For each coordinate
monomial and **every** bounded scalar test
of norm at most one this proves
$$
       |[F_t]_I|\le 2 e^{C_s'(bL^s)^4}(8k/r)^k,
                       \qquad k=|I| ,                              \tag{5}
$$
with the empty power interpreted as one.
The supremum may be taken separately for each
coefficient, giving total variation. Complex
multipliers are permitted throughout.

## 5. Summation and microscopic return

For arbitrary weights on the original list,
$$
 \sum_{\substack{|I|=k\\\mathrm{label\ subsets}}}
                 \prod_{i\in I} q_i
 \le \frac{(\sum_{i\ \mathrm{labels}}q_i)^k}{k!}\le\frac1{k!},
 \qquad \frac{k^k}{k!}\le e^k .
$$
The distinct-label terms occur $k!$ times in
the power. In (5) take $\eta\le r/(16e)$, also
inside the radius in density (1). The degree
sum is bounded by the constant in (5) times
$\sum_{k\ge0\ \mathrm{degrees}}2^{-k}=2$.
Sum the fixed coordinate count of §1.

For the original birth use density (1) on
the single list, with the same gauge and row
observations and the common vacuum. The bound
in summed radii before projection is
$C_{d,s,\mathcal B} L^{-(t-1-s)/20}$.
The proof of [matching (10)–(12)](overlap_division_matching_dec25.md),
blob **061511da4e56bdaf8803377ff2c4d9539ff4e5ce**,
uses (3),(7),(9)–(11) there on differences
of the two inputs with the same placement of
every scalar jet. Those estimates are precisely
the marked inputs of hierarchy §1. At $s$
one stops with the pending numbers as in density
§1. The remaining probability kernels, row
evaluation and projection to local data preserve
the bound. Increase the delay until
$C_{d,s,\mathcal B}\le L^{(t-1-s)/40}$.
This proves (1), with no degree in the delay.
The finitely many smaller admissible periods
can use density (1) at their own fixed volumes.
For increasing boxes and resolutions exhaust
integer bounds before taking a diagonal.
The result removes the volume price for the
current and pair restriction in continuation
(4). The proof does not assert finite-cutoff
positivity of the original physical functional.

Signed by OpenAI Codex GPT-6 /root under Li Botao,
25 December 2026 UTC.
