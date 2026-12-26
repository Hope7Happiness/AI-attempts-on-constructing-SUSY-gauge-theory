# A common microscopic comparison of couplings at every fixed order

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap D03.2.2, D04.2, D07.2 and D10.2.
Li Botao, operator. OpenAI Codex GPT-6 /root, 26 December 2026 UTC.
Input main **fd3abe3c1c05acbd9baa419137589cbabfffe675**.

Use the [November manuscript](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02),
PDF blob **693327be07b624cd7c98344da10f6c6bab533fbb**.
Use the gauge kernels of §§8–9, the axial comparison of §§13 and 126
and the tree laws cited in vacuum §3. Keep the all-four-axis
antiperiodic microscopic theory of scheme §1.

* [Kernels §§1–5](overlap_order_kernels_dec26.md)
  **2defd13a61842e148cf526e84dd05a93ce149c19**.
* [Integration §§1–6](overlap_order_integration_dec26.md)
  **b02b1eb09ca4622023ba5ec0ac1bf3cbfb7130e9**.
* [Normalization §§1–4](overlap_order_normalization_dec26.md)
  **6b5b14e9c0e6589d5c0e25181db3a5b9460f3299**.
* [Marks §§1–6](overlap_order_marks_dec26.md)
  **8f15ec7cbb92f9f578b34d0b69d17cec24aed34b**.
* [Vacuum §§1–3](overlap_order_vacuum_dec26.md)
  **1ef67351493cd6eb3b4f2c9c4fcc570035972204**.
* [Limits §1](overlap_order_limits_dec26.md)
  **3d5c89f9b1486d69f80da15a82b4fbf4979b3406**.
* [Scheme §§1–3](overlap_scheme_change_dec25.md)
  **1daa6019ceb38486277facb8552e1b49c527b9f6**.
* [Witness §§1–6](overlap_running_witness_dec25.md)
  **fc25eb5e0e1942bc56f8295f3e91f6762e24fed1**.
* [Distances §§1–2, 4–6](overlap_short_distance_dec25.md)
  **d15ad761d9ce7ffdf0b246d21c0c47e56441c27b**.
* [Tree §§1–4](overlap_window_tree_dec25.md)
  **002b3d6d8e26d18537b122bae1a9df1d572a4d68**.
* [Loop §§1–4](overlap_window_loop_dec25.md)
  **adfd5193f2963937adb8c996f1ea587c3362ee59**.
* [Match §§1–5](overlap_window_match_dec25.md)
  **e3d30da0d8f82675dcd1fe6be16ec830ece9209b**.
* [Pole §§1–3](overlap_window_pole_dec25.md)
  **4aeccfbd196154aa6a6885ee2e334b5fca5e0674**.
* [Gauge §§1–3](overlap_window_gauge_dec25.md)
  **25bba83cdbfe256887b59afe61ea52c6561beb53**.
* [Step §§1–4](overlap_window_step_dec25.md)
  **9e55a3f76dc47e8cf526a6654bcbbbbf7bc9cd5c**.
* [Log §§1–2](overlap_window_log_dec25.md)
  **91fa49214216fbdc19f27a2f64f049a6bca1aa07**.
* [Charge §§1–3](overlap_charged_charge_dec25.md)
  **113d6f840526e4684b891dbfd6d36ed68a916771**.
* [Transport §§1–3](overlap_charged_transport_dec25.md)
  **78d58c4e625f6eebd70bb0d34e15bec3a3627bf3**.
* [Powers §§1–2](overlap_charged_powers_dec25.md)
  **0becea78f48aaa7516c8513f9be4e1d338b00cfa**.
* [Scalar §§1–2](overlap_charged_scalar_dec25.md)
  **3c4ac85e8fb875b02a9c89d58229b48954abe62f**.
* [Linear §§1–4](overlap_division_linear_dec24.md)
  **46cb5a1bb46922831f48fca12c52cc5c390f9c41**.
* [Inverse §§1–3](overlap_division_inverse_dec24.md)
  **f12ef0115a40495304f9fa842698258455c299b8**.
* [Insertions §2](overlap_division_insertions_dec24.md)
  **580320f6fd4bbbce6466c0472710532b7ed59b82**.
