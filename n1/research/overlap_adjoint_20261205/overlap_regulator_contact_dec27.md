# The microscopic coefficient when a breaking row meets a charged bilinear

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap E07.2.
Li Botao, operator. OpenAI Codex GPT-6 /root, 27 December 2026 UTC.
Input main **bb45dba25ee963ce8585894b0f8158d1141b2d3e**.

Use the selected massless SU(2) adjoint Majorana half-overlap,
periodic gauge, four antiperiodic spin axes, fixed smooth collar,
trivial imposed center and zero angle. Keep the positive exponent,
fixed orientation, all saturations and original single denominator.
Take the cutoff limit at fixed period before the selected period
limit. Retain the almost-every-coupling and zero-energy selections
and the hypotheses of the cited adjoint results, including
[November §§7–16, 118–120 and 126–127](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02),
PDF blob **693327be07b624cd7c98344da10f6c6bab533fbb**.

* [Common (1)–(3)](overlap_schedule_common_dec26.md)
  **c07cdcd69795530093b3566ba10ce8640ca61923**.
* [Step (1)–(6)](overlap_schedule_step_dec26.md)
  **6733e4b85872a5f19ef58c725d7b51242c4d2bd8**.
* [Columns (1)–(9)](overlap_schedule_columns_dec26.md)
  **0af3494e8e99bbc22130965f8848da43fbe0af50**.
* [Products (1)–(10)](overlap_schedule_products_dec26.md)
  **6e9b4c707fe61b3e652d119cd70eb058fc749b41**.
* [Breaking (2)–(17)](overlap_schedule_breaking_dec26.md)
  **0992360b2935d173f30409d694a615f25f76e188**.
* [Parts (1)–(5), (9)–(11)](overlap_schedule_regulator_parts_dec27.md)
  **c842152274a6436ce4f478aa7aa5ff5cf396eec9**.
* [Rows (1)–(4), Lemma 2](overlap_complete_breaking_dec26.md)
  **5a929d45142dc5b2042a37236fb186f63c0bc7cb**.
* [Supercurrent (4), (7)–(11)](overlap_supercurrent_separated_dec25.md)
  **c7243f773b7215c5e43a3654569860108ad099b8**.
* [Window (3)–(4), §§2–3](overlap_current_comparison_window_dec26.md)
  **30e69f27b1122fcdf20d753172373db4d7d575d8**.
* [Phase (1)–(4)](overlap_current_phase_dec25.md)
  **74ff4c73469dbef9ecc1b11e5e54a8da1c763000**.
* [Spin (2), (7)](overlap_schedule_bands_dec26.md)
  **74bd292239c35addb62e0774ca61a0914f78a452**.
* [Marks §§2–4](overlap_order_marks_dec26.md)
  **8f15ec7cbb92f9f578b34d0b69d17cec24aed34b**.
* [Words (1)–(3)](overlap_occupied_words_dec24.md)
  **72170af7001bbbb355ebe1409d7f09eb4df5b1f1**.
* [Deletions (1)–(4)](overlap_composite_contacts_dec25.md)
  **02e29204efe6f5ff3735143eb36d3046fb870056**.
* [Witness (1)–(3)](overlap_running_witness_dec25.md)
  **fc25eb5e0e1942bc56f8295f3e91f6762e24fed1**.
* [Reflection §5](overlap_schedule_reflection_dec26.md)
  **beb174559c379ad9e4ffc9b8e89671e49aeee1ba**.
* [Limits (1), (8)](overlap_schedule_limits_dec26.md)
  **6cb1cb6755310124994ad9b99596bf95b2c66336**.

## 1. Contact at the only allowed weight

Take the plus spinor output. In the charge $-1$ row of
Breaking use its equation combination $q_N$, its two
coefficients $\hat u$ and its positive $k_1$ at depth $N$.
Write $a_N$ for the common microscopic spacing and $h_N,t_N$
for the actual slot and connection weights of Step. The
current divergence is the one in Parts (1), with the
central difference on the profile. Use the actual
six remainders of Parts (2). Thus
$$
 \sum_{\substack{i=1,\ldots,6\\\mathrm{breaking\ parts}}}
      \Delta_N^i(f)
 =(\mathcal E_1-q_N\mathcal E_2)^{(-)}(f)
       -k_1^{-1}\operatorname{div}_N(\hat u;f).                   \tag{1}
