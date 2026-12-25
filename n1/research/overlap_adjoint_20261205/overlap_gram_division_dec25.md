# The normalized comparison for a whole coefficient density

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap B09, C18 and D07.2.
Li Botao, operator. OpenAI Codex GPT-6 /root, 25 December 2026 UTC.
Use [the trajectory (1)–(5)](overlap_gram_trajectory_dec25.md)
with the corrected tree margin at
**319bd014f576ce5bfe9dd5a43df6ef0558757ae5**,
[first boxes (1)](overlap_division_small_dec24.md),
blob **f96d956f87a57a263ab083e8f49b8460e0f8896c**,
and [the vacuum estimates (2)–(4)](overlap_division_target_dec24.md).
We compare to the original thermal integral on
the actual cutoff sequence used in
[the joint limit (2)](overlap_mixed_family_dec25.md).
The argument follows [November (125.8)–(125.9), pp. 1017–1019](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02).

## 1. Removing the vacuum constants

At an observing scale $j<N$ let $\mathcal H_j$ be
the ket density before the last bra pairing, with
respect to probability Haar on the links and
the reference tag law at $j$. Use
$f_j=e^{-u_j}\mathcal H_j$ with the actual total
constant removed there. Set $d_j=e^{-u_j}\mathcal Z$.
Tildes indicate the corresponding quantities for
the paired integral, using its **own** total constant.
Here $d_j$ labels an integral, distinct from both
the physical period $d$ and the shift bound in the
trajectory proof. The bra identity at every step gives
$$
      d_j=\int\langle\Omega_+,f_j\rangle,\qquad
      \widetilde d_j=\int\langle\Omega_+,\widetilde f_j\rangle .
$$
All scalar extractions are real on both fits,
so the second integral is nonnegative by plane (2).
The local reference on the two sides is the same.
In particular the stationary arrays, clipping rules,
full assigned branches, repairs and projected
columns on either argument are held fixed in the
comparison. The incoming coefficient of the
clipped gauge price can differ.

For $V_j=(n_0dL^j)^4$ there is a constant $C$
independent of $N,j,d$ such that
$$
 \begin{aligned}
  \max(\|f_j\|_\infty,\|\widetilde f_j\|_\infty)
          &\le e^{C(1+x_j)V_j},\\
      \|f_j-\widetilde f_j\|_\infty
          &\le 2^{-(N-j)}e^{C(1+x_j)V_j}.                         \tag{1}
 \end{aligned}
$$
The norm uses the exterior Hilbert norm at each
argument. For the first bound use first boxes §1.
The extra logarithmic stencil is in the same
coefficient norm and $W_j$ in step (1) is bounded.
For the second, an insertion of the difference
in the regular exponential costs at most
$C V_j W_j\,2^{-(N-j)}$ by trajectory (4).
An insertion in the disjoint family costs at
most this amount as well, by choosing the
distinguished member before bounding the
remaining sum by the full exponential. For
the clipped action, the sum of absolute unit
prices is bounded by $C V_j$ by the same
metric and row bounds as in first boxes.
The extra cost of its difference is at most
$C V_j r_j\,2^{-(N-j)}$. These estimates
include every exterior degree, on the actual
branch of each packing. Exponentiating the
remaining absolute costs proves (1).

On the selected sequence with the onsets of
vacuum (2), $d_j\ge e^{-[w_0+C(1+\log x_j)]V_j}$
by vacuum (3). Use its own $w_0$ at any other
fixed retained period. Write
$$
                A_j=(1+x_j+w_0)V_j.