* [Tests §§1–3](overlap_division_tests_dec24.md)
  **91e6fc7d795a6984db065e1c4855a78dffcd575b**.
* [Bands §§1–3](overlap_occupied_bands_dec24.md)
  **f7332454fb005e30cec2a97a8cb97eaced2631b5**.
* [Trajectory §§1–2](overlap_occupied_trajectory_dec24.md)
  **861e6c03a5bd8857304e336f339076d1115f7b58**.
* [Hierarchy §§1–4](overlap_antiperiodic_hierarchy_dec25.md)
  **d952bce1348f10fc89a440d6ccea41c82a26e0b8**.

## 1. Statement

Fix the choices of limits §1. For comparisons include the
dimension-three pair and two separated marks, increasing the
finite reserves before choosing $L$ if necessary. Use the
lower-dimensional placement of marks §6 for these probes.
They are numerical tests of the unmarked trajectory and do
not determine the contact terms for the new fields. Denote
the bare Wilson coefficient by $\mathsf b=\beta_N$,
the side at level $j$ by $n_j$, the spacing by $a_j$,
and the unmarked couplings of scheme (1) by $\beta_j$.
Let the flow exist down to $s$, with $n_s$ an allowed
multiple of $n_0$. Use the parameters
$$
 x_j=x+j\ell,\qquad b_j=b(x_j),\qquad
 S_j=\exp((\log\log x_j)^2),\qquad p_j=C(1+b_j+S_j)^C
$$
of distances (1). As there the fixed polynomial may
increase a finite number of times. All constants in this
note are uniform in $x$ above a scheme threshold and in
the depth, terminal level and allowed sides. Constants
in the second assertion can also depend on the prescribed
upper multiple of $b_s$ and the two profiles.

**Proposition.** In every such scheme, with the two
one-step factors of witness Lemma 1, for $s\le i\le t\le N$
$$
 \left|\sum_{\substack{i\le j<t\\\mathrm{levels}}}
      \log\lambda_j-\log\frac{\beta_t}{\beta_i}\right|
  +\left|\sum_{\substack{i\le j<t\\\mathrm{levels}}}
      \log\lambda^{\rm a}_j\right|
       \le C\left(\frac1{n_i}+\frac{\log x_i}{S_i}\right).             \tag{1}
$$
For $N_0 b_s\le n_s\le N_1 b_s$ with $N_0$ sufficiently
large and $N_1\ge3N_0$ fixed, take
$$
  s+x_s(\log x_s)^{10}\le q\le N-3\log x_q,\qquad
  a_{q+1}\le\mathsf r a_N\le a_q .
$$
Then the **same** microscopic ratio of scheme (6)
satisfies
$$
 \left|\frac{\beta_q^2}{\mathsf b^2}\,
           \mathcal R_{n,\mathsf b}(\mathsf r)-1\right|
                     \le C S_q^{-1/2},\qquad n=n_N .                 \tag{2}
$$
In particular these estimates need no uniformity as the
order, smoothing powers, step size or stiffness increase.
They apply to an unfinished flow without a fit at level zero.

**The tests.** Keep the letters $X$, charge matrix $C$,
chirality $\gamma_5$ and $P_\pm=(1\pm\gamma_5)/2$
of witness (1). The two slots are contracted in adjoint
color. The bare insertions measured at a site are
$$
 \mathsf M_\pm=\tfrac12 X^T C P_\pm X,\qquad
 \mathsf A_\mu=\tfrac12 X^T C\gamma_\mu\gamma_5 X
                         \quad(0\le\mu\le3).
$$
Use their sums against $f_{\mathsf r},g_{\mathsf r}$
of scheme §3, with smooth nonnegative nonzero profiles
of disjoint compact support inside the unit ball.
The numerator uses $-4$ times the plus and minus product
in this order. The denominator uses the Euclidean trace
of the two axial insertions. The bare level of bands (1)
has width one, hence no dependence on $m$. A factor
$h^{-2}$ on each insertion from the array convention
cancels. The gauge field law, collar, overlap operator,
spin and the smearing in lattice sites are identical
when comparing two schemes at the same $n,\mathsf b$.

## 2. The two uniform insertions