$$
Here $\mathcal E_1,\mathcal E_2$ are the gluino and gauge
rows of Supercurrent (9), (9a). Each remainder has a
representation by raw rows at $N$ obeying Breaking (10).
Keep the profile correction in the proof of Parts (2).

Use the two unweighted site polynomials of Witness (1),
$\mathsf M_\pm=X^T C P_\pm X/2$ in centered field order,
where $P_\pm$ project onto the two chiralities and $C$ is
the charge matrix of Words. Write
$$
 \mathsf M_\pm[g]=
   \sum_{\substack{o\\\mathrm{fine\ sites}}}g(a_No)\mathsf M_\pm(o),
 \qquad
 [\gamma(F)X_+](g)=\frac{a_N}{h_Nt_N}
   \sum_{\substack{o\\\mathrm{fine\ sites}}}
      g(a_No)\,\gamma(F(o))\cdot X_+(o).                          \tag{2}
$$
Here $F$ is the clover and the dot uses the prescribed
adjoint color metric. The Clifford contraction $\gamma(F)$
is the one in Parts §1. In (2) the bilinear is counted
once without the physical source coefficient. The second
bracket has the current weight of Parts. Write
$\beta_N$ for the inverse coupling at the common bare
end of Common (1), before the subtraction of $2\kappa$
for the collar. Let $Z_N=k_1/(a_N\Lambda_N)$ with
$a_N\Lambda_N$ the reference length of the transported
current coefficients in Parts. Use smooth $f=1$ near the
support of $g$, and the separated word $W$ of Breaking
off the support of $f$. We need only fixed separated local
spectators. The estimates below are at a fixed selected
period $d$, with $\omega_{d,N}$ the original normalized
functional. Write $\delta_{+,\pm}$ for one on the plus
bilinear and zero on the minus one.

**Proposition.** There are numbers tending to zero in place
of every $o(1)$ below, independent of $f,g,W$. In the
first line take any one of the six parts. With one of the
two bilinears in each line,
$$
\begin{aligned}
 &Z_N\frac{a_N}{\beta_N}\,
    \omega_{d,N}(\Delta_N^i(f)\,\mathsf M_\pm[g]\,W)
  =\frac{Z_N}{\beta_N}o(1)\,
    \omega_{d,N}([\gamma(F)X_+](g)\,W)+o_{d,f,g,W}(1),\\
 &Z_N\frac{a_N}{\beta_N}\,
    \omega_{d,N}(\mathcal E_1^{(-)}(f)\,\mathsf M_\pm[g]\,W)
  =\frac{Z_N}{\beta_N}(-2\delta_{+,\pm}+o(1))\,
    \omega_{d,N}([\gamma(F)X_+](g)\,W)+o_{d,f,g,W}(1),\\
 &Z_N\frac{a_N}{\beta_N}\,
    \omega_{d,N}(\mathcal E_2^{(-)}(f)\,\mathsf M_\pm[g]\,W)
  =\frac{Z_N}{\beta_N}o(1)\,
    \omega_{d,N}([\gamma(F)X_+](g)\,W)+o_{d,f,g,W}(1).
\end{aligned}                                                       \tag{3}
$$
The same assertions hold with the chiralities and
charges exchanged. No bound on the first expectation
on the right after multiplication by $Z_N/\beta_N$
is assumed.

The pair weight is $9/2+3-4=7/2$. The product is odd
of charge $+1$. By Rows, Lemma 2, $\gamma(F)X_+$
has multiplicity one, and there is no lower odd field
or number. In particular only the constant profile
reading is required, with no derivative on either
profile. We prove that the *coefficient in bare units*
has the asserted limit.

## 2. A finite interval suffices for the coefficient

Use the local subtraction of Products (4) on
$\Delta_N^i,\mathsf M_\pm$ as in Breaking (17).
Use the linearity in the raw coefficients, without
$Z_N$ or $a_N/\beta_N$ for now. Write $M_{s,N}=a_s/a_N$.
If $x_s$ is the comparison inverse coupling of Step, put
$$
 K=\lceil(1+\log\log x_N)^5\rceil,\qquad
 P=\exp\!\big(C(1+\log\log x_N)^3\big).
