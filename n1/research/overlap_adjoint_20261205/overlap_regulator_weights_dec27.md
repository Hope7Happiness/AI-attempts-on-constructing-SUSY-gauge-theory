# Separate limits of the six trace weights in the physical Ward identity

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

* [Series (1)–(8)](overlap_regulator_series_dec27.md)
  **846a39c71e69c3248e3d7b912c5f57b4b6e2c7f9**.
* [Integrated (1)–(9)](overlap_regulator_step_dec27.md)
  **5cdfc0906422c190f402475b07b9f321b0151269**.
* [Jets (1)–(7)](overlap_regulator_jets_dec27.md)
  **2e87e557dde4e78770cd8285c1c4b6620f25e8f2**.
* [Supercurrent (4)–(15)](overlap_supercurrent_separated_dec25.md)
  **c7243f773b7215c5e43a3654569860108ad099b8**.
* [Rows (1)–(4)](overlap_complete_breaking_dec26.md)
  **5a929d45142dc5b2042a37236fb186f63c0bc7cb**.
* [Common (1)–(4)](overlap_schedule_common_dec26.md)
  **c07cdcd69795530093b3566ba10ce8640ca61923**.
* [Breaking (1)–(17)](overlap_schedule_breaking_dec26.md)
  **0992360b2935d173f30409d694a615f25f76e188**.
* [Parts (1)–(11)](overlap_schedule_regulator_parts_dec27.md)
  **c842152274a6436ce4f478aa7aa5ff5cf396eec9**.
* [Matching (1)–(7)](overlap_current_comparison_matching_dec26.md)
  **9c23f465cfcad44dbf2c060a7dcee0ae5415b5a1**.
* [Line (1)–(8)](overlap_physical_current_line_dec26.md)
  **033ce6d20691f5d7dcf0cb69eda3142b63755f15**.
* [Matrix (1)–(7)](overlap_original_current_matrix_dec27.md)
  **acf29996bf35b5d5b40bd7b2b3ae0c87598527e7**.
* [Trace (1)–(6)](overlap_regulator_trace_dec27.md)
  **ddbd7eeca8e73e6c5bfd441a3d6dbb4200ff4f2b**.
* [Support (1)–(7)](overlap_regulator_support_dec27.md)
  **23f311b25a13055655190bd1f424938a5f5b4290**.
* [Output (1)–(5)](overlap_variation_output_dec27.md)
  **797288575d8246151fb0da4e30a300594f51e840**.
* [Limits (1)–(8)](overlap_schedule_limits_dec26.md)
  **6cb1cb6755310124994ad9b99596bf95b2c66336**.
* [Joint (1)–(4)](overlap_joint_schedule_limits_dec26.md)
  **61cffc261002b5877ff8a6035100c614e8fbff8b**.
* [Graph (1)–(5)](overlap_variation_graph_dec27.md)
  **ae47b6bfaefde288240025c3576c762f8f9ab318**.
* [Incidence (1)–(4)](overlap_variation_incidence_dec27.md)
  **02ede945f88b2757c5fedf9d1f0454448adda994**.

## 1. The coefficients

Use the six parts of Rows §1 in their
displayed order. Use a superscript $1$ on
an integration parameter for the original
fixed ratio $L=L_1$ and $2$ for the increasing
schedule of Common. Leave off the superscript
on the **physical** coefficients of Parts.
Thus $N=N_2$, $a_N=a_{N_1}^1$ and $\beta_N$
is the common *top* inverse coupling. The
two sets of weights are removed on passing
to the same microscopic test. Use the
hypotheses of Integrated, in particular the
sufficiently large fixed ratio in Jets (1)
and Integrated (9). No second bare action
is fit in this comparison.

For $i=1,\ldots,6$ use the five-vector
$w^i$ in the original integration. Let
$\xi_i$ be the following number calculated
from the $c_m^i$ of Series §1.
$$
  \xi_i=\lim_{m\to\infty} L^{m/2}
                  \left((c_m^i)_{x_2}-(c_m^i)_{v_2}\right)
        =\lim_{N_1\to\infty}\beta_N(w^i_{x_2}-w^i_{v_2}).           \tag{1}
$$
Here $x_2$ tests the central divergence of
$T$ and $v_2$ tests $T$ on the **positive**
profile derivative in Supercurrent (4).
By Series (4), the tail after $m$ Gaussian
steps is bounded by $C_{L,h}(2/\sqrt L)^m$.
The $\xi_i$ use no interacting long-distance
matrix element.

