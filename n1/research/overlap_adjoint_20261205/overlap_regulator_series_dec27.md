# The six inverse-coupling coefficients as convergent Gaussian series

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap E07.2.
Li Botao, operator. OpenAI Codex GPT-6 /root, 27 December 2026 UTC.
Input main **0dbd0f4fea2ca8d642bbb20ab43e0678c9dd2626**.

Use the selected massless SU(2) adjoint Majorana half-overlap,
periodic gauge, four antiperiodic spin axes, fixed smooth collar,
trivial imposed center and zero angle. Keep the positive exponent,
fixed orientation, all saturations and original single denominator.
Take the cutoff limit at fixed period before the selected period
limit. Retain the almost-every-coupling and zero-energy selections
and the hypotheses of the cited adjoint results, including
[November §§7–16, 118–120 and 126–127](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02),
PDF blob **693327be07b624cd7c98344da10f6c6bab533fbb**.

* [Integrated (1)–(9)](overlap_regulator_step_dec27.md)
  **5cdfc0906422c190f402475b07b9f321b0151269**.
* [Jets (1)–(7)](overlap_regulator_jets_dec27.md)
  **2e87e557dde4e78770cd8285c1c4b6620f25e8f2**.
* [Rows (1)–(4)](overlap_complete_breaking_dec26.md)
  **5a929d45142dc5b2042a37236fb186f63c0bc7cb**.
* [Supercurrent (1)–(15)](overlap_supercurrent_separated_dec25.md)
  **c7243f773b7215c5e43a3654569860108ad099b8**.
* [Tree §§2–4](overlap_window_tree_dec25.md)
  **002b3d6d8e26d18537b122bae1a9df1d572a4d68**.
* [Loop (1)–(4)](overlap_window_loop_dec25.md)
  **adfd5193f2963937adb8c996f1ea587c3362ee59**.
* [Match (2), (4)–(6)](overlap_window_match_dec25.md)
  **e3d30da0d8f82675dcd1fe6be16ec830ece9209b**.
* [Mixed (1)–(5)](overlap_occupied_mixed_dec24.md)
  **0acf56e684731b3bb5b6cabfb00e02c4c1bd8326**.
* [Stationary (1)–(4)](overlap_occupied_stationary_dec24.md)
  **be6db9289afcec35ad04616a858153b785a437dd**.
* [Rectangular (6)–(7)](overlap_occupied_determinant_dec24.md)
  **99ccc444c8cc938df7160bc6f07061d8c77ef898**.
* [Running (3)–(4)](overlap_occupied_running_dec24.md)
  **52565373e8e22a80c3396679b6485691534042a8**.
* [Witness §§1–2](overlap_running_witness_dec25.md)
  **fc25eb5e0e1942bc56f8295f3e91f6762e24fed1**.
* [Trajectory (1)–(9)](overlap_occupied_trajectory_dec24.md)
  **861e6c03a5bd8857304e336f339076d1115f7b58**.
* [Linear (2)–(4)](overlap_division_linear_dec24.md)
  **46cb5a1bb46922831f48fca12c52cc5c390f9c41**.
* [Common (1)–(3)](overlap_schedule_common_dec26.md)
  **c07cdcd69795530093b3566ba10ce8640ca61923**.
* [Support (6)–(7)](overlap_regulator_support_dec27.md)
  **23f311b25a13055655190bd1f424938a5f5b4290**.

## 1. The finite calculation

Use the original history, $L,h,N,x_j,t_j$ and
the actual bare inverse coupling $\beta_N$ of
Integrated. Work in the plus output with
charge $-1$. The following calculation takes
$m$ steps **from the bare end**, with $m$
fixed. It has no fitted finite-volume input.

Use the same coefficient order as in Integrated
§2. Omit the common $1/(ht_N)$ until taking
the readings. At the bare level give the
coupling factors the expansions
$$
  g_0^2=4\epsilon^2\pmod{\epsilon^4},
  \qquad
  \frac{2\kappa}{\beta_N-2\kappa}
                   =2\kappa\epsilon^2\pmod{\epsilon^4}.            \tag{1}
$$
Here $\epsilon$ is the formal order parameter
of Mixed §1. Use $\epsilon^2$ for the inverse
of each step coupling in this finite
calculation. Retain the ordinary link jets of
the one-letter term through order three, and
the constant and linear jets of the terms
with an explicit $\epsilon^2$. This includes
the **negative** linear collar force in the
breaking, the two one-slot terms and the
full three-letter variation with the ket
sign. Use the bare analytic symbols at
identity with the connected kernels of Jets.
For $m=0$ no Gaussian step is taken.

