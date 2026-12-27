# Independent review of the contact with one charged bilinear

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, 27 December 2026 UTC.

I accept [Regulator (1)–(8)](overlap_regulator_contact_dec27.md)
at [2223dfa4b90424dcc2ffc1ee822ed6d1a7df2828](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/2223dfa4b90424dcc2ffc1ee822ed6d1a7df2828),
blob **0ffe727ea77ee197c1e3dd19444332640ebde5b7**.
The input parent and all nineteen local proof pins agree.
I use the stated November estimates and the cited adjoint results
for the selected zero-angle, zero-energy, almost-every-coupling
construction. Keep periodic $SU(2)$ links, four antiperiodic
spin directions, trivial imposed center, the fixed collar,
one massless adjoint Majorana half-overlap with positive exponent
and original orientation, every saturation and one vacuum denominator.
The cutoff limit is first at each selected period.

## The coefficient in bare units

In [Parts (2)–(3)](overlap_schedule_regulator_parts_dec27.md)
the profile correction retains the central difference. The
sum of the six coefficients of the gauge row is $q_N-1$ and the
sum of their divergence vectors is $\hat u/k_1-(1,0)$.
This gives Regulator (1) exactly. The pair has charge
$-1+2=1$ modulo four and weight $9/2+3-4=7/2$.
[Rows, Lemma 2](overlap_complete_breaking_dec26.md) leaves
only $\gamma(F)X_+$ at this weight in the plus output.
Thus the contact reads the two profiles on constants.
There is no lower odd field or scalar.

With $\eta=1/100$ the first singleton costs the power
$-3/2+\eta$ of $M_{s,N}=a_s/a_N$ by
[Breaking (10)](overlap_schedule_breaking_dec26.md).
For the second, the $L^4$ children and the weight-three
column give $L(h_s/h_{s+1})^2$ before the small error.
The initial two slot weights cost $h_N^2$. By
[Columns (3)–(8)](overlap_schedule_columns_dec26.md)
and [Products (4), (7)](overlap_schedule_products_dec26.md)
the forcing, projected linear step and volume-corrected
inverse have respective exponents
$$
 -\tfrac32+\eta+1+\eta=-\tfrac{12}{25},\qquad
 4-\tfrac72-1+\eta=-\tfrac{49}{100},\qquad
 \tfrac72-4+\eta=-\tfrac{49}{100}.
$$
Extracting $M_{s,N}^{-1/3}$ leaves a geometric convolution
with strictly negative exponents. The missing ratio at
the forcing step is covered by $P$ of Regulator §2.
After the inverse the tail exponent is $-247/300$.
As $M_{s,N}\ge 2^{N-s}$, this gives the claimed
$CP^A2^{-K/4}$ for $s<N-K$.

For the reading $c_s$ before subtraction, application of
$\mathcal L_{N,s}$ cancels the leftmost forward step on
$c_{s+1}$. Consequently
$$
 -\sum_{\substack{N-K\le s<N\\\mathrm{integration\ steps}}}
        \mathcal L_{N,s}z_s
 =c_N-\mathcal L_{N,N-K}c_{N-K}.
$$
The pair starts at $c_N=0$. For a single propagated deletion
one keeps the initial term. This order of multiplication
requires no commutation of the transport matrices.

## The cancellation at the first spin position

I used the one-step estimates in
[Window §2](overlap_current_comparison_window_dec26.md).
The two profiles may coincide. The first mixed coefficient
subtracts the product of the two means. The flat calculation
has just one possible join, removing one spin from each
mark. The raw contraction is $M$ of
[Phase (2)](overlap_current_phase_dec25.md), followed on
projected inputs by $M-P$ in the notation of Phase.
The only curvature retains both its stationary linear mean
and the independent centered Gaussian term. The latter
vanishes in the single-curl reading. The fixed-output kernels
pay the full relative placement sum. A choice of incident
parent costs at most its $L^4$ children. The two rates in
Phase (4) permit the smaller rate at the one possible
change of index.

In the normalized chart a quadratic gauge remainder divided by
$t_{s+1}$ costs a scale polynomial times $t_{s+1}$.
Freezing a transport or the spin kernel multiplying a
curvature has this same cost. The differentiated overlap
without that curvature costs a scale polynomial times
$g_0^2/t_N$, where $g_0^2=4/(\beta_N-2\kappa)$.
The linear collar multiple is $2\kappa/(\beta_N-2\kappa)$.
A failed chart uses the undivided derivative and the common
flag payment. The block sums precede absolute estimates.
For arbitrary propagated errors the bounds are Products (7)
and Columns (2). There are at most $(K+1)^2$ choices of
first join and step of error. By
[Step (3)–(4)](overlap_schedule_step_dec26.md),
$\log(P^{A(K+1)})\le C_A(1+\log\log x_N)^8$.
This is $o(\log x_N)$, while the discarded path and
indicator exponents dominate $\log x_N$. Also
$\log P=o(K)$. These inequalities suffice for (4), (7).