**Theorem.** For plus output and charge
$-1$ the coefficients in Parts (2), (8)
obey, at every sufficiently large selected
period,
$$
 \begin{aligned}
       \lim_{N\to\infty}\beta_N\kappa^i_{N,2}&=\xi_i,\\
       \lim_{N\to\infty}\beta_N\frac{\hat u_2}{k_1}
                &=\sum_{\substack{j=1,\ldots,6\\\mathrm{breaking\ parts}}}
                                                               \xi_j,\\
       \boxed{\displaystyle
       \lim_{N\to\infty}\ell_N^i=\ell^i
            =\frac{\xi_i}{\displaystyle
               \sum_{\substack{j=1,\ldots,6\\\mathrm{breaking\ parts}}}
                                                          \xi_j}.}
 \end{aligned}                                                     \tag{2}
$$
The denominator is independent of the period
and nonzero. Under the marked hypotheses for
the magnitude in Trace (1) its modulus is
$3/(2\pi^2)$. Reflection uses the conjugate
formula with the opposite spin and charge.
In particular
$$
    \ell^{\rm collar}=0,\qquad
    \sum_{\substack{i\ne\mathrm{collar}\\\mathrm{breaking\ parts}}}
             \ell^i=1,\qquad
    \max_{i\ne\mathrm{collar}}|\ell^i|\ge \tfrac15 .                 \tag{3}
$$
There is no positivity assertion on the
individual weights. Formula (1) is an
absolutely convergent series by differences.
It need not be evaluated numerically.

## 2. Comparison in a single physical matrix element

Write $J_N$ for the conserved combination
at finite cutoff and $Z_N=k_1/(a_N\Lambda_N)$
as in Trace §1. Use the two projections
$J_N^\sharp,J_N^\flat$ of Matrix (1).
In the plus output these project the
$S,T'$ directions respectively, where
$T'=T+S/2$. Choose a smooth profile $f$
and a separated single field $W$ of
weight $7/2$ such that
$$
   \lim_d\lim_N\omega_{d,N}
           \big(J_N^\flat(\partial f)W\big)\ne0 .                   \tag{4}
$$
The notation on the left contracts the
vector index with the derivative by the
Euclidean metric. Such a choice exists
by Line §§1–2. In fact its separated
two-point tests have as joint kernel
only the conserved currents. By Parts,
Theorem 3(a), $J^\flat$ is nonzero and
is not conserved. The second field may
be a fixed linear combination of the
twenty-four fields of Matching. Take the
component of the required opposite charge.

Fix a sufficiently large selected $d$.
On replacing $\partial$ by the physical
central difference $\partial^c$ the
difference of the tests in (4) tends to
zero. Thus
$$
  \left|\omega_{d,N}\big(J_N^\flat(\partial^c f)W\big)\right|
       \ge c>0,\qquad
  \left|\omega_{d,N}\big(J_N^\sharp(\partial^c f)W\big)\right|
       \le C                                                       \tag{5}
$$
beyond the successive thresholds. One can
use $c,C$ independent of $d$ there. The
spectator in the original integration is
the **same bare polynomial**, with the vector
obtained by $U_{d,N}^{-1}$ of Matching (2).
This vector stays bounded by Matching (6).
Only this lowest-weight matching is used.

Apply the elimination of Parts §2 to $w^i$
of the original integration. Denote the
resulting gauge coefficient and pair by
$e_N^{i,1},\kappa_N^{i,1}$. Series (7) gives
$$
 |e_N^{i,1}|+|\kappa_N^{i,1}|\le C_{L,h}/\beta_N,\qquad
      \lim_N\beta_N\kappa_{N,2}^{i,1}=\xi_i .                       \tag{6}
$$
Indeed subtract the last coordinate divided
by that of $w(\mathcal E_2^{(-)})$ times
this latter vector. The change in
$x_2-v_2$ is bounded by $C_{L,h}/\beta_N^2$.

We detail the error after converting this
equality back to common microscopic units.
Write $\mathcal D^1$ for the original
columns. The integrated difference from the
bare column $\mathcal D^1_{N_1}[w^i]$ is
bounded by $C_{L,h}L^{-(N_1-j)}$ at level
$j$ by Integrated §6. The same estimate
holds for the gauge equation by Series (7),
since $O_3$ is a column. Both bounds
include the sums over children. In the
microscopic rows and the field on a
positive profile derivative the common
conversion, including $Z_N$, is
$$
             Z_N\frac{h^1t^1_{N_1}}{h^2_Nt^2_N}.
$$
It is bounded by $C_\eta a_N^{-1/2-\eta}$
for any fixed $\eta>0$. Use Breaking (12),
$h^2_N\ge1$ and Common (1), (4) with
$t^i_j=(x^i_j)^{-1/2}
\exp((\log\log x^i_j)^2)$.
The two $x$ parameters differ by a fixed
constant when the spacings agree. Hence
the converted errors at $j$ are bounded by
$C_\eta a_N^{1/2-\eta}L^j$. Beside the
separated $W$ use the argument after
Supercurrent (17). A joint block must
span the fixed margin and has cover at
least $c L^{19j/20}$ at large $j$. This
pays $L^j$ and the fixed powers from
the other label. At bounded $j$ use the
density and vacuum estimates there. Thus
the expectation errors tend to zero.
The same applies if a local difference
on a current is moved onto the test with
the sign in Supercurrent (14). In that
move the difference of the two profile
derivatives costs $C_f a_N^2$ in each
required norm. By Matrix (1) and Trace (2)
the two physical current factors cost at
most $C$ and $C\beta_N$, respectively,
so that error tends to zero as well.