$$
Use a sufficiently large fixed $C$ for all single-step
polynomials here, including fixed powers of $h_N$,
$L_{s+1}$ and the norms of the low stencil maps.
This follows from Step (3)–(4), increasing a finite
list before delay if needed. The ratios are
$L_{s+1}=a_s/a_{s+1}$. On the last $K$ steps
$x_N-x_s\le CK(1+\log\log x_N)^{1/10}$, so
$x_s/x_N\to1$. We have, for each fixed $A>0$,
$$
       P^{AK} x_N^{-1/2}\longrightarrow0,\qquad
       P^A 2^{-K/4}\longrightarrow0 .                           \tag{4}
$$
Both are ordinary inequalities for all sufficiently
large $N$ after taking logarithms. In particular the
interval stays above any fixed reference.

Here is the summability estimate in bare units. Use
the rooted array norm with profile arguments as in
Products §3. Put $r=r_I$ of Products (2) for the pair.
For $s\ge r$ let $G_s$ be its first singleton
$\Delta_N^i$ and $B_s$ its second singleton. For the
latter start with the raw unweighted pair. With
$\eta=1/100$, Breaking (10) and the forward low
column bound of Columns (4)–(5) give
$$
 |G_s|\le C P M_{s,N}^{-3/2+\eta},\qquad
 |B_s|\le C P M_{s,N}^{1+\eta}.                                  \tag{5}
$$
For the second inequality use $L^4$ children times
$L^{-3}(h_s/h_{s+1})^2$ with the error of Columns
(5). The factors $h_N^2$ and the two endpoint column
bounds fit in $P$. Every fixed early section only
changes $C$. The stronger one-label bound in units
$a_s$ in Breaking also holds with the test length
$b_s^2a_s$ by monotonicity of the profile norm.

For $Q_s,z_s$ of Products (4) the forcing is at most
$CP^3 M_{s+1,N}^{-1/2+2\eta}$ by Products (7), with
a larger $C$ in $P$ if necessary. On the zero-reading
part the linear coefficient including projection off
the column is at most $C_j L^{-1/2}$ by Columns
(3), (5), since $4-7/2-1=-1/2$. Here $j=J_{s+1}$
is the current index and the bound includes the
column and reading norms as in Products §3. At all
sufficiently late levels it is at most
$L^{-1/2+\eta}$. Thus for a fixed exponent $A$
$$
 |Q_s|+|z_s|\le C P^A M_{s,N}^{-1/3}\quad(r\le s<N).             \tag{6}
$$
Indeed absorb the one missing ratio into $P$,
then sum the geometric convolution after extracting
$M_{s,N}^{-1/3}$. On the weight-$7/2$ coordinates
write $\mathcal L_{l,s}$ for the ordered upward
inverse with the volume factors of Columns (7).
Its norm is at most $C M_{s,l}^{-1/2+\eta}$
by Columns (8). The coefficient $v_N$ added at the
bare end is
$$
   v_N=-\sum_{\substack{r\le s<N\\\mathrm{integration\ steps}}}
                          \mathcal L_{N,s}z_s .
$$
Consequently the terms with $s<N-K$ cost at most
$CP^A2^{-K/4}$. This estimate uses no bound on the
transport of the five equation coordinates divided
by the conserved current scale.

For the last $K$ terms, follow the unsubtracted
connected pair down to $N-K$ and take its constant
profile reading. Denote this reading by $c_{N-K}$
in the basis dual to the stencil. Its value lifted
by $-\mathcal L_{N,N-K}$ equals the remaining
terms in $v_N$. In fact the unsubtracted pair splits
as $Q_s+\mathcal D_s[c_s]$ with $c_N=0$,
$c_s=L_{s+1}^4\mathcal M_s c_{s+1}+z_s$ by
Products (4), here with its low odd matrix
$\mathcal M_s$. This proves the assertion by
iteration. In particular it is enough to compute
one unsubtracted reading.

## 3. The connected pair at constant profiles

We give the finite-interval comparison used for
$c_{N-K}$. Use the complete lifted quadratic calculation
of Window (3), one curvature and one slot in the first
vertex and two slots in the second. Use actual step
couplings in the affine noise. A raw first contraction
uses the first line of Phase (1), with the corresponding
rectangular subtraction in Phase (2). Once the input
is an excitation it uses the projected contraction.
In particular the internal contractions only contain
the gapped fixed-output kernels. No massless full
propagator occurs in a finite number of steps.

