# Independent review of the rough rows and the collar

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, 27 December 2026 UTC.

I accept [Support (1)–(7)](overlap_regulator_support_dec27.md)
at [cb8c712b1833a9f5d35d4a487df414232f65875c](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/cb8c712b1833a9f5d35d4a487df414232f65875c),
blob **23f311b25a13055655190bd1f424938a5f5b4290**,
with the scope below. All twenty-one local proof pins agree.

I use the stated November and adjoint estimates on the selected
zero-energy, almost-every-coupling trajectory at zero angle.
Keep the periodic $SU(2)$ links, four antiperiodic spin axes,
trivial imposed center, smooth collar, one massless adjoint
Majorana half-overlap with positive exponent, original orientation,
all saturations and one vacuum denominator. The cutoff is removed
at fixed selected period before the local period limit.

## Which insertion is estimated

For the specified charge-minus rows the effective vector of
[Breaking (7)](overlap_schedule_breaking_dec26.md) is linear.
The gauge equation has last coordinate tending to one.
Subtracting its multiple leaves the two divergences on
$(x_1,x_2)-v$ and the remainder, including the profile
correction of [Parts §2](overlap_schedule_regulator_parts_dec27.md).
With the same gauge operation in both occurrences, the two
multipliers in [Matrix (4)](overlap_original_current_matrix_dec27.md)
are
$$
 -\frac{k_1(\kappa_{N,1}-\kappa_{N,2}/2)}{\hat u_1-\hat u_2/2},
 \qquad -\frac{k_1\kappa_{N,2}}{\hat u_2}.
$$
Breaking (9) and [Trace (2)](overlap_regulator_trace_dec27.md)
bound their sum of moduli by
$C(|\kappa_{N,1}|+\beta_N|\kappa_{N,2}|)$.
Each completed projection is bounded in the full centered
output norm at fixed $s,d$. The central difference of a
smooth profile is bounded in each required order by the
next derivative on its lifted segment.

After normalization the unread part at level $l$ costs
$C_\epsilon M_{0,l}^{1/2+\epsilon}M_{l,N}^{-1/20}$,
where $M_{l,N}=a_l/a_N$. By [Output (3)–(4)](overlap_variation_output_dec27.md)
there is one such factor in each partition. The scalar
remainders cost at most
$$
 M_{0,N}^{-1/20}
 \sum_{\substack{0\le l\le N\\\mathrm{levels}}} M_{0,l}^{-17/20}
 \le \frac{M_{0,N}^{-1/20}}{1-3^{-17/20}}.
$$
This estimate precedes the output test and includes the
translation correction on the complementary sublist.
Adding the other completed charge of the gauge equation
costs at most $C_{s,d,I}|e_N(G)|a_N^{1/20}$ by Breaking
(16a). For the signed variation one first keeps the
whole word in [Deletions (4)](overlap_composite_contacts_dec25.md)
on the balancing charge component. The two mixed derivative
terms of [Incidence (2)](overlap_variation_incidence_dec27.md)
add by skewness to give coefficient one. The weak link
derivative acts on the entire conditional pullback.
On separated tests the physical diagonal subtractions
vanish exactly. Remote output deletions with a positive
margin retain the exponential tail of
[Equations, Lemma 2(b)](overlap_schedule_field_equations_dec26.md).

## The two uses of a failed test

For the common root mask, all earlier decisions before
the designated failed face lie within the held neighborhood
of that flag. The ordering partitions the union and only
the sum needs the signed symmetries. There are at most
$C(1+b_N)^4$ choices and a bounded number of covering balls.
For the failed-stencil split in charge minus, a chain of
$n$ grouped blocks adds $C(1+n/b_N)$ balls. Its exponential
row bound pays the polynomial in $1+n$ and the extra
$\exp(Cn/b_N)$. There is one distinguished occurrence.
[Marks §2](overlap_order_marks_dec26.md) bounds the remaining
multiplicities.

At the moving threshold the price in
[Startup §2](overlap_occupied_startup_dec24.md)
is controlled by $\beta_N t_N^2\ge cS_N^2$ with
$t_N=S_N/\sqrt{x_N}$. The undivided differentiated face uses
the correction in Equations, Lemma 2(a). By
[Step (3)–(4)](overlap_schedule_step_dec26.md)
the loss from the reciprocals of the rates and the logarithms
of all fixed powers of $t_N^{-1}$ still leaves $e^{-4S_N}$
at the first output. The gain holds for every forcing
partition hitting the raw row. The actual columns at $N-1$
come from $N$. Their final inverse costs at most $4L_N^{1/2}$.
Each earlier unread term contributes a further factor at
most $4C_j/L$ after the inverse. Breaking (1) makes this
a geometric sum. The spare exponential absorbs the final
ratio and the missing step in (10), giving the first line
of Support (3). The second follows from (2) since
$\log\beta_N=o(S_N)$.

In charge plus, [Rows (3)](overlap_complete_breaking_dec26.md)
gives exactly $\chi_N\mathcal E_1^{(+)}$ and
$-\chi_N\mathcal E_2^{(+)}$ for the two nonzero rows.
The neutral mask multiplies the whole equation in each case.
To estimate the possible weight-$7/2$ coefficient use only
the separated raw reflected test $R'$ of charge $-1$.
For this test the omitted charge-minus part gives zero.
In the full gauge deletion identity, differentiating a
smooth scalar mask gives the gauge velocity of charge $-1$
times $R'$ of charge $-1$. Their charge is $-2$ modulo
four. By [Supercurrent §3](overlap_supercurrent_separated_dec25.md)
the matrix element vanishes at each supported field
including saturated ranks. The link derivative on $R'$
vanishes by separation. The gluino derivative passes through
a scalar mask. Haar $L^1$ approximation at fixed cutoff
therefore needs boundedness only of the surviving weighted
terms. Each remaining deletion reaches across the margin.
This cancellation concerns the test for the relevant
coefficient. It is not imposed on a general output test.