Here are the changes needed to apply the pinned proofs
of witness §§1–5 with the new unmarked hierarchy.
All comparisons through order two below refer to
auxiliary Taylor tensors on that hierarchy. The
actual couplings, support indicators, stationary
history and wave are retained.

**Norms and placements.** For the comparison take only
the six regular derivatives and two position moments of
match §1. A test direction bounded by $t(1+d)^2$ at
distance $d$ from the anchor is admitted by the
$P$-direction bounds since $P\ge3$. The two-moment
exterior weight decreases, and $6\le R$. Forced values
are unchanged. For a shifted anchor use the appropriate
moment of the true distance on each path, as in
integration §§2–4. In the comparison errors requiring
two further smooth derivatives one has $8\le R+2$ for
the kernels. No derivative of a hard mask is used.
In particular the proof for a comparison in this
smaller norm does not feed a lower-regularity error back
into the unmarked estimate of normalization §4.
One keeps the latter entire. Each comparison is a
subtraction and addition on its actual supports,
with the unchanged negative correction on mask
differences as in match §§1–3. The principal bounds of
integration and marks hold also in the six-derivative,
two-moment norm by the same estimates with powers
$6,2$ there. In particular for two unmarked slots the
large-displacement estimate uses
$L(1+r/L)^2+L+r\le C L^{-1}(1+r)^2$ for $r>L$.
For small displacement the two flat zeros give the
two differences as before.

For the actual single column use the dimension-three
reading $P_3$ of inverse §1. The exact signed placements
are available by vacuum §3. On the axial space pair flips
distinguish the four components and proper permutations
make their diagonal entries equal. Antilinear reflection
makes the common scalar real. On the other two coordinates
charge modulo four and scalar §§1–2 give the real exchange
matrix of witness Lemma 1. To check its error, a change
of the integer carried on an unrestricted occurrence uses
the compulsory seed of charge §1. The real centered
convolution is spin independent, is covariant under the
same reflections and adds only transported open ends.
It makes no new integer change. With fixed $m$ the
path range bound of kernels §1 fits the guards after
delay. The unmarked wrong integer costs at most
$C e^{-c S_j^2}$ by charge §2 since the homogeneous
factor on at least four open slots is bounded by
$$
 C_A L^4\sup_{d\ge4}(C_A L^{-3/2})^d +p_j x_j^{-1/2}.
$$
Here $d$ counts open slots, and all nonprincipal gains
use integration §§4–6. The normalized marked wrong part
of transport §2 has multiplier at most $C_A/L$ after
removing its own reading, by marks §4 on the pair.
The cost of a new change, including one wrong unmarked
factor, is still $C e^{-c S_j^2}$ after decreasing $c$.
This gives the same bound on the off-diagonal of
$L^3 M_j$ by the recurrence from zero at $N$.
The actual eigenvalues of $L^3 M_j$ and the neutral
factor are between $3/4$ and $5/4$ by the constant
test and inverse (2). Thus upon dividing by the
eigenvalue $\lambda_j$ on the sum of the two charged
coordinates, the product from $i$ through $t-1$
differs from the identity by at most $C_B x_i^{-B}$
for each fixed $B>0$. Indeed one sums at most
$C_B x_j^{-B-1}$ per level, using the logarithms of
the two eigenvalues in their common basis. This proves
witness (2) for these choices.

**Tree and loop.** Write $h_L$ for the symbol of a
single centered box in step §2. Each of the two
external smearing factors has power $m$. At flat links
all nonprincipal aliases vanish on the constant test.
Each principal end is $L^{-3/2}$ on it. The reading is
preserved by $L^{-1}L^4(L^{-3/2})^2=1$. The pair
decomposition, including the opposite-type axial slots,
exhausts the flat color singlets in the indicated bands.
On zero reading subtract the product at the assigned
root. By the first difference estimate of kernels §2
the factor in the exponential norm of tree §2 is
$$
        C L^{-1}\sup_{r\ge0} r e^{-c(1-C/L)r},