$$
If $2^{-(N-j)} e^{C' A_j}\le 1/2$ with a
sufficiently large fixed $C'$, (1) gives
$|\widetilde d_j-d_j|\le d_j/2$, so in particular
$\widetilde N(1)>0$. Direct subtraction gives
$$
 \boxed{\displaystyle
 \left\|\frac{\mathcal H_j}{\mathcal Z}-
      \frac{\widetilde{\mathcal H}_j}{\widetilde N(1)}\right\|_\infty
   \le \frac{2}{d_j}\|f_j-\widetilde f_j\|_\infty
            \left(1+\frac{\|f_j\|_\infty}{d_j}\right)
   \le 2^{-(N-j)} e^{C'' A_j}.}                                    \tag{2}
$$
Each normalized density separately is bounded
by $e^{C'' A_j}$. Only the **integrated** vacuum
appears in the division. This uses the full
kinetic and gauge trajectory and the original
unsquared vacuum, including on configurations
whose empty coefficient is zero.

## 2. Subsequent histories and contacts

Retain the whole gauge and tag history from $j$
through level zero. Include all intermediate tree
and predictor draws used by the substitution.
At fixed finer links and choices the two laws of
one further step differ only through the real
bond inverse coupling. For the density (3) in
[mixed density §2](overlap_mixed_density_dec25.md),
blob **d9614d156fe8705e2ec60d5159c7d216ebeb1789**,
the derivative of its logarithm for a single
bond is
$$
           -\kappa\{s(U_bQ_b^{-1})-\mathbb E_{\beta\kappa}s\}.
$$
Here $\kappa$ is the noise stiffness. The price
is in $[0,2]$. Thus the variation of the step
from $l+1$ to $l$ is bounded by
$8\kappa V_l |\widetilde\beta_{l+1}-\beta_{l+1}|$.
Zero-probability choices are common to the two
laws. Telescoping the probability kernels costs
at most $C V_j r_j\,2^{-(N-j)}$ by trajectory
(4) and the geometric volume sum. This is
uniform in the held level-$j$ arguments.

Use $B_{l,j}$ of [variation §3](overlap_division_variation_dec24.md),
blob **f6e9d24b8419e44b639dad8bb11cff2326f6cebb**,
for the whole row substitution at the same
draws. Both fits have a common strict norm
bound $\rho<1$ on each step by step (3) and
$\|S_s\|\le L^{-1/2}$. The two columns at a
single step differ by the real wave multiplier.
Thus
$$
 \|B_{l,j}-\widetilde B_{l,j}\|
        \le C \rho^{j-l}
             \sum_{\substack{l\le s<j\\\mathrm{levels}}}
                        |z_s-\widetilde z_s|
        \le C'\rho^{j-l}2^{-(N-j)} .                               \tag{3}
$$
Use a fixed finite list of centered tags at arbitrary
observing levels $l\le j$ with bounded Borel rows
depending jointly on this history, and any bounded
Borel scalar. More generally a tag may be a sum
over these levels with the square norm bound of
variation §3. Evaluate all the rows on the level-$j$
ket. For a word of degree $k$ the norm of the
alternating evaluation is at most the product of
the $k$ row norms by the Gram determinant.
Telescoping in these rows and using (3) costs
$C_k 2^{-(N-j)}$ for unit input rows. No continuity
in the gauge variables is required. The variation
bound from the preceding paragraph and (2) give
the bound
$$
                      C_k 2^{-(N-j)} e^{C A_j}                     \tag{4}
$$
on the difference of normalized readings, with
the product of input norms restored by homogeneity.
Any two local groups on a single half use the same
draws on their intersection.

For auxiliary tags representing **raw** $B_l\lambda$
the original centered-coordinate correction has
both endpoints on the original column, as in
[mixed raw (1)–(2)](overlap_mixed_raw_dec25.md),
blob **1472d13a89cda7dab7835c9006bd6b5e504d0ebb**.
On a physical history its kernel at level $j$
is $B_j C^{-1} B_j^T$, hence its norm is at most
$\rho^{2(N-j)}$ by variation §3. In a fixed-degree
coefficient every correction has at least one
such factor. Its physical variation is bounded
by $C_k\rho^{2(N-j)}e^{C A_j}$ using variation (4)
**before** integrating the finer links. We only use
this estimate for the physical integral. On the
comparison side use the centered word. This proves
the same comparison with the additional displayed
cost and includes all cross contacts. It does not
remove the contacts of independent elementary
equation or noise tags.

## 3. An observation whose level grows

At $j<N$ one can in addition take the **physical**
coefficient arrays of the inserted currents and
pairs of [birth §§1,3](overlap_division_birth_dec25.md),
blob **170603305e81144c98941902622042c53fb9ad61**,
at that birth. Use these **same functions** on the
comparison ket. This includes its physical matrices
of inverse responses, the two-label preimages,
the indicators, all local scalar coefficients and
their sign conventions. No comparison of two
inverse-response products is necessary. Indeed
these insertions are on the left of the unmarked
ket at $j$. Their absolute operator bound is
$e^{C V_j}$ at the physical radii by birth (2),
also for the polynomial before the last bra,
by its proof with individual operator norms.
The row and probability differences used in (4)
then cost at most the same bound times $e^{C V_j}$.
For prescribed raw contacts on the remaining tags
use the **summed absolute operator** estimate
of birth §3 on the other letters. A partial
pairing with a fixed number of remaining tags
distinguishes at most that many linear factors
in its exponent, or twice that many letters
of pair factors. Their total cost is bounded by
a fixed polynomial in $1+V_j$ times $e^{C V_j}$
by the site bounds there. Every restored physical
pair has the two finer columns and the same
$\rho^{2(N-j)}$ gain. Equivalently use mixed raw
(2) at the indicated joint birth. At fixed label
degree one can take all these bounds by coefficient
extraction at the physical radii. The use of
$X$ throughout the insertion on the comparison
side avoids creating any new coarse contact.

In particular (2)–(4) tend to zero whenever
$N-j\to\infty$ and $A_j/(N-j)\to0$, increasing
the physical onset as in vacuum §3. This covers
fixed $j,d$, the joint birth
$j=\lfloor(\log_L\log x_N)/8\rfloor$ at fixed $d$,
and even $j\le\lfloor(\log_L N)/8\rfloor$
at fixed $d$: then $V_j\le V_0\sqrt N$ and
$x_j\le x+C_L\log N$. Any fixed number of factors
$a_l^{-3/2}$ for $l\le j$ fits these estimates.
Along the selected growing periods choose $N$
past all the physical onsets and large enough
for this same condition. The estimates compare
densities uniformly even on that diagonal. They
are **not** a volume-independent bound on their
absolute size.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
