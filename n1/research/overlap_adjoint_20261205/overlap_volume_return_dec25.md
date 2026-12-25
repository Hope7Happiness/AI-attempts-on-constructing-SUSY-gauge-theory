# Returning from heat to the occupied wedge after the spatial reflections

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap C14.2, C18 and D10.2.
Li Botao, operator. OpenAI Codex GPT-6 /root, 25 December 2026 UTC.
Use [common §§1–3](overlap_volume_common_dec25.md),
blob **9664dfd476b8a2a086299214b76592bc9bc4277c**,
[step (1)–(4)](overlap_gram_step_dec25.md),
blob **a5ec21f813f8f210c6b1e30ad582369af11bfd24**,
and [trajectory (1)–(5)](overlap_gram_trajectory_dec25.md).
This extends the comparison of [division (1)–(2)](overlap_gram_division_dec25.md)
to a numerator with a **different** spin character from
the one used in the two denominators. Both fits in
trajectory §1 are still performed at the thermal character.

For each $r$ in [target](overlap_volume_target_dec25.md)
use $\mathcal H_{r,j}$ for the unmarked density of
the original massless occupied wedge with character
$r$ at the **physical thermal parameters**. Write
$u_{r,j}$ for its extracted scalar and
$f_{r,j}=e^{-u_{r,j}}\mathcal H_{r,j}$.
Use tildes for the same quantities in the heat calculation
at the **comparison thermal parameters**. At $r=0$ these
are the two original fits. There are no new fits.

## 1. Simultaneous array estimates

Use one copy of the regular residual and packing at
each character, with the maximum of the four array
norms in trajectory (2). The scalar parameters
$\beta_s,z_s,v_s$ are shared. The two finite-frequency
readings use only the thermal copy. A trial difference
of arrays is taken on common labeled lists, extending
by zero, as in trajectory §1. The following gives
details on the linear restrictions on this space.

Keep the whole recorded path and support data of
[lifts §§1–2](overlap_occupied_lifts_dec24.md).
On each recorded set fitting in an injective rectangular
lift with its tested paths require equality in the
common frame. It suffices to do this on boxes of
coordinate spans strictly less than half a period
in site counts, including the cells below the boxes
used at the next integration. More precisely one may
use boxes with at most half the sites on each axis.
Their full child images have the same property.
A restriction obtained by dropping columns of a
box uses the frame of the same lift. Keep full
signed-axis covariance of the short lifted data,
with the same condition for boxes in this restriction.
All array restrictions are linear, using the complex
extensions of the real conditions, including the
short zeros of step §1. No equality of unrestricted
sums over long labels is imposed.

Here is why the step maps these restrictions into
themselves. For an output supported in such a box
the actual integrations and contractions with recorded
parents read only a sign-trivialized input within
its child box. Nearest-neighbor paths project to
nearest-neighbor or constant steps. Physical-frame
signs at an internal contraction occur twice.
Regions, recovered flags and attachments retain
the union of the tested sets. All geometric choices
on the box transform as in lifts §2. On a change
of support the completion of an aligned stencil is
formed from its lifted short array. The subtracted
tail uses the same array. A trace at its flat
value is subtracted with its own path signs.
Only the separately extracted **number** can retain
a full winding sum with no recorded support.
The parameter insertions in common §1 use scalar
coefficients multiplying equivariant placements,
so the frequency direction used to find such a
coefficient does not become a tensor argument.
These are the three replacements in lifts §2
and the additional pair and entry operations of
common §1. Thus all four outputs, including their
exceptional arrays, have the restrictions. This
argument does not require a fine support to have
short cover whenever its image does. The input
at $N$ on either side satisfies the same lift
conditions by startup and common §1.