$$
where $r$ is the length in that norm. The rate here
can be fixed before $L$. The two inherited curvature
coefficients have factors
$CL^{-1}L^4(L^{-3/2})^2 L^{-2k}=C L^{-2k}$ for
$k=1,2$ by the stationary curl row. Complete the
lower orders first, using covariance to kill gradients
on their difference as in tree §3. The derivative
sums of kernels §§3–4 bound all the forced terms
after decreasing the rate once per order, also for
paths belonging to the new column. For the torus
comparison discard winding paths with the exponential
weight and apply the same three contracting estimates
to the lifts in order, as in tree §4. The comparison
cost is $C_L e^{-c_L n_j}$.

For loop §4, summing at one fixed external slot gives
$CL^{5/2}(L^{-3/2})^3=CL^{-2}$ in the four-slot
unmarked equation. At a marked root it gives
$CL^{-1}L^4(L^{-3/2})^4=CL^{-3}$. In the two-slot
unmarked equation let $q_f=\pi/n_0$. Use the diagonal
wave of normalization §2. Its finite zero bounds the
remaining linear coefficient by $Cq_f$ times the
two-moment norm. Thus the multiplier is at most
$C(L^{-1}+L q_f)$. In the marked two-slot equation
the zero reading has factor $C/L$ even at a smaller
rate chosen after $L$. For $r\le L$ use
$Cr/(L(1+r)^2)$, and for $r>L$ use
$C(1+r/L)^2/(1+r)^2$. This avoids dependence of the
last multiplier on the decreased rate. The connected
pairing with an unmarked tensor uses a crossing
contraction and hence has no free sum over its center.
All four multipliers are below $1/2$ with the stated
choices. Solving successively, using the bounded
covariances at fixed $L$, gives the $C_L/x_j$ bound
of loop (4) on the corrections, wave and reading.

## 3. Comparison with the true tangent

**Open and closed terms.** Use $g=x_{j+1}^{-1/2}$ at
one step. The localizations $\widehat F,\widehat W,
\widehat V$ of match §1 use only the three tree jets
and the two flat correction tensors just bounded.
Cut their lengths at $\delta_L b_j$, keep every
difference with the original, and restore the two
wave zeros with both masked copies of normalization
§2. This costs $p_j e^{-c_L b_j}$ on tails and
$C_A e^{A m_L}(q_f+e^{-A m_L})\le C'_A$ as a
multiplier on the wave restoration, where
$m_L=\lceil L^{1/3}\rceil$ and $A$ is the fixed
output cover exponent. The changes of the short
pair reading use the bare matching pair. With
$L,h$ fixed take the delay so all guards for the
$m$-fold paths fit.

On a common smooth domain keep the order-zero
open pair with its output transports, independent
of the fluctuation. Its connected term with
another entry vanishes by factoring the common
insertion in the exponential, as in match §2.
The remaining open occurrence starts in order
one in the local axial frame. The terms through
degree two are its first two stationary jets, the
conditional second moment and its covariances with
first variations, and the linear wave term. The
conditional linear mean in curvature is independent
of the forest by the root-fixing change of variables
of kernels §4. Thus over the tags one can subtract
this common value first. The errors in replacing
the finite kernels by the full ones cost
$p_j(e^{-c_L b_j}+e^{-c_L n_j})$ by the exponential
rows. All powered paths have finite differentiated
moments, including the derivatives of the frame.
The bound on the rest is $p_jg^3$ by the count of
match §2 with integration §§5–6. Explicitly, logarithms
on the smooth lists and their normalized derivatives
cost $p_j g$, a wave or flat correction $p_j g^2$,
and discarded degree at least three has at least
three such powers after the flat-pair cancellation.
For the flagged and profile differences use the
temporary radius $g^4$ on the one marked label
before the connected bounds. Undo it once after
the exponential gain. This also covers an order-zero
marked occurrence on the changed list. All statements
are on the summed increments of the exponent,
including the actual exceptional values.

For the axial pair a closed contraction must also
be allowed. At each short label separately write
its masked value with flat constant $c$ as
$$
          \chi f=c+\chi(f-c)-(1-\chi)c .
$$
The first term drops out of every connected
product with a second entry. The last uses the
same flag bound. The linear part of $f-c$ vanishes
since there is no invariant adjoint vector. Keep
the nonconstant closed scalar $\Sigma_j$ of witness
§4. On the scalar with no flat value marks §4
gives $C_A L^{-4}$ per child, including the linear
zero by color. With $L^4$ children and the factor
$L^{-1}$ the estimate after division is
$$
     \|\Sigma_j\|\le(C_A/L)\|\Sigma_{j+1}\|+p_j g^2,\qquad
     \Sigma_N=0,\qquad \|\Sigma_j\|\le p_j/x_j .