For clarity the error in this reading compared to
the full cover sum is at most
$$
             P^{A(K+1)}x_N^{-1/2} .                               \tag{7}
$$
Here and below the fixed exponent $A$ can be increased.
The following gives the extension of the one-step
calculation in Window §2 to this use.

* At the first step use the raw inputs of Breaking,
  Lemma 1, on their original masks. The linear clover,
  the linear Wilson force and each transported linear
  difference have error at most $P^A t_N$ after
  division by $t_N$ in the derivative norm. There
  are two weak arguments before division by Taylor's
  formula, also for differentiated terms. Keep the
  actual constant spin matrices, translation kernels
  and bounded coefficients $e_N^i,\kappa_N^i$ of
  Parts. A variation of an end or a link transport
  costs $P^A t_N$. For $D$ and the link variation
  use the block chains of Breaking, Lemma 1, with
  spare rate after the cover and derivative costs
  $(1+n)^{C_j}e^{Cn/b_N}$ for $n$ blocks. Thus
  freezing $D$ when it multiplies a curvature has
  the same error. Terms carrying the bare squared
  coupling $g_0^2=4/(\beta_N-2\kappa)$ with no
  curvature gain cost at most $P^A g_0^2/t_N$.
  This includes the one-slot corrections and the
  three-slot term before contractions. The collar
  on good inputs has the extra $2\kappa/(\beta_N-2\kappa)$
  in the linear force and higher terms from
  Rows (4). Each of these errors is bounded by
  $P^{A+1}x_N^{-1/2}$ after enlarging $P$.
  On a failed test use the undivided derivative
  with the flag payment of Breaking, Lemma 1.
  The other mark occurs just once and uses Marks
  §2. No derivative of a hard test is taken.
* For each subsequent step keep the normalized
  linear curl argument of Window (3), **including**
  its Gaussian term. Its mean is the stationary
  linear extension. The difference of the actual
  argument and this affine expression has cost
  $P^A t_{s+1}$ after Gaussian moments by Window
  §2, items 3–5. One varying slot costs the same.
  Unmarked corrections and changes of wave cost
  $P^A x_{s+1}^{-1/2}$. Only one curl is present.
  Thus no covariance of two curls is needed.
  The mean at identity is independent of the
  gauge fixing tree on curls, and the complete
  spin kernels are independent of the tags,
  as in item 6 there.
* One new connected two-vertex term is the mixed
  logarithm obtained by subtracting the two means.
  In the flat calculation a single joining spin
  contraction leaves one slot and one curl.
  Linear propagation of this new vertex again uses
  the two open ends. There is no disconnected
  zero-slot odd term. In this calculation one
  works at a specified root and sums all relative
  placements. A joining kernel is absolutely
  summable with a spare exponential moment of
  the distance between its ends. Include also
  the distances of the incoming arguments to
  their respective roots and project the roots.
  Phase (4) uses at most $6/L$ of the incoming
  rate, with the attached distances paid at
  three times the outgoing rate. Hence either
  choice of incident anchor costs at most a
  further $L^4$ for its children, absorbed by
  $P^A$. For errors with unrestricted entries use
  Products (7) on this pair and Columns (2) on
  the one-input terms. These are bounds in the
  rooted norm. No factor of the torus volume
  occurs.
* Restrict the model paths to the common short
  chart as in Window §2, item 2, and Columns §2.
  Lift the curl forms there by the same transports.
  The cost of completing each lifted sum and of
  changing the indicators is at most
  $P^A(e^{-c'_j b_s}+e^{-c'_j S_s^2})$ with
  $S_s=\exp((\log\log x_s)^2)$ and
  $b_s=\lceil(\log x_s)^2\rceil$. This includes
  the difference between the short reading and
  the completed reading. Indeed the projected
  short chart fits strictly inside the output
  cutoff of Columns §2. The omitted paths start
  at a fixed-ratio multiple of $b_s$ or carry
  a forced failure. One uses the actual finite
  terms for the complementary indicators first.
  The constants and inverse rates satisfy
  Step (3), including the neighboring lists at
  a transition. There is at most one index
  change on this interval by Common §1.
  Use the smaller of the rates of the two
  lists throughout the model. Each model term
  made at a change of order is realized through
  the required outgoing orders, bounded by the
  incoming ones. The ratios need not agree.
  The estimates use only single-step constants,
  no fixed-ratio iteration through the change.