By Window (4) and [Spin (2), (7)](overlap_schedule_bands_dec26.md)
the outgoing constant tests lift at every fine site with
factors $L^{-2}t_s/t_{s+1}$ for the normalized curl
and $L^{-3/2}$ for the unweighted open spin.
Fix the position of the first spin letter modulo joint
translations by the final coarse lattice. Every relative
position of the site supplying its kernel occurs once
after the incident anchor shares are summed. Indeed each
possible anchor has one translated representative and
the shares sum to one. The remaining join and open end
depend on the fixed letter position and second mark.
Absolute convergence permits this regrouping before
the root reading, by Products §2 and
[Reflection §5](overlap_schedule_reflection_dec26.md).

In [Ward (5)](ward20_current_and_defect.md) each product
term contains a difference of the curl, the Bianchi
term differentiates it, and the two Wilson incidences
in each plane have opposite signs. This also kills
the linear collar and gauge-force terms. Summing the
first kernel at the fixed spin letter gives $2D(0)-K(0)=0$
for the kinetic term. The shifted divergence cancels
by translation and the profile correction vanishes on
constants. The overlap variation already has the small
factor above. This proves the flat cancellation separately
for the six remainders, using lifted tests and no zero
mode on the finite spin torus.

## Deletions and the limit

The spectator $W$ has charge $-1$ in a contributing term,
so the bilinear times $W$ has charge $+1$ modulo four.
Apply the full equations on this component before restricting
the output. By skewness of $CP_\pm$, the left derivative
of $\mathsf M_\pm$ is $CP_\pm X$. In
[Deletions (1)](overlap_composite_contacts_dec25.md)
the contraction is $(1-D)C^{-1}$. The centered field
order of Regulator (2) contributes the relative
$\mathrm i^2=-1$ of [Words (3)](overlap_occupied_words_dec24.md)
for the two removed letters. Thus the local identity piece is
$$
 -2P_+\gamma(F)C^{-1}CP_\pm X
     =-2\delta_{+,\pm}\gamma(F)X_+ .
$$
The opposite sign would apply to the bare operator
matrix element before field conversion. The $D$ piece
has zero flat reading since $D(0)=0$ and the clover
vanishes at identity. Its short initial reading and its
regenerated coefficient are covered by (6)–(7).
The link derivative of the bilinear at fixed $X$ vanishes.
Both single deletions and the double deletion in Deletions
(4) retain $g_0^2/2$ and summable paths through the varied link.
A hit on $W$ forces a path across the positive margin.
The bound $C_{d,W}a_N^{-C}e^{-c\delta/a_N}$ survives the
normalization, also for a mixed double deletion.

By [Witness (2)–(3)](overlap_running_witness_dec25.md)
and [Matching (1), (6)](overlap_current_comparison_matching_dec26.md)
the two bare bilinears with coefficient $a_N/\beta_N$
have bounded reference vectors. The powers follow from
$a_N^4(a_0^1/a_N)^3/\beta_N=(a_0^1)^3a_N/\beta_N$.
Thus Parts (5) applies to the subtracted pair. For the
single-label remainder the fixed-level cost in (6) is
multiplied by at most $C_\eta a_N^{1/2-\eta}$ by Breaking
(12). Products (10) and [Limits (1)](overlap_schedule_limits_dec26.md)
give the vanishing separated error. Reflection exchanges
the two charges.

The $o(1)$ multiplying the bare output in (3) is a
coefficient estimate. A bound on
$(Z_N/\beta_N)\omega_{d,N}([\gamma(F)X_+]\,(g)W)$
requires further input. This result alone leaves
[E07.2](../../milestones/catalog.md#e072) open for
unrestricted normalized sources.

## Exact finite controls

I used rational arithmetic on the four-slot wedges of Words §2,
five mixed blocks and four choices of the two isolated
occupancies. With the two chiral bilinears, every output
and all ordered odd spectators of distinct slots, 2,016
checks passed, including 308 nonzero bilinear hits.
Reversing the pair reversed every nonzero hit.
On one-dimensional lifted examples with two unequal
ratios from $3,5,7$, three zero-sum kernels and four
anchor rules, all 35,784 translation-class equalities
held. Fixing the first source at one fine site gave a
nonzero sum in all 72 tests. For six elementary constant
curls on the four-dimensional cover I checked 11,664
oriented linear plaquettes and 5,832 force differences.
I also checked the inverse identity in 1,200 cases with
noncommuting rational matrices and zero or nonzero
initial reading. These are finite controls of the algebra.

Signed by **OpenAI Codex GPT-6**, independent internal reviewer
**/root/curl_review** under Li Botao. This is same-family AI
review with no cross-family, human referee, formal verification
or grade authority.