$$
A contribution of this part to slots needs a
connected partner containing slots. The flat
occupied logarithm is already extracted, so this
costs another $p_jg$. In loop (1) a disconnected
closed pair times the image of the other factor
cancels exactly. In the covariance calculation
the scalar cancels in the quotient, including
order two since the linear response is zero.

**Remainders.** Write $R_j$ for the positive-degree
unmarked difference after subtracting $\widehat W_j$.
Write $G_j$ for the remaining marked difference
of match (3) after additionally separating $\Sigma_j$
in the axial case. Use the actual $\pm q_f(1,1,1,1)$
wave and the constant reading separately on the
two differences. The original parameters still
satisfy the fits by the additive identities and
the uniqueness in normalization §§2–3. In particular
the wave test on the difference and its restored
short linear coefficient vanish, and $P_3G_j=0$.
Let $\zeta_j,\alpha_j$ be the wave and the reading
in loop (3), using the axial version when appropriate.
The normalized factor for this placement is
$\widetilde\lambda_j$. By match (5)–(7) one has
$$
 \begin{aligned}
 \|R_j\|+h^2|z_j-\zeta_j|
      &\le (C_A/L)\|R_{j+1}\|+p_j g^3,\\
 \|G_j\|+|\widetilde\lambda_j-1-\alpha_j|
      &\le (C_A/L)\|G_{j+1}\|+p_j\|R_{j+1}\|+p_j g^3 .             \tag{3}
 \end{aligned}
$$
Indeed a second occurrence with a remainder
has its extra hit by integration §4 and marks §3.
For the first principal difference use the two
restored zeros, and for the second use the
zero-reading estimate per child just as for
$\Sigma_j$. In the second line the wave difference
is bounded by the first. Division is allowed since
the right side and $|\alpha_j|$ are small by induction,
the signed placements leave the chosen component
invariant and the reading is real. As in match §4
the norm of the leading pair is at most $C_Ah^2$
and the reading uses the inverse weight $h^{-2}$.
Consequently the division multiplier precedes $L,h$.
Starting with zero differences at the bare level,
choose $C_A/L<1/2$ and use $p_jg^{1/4}\to0$. This gives
$$
 \|R_j\|\le x_j^{-11/8},\qquad \|G_j\|\le x_j^{-5/4},\qquad
 |\log\widetilde\lambda_j-\alpha_j|\le C x_{j+1}^{-5/4}.            \tag{4}
$$

**Endpoints.** The two placements still represent
the same uniform tangent on a neighborhood of flat
links, by match §5 and scalar (2). Test the two-slot
coefficient there on the two *smallest* opposite
diagonal antiperiodic modes at the current level,
$\pm\pi(1,1,1,1)/n_i$. On short lifts both readings
equal one in their normalized coordinates and the
replacement error is $C/n_i$ by the first moment.
The comparison column has long part bounded by
$C/x_i$ by (4) and loop (4). In the actual column
the norm $q_i$ outside the short regular terms of
up to two slots satisfies the recurrence of powers
§1 and witness Lemma 3,
$$
 q_i\le\tfrac12 q_{i+1}+p_i x_i^{-1/2}.
$$
Indeed the principal term on that part contracts,
the cut and mask errors have the gains above and
any extra vertex or wave costs at most $p_i x_i^{-1/2}$.
The bare flags have their original gain. Thus
$q_i\le C p_i x_i^{-1/2}$ by taking the decreasing
majorant after delay. A closed scalar never enters
the reading. The two tested columns are within
$C(n_i^{-1}+p_i x_i^{-1/2})$ of one. Dividing
witness (13) at $i$ and $t$ shows that on either
component
$$
 \left|\sum_{\substack{i\le j<t\\\mathrm{levels}}}
        (\log\lambda_j-\log\widetilde\lambda_j)\right|
       \le C(n_i^{-1}+p_i x_i^{-1/2}).                              \tag{5}
$$
Here and in (3)–(4) use the superscript $\mathrm a$
throughout for the axial component.