On constant profiles the first derivatives on the
profile in the rows vanish. All profile costs just
used can be taken with values one. More generally
the bounds for an error before the final reading
use Products with the supremum over unit tests,
or its restriction to constants in the lifted
short terms. The full estimates on the discarded
part apply before restriction. At a given position
in a two-label history there is either one joint
term or two singletons. There is at most one first
joining step. Thus the cost of one difference,
propagating actual errors with the actual maps,
is bounded by the right side of (7) after summing
at most $(K+1)^2$ choices. This proves (7).
The powers in (4) also pay every excluded tail
in this argument.

**Evaluation on the cover.** The constant curl test
on the outgoing one-slot vertex lifts to a constant
curl at *every* finer site, with factor
$L^{-2}t_s/t_{s+1}$ at each step, by Window (4).
One outgoing constant spin test lifts with factor
$L^{-3/2}$ in unweighted coordinates. These
statements use the zeros of the nonprincipal
aliases even at a change of stationary kernel.
In calculating the one-curl differential no
derivative may instead hit a spin end of the
flat model. Its sole gauge argument is linear,
and the centered independent noise gives zero.
The second mark has no curvature. The answer is
therefore a contraction of the first mark on
a constant curl with a spin row independent of
that curl.

The following cancellation uses *all* fine root
positions inside the parent cells. Under a constant
curl, sum the first mark of the flat model over
the fine sites with constant profile, keeping
its spin-letter position fixed. Its coefficient
is zero.

1. For the product both terms have a difference
   of the curl. The Bianchi and Wilson rows
   differentiate it. In the linear Wilson
   force the two adjacent plaquettes have
   opposite incidences, with the same constant
   curl. The same applies to its linear collar
   multiple and to the linear part of
   $\mathcal E_2$. These formulas are
   [the bare identity (5)](ward20_current_and_defect.md)
   **b329e53892664337843c780a5750c964309e57af**.
2. For the kinetic row the spin kernel has sum
   $2D(0)-K(0)=0$ in momentum space, where
   $K$ in this formula is the central Dirac
   difference of Rows §1. This follows from
   Supercurrent (11). The overlap variation
   was already in the error of (7).
3. A shifted divergence gives opposite identical
   sums. A profile difference or profile derivative
   is zero on the constant test. This covers both
   descriptions of the correction in Parts §2.

To see why the cancellation can be taken before
selecting the anchored reading, first sum the
model over one period of joint translations by
the final coarse lattice on the cover. Equivalently
sum over one cell of the anchor and unrestricted
relative positions. Reindex these translation
classes by the position of the first spin letter
in that cell, translating all other arguments
together. The sums are absolutely convergent by
the joining estimate above, including the first
spin kernel. The remaining contractions and
constant tests at this fixed letter position
are independent of the site from which its
kernel was taken. The weights of anchor choices
sum to one. Thus precisely the sum in 1–3
occurs. Translation covariance gives the
per-root result. This operation neither uses
a zero spin mode of the antiperiodic torus nor
takes a zero-momentum limit of the inverse
massless Dirac operator. Seam signs are in the
lifted frames of Products §2 and the only mesh
errors are the tails already estimated.

It follows that $|c_{N-K}|\le P^{A(K+1)}x_N^{-1/2}$.
Equations (4)–(6) give $|v_N|=o(1)$ separately
for each part, in units $(h_Nt_N)^{-1}\gamma(F)X_+$.
The coefficient of this stencil in the
unsubtracted expectation has the opposite sign.
Its bound is unchanged.

## 4. Deletions and passage to the functional

In (3) restrict to the charge $-1$ part of $W$,
since the bilinear has charge two. Then the two
full equations may be used. For other charges
both readings vanish. All deletions reaching $W$
have bound $C_{d,W} a_N^{-C}e^{-c\delta/a_N}$,
where $\delta$ is the positive support margin.
This is the far part of Supercurrent, Lemma 3,
with the second label retained by Products (7).
The exponential pays the finite additional
multipliers and sums. The estimates hold after
restoring $Z_N$ by Breaking (12).