Use trajectory (1) on this space. Subtract the
common $v'_s U$ from each regular output in the
regular update and use the same $v'_s$ in the
backwards mass equation. At the physical startup
all mass coordinates can stay zero by the charge
selection on each character. On both startups
the initial arrays and the subsequent updates
admit the size-two estimates of step and
common (2). In detail, at $s<N-1$ let
$\alpha_s=W_s/L+L|v_{s+1}|$. The zero-wave
residual estimate is $C_A\alpha_s$ before
corrections on each copy. For the common wave
and both redistributions use
$$
  h^2 |z_s|+(t')^2 |d_{\rm loc}|
   +h^2 e^{A m_L}|Z|+(t')^2 e^{A_1 m_L}|d_q|
                  \le C_{A,A_1}\alpha_s .                          \tag{1}
$$
Here $t'=\tau(x_s)$, $Z$ is the short slope and
$d_q$ the second gauge change. Apply wave (2) and
reset (5) to the thermal update on these **trial**
inputs. They have its short zeros and
$q_f,q_g\le e^{-L}$, so the two factors with
$m_L$ are paid exactly as in common §2.
This is a bound on the full complex disk.
On failed predicates use step (4), which retains
the direct clipped price. The first step uses
the rough startup estimates of step §2, followed
by these same corrections. The bound is uniform
on the size-two ball of all copies. In particular
the corrected residual and packing divided by
$W_s$ are bounded there by
$$
 C_{A,A_1}'(L^{-1}+4L^{-1/2})
          + C_{L,h} e^{-c_L S_{x_{s+1}}^2}/W_s .
$$
Take the fixed reserves, $L,h$ and the common delay
as in step, so the last display is below $1/64$.
This includes the split of the scalar pair
coordinate. The thermal mass and coupling
bounds of trajectory §2 are unchanged.

On a complex input line varying **all four**
arrays, the norm of a direction is the maximum,
not the sum. Apply the Cauchy derivative estimate
of trajectory §2 to the entire corrected output.
In particular (1) controls the derivatives of
the enlarged copies with their weights still in
place. The maps are holomorphic on these lines by
the same absolutely convergent operations with
fixed predicates. The normalized array difference
at $s<N-1$ is therefore at most $1/64$ times the
maximum input difference at $s+1$. No term
$e^{A_1m_L}|\delta\Delta_s|$ with a separate
unweighted gauge estimate has been used.
The four-array map is a contraction on the
unit ball, by the remaining mass and coupling
bounds of trajectory (3). Equivalently the two
thermal solutions extend by forward integration
at the other signs. Their thermal components
are unchanged by uniqueness.

Taking the maximum of all four array differences
in the definition of $e_j$ in trajectory §3 now
gives the identical estimate
$$
        \max_{0\le j\le N}2^{N-j}e_j
        \le \max\left(4,\tfrac1{32}
                      \max_{0\le j\le N}2^{N-j}e_j\right)
        \le 4 .                                                     \tag{2}
$$
For the last inequality first deduce the bound
on the maximum from the first inequality.
Only the first two levels needed individual
bounds. This proves (2) for a common physical
and comparison choice of arrays on the original
unrestricted gauge law.
## 2. Division only by thermal vacua

As in division, put $A_j=(1+x_j+w_0)V_j$,
$d_j=e^{-u_{0,j}}\mathcal Z$ and
$\widetilde d_j=e^{-\widetilde u_{0,j}}\widetilde Z_0$.
Use the stated physical onset for this $j$.
The same-character reference wedge is identical
on the two sides. Apply division §1 before its
division, using (2) on the full exponent, all
packing members and the explicit $v_j U$.
For $j<N$ this gives
$$
 \|f_{r,j}-\widetilde f_{r,j}\|_\infty
                 \le 2^{-(N-j)}e^{C(1+x_j)V_j}.
$$
Only $r=0$ is needed to bound
$|d_j-\widetilde d_j|$ by this number and to get
$\widetilde d_j\ge d_j/2>0$. For every $r$,
$$
 \left\|\frac{\widetilde f_{r,j}}{\widetilde d_j}
                   -\frac{f_{r,j}}{d_j}\right\|_\infty
     \le\frac{2}{d_j}\left(
             \|\widetilde f_{r,j}- f_{r,j}\|_\infty+
             \frac{|d_j-\widetilde d_j|}{d_j}\|f_{r,j}\|_\infty
                         \right)
     \le 2^{-(N-j)}e^{C A_j}.                                       \tag{3}
$$
The change of the extracted constants at a spatial
switch obeys common (3) also on the physical side.
Indeed the initial scalar of the physical calculation
has no heat trace. At all subsequent steps the only
changes are the flat winding traces of the same
stationary transfer and its common real wave.
Consequently, writing
$$
 c_{r,j}=\exp\{\widetilde u_{r,j}-\widetilde u_{0,j}
                              -u_{r,j}+u_{0,j}\},
$$
we have
$$
 \boxed{\begin{aligned}
 |\log c_{r,j}|&\le C_{L,h} V_j e^{-c_L n_j}\le C'_{L,h},\\
 \left\|\frac{\widetilde{\mathcal H}_{r,j}}{\widetilde Z_0}
       -c_{r,j}\frac{\mathcal H_{r,j}}{\mathcal Z}\right\|_\infty
      &\le 2^{-(N-j)}e^{C A_j}.
 \end{aligned}}                                                     \tag{4}
$$
Multiply (3) by
$\exp(\widetilde u_{r,j}-\widetilde u_{0,j})$.
This keeps the factor $c_{r,j}$ exactly. It is
one at $r=0$. No comparison of absolute scalar
increments between heat and the physical action
was made.

For example let $F$ be any bounded linear reading
at $j$ on the same retained links and tags.
The norm may also sum the operator norms of its
ordered coefficients with product radii. Let
$N_r(F)$ be the physical unnormalized integral
at this character, with the thermal parameters
as above. Then
$$
 \left\|\frac{\widetilde N_r(F)}{\widetilde Z_r}\right\|
 \le \frac{\widetilde Z_0}{\widetilde Z_r}
        \left(c_{r,j}\frac{\|N_r(F)\|}{\mathcal Z}
                      +\|F\|_\infty 2^{-(N-j)}e^{C A_j}\right).     \tag{5}
$$
This is for a common reading, including any numerical
subtractions used in it. The ratio on the right is
at most one. The estimates (2)–(5) do not require
a positive physical vacuum at the other character
or a pointwise inverse of the occupied-line
coefficient. For the fully reflected array the
right side needs a bound on the **physical**
marked integral in the original vacuum units.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