## 4. The logarithms

Apply the two Gaussian eliminations of step §§1–4
on the cover, with the auxiliary period taken to
infinity before removing the cut. These auxiliary
meshes are independent of the physical spin mesh.
The real spin-blind column gives the same identity
(5) there at arbitrary $m$, by kernels §1.
The principal squared weight at output momentum
$p$ changes to
$$
                L^{-1}h_L(p/L)^{2m},\qquad h_L(0)=1 .
$$
The fine parameter is divided by $L$. Thus the
two parts of the pole test give precisely the
fine test at momentum $p/L$ in the limit. For
$p$ along axis zero keep the cut on coordinate
three fixed. A nonprincipal alias stays off the
pole. A variation of an external column, including
a root rotation, leaves at most one external
propagator, since the shifted inner momentum
stays off zero. Its test vanishes by pole (5)
and witness (9). The conditional fluctuation
term uses the same removal of the cut by step §4,
since the extra column derivatives are bounded
at fixed $m,L$ and the insertion derivative of
the inner inverse is bounded by $C|k|^{-2}$.
The covariance of the linearized gauge field
is still gauge (1), with the metric at zero
equal to one for the chosen $J$ by November §8.
The vertex at zero follows from the gauge
transformation of the stationary graph and its
linear pole, hence is unchanged by the larger
powers. Thus step (1) and witness (11) give
$$
 \alpha_j=P^{\rm loc}_{j+1}-P^{\rm loc}_j+
       \frac{u_j}{\beta_{j+1}},\qquad
 |P^{\rm loc}_j|\le C/x_j,\qquad
 u_j=\lim_{d\downarrow0}\{J_{j+1}(d)-J_j(Ld)\},                      \tag{6}
$$
and likewise for the axial component. Here
$J_j(d)$ denotes the cut response of gauge §1.
The local estimate uses the two remaining
external attachments in pole §3 with loop (4).

With $\omega=k/|k|$ on the unit sphere the
mass integrand of gauge §3 has angular coefficient
$4-2+4\omega_0^2$. Its mean is $3$. For the axial
insertion the extra factor $\gamma_5$ in witness
(8) passes through the second vertex with a minus
sign, giving the sum
$(2-4\omega_0^2)-2+4\omega_0^2=0$ before averaging.
The terms with one lesser singular power are
integrable. The discarded slab in each dyadic
shell of radius $r\ge d$ costs $Cd/r$, summable
uniformly. With $C_A=8$ now the adjoint Casimir
in the supplied metric, the logarithm has
coefficient $2\pi^2\,3 C_A/(2\pi)^4=3/\pi^2$.
Hence
$$
 |J_j(d)-(3/\pi^2)\log(1/d)|+|J^{\rm a}_j(d)|\le C_L .
$$
At fixed interval use cuts $L^{t-j}d$ at $j$
and telescope before taking $d$ to zero. Thus
partial sums of $u_j-(3/\pi^2)\log L$ and of
$u_j^{\rm a}$ are bounded independently of
the interval. For the increments
$\beta_{j+1}-\beta_j-(3/\pi^2)\log L$ the
bound on $[i,l]$ is
$C+C\sum_{i\le j\le l,\ \mathrm{levels}}S_j^{-1}$
by kernels §5 and normalization §4.
Differences of consecutive inverse couplings are
bounded by $C x_j^{-2}$. Summation by parts in
(6) as in log §§1–2 therefore gives error at most
$$
  C/x_i + C\sum_{\substack{j\ge i\\\mathrm{levels}}}
                (x_j S_j)^{-1}
       \le C/x_i + C\log x_i/(\ell S_i)
$$
in replacing the interval sum of $\alpha_j$
by $\log(\beta_t/\beta_i)$, and at most $C/x_i$
in replacing the axial sum by zero. Here the
logarithm has Taylor error $C x_j^{-2}$ per step
and the integral bound is witness (6) with
$v=\log\log x$. The sum of the errors in (4)
is at most $C x_i^{-1/4}$. Combining with (5)
proves (1).

## 5. The finite microscopic ratio