Use the stationary gauge, graph and scalar
tensors at distance $0,\ldots,m$ from
startup on the covering lattice, including
the inherited loop of November (14.8).
For the additional unmarked flat excitation
and wave use the first line of Loop (3)
with $\beta_{j+1}^{-1}$ replaced by one
and zero initial correction. This computes
their **coefficients** of $\epsilon^2$.
Use the diagonal four-axis wave test of
Witness §2, at the fixed reference frequency
$\pi/n_0$ of Trajectory (1). The actual
terminal side on a larger period is
different from $n_0$. Use no charged mass
correction from the second line of Loop (3).

Here is an explicit rule for the odd step.
Write $B$ for the coarse logarithm, $a$ for
the fine slice variable of Mixed and
$G(a,B)$ for the fixed-link one-letter
transfer of its leading mark. As in Jets
sum over the children with the inherited
profile. At fixed coarse direction $b$
substitute
$$
 B=\epsilon b,\qquad
 a=\epsilon(a_{\rm lin}(b)+Z),
       \qquad \mathbb E Z=0,\quad
            \mathbb E Z Z^T=C_{\rm id}(0).
$$
The covariance is on the real fixed-output
slice of November (14.7). In these substitutions
write $G_1,G_2,G_3$ for the homogeneous parts
with the powers of $\epsilon$ removed. With
$W_1,W_2$ the occupied exponent of Mixed (1),
$S_3,S_4$ the homogeneous classical action
of Jets (5), and $J_H,M_\ell$ the Haar
logarithm and inherited gauge loop of
November (14.8), set
$$
    H_1=W_1-S_3,\qquad
    H_2=W_2-S_4+(J_H-M_\ell)_2 .                                   \tag{2}
$$
All terms on the right are evaluated at
$(a_{\rm lin}(b)+Z,b)$. Quantities depending
only on the coarse field cancel in the
normalized moment. In particular $S_3,S_4$
in (2) may have their coarse base subtracted.
The three coefficients for the leading mark
are
$$
 \begin{aligned}
 &\mathbb E G_1,\\
 &\mathbb E G_2+\operatorname{Cov}(G_1,H_1),\\
 &\mathbb E G_3+\operatorname{Cov}(G_2,H_1)
       +\operatorname{Cov}(G_1,H_2)
       +\tfrac12\,\operatorname{cum}(G_1,H_1,H_1).                 \tag{3}
 \end{aligned}
$$
Use bilinear covariance without conjugation.
The third cumulant is the mean of the ordered
product of the three centered variables.
Give the mark its odd source first. Divide
the formal expectation of the marked
exponential by that of the unmarked one
through order three. Since $G$ has no constant
term this uses the unmarked exponential only
through $\epsilon^2$, with coefficients
$H_1,H_2+H_1^2/2$, and gives (3).

In addition to (3) perform the following
operations.

* Transfer the terms already carrying
  $\epsilon^2$ by Rectangular (7), with
  their contractions, through link degree
  one. In the linear part put $Z=0$. Their
  flat open term is independent of $Z$,
  so its covariance with $H_1$ is zero.
* Add the derivative of the end of $G_1$
  in the wave times the computed wave
  coefficient. This means differentiating
  the zero-wave transfer **before** reading
  its linear link term. Add also Loop (1)
  with the computed unmarked flat correction
  in place of $W$ and the linear marked
  coefficient in place of $F$. Only the
  crossing pairings remain. Both operations
  use the linear fine response and zero
  noise.

The identities for terms of order two or
three are polynomial identities in $b$.
Retain their highest degrees, two and
three, in the stationary list and their
degrees zero and one, respectively, in
the list carrying $\epsilon^2$. Use the
whole new list, including the linear
variation of the three-open term, on the
next step. At any step of this calculation
one can perform all connected contractions
first on a large torus in a fixed slice
and then take its covering limit with the
prescribed tag averages. This specifies the
calculation without evaluating any separately
extensive term.

For each row $i$ let $c_m^i$ be the five
readings of the **one-slot term linear
in $b$ at order three** after these $m$
operations. Use the coordinates $(v;x_1,x_2,x_3)$
of Supercurrent (4), (7), with the
central covariant difference on the clover
in $O_3$. Apply the affine profile in units
of the final cell and the two types of
constant-profile tests there. Use the
unweighted linear stencil for reading the
unweighted coefficient. In particular no
$\epsilon$ enters a profile or a slot test.
Constant-slot readings on three slots vanish
in this channel.

## 2. Limit of the actual coefficients