For the gluino equation the left derivative of
the even polynomial at site $y$ is
$(C P_\pm X(y))_j$ in the spin and color
coordinate $j$. Formula (1) of Deletions uses
$(1-D)C^{-1}$. There are two fewer letters,
so converting the coefficient to field order
multiplies it by $\mathrm i^2=-1$ by Words (3).
The local output before the charge restriction is
$$
 -\frac{2}{h_Nt_N}
 \sum_{\substack{o,y\\\mathrm{fine\ sites}}}
 f(a_No)g(a_Ny)\,
 P_+\gamma(F(o))\cdot(1-D)(o,y)P_\pm X(y).                        \tag{8}
$$
Only the $+1$ output contributes. The identity
in (8) gives exactly the coefficient
$-2\delta_{+,\pm}$. For the $D$ term the
initial stencil has zero constant-curl,
constant-slot reading on the cover since
$D(0)=0$. For an initial reading restricted
to short chains the error is at most
$P^A e^{-c'_j b_N}$. Links in the coefficient
$D$ cannot supply the one-curl differential
since the clover already vanishes at identity.

For the gauge equation use Deletions (4).
The ordinary link derivative of either
$\mathsf M_\pm$ at fixed $X$ vanishes. The
two single deletions, including the bracket
with the gauge multiplier, and the double
deletion have coefficient $g_0^2/2$ with
the slot and connection factor $(h_Nt_N)^{-1}$.
Their raw cost is at most $P^A g_0^2/t_N$
before projection. This bound uses the linked
blocks for the differentiated kernel, including
the sum over the site of the bilinear. In the
single deletion with a second slot from the
kernel this is a sum over both ends of chains
through the varied link, with the two orders
of the ends. In a double deletion both ends
are fixed at the same site. Each sum costs a
fixed moment of the exponential kernel at the
link. The spectator-independent spin and color
contractions are finite. No logarithmic derivative
is divided out at a zero of the collar.

For use of this calculation at subsequent levels
consider either one of the resulting raw outputs
on $f\otimes g$, as a single odd label. Use
Columns (3) at $7/2$ on the two-profile test,
with the one constant-profile reading through
that weight. For each zero-reading input first
bound after the sum of children by
$C_j L^{-1/2}$. Subtract the new reading times
its column as in (6). This gives a bound
$CP^A M_{s,N}^{-1/3}$ on the remainder and
the regenerated reading for a bounded raw
input of cost at most $P^A$. This also applies
to (8) at separated arguments of its two
profiles. Their distances in units $a_N$
are bounded by the chain length, paid by the
same exponential moment. For the gauge output
one can retain its small initial factor. For
the $D$ term, apply the interval argument of
§§2–3 to the single propagated input. Its sole
curl lifts to a constant and its open slot
lifts to a constant at every site. The remaining
kernel is $D(0)=0$ in the flat reading. Thus its
total regenerated coefficient in bare units is
$o(1)$ as well. One could perform this step
directly on the difference of (8) and its
identity stencil. The readings determine the
local field on $fg=g$.

Finally $a_N\mathsf M_\pm[g]/\beta_N$ has
bounded reference readings. Indeed in the
original fixed-ratio integration the mass
block of Witness (2)–(3) has singular values
between $c\beta_N$ and $C\beta_N$ after taking
out $(a_N/a_0^1)^3$ from its forward product.
The fixed reference length is $a_0^1$. The
stencil-to-field factor of
[Matching (1), (6)](overlap_current_comparison_matching_dec26.md)
**9c23f465cfcad44dbf2c060a7dcee0ae5415b5a1**
is $a_N^4$ times the inverse product divided
by the fixed slot weight squared. Thus the two
maps between these bilinears and fixed reference
fields are bounded, including the change to the
common schedule by Matching (6). There is no
singleton scalar. This justifies Breaking (14)
for the first line of (3), with the counterterm
computed above by linearity. For the two
one-label remainders after projecting the
deletions, the upward tail in (6) and the
same zero-reading estimate give
$CP^A M_{s,N}^{-1/3}$ at each fixed level $s$.
Multiplication by $Z_N a_N/\beta_N$ costs at
most $C_\eta a_N^{1/2-\eta}$ by Breaking (12).
Products (10) and the fixed-level estimate
of Limits (1) then give vanishing expectations
beside $W$. This proves (3).