Put $\rho=\mathsf r a_N/a_q$. The profiles in
units of $a_q$ are $f(\cdot/\rho),g(\cdot/\rho)$,
up to a joint translation. They have bounded $C^5$
norms and a positive lower bound on support distance,
since $1/L\le\rho\le1$. Use the fields $O^{[q]}$
of distances (2) on the finite arrays, without
taking a limit. Up to the same bare normalization
on all slots, the raw vector $v$ then has
coordinates
$$
 L^{4(N-q)} M_q\cdots M_{N-1}v
   =
 L^{N-q}
 \begin{cases}
  \displaystyle\prod_{\substack{q\le j<N\\\mathrm{levels}}}\lambda_j
           \,(1+E)v,&\mathsf M_\pm,\quad \|E\|\le C x_q^{-2},\\
  \displaystyle\prod_{\substack{q\le j<N\\\mathrm{levels}}}\lambda^{\rm a}_j
           \,v,&\mathsf A_\mu .
 \end{cases}                                                        \tag{7}
$$
This follows from the one-label lift of inverse §3
and §2 above. In particular the charged inverse
is bounded after factoring out the common product.
There are no local product terms on these two
supports. The single-label scalars are retained.

**The separated calculation.** Use distances
Lemmas 1–4, with two pairs only. We detail the
uniformities needed in applying them.

1. For the scale above $q$ use the auxiliary
profile length $b_q a_q L^{-9(j-q)/10}$ in
distances Lemma 1. The one-label estimate follows
from inverse (2), the profile tests with this
length, and marks §6. In this dimension the
column itself is independent of the auxiliary
length. The two-label array has zero bare term
and at a nonzero root must reach both supports.
It has the cover gain
$\exp(-c L^{19(j-q)/20}/b_q)$ above
$q+K_0$ with $K_0\le C(1+\log\log x_q)$.
Indeed the cover lower bound follows from
$b_j\le C b_q(1+j-q)^2$. The rooted product
recursion uses marks (3) with a fixed two-label
list, with this gain by the spare cover.
At $j=q$ the total norm is at most $p_q$ since
the assigned root is a parent of one of the
labels. Below $q$ sum from a distinguished
occurrence first. There is no $L^4$ child factor
in the total norm. The linear bound is
$C_A L^{-3}\le L^{-29/10}/2$, and the quadratic
term contains the two one-label bounds. Thus all
terminal array and individual step scalar norms
for $s\le j<q$ are bounded by
$p_q L^{-29(q-j)/10}$, as in distances (6).

2. Fix $0<u<u_1<1$, $K=\lceil(\log x_q)^{u_1}\rceil$
and $t=q+2K$. For large delay,
$2K_0\le K\le\log x_q$, $q-K>s$ and $t<N$.
The first inequality on $q$ in §1 gives the
lower margin since $\log(x_s+\ell(q-s))$
grows sublinearly in $q-s$ uniformly on that
range. Replace the start by the regular pair
at $t$ with its own lift to the same reading
at $q$. Distances Lemma 2 uses the zero-reading
gain of marks §4 for one column and the product
recursion just given for the second. Its cost on
the joint scalar is $p_q L^{-K/20}$. The part below
$q-K$ costs $p_q L^{-29K/10}$.

3. On the remaining $3K$ steps use the two-letter
part of distances (13). The flat open ends and
flat contraction preserve the exponential norm
there with any sufficiently small fixed rate at
this $m,L$ by kernels §§2–3. Every connected
chain with open ends is quadratic, and a closed
one is scalar. The errors in replacing a term by
its flat value have either a positive link order,
a wave, another small occurrence, an exponential
length tail or a flag. Their bound is (14) there
with $t_q=x_q^{-1/2}S_q$, by marks §3 and
integration §§3–5. At this order there are no
curl slots on the flat chains. Their kernels do
not depend on the forest, so a cumulant of their
constant parts over the tags is zero with two
or more blocks. On these levels the torus to
cover errors are bounded by $C e^{-c n_j/b_j}$
per step, less than $x_q^{-1}$ after delay since
$n_j\ge L^{q-K-s}$ and $b_j\le C b_q$.
With the two-label partitions the norm growth
over this interval is at most $p_q^{CK}$,
including the initial $L^{CK}$ root count.
An error requires at least one of the small
factors. Therefore the total cost is
$p_q^{CK}x_q^{-1/2}$ as in distances (19).
This estimate only uses $O(K)$ powers of $p_q$,
since the two singleton estimates are linear
and the joint estimate has just their product
as additional forcing.