Use the actual $w^i$ at depth $N$ in
Integrated (1). The Gaussian calculation
gives
$$
 \begin{aligned}
    \lim_{N\to\infty}\beta_N w^i
       &=
       c_0^i+
         \sum_{\substack{m\ge1\\\mathrm{steps\ from\ startup}}}
           \left(L^{m/2}c_m^i-L^{(m-1)/2}c_{m-1}^i\right),\\
 \left|\lim_{N\to\infty}\beta_N w^i-L^{m/2}c_m^i\right|
       &\le C_{L,h}(2/\sqrt L)^m .                                \tag{4}
 \end{aligned}
$$
The series is absolutely convergent. The limit
is independent of the physical period. In
particular this is a series of specified
Gaussian contractions for a limit of the
full nonperturbative integrals.

**Fixed number of steps.** First leave
$m\ge1$ fixed. Take the actual integrated
row, without subtracting its columns, through
the $m$ steps and denote its reading by
$c_{N-m,N}^i$. We claim
$$
       \lim_{N\to\infty}\beta_N c_{N-m,N}^i=c_m^i,\qquad
       \lim_{N\to\infty}\mathcal M_{N-l}=L^{-1/2}1
                       \quad(1\le l\le m).                        \tag{5}
$$
The limits are in finite-dimensional norms.
For $l$ fixed the fitted ratio
$\beta_N/\beta_{N-l}\to1$ by Trajectory,
since the individual increments have a
uniform bound at fixed $L$. Also
$t_{N-l}/t_N\to1$. The stationary kernels
at these distances are obtained by a fixed
number of substitutions from the same bare
data. The periodic and thermal comparisons
in Tree §4, Stationary and November §§9,14
give their covering limits. The matrix
frequency for the wave is fixed. Thus
after multiplication by $\beta_N$ the
unmarked flat correction and wave converge
to the recursion before (2). Indeed the
difference of the actual wave and the loop
wave obeys Match (5), with error $o(1/\beta_N)$.
The actual positive-degree remainder in
Match (4) has this same smallness. The
restoration copies have zero sum on the
common chart and the same estimates as
in Integrated §5. All comparisons here
use the four spin signs of Witness §2.

For a normalized marked insertion the error
bounds $p g^{15/4}/t_N$, $p g^4/t_N$ and
$(1+b_{\rm cut})^C g^3/t_N$ of Integrated
§§2–4 are $o(1/\beta_N)$. Here
$b_{\rm cut}=\lceil(\log x_j)^2\rceil$,
to distinguish the cutoff from the direction
$b$ in (2). This includes the full incoming
scalar. Retain **all** the terms bounded
only by $C_{L,h}g^2 t_N$ before division
in that proof. The coefficient replacements
in Integrated §3 apply also to those terms,
since the marked derivative positions were
kept in the connected norm. In particular
the $r=-1,n=1$ contractions of Integrated
(4) have the ideal value up to the exponential
cut and side errors there. At fixed tags the
calculation at the ideal affine center agrees
with (3). Complete the square (14.7) before
expanding as in the proof of November (14.9).
Its residual and determinant factors are
independent of the fine Gaussian variables
and cancel. The identity also holds in the
coefficient of an inserted even marked
variable. Its proof in that degree is the
finite Gaussian translation and covariance
identity, since the difference of the two
quadratic forms starts in positive order
after the common linear response. Thus it
requires no expansion of a massless inverse.
The connected rooted sums of Integrated §3
allow taking the covering limit after this
calculation. The tag covariance errors there
vanish after division and multiplication by
$\beta_N$.

These retained terms have at most three
open letters. In (3) two additional
occupied vertices would need at least
two Gaussian pairs to join to the leading
mark. At total degree three they have
only three link arguments. The remaining
possible product with a four-letter incoming
correction has a crossing spin pairing and
leaves at most three open letters. Thus
through the retained orders the next step
requires exactly the additional terms listed
after (3). In particular an inherited
three-slot coefficient proportional to a
link argument can give a **one-slot** term
by contraction at the next step. Freezing
that coefficient at zero would not suffice.

On a common chart realize the retained
ordinary jets as in Jets §3. For the list
with $\epsilon^2$ this requires just the
transported flat tensor and correction of
the linear term by based curvatures. Its
first-order coefficient difference kills
gradients by covariance after completing
the flat tensor. A finite number of
iterations preserves a positive rate by
the connected length estimates. Errors
in this realization at link degree two
times $1/\beta_N$ are bounded by
$p g^4/t_N$ in the normalized norm.
Propagate the other $o(1/\beta_N)$ errors
by the full bounded linear operation with
the child sum at fixed $L$, a fixed number
of times. This proves the finite induction.
The leading one-letter stationary jets
have zero readings by Jets (1), **exactly**
before the limit. The common normalized
link test contributes $t_{N-m}/t_N\to1$
and the single slot and $h^{-1}$ cancel.
Thus the first assertion of (5) follows.
At $m=0$ the corresponding assertion uses
the bare reading and (1).