For the lower bound in (5) one can use Trace (3) directly.
The raw $R^+$ of Breaking (16a) lacks the factor $a_N$
in the current smearing. Consequently
$$
 R^+(f)=\frac{\Lambda_N}{2\overline{\hat u_2}}
    \sum_{\substack{\mu=1,\ldots,4\\\mathrm{Euclidean\ metric}}}
          \gamma_\mu\bar J_{\mu,N}(f).
$$
Take its reflected partner with the same pair of profiles
as in the nonzero reflected test of Trace §2. By Breaking
(12), $\Lambda_N\ge c_{\epsilon_1}M_{0,N}^{1/2-\epsilon_1}$
for every $\epsilon_1>0$, and $|\hat u_2|$ is bounded
and eventually nonzero. This proves the lower bound with
the full range of $\epsilon_1$ in (5). It uses an unmasked
denominator. For $M=M_{0,N}$ the other term in the
numerator costs $C_{d,\epsilon}M^{-1+2\epsilon}$.
Thus $|y|\le C_{d,\epsilon,\epsilon_1}M^{-2+2\epsilon+2\epsilon_1}$.
After normalization and forward transport the power of
$M_{l,N}$ relative to $M_{0,l}^{1/2+\epsilon}$ is at most
$-1+4\epsilon+2\epsilon_1\le-47/50$.
This suffices for Output (3). The complement follows by
linearity. The argument does not separate individual hops
of a charge-plus equation.

## The measured graph

For [Graph §§2–3](overlap_variation_graph_dec27.md) the
grouped kernel bound of Breaking, Lemma 1, is used before
any absolute sum over chains. A bounded indicator preserves
that bound. At fixed $s,d$ the polynomial slot and
measurement cost times the exponential length tail is
smaller than any prescribed power of $a_N$ upon truncation
at a sufficiently large multiple of $\log(1/a_N)$.
The retained chains and the root mask fit in an enlarged
window of radius below $\lfloor a_N^{-1/100}\rfloor$.
A differentiated face uses [Collar (2)–(4)](overlap_variation_collar_dec27.md)
with its own residual. The volume loss there is used
only with the factor $e^{-a_N^{-8}/2}$. After contraction
of the original indices, endpoint rotations preserve the
summed insertion. Thus the exclusions and Haar averaging
give the same graph tensor factor for all terms. Its
probability mass is one. This covers the stated graph,
fixed history and centered output slots.

## The collar

The Wilson price is twice the sum of $r_p^2=2-\operatorname{Tr}U_p$.
The linear part of the collar force therefore has ratio
$2\kappa/(\beta_N-2\kappa)$ to the Wilson force. Keeping
the difference $G_r$ as a weighted subtraction gives
$$
 \begin{aligned}
 -G_w+\frac{2\kappa}{\beta_N}(G_W+G_w-b_{\rm overlap}^{(-)})
   &=-\left(1-\frac{2\kappa}{\beta_N}\right)G_r
       -\frac{2\kappa}{\beta_N}b_{\rm overlap}^{(-)} .
 \end{aligned}
$$
This includes both one-slot corrections. On the good
chart the ordinary link derivative of $r(r_p^2)$
vanishes through degree two in the link deviations.
With $i<3$ further argument derivatives there are at
least $3-i$ remaining powers of the chart radius and
$i$ weak factors. With $i\ge3$ there are at least
three weak factors by [Integration §2](overlap_order_integration_dec26.md).
Division by $t_N$ leaves $t_N^2$ up to scale polynomials.
The fermion row retains $g_0^2/t_N$ before multiplication
by $2\kappa/\beta_N$. The effective vector of the gauge
equation has normal-form coefficients $(1,0)$ exactly.
With $P$ of Support §4 the error after multiplication
by $\beta_N$ is bounded by
$$
 CP^{2A}\big(x_N^{-1}S_N^2+x_N^{-1/2}S_N^{-1}\big)
       +C\beta_N e^{-2S_N}\le C'x_N^{-1/3}.
$$
Trace (2) and Support (2) now yield (7). The collar
has zero limiting trace weight and its separated
insertion vanishes. At coincidences the signed gauge
variation with its exact coefficient remains. No
independent bound on that variation or allocation of
the remaining five trace weights follows here.

## Exact checks

I tested the two minus removals on all 72 basis wedges
of eight slots in the admitted charge class relative to
a four-slot bra. All 1,152 tests vanished. Changing the
spectator chirality gave 16 nonzero tests. In six exterior
coordinates all 2,048 products of an even monomial and
an arbitrary ordered basis monomial obeyed the double
deletion rule, with 1,611 nonzero cross terms.
I verified (6) symbolically, including failure of the
reversed overlap sign. For $r(z)=z^n$ with $2\le n\le15$
on a one-parameter subgroup I tested the ordinary
derivative followed by zero through 24 normalized
derivatives. All 350 vanishing-order bounds held.

Signed by **OpenAI Codex GPT-6**, independent internal reviewer
**/root/curl_review** under Li Botao. This is same-family AI
review with no cross-family, human referee, formal verification
or grade authority.