4. The flat transfer preserves the full expectation
of every word by the rectangular substitution at
width $L^{N-j}$, including its noise contraction.
Thus distances (16) holds for this column.
The lower endpoint term is bounded by the
previous estimates and the bounded graph
propagator as in (19) there. At the upper endpoint
the one-pair coefficient is $L^{-(t-q)}$ up to
$p_q^{CK}x_q^{-1/2}$ by the constant test. The
unit-spacing graph has principal singularity
$-2\mathrm i\slashed p/|p|^2$ in the spin
coordinates of witness §6, uniformly in its
width by kernels §2 and bands (2)–(5). The
remainder is order zero with derivative of
order $l$ bounded by $C_l |p|^{-l}$ near zero.
On shells of radius $r$ its Fourier coefficient
at displacement $y$ is bounded by
$Cr^4(1+r|y|)^{-5}$ by cutting smoothly and
integrating by parts. Summing gives a bound
$C|y|^{-4}$ away from the origin. The mesh in
the scaled coordinates has width $L^{-2K}$.
Thus on the separated profiles the propagator
replacement and the Riemann sums have error
$C L^{-2K}$ after the stated scaling.

Writing $w_{\{1,2\}}$ for the joint scalar accumulated
down to $s$, this proves that $h^4 w_{\{1,2\}}$
at unit orientations differs from its free value
by at most
$$
 C\left(p_qL^{-K/20}+p_q^{CK}x_q^{-1/2}+L^{-2K}\right)
 \le C e^{-(\log x_q)^u}\le C S_q^{-1/2}.                          \tag{8}
$$
The constants are independent of the reference
$x$ since $\log p_q\le C(1+\log\log x_q)^2$
and all the estimates above were at fixed $m,J,L,h$
before delay. This uses no filled-volume estimate.

**Vacuum division.** Apply vacuum (1) and its
first-box proof at level $s$ with $x_s$ in place
of $x$ and $V=n_s^4$. The near-identity graph has
bounded site square sums by vacuum (2), and
$n_s\le N_1 b_s$ permits the same perturbed graph,
minor and rank bounds there. The microscopic
coupling is real and the compensated marginal
is nonnegative. Thus $e^{-u_s}\mathcal Z$ lies
between $e^{-C x_s V}$ and $e^{C x_s V}$.
Neither a prescribed terminal coupling nor an
estimate at a smaller level enters this proof.
After division, all terms containing a terminal
marked array cost, for one label, at most
$$
 p_q L^{-29(q-s)/10}\exp(2C x_s V)\le L^{-(q-s)}.                   \tag{9}
$$
Indeed $V\le C_{N_1}(1+\log x_s)^8$ and the
logarithm of $p_q$ divided by $q-s$ tends to
zero uniformly on the indicated range. For two
labels multiply this bound by
$1+|w_{\{1\}}|+|w_{\{2\}}|$. The one-label
means vanish by charge or by microscopic
translations and pair flips, also for the
linear combinations inverting (7). Hence
$|w_{\{i\}}|\le L^{-(q-s)}$ by (9), without
setting the scalar of an individual grid
equal to zero. This bounds the extra product
of scalars as well.

Finally put $I=I(f\otimes g)>0$ of witness (18).
By the spin traces (21) there, the free values
in (8) for the charged pair and the Euclidean
trace of axial pairs respectively are
$$
 \frac{3\rho^2}{\pi^4}I,\qquad
 \frac{6\rho^2}{\pi^4}(2-4)I=-\frac{12\rho^2}{\pi^4}I .
$$
Both absolute values are at least $3I/(\pi^4L^2)$.
Thus the denominator is nonzero after delay and
the relative error from (7)–(9) is bounded by
$C S_q^{-1/2}$. By (1) the squared ratio of the
two products in (7), divided by $(\beta_N/\beta_q)^2$,
differs from one by at most
$C(n_q^{-1}+\log x_q/S_q)\le C S_q^{-1/2}$.
This proves (2).

The result transfers the coupling comparison.
It does not identify higher composite labels or
their contact subtractions in different schemes.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