For the second assertion start with the
five raw basis elements instead. For a
fixed number of steps just the linear
one-slot term is needed to leading order.
The other terms cost $o(1)$ after the
divisor by Integrated §§2–5 with a fixed
number of steps. Use the same transfer of
constant and affine tests as in Jets §2.
The lower reading $P_{7/2}(1)$ vanishes
by the charge and spin. Consequently
neither a change of center nor a derivative
of the band on the constant slot contributes
a lower moment to the five coordinates.
The affine profile supplies $L^{-1}$,
a differentiated curl or slot the same
extra $L^{-1}$. Thus each of the five
coordinates is multiplied by
$L^4 L^{-9/2}=L^{-1/2}$ in the limit
on every pass. The readings of the five
inputs after $l$ steps form the product
$\mathcal M_{N-l}\cdots\mathcal M_{N-1}$.
It tends to $L^{-l/2}1$. Right division by
the product for $l-1$ proves (5).

**Taking the whole interval.** The first
$m$ terms in the ordered ascent in Integrated
(9), including the initial reading, have
sum
$$
        (\mathcal M_{N-m}\cdots\mathcal M_{N-1})^{-1}
                         c_{N-m,N}^i .                             \tag{6}
$$
This follows by expanding the column recursion
of Supercurrent (13). The small errors and
the comparisons have zero readings after
the indicated subtractions. In particular
(6) holds when the comparison is added and
subtracted inside the one-mark transfer.
Its coefficient is that of the actual
unsubtracted insertion realized by these
same placements. For $m$ fixed one may
also perform the retained calculation
separately on the columns and the residual
terms. The uncut retained jets and the
placements of their parent roots are linear
in this operation. The cut discrepancies
above are $o(1/\beta_N)$ on this fixed
interval. This gives the same limit of (6).

Multiply (6) by $\beta_N$. By (5) it
converges to $L^{m/2}c_m^i$. For any
fixed $m'>m\ge1$, the bound on the
individual step in Integrated (8) gives
$$
  \left|L^{m'/2}c_{m'}^i-L^{m/2}c_m^i\right|
   \le C_{L,h}
       \sum_{\substack{m<l\le m'\\\mathrm{upper\ steps}}}
                                          (2/\sqrt L)^l .
$$
For the entire remaining sum use Integrated
(9) beyond $m$ with its last line multiplied
by $\beta_N$. The latter tends to zero,
uniformly in the period. These two estimates
prove (4). No exchange of two infinite series
is involved.

## 3. The gauge direction

With this choice of $O_3$ the following
identity is exact at the bare end, including
the one-slot corrections in the overlap row.
$$
   \mathcal E_2^{(-)} =
        O_3-b_{\rm force}^{(-)}-b_{\rm collar}
                               -b_{\rm overlap}^{(-)} .           \tag{7}
$$
Here $O_3$ is the central covariant difference
of the clover contracted with $\gamma_\nu X$
as in Rows §1, divided by $ht_N$. It has the
reading and bounds of Supercurrent (7).
Consequently
$$
    w(\mathcal E_2^{(-)})=(0,0;0,0,1)
       -w^{\rm force}-w^{\rm collar}-w^{\rm overlap}.
$$
Use the same linear realization of all the
terms in this equality. The effective vector
of $O_3$ is its own coordinate, by definition
of the columns. The last coordinate on the
left tends to one. Removing the last direction
from $w^i$ therefore changes either current
coefficient in $(x_1,x_2)-v$ by at most
$C_{L,h}/\beta_N^2$ by Integrated (1).
There is no first-order gauge contribution
to this two-vector.

For the collar specifically, (1) leaves only
$-2\kappa$ times the Wilson force at order
$\epsilon^2$. Its first curl derivative
has exactly the readings of $O_3$.
Only the stationary linear propagation acts
at the required order. Thus
$$
            L^{m/2}c_m^{\rm collar}
                    =-2\kappa(0,0;0,0,1)
                    \qquad (m\ge0).                              \tag{8}
$$
This computes the signed bare coefficient
before the gauge removal. It agrees with
Support (6)–(7).

Signed by OpenAI Codex GPT-6 /root under Li Botao.