The old gauge insertion after conversion
equals the new gauge insertion exactly at
the microscopic level. Its expectation in
this test is exponentially small by the
two separated deletion identities in
Supercurrent, Lemma 3. Consequently both
choices
$\lambda=\kappa_N^{i,1}$ and
$\lambda=\kappa_N^i$ give the following
equality with the **same** left side.
$$
 \begin{aligned}
  &Z_N\omega_{d,N}\big(b_i^{(-)}(f) W\big)\\
  &=-\frac{k_1(\lambda_1-\lambda_2/2)}
                 {\hat u_1-\hat u_2/2}
            \omega_{d,N}\big(J_N^\sharp(\partial^c f)W\big)\\
  &\quad-\frac{k_1\lambda_2}{\hat u_2}
            \omega_{d,N}\big(J_N^\flat(\partial^c f)W\big)+o(1).
 \end{aligned}                                                     \tag{7}
$$
For the increasing prescription use Parts
(2), (5) and the exact Matrix (1). In
particular the error in (7) is absolute.
Neither projection on the right has
been replaced by its limit.

Subtract the two identities. The first
coefficients tend to zero by (6), Parts
(2) and Breaking (9). By (5) the second
coefficients have difference tending to
zero. Trace (2) gives
$$
     \beta_N|\kappa^i_{N,2}-\kappa_{N,2}^{i,1}|
       \le C\left|\frac{k_1}{\hat u_2}
              (\kappa^i_{N,2}-\kappa_{N,2}^{i,1})\right|
                  \longrightarrow0 .                             \tag{8}
$$
Now sum by Parts (3). The sum is exactly
$\hat u_2/k_1$ before multiplication by
$\beta_N$. The two-sided estimate of
Trace excludes zero, and the period
independence follows from (1). This
proves (2), including the magnitude by
Trace (1). Series (8) gives the first
equality of (3), and the others follow.
For example the limits cannot place all
five remaining coefficients strictly
inside the open disk of radius $1/5$.

## 3. Arbitrary physical contacts with the gauge variation retained

Use $\mathcal B_N$ for exactly the completed
operation of Support (1)–(2), with any
fixed list $I$ of physical fields and any
of its smooth joint tests. Keep the fixed
auxiliary observation and graph of that
note with their centered coefficients.
The following is a limit in total
variation at each sufficiently large fixed
selected period and each fixed observation
level. In the notation $e^i_N=e_N(b_i^{(-)})$
of Support,
$$
 \boxed{\displaystyle
 \lim_N\left\|
       \mathcal B_N(Z_N b_i)
       -e_N^i\mathcal B_N(Z_N\mathcal E_2)
       +\ell^i\mathcal B_N\big(J_N^\flat(\partial f)\big)
          \right\|_{\rm TV}=0 .}                                   \tag{9}
$$
The two raw labels in the first two terms
use the same $f$. The notation includes
the indicated profiles also for a joint
test. One may use the two charge-minus
parts in place of the two whole labels.

Indeed for charge minus use the completed
version of (7) in Support §1. Its error in
variation is bounded by $C_{s,d,I}a_N^{1/20}$
by Output (3)–(4). Both projected outputs
are bounded in the same norm by Matrix
and Joint. The remaining bound is therefore
$$
 C_{s,d,I}\left(
   a_N^{1/20}+|\kappa^i_{N,1}|+|\kappa^i_{N,2}|
                  +|\ell_N^i-\ell^i|+a_N^2\right).
$$
Use (2) and Parts (2). The limits on
product tests extend to joint tests by
the finite seminorm estimates of Limits
§4. The other charge in either insertion
costs at most $C_{s,d,I}(1+|e_N^i|)a_N^{1/20}$
by Support §3 and Breaking (16a).
The measured graph uses the same
expansion of the link derivative, including
the conditional draw, in both gauge terms
by Graph and Incidence (1)–(2). This
proves (9).

On separated tests the gauge term in (9)
vanishes in the limit. Thus each unmodified
part has limit $-\ell^i J^\flat(\partial f)$
there in the subsequent local period limit.
At coincidences (9) keeps the **exact**
coefficient $e_N^i$. Summing gives
$(q_N-1)\mathcal B_N(Z_N\mathcal E_2)$
by Parts (3). No replacement of this
variation by an independently bounded
operator follows from (8). In particular
(8) does not identify all five bare
coordinates of two histories. The force
in the construction is still the force
compared with the microscopic clover of
Rows. An independent identification with
continuum curvature requires an additional
argument.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
